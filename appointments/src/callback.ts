// Website "Request a call back" form (vocalzz.com): validation, the public endpoint's rules, and the alert.
import type { Env } from "./env.ts";
import { normalisePhone } from "./schedule.ts";
import { sendWhatsApp } from "./whatsapp.ts";

export const TOPICS: { key: string; label: string }[] = [
  { key: "late_talker", label: "Child not talking yet" },
  { key: "speech", label: "Unclear speech / speech therapy" },
  { key: "stammering", label: "Stammering" },
  { key: "ot", label: "OT / sensory" },
  { key: "adult", label: "Adult (speech, voice, stroke)" },
  { key: "home", label: "Therapy at home" },
  { key: "other", label: "Other" },
];
export const BEST_TIMES: { key: string; label: string }[] = [
  { key: "asap", label: "As soon as possible" },
  { key: "evening", label: "This evening" },
  { key: "morning", label: "Tomorrow morning" },
];
export const topicLabel = (k: string | null) => TOPICS.find((t) => t.key === k)?.label ?? "Not given";
export const bestTimeLabel = (k: string | null) => BEST_TIMES.find((t) => t.key === k)?.label ?? "Not given";

/** The sentence shown above the button; tapping the button is the consent (DPDP: clear affirmative action). */
export const CONSENT_TEXT = 'By tapping "Call me back", you agree that Vocalzz may call or WhatsApp you about this enquiry.';

export const ALLOWED_ORIGINS = new Set(["https://vocalzz.com", "https://www.vocalzz.com"]);

export interface CallbackInput { phone: string; topic: string | null; best_time: string; page: string | null; gclid: string | null; from_ad: number }

/** Checks a submitted form. Returns the clean values, or an error message for the visitor. */
export function parseCallback(body: Record<string, unknown>): { ok: true; data: CallbackInput } | { ok: false; error: string; spam?: boolean } {
  const s = (k: string) => (typeof body[k] === "string" ? (body[k] as string).trim() : "");
  if (s("website")) return { ok: false, error: "Rejected", spam: true }; // hidden field only bots fill in
  if (s("consent") !== "yes") return { ok: false, error: "Please tap Call me back to agree to a call." };
  const phone = normalisePhone(s("phone"));
  if (!phone) return { ok: false, error: "Please enter a valid 10-digit Indian mobile number." };
  const topic = TOPICS.some((t) => t.key === s("topic")) ? s("topic") : null;
  const best_time = BEST_TIMES.some((t) => t.key === s("best_time")) ? s("best_time") : "asap";
  const pageRaw = s("page");
  const page = /^\/[A-Za-z0-9/_-]{0,100}$/.test(pageRaw) ? pageRaw : null;
  const g = s("gclid");
  const gclid = /^[A-Za-z0-9_-]{10,200}$/.test(g) ? g : null;
  const from_ad = gclid || s("from_ad") === "1" ? 1 : 0;
  return { ok: true, data: { phone, topic, best_time, page, gclid, from_ad } };
}

export function corsHeaders(origin: string | undefined): Record<string, string> {
  const h: Record<string, string> = { Vary: "Origin" };
  if (origin && ALLOWED_ORIGINS.has(origin)) {
    h["Access-Control-Allow-Origin"] = origin;
    h["Access-Control-Allow-Methods"] = "POST, OPTIONS";
    h["Access-Control-Allow-Headers"] = "Content-Type";
    h["Access-Control-Max-Age"] = "86400";
  }
  return h;
}

/** WhatsApp alert to the clinic number (template vocalzz_callback_alert, sent from the API number). Logged on the Messages page. */
export async function whatsappCallbackAlert(env: Env, d: CallbackInput): Promise<void> {
  if (!env.CLINIC_WHATSAPP) return;
  try {
    await sendWhatsApp(env, {
      appointmentId: null, recipient: "therapist", to: env.CLINIC_WHATSAPP, kind: "callback_alert", template: "vocalzz_callback_alert",
      params: [`+91 ${d.phone.slice(2, 7)} ${d.phone.slice(7)}${d.from_ad ? " (Google ad)" : ""}`, topicLabel(d.topic), bestTimeLabel(d.best_time)],
    });
  } catch { /* the request is saved either way */ }
}

/** Phone alert through the free ntfy app (topic name kept secret in Cloudflare). No patient details are sent, only a nudge to open the app. */
export async function alertCallback(env: Env): Promise<void> {
  if (!env.NTFY_TOPIC) return;
  try {
    await fetch(`https://ntfy.sh/${encodeURIComponent(env.NTFY_TOPIC)}`, {
      method: "POST",
      headers: { Title: "New call-back request", Priority: "high", Tags: "telephone_receiver", Click: "https://book.vocalzz.com/callbacks" },
      body: "Someone asked for a call back on vocalzz.com. Tap to open the booking app.",
    });
  } catch { /* the request is saved either way */ }
}
