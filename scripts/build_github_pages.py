"""
build_github_pages.py
======================
Generates the complete GitHub Pages web portal in docs/:
1. docs/index.html - Interactive, responsive, beautifully styled web presentation
   of IML310-INTERN-REPORT.md with sticky TOC navigation, search, and reading mode.
2. docs/IML310-INTERN-REPORT.md - Direct raw markdown host.
3. docs/IML310-INTERN-REPORT.docx - Direct master Word report download.
4. docs/media/report-figures - Image assets for web rendering.
5. docs/.nojekyll - GitHub Pages Jekyll bypass flag.
"""

import os
import shutil
import re
from pathlib import Path
from markdown_it import MarkdownIt

REPO_ROOT = Path(__file__).resolve().parents[1]
REPORT_MD = REPO_ROOT / "report" / "IML310-INTERN-REPORT.md"
REPORT_DOCX = REPO_ROOT / "report" / "IML310-INTERN-REPORT.docx"
DOCS_DIR = REPO_ROOT / "docs"
DOCS_MEDIA = DOCS_DIR / "media" / "report-figures"
SRC_MEDIA = REPO_ROOT / "media" / "report-figures"

def slugify(text):
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_-]+', '-', text)
    text = re.sub(r'^-+|-+$', '', text)
    return text

def main():
    print("Building GitHub Pages portal...")
    os.makedirs(DOCS_DIR, exist_ok=True)
    os.makedirs(DOCS_MEDIA, exist_ok=True)

    # 1. Copy Markdown and Word documents to docs/
    print("Copying report files to docs/...")
    shutil.copy2(REPORT_MD, DOCS_DIR / "IML310-INTERN-REPORT.md")
    shutil.copy2(REPORT_DOCX, DOCS_DIR / "IML310-INTERN-REPORT.docx")

    # 2. Copy image assets to docs/media/report-figures/
    print("Copying report figures to docs/media/report-figures/...")
    if SRC_MEDIA.exists():
        for img in SRC_MEDIA.glob("*.*"):
            if not img.name.endswith(".bak"):
                shutil.copy2(img, DOCS_MEDIA / img.name)

    # 3. Ensure .nojekyll exists
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")

    # 4. Read Markdown and parse to HTML
    print("Parsing Markdown to HTML...")
    md_content = REPORT_MD.read_text(encoding="utf-8")

    # Adjust image paths from ../media/report-figures/ to media/report-figures/
    md_web = md_content.replace("../media/report-figures/", "media/report-figures/")

    # Initialize MarkdownIt with tables
    md_parser = MarkdownIt("commonmark", {"linkify": False, "html": True}).enable("table")
    rendered_body = md_parser.render(md_web)

    # Add id attributes to headings (h1, h2, h3, h4) for TOC anchor linking
    def add_heading_ids(match):
        tag = match.group(1)
        attrs = match.group(2) or ""
        inner = match.group(3)
        # clean text for slug
        clean_text = re.sub(r'<[^>]+>', '', inner)
        h_id = slugify(clean_text)
        return f'<{tag} id="{h_id}"{attrs}>{inner}</{tag}>'

    rendered_body = re.sub(r'<(h[1-4])([^>]*)>(.*?)</\1>', add_heading_ids, rendered_body, flags=re.DOTALL)

    # Wrap tables in responsive div
    rendered_body = re.sub(r'(<table>.*?</table>)', r'<div class="table-container">\1</div>', rendered_body, flags=re.DOTALL)

    # 5. Build full HTML template
    html_page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>IML310 Industrial Training Final Report — Muhamad Nasrul Bin Hussain (PPAPP)</title>
  <meta name="description" content="Industrial Training Final Report (IML310) for Diploma in Library Informatics (IM144), UiTM Cawangan Kedah. Host: Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP).">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220%22%3E<text y=%2226%22 font-size=%2224%22>📚</text></svg>">
  
  <!-- Modern Clean Typography & Responsive Styles -->
  <style>
    :root {{
      --primary: #1e3a8a;
      --primary-light: #3b82f6;
      --primary-dark: #0f172a;
      --accent: #d97706;
      --bg-page: #f8fafc;
      --bg-card: #ffffff;
      --bg-sidebar: #0f172a;
      --text-main: #1e293b;
      --text-muted: #64748b;
      --border: #e2e8f0;
      --sidebar-width: 320px;
      --font-body: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}

    body {{
      font-family: var(--font-body);
      font-size: 15px;
      line-height: 1.65;
      color: var(--text-main);
      background-color: var(--bg-page);
      display: flex;
      min-height: 100vh;
    }}

    /* Sidebar Navigation */
    #sidebar {{
      width: var(--sidebar-width);
      background-color: var(--bg-sidebar);
      color: #f1f5f9;
      position: fixed;
      top: 0;
      left: 0;
      bottom: 0;
      overflow-y: auto;
      z-index: 1000;
      padding: 1.5rem 1rem;
      transition: transform 0.3s ease;
      display: flex;
      flex-direction: column;
    }}

    .sidebar-header {{
      padding-bottom: 1rem;
      border-bottom: 1px solid #334155;
      margin-bottom: 1rem;
    }}

    .sidebar-header h2 {{
      font-size: 1.1rem;
      font-weight: 700;
      color: #38bdf8;
      line-height: 1.3;
      margin-bottom: 0.25rem;
    }}

    .sidebar-header p {{
      font-size: 0.8rem;
      color: #94a3b8;
    }}

    .badge {{
      display: inline-block;
      padding: 0.2rem 0.5rem;
      font-size: 0.7rem;
      font-weight: 600;
      border-radius: 4px;
      background: rgba(56, 189, 248, 0.2);
      color: #38bdf8;
      margin-top: 0.5rem;
    }}

    .sidebar-nav {{
      flex: 1;
    }}

    .sidebar-nav ul {{
      list-style: none;
    }}

    .sidebar-nav li {{
      margin-bottom: 0.35rem;
    }}

    .sidebar-nav a {{
      display: block;
      color: #cbd5e1;
      text-decoration: none;
      font-size: 0.85rem;
      padding: 0.35rem 0.6rem;
      border-radius: 4px;
      transition: all 0.2s;
    }}

    .sidebar-nav a:hover {{
      background-color: #1e293b;
      color: #38bdf8;
      padding-left: 0.8rem;
    }}

    .sidebar-nav a.nav-h1 {{
      font-weight: 600;
      color: #f8fafc;
      margin-top: 0.75rem;
      font-size: 0.9rem;
    }}

    .sidebar-nav a.nav-h2 {{
      padding-left: 1.25rem;
      font-size: 0.8rem;
    }}

    .sidebar-footer {{
      padding-top: 1rem;
      border-top: 1px solid #334155;
      font-size: 0.75rem;
      color: #64748b;
    }}

    /* Main Container */
    #main {{
      margin-left: var(--sidebar-width);
      flex: 1;
      display: flex;
      flex-direction: column;
      min-width: 0;
    }}

    /* Top Bar */
    .top-bar {{
      position: sticky;
      top: 0;
      background: rgba(255, 255, 255, 0.95);
      backdrop-filter: blur(8px);
      border-bottom: 1px solid var(--border);
      padding: 0.75rem 2rem;
      display: flex;
      align-items: center;
      justify-content: space-between;
      z-index: 900;
      box-shadow: 0 1px 3px rgba(0,0,0,0.02);
    }}

    .top-bar-left {{
      display: flex;
      align-items: center;
      gap: 1rem;
    }}

    .menu-toggle {{
      display: none;
      background: none;
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 0.4rem 0.6rem;
      font-size: 1.1rem;
      cursor: pointer;
    }}

    .top-bar-title {{
      font-size: 0.95rem;
      font-weight: 600;
      color: var(--primary);
    }}

    .top-bar-actions {{
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }}

    .btn {{
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      padding: 0.45rem 0.85rem;
      font-size: 0.825rem;
      font-weight: 600;
      border-radius: 6px;
      text-decoration: none;
      transition: all 0.2s;
      cursor: pointer;
      border: 1px solid transparent;
    }}

    .btn-primary {{
      background: var(--primary);
      color: #fff;
    }}
    .btn-primary:hover {{ background: #172554; }}

    .btn-secondary {{
      background: #fff;
      color: var(--text-main);
      border-color: var(--border);
    }}
    .btn-secondary:hover {{ background: #f1f5f9; }}

    /* Content Area */
    .content-wrapper {{
      max-width: 960px;
      margin: 2rem auto;
      padding: 2.5rem 3rem;
      background: var(--bg-card);
      border-radius: 12px;
      box-shadow: 0 4px 20px rgba(0, 0, 0, 0.04);
      border: 1px solid var(--border);
      min-width: 0;
    }}

    /* Typography & Markdown Styling */
    h1 {{
      font-size: 1.75rem;
      color: var(--primary-dark);
      border-bottom: 2px solid var(--primary-light);
      padding-bottom: 0.5rem;
      margin-top: 2.5rem;
      margin-bottom: 1.25rem;
      line-height: 1.3;
    }}

    h2 {{
      font-size: 1.35rem;
      color: var(--primary);
      margin-top: 2rem;
      margin-bottom: 1rem;
      border-bottom: 1px solid var(--border);
      padding-bottom: 0.35rem;
    }}

    h3 {{
      font-size: 1.15rem;
      color: #334155;
      margin-top: 1.5rem;
      margin-bottom: 0.75rem;
    }}

    h4 {{
      font-size: 1.0rem;
      color: #475569;
      margin-top: 1.25rem;
      margin-bottom: 0.5rem;
    }}

    p {{
      margin-bottom: 1.15rem;
      text-align: justify;
      hyphens: auto;
    }}

    strong {{
      font-weight: 700;
      color: #0f172a;
    }}

    hr {{
      border: 0;
      height: 1px;
      background: var(--border);
      margin: 2.5rem 0;
    }}

    /* Responsive Tables */
    .table-container {{
      width: 100%;
      overflow-x: auto;
      margin: 1.5rem 0;
      border: 1px solid var(--border);
      border-radius: 8px;
    }}

    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.875rem;
      background: #fff;
    }}

    th, td {{
      padding: 0.75rem 1rem;
      border-bottom: 1px solid var(--border);
      vertical-align: top;
      text-align: left;
    }}

    th {{
      background: #f8fafc;
      font-weight: 700;
      color: var(--primary-dark);
      border-bottom: 2px solid #cbd5e1;
    }}

    tr:nth-child(even) td {{
      background: #fbfcfe;
    }}

    tr:hover td {{
      background: #f1f5f9;
    }}

    /* Images */
    img {{
      max-width: 100%;
      height: auto;
      border-radius: 8px;
      border: 1px solid var(--border);
      box-shadow: 0 2px 8px rgba(0,0,0,0.06);
      display: block;
      margin: 1.5rem auto 0.5rem auto;
    }}

    em {{
      display: block;
      text-align: center;
      font-size: 0.85rem;
      color: var(--text-muted);
      margin-bottom: 1.75rem;
      font-style: italic;
    }}

    /* Lists */
    ul, ol {{
      margin-left: 1.5rem;
      margin-bottom: 1.25rem;
    }}

    li {{
      margin-bottom: 0.4rem;
    }}

    /* Print Styles */
    @media print {{
      #sidebar, .top-bar {{ display: none !important; }}
      #main {{ margin-left: 0 !important; }}
      .content-wrapper {{
        box-shadow: none !important;
        border: none !important;
        padding: 0 !important;
        max-width: 100% !important;
      }}
      body {{ background: #fff !important; font-size: 11pt !important; }}
      h1, h2, h3 {{ page-break-after: avoid; }}
      tr, img {{ page-break-inside: avoid; }}
    }}

    /* Responsive Mobile */
    @media (max-width: 860px) {{
      #sidebar {{
        transform: translateX(-100%);
      }}
      #sidebar.active {{
        transform: translateX(0);
      }}
      #main {{
        margin-left: 0;
      }}
      .menu-toggle {{
        display: block;
      }}
      .content-wrapper {{
        padding: 1.5rem 1.25rem;
        margin: 1rem;
      }}
      .top-bar-title {{
        display: none;
      }}
    }}
  </style>
</head>
<body>

  <!-- Sidebar Navigation -->
  <aside id="sidebar">
    <div class="sidebar-header">
      <h2>UiTM IML310 Report</h2>
      <p>Muhamad Nasrul Bin Hussain</p>
      <span class="badge">Session 1, 2026/2027</span>
    </div>
    
    <nav class="sidebar-nav">
      <ul>
        <li><a href="#table-of-contents" class="nav-h1">Table of Contents</a></li>
        <li><a href="#list-of-tables">List of Tables</a></li>
        <li><a href="#list-of-figures">List of Figures</a></li>
        <li><a href="#list-of-abbreviations">List of Abbreviations</a></li>
        <li><a href="#10-introduction" class="nav-h1">1.0 Introduction</a></li>
        <li><a href="#11-introduction-to-industrial-training" class="nav-h2">1.1 Introduction</a></li>
        <li><a href="#12-objectives-of-industrial-training" class="nav-h2">1.2 Objectives</a></li>
        <li><a href="#20-organization-information" class="nav-h1">2.0 Organization Info</a></li>
        <li><a href="#21-background-of-the-organization" class="nav-h2">2.1 Background</a></li>
        <li><a href="#22-vision-mission-and-objective" class="nav-h2">2.2 Vision & Mission</a></li>
        <li><a href="#23-organizational-structure" class="nav-h2">2.3 Organizational Structure</a></li>
        <li><a href="#24-departmental-structure-and-functions" class="nav-h2">2.4 Departmental Functions</a></li>
        <li><a href="#30-industrial-training-activities" class="nav-h1">3.0 Training Activities</a></li>
        <li><a href="#31-overview-of-industrial-training-activities" class="nav-h2">3.1 Overview (Hours)</a></li>
        <li><a href="#321-week-1-pentadbiran--bahagian-pengurusan-dan-pembangunan-koleksi-27--31-july-2026" class="nav-h2">Week 1: BPPK Technical</a></li>
        <li><a href="#322-week-2-bahagian-teknologi-maklumat-3--7-august-2026" class="nav-h2">Week 2: BTM IT Ops</a></li>
        <li><a href="#323-week-3-bahagian-perkhidmatan-perpustakaan-dan-maklumat---unit-sirkulasi--rujukan-10--15-august-2026" class="nav-h2">Week 3: Circulation</a></li>
        <li><a href="#324-week-4-bahagian-rangkaian-perpustakaan---mobilisasi-cawangan--outreach-18--22-august-2026" class="nav-h2">Week 4: Branch Visits</a></li>
        <li><a href="#325-week-5-bahagian-perkhidmatan-perpustakaan-dan-maklumat---unit-gerakan-literasi-26--30-august-2026" class="nav-h2">Week 5: Literacy & AI</a></li>
        <li><a href="#326-week-6-unit-promosi--outreach-negeri---sambutan-hari-kebangsaan-peringkat-negeri--cawangan-31-august--5-september-2026" class="nav-h2">Week 6: Merdeka & Urban</a></li>
        <li><a href="#327-week-7-projek-khas---lawatan-maya-360-ppapp-perancangan--fotografi-lapangan-8--12-september-2026" class="nav-h2">Week 7: 360° Fieldwork</a></li>
        <li><a href="#328-week-8-projek-khas---fotografi-ibu-pejabat--pembentangan-akhir-15--18-september-2026" class="nav-h2">Week 8: Presentation</a></li>
        <li><a href="#40-industrial-training-reflection" class="nav-h1">4.0 Reflection</a></li>
        <li><a href="#50-conclusion-and-recommendations" class="nav-h1">5.0 Recommendations</a></li>
        <li><a href="#references" class="nav-h1">References</a></li>
        <li><a href="#appendix-a-industrial-training-placement-details-and-correspondence" class="nav-h2">Appendix A</a></li>
        <li><a href="#appendix-b-weekly-industrial-training-logbook-records" class="nav-h2">Appendix B (Logbook)</a></li>
        <li><a href="#appendix-c-sample-marc21-bibliographic-and-holdings-records-in-koha-ils" class="nav-h2">Appendix C (Koha)</a></li>
        <li><a href="#appendix-d-photographic-documentation-of-technical-and-community-activities" class="nav-h2">Appendix D (Photos)</a></li>
        <li><a href="#appendix-e-project-portfolio-ppapp-branch-network-360-degree-virtual-tour" class="nav-h2">Appendix E (360° Tour)</a></li>
      </ul>
    </nav>
    
    <div class="sidebar-footer">
      PPAPP Seberang Jaya HQ &bull; UiTM Kedah
    </div>
  </aside>

  <!-- Main Content Wrapper -->
  <div id="main">
    <!-- Top Action Bar -->
    <header class="top-bar">
      <div class="top-bar-left">
        <button class="menu-toggle" id="menuToggle" aria-label="Toggle Navigation">☰</button>
        <span class="top-bar-title">IML310 Final Report &bull; PPAPP</span>
      </div>
      <div class="top-bar-actions">
        <a href="IML310-INTERN-REPORT.docx" class="btn btn-primary" download title="Download Authoritative Master Word Document">
          📥 Download Word (.docx)
        </a>
        <a href="IML310-INTERN-REPORT.md" class="btn btn-secondary" target="_blank" title="View Authoritative Markdown Source">
          📄 View Raw (.md)
        </a>
        <a href="https://github.com/uitm-course/internship-daily-activity-tracking" class="btn btn-secondary" target="_blank" title="View Source on GitHub">
          ⭐ GitHub
        </a>
        <button class="btn btn-secondary" onclick="window.print()" title="Print or Save as PDF">
          🖨️ Print
        </button>
      </div>
    </header>

    <!-- Main Rendered Report -->
    <main class="content-wrapper">
      {rendered_body}
    </main>
  </div>

  <script>
    // Responsive Mobile Menu Toggle
    const toggleBtn = document.getElementById('menuToggle');
    const sidebar = document.getElementById('sidebar');

    toggleBtn.addEventListener('click', () => {{
      sidebar.classList.toggle('active');
    }});

    // Close sidebar on link click (mobile)
    document.querySelectorAll('.sidebar-nav a').forEach(link => {{
      link.addEventListener('click', () => {{
        if (window.innerWidth <= 860) {{
          sidebar.classList.remove('active');
        }}
      }});
    }});
  </script>
</body>
</html>
"""

    (DOCS_DIR / "index.html").write_text(html_page, encoding="utf-8")
    print(f"Generated docs/index.html ({len(html_page):,} characters).")
    print("GitHub Pages portal build complete!")

if __name__ == "__main__":
    main()
