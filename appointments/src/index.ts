import { Hono, type Context } from "hono";
import { CSS as APP_CSS } from "./views.ts";
import { getCookie, setCookie, deleteCookie } from "hono/cookie";
import { html } from "hono/html";
import type { Env } from "./env.ts";
import {
  SESSION_COOKIE, SESSION_MAX_AGE, createSession, deleteSession, hashPassword, userForSession,
  verifyPassword, type User,
} from "./auth.ts";
import { addDays, checkClinicHours, findClashes, FOLLOW_UP_AFTER, MAX_SERIES, missedStreak, monthLabel, nextMonthDays, normalisePhone, seriesDays, seriesEnd, shortDay, weekday, weekWindow, type RepeatUntil, type Slot } from "./schedule.ts";
import { billTotals, nextBillNumber, PAYMENT_MODES } from "./billing.ts";
import { leaveBalance, leaveDays, noticeCheck } from "./leave.ts";
import { fromBase64, looksLikePdf, MAX_POLICY_BYTES, policiesPage, toBase64, unreadPoliciesBanner, type AckRow, type PolicyDoc, type StaffRow } from "./policies.ts";
import { buildReport, periodFor, rangeLabel } from "./report.ts";
import { reportPdf } from "./report-pdf.ts";
import { patientsCsv, patientsPdf, type ExportRow } from "./patient-export.ts";
import { emailReady, emailReport, sendWeeklyReport, WEEKLY_CRON } from "./report-email.ts";
import { dashboardPage } from "./dashboard-views.ts";
import { cleanChannel, cleanDate, cleanSource, sourceReport } from "./sources.ts";
import { earliestDay, gscConfigured, latestDay, resolveRange, seoReport } from "./search-console.ts";
import { seoPage } from "./seo-views.ts";
import { adsEarliest, adsReport, candidates, clicksOnDay, fundsEstimate, hourlyCost, resolveAdsRange, type ClickLine, type FundsEstimate, type FundsSnapshot } from "./google-ads.ts";
import { adsPage, type AdLead } from "./ads-views.ts";
import { cachedJson, reportTtl } from "./cache.ts";
import { numberStatus, registerNumber, sendTest, whatsappSetupPage } from "./whatsapp-admin.ts";
import { MOVE_TABLES, moveStatus, moveStep, movePage } from "./move-db.ts";
import { leavePage, pendingLeaveBanner, type BalanceRow, type LeaveRow } from "./leave-views.ts";
import { billPage, billsListPage, newBillPage, patientBillsCard, type BillItemRow, type BillRow, type DraftLine } from "./billing-views.ts";
import { dateToIstLocal, istDay, istDayRange, istLocalToDate, formatTime } from "./time.ts";
import {
  APPT_SELECT, CONSULTATION, isConsultation, loadAppointment, notifyBooked, notifyCancelled, notifyRescheduled, notifySeriesBooked, notifySeriesCancelled, notifySeriesMoved, runReminders,
  type ApptRow,
} from "./notify.ts";
import { alertCallback, CONSENT_TEXT, corsHeaders, parseCallback, whatsappCallbackAlert } from "./callback.ts";
import { callbackBanner, callbacksPage, type CallbackRow } from "./callback-views.ts";
import {
  appointmentPage, loginPage, messagesPage, newAppointmentPage, patientsPage, schedulePage,
  setupPage, therapistsPage, patientEditPage, therapistEditPage, holidaysPage, patientSummaryPage, SERVICES, consultBanner, type ApptForm, type ConsultState, type NewPatientForm, type CommentRow, type MessageRow, type PatientNote, type PatientProgress, type PatientRow, journey, JOURNEY, type TherapistRow, adMatchPage,
} from "./views.ts";

type AppEnv = { Bindings: Env; Variables: { user: User } };
type C = Context<AppEnv>;

const app = new Hono<AppEnv>();

// --- Security headers and same-origin check for form posts -----------------------------
app.use("*", async (c, next) => {
  if (c.req.method === "POST" && c.req.path !== "/api/callback") { // the website's call-back form posts from vocalzz.com (own CORS rules)
    const origin = c.req.header("origin");
    if (origin && new URL(origin).host !== new URL(c.req.url).host) return c.text("Forbidden", 403);
  }
  await next();
  c.header("X-Frame-Options", "DENY");
  c.header("Referrer-Policy", "same-origin");
  c.header("X-Content-Type-Options", "nosniff");
  if (!c.res.headers.has("Cache-Control")) c.header("Cache-Control", "no-store");
});

// App stylesheet: same on every page, so the browser keeps it instead of downloading it again with each page.
app.get("/app.css", (c) => c.body(APP_CSS, 200, { "Content-Type": "text/css; charset=utf-8", "Cache-Control": "public, max-age=31536000, immutable" }));

// --- Flash messages via a short-lived cookie ---------------------------------------------
type Flash = { type: "ok" | "error"; text: string };
function setFlash(c: C, flash: Flash) {
  setCookie(c, "vz_flash", encodeURIComponent(JSON.stringify(flash)), { path: "/", httpOnly: true, sameSite: "Lax", maxAge: 60 });
}
function takeFlash(c: C): Flash | undefined {
  const raw = getCookie(c, "vz_flash");
  if (!raw) return undefined;
  deleteCookie(c, "vz_flash", { path: "/" });
  try { return JSON.parse(decodeURIComponent(raw)); } catch { return undefined; }
}
const redirectWith = (c: C, to: string, flash: Flash) => { setFlash(c, flash); return c.redirect(to, 303); };

const str = (v: unknown) => (typeof v === "string" ? v.trim() : "");
const isSecure = (c: C) => new URL(c.req.url).protocol === "https:";

// --- Public routes -------------------------------------------------------------------------
async function userCount(env: Env) {
  return (await env.DB.prepare("SELECT COUNT(*) AS n FROM users").first<{ n: number }>())?.n ?? 0;
}

app.get("/setup", async (c) => ((await userCount(c.env)) > 0 ? c.redirect("/login") : c.html(setupPage())));
app.post("/setup", async (c) => {
  if ((await userCount(c.env)) > 0) return c.redirect("/login");
  const f = await c.req.parseBody();
  const login = normalisePhone(str(f.login));
  const password = str(f.password);
  if (!str(f.name) || !login) return c.html(setupPage("Enter your name and a valid 10-digit mobile number."), 400);
  if (password.length < 8) return c.html(setupPage("The password needs at least 8 characters."), 400);
  const { hash, salt } = await hashPassword(password);
  await c.env.DB.prepare("INSERT INTO users (name, login, role, password_hash, password_salt) VALUES (?, ?, 'admin', ?, ?)")
    .bind(str(f.name), login, hash, salt).run();
  return redirectWith(c, "/login", { type: "ok", text: "Admin created. Log in now." });
});

app.get("/login", async (c) => {
  if ((await userCount(c.env)) === 0) return c.redirect("/setup");
  const flash = takeFlash(c);
  return c.html(loginPage(flash?.type === "error" ? flash.text : undefined));
});
app.post("/login", async (c) => {
  const f = await c.req.parseBody();
  const login = normalisePhone(str(f.login));
  const row = login
    ? await c.env.DB.prepare("SELECT id, password_hash, password_salt FROM users WHERE login = ? AND active = 1")
        .bind(login).first<{ id: number; password_hash: string; password_salt: string }>()
    : null;
  if (!row || !(await verifyPassword(str(f.password), row.password_hash, row.password_salt))) {
    return c.html(loginPage("Wrong phone number or password."), 401);
  }
  const token = await createSession(c.env.DB, row.id);
  setCookie(c, SESSION_COOKIE, token, { path: "/", httpOnly: true, sameSite: "Lax", secure: isSecure(c), maxAge: SESSION_MAX_AGE });
  return c.redirect("/", 303);
});

// --- Website "Request a call back" form (public; vocalzz.com only) ---------------------------------
app.options("/api/callback", (c) => c.body(null, 204, corsHeaders(c.req.header("origin"))));
app.post("/api/callback", async (c) => {
  const cors = corsHeaders(c.req.header("origin"));
  const reply = (body: object, status: 200 | 400 | 403 | 429) => c.json(body, status, cors);
  if (!cors["Access-Control-Allow-Origin"]) return reply({ ok: false, error: "Not allowed" }, 403);
  let body: Record<string, unknown> = {};
  try { body = (await c.req.json()) as Record<string, unknown>; } catch { return reply({ ok: false, error: "Bad request" }, 400); }
  const parsed = parseCallback(body);
  if (!parsed.ok) return parsed.spam ? reply({ ok: true }, 200) : reply({ ok: false, error: parsed.error }, 400);
  const d = parsed.data;
  const db = c.env.DB;
  const [dup, recent] = await db.batch([
    db.prepare("SELECT COUNT(*) AS n FROM callback_requests WHERE phone = ? AND created_at >= datetime('now', '-30 minutes')").bind(d.phone),
    db.prepare("SELECT COUNT(*) AS n FROM callback_requests WHERE created_at >= datetime('now', '-1 hour')"),
  ]);
  if (((dup.results?.[0] as { n: number } | undefined)?.n ?? 0) > 0) return reply({ ok: true }, 200); // same number again: already on the list
  if (((recent.results?.[0] as { n: number } | undefined)?.n ?? 0) >= 30) return reply({ ok: false, error: "Too many requests right now. Please WhatsApp us instead." }, 429);
  await db.prepare("INSERT INTO callback_requests (phone, topic, best_time, page, from_ad, gclid, consent_text) VALUES (?, ?, ?, ?, ?, ?, ?)")
    .bind(d.phone, d.topic, d.best_time, d.page, d.from_ad, d.gclid, CONSENT_TEXT).run();
  const alerts = Promise.all([alertCallback(c.env), whatsappCallbackAlert(c.env, d)]);
  try { c.executionCtx.waitUntil(alerts); } catch { await alerts; }
  return reply({ ok: true }, 200);
});

// Server time per request, so slow pages can be told apart from slow networks (browser dev tools → Network → Timing).
app.use("*", async (c, next) => {
  const t0 = Date.now();
  await next();
  try { c.res.headers.set("Server-Timing", `app;dur=${Date.now() - t0}`); } catch { /* immutable response */ }
});

// --- Everything below needs a login ----------------------------------------------------------
app.use("*", async (c, next) => {
  const user = await userForSession(c.env.DB, getCookie(c, SESSION_COOKIE));
  if (!user) return c.redirect("/login");
  c.set("user", user);
  await next();
});
const adminOnly = async (c: C, next: () => Promise<void>) => {
  if (c.get("user").role !== "admin") return c.text("Only the clinic admin can do this.", 403);
  await next();
};

app.post("/logout", async (c) => {
  const token = getCookie(c, SESSION_COOKIE);
  if (token) await deleteSession(c.env.DB, token);
  deleteCookie(c, SESSION_COOKIE, { path: "/" });
  return c.redirect("/login", 303);
});

// --- Schedule -----------------------------------------------------------------------------------
const therapistStmt = (env: Env) => env.DB.prepare(
  `SELECT t.*, EXISTS(SELECT 1 FROM users u WHERE u.therapist_id = t.id AND u.active = 1) AS has_login
     FROM therapists t ORDER BY t.active DESC, t.name`,
);
async function therapistList(env: Env) {
  return (await therapistStmt(env).all<TherapistRow>()).results;
}

app.get("/", async (c) => {
  const user = c.get("user");
  const isAdmin = user.role === "admin";
  const today = istDay(new Date());
  const win = weekWindow(today, c.req.query("day"), c.req.query("start"));
  const from = istDayRange(win.days[0])!.start, to = istDayRange(win.days[6])!.end;
  const db = c.env.DB;
  // Everything the schedule needs goes to the database in ONE round trip (a batch), not one trip per query.
  // The whole week is loaded, so switching days within the week happens on the phone without a reload.
  const stmts = [
    db.prepare(`${APPT_SELECT} WHERE a.start_utc >= ? AND a.start_utc < ? ORDER BY a.start_utc`).bind(from.toISOString(), to.toISOString()),
    db.prepare("SELECT day, name FROM holidays WHERE day >= ? AND day <= ?").bind(win.days[0], win.days[6]),
    therapistStmt(c.env),
    db.prepare("SELECT therapist_id, start_day, end_day FROM leave_requests WHERE status = 'approved' AND start_day <= ? AND end_day >= ?").bind(win.days[6], win.days[0]),
    ...(isAdmin ? [
      db.prepare("SELECT COUNT(*) AS n FROM leave_requests WHERE status = 'pending'"),
      db.prepare(`SELECT COUNT(*) AS n FROM messages m JOIN appointments a ON a.id = m.appointment_id WHERE ${PENDING_WHERE}`).bind(...pendingArgs()),
      followUpsStmt(c.env),
      consultsToBookStmt(c.env),
      db.prepare("SELECT COUNT(*) AS n FROM callback_requests WHERE status = 'new'"),
    ] : [
      db.prepare(`SELECT d.title FROM policy_docs d WHERE d.archived_at IS NULL
         AND NOT EXISTS (SELECT 1 FROM policy_acks a WHERE a.doc_id = d.id AND a.user_id = ?) ORDER BY d.title`).bind(user.id),
    ]),
  ];
  const out = await db.batch(stmts);
  const rows = <T>(i: number) => (out[i].results ?? []) as T[];
  const appts = rows<ApptRow>(0);
  const holidayOf = new Map(rows<{ day: string; name: string }>(1).map((h) => [h.day, h.name]));
  const allTherapists = rows<TherapistRow>(2);
  const leaves = rows<{ therapist_id: number; start_day: string; end_day: string }>(3);

  const mineOnly = user.role === "therapist" && c.req.query("mine") === "1";
  const mine = mineOnly ? appts.filter((a) => a.therapist_id === user.therapist_id) : appts;
  const days = win.days.map((d) => {
    const dayAppts = appts.filter((a) => istDay(new Date(a.start_utc)) === d);
    return {
      day: d,
      appts: dayAppts,
      therapists: allTherapists.filter((t) => t.active || dayAppts.some((a) => a.therapist_id === t.id)),
      onLeave: new Set(leaves.filter((l) => l.start_day <= d && l.end_day >= d).map((l) => l.therapist_id)),
    };
  });
  const chips = win.days.map((d) => ({ day: d, booked: mine.filter((a) => a.status === "booked" && istDay(new Date(a.start_utc)) === d).length, holiday: holidayOf.get(d) }));
  const banner = isAdmin
    ? html`${callbackBanner(rows<{ n: number }>(8)[0]?.n ?? 0)}${pendingLeaveBanner(rows<{ n: number }>(4)[0]?.n ?? 0)}${consultBanner(rows<{ name: string }>(7).map((r) => r.name))}`
    : unreadPoliciesBanner(rows<{ title: string }>(4).map((u) => u.title));
  return c.html(schedulePage(user, win, chips, today, days, takeFlash(c), isAdmin ? rows<{ n: number }>(5)[0]?.n ?? 0 : 0, mineOnly,
    isAdmin ? followUpsFrom(rows(6)) : [], banner));
});

// --- Appointments ------------------------------------------------------------------------------
async function patientList(env: Env, q = "") {
  const like = `%${q}%`;
  const { results } = await env.DB.prepare(
    `SELECT * FROM patients WHERE ? = '' OR name LIKE ? OR guardian_name LIKE ? OR phone LIKE ? ORDER BY name LIMIT 500`,
  ).bind(q, like, like, like).all<PatientRow>();
  return results;
}

/** New patients start with a consultation; other sessions wait until it is confirmed. */
function consultationGate(p: { name: string; stage: string; hold_status?: string | null }, service: string): string | null {
  if (p.stage === "closed") return `${p.name} is marked "Not going ahead". Change their status on the Patients page first.`;
  if (service === CONSULTATION) return null;
  if (p.hold_status === "talking" || p.hold_status === "hold") return `${p.name} is marked "${p.hold_status === "hold" ? "Follow up" : "In talks"}": only a consultation can be booked. Change their status to Active to book sessions.`;
  if (p.stage === "consultation") return `${p.name} is a new patient. Book their consultation first. Regular sessions open up once the consultation is confirmed (the "Confirmed: book therapy sessions" button on the consultation).`;
  return null;
}

/** New patients with no upcoming consultation booked. */
const consultsToBookStmt = (env: Env) => env.DB.prepare(
  `SELECT p.name FROM patients p WHERE p.stage = 'consultation' AND (p.hold_status IS NULL OR p.hold_status = 'talking')
     AND NOT EXISTS (SELECT 1 FROM appointments a WHERE a.patient_id = p.id AND a.service = ? AND a.status IN ('booked','completed'))
   ORDER BY p.id DESC LIMIT 20`,
).bind(CONSULTATION);

/** For the Patients list: each new patient's next booked consultation, or null when none is booked. */
async function consultStates(env: Env): Promise<ConsultState> {
  const { results } = await env.DB.prepare(
    `SELECT p.id, (SELECT MIN(a.start_utc) FROM appointments a WHERE a.patient_id = p.id AND a.service = ? AND a.status = 'booked') AS next_at
       FROM patients p WHERE p.stage = 'consultation'`,
  ).bind(CONSULTATION).all<{ id: number; next_at: string | null }>();
  return new Map(results.map((r) => [r.id, r.next_at]));
}

/** Validates the form and returns the slot, or an error message. */
async function validateSlot(env: Env, f: ApptForm, excludeId?: number) {
  const start = istLocalToDate(f.start ?? "");
  const durationMin = Number(f.duration);
  const extraMin = Number(f.extra ?? 0);
  const therapistId = Number(f.therapist_id);
  if (!start) return { error: "Choose a date and a time." };
  if (start.getUTCMinutes() % 5 !== 0) return { error: "Choose a time in 5-minute steps, like 11:00, 11:05 or 11:10." };
  if (!Number.isInteger(durationMin) || durationMin < 15 || durationMin > 180) return { error: "Length must be 15 to 180 minutes." };
  if (![0, 10, 15].includes(extraMin)) return { error: "Extra time must be none, +10 or +15 minutes." };
  if (!SERVICES.includes(f.service ?? "")) return { error: "Choose a therapy." };
  const therapist = await env.DB.prepare("SELECT id, active FROM therapists WHERE id = ?").bind(therapistId).first<{ id: number; active: number }>();
  if (!therapist?.active) return { error: "Choose an active therapist." };
  if (start.getTime() < Date.now() - 5 * 60_000) return { error: "That time is in the past." };
  const holiday = await env.DB.prepare("SELECT name FROM holidays WHERE day = ?").bind(istDay(start)).first<{ name: string }>();
  if (holiday) return { error: `The clinic is closed on ${shortDay(istDay(start))} (${holiday.name}).` };
  const onLeave = await env.DB.prepare(
    "SELECT t.name FROM leave_requests l JOIN therapists t ON t.id = l.therapist_id WHERE l.therapist_id = ? AND l.status = 'approved' AND ? BETWEEN l.start_day AND l.end_day",
  ).bind(therapistId, istDay(start)).first<{ name: string }>();
  if (onLeave) return { error: `${onLeave.name} is on leave on ${shortDay(istDay(start))}.` };

  const slot: Slot = { id: excludeId, start, durationMin, extraMin };
  const hoursError = checkClinicHours(slot, Number(env.OPEN_HOUR), Number(env.CLOSE_HOUR));
  if (hoursError) return { error: hoursError };

  // Look at booked appointments for this therapist or patient within 4 hours either side.
  const from = new Date(start.getTime() - 4 * 3_600_000).toISOString();
  const to = new Date(start.getTime() + 4 * 3_600_000).toISOString();
  const { results } = await env.DB.prepare(
    `${APPT_SELECT} WHERE a.status = 'booked' AND a.start_utc > ? AND a.start_utc < ? AND (a.therapist_id = ? OR a.patient_id = ?)`,
  ).bind(from, to, therapistId, Number(f.patient_id)).all<ApptRow>();
  const clashes = findClashes(slot, results.map((a) => ({
    ...a, start: new Date(a.start_utc), durationMin: a.duration_min, extraMin: a.extra_min,
  })));
  if (clashes.length) {
    const x = clashes[0];
    const who = x.therapist_id === therapistId ? `${x.therapist_name} already has ${x.patient_name}` : `${x.patient_name} already has a session with ${x.therapist_name}`;
    return { error: `Time clash: ${who} at ${formatTime(x.start)}.` };
  }
  return { slot, therapistId, service: f.service!, notes: (f.notes ?? "").slice(0, 200) };
}

const formFrom = (f: Record<string, unknown>): ApptForm => ({
  patient_id: str(f.patient_id), therapist_id: str(f.therapist_id), service: str(f.service),
  start: str(f.start) || (str(f.date) && str(f.time) ? `${str(f.date)}T${str(f.time)}` : ""), duration: str(f.duration), extra: str(f.extra) || "0", notes: str(f.notes),
  repeat: str(f.repeat), repeat_until: str(f.repeat_until), repeat_until_date: str(f.repeat_until_date),
  repeat_days: (Array.isArray(f.repeat_days) ? f.repeat_days : f.repeat_days ? [f.repeat_days] : []).map((v) => String(v)).filter((v) => /^[0-6]$/.test(v)),
});

app.get("/appointments/new", async (c) => {
  const form: ApptForm = { patient_id: c.req.query("patient_id") };
  return c.html(newAppointmentPage(c.get("user"), await patientList(c.env), await therapistList(c.env), Number(c.env.DEFAULT_DURATION_MIN), form, undefined, consultMin(c.env), takeFlash(c)));
});

app.post("/appointments", async (c) => {
  const user = c.get("user");
  const form = formFrom(await c.req.parseBody({ all: true }));
  // Therapists can only book sessions for themselves.
  if (user.role === "therapist") form.therapist_id = String(user.therapist_id);
  const fail = async (msg: string) =>
    c.html(newAppointmentPage(c.get("user"), await patientList(c.env), await therapistList(c.env), Number(c.env.DEFAULT_DURATION_MIN), form, msg, consultMin(c.env)), 400);
  const patient = await c.env.DB.prepare("SELECT id, name, stage, hold_status FROM patients WHERE id = ?").bind(Number(form.patient_id)).first<{ id: number; name: string; stage: string; hold_status: string | null }>();
  if (!patient) return fail("Choose a patient.");
  const stageError = consultationGate(patient, form.service ?? "");
  if (stageError) return fail(stageError);
  const v = await validateSlot(c.env, form);
  if ("error" in v) return fail(v.error!);
  if (form.repeat === "1") {
    if (form.service === CONSULTATION) return fail("A consultation is a single visit. Untick \"Repeat every week\".");
    return bookSeries(c, form, v, fail);
  }
  const res = await c.env.DB.prepare(
    `INSERT INTO appointments (patient_id, therapist_id, service, start_utc, duration_min, extra_min, notes, created_by)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(Number(form.patient_id), v.therapistId, v.service, v.slot.start.toISOString(), v.slot.durationMin, v.slot.extraMin, v.notes || null, c.get("user").id).run();
  const appt = (await loadAppointment(c.env, Number(res.meta.last_row_id)))!;
  // A therapist who books their own session does not need a WhatsApp message about it.
  await notifyBooked(c.env, appt, { skipTherapist: user.role === "therapist" });
  return redirectWith(c, `/appointments/${appt.id}`, { type: "ok", text: "Booked. WhatsApp messages are ready for the patient and therapist." });
});

type SlotOk = { slot: Slot; therapistId: number; service: string; notes: string };

/** Books the first session plus weekly repeats; dates that fail validation are skipped and reported. */
/** Creates one session per day (same time and details), skipping days that fail validation. */
async function createSessions(c: C, form: ApptForm, days: string[], time: string, seriesId: string, first?: { day: string; v: SlotOk }) {
  const user = c.get("user");
  const ids: number[] = [];
  const skipped: string[] = [];
  for (const day of days) {
    const v = first && day === first.day ? first.v : await validateSlot(c.env, { ...form, start: `${day}T${time}` });
    if ("error" in v) { skipped.push(`${shortDay(day)} (${v.error!.replace(/\.$/, "")})`); continue; }
    const ok = v as SlotOk;
    const res = await c.env.DB.prepare(
      `INSERT INTO appointments (patient_id, therapist_id, service, start_utc, duration_min, extra_min, notes, created_by, series_id)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    ).bind(Number(form.patient_id), ok.therapistId, ok.service, ok.slot.start.toISOString(), ok.slot.durationMin, ok.slot.extraMin, ok.notes || null, user.id, seriesId).run();
    ids.push(Number(res.meta.last_row_id));
  }
  const appts = (await Promise.all(ids.map((id) => loadAppointment(c.env, id)))).filter((a): a is ApptRow => !!a);
  return { appts, skipped };
}

const skippedNote = (skipped: string[]) =>
  skipped.length ? ` Skipped ${skipped.length}: ${skipped.slice(0, 3).join("; ")}${skipped.length > 3 ? "; …" : ""}.` : "";

/** Books the first session plus weekly repeats; dates that fail validation are skipped and reported. */
async function bookSeries(c: C, form: ApptForm, first: SlotOk, fail: (msg: string) => Promise<Response>) {
  const user = c.get("user");
  const firstDay = (form.start ?? "").slice(0, 10), time = (form.start ?? "").slice(11, 16);
  const until = (["month_end", "4w", "8w", "date"].includes(form.repeat_until ?? "") ? form.repeat_until : "month_end") as RepeatUntil;
  const lastDay = seriesEnd(firstDay, until, form.repeat_until_date);
  if (!lastDay) return fail("Choose a last date between the first session and 6 months later.");
  const weekdays = (form.repeat_days ?? []).map(Number);
  if (weekdays.length === 0) return fail("Tick at least one day to repeat on.");
  const days = seriesDays(firstDay, weekdays, lastDay);

  const { appts, skipped } = await createSessions(c, form, days, time, crypto.randomUUID(), { day: firstDay, v: first });
  if (appts.length === 1) await c.env.DB.prepare("UPDATE appointments SET series_id = NULL WHERE id = ?").bind(appts[0].id).run();
  if (appts.length > 1) await notifySeriesBooked(c.env, appts, { skipTherapist: user.role === "therapist" });
  else await notifyBooked(c.env, appts[0], { skipTherapist: user.role === "therapist" });
  const capped = days.length >= MAX_SERIES ? ` (limit of ${MAX_SERIES} per series)` : "";
  return redirectWith(c, `/appointments/${appts[0].id}`, {
    type: skipped.length ? "error" : "ok",
    text: `Booked ${appts.length} weekly session${appts.length === 1 ? "" : "s"}${capped}. One WhatsApp message lists all dates.${skippedNote(skipped)}`.slice(0, 600),
  });
}

async function seriesSessions(env: Env, seriesId: string) {
  const { results } = await env.DB.prepare(`${APPT_SELECT} WHERE a.series_id = ? AND a.status != 'cancelled' ORDER BY a.start_utc`)
    .bind(seriesId).all<ApptRow>();
  return results;
}

async function seriesInfo(env: Env, appt: ApptRow) {
  if (!appt.series_id) return null;
  const all = await seriesSessions(env, appt.series_id);
  if (all.length < 2) return null;
  const later = all.filter((a) => a.status === "booked" && a.start_utc > appt.start_utc).length;
  const lastDay = istDay(new Date(all.at(-1)!.start_utc));
  return { total: all.length, later, nextMonth: monthLabel(lastDay, 1) };
}

async function loadForUser(c: C): Promise<ApptRow | null> {
  const appt = await loadAppointment(c.env, Number(c.req.param("id")));
  const user = c.get("user");
  return appt; // everyone logged in can view; changes are checked per action
}
const canMark = (user: User, appt: ApptRow) => user.role === "admin" || appt.therapist_id === user.therapist_id;

app.get("/appointments/:id", async (c) => {
  const appt = await loadForUser(c);
  if (!appt) return c.notFound();
  const { results } = await c.env.DB.prepare(`${MSG_SELECT} WHERE m.appointment_id = ? ORDER BY m.id DESC`).bind(appt.id).all<MessageRow>();
  const { results: comments } = await c.env.DB.prepare(
    `SELECT k.id, k.body, k.created_at, u.name AS author, u.role FROM appointment_comments k JOIN users u ON u.id = k.user_id
      WHERE k.appointment_id = ? ORDER BY k.id`,
  ).bind(appt.id).all<CommentRow>();
  const booker = await c.env.DB.prepare("SELECT u.name FROM appointments a JOIN users u ON u.id = a.created_by WHERE a.id = ?").bind(appt.id).first<{ name: string }>();
  const user = c.get("user");
  return c.html(appointmentPage(user, appt, user.role === "admin" ? results : [], await therapistList(c.env), Number(c.env.DEFAULT_DURATION_MIN), comments, booker?.name ?? null, await seriesInfo(c.env, appt), takeFlash(c)));
});

app.post("/appointments/:id/comments", async (c) => {
  const appt = await loadForUser(c);
  if (!appt) return c.notFound();
  const body = str((await c.req.parseBody()).body).slice(0, 500);
  if (!body) return redirectWith(c, `/appointments/${appt.id}`, { type: "error", text: "Write a comment first." });
  await c.env.DB.prepare("INSERT INTO appointment_comments (appointment_id, user_id, body) VALUES (?, ?, ?)").bind(appt.id, c.get("user").id, body).run();
  return redirectWith(c, `/appointments/${appt.id}`, { type: "ok", text: "Comment added." });
});

app.post("/appointments/:id/status", async (c) => {
  const appt = await loadForUser(c);
  if (!appt) return c.notFound();
  if (!canMark(c.get("user"), appt)) return c.text("Only the clinic admin or this session's therapist can do this.", 403);
  const status = str((await c.req.parseBody()).status);
  if (!["completed", "no_show"].includes(status) || appt.status !== "booked") return c.redirect(`/appointments/${appt.id}`, 303);
  await c.env.DB.prepare("UPDATE appointments SET status = ? WHERE id = ?").bind(status, appt.id).run();
  return redirectWith(c, `/appointments/${appt.id}`, { type: "ok", text: status === "completed" ? "Marked completed." : "Marked as no-show." });
});

app.post("/appointments/:id/cancel", adminOnly, async (c) => {
  const appt = await loadForUser(c);
  if (!appt) return c.notFound();
  if (appt.status !== "booked") return c.redirect(`/appointments/${appt.id}`, 303);
  const body = await c.req.parseBody();
  const reason = str(body.reason).slice(0, 200);
  const now = new Date().toISOString();
  if (str(body.scope) === "following" && appt.series_id) {
    const { results } = await c.env.DB.prepare(`${APPT_SELECT} WHERE a.series_id = ? AND a.status = 'booked' AND a.start_utc >= ? ORDER BY a.start_utc`)
      .bind(appt.series_id, appt.start_utc).all<ApptRow>();
    await c.env.DB.batch(results.map((a) => c.env.DB.prepare("UPDATE appointments SET status = 'cancelled', cancelled_at = ?, cancel_reason = ? WHERE id = ?").bind(now, reason || null, a.id)));
    if (results.length > 1) await notifySeriesCancelled(c.env, results); else await notifyCancelled(c.env, appt);
    return redirectWith(c, `/appointments/${appt.id}`, { type: "ok", text: `Cancelled ${results.length} session${results.length === 1 ? "" : "s"}. One WhatsApp message lists all cancelled dates.` });
  }
  await c.env.DB.prepare("UPDATE appointments SET status = 'cancelled', cancelled_at = ?, cancel_reason = ? WHERE id = ?")
    .bind(now, reason || null, appt.id).run();
  await notifyCancelled(c.env, appt);
  return redirectWith(c, `/appointments/${appt.id}`, { type: "ok", text: "Cancelled. WhatsApp messages are ready for the patient and therapist." });
});

// Repeat a weekly series for the calendar month after its last session (same days, time and details).
app.post("/appointments/:id/continue", async (c) => {
  const appt = await loadForUser(c);
  if (!appt || !appt.series_id) return c.notFound();
  if (!canMark(c.get("user"), appt)) return c.text("Only the clinic admin or this session's therapist can do this.", 403);
  const all = await seriesSessions(c.env, appt.series_id);
  const last = all.at(-1)!;
  const lastStart = new Date(last.start_utc);
  const weekdays = [...new Set(all.map((a) => weekday(istDay(new Date(a.start_utc)))))];
  const days = nextMonthDays(istDay(lastStart), weekdays);
  const label = monthLabel(istDay(lastStart), 1);
  const time = dateToIstLocal(lastStart).slice(11, 16);
  const form: ApptForm = {
    patient_id: String(last.patient_id), therapist_id: String(last.therapist_id), service: last.service,
    duration: String(last.duration_min), extra: String(last.extra_min), notes: last.notes ?? "",
  };
  const { appts, skipped } = await createSessions(c, form, days, time, appt.series_id);
  if (appts.length === 0) return redirectWith(c, `/appointments/${appt.id}`, { type: "error", text: `No sessions could be booked in ${label}.${skippedNote(skipped)}`.slice(0, 600) });
  await notifySeriesBooked(c.env, appts, { skipTherapist: c.get("user").role === "therapist" });
  return redirectWith(c, `/appointments/${appts[0].id}`, {
    type: skipped.length ? "error" : "ok",
    text: `Continued for ${label}: ${appts.length} session${appts.length === 1 ? "" : "s"} booked. One WhatsApp message lists all dates.${skippedNote(skipped)}`.slice(0, 600),
  });
});

app.post("/appointments/:id/reschedule", adminOnly, async (c) => {
  const appt = await loadForUser(c);
  if (!appt) return c.notFound();
  if (appt.status !== "booked") return c.redirect(`/appointments/${appt.id}`, 303);
  const body = await c.req.parseBody();
  const form = { ...formFrom(body), patient_id: String(appt.patient_id) };
  const stageError = consultationGate({ name: appt.patient_name, stage: appt.patient_stage ?? "active", hold_status: appt.patient_hold }, form.service ?? "");
  if (stageError) return redirectWith(c, `/appointments/${appt.id}`, { type: "error", text: stageError });
  const v = await validateSlot(c.env, form, appt.id);
  if ("error" in v) return redirectWith(c, `/appointments/${appt.id}`, { type: "error", text: v.error! });
  if (str(body.scope) === "following" && appt.series_id) return moveSeries(c, appt, form, v);
  const changedTime = v.slot.start.toISOString() !== new Date(appt.start_utc).toISOString();
  const changedTherapist = v.therapistId !== appt.therapist_id;
  // A new time means the reminders have to be sent again.
  await c.env.DB.prepare(
    `UPDATE appointments SET therapist_id = ?, service = ?, start_utc = ?, duration_min = ?, extra_min = ?, notes = ?,
       created_at = CASE WHEN ? THEN ? ELSE created_at END,
       reminder_24h_sent_at = CASE WHEN ? THEN NULL ELSE reminder_24h_sent_at END,
       reminder_2h_sent_at = CASE WHEN ? THEN NULL ELSE reminder_2h_sent_at END
     WHERE id = ?`,
  ).bind(v.therapistId, v.service, v.slot.start.toISOString(), v.slot.durationMin, v.slot.extraMin, v.notes || null,
    changedTime ? 1 : 0, new Date().toISOString(), changedTime ? 1 : 0, changedTime ? 1 : 0, appt.id).run();
  const updated = (await loadAppointment(c.env, appt.id))!;
  if (changedTime || changedTherapist) {
    await notifyRescheduled(c.env, updated, new Date(appt.start_utc), changedTherapist ? appt.therapist_phone : null);
    return redirectWith(c, `/appointments/${appt.id}`, { type: "ok", text: "Saved. WhatsApp messages are ready for the patient and therapist." });
  }
  return redirectWith(c, `/appointments/${appt.id}`, { type: "ok", text: "Saved. Time and therapist did not change, so no messages were sent." });
});

/** Moves this and all later booked sessions of a series by the same shift; new therapist/details apply to all. */
async function moveSeries(c: C, appt: ApptRow, form: ApptForm, first: SlotOk) {
  const shiftMs = first.slot.start.getTime() - new Date(appt.start_utc).getTime();
  const { results: sessions } = await c.env.DB.prepare(
    `${APPT_SELECT} WHERE a.series_id = ? AND a.status = 'booked' AND a.start_utc >= ? ORDER BY a.start_utc`,
  ).bind(appt.series_id, appt.start_utc).all<ApptRow>();
  const now = new Date().toISOString();
  const moved: number[] = [];
  const before: ApptRow[] = [];
  const skipped: string[] = [];
  for (const s of sessions) {
    const newStart = new Date(new Date(s.start_utc).getTime() + shiftMs);
    const v = s.id === appt.id ? first : await validateSlot(c.env, { ...form, start: dateToIstLocal(newStart) }, s.id);
    if ("error" in v) { skipped.push(`${shortDay(istDay(new Date(s.start_utc)))} (${v.error!.replace(/\.$/, "")})`); continue; }
    const ok = v as SlotOk;
    await c.env.DB.prepare(
      `UPDATE appointments SET therapist_id = ?, service = ?, start_utc = ?, duration_min = ?, extra_min = ?, notes = ?,
         created_at = ?, reminder_24h_sent_at = NULL, reminder_2h_sent_at = NULL WHERE id = ?`,
    ).bind(ok.therapistId, ok.service, ok.slot.start.toISOString(), ok.slot.durationMin, ok.slot.extraMin, ok.notes || null, now, s.id).run();
    moved.push(s.id);
    before.push(s);
  }
  const updated = (await Promise.all(moved.map((id) => loadAppointment(c.env, id)))).filter((a): a is ApptRow => !!a);
  const changedTherapist = first.therapistId !== appt.therapist_id;
  if (updated.length) await notifySeriesMoved(c.env, updated, before, changedTherapist ? appt.therapist_phone : null);
  return redirectWith(c, `/appointments/${appt.id}`, {
    type: skipped.length ? "error" : "ok",
    text: `Moved ${updated.length} session${updated.length === 1 ? "" : "s"}. One WhatsApp message lists the new times.${skipped.length ? ` Not moved (kept at the old time): ${skipped.slice(0, 3).join("; ")}${skipped.length > 3 ? "; …" : ""}.` : ""}`.slice(0, 600),
  });
}

// --- Policies (staff only) -------------------------------------------------------------------------
const POLICY_COLS = "id, title, version, filename, size, uploaded_at, archived_at";

app.get("/policies", async (c) => {
  const { results: docs } = await c.env.DB.prepare(`SELECT ${POLICY_COLS} FROM policy_docs WHERE archived_at IS NULL ORDER BY title`).all<PolicyDoc>();
  const { results: acks } = await c.env.DB.prepare(
    "SELECT doc_id, user_id, acked_at FROM policy_acks WHERE doc_id IN (SELECT id FROM policy_docs WHERE archived_at IS NULL)",
  ).all<AckRow>();
  const isAdmin = c.get("user").role === "admin";
  const staff = isAdmin ? (await c.env.DB.prepare(
    "SELECT u.id, t.name FROM users u JOIN therapists t ON t.id = u.therapist_id WHERE u.active = 1 AND t.deleted_at IS NULL ORDER BY t.name",
  ).all<StaffRow>()).results : [];
  const archived = isAdmin ? (await c.env.DB.prepare(`SELECT ${POLICY_COLS} FROM policy_docs WHERE archived_at IS NOT NULL ORDER BY title, version DESC LIMIT 50`).all<PolicyDoc>()).results : [];
  return c.html(policiesPage(c.get("user"), docs, acks, staff, archived, takeFlash(c)));
});

app.get("/policies/:id/file", async (c) => {
  const d = await c.env.DB.prepare("SELECT filename, data_b64 FROM policy_docs WHERE id = ?").bind(Number(c.req.param("id"))).first<{ filename: string; data_b64: string }>();
  if (!d) return c.notFound();
  const safe = d.filename.replace(/[^A-Za-z0-9._ -]/g, "_");
  return new Response(fromBase64(d.data_b64) as Uint8Array<ArrayBuffer>, {
    headers: { "Content-Type": "application/pdf", "Content-Disposition": `inline; filename="${safe}"`, "Cache-Control": "private, no-store", "X-Content-Type-Options": "nosniff" },
  });
});

app.post("/policies", adminOnly, async (c) => {
  const body = await c.req.parseBody();
  const title = str(body.title).slice(0, 100);
  const file = body.file;
  if (!title) return redirectWith(c, "/policies", { type: "error", text: "Give the policy a title." });
  if (!(file instanceof File) || file.size === 0) return redirectWith(c, "/policies", { type: "error", text: "Choose a PDF file to upload." });
  if (file.size > MAX_POLICY_BYTES) return redirectWith(c, "/policies", { type: "error", text: "That file is too large (max 1.4 MB). Export it as a smaller PDF and try again." });
  const bytes = new Uint8Array(await file.arrayBuffer());
  if (!looksLikePdf(bytes)) return redirectWith(c, "/policies", { type: "error", text: "That file isn't a PDF." });
  const prev = await c.env.DB.prepare("SELECT MAX(version) AS v FROM policy_docs WHERE title = ?").bind(title).first<{ v: number | null }>();
  const version = (prev?.v ?? 0) + 1;
  const now = new Date().toISOString();
  await c.env.DB.batch([
    c.env.DB.prepare("UPDATE policy_docs SET archived_at = ? WHERE title = ? AND archived_at IS NULL").bind(now, title),
    c.env.DB.prepare("INSERT INTO policy_docs (title, version, filename, size, data_b64, uploaded_by) VALUES (?, ?, ?, ?, ?, ?)")
      .bind(title, version, (file.name || `${title}.pdf`).slice(0, 120), bytes.length, toBase64(bytes), c.get("user").id),
  ]);
  return redirectWith(c, "/policies", { type: "ok", text: version > 1
    ? `${title} updated to version ${version}. Staff will be asked to confirm it again.`
    : `${title} uploaded. Staff will see it and be asked to confirm.` });
});

app.post("/policies/:id/ack", async (c) => {
  const id = Number(c.req.param("id"));
  const body = await c.req.parseBody();
  const d = await c.env.DB.prepare("SELECT title FROM policy_docs WHERE id = ? AND archived_at IS NULL").bind(id).first<{ title: string }>();
  if (!d) return c.notFound();
  if (str(body.read) !== "1") return redirectWith(c, "/policies", { type: "error", text: "Tick the box to confirm you have read it." });
  await c.env.DB.prepare("INSERT OR IGNORE INTO policy_acks (doc_id, user_id) VALUES (?, ?)").bind(id, c.get("user").id).run();
  return redirectWith(c, "/policies", { type: "ok", text: `Thank you. You confirmed the ${d.title}.` });
});

app.post("/policies/:id/archive", adminOnly, async (c) => {
  await c.env.DB.prepare("UPDATE policy_docs SET archived_at = ? WHERE id = ? AND archived_at IS NULL").bind(new Date().toISOString(), Number(c.req.param("id"))).run();
  return redirectWith(c, "/policies", { type: "ok", text: "Removed from the Policies page. It's kept in the archive." });
});

// --- Leave (HR Policy 2027) --------------------------------------------------------------------------
type LeaveTherapist = TherapistRow & { joined_on: string | null; leave_opening: number };
const LEAVE_SELECT = `SELECT l.*, t.name AS therapist_name FROM leave_requests l JOIN therapists t ON t.id = l.therapist_id`;

async function holidaySet(env: Env, from: string, to: string) {
  const { results } = await env.DB.prepare("SELECT day FROM holidays WHERE day BETWEEN ? AND ?").bind(from, to).all<{ day: string }>();
  return new Set(results.map((r) => r.day));
}

async function balanceFor(env: Env, t: LeaveTherapist, today: string): Promise<BalanceRow> {
  const { results } = await env.DB.prepare("SELECT start_day, days, status FROM leave_requests WHERE therapist_id = ? AND status IN ('approved', 'pending')")
    .bind(t.id).all<{ start_day: string; days: number; status: string }>();
  const b = leaveBalance({ asOf: today, joinedOn: t.joined_on, opening: t.leave_opening ?? 0,
    taken: results.filter((r) => r.status === "approved").map((r) => ({ start: r.start_day, days: r.days })) });
  return { therapist: t, balance: b.balance, taken: b.takenThisYear, credited: b.creditedThisYear, carriedIn: b.carriedIn,
    pending: results.filter((r) => r.status === "pending").reduce((x, r) => x + r.days, 0) };
}

async function withAffected(env: Env, rows: LeaveRow[]) {
  for (const l of rows) {
    if (l.status === "rejected" || l.status === "cancelled") continue;
    const from = istDayRange(l.start_day)!.start.toISOString(), to = istDayRange(l.end_day)!.end.toISOString();
    const { results } = await env.DB.prepare(
      `SELECT a.id, a.start_utc, p.name AS patient_name FROM appointments a JOIN patients p ON p.id = a.patient_id
        WHERE a.therapist_id = ? AND a.status = 'booked' AND a.start_utc >= ? AND a.start_utc < ? ORDER BY a.start_utc`,
    ).bind(l.therapist_id, from, to).all<{ id: number; start_utc: string; patient_name: string }>();
    l.affected = results;
  }
  return rows;
}

app.get("/leave", async (c) => {
  const user = c.get("user");
  const today = istDay(new Date());
  const isAdmin = user.role === "admin";
  const own = isAdmin ? "" : " AND l.therapist_id = ?";
  const bind = (sql: string, ...args: unknown[]) => c.env.DB.prepare(sql).bind(...args, ...(isAdmin ? [] : [user.therapist_id]));
  const pending = (await bind(`${LEAVE_SELECT} WHERE l.status = 'pending'${own} ORDER BY l.start_day`).all<LeaveRow>()).results;
  const upcoming = (await bind(`${LEAVE_SELECT} WHERE l.status = 'approved' AND l.end_day >= ?${own} ORDER BY l.start_day`, today).all<LeaveRow>()).results;
  const past = (await bind(`${LEAVE_SELECT} WHERE (l.status IN ('rejected', 'cancelled') OR (l.status = 'approved' AND l.end_day < ?))${own} ORDER BY l.start_day DESC LIMIT 50`, today).all<LeaveRow>()).results;
  const { results: ts } = await c.env.DB.prepare("SELECT * FROM therapists WHERE deleted_at IS NULL ORDER BY active DESC, name").all<LeaveTherapist>();
  const shown = isAdmin ? ts.filter((t) => t.active) : ts.filter((t) => t.id === user.therapist_id);
  const balances = await Promise.all(shown.map((t) => balanceFor(c.env, t, today)));
  return c.html(leavePage(user, { today, therapists: ts, balances, pending: await withAffected(c.env, pending), upcoming: await withAffected(c.env, upcoming), past }, takeFlash(c)));
});

app.post("/leave", async (c) => {
  const user = c.get("user");
  const f = await c.req.parseBody();
  const isAdmin = user.role === "admin";
  const therapistId = isAdmin ? Number(str(f.therapist_id)) : user.therapist_id;
  const t = therapistId ? await c.env.DB.prepare("SELECT * FROM therapists WHERE id = ? AND deleted_at IS NULL").bind(therapistId).first<LeaveTherapist>() : null;
  if (!t) return redirectWith(c, "/leave", { type: "error", text: isAdmin ? "Choose a therapist." : "Your login isn't linked to a therapist." });
  const start = str(f.start_day), end = str(f.end_day);
  const today = istDay(new Date());
  if (!/^\d{4}-\d{2}-\d{2}$/.test(start) || !/^\d{4}-\d{2}-\d{2}$/.test(end) || end < start) return redirectWith(c, "/leave", { type: "error", text: "Choose a valid date range (the last day can't be before the first)." });
  if (start < today && !isAdmin) return redirectWith(c, "/leave", { type: "error", text: "Leave can't start in the past. Ask the clinic admin to record it." });
  if (end > addDays(start, 60)) return redirectWith(c, "/leave", { type: "error", text: "Leave longer than 60 days: please speak to the clinic admin." });
  const kind = str(f.kind) === "emergency" ? "emergency" : "planned";
  const days = leaveDays(start, end, await holidaySet(c.env, start, end));
  if (days === 0) return redirectWith(c, "/leave", { type: "error", text: "Those dates are only Sundays or clinic holidays: no leave needed." });
  const overlap = await c.env.DB.prepare("SELECT id FROM leave_requests WHERE therapist_id = ? AND status IN ('pending', 'approved') AND start_day <= ? AND end_day >= ?")
    .bind(t.id, end, start).first();
  if (overlap) return redirectWith(c, "/leave", { type: "error", text: "There's already a leave request covering some of these dates." });
  const notice = noticeCheck(start, days, today, kind);
  const approveNow = isAdmin && str(f.approve_now) === "1";
  await c.env.DB.prepare(
    `INSERT INTO leave_requests (therapist_id, start_day, end_day, days, kind, reason, status, short_notice, requested_by, decided_by, decided_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(t.id, start, end, days, kind, str(f.reason).slice(0, 200) || null, approveNow ? "approved" : "pending", notice.ok ? 0 : 1, user.id,
    approveNow ? user.id : null, approveNow ? new Date().toISOString() : null).run();
  const bal = await balanceFor(c.env, t, today);
  const warn = [!notice.ok ? `short notice (policy asks ${notice.required} days, given ${Math.max(notice.given, 0)})` : "",
    bal.balance - (approveNow ? 0 : days) < 0 ? `balance would go below zero, so ${Math.abs(bal.balance - (approveNow ? 0 : days))} day(s) would be unpaid` : ""].filter(Boolean);
  return redirectWith(c, "/leave", { type: warn.length ? "error" : "ok",
    text: `${approveNow ? "Leave added and approved" : "Leave request sent"}: ${days} working day${days === 1 ? "" : "s"}.${warn.length ? " Note: " + warn.join("; ") + "." : ""}${approveNow ? " Check below for sessions to move." : ""}` });
});

app.post("/leave/:id/decide", adminOnly, async (c) => {
  const id = Number(c.req.param("id"));
  const f = await c.req.parseBody();
  const decision = str(f.decision) === "approved" ? "approved" : "rejected";
  await c.env.DB.prepare("UPDATE leave_requests SET status = ?, decided_by = ?, decided_at = ?, decision_note = ? WHERE id = ? AND status = 'pending'")
    .bind(decision, c.get("user").id, new Date().toISOString(), str(f.note).slice(0, 200) || null, id).run();
  return redirectWith(c, "/leave", { type: "ok", text: decision === "approved" ? "Leave approved. Move or cancel any sessions listed under it." : "Leave request rejected." });
});

app.post("/leave/:id/cancel", async (c) => {
  const user = c.get("user");
  const l = await c.env.DB.prepare("SELECT * FROM leave_requests WHERE id = ?").bind(Number(c.req.param("id"))).first<LeaveRow>();
  if (!l || (user.role !== "admin" && l.therapist_id !== user.therapist_id)) return c.notFound();
  if (!(l.status === "pending" || (l.status === "approved" && l.start_day > istDay(new Date())))) return redirectWith(c, "/leave", { type: "error", text: "This leave can no longer be cancelled here." });
  await c.env.DB.prepare("UPDATE leave_requests SET status = 'cancelled', decided_by = ?, decided_at = ? WHERE id = ?").bind(user.id, new Date().toISOString(), l.id).run();
  return redirectWith(c, "/leave", { type: "ok", text: "Leave cancelled. The days are back in the balance." });
});

app.post("/leave/settings/:id", adminOnly, async (c) => {
  const f = await c.req.parseBody();
  const joined = str(f.joined_on);
  const opening = Number(str(f.leave_opening)) || 0;
  await c.env.DB.prepare("UPDATE therapists SET joined_on = ?, leave_opening = ? WHERE id = ?")
    .bind(/^\d{4}-\d{2}-\d{2}$/.test(joined) ? joined : null, Math.max(Math.min(opening, 365), -365), Number(c.req.param("id"))).run();
  return redirectWith(c, "/leave", { type: "ok", text: "Saved." });
});

// --- Billing -------------------------------------------------------------------------------------
const clinicOf = (env: Env) => ({ name: env.CLINIC_NAME, address: env.CLINIC_ADDRESS, phone: env.CLINIC_WHATSAPP, email: env.CLINIC_EMAIL, website: env.CLINIC_WEBSITE });
const monthOk = (m?: string) => (m && /^\d{4}-\d{2}$/.test(m) ? m : "");
const monthRange = (month: string) => ({ from: istDayRange(`${month}-01`)!.start, to: istDayRange(`${addDays(`${month}-01`, 31).slice(0, 7)}-01`)!.start });

app.get("/bills", adminOnly, async (c) => {
  const q = (c.req.query("q") ?? "").trim().slice(0, 60);
  const month = monthOk(c.req.query("month"));
  const like = `%${q}%`;
  const { results } = await c.env.DB.prepare(
    `SELECT * FROM bills WHERE (? = '' OR bill_to_name LIKE ? OR bill_to_guardian LIKE ? OR number LIKE ?) AND (? = '' OR substr(bill_date, 1, 7) = ?)
      ORDER BY bill_date DESC, id DESC LIMIT 200`,
  ).bind(q, like, like, like, month, month).all<BillRow>();
  return c.html(billsListPage(c.get("user"), results, q, month, takeFlash(c)));
});

/** Last rate charged per therapy: this patient's own bills first, then any bill. */
async function lastRates(env: Env, patientId: number) {
  const { results } = await env.DB.prepare(
    `SELECT i.service, i.rate FROM bill_items i JOIN bills b ON b.id = i.bill_id
      WHERE i.service IS NOT NULL AND b.cancelled_at IS NULL ORDER BY (b.patient_id = ?) ASC, b.id ASC`,
  ).bind(patientId).all<{ service: string; rate: number }>();
  const out: Record<string, number> = {};
  for (const r of results) out[r.service] = r.rate; // later rows (own patient, newest) win
  return out;
}

app.get("/bills/new", adminOnly, async (c) => {
  const patientId = Number(c.req.query("patient_id") ?? 0);
  const month = monthOk(c.req.query("month"));
  const includeUnmarked = c.req.query("incl") === "all";
  const lines: DraftLine[] = [];
  let sessionsFound: number | null = null;
  if (patientId && month) {
    const { from, to } = monthRange(month);
    const { results } = await c.env.DB.prepare(
      `SELECT service, start_utc FROM appointments WHERE patient_id = ? AND ${includeUnmarked ? "status IN ('completed', 'booked')" : "status = 'completed'"}
         AND start_utc >= ? AND start_utc < ? ORDER BY start_utc`,
    ).bind(patientId, from.toISOString(), to.toISOString()).all<{ service: string; start_utc: string }>();
    sessionsFound = results.length;
    const groups = new Map<string, string[]>();
    for (const r of results) groups.set(r.service, [...(groups.get(r.service) ?? []), istDay(new Date(r.start_utc))]);
    const monthName = new Date(`${month}-01T00:00:00Z`).toLocaleString("en-GB", { month: "short", year: "numeric", timeZone: "UTC" });
    for (const [service, days] of groups) {
      const last = await c.env.DB.prepare(
        `SELECT i.rate FROM bill_items i JOIN bills b ON b.id = i.bill_id WHERE i.service = ? AND b.cancelled_at IS NULL
          ORDER BY (b.patient_id = ?) DESC, b.id DESC LIMIT 1`,
      ).bind(service, patientId).first<{ rate: number }>();
      lines.push({
        description: `${service}: ${days.length} session${days.length === 1 ? "" : "s"} in ${monthName} (${days.map((d) => Number(d.slice(8, 10))).join(", ")})`,
        service, quantity: String(days.length), rate: last ? String(last.rate) : "",
      });
    }
  }
  return c.html(newBillPage(c.get("user"), await patientList(c.env), {
    patient_id: patientId ? String(patientId) : "", month: month || istDay(new Date()).slice(0, 7), bill_date: istDay(new Date()),
    lines, discount: "", paid: "", payment_mode: "", payment_ref: "", notes: "", sessionsFound,
    includeUnmarked, services: SERVICES, lastRates: await lastRates(c.env, patientId),
  }, takeFlash(c)));
});

app.post("/bills", adminOnly, async (c) => {
  const body = await c.req.parseBody({ all: true });
  const arr = (v: unknown) => (Array.isArray(v) ? v : v === undefined ? [] : [v]).map((x) => String(x));
  const desc = arr(body.desc), svc = arr(body.service), qty = arr(body.qty), rate = arr(body.rate);
  const p = await c.env.DB.prepare("SELECT * FROM patients WHERE id = ?").bind(Number(str(body.patient_id))).first<PatientRow>();
  const back = `/bills/new${p ? `?patient_id=${p.id}` : ""}`;
  if (!p) return redirectWith(c, back, { type: "error", text: "Choose a patient first." });
  const day = str(body.bill_date);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(day)) return redirectWith(c, back, { type: "error", text: "Choose a valid bill date." });
  const t = billTotals(desc.map((d, i) => ({ description: d.slice(0, 160), service: svc[i] || null, quantity: Number(qty[i]) || 0, rate: Number(rate[i]) || 0 })),
    Number(str(body.discount)) || 0, Number(str(body.paid)) || 0);
  if (t.items.length === 0 || t.subtotal <= 0) return redirectWith(c, back, { type: "error", text: "Add at least one line with a description, quantity and rate." });
  const mode = PAYMENT_MODES.includes(str(body.payment_mode)) ? str(body.payment_mode) : null;
  let billId = 0;
  for (let attempt = 0; attempt < 3 && !billId; attempt++) {
    const prefix = `VZ/${nextBillNumber(day, null).split("/")[1]}/`;
    const latest = await c.env.DB.prepare("SELECT number FROM bills WHERE number LIKE ? ORDER BY number DESC LIMIT 1").bind(`${prefix}%`).first<{ number: string }>();
    const number = nextBillNumber(day, latest?.number ?? null);
    try {
      const res = await c.env.DB.prepare(
        `INSERT INTO bills (number, patient_id, bill_date, bill_to_name, bill_to_guardian, bill_to_phone, subtotal, discount, total, paid, payment_mode, payment_ref, notes, created_by)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
      ).bind(number, p.id, day, p.name, p.guardian_name, p.phone, t.subtotal, t.discount, t.total, t.paid, mode,
        str(body.payment_ref).slice(0, 60) || null, str(body.notes).slice(0, 200) || null, c.get("user").id).run();
      billId = Number(res.meta.last_row_id);
    } catch (e) {
      if (!String(e).includes("UNIQUE")) throw e; // another bill took the number: try the next one
    }
  }
  if (!billId) return redirectWith(c, back, { type: "error", text: "Could not create the bill, please try again." });
  await c.env.DB.batch(t.items.map((it, i) => c.env.DB.prepare(
    "INSERT INTO bill_items (bill_id, position, description, service, quantity, rate, amount) VALUES (?, ?, ?, ?, ?, ?, ?)",
  ).bind(billId, i + 1, it.description, it.service ?? null, it.quantity, it.rate, it.amount)));
  return redirectWith(c, `/bills/${billId}`, { type: "ok", text: "Bill created. Tap Download PDF to save or share it." });
});

app.get("/bills/:id", adminOnly, async (c) => {
  const b = await c.env.DB.prepare("SELECT * FROM bills WHERE id = ?").bind(Number(c.req.param("id"))).first<BillRow>();
  if (!b) return c.notFound();
  const { results } = await c.env.DB.prepare("SELECT * FROM bill_items WHERE bill_id = ? ORDER BY position").bind(b.id).all<BillItemRow>();
  return c.html(billPage(c.get("user"), b, results, clinicOf(c.env), takeFlash(c)));
});

app.post("/bills/:id/delete", adminOnly, async (c) => {
  const b = await c.env.DB.prepare("SELECT * FROM bills WHERE id = ?").bind(Number(c.req.param("id"))).first<BillRow>();
  if (!b) return c.notFound();
  const body = await c.req.parseBody();
  if (str(body.understand) !== "1" || str(body.confirm_number).toUpperCase() !== b.number.toUpperCase()) {
    return redirectWith(c, `/bills/${b.id}`, { type: "error", text: "Not deleted: type the bill number exactly and tick the box to confirm." });
  }
  await c.env.DB.batch([
    c.env.DB.prepare("DELETE FROM bill_items WHERE bill_id = ?").bind(b.id),
    c.env.DB.prepare("DELETE FROM bills WHERE id = ?").bind(b.id),
  ]);
  return redirectWith(c, "/bills", { type: "ok", text: `Bill ${b.number} has been deleted permanently.` });
});

app.post("/bills/:id/cancel", adminOnly, async (c) => {
  const id = Number(c.req.param("id"));
  const reason = str((await c.req.parseBody()).reason).slice(0, 200);
  if (!reason) return redirectWith(c, `/bills/${id}`, { type: "error", text: "Give a reason for cancelling." });
  await c.env.DB.prepare("UPDATE bills SET cancelled_at = ?, cancel_reason = ? WHERE id = ? AND cancelled_at IS NULL").bind(new Date().toISOString(), reason, id).run();
  return redirectWith(c, `/bills/${id}`, { type: "ok", text: "Bill cancelled. It stays on record marked CANCELLED." });
});

// --- Holidays ------------------------------------------------------------------------------------
app.get("/holidays", adminOnly, async (c) => {
  const today = istDay(new Date());
  const { results } = await c.env.DB.prepare("SELECT day, name FROM holidays WHERE day >= ? ORDER BY day").bind(today).all<{ day: string; name: string }>();
  const rows = await Promise.all(results.map(async (h) => {
    const r = istDayRange(h.day)!;
    const n = await c.env.DB.prepare("SELECT COUNT(*) AS n FROM appointments WHERE status = 'booked' AND start_utc >= ? AND start_utc < ?")
      .bind(r.start.toISOString(), r.end.toISOString()).first<{ n: number }>();
    return { ...h, booked: n?.n ?? 0 };
  }));
  return c.html(holidaysPage(c.get("user"), rows, today, takeFlash(c)));
});

app.post("/holidays", adminOnly, async (c) => {
  const f = await c.req.parseBody();
  const day = str(f.day), name = str(f.name).slice(0, 60) || "Clinic holiday";
  if (!/^\d{4}-\d{2}-\d{2}$/.test(day) || day < istDay(new Date())) return redirectWith(c, "/holidays", { type: "error", text: "Choose today or a future date." });
  await c.env.DB.prepare("INSERT INTO holidays (day, name) VALUES (?, ?) ON CONFLICT(day) DO UPDATE SET name = excluded.name").bind(day, name).run();
  const r = istDayRange(day)!;
  const n = await c.env.DB.prepare("SELECT COUNT(*) AS n FROM appointments WHERE status = 'booked' AND start_utc >= ? AND start_utc < ?")
    .bind(r.start.toISOString(), r.end.toISOString()).first<{ n: number }>();
  const warn = n?.n ? ` ${n.n} session${n.n === 1 ? " is" : "s are"} already booked that day: open the day to cancel or move ${n.n === 1 ? "it" : "them"}.` : "";
  return redirectWith(c, "/holidays", { type: warn ? "error" : "ok", text: `${shortDay(day)} marked as closed (${name}). New bookings and repeats will skip it.${warn}` });
});

app.post("/holidays/:day/delete", adminOnly, async (c) => {
  await c.env.DB.prepare("DELETE FROM holidays WHERE day = ?").bind(c.req.param("day")).run();
  return redirectWith(c, "/holidays", { type: "ok", text: "Holiday removed. That day is open for bookings again." });
});

// --- Follow-ups for missed sessions -----------------------------------------------------------------
type FollowUpRow = { patient_id: number; status: string; start_utc: string; name: string; guardian_name: string | null; followed_up_at: string | null };
// Only the last 90 days matter for a "missed in a row" streak, which keeps this query small as history grows.
const followUpsStmt = (env: Env) => env.DB.prepare(
  `SELECT a.patient_id, a.status, a.start_utc, p.name, p.guardian_name, p.followed_up_at
     FROM appointments a JOIN patients p ON p.id = a.patient_id
    WHERE a.status IN ('completed', 'no_show') AND a.start_utc < ? AND a.start_utc > ?
    ORDER BY a.patient_id, a.start_utc DESC`,
).bind(new Date().toISOString(), new Date(Date.now() - 90 * 86_400_000).toISOString());
async function followUps(env: Env) {
  return followUpsFrom((await followUpsStmt(env).all<FollowUpRow>()).results);
}
function followUpsFrom(results: FollowUpRow[]) {
  const byPatient = new Map<number, typeof results>();
  for (const r of results) byPatient.set(r.patient_id, [...(byPatient.get(r.patient_id) ?? []), r]);
  const out: { id: number; name: string; missed: number; lastMissed: string }[] = [];
  for (const [id, rows] of byPatient) {
    const missed = missedStreak(rows.map((r) => r.status));
    if (missed < FOLLOW_UP_AFTER) continue;
    if (rows[0].followed_up_at && rows[0].followed_up_at > rows[0].start_utc) continue; // already followed up after the latest miss
    out.push({ id, name: rows[0].name, missed, lastMissed: rows[0].start_utc });
  }
  return out;
}

// --- Patients ------------------------------------------------------------------------------------
/** Patients page: filter by status and sort. "added" = first-contact date, or the day they were added (IST). */
export const PATIENT_VIEWS = ["all", "to_book", "consult_booked", "pending", "sessions_to_book", "therapy", "followup", "closed"] as const;
export const PATIENT_SORTS = ["newest", "oldest", "name", "followup"] as const;
const ADDED = "COALESCE(enquiry_date, date(created_at, '+330 minutes'))";
export interface DateFilter { key: string; from?: string; to?: string }
/** Added-on date filter: all, last 7 days, last 30 days, last 90 days, or a custom from/to (IST days, both included). */
export function patientDateRange(today: string, key: string, from?: string, to?: string): DateFilter {
  const ok = (d?: string) => !!d && /^\d{4}-\d{2}-\d{2}$/.test(d);
  if (key === "7") return { key, from: addDays(today, -6), to: today };
  if (key === "30") return { key, from: addDays(today, -29), to: today };
  if (key === "90") return { key, from: addDays(today, -89), to: today };
  if (key === "custom" && (ok(from) || ok(to))) {
    let a = ok(from) ? from! : "2000-01-01", b = ok(to) ? to! : today;
    if (a > b) [a, b] = [b, a];
    return { key, from: a, to: b };
  }
  if (key === "custom") return { key }; // no dates picked yet: show everything, with the date boxes open
  return { key: "all" };
}

/** The follow-up date from a patient's latest conversation note (NULL when the latest note has none). */
const NEXT_FU = "(SELECT next_followup FROM patient_notes n WHERE n.patient_id = patients.id ORDER BY n.id DESC LIMIT 1)";
/** Follow-up date and time together ("YYYY-MM-DD HH:MM"), so the list sorts by both; no time sorts first within the day. */
const NEXT_FU_AT = "(SELECT next_followup || ' ' || COALESCE(next_followup_time, '00:00') FROM patient_notes n WHERE n.patient_id = patients.id ORDER BY n.id DESC LIMIT 1)";

async function patientsForPage(env: Env, q: string, view: string, sort: string, range: DateFilter = { key: "all" }, progress: Map<number, PatientProgress> = new Map()) {
  const like = `%${q}%`;
  const fuWhere = `stage != 'closed' AND (hold_status = 'hold' OR ${NEXT_FU} IS NOT NULL)`;
  const order = sort === "name" ? "name COLLATE NOCASE" : sort === "oldest" ? `${ADDED} ASC, id ASC`
    : sort === "followup" ? `${NEXT_FU} IS NULL, ${NEXT_FU_AT} ASC, ${ADDED} DESC, id DESC` : `${ADDED} DESC, id DESC`;
  const from = range.from ?? "0000-01-01", to = range.to ?? "9999-12-31";
  const { results: all } = await env.DB.prepare(
    `SELECT *, ${ADDED} AS added_on, CASE WHEN ${fuWhere} THEN 1 ELSE 0 END AS is_fu FROM patients
       WHERE ${ADDED} BETWEEN ? AND ? ORDER BY ${order} LIMIT 1000`,
  ).bind(from, to).all<PatientRow & { is_fu: number }>();
  const n: Record<string, number> = Object.fromEntries(PATIENT_VIEWS.map((k) => [k, 0]));
  const keyOf = (p: PatientRow) => journey(p, progress.get(p.id)).key;
  for (const p of all) { n.all++; n[keyOf(p)]++; if (p.is_fu) n.followup++; }
  const ql = q.toLowerCase();
  const results = all.filter((p) => (!q || p.name.toLowerCase().includes(ql) || (p.guardian_name ?? "").toLowerCase().includes(ql) || p.phone.includes(q))
    && (view === "all" || (view === "followup" ? p.is_fu === 1 : keyOf(p) === view))).slice(0, 500);
  void like;
  return { results, counts: n };
}

/** The latest conversation note for every patient that has one (empty if the notes table isn't there yet). */
async function latestNotes(env: Env): Promise<Map<number, PatientNote>> {
  try {
    const { results } = await env.DB.prepare(
      `SELECT n.id, n.patient_id, n.body, n.next_followup, n.next_followup_time, n.created_at, u.name AS by_name FROM patient_notes n LEFT JOIN users u ON u.id = n.user_id
         WHERE n.id IN (SELECT MAX(id) FROM patient_notes GROUP BY patient_id)`,
    ).all<PatientNote>();
    return new Map(results.map((r) => [r.patient_id, r]));
  } catch { return new Map(); }
}

const cleanVisitPref = (v: string | undefined) => (v && ["clinic", "home", "online", "any"].includes(v) ? v : null);

/** Per patient: consultation/session counts from the schedule and payments from bills (fully paid bills only). */
async function patientProgress(env: Env): Promise<Map<number, PatientProgress>> {
  const now = new Date().toISOString();
  const out = new Map<number, PatientProgress>();
  const get = (id: number) => { let p = out.get(id); if (!p) { p = { consultBooked: 0, consultDone: 0, sessionsBooked: 0, sessionsDone: 0, consultPaid: 0, sessionsPaid: 0, due: 0, bills: 0 }; out.set(id, p); } return p; };
  const appts = env.DB.prepare(
    `SELECT patient_id AS id,
       SUM(CASE WHEN service = ?1 AND status = 'booked' AND start_utc > ?2 THEN 1 ELSE 0 END) AS cb,
       SUM(CASE WHEN service = ?1 AND status = 'completed' THEN 1 ELSE 0 END) AS cd,
       SUM(CASE WHEN service != ?1 AND status = 'booked' AND start_utc > ?2 THEN 1 ELSE 0 END) AS sb,
       SUM(CASE WHEN service != ?1 AND status = 'completed' THEN 1 ELSE 0 END) AS sd
     FROM appointments GROUP BY patient_id`,
  ).bind(CONSULTATION, now).all<{ id: number; cb: number; cd: number; sb: number; sd: number }>();
  const paid = env.DB.prepare(
    `SELECT b.patient_id AS id,
       SUM(CASE WHEN b.paid >= b.total AND (i.service = ?1 OR lower(i.description) LIKE '%consult%') THEN i.quantity ELSE 0 END) AS cp,
       SUM(CASE WHEN b.paid >= b.total AND NOT (COALESCE(i.service, '') = ?1 OR lower(i.description) LIKE '%consult%') THEN i.quantity ELSE 0 END) AS sp
     FROM bills b JOIN bill_items i ON i.bill_id = b.id WHERE b.cancelled_at IS NULL AND b.patient_id IS NOT NULL GROUP BY b.patient_id`,
  ).bind(CONSULTATION).all<{ id: number; cp: number; sp: number }>().catch(() => ({ results: [] as { id: number; cp: number; sp: number }[] }));
  const due = env.DB.prepare(
    `SELECT patient_id AS id, COUNT(*) AS n, SUM(CASE WHEN paid < total THEN total - paid ELSE 0 END) AS due FROM bills WHERE cancelled_at IS NULL AND patient_id IS NOT NULL GROUP BY patient_id`,
  ).all<{ id: number; n: number; due: number }>().catch(() => ({ results: [] as { id: number; n: number; due: number }[] }));
  const [a, b, d] = await Promise.all([appts, paid, due]);
  for (const r of a.results) Object.assign(get(r.id), { consultBooked: r.cb, consultDone: r.cd, sessionsBooked: r.sb, sessionsDone: r.sd });
  for (const r of b.results) Object.assign(get(r.id), { consultPaid: r.cp, sessionsPaid: r.sp });
  for (const r of d.results) Object.assign(get(r.id), { due: r.due, bills: r.n });
  return out;
}

async function renderPatients(c: C, q: string, flash?: Flash, form?: NewPatientForm, status = 200) {
  const v = c.req.query("view") ?? "all";
  const view = (PATIENT_VIEWS as readonly string[]).includes(v) ? v : "all";
  const s = c.req.query("sort") ?? (view === "followup" ? "followup" : "newest");
  const sort = (PATIENT_SORTS as readonly string[]).includes(s) ? s : "newest";
  const range = patientDateRange(istDay(new Date()), c.req.query("added") ?? "all", c.req.query("from"), c.req.query("to"));
  // All database reads at once (each one is a round trip to the database; one after another they add up).
  const [progress, fu, therapists, consults, notes] = await Promise.all([
    patientProgress(c.env), followUps(c.env), therapistList(c.env), consultStates(c.env), latestNotes(c.env),
  ]);
  const list = await patientsForPage(c.env, q, view, sort, range, progress);
  return c.html(patientsPage(c.get("user"), list.results, q, flash, new Set(fu.map((f) => f.id)), {
    therapists, defaultDuration: Number(c.env.DEFAULT_DURATION_MIN), consultDuration: consultMin(c.env), consults, form, open: !!form, view, sort, counts: list.counts, range, notes, today: istDay(new Date()), progress,
  }), status as 200);
}

app.get("/patients", adminOnly, async (c) => renderPatients(c, (c.req.query("q") ?? "").trim().slice(0, 80), takeFlash(c)));

/** Download the Patients list (same filters as the page) as CSV or PDF. Names and phones only with full=1. */
app.get("/patients/export", adminOnly, async (c) => {
  const q = (c.req.query("q") ?? "").trim().slice(0, 80);
  const v = c.req.query("view") ?? "all";
  const view = (PATIENT_VIEWS as readonly string[]).includes(v) ? v : "all";
  const today = istDay(new Date());
  const range = patientDateRange(today, c.req.query("added") ?? "all", c.req.query("from"), c.req.query("to"));
  const full = c.req.query("full") === "1";
  const [progress, notes] = await Promise.all([patientProgress(c.env), latestNotes(c.env)]);
  const list = await patientsForPage(c.env, q, view, "oldest", range, progress);
  const rows: ExportRow[] = list.results.map((p) => ({
    id: p.id, name: p.guardian_name ? `${p.name} (${p.guardian_name})` : p.name, phone: p.phone, added_on: p.added_on ?? null,
    enquiry_time: p.enquiry_time ?? null, source: p.source ?? null, contact_channel: p.contact_channel ?? null, ad_group: p.ad_group ?? null,
    ad_match: p.ad_match ?? null, visit_pref: p.visit_pref ?? null, status: p.stage !== "closed" && p.hold_status === "hold" ? "Follow up" : journey(p, progress.get(p.id)).label,
    notes: p.notes, latest_note: notes.get(p.id)?.body ?? null,
  }));
  const span = range.from ? `${range.from}-to-${range.to}` : `all-to-${today}`;
  const title = `Patients, ${range.from ? `${range.from.split("-").reverse().join("-")} to ${range.to!.split("-").reverse().join("-")}` : `all, up to ${today.split("-").reverse().join("-")}`}`;
  if (c.req.query("format") === "pdf") {
    const pdf = await patientsPdf(rows, full, title, c.env.CLINIC_NAME);
    return new Response(pdf as Uint8Array<ArrayBuffer>, { headers: { "Content-Type": "application/pdf", "Content-Disposition": `attachment; filename="Vocalzz-patients-${span}.pdf"`, "Cache-Control": "no-store" } });
  }
  return new Response(patientsCsv(rows, full), { headers: { "Content-Type": "text/csv; charset=utf-8", "Content-Disposition": `attachment; filename="Vocalzz-patients-${span}.csv"`, "Cache-Control": "no-store" } });
});

app.post("/patients", adminOnly, async (c) => {
  const body = await c.req.parseBody();
  const f: NewPatientForm = Object.fromEntries(
    ["name", "guardian_name", "phone", "whatsapp_consent", "notes", "source", "enquiry_date", "enquiry_time", "contact_channel", "visit_pref", "self", "is_new", "therapist_id", "date", "time", "duration"].map((k) => [k, str(body[k])]),
  );
  const again = (text: string) => renderPatients(c, "", { type: "error", text }, f, 400);
  const phone = normalisePhone(f.phone ?? "");
  if (!f.name || !phone) return again("Enter the patient's name and a valid 10-digit mobile number.");
  const isNew = f.is_new === "1";
  const bookNow = isNew && !!f.date;

  // Check the consultation slot before saving anything, so a clash doesn't leave a half-added patient.
  const consultForm: ApptForm = { patient_id: "0", therapist_id: f.therapist_id, service: CONSULTATION, start: f.date && f.time ? `${f.date}T${f.time}` : "", duration: f.duration, extra: "0" };
  let slot: Awaited<ReturnType<typeof validateSlot>> | null = null;
  if (bookNow) {
    if (!f.therapist_id) return again("Choose who the consultation is with.");
    if (!f.time) return again("Choose a time for the consultation.");
    slot = await validateSlot(c.env, consultForm);
    if ("error" in slot) return again(`Consultation not booked: ${slot.error}`);
  }

  const res = await c.env.DB.prepare(
    "INSERT INTO patients (name, guardian_name, phone, whatsapp_consent, notes, stage, stage_changed_at, source, enquiry_date, contact_channel) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
  ).bind(f.name.slice(0, 80), f.self ? null : (f.guardian_name ?? "").slice(0, 80) || null, phone, f.whatsapp_consent ? 1 : 0, (f.notes ?? "").slice(0, 200) || null,
    isNew ? "consultation" : "active", new Date().toISOString(), cleanSource(f.source), cleanDate(f.enquiry_date), cleanChannel(f.contact_channel)).run();
  const patientId = Number(res.meta.last_row_id);
  if (cleanTime(f.enquiry_time)) await c.env.DB.prepare("UPDATE patients SET enquiry_time = ? WHERE id = ?").bind(cleanTime(f.enquiry_time), patientId).run();
  if (cleanVisitPref(f.visit_pref)) await c.env.DB.prepare("UPDATE patients SET visit_pref = ? WHERE id = ?").bind(cleanVisitPref(f.visit_pref), patientId).run();

  if (!isNew) return redirectWith(c, `/appointments/new?patient_id=${patientId}`, { type: "ok", text: `${f.name} added. Book their sessions below.` });
  if (!bookNow || !slot || "error" in slot) {
    return redirectWith(c, "/patients", { type: "ok", text: `${f.name} added as a new patient. Book their consultation when you have a time: tap "Book consultation" next to their name.` });
  }
  const ins = await c.env.DB.prepare(
    `INSERT INTO appointments (patient_id, therapist_id, service, start_utc, duration_min, extra_min, notes, created_by)
     VALUES (?, ?, ?, ?, ?, 0, NULL, ?)`,
  ).bind(patientId, slot.therapistId, CONSULTATION, slot.slot.start.toISOString(), slot.slot.durationMin, c.get("user").id).run();
  const appt = (await loadAppointment(c.env, Number(ins.meta.last_row_id)))!;
  await notifyBooked(c.env, appt);
  return redirectWith(c, `/appointments/${appt.id}`, { type: "ok", text: `${f.name} added and their consultation is booked. Consultation messages are ready for the parent and the therapist.` });
});

/** Patients page status: active (normal), talking, hold, closed (not going ahead). */
app.post("/patients/:id/status", adminOnly, async (c) => {
  const id = Number(c.req.param("id"));
  let status = str((await c.req.parseBody()).status);
  if (status === "active") status = "auto";
  if (status === "talking") status = "to_book";
  const p = await c.env.DB.prepare("SELECT id, name, stage FROM patients WHERE id = ?").bind(id).first<{ id: number; name: string; stage: string }>();
  const labels: Record<string, string> = { auto: "follow the schedule", hold: "Follow up", closed: "Not going ahead", ...Object.fromEntries(JOURNEY) };
  if (!p || !labels[status]) return c.text("Bad request", 400);
  const now = new Date().toISOString();
  const open = p.stage === "closed" ? "consultation" : p.stage; // leaving "Not going ahead" reopens as a new patient
  // [stage, hold_status, journey_tag] for each choice. Booking rules follow stage/hold as before.
  const set: Record<string, [string, string | null, string | null]> = {
    auto: [open, null, null],
    to_book: [open, "talking", "to_book"],
    consult_booked: [open, null, "consult_booked"],
    pending: ["consultation", null, "pending"],
    sessions_to_book: ["active", null, "sessions_to_book"],
    therapy: ["active", null, "therapy"],
    hold: [open, "hold", null],
    closed: ["closed", null, null],
  };
  const [stage, hold, tag] = set[status];
  try {
    await c.env.DB.prepare("UPDATE patients SET stage = ?, hold_status = ?, journey_tag = ?, stage_changed_at = ? WHERE id = ?").bind(stage, hold, tag, now, id).run();
  } catch {
    await c.env.DB.prepare("UPDATE patients SET stage = ?, hold_status = ?, stage_changed_at = ? WHERE id = ?").bind(stage, hold, now, id).run();
  }
  let back = "/patients";
  try { const r = new URL(c.req.header("referer") ?? ""); if (r.pathname === "/patients") back = r.pathname + r.search; } catch { /* no referer */ }
  return redirectWith(c, back, { type: "ok", text: `${p.name}: status set to ${labels[status]}.` });
});

app.post("/patients/:id/stage", adminOnly, async (c) => {
  const id = Number(c.req.param("id"));
  const stage = str((await c.req.parseBody()).stage);
  if (!["active", "consultation"].includes(stage)) return c.text("Bad request", 400);
  await c.env.DB.prepare("UPDATE patients SET stage = ?, hold_status = NULL, stage_changed_at = ? WHERE id = ?").bind(stage, new Date().toISOString(), id).run();
  return redirectWith(c, stage === "active" ? `/appointments/new?patient_id=${id}` : `/patients/${id}/summary`, {
    type: "ok", text: stage === "active" ? "Consultation marked as done. You can now book therapy sessions." : "Reopened as a new patient: book their consultation.",
  });
});

/** The consultation happened outside the app (or before it was used): record when, with whom and a note, and open up sessions. */
app.post("/patients/:id/consult-done", adminOnly, async (c) => {
  const id = Number(c.req.param("id"));
  const p = await c.env.DB.prepare("SELECT id, name FROM patients WHERE id = ?").bind(id).first<{ id: number; name: string }>();
  if (!p) return c.notFound();
  const f = await c.req.parseBody();
  const day = cleanDate(str(f.date)) ?? istDay(new Date());
  if (day > istDay(new Date())) return redirectWith(c, `/patients/${id}/summary`, { type: "error", text: "The consultation date can't be in the future. To book one, use Book consultation." });
  const time = cleanTime(str(f.time));
  const t = Number(str(f.therapist_id)) || 0;
  const who = t ? (await c.env.DB.prepare("SELECT name FROM therapists WHERE id = ?").bind(t).first<{ name: string }>())?.name : undefined;
  const extra = str(f.note).trim().slice(0, 400);
  const text = `Consultation done on ${day.split("-").reverse().join("-")}${time ? ` at ${time}` : ""}${who ? ` with ${who}` : ""} (recorded, outside the app).${extra ? ` ${extra}` : ""}`;
  const now = new Date().toISOString();
  const stmts = [
    c.env.DB.prepare("UPDATE patients SET stage = 'active', hold_status = NULL, stage_changed_at = ? WHERE id = ?").bind(now, id),
    c.env.DB.prepare("INSERT INTO patient_notes (patient_id, user_id, body) VALUES (?, ?, ?)").bind(id, c.get("user").id, text),
  ];
  try { await c.env.DB.batch(stmts); } catch { await stmts[0].run(); } // notes table missing: still open up sessions
  return redirectWith(c, `/appointments/new?patient_id=${id}`, { type: "ok", text: `${p.name}: consultation recorded as done. You can now book therapy sessions.` });
});

/** After the consultation: the family confirmed (sessions open up) or is not going ahead. */
app.post("/appointments/:id/consultation", adminOnly, async (c) => {
  const appt = await loadAppointment(c.env, Number(c.req.param("id")));
  if (!appt || !isConsultation(appt)) return c.notFound();
  const outcome = str((await c.req.parseBody()).outcome);
  if (!["confirmed", "declined"].includes(outcome)) return c.text("Bad request", 400);
  const now = new Date().toISOString();
  await c.env.DB.batch([
    c.env.DB.prepare("UPDATE patients SET stage = ?, hold_status = NULL, stage_changed_at = ? WHERE id = ?").bind(outcome === "confirmed" ? "active" : "closed", now, appt.patient_id),
    // A consultation whose time has passed took place; a future one stays booked (and keeps its slot).
    c.env.DB.prepare("UPDATE appointments SET status = 'completed' WHERE id = ? AND status = 'booked' AND start_utc <= ?").bind(appt.id, now),
  ]);
  if (outcome === "declined") return redirectWith(c, `/patients/${appt.patient_id}/summary`, { type: "ok", text: `Noted: ${appt.patient_name} is not going ahead for now.` });
  return redirectWith(c, `/appointments/new?patient_id=${appt.patient_id}`, { type: "ok", text: `Consultation confirmed for ${appt.patient_name}. Book their therapy sessions below.` });
});

const cleanTime = (v: string | undefined) => (v && /^([01]\d|2[0-3]):[0-5]\d$/.test(v) ? v : null);

/** Adds a conversation note (and optional next follow-up date) for a patient. Goes back to the page it came from. */
app.post("/patients/:id/notes", adminOnly, async (c) => {
  const id = Number(c.req.param("id"));
  const body = await c.req.parseBody();
  const text = str(body.body).trim().slice(0, 500);
  const next = cleanDate(str(body.next_followup));
  const nextTime = next ? cleanTime(str(body.next_followup_time)) : null;
  const p = await c.env.DB.prepare("SELECT id, name FROM patients WHERE id = ?").bind(id).first<{ id: number; name: string }>();
  if (!p) return c.notFound();
  let back = `/patients/${id}/summary`;
  try { const r = new URL(c.req.header("referer") ?? ""); if (r.pathname === "/patients" || r.pathname === back) back = r.pathname + r.search; } catch { /* no referer */ }
  if (!text) return redirectWith(c, back, { type: "error", text: "Note not saved: write what was discussed." });
  await c.env.DB.prepare("INSERT INTO patient_notes (patient_id, user_id, body, next_followup, next_followup_time) VALUES (?, ?, ?, ?, ?)").bind(id, c.get("user").id, text, next, nextTime).run();
  return redirectWith(c, back, { type: "ok", text: `Note saved for ${p.name}${next ? `; follow up on ${next.split("-").reverse().join("-")}${nextTime ? ` at ${nextTime}` : ""}` : ""}.` });
});

app.get("/patients/:id/summary", adminOnly, async (c) => {
  const p = await c.env.DB.prepare("SELECT * FROM patients WHERE id = ?").bind(Number(c.req.param("id"))).first<PatientRow>();
  if (!p) return c.notFound();
  const mParam = c.req.query("month") ?? "";
  const month = /^\d{4}-\d{2}$/.test(mParam) ? mParam : istDay(new Date()).slice(0, 7);
  const from = istDayRange(`${month}-01`)!.start;
  const to = istDayRange(`${addDays(`${month}-01`, 31).slice(0, 7)}-01`)!.start;
  const { results } = await c.env.DB.prepare(`${APPT_SELECT} WHERE a.patient_id = ? AND a.start_utc >= ? AND a.start_utc < ? ORDER BY a.start_utc`)
    .bind(p.id, from.toISOString(), to.toISOString()).all<ApptRow>();
  const flag = (await followUps(c.env)).find((f) => f.id === p.id) ?? null;
  const { results: pBills } = await c.env.DB.prepare("SELECT * FROM bills WHERE patient_id = ? ORDER BY id DESC LIMIT 20").bind(p.id).all<BillRow>();
  let notes: PatientNote[] = [];
  try {
    notes = (await c.env.DB.prepare(`SELECT n.id, n.patient_id, n.body, n.next_followup, n.next_followup_time, n.created_at, u.name AS by_name FROM patient_notes n LEFT JOIN users u ON u.id = n.user_id
      WHERE n.patient_id = ? ORDER BY n.id DESC LIMIT 100`).bind(p.id).all<PatientNote>()).results;
  } catch { /* notes table not created yet */ }
  return c.html(patientSummaryPage(c.get("user"), p, month, results, flag, takeFlash(c), patientBillsCard(p, pBills, month), notes, istDay(new Date()), await therapistList(c.env)));
});

app.post("/patients/:id/followed-up", adminOnly, async (c) => {
  const id = Number(c.req.param("id"));
  await c.env.DB.prepare("UPDATE patients SET followed_up_at = ? WHERE id = ?").bind(new Date().toISOString(), id).run();
  return redirectWith(c, `/patients/${id}/summary`, { type: "ok", text: "Marked as followed up. The reminder is cleared until they miss again." });
});

async function deleteCounts(env: Env, column: "patient_id" | "therapist_id", id: number) {
  const r = await env.DB.prepare(
    `SELECT COUNT(*) AS total, SUM(CASE WHEN status = 'booked' AND start_utc > ? THEN 1 ELSE 0 END) AS upcoming
       FROM appointments WHERE ${column} = ?`,
  ).bind(new Date().toISOString(), id).first<{ total: number; upcoming: number | null }>();
  return { total: r?.total ?? 0, upcoming: r?.upcoming ?? 0 };
}
const confirmed = (body: Record<string, unknown>, name: string) =>
  str(body.understand) === "1" && str(body.confirm_name).toLowerCase() === name.trim().toLowerCase();

app.get("/patients/:id/edit", adminOnly, async (c) => {
  const p = await c.env.DB.prepare("SELECT * FROM patients WHERE id = ?").bind(Number(c.req.param("id"))).first<PatientRow>();
  if (!p) return c.notFound();
  return c.html(patientEditPage(c.get("user"), p, takeFlash(c), await deleteCounts(c.env, "patient_id", p.id)));
});

app.post("/patients/:id/delete", adminOnly, async (c) => {
  const p = await c.env.DB.prepare("SELECT * FROM patients WHERE id = ?").bind(Number(c.req.param("id"))).first<PatientRow>();
  if (!p) return c.notFound();
  if (!confirmed(await c.req.parseBody(), p.name)) {
    return redirectWith(c, `/patients/${p.id}/edit`, { type: "error", text: "Not deleted: type the patient's name exactly and tick the box to confirm." });
  }
  const sub = "SELECT id FROM appointments WHERE patient_id = ?";
  await c.env.DB.batch([
    c.env.DB.prepare(`DELETE FROM appointment_comments WHERE appointment_id IN (${sub})`).bind(p.id),
    c.env.DB.prepare(`DELETE FROM messages WHERE appointment_id IN (${sub})`).bind(p.id),
    c.env.DB.prepare("DELETE FROM appointments WHERE patient_id = ?").bind(p.id),
    c.env.DB.prepare("DELETE FROM patient_notes WHERE patient_id = ?").bind(p.id),
    // Bills are financial records and are kept (with their own copy of the name); only the link is removed.
    c.env.DB.prepare("UPDATE bills SET patient_id = NULL WHERE patient_id = ?").bind(p.id),
    c.env.DB.prepare("DELETE FROM patients WHERE id = ?").bind(p.id),
  ]);
  return redirectWith(c, "/patients", { type: "ok", text: `${p.name} and all their records have been permanently deleted.` });
});

app.post("/patients/:id", adminOnly, async (c) => {
  const id = Number(c.req.param("id"));
  const exists = await c.env.DB.prepare("SELECT id FROM patients WHERE id = ?").bind(id).first();
  if (!exists) return c.notFound();
  const f = await c.req.parseBody();
  const phone = normalisePhone(str(f.phone));
  if (!str(f.name) || !phone) return redirectWith(c, `/patients/${id}/edit`, { type: "error", text: "Enter the patient's name and a valid 10-digit mobile number." });
  await c.env.DB.prepare("UPDATE patients SET name = ?, guardian_name = ?, phone = ?, whatsapp_consent = ?, notes = ?, source = ?, enquiry_date = ?, contact_channel = ?, enquiry_time = ?, visit_pref = ? WHERE id = ?")
    .bind(str(f.name).slice(0, 80), str(f.self) ? null : str(f.guardian_name).slice(0, 80) || null, phone, f.whatsapp_consent ? 1 : 0, str(f.notes).slice(0, 200) || null,
      cleanSource(str(f.source)), cleanDate(str(f.enquiry_date)), cleanChannel(str(f.contact_channel)), cleanTime(str(f.enquiry_time)), cleanVisitPref(str(f.visit_pref)), id).run();
  return redirectWith(c, "/patients", { type: "ok", text: `${str(f.name)} updated.` });
});

/** Match a patient to the Google ad click that most likely brought them, using the time they first contacted us. */
app.get("/patients/:id/ad-match", adminOnly, async (c) => {
  const p = await c.env.DB.prepare("SELECT * FROM patients WHERE id = ?").bind(Number(c.req.param("id"))).first<PatientRow>();
  if (!p) return c.notFound();
  const editing = c.req.query("edit") === "1";
  const view = editing ? { ...p, enquiry_time: null } : p;
  let all: ClickLine[] = [], error: string | undefined;
  if (!editing && p.enquiry_date && p.enquiry_time) {
    try { all = await clicksOnDay(c.env, p.enquiry_date); } catch (e) { error = e instanceof Error ? e.message : String(e); }
  }
  return c.html(adMatchPage(c.get("user"), view, { clicks: p.enquiry_time ? candidates(all, p.enquiry_time) : [], all, error, flash: takeFlash(c) }));
});

app.post("/patients/:id/enquiry-time", adminOnly, async (c) => {
  const id = Number(c.req.param("id"));
  const f = await c.req.parseBody();
  const d = cleanDate(str(f.enquiry_date)), t = cleanTime(str(f.enquiry_time));
  if (!d || !t) return redirectWith(c, `/patients/${id}/ad-match`, { type: "error", text: "Enter both the date and the time." });
  await c.env.DB.prepare("UPDATE patients SET enquiry_date = ?, enquiry_time = ? WHERE id = ?").bind(d, t, id).run();
  return c.redirect(`/patients/${id}/ad-match`);
});

app.post("/patients/:id/ad-match", adminOnly, async (c) => {
  const id = Number(c.req.param("id"));
  const f = await c.req.parseBody();
  if (str(f.clear)) {
    await c.env.DB.prepare("UPDATE patients SET ad_group = NULL, ad_click_type = NULL, ad_match = NULL WHERE id = ?").bind(id).run();
    return redirectWith(c, `/patients/${id}/ad-match`, { type: "ok", text: "Ad link removed." });
  }
  const group = str(f.ad_group).slice(0, 80), type = str(f.ad_click_type).replace(/[^A-Z_]/g, "").slice(0, 40);
  const match = str(f.ad_match) === "confirmed" ? "confirmed" : "likely";
  if (!group || !type) return redirectWith(c, `/patients/${id}/ad-match`, { type: "error", text: "Pick a click to link." });
  await c.env.DB.prepare("UPDATE patients SET ad_group = ?, ad_click_type = ?, ad_match = ?, source = 'google_ads' WHERE id = ?").bind(group, type, match, id).run();
  return redirectWith(c, `/patients/${id}/summary`, { type: "ok", text: `Linked to the ${group} ad (${match}).` });
});

app.post("/patients/:id/consent", adminOnly, async (c) => {
  const value = str((await c.req.parseBody()).value) === "1" ? 1 : 0;
  await c.env.DB.prepare("UPDATE patients SET whatsapp_consent = ? WHERE id = ?").bind(value, Number(c.req.param("id"))).run();
  return redirectWith(c, "/patients", { type: "ok", text: "WhatsApp consent updated." });
});

// --- Dashboard and reports (admin) ----------------------------------------------------------------
async function reportFromQuery(c: C, q: URLSearchParams) {
  const therapists = await therapistList(c.env);
  const tid = Number(q.get("therapist")) || undefined;
  const therapist = tid ? therapists.find((t) => t.id === tid) : undefined;
  const period = periodFor(q.get("period") ?? undefined, istDay(new Date()), q.get("from") ?? undefined, q.get("to") ?? undefined);
  const report = await buildReport(c.env, period, therapist?.id);
  if (therapist) report.therapistName = therapist.name;
  const query = new URLSearchParams({ period: period.key, ...(period.key === "custom" ? { from: period.from, to: period.to } : {}), ...(therapist ? { therapist: String(therapist.id) } : {}) }).toString();
  return { therapists, therapist, report, query };
}

app.get("/dashboard", adminOnly, async (c) => {
  const { therapists, therapist, report, query } = await reportFromQuery(c, new URL(c.req.url).searchParams);
  const sources = await sourceReport(c.env, report.period.from, report.period.to);
  return c.html(dashboardPage(c.get("user"), report, { therapists, therapistId: therapist?.id, query, emailReady: emailReady(c.env), flash: takeFlash(c), sources }));
});

/** Default consultation length in minutes. */
const consultMin = (env: Env) => Number(env.CONSULT_DURATION_MIN) || 30;

app.get("/seo", adminOnly, async (c) => {
  const today = istDay(new Date());
  const range = resolveRange(today, { days: c.req.query("days"), from: c.req.query("from"), to: c.req.query("to") });
  const opts = { range, latest: latestDay(today), earliest: earliestDay(today) };
  if (!gscConfigured(c.env)) return c.html(seoPage(c.get("user"), null, { ...opts, configured: false }));
  try {
    const r = await cachedJson(`seo:${range.start}:${range.end}`, reportTtl(range.end, latestDay(today)), () => seoReport(c.env, range), c.req.query("fresh") === "1");
    return c.html(seoPage(c.get("user"), r, { ...opts, configured: true }));
  } catch (e) {
    return c.html(seoPage(c.get("user"), null, { ...opts, configured: true, error: e instanceof Error ? e.message : String(e), serviceEmail: c.env.GSC_CLIENT_EMAIL }));
  }
});

// Owner copies "Available funds" from Google Ads (after a top-up, or any time) to reset the balance estimate.
app.post("/ads/funds", adminOnly, async (c) => {
  const raw = String((await c.req.parseBody()).amount ?? "").replace(/[₹,\s]/g, "");
  const amount = Number(raw);
  if (!raw || !Number.isFinite(amount) || amount < 0 || amount > 10000000) return c.redirect("/ads?funds=bad", 303);
  const now = dateToIstLocal(new Date()).replace("T", " ");
  await c.env.DB.prepare("INSERT INTO ads_funds (amount, at) VALUES (?, ?)").bind(Math.round(amount * 100) / 100, now).run();
  return c.redirect("/ads?funds=saved", 303);
});

app.get("/ads", adminOnly, async (c) => {
  const today = istDay(new Date());
  const range = resolveAdsRange(today, { p: c.req.query("p"), from: c.req.query("from"), to: c.req.query("to") });
  let leads: AdLead[] = [];
  try {
    leads = (await c.env.DB.prepare(`SELECT id, name, enquiry_date, enquiry_time, ad_group, ad_click_type, ad_match, stage, hold_status FROM patients
      WHERE source = 'google_ads' AND COALESCE(enquiry_date, date(created_at, '+330 minutes')) BETWEEN ? AND ? ORDER BY enquiry_date DESC, enquiry_time DESC LIMIT 200`)
      .bind(range.start, range.end).all<AdLead>()).results;
  } catch { /* columns not added yet */ }
  const fresh = c.req.query("fresh") === "1";
  // Balance estimate: last "Available funds" figure typed in from Google Ads, minus spend since then.
  let funds: FundsEstimate | null = null, fundsError: string | undefined;
  const snap = await c.env.DB.prepare("SELECT amount, at FROM ads_funds ORDER BY at DESC, id DESC LIMIT 1").first<FundsSnapshot>().catch(() => null);
  if (snap && gscConfigured(c.env)) {
    try {
      const from = snap.at.slice(0, 10) < addDays(today, -7) ? snap.at.slice(0, 10) : addDays(today, -7);
      const rows = await cachedJson(`funds:${from}:${today}`, 300, () => hourlyCost(c.env, from, today), fresh);
      funds = fundsEstimate(snap, rows, today);
    } catch (e) { fundsError = e instanceof Error ? e.message : String(e); }
  }
  const opts = { range, today, earliest: adsEarliest(today), leads, funds, fundsError, fundsSaved: c.req.query("funds") === "saved", fundsBad: c.req.query("funds") === "bad" };
  if (!gscConfigured(c.env)) return c.html(adsPage(c.get("user"), null, { ...opts, configured: false }));
  try {
    const r = await cachedJson(`ads:${range.start}:${range.end}`, reportTtl(range.end, today), () => adsReport(c.env, range), fresh);
    return c.html(adsPage(c.get("user"), r, { ...opts, configured: true }));
  } catch (e) {
    return c.html(adsPage(c.get("user"), null, { ...opts, configured: true, error: e instanceof Error ? e.message : String(e) }));
  }
});

app.get("/dashboard/report.pdf", adminOnly, async (c) => {
  const { report } = await reportFromQuery(c, new URL(c.req.url).searchParams);
  const title = `${report.period.label} report, ${rangeLabel(report.period.from, report.period.to)}`;
  const pdf = await reportPdf([report], title, c.env.CLINIC_NAME);
  const name = `Vocalzz-report-${report.period.from}-to-${report.period.to}.pdf`;
  return new Response(pdf as Uint8Array<ArrayBuffer>, { headers: { "Content-Type": "application/pdf", "Content-Disposition": `attachment; filename="${name}"`, "Cache-Control": "no-store" } });
});

app.post("/dashboard/email", adminOnly, async (c) => {
  const q = new URLSearchParams(str((await c.req.parseBody()).q));
  const { report, query } = await reportFromQuery(c, q);
  const res = await emailReport(c.env, "on_demand", [report], `${report.period.label} report, ${rangeLabel(report.period.from, report.period.to)}`);
  return redirectWith(c, `/dashboard?${query}`, { type: res.ok ? "ok" : "error", text: res.message });
});

// --- WhatsApp Cloud API setup (admin) --------------------------------------------------------------
app.get("/admin/whatsapp", adminOnly, async (c) => c.html(whatsappSetupPage(c.get("user"), await numberStatus(c.env), takeFlash(c))));

app.post("/admin/whatsapp/register", adminOnly, async (c) => {
  if (!c.env.WHATSAPP_TOKEN || !c.env.WHATSAPP_PHONE_NUMBER_ID) return redirectWith(c, "/admin/whatsapp", { type: "error", text: "Add the two keys in Cloudflare first." });
  const r = await registerNumber(c.env, str((await c.req.parseBody()).pin));
  return redirectWith(c, "/admin/whatsapp", { type: r.ok ? "ok" : "error", text: r.message });
});

app.post("/admin/whatsapp/test", adminOnly, async (c) => {
  if (!c.env.WHATSAPP_TOKEN || !c.env.WHATSAPP_PHONE_NUMBER_ID) return redirectWith(c, "/admin/whatsapp", { type: "error", text: "Add the two keys in Cloudflare first." });
  const to = normalisePhone(str((await c.req.parseBody()).to));
  if (!to) return redirectWith(c, "/admin/whatsapp", { type: "error", text: "Enter a valid 10-digit mobile number." });
  const r = await sendTest(c.env, to);
  return redirectWith(c, "/admin/whatsapp", { type: r.ok ? "ok" : "error", text: r.message });
});

// --- One-time database move (USA -> Asia) ----------------------------------------------------
app.get("/admin/move-database", adminOnly, async (c) =>
  c.html(movePage(c.get("user"), await moveStatus(c.env), !!c.env.DB_NEW, false)));

app.post("/admin/move-database/step", adminOnly, async (c) => {
  const body = await c.req.json<{ table?: string; after?: number }>().catch(() => ({} as { table?: string; after?: number }));
  if (!c.env.DB_NEW) return c.text("The new database is not connected yet.", 400);
  if (!MOVE_TABLES.some((t) => t.name === body.table)) return c.text("Unknown table.", 400);
  return c.json(await moveStep(c.env, body.table!, Math.max(0, Number(body.after) || 0)));
});

// --- Therapists ----------------------------------------------------------------------------------
app.get("/therapists", adminOnly, async (c) => c.html(therapistsPage(c.get("user"), (await therapistList(c.env)).filter((t) => !t.deleted_at), takeFlash(c))));

app.post("/therapists", adminOnly, async (c) => {
  const f = await c.req.parseBody();
  const phone = normalisePhone(str(f.phone));
  const password = str(f.password);
  if (!str(f.name) || !phone) return redirectWith(c, "/therapists", { type: "error", text: "Enter a name and a valid 10-digit mobile number." });
  if (password && password.length < 8) return redirectWith(c, "/therapists", { type: "error", text: "The password needs at least 8 characters." });
  if (password && (await c.env.DB.prepare("SELECT 1 FROM users WHERE login = ?").bind(phone).first())) {
    return redirectWith(c, "/therapists", { type: "error", text: "A login with that phone number already exists." });
  }
  const res = await c.env.DB.prepare("INSERT INTO therapists (name, phone, specialty) VALUES (?, ?, ?)")
    .bind(str(f.name).slice(0, 80), phone, str(f.specialty).slice(0, 80) || null).run();
  if (password) {
    const { hash, salt } = await hashPassword(password);
    await c.env.DB.prepare("INSERT INTO users (name, login, role, therapist_id, password_hash, password_salt) VALUES (?, ?, 'therapist', ?, ?, ?)")
      .bind(str(f.name).slice(0, 80), phone, res.meta.last_row_id, hash, salt).run();
  }
  return redirectWith(c, "/therapists", { type: "ok", text: `${str(f.name)} added.` });
});

async function loadTherapist(env: Env, id: number) {
  return env.DB.prepare(
    `SELECT t.*, EXISTS(SELECT 1 FROM users u WHERE u.therapist_id = t.id) AS has_login FROM therapists t WHERE t.id = ?`,
  ).bind(id).first<TherapistRow>();
}

app.get("/therapists/:id/edit", adminOnly, async (c) => {
  const t = await loadTherapist(c.env, Number(c.req.param("id")));
  if (!t || t.deleted_at) return c.notFound();
  return c.html(therapistEditPage(c.get("user"), t, takeFlash(c), await deleteCounts(c.env, "therapist_id", t.id)));
});

app.post("/therapists/:id/delete", adminOnly, async (c) => {
  const t = await loadTherapist(c.env, Number(c.req.param("id")));
  if (!t || t.deleted_at) return c.notFound();
  const back = `/therapists/${t.id}/edit`;
  if (!confirmed(await c.req.parseBody(), t.name)) return redirectWith(c, back, { type: "error", text: "Not deleted: type the therapist's name exactly and tick the box to confirm." });
  const counts = await deleteCounts(c.env, "therapist_id", t.id);
  if (counts.upcoming) return redirectWith(c, back, { type: "error", text: `Not deleted: ${t.name} still has ${counts.upcoming} upcoming session(s). Move or cancel them first.` });
  const now = new Date().toISOString();
  const scrambled = crypto.randomUUID();
  await c.env.DB.batch([
    // Keep the row so past sessions stay intact, but erase personal details and switch everything off.
    c.env.DB.prepare("UPDATE therapists SET name = 'Former therapist', phone = '', specialty = NULL, active = 0, deleted_at = ? WHERE id = ?").bind(now, t.id),
    c.env.DB.prepare("DELETE FROM sessions WHERE user_id IN (SELECT id FROM users WHERE therapist_id = ?)").bind(t.id),
    c.env.DB.prepare("UPDATE users SET name = 'Former therapist', login = 'deleted-' || id, password_hash = ?, password_salt = ?, active = 0 WHERE therapist_id = ?")
      .bind(scrambled, scrambled, t.id),
  ]);
  return redirectWith(c, "/therapists", { type: "ok", text: `${t.name} has been deleted. Their past sessions now show as "Former therapist".` });
});

app.post("/therapists/:id", adminOnly, async (c) => {
  const id = Number(c.req.param("id"));
  const t = await loadTherapist(c.env, id);
  if (!t || t.deleted_at) return c.notFound();
  const back = `/therapists/${id}/edit`;
  const f = await c.req.parseBody();
  const name = str(f.name).slice(0, 80);
  const phone = normalisePhone(str(f.phone));
  const password = str(f.password);
  if (!name || !phone) return redirectWith(c, back, { type: "error", text: "Enter a name and a valid 10-digit mobile number." });
  if (password && password.length < 8) return redirectWith(c, back, { type: "error", text: "The password needs at least 8 characters." });
  const login = await c.env.DB.prepare("SELECT id FROM users WHERE therapist_id = ?").bind(id).first<{ id: number }>();
  if (login || password) {
    const clash = await c.env.DB.prepare("SELECT id FROM users WHERE login = ? AND id != ?").bind(phone, login?.id ?? 0).first();
    if (clash) return redirectWith(c, back, { type: "error", text: "Another login already uses that phone number." });
  }
  const stmts = [
    c.env.DB.prepare("UPDATE therapists SET name = ?, phone = ?, specialty = ? WHERE id = ?").bind(name, phone, str(f.specialty).slice(0, 80) || null, id),
  ];
  if (login) {
    stmts.push(c.env.DB.prepare("UPDATE users SET name = ?, login = ? WHERE id = ?").bind(name, phone, login.id));
    if (password) {
      const { hash, salt } = await hashPassword(password);
      stmts.push(c.env.DB.prepare("UPDATE users SET password_hash = ?, password_salt = ? WHERE id = ?").bind(hash, salt, login.id));
      stmts.push(c.env.DB.prepare("DELETE FROM sessions WHERE user_id = ?").bind(login.id));
    }
  } else if (password) {
    const { hash, salt } = await hashPassword(password);
    stmts.push(c.env.DB.prepare("INSERT INTO users (name, login, role, therapist_id, password_hash, password_salt, active) VALUES (?, ?, 'therapist', ?, ?, ?, ?)")
      .bind(name, phone, id, hash, salt, t.active));
  }
  await c.env.DB.batch(stmts);
  return redirectWith(c, "/therapists", { type: "ok", text: `${name} updated.${password ? " New password saved." : ""}` });
});

app.post("/therapists/:id/active", adminOnly, async (c) => {
  const value = str((await c.req.parseBody()).value) === "1" ? 1 : 0;
  const id = Number(c.req.param("id"));
  await c.env.DB.batch([
    c.env.DB.prepare("UPDATE therapists SET active = ? WHERE id = ? AND deleted_at IS NULL").bind(value, id),
    c.env.DB.prepare("UPDATE users SET active = ? WHERE therapist_id = ? AND therapist_id IN (SELECT id FROM therapists WHERE deleted_at IS NULL)").bind(value, id),
  ]);
  return redirectWith(c, "/therapists", { type: "ok", text: value ? "Therapist activated." : "Therapist deactivated; their login is switched off." });
});

// --- Message log ---------------------------------------------------------------------------------
// Messages with the recipient's name (patient's parent/name or therapist), when it still matches.
const MSG_SELECT = `SELECT m.*, CASE WHEN m.to_phone = p.phone THEN COALESCE(p.guardian_name, p.name)
    WHEN m.to_phone = t.phone THEN t.name END AS to_name,
    p.name AS patient_name, p.guardian_name AS guardian_name, t.name AS therapist_name,
    a.start_utc AS appt_start, a.service AS appt_service, a.status AS appt_status
  FROM messages m LEFT JOIN appointments a ON a.id = m.appointment_id
  LEFT JOIN patients p ON p.id = a.patient_id LEFT JOIN therapists t ON t.id = a.therapist_id`;

// Messages still to be sent by hand: not delivered automatically, not yet sent, and about an
// appointment that is still upcoming (or a cancellation from the last 3 days).
const PENDING_WHERE = `m.status IN ('dry_run','failed') AND m.manual_sent_at IS NULL
  AND ((a.status = 'booked' AND a.start_utc > ?) OR (m.kind = 'cancelled' AND m.created_at > ?))`;
const pendingArgs = () => [new Date().toISOString(), new Date(Date.now() - 3 * 86_400_000).toISOString()];

async function pendingCount(env: Env) {
  const row = await env.DB.prepare(`SELECT COUNT(*) AS n FROM messages m JOIN appointments a ON a.id = m.appointment_id WHERE ${PENDING_WHERE}`)
    .bind(...pendingArgs()).first<{ n: number }>();
  return row?.n ?? 0;
}

app.get("/messages", adminOnly, async (c) => {
  const pendingOnly = c.req.query("pending") === "1";
  const { results } = pendingOnly
    ? await c.env.DB.prepare(`${MSG_SELECT} WHERE ${PENDING_WHERE} ORDER BY m.id DESC`)
        .bind(...pendingArgs()).all<MessageRow>()
    : await c.env.DB.prepare(`${MSG_SELECT} ORDER BY m.id DESC LIMIT 200`).all<MessageRow>();
  return c.html(messagesPage(c.get("user"), results, pendingOnly));
});

// One-tap manual send: records the send, then opens WhatsApp in the chat with that exact number.
app.get("/messages/:id/send", adminOnly, async (c) => {
  const m = await c.env.DB.prepare("SELECT * FROM messages WHERE id = ?").bind(Number(c.req.param("id"))).first<MessageRow>();
  if (!m) return c.notFound();
  if (m.status === "skipped") return c.text("This patient has not agreed to WhatsApp messages.", 400);
  await c.env.DB.prepare("UPDATE messages SET manual_sent_at = ? WHERE id = ? AND manual_sent_at IS NULL").bind(new Date().toISOString(), m.id).run();
  return c.redirect(`https://wa.me/${m.to_phone}?text=${encodeURIComponent(m.body_preview)}`, 302);
});

// --- Call-back requests from the website --------------------------------------------------------
app.get("/callbacks", adminOnly, async (c) => {
  const { results } = await c.env.DB.prepare("SELECT * FROM callback_requests ORDER BY (status = 'new') DESC, created_at DESC LIMIT 200").all<CallbackRow>();
  return c.html(callbacksPage(c.get("user"), results, takeFlash(c)));
});
app.post("/callbacks/:id/done", adminOnly, async (c) => {
  await c.env.DB.prepare("UPDATE callback_requests SET status = 'done', handled_at = datetime('now'), handled_by = ? WHERE id = ?")
    .bind(c.get("user").id, Number(c.req.param("id"))).run();
  return redirectWith(c, "/callbacks", { type: "ok", text: "Marked as called." });
});
app.post("/callbacks/:id/reopen", adminOnly, async (c) => {
  await c.env.DB.prepare("UPDATE callback_requests SET status = 'new', handled_at = NULL, handled_by = NULL WHERE id = ?").bind(Number(c.req.param("id"))).run();
  return redirectWith(c, "/callbacks", { type: "ok", text: "Moved back to the to-call list." });
});

export default {
  fetch: app.fetch,
  async scheduled(event: { cron: string }, env: Env, ctx: { waitUntil(p: Promise<unknown>): void }) {
    if (event.cron === WEEKLY_CRON) ctx.waitUntil(sendWeeklyReport(env));
    else ctx.waitUntil(runReminders(env));
  },
};
