"""Render #card-1 .. #card-N elements from an HTML file to PNG via Playwright."""

import argparse
import os
from pathlib import Path
from playwright.sync_api import sync_playwright


def render_cards(html_path: Path, out_dir: Path, count: int) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    uri = html_path.resolve().as_uri()

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="msedge")
        except Exception:
            browser = p.chromium.launch(channel="chrome")

        page = browser.new_page(viewport={"width": 1280, "height": 1440}, device_scale_factor=1)
        page.goto(uri, wait_until="networkidle")
        page.evaluate("document.fonts.ready")

        for i in range(1, count + 1):
            locator = page.locator(f"#card-{i}")
            out_file = out_dir / f"card_{i}.png"
            locator.screenshot(path=str(out_file))
            print(f"Saved {out_file}")

        browser.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Render HTML cards to PNG")
    parser.add_argument("html", type=Path, help="Path to HTML file with #card-1..#card-N")
    parser.add_argument("out_dir", type=Path, help="Output directory for PNG files")
    parser.add_argument("--count", type=int, default=5, help="Number of cards (#card-1..N)")
    args = parser.parse_args()
    render_cards(args.html, args.out_dir, args.count)


if __name__ == "__main__":
    main()
