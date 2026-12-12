"""Regenera os screenshots reais do README (featured/destaques/catalog).

Uso: python scripts/capture_previews.py
Requer: pip install playwright && playwright install chromium
"""
from playwright.sync_api import sync_playwright

BASE = "https://github.com/777SevenSeven/horas-complementares"

SHOTS = [
    (BASE, "Featured opportunities", "featured-preview.png"),
    (BASE + "/blob/main/CATALOG.md", None, "catalog-preview.png"),
]


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1280, "height": 900},
                        device_scale_factor=2)
        for url, anchor, out in SHOTS:
            pg.goto(url, wait_until="domcontentloaded")
            pg.wait_for_timeout(3000)
            if anchor:
                pg.get_by_role("heading", name=anchor).first \
                  .scroll_into_view_if_needed()
                pg.wait_for_timeout(800)
            pg.screenshot(path=out)
            print("capturado:", out)

        # collections/destaques/index.md
        pg.goto(BASE + "/tree/main/collections/destaques",
                wait_until="domcontentloaded")
        pg.wait_for_timeout(2500)
        pg.get_by_role("link", name="index.md").first.click()
        pg.wait_for_timeout(2500)
        pg.screenshot(path="destaques-preview.png")
        print("capturado: destaques-preview.png")
        b.close()


if __name__ == "__main__":
    main()
