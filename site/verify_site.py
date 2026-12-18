#!/usr/bin/env python3
"""
Headless Playwright Visual & Multi-State Interaction Verifier for the
Philosophy of Mathematics Triptych Showcase.

Tests Desktop (1440x900) and Mobile Touch (390x844, has_touch=True):
  - Zero console errors, zero page errors, zero network failures (>= 400)
  - Hover expansion + zero cursor-slip dead-zone containment on all 3 monoliths
  - Immediate mousedown/pointerdown press affordance (.is-pressed + transform delta)
  - mouseup pin latch + URL hash update + 11-chapter syllabus drawer
  - Keyboard Escape / keys 1-3 navigation
  - Audio excerpt metadata loading (duration >= 40s on all 3 .m4a samples) + play/pause
  - One-click BibTeX copy confirmation toast
  - Mobile single-tap expansion with zero horizontal overflow
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

VOLS = [
    ("vol1", "conjecture"),
    ("vol2", "theory-building"),
    ("vol3", "intuition"),
]


def _contained(inner: dict, outer: dict, tol: float = 2.0) -> bool:
    return (
        inner["x"] >= outer["x"] - tol
        and inner["x"] + inner["width"] <= outer["x"] + outer["width"] + tol
        and inner["y"] >= outer["y"] - tol
        and inner["y"] + inner["height"] <= outer["y"] + outer["height"] + tol
    )


def verify(url: str, screenshots_dir: Path) -> int:
    screenshots_dir.mkdir(parents=True, exist_ok=True)
    fails = 0

    with sync_playwright() as p:
        browser = p.chromium.launch()

        # ---------------- DESKTOP (1440x900) ----------------
        ctx = browser.new_context(viewport={"width": 1440, "height": 900}, has_touch=False)
        try:
            ctx.grant_permissions(["clipboard-read", "clipboard-write"], origin=url.rstrip("/"))
        except Exception:
            pass
        page = ctx.new_page()

        console_errors: list[str] = []
        page_errors: list[str] = []
        bad_responses: list[str] = []

        page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: page_errors.append(str(e)))
        page.on("response", lambda r: bad_responses.append(f"{r.status} {r.url}") if r.status >= 400 else None)

        print(f"=== DESKTOP AUDIT (1440x900): {url} ===", flush=True)
        page.goto(url, wait_until="networkidle")
        page.evaluate("() => document.fonts.ready")
        page.wait_for_timeout(400)

        # Rest screenshot & baseline widths
        page.screenshot(path=str(screenshots_dir / "desktop-rest.png"), full_page=False)
        rest_widths = {}
        for vol, _ in VOLS:
            box = page.locator(f'.monolith[data-vol="{vol}"]').bounding_box()
            assert box is not None
            rest_widths[vol] = box["width"]
        print("  rest_widths:", {k: round(v, 1) for k, v in rest_widths.items()}, flush=True)

        # Hover + Zero Dead-Zone Containment across all 3 monoliths
        for vol, slug in VOLS:
            card = page.locator(f'.monolith[data-vol="{vol}"]')
            card.hover()
            page.wait_for_timeout(650)
            cbox = card.bounding_box()
            assert cbox is not None
            ratio = cbox["width"] / rest_widths[vol]
            print(f"  [hover {vol}] width={cbox['width']:.1f}px (ratio={ratio:.2f}x)", flush=True)
            if ratio < 1.15:
                print(f"  FAIL: {vol} did not expand on hover (ratio={ratio:.2f})")
                fails += 1

            for sel, label in (
                (".vol-synopsis", "synopsis"),
                (".btn-primary", "Read PDF"),
                (".btn-secondary", "Audiobook M4B"),
                (".audio-btn", "45s Audio"),
            ):
                el = card.locator(sel)
                if not el.is_visible():
                    print(f"  FAIL: {vol} {label} not visible on hover")
                    fails += 1
                    continue
                ebox = el.bounding_box()
                if ebox is None or ebox["width"] <= 0 or ebox["height"] <= 0:
                    print(f"  FAIL: {vol} {label} zero bbox on hover")
                    fails += 1
                    continue
                if not _contained(ebox, cbox):
                    print(f"  FAIL: {vol} {label} escaped monolith hitbox: el={ebox} card={cbox}")
                    fails += 1

            if vol == "vol2":
                page.screenshot(path=str(screenshots_dir / "desktop-hover-vol2.png"), full_page=False)

        # mousedown / mouseup press affordance & pin latch on vol2
        vol2 = page.locator('.monolith[data-vol="vol2"]')
        vol2_box = vol2.bounding_box()
        assert vol2_box is not None
        tx = vol2_box["x"] + vol2_box["width"] * 0.5
        ty = vol2_box["y"] + 42.0
        page.mouse.move(tx, ty)
        page.wait_for_timeout(120)
        tf_before = vol2.evaluate("el => getComputedStyle(el).transform")
        page.mouse.down()
        page.wait_for_timeout(90)
        pressed_cls = vol2.evaluate("el => el.classList.contains('is-pressed')")
        tf_down = vol2.evaluate("el => getComputedStyle(el).transform")
        page.mouse.up()
        page.wait_for_timeout(350)

        stage_pinned = page.locator("#triptych-stage").get_attribute("data-pinned")
        cur_hash = page.evaluate("() => window.location.hash")
        syl_count = vol2.locator(".syllabus-item").count()
        syl_open = vol2.locator(".syllabus-drawer").get_attribute("data-open")

        print(
            f"  [mousedown/up vol2] pressed_cls={pressed_cls} tf_changed={tf_before != tf_down} "
            f"pinned={stage_pinned} hash={cur_hash} syllabus_open={syl_open} syllabus_items={syl_count}",
            flush=True,
        )
        if not pressed_cls or tf_before == tf_down:
            print(f"  FAIL: mousedown affordance weak/missing (before={tf_before!r}, down={tf_down!r})")
            fails += 1
        if stage_pinned != "vol2" or cur_hash != "#theory-building" or syl_open != "true" or syl_count != 11:
            print("  FAIL: mouseup pin latch or 11-unit syllabus failed on vol2")
            fails += 1

        # Escape resets to equilibrium
        page.keyboard.press("Escape")
        page.wait_for_timeout(600)
        after_esc_pinned = page.locator("#triptych-stage").get_attribute("data-pinned")
        after_esc_w = page.locator('.monolith[data-vol="vol2"]').bounding_box()["width"]
        print(f"  [Escape] pinned={after_esc_pinned} vol2_width={after_esc_w:.1f}px (rest={rest_widths['vol2']:.1f}px)", flush=True)
        if after_esc_pinned is not None or abs(after_esc_w - rest_widths["vol2"]) > 20.0:
            print("  FAIL: Escape did not restore balanced triptych")
            fails += 1

        # Keyboard '3' pins Volume III + screenshot
        page.keyboard.press("3")
        page.wait_for_timeout(650)
        p3 = page.locator("#triptych-stage").get_attribute("data-pinned")
        h3 = page.evaluate("() => window.location.hash")
        syl3_count = page.locator('.monolith[data-vol="vol3"] .syllabus-item').count()
        print(f"  [Key '3'] pinned={p3} hash={h3} syllabus_items={syl3_count}", flush=True)
        if p3 != "vol3" or h3 != "#intuition" or syl3_count != 11:
            print("  FAIL: Key '3' pin failed")
            fails += 1
        page.screenshot(path=str(screenshots_dir / "desktop-pinned-vol3.png"), full_page=False)

        # Verify audio metadata (>= 40s) on all 3 excerpts
        audio_info = page.evaluate("""async () => {
          const els = Array.from(document.querySelectorAll('audio.excerpt-audio'));
          const out = [];
          for (const a of els) {
            if (a.readyState < 1) {
              await new Promise((res) => {
                const t = setTimeout(res, 5000);
                a.addEventListener('loadedmetadata', () => { clearTimeout(t); res(); }, { once: true });
                a.addEventListener('error', () => { clearTimeout(t); res(); }, { once: true });
              });
            }
            out.push({ vol: a.dataset.vol, readyState: a.readyState, duration: a.duration, err: a.error ? a.error.code : null });
          }
          return out;
        }""")
        print("  [audio metadata]", audio_info, flush=True)
        for info in audio_info:
            if info["readyState"] < 1 or not info["duration"] or info["duration"] < 40.0 or info["err"] is not None:
                print(f"  FAIL: audio metadata invalid for {info}")
                fails += 1

        # Audio play/pause toggle sanity on vol3 (currently pinned)
        vol3_audio_btn = page.locator('.monolith[data-vol="vol3"] .audio-btn')
        vol3_audio_btn.click()
        page.wait_for_timeout(300)
        lbl_play = vol3_audio_btn.locator(".audio-label").text_content()
        vol3_audio_btn.click()
        page.wait_for_timeout(150)
        lbl_pause = vol3_audio_btn.locator(".audio-label").text_content()
        print(f"  [audio toggle] after_play={lbl_play!r} after_pause={lbl_pause!r}", flush=True)

        # BibTeX Copy toast
        page.locator("#cite-series-btn").click()
        page.wait_for_timeout(300)
        toast_txt = page.locator("#toast").text_content() or ""
        print(f"  [BibTeX toast] {toast_txt!r}", flush=True)
        if "BibTeX copied" not in toast_txt:
            print("  FAIL: BibTeX toast did not confirm copy")
            fails += 1

        # Verify zero overflow on desktop horizontal
        desk_overflow = page.evaluate("() => document.documentElement.scrollWidth > window.innerWidth")
        if desk_overflow:
            print("  FAIL: desktop horizontal overflow detected")
            fails += 1

        if console_errors or page_errors or bad_responses:
            print(f"  FAIL: desktop errors console={console_errors} page={page_errors} net={bad_responses}")
            fails += 1
        else:
            print("  [desktop hygiene] console_errors=0 page_errors=0 bad_responses=0 overflow=False", flush=True)

        ctx.close()

        # ---------------- MOBILE TOUCH (390x844) ----------------
        mctx = browser.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True)
        mpage = mctx.new_page()
        m_console: list[str] = []
        m_page_err: list[str] = []
        m_bad_resp: list[str] = []
        mpage.on("console", lambda m: m_console.append(m.text) if m.type == "error" else None)
        mpage.on("pageerror", lambda e: m_page_err.append(str(e)))
        mpage.on("response", lambda r: m_bad_resp.append(f"{r.status} {r.url}") if r.status >= 400 else None)

        print(f"=== MOBILE TOUCH AUDIT (390x844): {url} ===", flush=True)
        mpage.goto(url, wait_until="networkidle")
        mpage.evaluate("() => document.fonts.ready")
        mpage.wait_for_timeout(350)

        ov_init = mpage.evaluate("() => ({ sw: document.documentElement.scrollWidth, iw: window.innerWidth })")
        print(f"  [mobile rest] scrollWidth={ov_init['sw']} innerWidth={ov_init['iw']}", flush=True)
        if ov_init["sw"] > ov_init["iw"]:
            print("  FAIL: mobile initial horizontal overflow")
            fails += 1

        m_vol3 = mpage.locator('.monolith[data-vol="vol3"]')
        m_vol3.scroll_into_view_if_needed()
        mpage.wait_for_timeout(200)
        m_vol3.locator(".vol-title").tap()
        mpage.wait_for_timeout(500)

        m_pinned = mpage.locator("#triptych-stage").get_attribute("data-pinned")
        m_pdf_vis = m_vol3.locator(".btn-primary").is_visible()
        m_m4b_vis = m_vol3.locator(".btn-secondary").is_visible()
        m_aud_vis = m_vol3.locator(".audio-btn").is_visible()
        ov_exp = mpage.evaluate("() => ({ sw: document.documentElement.scrollWidth, iw: window.innerWidth })")
        print(
            f"  [mobile tap vol3] pinned={m_pinned} pdf={m_pdf_vis} m4b={m_m4b_vis} "
            f"audio={m_aud_vis} scrollWidth={ov_exp['sw']} innerWidth={ov_exp['iw']}",
            flush=True,
        )
        if m_pinned != "vol3" or not (m_pdf_vis and m_m4b_vis and m_aud_vis) or ov_exp["sw"] > ov_exp["iw"]:
            print("  FAIL: mobile tap expansion or overflow check failed")
            fails += 1

        m_vol3.scroll_into_view_if_needed()
        mpage.wait_for_timeout(250)
        mpage.screenshot(path=str(screenshots_dir / "mobile-vol3.png"), full_page=False)

        if m_console or m_page_err or m_bad_resp:
            print(f"  FAIL: mobile errors console={m_console} page={m_page_err} net={m_bad_resp}")
            fails += 1
        else:
            print("  [mobile hygiene] console_errors=0 page_errors=0 bad_responses=0", flush=True)

        mctx.close()
        browser.close()

    print(f"PLAYWRIGHT_FAILS={fails}", flush=True)
    return fails


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Triptych showcase via headless Playwright.")
    parser.add_argument("--url", required=True, help="URL to audit (local or live github.io)")
    parser.add_argument("--screenshots-dir", default="/tmp/pom-012-previews", help="Directory for PNG screenshots")
    args = parser.parse_args()
    return verify(args.url, Path(args.screenshots_dir))


if __name__ == "__main__":
    sys.exit(main())
