#!/usr/bin/env python3
"""
generate_org_chart_html.py
Generates the modern, publication-grade HTML/CSS/SVG vector organizational chart
for PPAPP using the extracted physical board staff pictures from extracted_staff_pictures/.
"""

import os
import json
import base64

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON_PATH = os.path.join(BASE_DIR, "staff_data", "ppapp_org_chart.json")
OUTPUT_HTML = os.path.join(BASE_DIR, "progress", "logbook-images", "Day-01", "PPAPP_Organization_Chart_Vector.html")
REPORT_HTML = os.path.join(BASE_DIR, "report", "PPAPP_Organization_Chart_Vector.html")
IMAGES_DIR = os.path.join(BASE_DIR, "progress", "logbook-images", "Day-01")

def image_to_base64(rel_path):
    full_path = os.path.join(IMAGES_DIR, rel_path)
    if os.path.exists(full_path):
        with open(full_path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode("utf-8")
            ext = os.path.splitext(full_path)[1].lower()
            mime = "image/jpeg" if ext in [".jpg", ".jpeg"] else "image/png"
            return f"data:{mime};base64,{b64}"
    print(f"Warning: image not found: {full_path}")
    return ""

def generate_html():
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    meta = data["meta"]
    top = data["top_management"]
    divisions = data["divisions"]
    
    # Base64 images for top management
    chair_b64 = image_to_base64(top["chairman"]["image"])
    deputy_b64 = image_to_base64(top["deputy_chairman"]["image"])
    dir_b64 = image_to_base64(top["director"]["image"])
    
    html = f"""<!DOCTYPE html>
<html lang="ms">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{meta["title"]} — {meta["organization"]}</title>
<style>
  :root {{
    --bg-main: #0B132B;
    --card-bg: #FFFFFF;
    --navy-dark: #0A1628;
    --navy-blue: #1C2E4A;
    --accent-blue: #1B4994;
    --accent-gold: #C9A84C;
    --text-primary: #0F172A;
    --text-muted: #475569;
    --border-color: #E2E8F0;
  }}

  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}

  body {{
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
    background: #0D1B2A;
    background-image: 
      radial-gradient(circle at 50% 0%, #1E3A8A 0%, transparent 50%),
      linear-gradient(180deg, #0A1128 0%, #0F172A 100%);
    color: #FFFFFF;
    padding: 24px;
    display: flex;
    justify-content: center;
    align-items: flex-start;
    min-height: 100vh;
  }}

  .chart-canvas {{
    width: 2700px;
    background: #FFFFFF;
    border-radius: 16px;
    box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.4);
    overflow: hidden;
    color: var(--text-primary);
    position: relative;
    border: 3px solid #1E293B;
  }}

  /* HEADER */
  .chart-header {{
    background: linear-gradient(135deg, #0A1628 0%, #1C2E4A 50%, #0F172A 100%);
    color: #FFFFFF;
    padding: 32px 48px 24px 48px;
    text-align: center;
    position: relative;
    border-bottom: 5px solid var(--accent-gold);
  }}

  .header-decor {{
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 6px;
    background: linear-gradient(90deg, #C9A84C, #2D6CDF, #C9A84C);
  }}

  .org-title {{
    font-size: 34px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #FFFFFF;
    margin-bottom: 6px;
  }}

  .org-name {{
    font-size: 26px;
    font-weight: 700;
    color: #FCD34D;
    letter-spacing: 1.5px;
    margin-bottom: 8px;
  }}

  .org-meta {{
    font-size: 15px;
    color: #94A3B8;
    font-weight: 500;
    letter-spacing: 0.5px;
  }}

  .vision-badge {{
    display: inline-block;
    margin-top: 12px;
    padding: 6px 20px;
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(201, 168, 76, 0.4);
    border-radius: 30px;
    font-size: 13px;
    color: #E2E8F0;
    font-weight: 600;
  }}

  /* BODY */
  .chart-body {{
    padding: 36px 28px 48px 28px;
    background: #F8FAFC;
    background-image: radial-gradient(#CBD5E1 1px, transparent 1px);
    background-size: 24px 24px;
  }}

  /* TOP MANAGEMENT TIER */
  .top-management-tier {{
    display: flex;
    flex-direction: column;
    align-items: center;
    margin-bottom: 36px;
    position: relative;
  }}

  .board-row {{
    display: flex;
    gap: 28px;
    margin-bottom: 24px;
  }}

  .executive-card {{
    width: 380px;
    background: #FFFFFF;
    border: 2px solid #CBD5E1;
    border-radius: 12px;
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.08);
    display: flex;
    overflow: hidden;
    position: relative;
  }}

  .executive-card.chairman {{
    border-color: #B45309;
    background: #FFFBEB;
  }}
  .executive-card.chairman::before {{
    content: '';
    position: absolute;
    top: 0; left: 0; bottom: 0;
    width: 6px;
    background: #D97706;
  }}

  .executive-card.deputy {{
    border-color: #1E3A8A;
    background: #EFF6FF;
  }}
  .executive-card.deputy::before {{
    content: '';
    position: absolute;
    top: 0; left: 0; bottom: 0;
    width: 6px;
    background: #2563EB;
  }}

  .executive-card.director {{
    width: 440px;
    border: 3px solid #1B4994;
    background: #FFFFFF;
    box-shadow: 0 12px 28px rgba(27, 73, 148, 0.2);
  }}
  .executive-card.director::before {{
    content: '';
    position: absolute;
    top: 0; left: 0; bottom: 0;
    width: 8px;
    background: #C9A84C;
  }}

  .card-photo {{
    width: 120px;
    height: 155px;
    object-fit: cover;
    background: #E2E8F0;
    flex-shrink: 0;
    border-right: 1px solid #E2E8F0;
  }}

  .director-photo-large {{
    width: 140px;
    height: 175px;
    object-fit: cover;
    background: #E2E8F0;
    flex-shrink: 0;
    border-right: 2px solid #CBD5E1;
  }}

  .card-details {{
    flex: 1;
    padding: 14px 16px;
    display: flex;
    flex-direction: column;
    justify-content: center;
  }}

  .card-role-tag {{
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 0.8px;
    text-transform: uppercase;
    color: #1B4994;
    margin-bottom: 2px;
  }}

  .card-name {{
    font-size: 16px;
    font-weight: 700;
    color: #0F172A;
    margin-bottom: 6px;
    line-height: 1.25;
  }}

  .director-name-large {{
    font-size: 19px;
    font-weight: 800;
    color: #0A1628;
    margin-bottom: 6px;
    line-height: 1.2;
  }}

  .grade-badge {{
    display: inline-block;
    align-self: flex-start;
    padding: 3px 8px;
    border-radius: 4px;
    font-size: 10px;
    font-weight: 700;
    background: #F1F5F9;
    color: #334155;
    border: 1px solid #CBD5E1;
  }}

  .grade-gold {{
    background: #FEF3C7;
    color: #92400E;
    border-color: #FCD34D;
  }}

  /* DIVISIONS GRID */
  .divisions-container {{
    display: grid;
    grid-template-columns: repeat(6, 1fr);
    gap: 18px;
    position: relative;
    margin-top: 10px;
  }}

  .division-col {{
    background: #FFFFFF;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.05);
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }}

  .division-header {{
    padding: 14px 10px;
    color: #FFFFFF;
    font-weight: 800;
    font-size: 13px;
    text-align: center;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    min-height: 60px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-bottom: 3px solid rgba(0,0,0,0.15);
    line-height: 1.3;
  }}

  .division-content {{
    padding: 14px 10px;
    display: flex;
    flex-direction: column;
    gap: 14px;
    flex: 1;
    background: #FAFAFA;
  }}

  .section-label {{
    font-size: 10px;
    font-weight: 800;
    text-transform: uppercase;
    color: #64748B;
    letter-spacing: 0.8px;
    margin-bottom: 6px;
    padding-bottom: 3px;
    border-bottom: 1px dashed #CBD5E1;
  }}

  /* STAFF CARD COMPONENT */
  .staff-card {{
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 8px;
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.04);
    display: flex;
    overflow: hidden;
    padding: 6px 8px;
    gap: 8px;
    align-items: center;
    transition: transform 0.15s ease;
  }}

  .staff-card:hover {{
    transform: translateY(-2px);
    box-shadow: 0 5px 12px rgba(0, 0, 0, 0.08);
  }}

  .staff-card.head-card {{
    border-left: 4px solid #1E3A8A;
    background: #F8FAFC;
    border-color: #CBD5E1;
  }}

  .staff-thumb {{
    width: 60px;
    height: 78px;
    border-radius: 4px;
    object-fit: cover;
    background: #E2E8F0;
    border: 1px solid #CBD5E1;
    flex-shrink: 0;
  }}

  .staff-info {{
    flex: 1;
    min-width: 0;
  }}

  .staff-name {{
    font-size: 12px;
    font-weight: 700;
    color: #0F172A;
    margin-bottom: 2px;
    line-height: 1.25;
    word-break: break-word;
  }}

  .staff-role {{
    font-size: 10px;
    color: #475569;
    font-weight: 600;
    margin-bottom: 3px;
    line-height: 1.2;
  }}

  .unit-box {{
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 8px;
    padding: 8px;
    display: flex;
    flex-direction: column;
    gap: 8px;
  }}

  .unit-title {{
    font-size: 10px;
    font-weight: 800;
    color: #334155;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    padding-left: 4px;
    border-left: 3px solid #64748B;
  }}

  /* FOOTER */
  .chart-footer {{
    background: #0F172A;
    color: #94A3B8;
    padding: 16px 32px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 12px;
    border-top: 1px solid #1E293B;
  }}

  .footer-legend {{
    display: flex;
    gap: 16px;
  }}

  .legend-item {{
    display: flex;
    align-items: center;
    gap: 6px;
  }}

  .legend-color {{
    width: 12px;
    height: 12px;
    border-radius: 3px;
  }}
</style>
</head>
<body>

<div class="chart-canvas">
  <div class="chart-header">
    <div class="header-decor"></div>
    <div class="org-title">{meta["title"]}</div>
    <div class="org-name">{meta["organization"]}</div>
    <div class="org-meta">{meta["subtitle"]}</div>
    <div class="vision-badge">Visi 2030: {meta["vision"]}</div>
  </div>

  <div class="chart-body">
    <!-- TOP MANAGEMENT -->
    <div class="top-management-tier">
      <div class="board-row">
        <!-- CHAIRMAN -->
        <div class="executive-card chairman">
          <img class="card-photo" src="{chair_b64}" alt="{top['chairman']['name']}">
          <div class="card-details">
            <div class="card-role-tag" style="color: #B45309;">{top["chairman"]["title"]}</div>
            <div class="card-name">{top["chairman"]["name"]}</div>
            <div class="grade-badge grade-gold">{top["chairman"]["grade"]}</div>
          </div>
        </div>

        <!-- DEPUTY CHAIRMAN -->
        <div class="executive-card deputy">
          <img class="card-photo" src="{deputy_b64}" alt="{top['deputy_chairman']['name']}">
          <div class="card-details">
            <div class="card-role-tag">{top["deputy_chairman"]["title"]}</div>
            <div class="card-name">{top["deputy_chairman"]["name"]}</div>
            <div class="grade-badge">{top["deputy_chairman"]["grade"]}</div>
          </div>
        </div>
      </div>

      <!-- DIRECTOR -->
      <div class="executive-card director">
        <img class="director-photo-large" src="{dir_b64}" alt="{top['director']['name']}">
        <div class="card-details">
          <div class="card-role-tag" style="color: #1B4994; font-size: 13px;">{top["director"]["title"]}</div>
          <div class="director-name-large">{top["director"]["name"]}</div>
          <div class="grade-badge grade-gold">{top["director"]["grade"]}</div>
        </div>
      </div>
    </div>

    <!-- 6 DIVISIONS -->
    <div class="divisions-container">
"""

    for div in divisions:
        color = div["theme_color"]
        head = div["head"]
        head_b64 = image_to_base64(head["image"])
        
        deputy_html = ""
        if "deputy" in div:
            dep = div["deputy"]
            dep_b64 = image_to_base64(dep["image"])
            deputy_html = f"""
            <div class="staff-card" style="border-left: 4px solid {color};">
              <img class="staff-thumb" src="{dep_b64}" alt="{dep['name']}">
              <div class="staff-info">
                <div class="staff-name">{dep['name']}</div>
                <div class="staff-role">{dep['title']}</div>
                <div class="grade-badge">{dep['grade']}</div>
              </div>
            </div>
            """
            
        units_html = ""
        for unit in div.get("units", []):
            members_html = ""
            for m in unit["members"]:
                m_b64 = image_to_base64(m["image"])
                members_html += f"""
                <div class="staff-card">
                  <img class="staff-thumb" src="{m_b64}" alt="{m['name']}">
                  <div class="staff-info">
                    <div class="staff-name">{m['name']}</div>
                    <div class="staff-role">{m['title']}</div>
                    <div class="grade-badge">{m['grade']}</div>
                  </div>
                </div>
                """
            units_html += f"""
            <div class="unit-box">
              <div class="unit-title" style="border-left-color: {color};">{unit['name']}</div>
              {members_html}
            </div>
            """

        html += f"""
      <div class="division-col">
        <div class="division-header" style="background: {color};">
          {div["name"]}
        </div>
        <div class="division-content">
          <div class="section-label">Ketua Bahagian</div>
          <div class="staff-card head-card" style="border-left-color: {color};">
            <img class="staff-thumb" src="{head_b64}" alt="{head['name']}">
            <div class="staff-info">
              <div class="staff-name">{head['name']}</div>
              <div class="staff-role">{head['title']}</div>
              <div class="grade-badge">{head['grade']}</div>
            </div>
          </div>
          {deputy_html}
          <div class="section-label" style="margin-top: 6px;">Unit Operasi</div>
          {units_html}
        </div>
      </div>
"""

    html += f"""
    </div>
  </div>

  <div class="chart-footer">
    <div>Sumber: Gambar Papan Paparan Carta Organisasi Rasmi PPAPP (Diekstrak daripada PPAPP_Organization_Chart_Combined.jpg)</div>
    <div class="footer-legend">
      <div class="legend-item"><div class="legend-color" style="background:#1E3A8A;"></div>Khidmat Pengurusan</div>
      <div class="legend-item"><div class="legend-color" style="background:#047857;"></div>Pembangunan Koleksi</div>
      <div class="legend-item"><div class="legend-color" style="background:#B45309;"></div>Perancangan</div>
      <div class="legend-item"><div class="legend-color" style="background:#0284C7;"></div>Teknologi Maklumat</div>
      <div class="legend-item"><div class="legend-color" style="background:#7C3AED;"></div>Perkhidmatan Maklumat</div>
      <div class="legend-item"><div class="legend-color" style="background:#C026D3;"></div>Rangkaian Perpustakaan</div>
    </div>
    <div>Latihan Industri IML310 • Diploma Informatik Perpustakaan (IM144) UiTM</div>
  </div>
</div>

</body>
</html>
"""

    with open(OUTPUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Generated Vector HTML: {OUTPUT_HTML}")
    
    with open(REPORT_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Copied to Report Vector HTML: {REPORT_HTML}")
    return OUTPUT_HTML

if __name__ == "__main__":
    generate_html()
