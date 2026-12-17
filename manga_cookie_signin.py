import os, sys, requests
cookie = os.environ.get("BILI_COOKIE", "").strip()
if not cookie:
    print("缺少 BILI_COOKIE"); sys.exit(1)
h = {"User-Agent": "Mozilla/5.0", "Cookie": cookie, "Referer": "https://manga.bilibili.com/"}
r = requests.post("https://manga.bilibili.com/twirp/activity.v1.Activity/ClockIn", headers=h, data={"platform": "web"}, timeout=30)
print("ClockIn:", r.status_code, r.text[:300])
try:
    code = r.json().get("code")
except Exception:
    code = None
if code == 0:
    print("簽到成功")
elif code == "invalid_argument":
    print("今日已簽到")
else:
    sys.exit(1)
