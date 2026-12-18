import os, sys, requests
cookie = os.environ.get("BILI_COOKIE", "").strip()
if not cookie:
    print("缺少 BILI_COOKIE"); sys.exit(1)
h = {"User-Agent": "Mozilla/5.0", "Cookie": cookie, "Referer": "https://manga.bilibili.com/"}
r = requests.post("https://manga.bilibili.com/twirp/activity.v1.Activity/ClockIn", headers=h, data={"platform": "android"}, timeout=30)
print("ClockIn:", r.status_code, r.text[:300])
try:
    j = r.json()
    code = j.get("code")
    msg = str(j.get("msg") or j.get("message") or "")
except Exception:
    code = None
    msg = ""
for name in ("GetClockInInfo", "ReceiveClockInReward", "ClockInReward", "GetClockInReward"):
    try:
        x = requests.post(f"https://manga.bilibili.com/twirp/activity.v1.Activity/{name}", headers=h, data={"platform": "android"}, timeout=30)
        print(name + ":", x.status_code, x.text)
    except Exception as e:
        print(name + ":", "ERROR", repr(e))
if code == 0:
    print("簽到成功")
elif ("already" in msg.lower() or code == "invalid_argument") and "platform" not in msg.lower():
    print("今日已簽到")
else:
    sys.exit(1)
