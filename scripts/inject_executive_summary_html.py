from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

exec_summary_html = """
<section class="preliminary-section" id="section-executive-summary">
  <h2 class="preliminary-heading">EXECUTIVE SUMMARY</h2>
  <p>Industrial training under course code IML310 (Library Fieldworks) is a mandatory practical learning program for the Diploma in Library Informatics (IM144) at Universiti Teknologi MARA (UiTM). This report shares the complete story of my eight-week practical training completed from 27 July 2026 until 18 September 2026 at the headquarters of the Penang Public Library Corporation (PPAPP) in Seberang Jaya, Pulau Pinang. Even though I have served for eighteen years as a senior library assistant at UiTM academic university library (PTAR), working at this large public library gave me wonderful direct exposure to community-centered library operations, children reading programs and daily public services.</p>
  <p>During the eight-week rotation, I practiced hands-on library work across every major department. In Week 1, I worked in the Technical Room typing book details into the Koha computer system using MARC21 tags, Sears subject words and Dewey Decimal numbers. In Week 2, I worked with the IT computer team repairing desktop computers, cleaning out dust, putting in faster memory chips and crimping blue internet wires. In Week 3, I helped visitors at the front borrowing desk, scanning membership cards and helping people search for storybooks on screen. In Week 4, I traveled to small town library branches and joined school reading events. In Week 5, I helped readers at the reference desk, explored old history papers in the Malaysiana room and tidied book shelves. In Week 6, I helped set up a colorful National Day historical exhibition to celebrate Merdeka with students. In Weeks 7 and 8, I completed a special computer project, taking 360-degree round photos of library branch rooms so families can explore library spaces online from home.</p>
  <p>This industrial training showed that lessons taught in college classrooms are very useful in real life. It helped me learn how to use open-source library systems, fix computer hardware, speak politely to all kinds of visitors and preserve local heritage books. The training proved that when a library has clean book shelves, fast computers and friendly, smiling helpers, children and families feel welcome to read, learn and grow together.</p>
</section>
"""

toc_entry = '<li><a href="#section-executive-summary">EXECUTIVE SUMMARY</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>\n'

for f_path in [
    REPO_ROOT / 'report' / 'IML310-INTERN-REPORT.html',
    REPO_ROOT / 'docs' / 'index.html',
    REPO_ROOT / 'index.html',
    REPO_ROOT / 'report' / 'output' / 'IML310-INTERN-REPORT.html'
]:
    if f_path.exists():
        content = f_path.read_text(encoding='utf-8')
        if 'id="section-executive-summary"' not in content:
            ack_pos = content.find('section-acknowledgement')
            if ack_pos != -1:
                ack_end = content.find('</section>', ack_pos)
                if ack_end != -1:
                    insert_pos = ack_end + len('</section>')
                    content = content[:insert_pos] + '\n' + exec_summary_html + content[insert_pos:]
            
            ack_toc = content.find('href="#section-acknowledgement">ACKNOWLEDGEMENT</a>')
            if ack_toc != -1:
                li_end = content.find('</li>', ack_toc) + len('</li>')
                content = content[:li_end] + '\n' + toc_entry + content[li_end:]
                
            f_path.write_text(content, encoding='utf-8')
            print(f"Updated {f_path.name} with executive summary.")
        else:
            print(f"{f_path.name} already has executive summary.")
