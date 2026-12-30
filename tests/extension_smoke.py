"""Run with Python Playwright and its Chromium build. All HTTP(S) traffic is mocked."""
import json
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
EXTENSION = ROOT / "extension" if (ROOT / "extension/manifest.json").exists() else ROOT
START = "https://demo.test/"
HTML = """
<a id="plain" href="/article?token=private">Article</a>
<a id="duplicate" href="/article?token=private">Duplicate</a>
<a id="medium" title="Original" href="https://verify.example/">Review</a>
<a id="high" href="https://verify-login.example/"><img alt="Offer" width="80" height="40"></a>
<a href="mailto:help@example.org">Email</a>
<a href="javascript:void(0)">Script</a>
"""


with sync_playwright() as pw:
    context = pw.chromium.launch_persistent_context(
        "", channel="chromium", headless=True,
        args=[f"--disable-extensions-except={EXTENSION}", f"--load-extension={EXTENSION}"],
    )
    requests = []
    logs = []

    def intercept(route):
        requests.append(route.request.url)
        route.fulfill(content_type="text/html", body=HTML if route.request.url == START else "Fixture")

    context.route("https://**/*", intercept)
    context.route("http://**/*", intercept)
    page = context.pages[0]
    page.on("console", lambda msg: logs.append(
        msg.args[0].json_value() if msg.type == "table" else msg.text
    ))
    popup = context.new_page()
    popup.goto("chrome://extensions-internals/")
    extensions = json.loads(popup.locator("body").inner_text())
    ext_id = next(e["id"] for e in extensions if e["name"] == "CyberShield")
    popup.goto(f"chrome-extension://{ext_id}/popup.html")
    page.bring_to_front()
    page.goto(START)
    medium = page.locator("#medium")
    high = page.locator("#high")
    expect(medium).to_have_css("outline-style", "dashed")
    expect(high.locator("img")).to_have_css("outline-style", "solid")
    assert "mock" in medium.get_attribute("title")
    assert "CyberShield: 3 new links detected" in logs
    assert "Clickable Image" in str(logs) and "private" not in str(logs)

    def scan(expected):
        popup.evaluate("document.querySelector('#scan').click()")
        expect(popup.locator("#result")).to_have_text(expected)

    scan("4 links detected · 1 suspicious · 1 high risk (mock)")
    page.evaluate("""() => {
        const copy = document.querySelector('#medium').cloneNode(true);
        copy.id = 'copy';
        copy.href = '/article';
        document.body.append(copy);
    }""")
    copy = page.locator("#copy")
    expect(copy).not_to_have_attribute("data-cybershield-risk", "suspicious", timeout=1500)
    assert "CyberShield" not in (copy.get_attribute("title") or "")
    copy.evaluate("a => a.remove()")
    page.evaluate("""() => {
        const a = document.createElement('a');
        a.href = document.querySelector('#high').href;
        document.body.append(a);
    }""")
    expect(page.locator('[data-cybershield-risk="high"]')).to_have_count(2)
    medium.evaluate("a => a.href = '/article'")
    expect(medium).to_have_attribute("title", "Original")
    expect(medium).not_to_have_attribute("data-cybershield-risk", "suspicious")
    scan("5 links detected · 0 suspicious · 2 high risk (mock)")
    assert sum("new links detected" in str(line) for line in logs) == 1
    page.evaluate("document.body.lastElementChild.remove()")
    medium.evaluate("a => a.href = 'https://verify.example/'")
    expect(medium).to_have_attribute("data-cybershield-risk", "suspicious")
    medium.evaluate("a => a.removeAttribute('href')")
    expect(medium).to_have_attribute("title", "Original")
    medium.evaluate("""a => {
        a.href = 'https://user:private@example.org/path?token=private';
        a.title = 'Site title';
    }""")
    expect(medium).to_have_attribute("data-cybershield-risk", "high")
    assert "private" not in str(logs) and "private" not in medium.get_attribute("title")
    medium.evaluate("""a => {
        a.title = 'Updated by site';
        a.href = 'mailto:info@example.org';
    }""")
    expect(medium).not_to_have_attribute("data-cybershield-risk", "high")
    expect(medium).to_have_attribute("title", "Updated by site")
    page.evaluate("""() => {
        const section = document.createElement('section');
        const a = document.createElement('a');
        a.id = 'nested';
        a.href = 'https://verify.example/';
        section.append(a);
        document.body.append(section);
    }""")
    expect(page.locator("#nested")).to_have_attribute("data-cybershield-risk", "suspicious")
    page.evaluate("""() => {
        const base = document.createElement('base');
        base.href = 'https://verify-login.example/';
        document.head.append(base);
    }""")
    expect(page.locator("#plain")).to_have_attribute("data-cybershield-risk", "high")
    page.locator("base").evaluate("base => base.remove()")
    expect(page.locator("#plain")).not_to_have_attribute("data-cybershield-risk", "high")
    assert requests == [START], requests
    print("PASS unpacked MV3, detection, privacy, dynamic links, styles and popup")

    # Inspect accessible names and focus without opening the closed shadow root.
    session = context.new_cdp_session(page)

    def accessible(role, name):
        nodes = session.send("Accessibility.getFullAXTree")["nodes"]
        return next(n for n in nodes if n.get("role", {}).get("value") == role
                    and n.get("name", {}).get("value") == name)

    def warning():
        dialog = accessible("dialog", "CyberShield · High risk (mock)")
        assert "https://verify-login.example" in dialog["description"]["value"]
        back = accessible("button", "Go Back")
        assert any(p["name"] == "focused" and p["value"]["value"] for p in back["properties"])
        accessible("button", "Proceed Anyway")
        assert requests == [START], requests

    def proceed():
        page.keyboard.press("Tab")
        page.keyboard.press("Enter")

    high.locator("img").click()
    warning()
    page.keyboard.press("Enter")
    expect(high).to_be_focused()
    page.keyboard.press("Enter")
    warning()
    page.keyboard.press("Escape")
    expect(high).to_be_focused()
    high.click(button="middle")
    warning()
    high.evaluate("a => a.href = '/changed'")
    proceed()
    accessible("StaticText", "The link changed or disappeared. Go back and check it again.")
    page.keyboard.press("Escape")
    expect(high).to_be_focused()
    page.evaluate("""() => {
        const a = document.querySelector('#high');
        a.href = 'https://verify-login.example/confirmed';
        a.click();
    }""")
    assert requests == [START]
    high.click(modifiers=["Control"])
    warning()
    with context.expect_page() as opened:
        proceed()
    opened.value.wait_for_load_state()
    assert opened.value.url == "https://verify-login.example/confirmed"
    assert opened.value.evaluate("window.opener === null && document.referrer === ''")
    opened.value.close()
    expect(high).to_be_focused()
    high.click()
    with page.expect_navigation():
        proceed()
    assert requests == [START] + ["https://verify-login.example/confirmed"] * 2, requests
    print("PASS warning, cancellation, focus, stale link and explicit proceed in both tab modes")
    page.goto(START)
    page.evaluate("""() => {
        window.allowed = [];
        document.addEventListener('click', event => {
            window.allowed.push(event.target.id);
            event.preventDefault();
        });
    }""")
    page.locator("#plain").click()
    medium.click()
    assert page.evaluate("window.allowed") == ["plain", "medium"]
    page.goto("about:blank")
    scan("Open or refresh a supported webpage.")
    print("PASS ordinary and suspicious link handling and unavailable content script")
    context.close()
