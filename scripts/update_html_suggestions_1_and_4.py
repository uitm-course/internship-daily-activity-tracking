from pathlib import Path
import re

REPO_ROOT = Path('.').resolve()

table_4_html = """  <table class="report-table" id="table-2-4">
    <thead>
      <tr>
        <th style="width: 25%;">Name</th>
        <th style="width: 45%;">Official Designation &amp; Department</th>
        <th style="width: 30%;">Supervisory &amp; Mentoring Role</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Puan Norlina binti Hj. Ahmad</strong></td>
        <td>Pengarah (Director), Gred S12, Pejabat Pengarah</td>
        <td>Head of Host Organization (PPAPP)</td>
      </tr>
      <tr>
        <td><strong>Puan Norma binti Abdullah @ Omar</strong></td>
        <td>Pustakawan, Gred S9, Bahagian Khidmat Pengurusan</td>
        <td>Overall Host Supervisor (Pembimbing Industri) &amp; UiTM Liaison</td>
      </tr>
      <tr>
        <td><strong>Puan Hasliza binti Abd Majid</strong></td>
        <td>Pembantu Pustakawan, Gred S3 (TBK2), Unit Pendokumentasian Dan Teknikal</td>
        <td>Divisional Mentor for Koha Cataloguing, MARC21 &amp; DDC</td>
      </tr>
      <tr>
        <td><strong>Encik Parmeswaran A/L Balasubramaniam</strong></td>
        <td>Pembantu Pustakawan, Gred S1, Unit Pendokumentasian Dan Teknikal</td>
        <td>Supervisor for Physical End-Processing, Stamping &amp; RFID Tagging</td>
      </tr>
      <tr>
        <td><strong>Puan Asmah binti Ahmad</strong></td>
        <td>Penolong Pegawai Teknologi Maklumat, Gred FA6 (TBK1), Bahagian Teknologi Maklumat</td>
        <td>Supervisor for PC Diagnostics, Cabling, Network &amp; Koha Server</td>
      </tr>
      <tr>
        <td><strong>Encik Mohd Hafizal bin Khalid</strong></td>
        <td>Pembantu Pustakawan, Gred S1, Bahagian Teknologi Maklumat</td>
        <td>Mentor for Koha Systems Administration, Backups &amp; Digital Services</td>
      </tr>
      <tr>
        <td><strong>Puan Hajar binti Zakaria</strong></td>
        <td>Pembantu Pustakawan, Gred S1, Bahagian Rangkaian Perpustakaan (SPU)</td>
        <td>Mentor for Regional Branch Operations &amp; Community Outreach</td>
      </tr>
      <tr>
        <td><strong>Dr. Noryana binti Ahmad Khusaini</strong></td>
        <td>Penyelia Fakulti (Faculty Supervisor), KPPIM UiTM Cawangan Kedah</td>
        <td>Academic Mentoring, Progress Verification &amp; Report Evaluation</td>
      </tr>
      <tr>
        <td><strong>Puan Anis Faradella binti Abdul Malik</strong></td>
        <td>Koordinator Latihan Industri (Faculty Coordinator), KPPIM UiTM Cawangan Kedah</td>
        <td>Faculty Placement Governance &amp; Coursework Moderation</td>
      </tr>
    </tbody>
  </table>"""

figure_8_html = """
    <div class="figure-container" style="text-align: center; margin: 24px 0;">
      <img src="assets/ppapp_virtual_tour_card.png" alt="PPAPP 360 Virtual Tour QR Code Card" style="max-width: 320px; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);" />
      <p class="caption" style="font-weight: bold; margin-top: 10px;">Figure 8: Interactive QR Code Access to PPAPP 360° Virtual Tour Prototype (Scan with mobile camera: <a href="https://adiwangza.github.io/IML310/#virtual-tour" target="_blank">https://adiwangza.github.io/IML310/#virtual-tour</a>)</p>
    </div>
"""

appendix_e_qr_html = """
    <div class="figure-container" style="text-align: center; margin: 24px 0;">
      <img src="assets/ppapp_virtual_tour_card.png" alt="Promotional Handover QR Code Card" style="max-width: 320px; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);" />
      <p class="caption" style="font-weight: bold; margin-top: 10px;">Promotional Virtual Tour Access Portal (Scan with Mobile Camera to Launch Prototype)</p>
    </div>
"""

tof_8_entry = '<li><a href="#fig-8">Figure 8: Interactive QR Code Access to PPAPP 360° Virtual Tour Prototype</a><span class="toc-dots"></span><span class="toc-page">23</span></li>\n'

for html_file in [
    REPO_ROOT / 'report' / 'IML310-INTERN-REPORT.html',
    REPO_ROOT / 'docs' / 'index.html',
    REPO_ROOT / 'index.html',
    REPO_ROOT / 'report' / 'output' / 'IML310-INTERN-REPORT.html'
]:
    if html_file.exists():
        content = html_file.read_text(encoding='utf-8')
        
        # Replace Table 2.4
        t_pos = content.find('id="table-2-4"')
        if t_pos != -1:
            table_start = content.rfind('<table', 0, t_pos)
            table_end = content.find('</table>', t_pos) + len('</table>')
            if table_start != -1 and table_end != -1:
                content = content[:table_start] + table_4_html + content[table_end:]
                
        # Insert Figure 8 in Section 3.9 if not present
        if 'Figure 8: Interactive QR Code Access' not in content:
            s39_pos = content.find('id="section-3-9-2"')
            if s39_pos != -1:
                p_end = content.find('</p>', s39_pos)
                if p_end != -1:
                    p_end = content.find('</p>', p_end + 4) # after second paragraph
                    if p_end != -1:
                        insert_idx = p_end + len('</p>')
                        content = content[:insert_idx] + figure_8_html + content[insert_idx:]
                        
            # Insert TOF entry
            tof_pos = content.find('Figure 7:')
            if tof_pos != -1:
                li_end = content.find('</li>', tof_pos) + len('</li>')
                content = content[:li_end] + '\n      ' + tof_8_entry + content[li_end:]
                
        # Insert QR in Appendix E if not present
        if 'Promotional Virtual Tour Access Portal' not in content:
            app_e_pos = content.find('id="appendix-e"')
            if app_e_pos != -1:
                sec_end = content.find('</section>', app_e_pos)
                if sec_end != -1:
                    content = content[:sec_end] + appendix_e_qr_html + content[sec_end:]
                    
        html_file.write_text(content, encoding='utf-8')
        print(f"Updated HTML file: {html_file.name}")
