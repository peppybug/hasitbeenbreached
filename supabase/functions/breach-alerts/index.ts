// Has it been Breached? — breach alerts. Runs in Supabase (Edge Functions), started every hour by alerts.sql.
// It reads the public database from the site, finds companies with more breaches than last time, and emails
// everyone watching them through Resend. Needs one secret: RESEND_API_KEY. Supabase provides the rest.
// Deploy with "Verify JWT" turned off: runs are protected by the secret header from alerts.sql instead.

const SITE = "https://hasitbeenbreached.com";
const FROM = "Has it been Breached? <alerts@hasitbeenbreached.com>";
const REPLY_TO = "contact@hasitbeenbreached.com";
const MAX_COMPANIES_PER_RUN = 40; // more than this at once is more likely a data mistake than real news

const SB_URL = Deno.env.get("SUPABASE_URL")!;
// Newer projects provide secret keys as SUPABASE_SECRET_KEYS (JSON); older ones as SUPABASE_SERVICE_ROLE_KEY.
function secretKey() {
  try { const k = JSON.parse(Deno.env.get("SUPABASE_SECRET_KEYS") || "{}"); const v = k.default || Object.values(k)[0]; if (v) return String(v); } catch (_) { /* fall through */ }
  return Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") || "";
}
const SB_KEY = secretKey();
// New-style sb_secret_ keys go in the apikey header only; old JWT keys also go in Authorization.
const AUTH: Record<string, string> = SB_KEY.startsWith("sb_") ? { apikey: SB_KEY } : { apikey: SB_KEY, Authorization: "Bearer " + SB_KEY };
const RESEND = Deno.env.get("RESEND_API_KEY") || "";
const SELF = SB_URL + "/functions/v1/breach-alerts";

type Breach = { title: string; date: string; affected?: string; categories?: string[]; status?: string };
type Company = { name: string; website?: string; breaches: Breach[] };
type Row = { company_slug: string; breach_count: number; keys: string[] };

async function db(path: string, init: RequestInit = {}) {
  const r = await fetch(SB_URL + "/rest/v1/" + path, {
    ...init,
    headers: { ...AUTH, "Content-Type": "application/json", ...(init.headers || {}) },
  });
  if (!r.ok) throw new Error("database " + path.split("?")[0] + ": " + r.status + " " + (await r.text()));
  const t = await r.text();
  return t ? JSON.parse(t) : null;
}
const rpc = (name: string, args: unknown) => db("rpc/" + name, { method: "POST", body: JSON.stringify(args) });

// Same rule as slug() in assets/search.js and tools/build_pages.py.
export function slug(s: string) {
  return String(s).normalize("NFKD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
}
const key = (s: string, b: Breach) => s + "|" + b.date;
const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
function nice(d: string) { const [y, m] = d.split("-"); return m ? MONTHS[+m - 1] + " " + y : y; }
function esc(s: unknown) {
  return String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]!));
}

// Compare the live database with what we saw last time. Returns new breaches per company and the rows to save.
export function diff(companies: Company[], rows: Row[]) {
  const seen = new Map(rows.map((r) => [r.company_slug, r]));
  const save: Row[] = [];
  const fresh = new Map<string, { company: Company; breaches: Breach[] }>();
  for (const c of companies) {
    const s = slug(c.name), keys = c.breaches.map((b) => key(s, b)), old = seen.get(s);
    if (!old) { save.push({ company_slug: s, breach_count: keys.length, keys }); continue; } // new company: nobody can be watching it yet
    const changed = old.breach_count !== keys.length || keys.join() !== old.keys.join();
    if (changed) save.push({ company_slug: s, breach_count: keys.length, keys });
    const added = keys.length - old.breach_count;
    if (added <= 0) continue; // a corrected date or title is not news
    const was = new Set(old.keys);
    let list = c.breaches.filter((b) => !was.has(key(s, b)));
    list.sort((a, b) => (a.date < b.date ? 1 : -1));
    list = list.slice(0, added);
    if (!list.length) list = [...c.breaches].sort((a, b) => (a.date < b.date ? 1 : -1)).slice(0, added);
    fresh.set(s, { company: c, breaches: list });
  }
  return { save, fresh, seeding: rows.length === 0 };
}

export function email(to: { email: string; full_name: string; unsub_token: string; slugs: string[] }, fresh: Map<string, { company: Company; breaches: Breach[] }>) {
  const items = to.slugs.filter((s) => fresh.has(s)).map((s) => ({ s, ...fresh.get(s)! }));
  const first = (to.full_name || "").trim().split(/\s+/)[0];
  const subject = items.length === 1
    ? "New data breach on record: " + items[0].company.name
    : "New data breaches for " + items.length + " companies on your watchlist";
  const unsub = SITE + "/unsubscribe.html?t=" + to.unsub_token;

  const html: string[] = [], text: string[] = [];
  const hi = first ? "Hi " + first + "," : "Hi,";
  const intro = items.length === 1
    ? "A new data breach has been added to our records for " + items[0].company.name + ", a company on your watchlist."
    : "New data breaches have been added to our records for companies on your watchlist.";
  text.push(hi, "", intro, "");
  for (const it of items) {
    const url = SITE + "/company/" + it.s + ".html";
    for (const b of it.breaches) {
      const data = (b.categories || []).join(", ");
      text.push(it.company.name + ": " + b.title + " (" + nice(b.date) + ")");
      if (b.affected) text.push("Affected: " + b.affected);
      if (data) text.push("Data exposed: " + data);
      text.push("Read more: " + url, "");
      html.push(
        '<tr><td style="padding:18px 20px;border:1px solid #DADCE3;border-left:4px solid #B3261E;border-radius:12px;background:#ffffff">' +
        '<p style="margin:0 0 4px;font-size:13px;color:#5B6075">' + esc(it.company.name) + " · " + esc(nice(b.date)) + "</p>" +
        '<p style="margin:0 0 10px;font-size:18px;font-weight:700;color:#14172B">' + esc(b.title) + "</p>" +
        (b.affected ? '<p style="margin:0 0 6px;font-size:15px;color:#14172B"><strong>Affected:</strong> ' + esc(b.affected) + "</p>" : "") +
        (data ? '<p style="margin:0 0 14px;font-size:15px;color:#14172B"><strong>Data exposed:</strong> ' + esc(data) + "</p>" : "") +
        '<a href="' + esc(url) + '" style="display:inline-block;padding:10px 16px;border-radius:10px;background:#105BFF;color:#ffffff;font-weight:600;font-size:15px;text-decoration:none">Read the full record</a>' +
        '</td></tr><tr><td style="height:12px"></td></tr>');
    }
  }
  const co = items.length === 1 ? "this company" : "these companies";
  const todo = "What to do: if you have an account with " + co + ", change your password there and anywhere you reused it, and watch for emails pretending to be from " + (items.length === 1 ? "them" : "these companies") + ".";
  const why = "You get this email because " + co + (items.length === 1 ? " is" : " are") + " on your Has it been Breached? watchlist.";
  text.push(todo, "");
  text.push("Your watchlist: " + SITE + "/account.html", "", why, "Turn off breach alerts: " + unsub);

  const body =
    '<!doctype html><html><body style="margin:0;padding:0;background:#F0F0F0">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F0F0F0"><tr><td align="center" style="padding:28px 16px">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:560px;font-family:-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;color:#14172B">' +
    '<tr><td style="padding:0 0 20px;font-size:17px;font-weight:700">Has it been Breached?</td></tr>' +
    '<tr><td style="padding:0 0 6px;font-size:16px">' + esc(hi) + "</td></tr>" +
    '<tr><td style="padding:0 0 18px;font-size:16px;line-height:1.5">' + esc(intro) + "</td></tr>" +
    html.join("") +
    '<tr><td style="padding:6px 0 18px;font-size:15px;line-height:1.5;color:#14172B"><strong>What to do:</strong>' + esc(todo.slice(11)) + '</td></tr>' +
    '<tr><td style="padding:0 0 24px;font-size:15px"><a href="' + SITE + '/account.html" style="color:#105BFF">Open your watchlist</a></td></tr>' +
    '<tr><td style="padding:16px 0 0;border-top:1px solid #DADCE3;font-size:13px;line-height:1.5;color:#5B6075">' + esc(why) + " " +
    '<a href="' + esc(unsub) + '" style="color:#5B6075">Turn off breach alerts</a>.</td></tr>' +
    "</table></td></tr></table></body></html>";

  return {
    from: FROM, to: [to.email], reply_to: REPLY_TO, subject, html: body, text: text.join("\n"),
    headers: { "List-Unsubscribe": "<" + SELF + "?unsub=" + to.unsub_token + ">, <" + unsub + ">", "List-Unsubscribe-Post": "List-Unsubscribe=One-Click" },
  };
}

async function send(messages: unknown[]) {
  for (let i = 0; i < messages.length; i += 100) {
    const r = await fetch("https://api.resend.com/emails/batch", {
      method: "POST",
      headers: { Authorization: "Bearer " + RESEND, "Content-Type": "application/json" },
      body: JSON.stringify(messages.slice(i, i + 100)),
    });
    if (!r.ok) throw new Error("resend: " + r.status + " " + (await r.text()));
  }
}

async function run() {
  const res = await fetch(SITE + "/data/breaches.json", { headers: { "cache-control": "no-cache" } });
  if (!res.ok) throw new Error("site: " + res.status);
  const companies: Company[] = (await res.json()).companies;
  if (!Array.isArray(companies) || companies.length < 100) throw new Error("site: unexpected database contents");
  const rows: Row[] = await db("alert_state?select=company_slug,breach_count,keys");
  const { save, fresh, seeding } = diff(companies, rows);

  let sent = 0, note = "";
  if (seeding) note = "first run: recorded " + save.length + " companies, no emails sent";
  else if (fresh.size > MAX_COMPANIES_PER_RUN) note = fresh.size + " companies changed at once; recorded without emailing";
  else if (fresh.size) {
    if (!RESEND) throw new Error("RESEND_API_KEY is not set");
    const people = await rpc("alert_recipients", { p_slugs: [...fresh.keys()] });
    const messages = people.map((p: any) => email(p, fresh));
    await send(messages);
    sent = messages.length;
  }
  if (save.length) {
    await db("alert_state?on_conflict=company_slug", {
      method: "POST", headers: { Prefer: "resolution=merge-duplicates" },
      body: JSON.stringify(save.map((r) => ({ ...r, updated_at: new Date().toISOString() }))),
    });
  }
  return { companies_with_new_breaches: [...fresh.keys()], emails_sent: sent, rows_saved: save.length, note };
}

const json = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status, headers: { "Content-Type": "application/json" } });

Deno.serve(async (req) => {
  const u = new URL(req.url);
  // One-click unsubscribe from the email's List-Unsubscribe header (RFC 8058).
  const t = u.searchParams.get("unsub");
  if (t) {
    if (req.method !== "POST" || !/^[0-9a-f-]{36}$/i.test(t)) return json({ error: "use the link in the email" }, 400);
    await rpc("alerts_unsubscribe", { p_token: t });
    return json({ ok: true });
  }
  if (req.method !== "POST") return json({ error: "not found" }, 404);
  const secret = await rpc("alerts_cron_secret", {});
  if (!secret || req.headers.get("x-cron-secret") !== secret) return json({ error: "forbidden" }, 403);
  try {
    const out = await run();
    console.log(JSON.stringify(out));
    return json(out);
  } catch (e) {
    console.error(String(e));
    return json({ error: String(e) }, 500);
  }
});
