// FitCheck auto-DM webhook v4 (Instagram) — follow-gated DONE flow.
// Comment  : one private reply with a single DONE postback button (follow @fitcheck_.diaries first).
// Message  : DONE / postback DONE -> check is_user_follow_business -> links only if true; otherwise silent.
//            STOP / DELETE opt-out, START opt-in; ordinary DMs are ignored (no conversation).
// GET  : Meta webhook verification (hub.mode / hub.verify_token / hub.challenge)
// POST : comments, messages, messaging_postbacks (X-Hub-Signature-256 verified; fail closed).
// Config: private tables dm_config (keys meta, messages), events: dm_events, opt-outs: dm_optout.
const GRAPH = "https://graph.facebook.com/v27.0";
const enc = new TextEncoder();
const env = (n: string) => Deno.env.get(n) ?? "";
const SUPABASE_URL = env("SUPABASE_URL");
const SERVICE_KEY = env("SUPABASE_SERVICE_ROLE_KEY") || env("SUPABASE_ANON_KEY");
const authHeaders = () => ({ apikey: SERVICE_KEY, Authorization: `Bearer ${SERVICE_KEY}`, Accept: "application/json" });

async function dbGet(path: string): Promise<any[]> {
  try {
    const r = await fetch(`${SUPABASE_URL}/rest/v1/${path}`, { headers: authHeaders() });
    if (!r.ok) return [];
    const j = await r.json();
    return Array.isArray(j) ? j : [];
  } catch { return []; }
}
async function dbInsert(table: string, row: Record<string, unknown>): Promise<number | null> {
  try {
    const r = await fetch(`${SUPABASE_URL}/rest/v1/${table}`, {
      method: "POST",
      headers: { ...authHeaders(), "Content-Type": "application/json", Prefer: "return=representation" },
      body: JSON.stringify(row),
    });
    if (!r.ok) return null;
    const rows = await r.json();
    return Array.isArray(rows) && rows[0]?.id ? Number(rows[0].id) : null;
  } catch { return null; }
}
async function dbPatch(table: string, id: number | null, row: Record<string, unknown>): Promise<void> {
  if (!id) return;
  try {
    await fetch(`${SUPABASE_URL}/rest/v1/${table}?id=eq.${id}`, {
      method: "PATCH",
      headers: { ...authHeaders(), "Content-Type": "application/json", Prefer: "return=minimal" },
      body: JSON.stringify(row),
    });
  } catch { /* ignore */ }
}
async function dbUpsert(table: string, row: Record<string, unknown>, onConflict: string): Promise<void> {
  try {
    await fetch(`${SUPABASE_URL}/rest/v1/${table}?on_conflict=${onConflict}`, {
      method: "POST",
      headers: { ...authHeaders(), "Content-Type": "application/json", Prefer: "resolution=merge-duplicates,return=minimal" },
      body: JSON.stringify(row),
    });
  } catch { /* ignore */ }
}
async function dbDeleteEq(table: string, column: string, value: string): Promise<void> {
  try {
    await fetch(`${SUPABASE_URL}/rest/v1/${table}?${column}=eq.${encodeURIComponent(value)}`, {
      method: "DELETE", headers: { ...authHeaders(), Prefer: "return=minimal" },
    });
  } catch { /* ignore */ }
}
async function getConfig(key: string, fallback: Record<string, unknown>): Promise<any> {
  const rows = await dbGet(`dm_config?key=eq.${encodeURIComponent(key)}&select=value`);
  return rows.length ? rows[0].value : fallback;
}
async function seen(eventKey: string): Promise<boolean> {
  return (await dbGet(`dm_events?event_key=eq.${encodeURIComponent(eventKey)}&select=id`)).length > 0;
}
async function optedOut(igsid: string): Promise<boolean> {
  return (await dbGet(`dm_optout?igsid=eq.${encodeURIComponent(igsid)}&select=igsid`)).length > 0;
}
async function graphPost(token: string, path: string, body: Record<string, unknown>): Promise<any> {
  const r = await fetch(`${GRAPH}/${path}`, {
    method: "POST",
    headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const txt = await r.text();
  let parsed: any = {};
  try { parsed = JSON.parse(txt); } catch { parsed = { raw: txt.slice(0, 300) }; }
  if (!r.ok) throw new Error(`Graph ${r.status}: ${JSON.stringify(parsed).slice(0, 300)}`);
  return parsed;
}
async function isFollowing(token: string, igsid: string): Promise<boolean | null> {
  try {
    const r = await fetch(`${GRAPH}/${igsid}?fields=is_user_follow_business`, { headers: { Authorization: `Bearer ${token}` } });
    if (!r.ok) return null;
    const j = await r.json();
    return typeof j.is_user_follow_business === "boolean" ? j.is_user_follow_business : null;
  } catch { return null; }
}
async function verifySignature(raw: string, header: string | null, secret: string): Promise<boolean> {
  // Fail closed: if the app secret is missing or the header is malformed, reject.
  if (!secret) return false;
  if (!header || !header.startsWith("sha256=")) return false;
  const key = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", key, enc.encode(raw));
  const hex = Array.from(new Uint8Array(sig)).map((b) => b.toString(16).padStart(2, "0")).join("");
  return header.slice(7) === hex;
}

function doneButtons() {
  // Single DONE postback button — user follows the profile on their own, then taps DONE / types DONE.
  return [{ type: "postback", payload: "DONE", title: "DONE" }];
}
function buttonAttachment(text: string, buttons: any[]) {
  return { type: "template", payload: { template_type: "button", text: String(text).slice(0, 640), buttons } };
}
async function sendButtonTemplate(meta: any, recipient: any, text: string, buttons: any[]) {
  return graphPost(meta.access_token, `${meta.ig_user_id}/messages`, {
    recipient, message: { attachment: buttonAttachment(text, buttons) },
  });
}
async function sendText(meta: any, recipient: any, text: string) {
  return graphPost(meta.access_token, `${meta.ig_user_id}/messages`, { recipient, message: { text: String(text).slice(0, 1000) } });
}
function linksText(messages: any): string {
  const links: Array<{ name?: string; url?: string }> = Array.isArray(messages?.links) ? messages.links : [];
  const lines = [String(messages?.links_intro ?? ""), ""];
  if (links.length === 0) lines.push("Links abhi ready nahi hain — thodi der me bhejte hain.");
  else links.forEach((l, i) => lines.push(`${i + 1}. ${l.name ?? "Link"} — ${l.url ?? ""}`));
  return lines.join("\n").trim();
}

async function handleComment(v: any, meta: any, messages: any): Promise<void> {
  const commentId = v?.id ? String(v.id) : "";
  const fromId = v?.from?.id ? String(v.from.id) : "";
  const username = v?.from?.username ? String(v.from.username) : "";
  const text = v?.text ? String(v.text) : "";
  if (!commentId || !fromId) return;
  if (fromId === String(meta.ig_user_id)) return;
  const eventKey = `comment:${commentId}`;
  if (await seen(eventKey)) return;
  if (await optedOut(fromId)) return;
  const eventId = await dbInsert("dm_events", { event_key: eventKey, kind: "comment", igsid: fromId, username, text, status: "pending" });
  try {
    const resp = await sendButtonTemplate(meta, { comment_id: commentId }, String(messages.follow_prompt ?? "Bhai pehle @fitcheck_.diaries ko follow karo, phir DONE likh ke bhejo — uske baad link bhej dunga. Reply STOP to opt-out"), doneButtons());
    await dbPatch("dm_events", eventId, { status: "private_reply_button_sent", detail: resp });
  } catch (e) {
    await dbPatch("dm_events", eventId, { status: "failed", detail: { error: String(e).slice(0, 300) } });
  }
}

async function handleMessage(v: any, meta: any, messages: any): Promise<void> {
  const senderId = v?.sender?.id ? String(v.sender.id) : "";
  const mid = v?.message?.mid ? String(v.message.mid) : "";
  const text = v?.message?.text ? String(v.message.text).trim() : "";
  const isEcho = Boolean(v?.message?.is_echo);
  if (!senderId || !mid || isEcho) return;
  if (senderId === String(meta.ig_user_id)) return;
  const eventKey = `msg:${mid}`;
  if (await seen(eventKey)) return;
  const eventId = await dbInsert("dm_events", { event_key: eventKey, kind: "message", igsid: senderId, text, status: "pending" });
  // No conversational replies. Silent privacy commands only.
  if (/^delete$/i.test(text)) {
    await dbUpsert("dm_optout", { igsid: senderId }, "igsid");
    await dbDeleteEq("dm_events", "igsid", senderId);
    return;
  }
  if (/^stop$/i.test(text)) {
    await dbUpsert("dm_optout", { igsid: senderId }, "igsid");
    await dbPatch("dm_events", eventId, { status: "opted_out" });
    return;
  }
  if (/^start$/i.test(text)) {
    await dbDeleteEq("dm_optout", "igsid", senderId);
    await dbPatch("dm_events", eventId, { status: "opt_in" });
    return;
  }
  // Opted-out users: no link sends on DONE (STOP/DELETE/START handled above).
  if (await optedOut(senderId)) {
    await dbPatch("dm_events", eventId, { status: "opted_out" });
    return;
  }
  if (/^done$/i.test(text)) {
    const following = await isFollowing(meta.access_token, senderId);
    if (following === true) {
      try {
        const resp = await sendText(meta, { id: senderId }, linksText(messages));
        await dbPatch("dm_events", eventId, { status: "links_sent", detail: { following, via: "message_done", resp } });
      } catch (e) { await dbPatch("dm_events", eventId, { status: "failed", detail: { following, error: String(e).slice(0, 300) } }); }
    } else {
      // Not following → DONE does nothing (no conversation / no reminder).
      await dbPatch("dm_events", eventId, { status: "blocked_not_following", detail: { following, via: "message_done" } });
    }
    return;
  }
  await dbPatch("dm_events", eventId, { status: "ignored_no_conversation" });
}

async function handlePostback(v: any, meta: any, messages: any): Promise<void> {
  const senderId = v?.sender?.id ? String(v.sender.id) : "";
  const payload = v?.postback?.payload ? String(v.postback.payload) : "";
  const mid = v?.postback?.mid ? String(v.postback.mid) : `${senderId}:${payload}:${Date.now()}`;
  if (!senderId || senderId === String(meta.ig_user_id)) return;
  const eventKey = `postback:${mid}`;
  if (await seen(eventKey)) return;
  const eventId = await dbInsert("dm_events", { event_key: eventKey, kind: "postback", igsid: senderId, text: payload, status: "pending" });
  if (payload !== "DONE") { await dbPatch("dm_events", eventId, { status: "ignored", detail: { payload } }); return; }
  if (await optedOut(senderId)) { await dbPatch("dm_events", eventId, { status: "opted_out", detail: { payload } }); return; }
  const following = await isFollowing(meta.access_token, senderId);
  if (following === true) {
    try {
      const resp = await sendText(meta, { id: senderId }, linksText(messages));
      await dbPatch("dm_events", eventId, { status: "links_sent", detail: { following, via: "postback_done", resp } });
    } catch (e) { await dbPatch("dm_events", eventId, { status: "failed", detail: { following, error: String(e).slice(0, 300) } }); }
  } else {
    // Not following → DONE does nothing (no reminder, no conversation).
    await dbPatch("dm_events", eventId, { status: "blocked_not_following", detail: { following, via: "postback_done" } });
  }
}

Deno.serve(async (req: Request) => {
  try {
    const url = new URL(req.url);
    const meta = await getConfig("meta", {});
    const messages = await getConfig("messages", {});
    if (req.method === "GET") {
      const mode = url.searchParams.get("hub.mode");
      const token = url.searchParams.get("hub.verify_token");
      const challenge = url.searchParams.get("hub.challenge") ?? "";
      if (mode === "subscribe" && token && token === meta.verify_token) {
        return new Response(challenge, { status: 200, headers: { "Content-Type": "text/plain" } });
      }
      return new Response("forbidden", { status: 403 });
    }
    if (req.method !== "POST") return new Response("method not allowed", { status: 405 });
    const raw = await req.text();
    if (!(await verifySignature(raw, req.headers.get("x-hub-signature-256"), String(meta.app_secret ?? "")))) {
      return new Response("invalid signature", { status: 401 });
    }
    let payload: any = {};
    try { payload = JSON.parse(raw); } catch { return new Response("bad json", { status: 400 }); }
    const entries: any[] = Array.isArray(payload.entry) ? payload.entry : [];
    for (const entry of entries) {
      for (const change of Array.isArray(entry.changes) ? entry.changes : []) {
        const v = change.value ?? {};
        if (change.field === "comments") await handleComment(v, meta, messages);
        else if (change.field === "messages") await handleMessage(v, meta, messages);
        else if (change.field === "messaging_postbacks") await handlePostback(v, meta, messages);
      }
      for (const m of Array.isArray(entry.messaging) ? entry.messaging : []) {
        if (m?.postback) await handlePostback(m, meta, messages);
        else if (m?.message) await handleMessage(m, meta, messages);
      }
    }
    return new Response("EVENT_RECEIVED", { status: 200 });
  } catch (e) {
    console.error("webhook error", e);
    return new Response("EVENT_RECEIVED", { status: 200 });
  }
});
