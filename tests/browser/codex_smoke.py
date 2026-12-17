"""Real Chromium smoke against the local, pinned discovery service.

Run separately from stdlib regressions; Playwright is a test-only dependency.
No model or public network calls from the browser. Do not save traces or
screenshots containing private canon.
"""
import json
import os
from pathlib import Path
import subprocess
import threading

from playwright.sync_api import sync_playwright, expect
from pathweave_runtime.discovery_api import make_server
from pathweave_runtime.hybrid_discovery import QueryProvider

DB=Path(os.environ["RUNNER_TEMP"])/"pathweave-discovery.sqlite"
SHA=subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip()
TOKEN="browser-fixture-token-not-a-production-secret"


def main():
    with make_server(DB,SHA,TOKEN,0,QueryProvider("ci-fixture-only",lambda _: [1,0,0])) as server:
        thread=threading.Thread(target=server.serve_forever,daemon=True)
        thread.start()
        base=f"http://127.0.0.1:{server.server_address[1]}"
        try:
            with sync_playwright() as pw:
                browser=pw.chromium.launch()
                page=browser.new_page(viewport={"width":1440,"height":900})
                errors=[]
                page.on("pageerror",lambda exc:errors.append(str(exc)))
                # No request may leave this local server.
                page.route("**/*",lambda r:r.continue_() if r.request.url.startswith(base+"/") else r.abort())
                page.goto(base+"/codex/")
                expect(page.locator("#workspace")).to_be_hidden()
                page.locator("#token").fill("x"*40)
                page.get_by_role("button",name="Unlock Codex").click()
                expect(page.locator("#login-error")).to_contain_text("Bearer")
                def login():
                    page.locator("#token").fill(TOKEN)
                    page.get_by_role("button",name="Unlock Codex").click()
                    expect(page.locator("#workspace")).to_be_visible()
                    expect(page.locator("#revision")).to_have_text(SHA)
                    page.locator("#canon").select_option("ASCENDANT")
                login()
                page.locator('[name="q"]').fill("Shadownet")
                page.get_by_role("button",name="Search",exact=True).last.click()
                expect(page.locator("#results article").first).to_be_visible()
                page.get_by_role("button",name="Inspect source").first.click()
                expect(page.locator("#inspector .source-text")).to_be_visible()
                expect(page.locator("#inspector")).to_contain_text("Blob")
                page.get_by_role("button",name="Semantic & hybrid search").click()
                page.locator('[name="q"]').fill("Shadownet")
                page.locator('[name="allow_partial"]').check()
                page.locator("#submit").click()
                expect(page.locator("#results")).to_contain_text("PARTIAL vector coverage")
                expect(page.locator("#results")).to_contain_text("weighted_reciprocal_rank_fusion")
                page.get_by_role("button",name="Inspect source").first.click()
                expect(page.locator("#inspector .source-text")).to_be_visible()
                page.get_by_role("button",name="Characters & identities").click()
                page.locator('[name="name"]').fill("PHILL")
                page.locator("#submit").click()
                page.get_by_role("button",name="Open profile").click()
                expect(page.locator("#results")).to_contain_text("Authoritative stat-sheet route")
                expect(page.locator("#results")).to_contain_text("Current character mirror")
                expect(page.locator("#results")).to_contain_text("Older mirror")
                page.get_by_role("button",name="Inspect",exact=True).first.click()
                expect(page.locator("#inspector .source-text")).to_be_visible()
                page.get_by_role("button",name="World state at event",exact=True).click()
                page.locator('[name="subject"]').fill("PHILL")
                page.locator('[name="predicate"]').fill("race")
                page.locator('[name="event"]').fill("EVT-PHILL-ELVEN-RETURN")
                page.locator("#submit").click()
                expect(page.locator("#results .state").first).to_have_text("SUPPORTED")
                expect(page.locator("#results .value").first).to_contain_text("Eidolon")
                page.get_by_role("button",name="Knowledge at event",exact=True).click()
                page.locator('[name="holder"]').fill("MIRA")
                page.locator('[name="fact"]').fill("phill-actual-a-race")
                page.locator('[name="event"]').fill("EVT-PHILL-ELVEN-RETURN")
                page.locator("#submit").click()
                expect(page.locator("#results .state").first).to_have_text("BELIEVED")
                expect(page.locator("#results .value").first).to_contain_text("Elf (A)")
                page.locator("#canon").select_option("ROOT")
                expect(page.locator("#results")).to_be_empty()
                expect(page.locator("#inspector .source-text")).to_have_count(0)
                page.locator("#canon").select_option("ASCENDANT")
                # Untrusted indexed evidence must remain literal text.
                def xss(route):
                    route.fulfill(status=200,content_type="application/json",body=json.dumps(
                        {"api_version":"1","indexed_commit":SHA,"authority":"discovery_only","data":
                         {"commit":SHA,"canon":"ASCENDANT","results":[{"title":"Synthetic browser evidence",
                           "excerpt":"<img src=x onerror=alert(1)>","path":"fixture","locator":"fixture","blob":"fixture"}]}}))
                page.route("**/v1/search?*",xss)
                page.get_by_role("button",name="Search",exact=True).first.click()
                page.locator('[name="q"]').fill("synthetic")
                page.locator("#submit").click()
                expect(page.locator("#results")).to_contain_text("<img src=x onerror=alert(1)>")
                expect(page.locator("#results img")).to_have_count(0)
                page.unroute("**/v1/search?*",xss)
                assert page.evaluate("localStorage.length===0 && sessionStorage.length===0")
                assert TOKEN not in page.url
                page.set_viewport_size({"width":390,"height":844})
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                page.get_by_role("button",name="Lock",exact=True).click()
                expect(page.locator("#workspace")).to_be_hidden()
                expect(page.locator("#results")).to_be_empty()
                expect(page.locator("#fields")).to_be_empty()
                expect(page.locator("#revision")).to_be_empty()
                login()
                page.reload()
                expect(page.locator("#workspace")).to_be_hidden()
                expect(page.locator("#token")).to_have_value("")
                assert not errors, f"Browser JavaScript errors: {len(errors)}"
                browser.close()
        finally:
            server.shutdown()
            thread.join(5)
    print("Codex Chromium smoke passed (no private artifacts retained).")


if __name__=="__main__":
    main()
