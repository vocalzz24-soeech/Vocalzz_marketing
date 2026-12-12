// Patients list as a CSV or PDF download (owner, 12 Dec 2026): one row per patient with enquiry date, how they found us,
// how they contacted us and notes, so real leads can be compared with Google Ads. Names and phone numbers are left out
// unless the download asks for them (full=1), so the file can be shared for analysis without personal details.
import { PDFDocument, StandardFonts, rgb, type PDFFont } from "pdf-lib";
import { channelLabel, sourceLabel } from "./sources.ts";

export interface ExportRow {
  id: number; name: string; phone: string; added_on: string | null; enquiry_time: string | null; source: string | null;
  contact_channel: string | null; ad_group: string | null; ad_match: string | null; visit_pref: string | null;
  status: string; notes: string | null; latest_note: string | null;
}

const VISIT: Record<string, string> = { clinic: "At the clinic", home: "At home", online: "Online", any: "Any" };
const dmy = (d: string | null) => (d ? d.split("-").reverse().join("-") : "");

function columns(full: boolean): [string, (r: ExportRow) => string][] {
  return [
    ["Patient no.", (r) => String(r.id)],
    ...(full ? [["Name", (r: ExportRow) => r.name], ["Phone", (r: ExportRow) => r.phone]] as [string, (r: ExportRow) => string][] : []),
    ["Enquiry date", (r) => dmy(r.added_on)],
    ["Enquiry time", (r) => r.enquiry_time ?? ""],
    ["How they found us", (r) => sourceLabel(r.source)],
    ["How they contacted us", (r) => channelLabel(r.contact_channel)],
    ["Ad group", (r) => r.ad_group ?? ""],
    ["Ad match", (r) => r.ad_match ?? ""],
    ["Visit preference", (r) => (r.visit_pref ? VISIT[r.visit_pref] ?? r.visit_pref : "")],
    ["Status", (r) => r.status],
    ["Admin note", (r) => r.notes ?? ""],
    ["Latest conversation note", (r) => r.latest_note ?? ""],
  ];
}

export function patientsCsv(rows: ExportRow[], full: boolean): string {
  const cols = columns(full);
  const cell = (s: string) => (/[",\n\r]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s);
  // Leading BOM so Excel opens Hindi and ₹ correctly.
  return "﻿" + [cols.map(([h]) => h), ...rows.map((r) => cols.map(([, f]) => f(r)))].map((line) => line.map(cell).join(",")).join("\r\n") + "\r\n";
}

/** Standard PDF fonts only know Western characters; anything else becomes "?" instead of breaking the PDF. */
const safe = (s: string) => s.replace(/[–—]/g, "-").replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/₹/g, "Rs ").replace(/[\r\n\t]+/g, " ").replace(/[^\x20-\x7e\xa0-\xff]/g, "?");

function wrap(f: PDFFont, s: string, size: number, max: number, maxLines = 4): string[] {
  const words = safe(s).split(/\s+/).filter(Boolean);
  const out: string[] = [];
  let line = "";
  for (const w of words) {
    const t = line ? `${line} ${w}` : w;
    if (f.widthOfTextAtSize(t, size) <= max) { line = t; continue; }
    if (line) out.push(line);
    line = w;
    while (f.widthOfTextAtSize(line, size) > max && line.length > 1) { // very long word: hard cut
      let cut = line; while (cut.length > 1 && f.widthOfTextAtSize(cut, size) > max) cut = cut.slice(0, -1);
      out.push(cut); line = line.slice(cut.length);
    }
  }
  if (line) out.push(line);
  if (out.length > maxLines) { out.length = maxLines; out[maxLines - 1] = out[maxLines - 1].replace(/.{0,3}$/, "..."); }
  return out.length ? out : [""];
}

export async function patientsPdf(rows: ExportRow[], full: boolean, title: string, clinic: string): Promise<Uint8Array> {
  const doc = await PDFDocument.create();
  const font = await doc.embedFont(StandardFonts.Helvetica), bold = await doc.embedFont(StandardFonts.HelveticaBold);
  const W = 841.89, H = 595.28, M = 28, size = 7.5, lh = 9.5; // A4 landscape
  const cols = columns(full);
  // Relative widths; notes get the most room.
  const weight: Record<string, number> = { "Patient no.": 0.75, Name: 1.3, Phone: 1.1, "Enquiry date": 0.9, "Enquiry time": 0.8, "How they found us": 1.5, "How they contacted us": 1.2,
    "Ad group": 0.9, "Ad match": 0.65, "Visit preference": 0.9, Status: 1.5, "Admin note": 1.8, "Latest conversation note": 2.4 };
  const total = cols.reduce((a, [h]) => a + (weight[h] ?? 1), 0);
  const widths = cols.map(([h]) => ((W - 2 * M) * (weight[h] ?? 1)) / total);
  const ink = rgb(0.04, 0.04, 0.04), muted = rgb(0.45, 0.45, 0.43), line = rgb(0.88, 0.88, 0.85), head = rgb(0.95, 0.96, 0.98);
  let page = doc.addPage([W, H]), y = H - M, pageNo = 1;
  const footer = () => page.drawText(safe(`${clinic} · ${title} · page ${pageNo}`), { x: M, y: 16, size: 7, font, color: muted });
  const header = () => {
    const hl = cols.map(([h], i) => wrap(bold, h, size, widths[i] - 6, 2));
    const rh = Math.max(...hl.map((l) => l.length)) * lh + 6;
    page.drawRectangle({ x: M, y: y - rh, width: W - 2 * M, height: rh, color: head });
    let x = M;
    hl.forEach((ls, i) => { ls.forEach((t, k) => page.drawText(t, { x: x + 3, y: y - 10 - k * lh, size, font: bold, color: ink })); x += widths[i]; });
    y -= rh;
  };
  page.drawText(safe(title), { x: M, y, size: 14, font: bold, color: ink }); y -= 16;
  page.drawText(safe(`${rows.length} patient${rows.length === 1 ? "" : "s"}${full ? "" : " · names and phone numbers left out"}`), { x: M, y, size: 9, font, color: muted }); y -= 14;
  header();
  for (const r of rows) {
    const cells = cols.map(([, f], i) => wrap(font, f(r), size, widths[i] - 6));
    const rh = Math.max(...cells.map((l) => l.length)) * lh + 5;
    if (y - rh < 30) { footer(); page = doc.addPage([W, H]); pageNo++; y = H - M; header(); }
    let x = M;
    cells.forEach((ls, i) => { ls.forEach((t, k) => page.drawText(t, { x: x + 3, y: y - 9 - k * lh, size, font, color: ink })); x += widths[i]; });
    y -= rh;
    page.drawLine({ start: { x: M, y }, end: { x: W - M, y }, thickness: 0.4, color: line });
  }
  if (!rows.length) page.drawText("No patients in this range.", { x: M, y: y - 14, size: 10, font, color: muted });
  footer();
  return doc.save();
}
