import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.goto("file:///home/claude/story/"+(sys.argv[2] if len(sys.argv)>2 else "story.html")+""); pg.wait_for_timeout(500)
    pg.screenshot(path=sys.argv[1],type="jpeg",quality=92)
    b.close()
