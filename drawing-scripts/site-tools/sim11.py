# sim11.py <n-books> [site-dir] [start YYYY-MM-DD]: simulate the two-a-day shelf for 400 days by stepping the page's clock
import sys, json
from playwright.sync_api import sync_playwright
import http.server, threading, functools, socketserver
root = sys.argv[2] if len(sys.argv) > 2 else "/home/claude/site11"
START = [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "2026-12-15").split("-")]
socketserver.ThreadingTCPServer.allow_reuse_address = True
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 8783), functools.partial(http.server.SimpleHTTPRequestHandler, directory=root, **{}))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
days = []
with sync_playwright() as p:
    b = p.chromium.launch()
    import datetime
    for d in range(400):
        ctx = b.new_context()
        pg = ctx.new_page()
        pg.clock.install(time=(datetime.datetime(*START, 9) + datetime.timedelta(days=d)).isoformat())
        pg.goto("http://127.0.0.1:8783/index.html")
        pg.wait_for_timeout(300)
        days.append(pg.evaluate("Array.from(document.querySelectorAll('#shelf > *')).map(e => e.textContent.trim())"))
        ctx.close()
    b.close()
srv.shutdown()
n = int(sys.argv[1]) if len(sys.argv) > 1 else 19   # number of books on the shelf
seen = []
for d, s in enumerate(days[:40]):
    print(d, s)
flat = [x for s in days for x in s]
rounds = [flat[i:i + n] for i in range(0, len(flat), n)]
for r, chunk in enumerate(rounds):
    print("round", r, "distinct", len(set(chunk)), "of", len(chunk))
print("same pair twice in a day:", any(a == b for a, b in days))
print("book on two days in a row:", [d for d in range(1, len(days)) if set(days[d]) & set(days[d - 1])])
