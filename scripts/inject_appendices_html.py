from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

appendices_html = """
<section class="report-section" id="section-appendices">
  <h1 class="section-heading">APPENDICES</h1>
  <p>This section contains official letters, technical record samples, activity evidence and project summaries that support the eight-week industrial training report at Penang Public Library Corporation (PPAPP).</p>

  <h2 class="section-heading" id="appendix-a">Appendix A: Official Placement and Acceptance Letters</h2>
  <p>Appendix A includes the official university letters and government library documents that approved my practical training attachment at PPAPP from 27 July 2026 until 18 September 2026.</p>
  <table class="report-table">
    <thead>
      <tr>
        <th style="width: 35%;">Document Name</th>
        <th style="width: 30%;">Issuing Authority</th>
        <th style="width: 35%;">Official Purpose</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Surat Permohonan Latihan Industri (UiTM/KCD/IM144/IML310)</strong></td>
        <td>UiTM Faculty of Information Science</td>
        <td>Official university request asking PPAPP to accept trainee for eight weeks of practical training.</td>
      </tr>
      <tr>
        <td><strong>Surat Penerimaan dan Penempatan Pelajar</strong></td>
        <td>PPAPP Human Resource Division</td>
        <td>Official government letter confirming trainee acceptance and assignment to headquarters in Seberang Jaya.</td>
      </tr>
      <tr>
        <td><strong>Student Letter of Undertaking (Surat Aku Janji)</strong></td>
        <td>Muhamad Nasrul Bin Hussain</td>
        <td>Signed student pledge agreeing to follow all library safety rules, working hours and confidentiality guidelines.</td>
      </tr>
    </tbody>
  </table>

  <h2 class="section-heading" id="appendix-b">Appendix B: Weekly Industrial Training Logbook Records</h2>
  <p>This section represents the official eight-week daily logbook sheets containing forty daily entries and eight weekly supervisor reviews.</p>
  <div style="border: 2px dashed #0A1628; background: #f8fafc; padding: 25px; margin: 20px 0; text-align: center; border-radius: 8px;">
    <h3 style="margin-top: 0; color: #0A1628;">[ PLACEHOLDER FOR VERIFIED WEEKLY LOGBOOK SHEETS ]</h3>
    <p style="font-style: italic; color: #475569; margin-bottom: 0;">The complete 40-day handwritten and digitally verified daily log sheets, signed weekly by host supervisor Puan Norma binti Abdullah @ Omar and verified by Faculty Supervisor Dr. Noryana binti Ahmad Khusaini, are bound in the accompanying official IML310 Practical Training Log Book and will be appended upon final hardcopy submission.</p>
  </div>

  <h2 class="section-heading" id="appendix-c">Appendix C: Sample MARC21 Bibliographic and Holdings Records in Koha ILS</h2>
  <p>During Week 1 in the Technical Room, I cataloged newly acquired books into the Koha library system. Below are the five primary book titles cataloged across seventy-six physical item copies, followed by the standard MARC21 tag layout used.</p>
  <table class="report-table">
    <thead>
      <tr>
        <th style="width: 8%;">No.</th>
        <th style="width: 40%;">Book Title</th>
        <th style="width: 27%;">Author</th>
        <th style="width: 15%;">DDC Call No.</th>
        <th style="width: 10%;">Copies</th>
      </tr>
    </thead>
    <tbody>
      <tr><td>1</td><td><strong>101 Tentang Bangsa Melayu</strong></td><td>Izzuddin Al Jitrawiy</td><td>305.89923 IZZ</td><td>31</td></tr>
      <tr><td>2</td><td><strong>Bad Badger: A Love Story</strong></td><td>Maryrose Wood</td><td>K WOO</td><td>6</td></tr>
      <tr><td>3</td><td><strong>Guru Teknikal Berkualiti</strong></td><td>Nur Shahirah Sini Mohd et al.</td><td>607.1 NUR</td><td>9</td></tr>
      <tr><td>4</td><td><strong>Penubuhan Kerajaan di Malaysia</strong></td><td>Muhammad Fathi Yusof</td><td>320.09595 MUH</td><td>18</td></tr>
      <tr><td>5</td><td><strong>Topeng Berdarah</strong></td><td>Saidee Nor Azam</td><td>F SAI</td><td>12</td></tr>
    </tbody>
  </table>

  <h3 class="section-heading" style="margin-top: 25px;">Standard MARC21 Fields Used in PPAPP Koha Cataloguing Module</h3>
  <table class="report-table">
    <thead>
      <tr>
        <th style="width: 15%;">MARC Tag</th>
        <th style="width: 35%;">Field Name in Koha</th>
        <th style="width: 50%;">Purpose & Example in Library Catalog</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><strong>020</strong></td><td>ISBN Number</td><td>Records the 13-digit barcode number printed on book back covers.</td></tr>
      <tr><td><strong>040</strong></td><td>Cataloguing Source</td><td>Identifies the creating library agency code (e.g. PPAPP).</td></tr>
      <tr><td><strong>082</strong></td><td>Dewey Decimal Number</td><td>Records the DDC classification call number (e.g. 305.89923).</td></tr>
      <tr><td><strong>100</strong></td><td>Author Name</td><td>Records the primary creator name in inverted format ($a Lastname, Firstname).</td></tr>
      <tr><td><strong>245</strong></td><td>Title & Responsibility</td><td>Records book title ($a), subtitle ($b) and author credit statement ($c).</td></tr>
      <tr><td><strong>264</strong></td><td>Publication Details</td><td>Records place of publishing ($a), publisher house ($b) and year printed ($c).</td></tr>
      <tr><td><strong>300</strong></td><td>Physical Description</td><td>Records total page count ($a), illustrations ($b) and book height in cm ($c).</td></tr>
      <tr><td><strong>336-338</strong></td><td>RDA Content & Carrier</td><td>Defines modern RDA media formats (text, unmediated, volume).</td></tr>
      <tr><td><strong>650</strong></td><td>Subject Headings</td><td>Standardized topical index words from Sears and LCSH lists for easy OPAC search.</td></tr>
      <tr><td><strong>942</strong></td><td>Koha Item Category</td><td>Controls Koha item circulation rules ($c BK for general circulating books).</td></tr>
      <tr><td><strong>952</strong></td><td>Item Holdings Record</td><td>Records individual branch code ($a, $b), call number ($o) and barcode ($p).</td></tr>
    </tbody>
  </table>

  <h2 class="section-heading" id="appendix-d">Appendix D: Photographic Documentation of Technical and Community Activities</h2>
  <p>This appendix summarizes the photographic evidence captured across the eight-week rotation demonstrating hands-on operational work in library IT, circulation, branch visits and community outreach.</p>
  <table class="report-table">
    <thead>
      <tr>
        <th style="width: 25%;">Activity Domain</th>
        <th style="width: 40%;">Tasks Documented in Photos</th>
        <th style="width: 35%;">Key Skills Demonstrated</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><strong>Week 1: Cataloguing</strong></td><td>Koha ILS catalog entry screens, book property stamping, spine sticker placement and polypropylene book covering.</td><td>Accurate bibliographic data entry, physical preservation and RFID tag application.</td></tr>
      <tr><td><strong>Week 2: IT Hardware</strong></td><td>Desktop PC chassis opening, dust cleaning, RAM memory upgrades, power supply testing and disk cloning.</td><td>Computer diagnostic troubleshooting, hardware maintenance and UEFI backup imaging.</td></tr>
      <tr><td><strong>Week 2: Networking</strong></td><td>TIA/EIA-568B colour sequence wire arrangement, RJ45 modular jack crimping and LAN cable tester verification.</td><td>Structured network cabling, cable assembly and physical LAN troubleshooting.</td></tr>
      <tr><td><strong>Week 3: Front Desk</strong></td><td>Patron registration counter, barcode scanning with hand-held laser scanners, borrower card printing and fine handling.</td><td>Courteous customer care, patron advisory and automated circulation operations.</td></tr>
      <tr><td><strong>Week 4: Branch Network</strong></td><td>Branch visits to Penanti and Bertam libraries, delivery crates inspection, shelf-reading and mobile library van setup.</td><td>Multi-branch logistics, rural library support and mobile outreach services.</td></tr>
      <tr><td><strong>Week 6: Merdeka Exhibit</strong></td><td>Assembly of Merdeka National Day historical photo panels, exhibition poster mounting and storytelling assistance for pupils.</td><td>Display curation, community literacy engagement and public event coordination.</td></tr>
    </tbody>
  </table>

  <h2 class="section-heading" id="appendix-e">Appendix E: Project Portfolio: PPAPP Branch Network 360-Degree Virtual Tour</h2>
  <p>In Weeks 7 and 8, I planned and produced an interactive 360-degree virtual tour prototype for PPAPP branches. This project allows children, families, students and researchers to walk through library rooms online from their mobile phones or computers before visiting in person.</p>
  <table class="report-table">
    <thead>
      <tr>
        <th style="width: 30%;">Project Element</th>
        <th style="width: 70%;">Technical Description and Workflow</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><strong>Primary Objective</strong></td><td>Create an engaging online virtual exploration tool so patrons can preview branch reading rooms, children sections and study spaces.</td></tr>
      <tr><td><strong>Equipment Used</strong></td><td>Dual-lens 360-degree panoramic camera, eye-level tripod mount, smartphone remote trigger and micro-SD high-speed storage.</td></tr>
      <tr><td><strong>Software Workflow</strong></td><td>Equirectangular panoramic photo stitching, exposure balancing, HTML5 interactive hotspot authoring and WebVR viewer embedding.</td></tr>
      <tr><td><strong>Key Scenes Captured</strong></td><td>Main Entrance Foyer, Customer Service Lending Desk, Children Discovery Room, Cyber Cafe PC Lab, Malaysiana Local History Archive and Study Hall.</td></tr>
      <tr><td><strong>Final Handover Deliverable</strong></td><td>Packaged web bundle containing HTML, JavaScript assets, equirectangular 360 images, interactive hotspots and QR code poster for branch promotion.</td></tr>
    </tbody>
  </table>
</section>
"""

toc_appendices_entry = """
<li><a href="#section-appendices">APPENDICES</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span>
  <ol>
    <li><a href="#appendix-a">Appendix A: Official Placement and Acceptance Letters</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    <li><a href="#appendix-b">Appendix B: Weekly Industrial Training Logbook Records</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    <li><a href="#appendix-c">Appendix C: Sample MARC21 Bibliographic and Holdings Records in Koha ILS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    <li><a href="#appendix-d">Appendix D: Photographic Documentation of Technical and Community Activities</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
    <li><a href="#appendix-e">Appendix E: Project Portfolio: PPAPP Branch Network 360-Degree Virtual Tour</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>
  </ol>
</li>
"""

for f_path in [
    REPO_ROOT / 'report' / 'IML310-INTERN-REPORT.html',
    REPO_ROOT / 'docs' / 'index.html',
    REPO_ROOT / 'index.html',
    REPO_ROOT / 'report' / 'output' / 'IML310-INTERN-REPORT.html'
]:
    if f_path.exists():
        content = f_path.read_text(encoding='utf-8')
        if 'id="section-appendices"' not in content:
            # Append before closing </body> or after section-references
            ref_pos = content.find('id="section-references"')
            if ref_pos != -1:
                ref_end = content.find('</section>', ref_pos)
                if ref_end != -1:
                    insert_pos = ref_end + len('</section>')
                    content = content[:insert_pos] + '\n' + appendices_html + content[insert_pos:]
            
            # Insert in TOC after REFERENCES
            ref_toc = content.find('href="#section-references">REFERENCES</a>')
            if ref_toc != -1:
                li_end = content.find('</li>', ref_toc) + len('</li>')
                content = content[:li_end] + '\n' + toc_appendices_entry + content[li_end:]
                
            f_path.write_text(content, encoding='utf-8')
            print(f"Updated {f_path.name} with full appendices.")
        else:
            print(f"{f_path.name} already has appendices.")
