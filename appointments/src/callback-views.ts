// "Call-back requests" page: people who asked for a call on vocalzz.com.
import { html } from "hono/html";
import type { User } from "./auth.ts";
import { bestTimeLabel, topicLabel } from "./callback.ts";
import { formatDateTime } from "./time.ts";
import { layout } from "./views.ts";

type Flash = { type: "ok" | "error"; text: string } | undefined;

export interface CallbackRow {
  id: number; phone: string; topic: string | null; best_time: string | null; page: string | null; from_ad: number;
  gclid: string | null; status: string; handled_at: string | null; created_at: string;
}

const utc = (s: string) => new Date(s.replace(" ", "T") + "Z");
const pretty = (phone: string) => `+91 ${phone.slice(2, 7)} ${phone.slice(7)}`;

export function callbackBanner(count: number) {
  if (!count) return "";
  return html`<a class="card send-banner" style="border-color:#16a34a" href="/callbacks"><strong>📞 ${count} call-back request${count === 1 ? "" : "s"} from the website: please call</strong><span>Open →</span></a>`;
}

export function callbacksPage(user: User, rows: CallbackRow[], flash?: Flash) {
  const open = rows.filter((r) => r.status === "new"), done = rows.filter((r) => r.status !== "new");
  const card = (r: CallbackRow) => html`<div class="card cb-card${r.status === "new" ? " cb-new" : ""}">
<div class="cb-top"><strong>${pretty(r.phone)}</strong>${r.from_ad ? html`<span class="pill wait">Google ad</span>` : ""}</div>
<div class="muted">${formatDateTime(utc(r.created_at))}</div>
<div>About: <strong>${topicLabel(r.topic)}</strong> · Best time: <strong>${bestTimeLabel(r.best_time)}</strong></div>
${r.page ? html`<div class="muted">From page: ${r.page}</div>` : ""}
<div class="cb-actions"><a class="btn" href="tel:+${r.phone}">📞 Call</a><a class="btn secondary" href="https://wa.me/${r.phone}" target="_blank" rel="noopener">💬 WhatsApp</a>
${r.status === "new"
    ? html`<form method="post" action="/callbacks/${r.id}/done"><button class="btn secondary">✓ Mark as called</button></form>`
    : html`<form method="post" action="/callbacks/${r.id}/reopen"><button class="btn secondary small">Move back to "to call"</button></form>`}</div>
</div>`;
  return layout("Call-back requests", user, html`<style>
.cb-card{display:grid;gap:4px}.cb-new{border:2px solid #16a34a}.cb-top{display:flex;gap:10px;align-items:center;font-size:18px}
.cb-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:6px}.cb-actions .btn,.cb-actions form{margin:0}
</style>
<h1>📞 Call-back requests</h1>
<p class="muted">From the "Request a call back" button on vocalzz.com. Each person agreed to a call or WhatsApp about their enquiry. After calling, add them on the Patients page as usual (contact: phone call; source: Google ad if marked).</p>
<h2>To call (${open.length})</h2>
${open.length ? open.map(card) : html`<p class="muted">Nobody waiting. 🎉</p>`}
${done.length ? html`<h2>Already called</h2>${done.slice(0, 50).map(card)}` : ""}`, flash);
}
