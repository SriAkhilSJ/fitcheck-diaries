import hashlib, hmac, json, sys, time, urllib.request, urllib.parse, urllib.error
from pathlib import Path
sys.path.insert(0, ".")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from boss_agent.env import load_env
env = load_env()
base = env["SUPABASE_URL"].rstrip("/") + "/functions/v1/ig-dm-webhook"
vt = Path("state/dm_verify_token.txt").read_text(encoding="utf-8").strip()
with urllib.request.urlopen(base + "?hub.mode=subscribe&hub.verify_token=" + urllib.parse.quote(vt) + "&hub.challenge=OKV5", timeout=30) as r:
    print("GET verify:", r.status, r.read().decode()[:20])
ig = env.get("IG_USER_ID", "")
def raw_post(raw, headers, tag):
    req = urllib.request.Request(base, data=raw, method="POST", headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            print(tag, "->", r.status, r.read().decode()[:30])
    except urllib.error.HTTPError as e:
        print(tag, "-> ERR", e.code, e.read().decode()[:80])
# 1) bad signature
raw_post(b'{"object":"instagram","entry":[]}', {"Content-Type":"application/json","X-Hub-Signature-256":"sha256=deadbeef"}, "bad-signature")
raw_post(b'{"object":"instagram","entry":[]}', {"Content-Type":"application/json"}, "missing-signature")
def post(payload, tag):
    raw = json.dumps(payload).encode()
    sig = hmac.new(env["IG_APP_SECRET"].encode(), raw, hashlib.sha256).hexdigest()
    raw_post(raw, {"Content-Type":"application/json","X-Hub-Signature-256":"sha256="+sig}, tag)
def msg(uid, mid, text):
    return {"object":"instagram","entry":[{"id":ig,"messaging":[{"sender":{"id":uid},"recipient":{"id":ig},"timestamp":1,"message":{"mid":mid,"text":text}}]}]}
def pb(uid, mid, payload):
    return {"object":"instagram","entry":[{"id":ig,"messaging":[{"sender":{"id":uid},"recipient":{"id":ig},"timestamp":1,"postback":{"mid":mid,"title":payload,"payload":payload}}]}]}
A="9995111101"; B="9995111102"; C="9995111103"
post(pb(A,"v5_fake_pb_done_1","DONE"), "A postback DONE")
time.sleep(1.5)
post(msg(A,"v5_fake_msg_done_1","DONE"), "A message DONE")
time.sleep(1.5)
post(msg(B,"v5_fake_msg_stop_1","STOP"), "B message STOP")
time.sleep(1.0)
post(msg(B,"v5_fake_msg_done_2","DONE"), "B message DONE (opted out)")
time.sleep(1.0)
post(pb(B,"v5_fake_pb_done_2","DONE"), "B postback DONE (opted out)")
time.sleep(1.0)
post(msg(B,"v5_fake_msg_start_1","START"), "B message START")
time.sleep(1.0)
post(pb(C,"v5_fake_pb_legacy_1","GET_LINK"), "C postback GET_LINK")
print("test ids:", A, B, C)
