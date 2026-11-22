#!/usr/bin/env python3
"""
render_chart_export.py
Renders PPAPP_Organization_Chart_Vector.html to high-resolution PNG and PDF using Playwright.
"""

import os
import asyncio
from playwright.async_api import async_playwright

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML_PATH = os.path.join(BASE_DIR, "progress", "logbook-images", "Day-01", "PPAPP_Organization_Chart_Vector.html")
OUTPUT_PNG = os.path.join(BASE_DIR, "progress", "logbook-images", "Day-01", "PPAPP_Organization_Chart_Vector_Reconstructed.png")
OUTPUT_PDF = os.path.join(BASE_DIR, "progress", "logbook-images", "Day-01", "PPAPP_Organization_Chart_Vector_Reconstructed.pdf")

async def render():
    async with async_playwright() as p:
        # Launch headless Chromium
        browser = await p.chromium.launch()
        # Viewport large enough for full canvas
        page = await browser.new_page(viewport={"width": 2650, "height": 2200}, device_scale_factor=2)
        
        file_url = f"file:///{HTML_PATH.replace(os.sep, '/')}"
        print(f"Loading {file_url}...")
        await page.goto(file_url, wait_until="networkidle")
        
        # Wait a moment for layout stabilization
        await page.wait_for_timeout(1000)
        
        # Target the canvas element
        canvas_loc = page.locator(".chart-canvas")
        print(f"Capturing high-res screenshot to {OUTPUT_PNG}...")
        await canvas_loc.screenshot(path=OUTPUT_PNG)
        print("PNG capture complete!")
        
        # Also print to PDF (A3 Landscape)
        print(f"Generating PDF to {OUTPUT_PDF}...")
        await page.pdf(
            path=OUTPUT_PDF,
            format="A3",
            landscape=True,
            print_background=True,
            margin={"top": "10mm", "bottom": "10mm", "left": "10mm", "right": "10mm"}
        )
        print("PDF export complete!")
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(render())
