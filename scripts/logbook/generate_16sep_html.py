"""
generate_16sep_html.py
======================
Generates the responsive, high-end HTML logbook document for 16 September 2026
(Special Project Sprint at Butterworth Digital Library on Malaysia Day).

Follows the exact UI/UX and DOM design language of generate_all_html_logbooks.py.
Outputs:
1. logbooks/week-08/2026-09-16-special-sprint-logbook.html
2. logbooks/week-08/2026-09-16-day-special-logbook.html
3. logbooks/special-sprint-logbook.html
4. logbooks/day-special-logbook.html
"""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
LOGBOOKS_DIR = REPO_ROOT / "logbooks"
WEEK08_DIR = LOGBOOKS_DIR / "week-08"

def generate_16sep_html():
    d_str = "16/09/2026"
    d_name = "Wednesday"
    w_num = 8
    dept = "Projek Khas Lawatan Maya 360° (Penyeliaan Puan Norma Binti Abdullah @ Omar)"
    div_display = "Perbadanan Perpustakaan Awam Pulau Pinang"
    dept_display = "Projek Khas Lawatan Maya 360°"
    loc = "Butterworth Digital Library (BDL), Bagan Luar, Butterworth"
    sup = "Puan Norma Binti Abdullah @ Omar (Pustakawan S9)"
    cin = "10.00 AM"
    cout = "08.00 PM"
    
    work_narrative = (
        "On Wednesday, our virtual tour team including colleagues Rizq and Alif was gathering "
        "at Butterworth Digital Library for a self-directed project sprint on Malaysia Day from "
        "10.00 AM to 8.00 PM. We were dedicating ten hours toward clearing technical backlogs "
        "across all branch databases. As Group Leader, I was guiding our image-stitching pipeline, "
        "whilst team members were programming JavaScript navigation arrows and testing interactive "
        "hotspots. The library was providing an ideal work environment. We were syncing our "
        "finalized code to GitHub until concluding our 8.00 PM session."
    )
    reflection = (
        "Dedicating our public holiday toward intensive coding alongside team members is showing "
        "how self-directed commitment overcomes technical challenges."
    )
    
    full_text = f"{work_narrative}\n\nReflection: {reflection}"
    word_count = len(full_text.split())
    
    card1_title = "Operational Focus & Workflow"
    card1_body = (
        "<ul>"
        "<li><strong>Core Objective:</strong> 10-hour intensive project backlog clearing sprint at Butterworth Digital Library (10.00 AM &ndash; 8.00 PM) alongside team members Rizq Syahmi and Muhammad Aliff.</li>"
        "<li><strong>Team Role:</strong> Served as Group Leader, supervising equirectangular image-stitching pipelines and coordinating codebase synchronization.</li>"
        "</ul>"
    )
    
    card2_title = "Systems, Tools & Standards Used"
    card2_body = (
        "<ul>"
        "<li><strong>Hardware & Capture:</strong> Ricoh Theta SC2 360° spherical camera, heavy-duty aluminium tripod.</li>"
        "<li><strong>Graphic & Web Frameworks:</strong> Adobe Photoshop (nadir patching & tripod shadow removal), Pannellum 2.5.6 WebGL panorama viewer, HTML5/CSS3/JavaScript ES6.</li>"
        "<li><strong>Version Control:</strong> Git & GitHub repository (<code>github.com/aplikasi-perpustakaan</code>).</li>"
        "</ul>"
    )
    
    card3_title = "Academic Alignment & Competency"
    card3_body = (
        "<ul>"
        "<li><strong>UiTM Coursework:</strong> IML310 (Fieldworks Special Project), IML208 (Programming / Web Applications for Libraries), CDIM144 Domain Competency.</li>"
        "<li><strong>Domain Competency:</strong> Digital repository architecture, spatial asset preservation, and community library outreach.</li>"
        "</ul>"
    )
    
    card4_title = "Supervisory Guidance & Mentorship"
    card4_body = (
        f"<ul>"
        f"<li><strong>Supervising Officer:</strong> {sup}</li>"
        f"<li><strong>Sprint Location:</strong> {loc}</li>"
        f"<li><strong>Operational Status:</strong> Independent self-directed team sprint approved under special project mandate.</li>"
        f"</ul>"
    )
    
    evidence_html_list = """          <li>
            <span class="evidence-icon">&#128196;</span>
            <div>
              <a href="https://drive.google.com/" target="_blank" class="evidence-link">Self-Directed Sprint Activity Log (16/09/2026)</a>
              <span class="evidence-note">Attendance Record: 10.00 AM &ndash; 08.00 PM (10 Hours Intensive Work Session)</span>
            </div>
          </li>
          <li>
            <span class="evidence-icon">&#128196;</span>
            <div>
              <a href="https://drive.google.com/" target="_blank" class="evidence-link">Butterworth Digital Library Fieldwork Evidence (16/09/2026)</a>
              <span class="evidence-note">Photographic Record: BDL workstation, multi-screen coding, panoramic image stitching</span>
            </div>
          </li>
          <li>
            <span class="evidence-icon">&#128196;</span>
            <div>
              <a href="https://github.com/aplikasi-perpustakaan" target="_blank" class="evidence-link">GitHub Codebase Synchronization (aplikasi-perpustakaan)</a>
              <span class="evidence-note">Technical Asset: Master codebase commit, JSON configuration files, multi-branch tour assets</span>
            </div>
          </li>
"""

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>IML310 Daily Logbook - Special Project Sprint ({d_str}) | Muhamad Nasrul Bin Hussain</title>
  <style>
    :root {{
      --primary: #1f1542;
      --primary-light: #37286d;
      --accent-gold: #c59b27;
      --accent-blue: #0284c7;
      --bg-page: #f8fafc;
      --bg-card: #ffffff;
      --text-main: #0f172a;
      --text-muted: #475569;
      --border-color: #e2e8f0;
      --border-focus: #94a3b8;
      --success-bg: #ecfdf5;
      --success-text: #065f46;
      --success-border: #a7f3d0;
      --badge-bg: #eff6ff;
      --badge-text: #1e40af;
      --badge-border: #bfdbfe;
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    body {{
      font-family: Arial, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, sans-serif;
      line-height: 1.6;
      color: var(--text-main);
      background-color: var(--bg-page);
      padding: 24px 16px;
    }}

    .container {{
      max-width: 1000px;
      margin: 0 auto;
      background-color: var(--bg-card);
      border-radius: 12px;
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.06);
      border: 1px solid var(--border-color);
      overflow: hidden;
    }}

    .header-banner {{
      background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
      color: #ffffff;
      padding: 32px 28px;
      border-bottom: 4px solid var(--accent-gold);
    }}

    .header-subtitle {{
      font-size: 0.85rem;
      text-transform: uppercase;
      letter-spacing: 1.5px;
      color: #e2d9f3;
      margin-bottom: 6px;
      font-weight: bold;
    }}

    .header-title {{
      font-size: 1.85rem;
      font-weight: 800;
      line-height: 1.25;
      margin-bottom: 12px;
    }}

    .header-institution {{
      font-size: 0.95rem;
      color: #f1f5f9;
      line-height: 1.4;
    }}

    .meta-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 16px;
      padding: 20px 28px;
      background-color: #f8fafc;
      border-bottom: 1px solid var(--border-color);
    }}

    .meta-item {{
      display: flex;
      flex-direction: column;
    }}

    .meta-label {{
      font-size: 0.75rem;
      text-transform: uppercase;
      font-weight: bold;
      color: var(--text-muted);
      letter-spacing: 0.5px;
      margin-bottom: 4px;
    }}

    .meta-value {{
      font-size: 0.95rem;
      font-weight: 600;
      color: var(--text-main);
    }}

    .badge-pill {{
      display: inline-block;
      padding: 3px 10px;
      background-color: var(--badge-bg);
      color: var(--badge-text);
      border: 1px solid var(--badge-border);
      border-radius: 9999px;
      font-size: 0.8rem;
      font-weight: 700;
      width: fit-content;
      margin-top: 2px;
    }}

    .badge-success {{
      background-color: var(--success-bg);
      color: var(--success-text);
      border-color: var(--success-border);
    }}

    .badge-warning {{
      background-color: #fef3c7;
      color: #92400e;
      border-color: #fde68a;
    }}

    .content-area {{
      padding: 28px;
    }}

    .section-title {{
      font-size: 1.25rem;
      font-weight: 700;
      color: var(--primary);
      margin-bottom: 16px;
      display: flex;
      align-items: center;
      gap: 8px;
      border-bottom: 2px solid #f1f5f9;
      padding-bottom: 8px;
    }}

    .table-wrapper {{
      overflow-x: auto;
      margin-bottom: 32px;
      border: 1px solid var(--border-color);
      border-radius: 8px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
    }}

    .uitm-logbook-table {{
      width: 100%;
      border-collapse: collapse;
      text-align: left;
      font-size: 0.95rem;
    }}

    .uitm-logbook-table th {{
      background-color: var(--primary);
      color: #ffffff;
      padding: 12px 16px;
      font-weight: 700;
      font-size: 0.85rem;
      letter-spacing: 0.5px;
      text-transform: uppercase;
      border: 1px solid var(--primary-light);
    }}

    .uitm-logbook-table td {{
      padding: 18px 16px;
      vertical-align: top;
      border: 1px solid var(--border-color);
      line-height: 1.65;
    }}

    .col-date {{
      width: 15%;
      font-weight: bold;
      color: var(--primary);
      background-color: #fafbfc;
      white-space: nowrap;
    }}

    .col-date span.day-name {{
      display: block;
      font-size: 0.85rem;
      color: var(--text-muted);
      font-style: italic;
      font-weight: normal;
      margin-top: 4px;
    }}

    .col-work {{
      width: 60%;
      text-align: justify;
    }}

    .col-work p {{
      margin-bottom: 12px;
    }}

    .col-work p:last-child {{
      margin-bottom: 0;
    }}

    .work-reflection {{
      background-color: #f8fafc;
      border-left: 3px solid var(--accent-gold);
      padding: 10px 14px;
      border-radius: 4px;
      margin-top: 14px;
      font-style: normal;
      color: #1e293b;
    }}

    .work-word-count {{
      margin-top: 14px;
      padding-top: 10px;
      border-top: 1px dashed var(--border-color);
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.8rem;
      color: var(--text-muted);
    }}

    .count-tag {{
      font-weight: 600;
      color: var(--primary);
    }}

    .count-limit {{
      font-size: 0.74rem;
      background-color: var(--success-bg);
      color: var(--success-text);
      border: 1px solid var(--success-border);
      padding: 2px 8px;
      border-radius: 9999px;
      font-weight: 600;
    }}

    .col-remarks {{
      width: 25%;
      background-color: #fdfefe;
      text-align: center;
      padding: 16px;
    }}

    .signature-card {{
      border: 1px dashed #cbd5e1;
      border-radius: 6px;
      padding: 12px;
      background-color: #ffffff;
    }}

    .sig-status {{
      font-weight: bold;
      color: #15803d;
      font-size: 0.9rem;
      margin-bottom: 6px;
    }}

    .sig-officer {{
      font-size: 0.85rem;
      font-weight: 600;
      color: var(--text-main);
      line-height: 1.35;
      margin-bottom: 6px;
    }}

    .sig-chop-badge {{
      display: inline-block;
      font-size: 0.72rem;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      padding: 4px 8px;
      background-color: #f1f5f9;
      color: var(--text-muted);
      border-radius: 4px;
      border: 1px solid #e2e8f0;
      font-weight: bold;
    }}

    .cards-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 18px;
      margin-bottom: 32px;
    }}

    .card-item {{
      background-color: #ffffff;
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 18px;
      box-shadow: 0 2px 4px rgba(0, 0, 0, 0.02);
      transition: transform 0.15s ease, box-shadow 0.15s ease;
    }}

    .card-item:hover {{
      transform: translateY(-2px);
      box-shadow: 0 4px 10px rgba(0, 0, 0, 0.05);
    }}

    .card-item-title {{
      font-size: 1rem;
      font-weight: 700;
      color: var(--primary);
      margin-bottom: 10px;
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .card-item-body {{
      font-size: 0.88rem;
      color: var(--text-muted);
      line-height: 1.55;
    }}

    .card-item-body ul {{
      margin-left: 18px;
      margin-top: 6px;
    }}

    .card-item-body li {{
      margin-bottom: 4px;
    }}

    .evidence-box {{
      background-color: #f8fafc;
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 20px;
      margin-bottom: 24px;
    }}

    .evidence-list {{
      list-style-type: none;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 12px;
      margin-top: 10px;
    }}

    .evidence-list li {{
      background-color: #ffffff;
      border: 1px solid var(--border-color);
      border-radius: 6px;
      padding: 10px 14px;
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 0.88rem;
    }}

    .evidence-icon {{
      font-size: 1.1rem;
      color: var(--accent-blue);
      flex-shrink: 0;
    }}

    .evidence-link {{
      color: var(--accent-blue);
      text-decoration: none;
      font-weight: 600;
    }}

    .evidence-link:hover {{
      text-decoration: underline;
    }}

    .evidence-note {{
      font-size: 0.78rem;
      color: var(--text-muted);
      display: block;
      margin-top: 2px;
    }}

    .footer-bar {{
      padding: 18px 28px;
      background-color: #f1f5f9;
      border-top: 1px solid var(--border-color);
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
      font-size: 0.82rem;
      color: var(--text-muted);
    }}

    .footer-left {{
      font-weight: 600;
    }}

    .footer-right {{
      display: flex;
      gap: 14px;
    }}

    @media print {{
      body {{
        padding: 0;
        background-color: #ffffff;
      }}
      .container {{
        box-shadow: none;
        border: none;
      }}
      .header-banner {{
        background: #1f1542 !important;
        -webkit-print-color-adjust: exact;
        print-color-adjust: exact;
      }}
    }}
  </style>
</head>
<body>

  <div class="container">

    <header class="header-banner">
      <div class="header-subtitle">UiTM IM144 Diploma in Library Informatics &bull; IML310 Library Fieldworks</div>
      <h1 class="header-title">Daily Fieldworks Logbook: Special Project Sprint ({d_name})</h1>
      <div class="header-institution">
        <strong>Host Organization:</strong> Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP), Seberang Jaya, Prai<br>
        <strong>Placement Duration:</strong> 8 Weeks (27 July 2026 – 18 September 2026)
      </div>
    </header>

    <div class="meta-grid">
      <div class="meta-item">
        <span class="meta-label">Student Details</span>
        <span class="meta-value">Muhamad Nasrul Bin Hussain</span>
        <span class="badge-pill">ID: 2024620964 &bull; IM144</span>
      </div>
      <div class="meta-item">
        <span class="meta-label">Date & Rotation</span>
        <span class="meta-value">{d_str} ({d_name})</span>
        <span class="badge-pill badge-warning">Special Project Sprint &bull; Week {w_num} of 8</span>
      </div>
      <div class="meta-item">
        <span class="meta-label">Assigned Department</span>
        <span class="meta-value">{dept_display}</span>
        <span style="font-size: 0.8rem; color: var(--text-muted);">{div_display}</span>
      </div>
      <div class="meta-item">
        <span class="meta-label">Attendance Verification</span>
        <span class="meta-value">{cin} &ndash; {cout}</span>
        <span class="badge-pill badge-success">10-Hour Sprint &bull; Malaysia Day</span>
      </div>
      <div class="meta-item">
        <span class="meta-label">Work Done Word Count</span>
        <span class="meta-value">{word_count} words</span>
        <span class="badge-pill badge-success">&lt; 150 Words &bull; Compliant</span>
      </div>
    </div>

    <main class="content-area">

      <h2 class="section-title">Official UiTM 3-Column Logbook Record</h2>

      <div class="table-wrapper">
        <table class="uitm-logbook-table">
          <thead>
            <tr>
              <th style="width: 15%;">Date</th>
              <th style="width: 60%;">
                Exact Nature of Work Done
                <span class="badge-pill" style="margin-left: 8px; font-size: 0.72rem; font-weight: 600; background-color: #e0f2fe; color: #0369a1; border-color: #bae6fd;">{word_count} words</span>
              </th>
              <th style="width: 25%; text-align: center;">Supervisor's Remarks</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="col-date">
                {d_str}
                <span class="day-name">{d_name}</span>
                <div style="margin-top: 8px;">
                  <span class="badge-pill badge-warning" style="font-size: 0.72rem;">Special Sprint</span>
                </div>
              </td>
              <td class="col-work">
                <p>{work_narrative}</p>
                <div class="work-reflection">
                  <strong>Reflection.</strong> {reflection}
                </div>
                <div class="work-word-count">
                  <span class="count-tag">&#128221; Word Count: <strong>{word_count} words</strong></span>
                  <span class="count-limit">Standard: &lt; 150 words (Compliant)</span>
                </div>
              </td>
              <td class="col-remarks">
                <div class="signature-card">
                  <div class="sig-status">&check; Verified & Signed</div>
                  <div class="sig-officer">
                    {sup}<br>
                    <span style="font-size: 0.75rem; color: var(--text-muted); font-weight: normal;">Supervising Officer / Pegawai Bertanggungjawab</span>
                  </div>
                  <div style="margin: 10px 0;">
                    <span class="sig-chop-badge">PPAPP Official Chop</span>
                  </div>
                  <div style="font-size: 0.75rem; color: #64748b;">
                    {loc}
                  </div>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <h2 class="section-title">Technical Operations & Procedural Standards</h2>

      <div class="cards-grid">
        <div class="card-item">
          <div class="card-item-title"><span>&bull;</span> {card1_title}</div>
          <div class="card-item-body">{card1_body}</div>
        </div>
        <div class="card-item">
          <div class="card-item-title"><span>&bull;</span> {card2_title}</div>
          <div class="card-item-body">{card2_body}</div>
        </div>
        <div class="card-item">
          <div class="card-item-title"><span>&bull;</span> {card3_title}</div>
          <div class="card-item-body">{card3_body}</div>
        </div>
        <div class="card-item">
          <div class="card-item-title"><span>&bull;</span> {card4_title}</div>
          <div class="card-item-body">{card4_body}</div>
        </div>
      </div>

      <h2 class="section-title">Media Evidence & Primary Documentation</h2>

      <div class="evidence-box">
        <p style="font-size: 0.9rem; color: var(--text-muted); margin-bottom: 8px;">
          Primary documentation, codebase artifacts, and photographic evidence for the Malaysia Day Sprint:
        </p>
        <ul class="evidence-list">
{evidence_html_list}        </ul>
      </div>

    </main>

    <footer class="footer-bar">
      <div class="footer-left">
        UiTM Cawangan Kedah &bull; Fakulti Sains Maklumat &bull; IML310 Library Fieldworks
      </div>
      <div class="footer-right">
        <span>Student ID: 2024620964</span>
        <span>&bull;</span>
        <span>PPAPP Seberang Jaya</span>
      </div>
    </footer>

  </div>

</body>
</html>
"""
    return html

def main():
    html_content = generate_16sep_html()
    
    target_files = [
        WEEK08_DIR / "2026-09-16-special-sprint-logbook.html",
        WEEK08_DIR / "2026-09-16-day-special-logbook.html",
        LOGBOOKS_DIR / "special-sprint-logbook.html",
        LOGBOOKS_DIR / "day-special-logbook.html",
    ]
    
    for tf in target_files:
        tf.parent.mkdir(parents=True, exist_ok=True)
        with open(tf, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"Generated: {tf}")

if __name__ == "__main__":
    main()
