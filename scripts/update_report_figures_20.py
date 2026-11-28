"""
update_report_figures_20.py
===========================
Updates generate_complete_report_markdown.py to:
1. Include Figure 2: The Victorian Penang Town Hall (1883-1905) in Section 2.1.
2. Shift Figures 2-19 to Figures 3-20.
3. Update List of Figures (LOF) to include all 20 figures.
4. Add reference for Penang Heritage Trust (2020) to REFERENCES.
"""

import re
from pathlib import Path

SCRIPT_PATH = Path("scripts/report/generate_complete_report_markdown.py")
with open(SCRIPT_PATH, "r", encoding="utf-8") as f:
    text = f.read()

# 1. Update english_translate_data to add Penang Heritage Trust reference
pht_ref_block = """    # Add Penang Heritage Trust reference for Figure 2 Town Hall
    if 'ref_entries' in data_vars:
        pht_entry = "Penang Heritage Trust. (2020). Colonial architecture and municipal landmarks of George Town: The Penang Town Hall and Farquhar Street civic precinct. Penang Heritage Trust. https://pht.org.my"
        if pht_entry not in data_vars['ref_entries']:
            data_vars['ref_entries'].append(pht_entry)
            data_vars['ref_entries'] = sorted(data_vars['ref_entries'], key=lambda r: r.lower())
"""

if "Penang Heritage Trust" not in text:
    text = text.replace("def english_translate_data(data_vars):", "def english_translate_data(data_vars):\n" + pht_ref_block)

# 2. Update lof_items
old_lof = """    lof_items = [
        ("Figure 1: Official Placement and Reporting for Duty at PPAPP HQ", "#figure-1-official-placement-and-reporting-for-duty-at-ppapp-hq"),
        ("Figure 2: The Front Facade and Main Entrance of PPAPP HQ in Seberang Jaya", "#figure-2-the-front-facade-and-main-entrance-of-ppapp-hq-in-seberang-jaya"),
        ("Figure 3: PPAPP Official Vision and Mission Charter (Penang2030 Alignment)", "#figure-3-ppapp-official-vision-and-mission-charter-penang2030-alignment"),
        ("Figure 4: PPAPP Official Client Charter", "#figure-4-ppapp-official-client-charter"),
        ("Figure 5: PPAPP Quality Policy and Operational Objectives", "#figure-5-ppapp-quality-policy-and-operational-objectives"),
        ("Figure 6: Official Reconstructed Organizational Chart of PPAPP", "#figure-6-official-reconstructed-organizational-chart-of-ppapp"),
        ("Figure 7: Approved Eight-Week Departmental Rotational Schedule at PPAPP HQ", "#figure-7-approved-eight-week-departmental-rotational-schedule-at-ppapp-hq"),
        ("Figure 8: Koha ILS Bibliographic Cataloguing Interface (MARC21 Record Entry)", "#figure-8-koha-ils-bibliographic-cataloguing-interface-marc21-record-entry"),
        ("Figure 9: Holdings Creation, Barcode Affixing and Branch Allocation Preparation", "#figure-9-holdings-creation-barcode-affixing-and-branch-allocation-preparation"),
        ("Figure 10: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling", "#figure-10-physical-end-processing-property-stamping-rfid-tag-integration-and-spine-labelling"),
        ("Figure 11: Internal PC Hardware Diagnostics and Power Supply Unit (PSU) Replacement", "#figure-11-internal-pc-hardware-diagnostics-and-power-supply-unit-psu-replacement"),
        ("Figure 12: System Audit and UEFI Image Deployment at Circulation Counter Workstations", "#figure-12-system-audit-and-uefi-image-deployment-at-circulation-counter-workstations"),
        ("Figure 13: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk", "#figure-13-koha-ils-self-checkout-terminals-and-patron-service-advisory-desk"),
        ("Figure 14: Branch Network Deployment and Facility Assessment at PPAPP @ Rumah Buku Seberang Jaya", "#figure-14-branch-deployment-and-facility-assessment-at-ppapp--rumah-buku-seberang-jaya"),
        ("Figure 15: PPAPP Community Outreach and Reading Carnival Booth at SK Macang Bubok", "#figure-15-ppapp-community-outreach-and-reading-carnival-booth-at-sk-macang-bubok"),
        ("Figure 16: Reference Information Showcase: Microfilm Services and Special Collections Advisory", "#figure-16-reference-information-showcase-microfilm-services-and-special-collections-advisory"),
        ("Figure 17: Official PPAPP Merdeka Day Exhibition Pavilion and Community Engagement Counter", "#figure-17-official-ppapp-merdeka-day-exhibition-pavilion-and-community-engagement-counter"),
        ("Figure 18: Interactive 360-Degree Panoramic Mapping and Tripod Staging Session at PPAPP Branch", "#figure-18-interactive-360-degree-panoramic-mapping-and-tripod-staging-session-at-ppapp-branch"),
        ("Figure 19: Promotional Virtual Tour Access Card and Interactive QR Code Portal", "#figure-19-promotional-virtual-tour-access-card-and-interactive-qr-code-portal")
    ]"""

new_lof = """    lof_items = [
        ("Figure 1: Official Placement and Reporting for Duty at PPAPP HQ", "#figure-1-official-placement-and-reporting-for-duty-at-ppapp-hq"),
        ("Figure 2: The Victorian Penang Town Hall on the Esplanade, Early Home of the Penang Library (1883–1905)", "#figure-2-the-victorian-penang-town-hall-on-the-esplanade-early-home-of-the-penang-library-18831905"),
        ("Figure 3: The Front Facade and Main Entrance of PPAPP HQ in Seberang Jaya", "#figure-3-the-front-facade-and-main-entrance-of-ppapp-hq-in-seberang-jaya"),
        ("Figure 4: PPAPP Official Vision and Mission Charter (Penang2030 Alignment)", "#figure-4-ppapp-official-vision-and-mission-charter-penang2030-alignment"),
        ("Figure 5: PPAPP Official Client Charter", "#figure-5-ppapp-official-client-charter"),
        ("Figure 6: PPAPP Quality Policy and Operational Objectives", "#figure-6-ppapp-quality-policy-and-operational-objectives"),
        ("Figure 7: Official Reconstructed Organizational Chart of PPAPP", "#figure-7-official-reconstructed-organizational-chart-of-ppapp"),
        ("Figure 8: Approved Eight-Week Departmental Rotational Schedule at PPAPP HQ", "#figure-8-approved-eight-week-departmental-rotational-schedule-at-ppapp-hq"),
        ("Figure 9: Koha ILS Bibliographic Cataloguing Interface (MARC21 Record Entry)", "#figure-9-koha-ils-bibliographic-cataloguing-interface-marc21-record-entry"),
        ("Figure 10: Holdings Creation, Barcode Affixing and Branch Allocation Preparation", "#figure-10-holdings-creation-barcode-affixing-and-branch-allocation-preparation"),
        ("Figure 11: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling", "#figure-11-physical-end-processing-property-stamping-rfid-tag-integration-and-spine-labelling"),
        ("Figure 12: Internal PC Hardware Diagnostics and Power Supply Unit (PSU) Replacement", "#figure-12-internal-pc-hardware-diagnostics-and-power-supply-unit-psu-replacement"),
        ("Figure 13: System Audit and UEFI Image Deployment at Circulation Counter Workstations", "#figure-13-system-audit-and-uefi-image-deployment-at-circulation-counter-workstations"),
        ("Figure 14: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk", "#figure-14-koha-ils-self-checkout-terminals-and-patron-service-advisory-desk"),
        ("Figure 15: Branch Network Deployment and Facility Assessment at PPAPP @ Rumah Buku Seberang Jaya", "#figure-15-branch-deployment-and-facility-assessment-at-ppapp--rumah-buku-seberang-jaya"),
        ("Figure 16: PPAPP Community Outreach and Reading Carnival Booth at SK Macang Bubok", "#figure-16-ppapp-community-outreach-and-reading-carnival-booth-at-sk-macang-bubok"),
        ("Figure 17: Reference Information Showcase: Microfilm Services and Special Collections Advisory", "#figure-17-reference-information-showcase-microfilm-services-and-special-collections-advisory"),
        ("Figure 18: Official PPAPP Merdeka Day Exhibition Pavilion and Community Engagement Counter", "#figure-18-official-ppapp-merdeka-day-exhibition-pavilion-and-community-engagement-counter"),
        ("Figure 19: Interactive 360-Degree Panoramic Mapping and Tripod Staging Session at PPAPP Branch", "#figure-19-interactive-360-degree-panoramic-mapping-and-tripod-staging-session-at-ppapp-branch"),
        ("Figure 20: Promotional Virtual Tour Access Card and Interactive QR Code Portal", "#figure-20-promotional-virtual-tour-access-card-and-interactive-qr-code-portal")
    ]"""

text = text.replace(old_lof, new_lof)

# 3. Update Chapter 2 figure definitions and insertion
old_ch2_block = """    fig_2_md = (
        "\\n\\n![Figure 2: The Front Facade and Main Entrance of PPAPP HQ in Seberang Jaya]"
        "(../media/report-figures/figure-1-1.jpg)\\n\\n"
        "*Figure 2: The Front Facade and Main Entrance of PPAPP HQ in Seberang Jaya*\\n"
    )
    fig_3_md = (
        "\\n\\n![Figure 3: PPAPP Official Vision and Mission Charter (Penang2030 Alignment)]"
        "(../media/report-figures/ppapp-visi-misi.jpg)\\n\\n"
        "*Figure 3: PPAPP Official Vision and Mission Charter (Penang2030 Alignment)*\\n"
    )
    fig_4_md = (
        "\\n\\n![Figure 4: PPAPP Official Client Charter]"
        "(../media/report-figures/ppapp-piagam-pelanggan.jpg)\\n\\n"
        "*Figure 4: PPAPP Official Client Charter*\\n"
    )
    fig_5_md = (
        "\\n\\n![Figure 5: PPAPP Quality Policy and Operational Objectives]"
        "(../media/report-figures/ppapp-dasar-objektif-kualiti.jpg)\\n\\n"
        "*Figure 5: PPAPP Quality Policy and Operational Objectives*\\n"
    )
    
    t2_rows = [["Service Dimension", "Official Quality Target / Benchmark"]]
    for s in payload['sections']:
        if s.get('number') == '2.2':
            for t in s.get('tables', []):
                for row in t.get('rows', []):
                    t2_rows.append(row)
    t2_md = (
        "\\n\\n### Table 2: PPAPP Official Quality Policy and Service Standards\\n\\n" +
        make_md_table(t2_rows) + "\\n"
    )
    
    fig_6_md = (
        "\\n\\n![Figure 6: Official Reconstructed Organizational Chart of PPAPP]"
        "(../media/report-figures/ppapp-org-chart.png)\\n\\n"
        "*Figure 6: Official Reconstructed Organizational Chart of PPAPP*\\n"
    )"""

new_ch2_block = """    fig_2_md = (
        "\\n\\n![Figure 2: The Victorian Penang Town Hall on the Esplanade, Early Home of the Penang Library (1883–1905)]"
        "(../media/report-figures/penang-town-hall-historic-library.jpg)\\n\\n"
        "*Figure 2: The Victorian Penang Town Hall on the Esplanade, Early Home of the Penang Library (1883–1905). "
        "Reprinted from Penang Heritage Trust (2020) and Wikimedia Commons (CC BY-SA 4.0).*\\n"
    )
    fig_3_md = (
        "\\n\\n![Figure 3: The Front Facade and Main Entrance of PPAPP HQ in Seberang Jaya]"
        "(../media/report-figures/figure-1-1.jpg)\\n\\n"
        "*Figure 3: The Front Facade and Main Entrance of PPAPP HQ in Seberang Jaya*\\n"
    )
    fig_4_md = (
        "\\n\\n![Figure 4: PPAPP Official Vision and Mission Charter (Penang2030 Alignment)]"
        "(../media/report-figures/ppapp-visi-misi.jpg)\\n\\n"
        "*Figure 4: PPAPP Official Vision and Mission Charter (Penang2030 Alignment)*\\n"
    )
    fig_5_md = (
        "\\n\\n![Figure 5: PPAPP Official Client Charter]"
        "(../media/report-figures/ppapp-piagam-pelanggan.jpg)\\n\\n"
        "*Figure 5: PPAPP Official Client Charter*\\n"
    )
    fig_6_md = (
        "\\n\\n![Figure 6: PPAPP Quality Policy and Operational Objectives]"
        "(../media/report-figures/ppapp-dasar-objektif-kualiti.jpg)\\n\\n"
        "*Figure 6: PPAPP Quality Policy and Operational Objectives*\\n"
    )
    
    t2_rows = [["Service Dimension", "Official Quality Target / Benchmark"]]
    for s in payload['sections']:
        if s.get('number') == '2.2':
            for t in s.get('tables', []):
                for row in t.get('rows', []):
                    t2_rows.append(row)
    t2_md = (
        "\\n\\n### Table 2: PPAPP Official Quality Policy and Service Standards\\n\\n" +
        make_md_table(t2_rows) + "\\n"
    )
    
    fig_7_md = (
        "\\n\\n![Figure 7: Official Reconstructed Organizational Chart of PPAPP]"
        "(../media/report-figures/ppapp-org-chart.png)\\n\\n"
        "*Figure 7: Official Reconstructed Organizational Chart of PPAPP*\\n"
    )"""

text = text.replace(old_ch2_block, new_ch2_block)

# 4. Update Chapter 2 regex replacement
old_ch2_sub = """    ch2_clean = re.sub(
        r'(##\\s*2\\.1\\s*Overview of the Organization[\\s\\S]*?)(##\\s*2\\.2)',
        r'\\1' + t1_md + fig_2_md + r'\\n\\2',
        ch2_clean
    )
    ch2_clean = re.sub(
        r'(##\\s*2\\.2\\s*Vision, Mission and Quality Policy Standards[\\s\\S]*?)(##\\s*2\\.3)',
        r'\\1' + fig_3_md + fig_4_md + fig_5_md + t2_md + r'\\n\\2',
        ch2_clean
    )
    ch2_clean = re.sub(
        r'(##\\s*2\\.3\\s*Organizational Structure[\\s\\S]*?)(##\\s*2\\.4)',
        r'\\1' + fig_6_md + t3_md + r'\\n\\2',
        ch2_clean
    )"""

new_ch2_sub = """    if "nearly seventy years." in ch2_clean:
        parts = ch2_clean.split("nearly seventy years.", 1)
        ch2_clean = parts[0] + "nearly seventy years." + fig_2_md + parts[1]

    ch2_clean = re.sub(
        r'(##\\s*2\\.1\\s*Overview of the Organization[\\s\\S]*?)(##\\s*2\\.2)',
        r'\\1' + t1_md + fig_3_md + r'\\n\\2',
        ch2_clean
    )
    ch2_clean = re.sub(
        r'(##\\s*2\\.2\\s*Vision, Mission and Quality Policy Standards[\\s\\S]*?)(##\\s*2\\.3)',
        r'\\1' + fig_4_md + fig_5_md + fig_6_md + t2_md + r'\\n\\2',
        ch2_clean
    )
    ch2_clean = re.sub(
        r'(##\\s*2\\.3\\s*Organizational Structure[\\s\\S]*?)(##\\s*2\\.4)',
        r'\\1' + fig_7_md + t3_md + r'\\n\\2',
        ch2_clean
    )"""

text = text.replace(old_ch2_sub, new_ch2_sub)

# 5. Update Chapter 3 figures 7-19 to 8-20
old_ch3_figs = """    fig_7_md = "\\n\\n![Figure 7: Approved Eight-Week Departmental Rotational Schedule at PPAPP HQ](../media/report-figures/training-schedule.jpeg)\\n\\n*Figure 7: Approved Eight-Week Departmental Rotational Schedule at PPAPP HQ*\\n"
    fig_8_md = "\\n\\n![Figure 8: Koha ILS Bibliographic Cataloguing Interface (MARC21 Record Entry)](../media/report-figures/koha-cataloguing-interface.png)\\n\\n*Figure 8: Koha ILS Bibliographic Cataloguing Interface (MARC21 Record Entry)*\\n"
    fig_9_md = "\\n\\n![Figure 9: Holdings Creation, Barcode Affixing and Branch Allocation Preparation](../media/report-figures/holdings-barcode-preparation.jpg)\\n\\n*Figure 9: Holdings Creation, Barcode Affixing and Branch Allocation Preparation*\\n"
    fig_10_md = "\\n\\n![Figure 10: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling](../media/report-figures/physical-end-processing-stamping.jpg)\\n\\n*Figure 10: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling*\\n"
    fig_11_md = "\\n\\n![Figure 11: Internal PC Hardware Diagnostics and Power Supply Unit (PSU) Replacement](../media/report-figures/pc-hardware-maintenance-psu.jpg)\\n\\n*Figure 11: Internal PC Hardware Diagnostics and Power Supply Unit (PSU) Replacement*\\n"
    fig_12_md = "\\n\\n![Figure 12: System Audit and UEFI Image Deployment at Circulation Counter Workstations](../media/report-figures/system-backup-counter-audit.jpg)\\n\\n*Figure 12: System Audit and UEFI Image Deployment at Circulation Counter Workstations*\\n"
    fig_13_md = "\\n\\n![Figure 13: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk](../media/report-figures/koha-self-checkout-kiosk.jpg)\\n\\n*Figure 13: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk*\\n"
    fig_14_md = "\\n\\n![Figure 14: Branch Network Deployment and Facility Assessment at PPAPP @ Rumah Buku Seberang Jaya](../media/report-figures/branch-deployment-rumah-buku.jpg)\\n\\n*Figure 14: Branch Network Deployment and Facility Assessment at PPAPP @ Rumah Buku Seberang Jaya*\\n"
    fig_15_md = "\\n\\n![Figure 15: PPAPP Community Outreach and Reading Carnival Booth at SK Macang Bubok](../media/report-figures/school-outreach-sk-macang-bubok.jpg)\\n\\n*Figure 15: PPAPP Community Outreach and Reading Carnival Booth at SK Macang Bubok*\\n"
    fig_16_md = "\\n\\n![Figure 16: Reference Information Showcase: Microfilm Services and Special Collections Advisory](../media/report-figures/reference-services-showcase.jpg)\\n\\n*Figure 16: Reference Information Showcase: Microfilm Services and Special Collections Advisory*\\n"
    fig_17_md = "\\n\\n![Figure 17: Official PPAPP Merdeka Day Exhibition Pavilion and Community Engagement Counter](../media/report-figures/merdeka-outreach-exhibition.jpg)\\n\\n*Figure 17: Official PPAPP Merdeka Day Exhibition Pavilion and Community Engagement Counter*\\n"
    fig_18_md = "\\n\\n![Figure 18: Interactive 360-Degree Panoramic Mapping and Tripod Staging Session at PPAPP Branch](../media/report-figures/virtual-tour-360-mapping-session.jpg)\\n\\n*Figure 18: Interactive 360-Degree Panoramic Mapping and Tripod Staging Session at PPAPP Branch*\\n"
    fig_19_md = "\\n\\n![Figure 19: Promotional Virtual Tour Access Card and Interactive QR Code Portal](../media/report-figures/ppapp_virtual_tour_card.png)\\n\\n*Figure 19: Promotional Virtual Tour Access Card and Interactive QR Code Portal*\\n"

    ch3_clean = re.sub(r'(##\\s*3\\.1\\s*Overview of Training Schedule[\\s\\S]*?)(##\\s*3\\.2)', r'\\1' + fig_7_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.2\\.1\\s*Bibliographic Record Creation[\\s\\S]*?)(###\\s*3\\.2\\.2)', r'\\1' + fig_8_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.2\\.3\\s*Holdings Creation[\\s\\S]*?)(###\\s*3\\.2\\.4)', r'\\1' + fig_9_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.2\\.4\\s*Physical End-Processing[\\s\\S]*?)(###\\s*3\\.2\\.5)', r'\\1' + fig_10_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.3\\.1\\s*PC Hardware Maintenance[\\s\\S]*?)(###\\s*3\\.3\\.2)', r'\\1' + fig_11_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.3\\.2\\s*System Image Backup[\\s\\S]*?)(###\\s*3\\.3\\.3)', r'\\1' + fig_12_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.4\\.1\\s*Public Counter Operations[\\s\\S]*?)(###\\s*3\\.4\\.2)', r'\\1' + fig_13_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.5\\.1\\s*Branch Library Deployments[\\s\\S]*?)(###\\s*3\\.5\\.2)', r'\\1' + fig_14_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.5\\.3\\s*Library Outreach and Community Programmes[\\s\\S]*?)(##\\s*3\\.6)', r'\\1' + fig_15_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.6\\.1\\s*Reference Desk Inquiries[\\s\\S]*?)(###\\s*3\\.6\\.2)', r'\\1' + fig_16_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(##\\s*3\\.7\\s*Library Outreach and National Day Programme[\\s\\S]*?)(##\\s*3\\.8)', r'\\1' + fig_17_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.8\\.1\\s*Planning and Panoramic Photography[\\s\\S]*?)(###\\s*3\\.8\\.2)', r'\\1' + fig_18_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.8\\.2\\s*Tour Assembly and Presentation[\\s\\S]*?)(##\\s*3\\.9)', r'\\1' + fig_19_md + r'\\n\\2', ch3_clean)"""

new_ch3_figs = """    fig_8_md = "\\n\\n![Figure 8: Approved Eight-Week Departmental Rotational Schedule at PPAPP HQ](../media/report-figures/training-schedule.jpeg)\\n\\n*Figure 8: Approved Eight-Week Departmental Rotational Schedule at PPAPP HQ*\\n"
    fig_9_md = "\\n\\n![Figure 9: Koha ILS Bibliographic Cataloguing Interface (MARC21 Record Entry)](../media/report-figures/koha-cataloguing-interface.png)\\n\\n*Figure 9: Koha ILS Bibliographic Cataloguing Interface (MARC21 Record Entry)*\\n"
    fig_10_md = "\\n\\n![Figure 10: Holdings Creation, Barcode Affixing and Branch Allocation Preparation](../media/report-figures/holdings-barcode-preparation.jpg)\\n\\n*Figure 10: Holdings Creation, Barcode Affixing and Branch Allocation Preparation*\\n"
    fig_11_md = "\\n\\n![Figure 11: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling](../media/report-figures/physical-end-processing-stamping.jpg)\\n\\n*Figure 11: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling*\\n"
    fig_12_md = "\\n\\n![Figure 12: Internal PC Hardware Diagnostics and Power Supply Unit (PSU) Replacement](../media/report-figures/pc-hardware-maintenance-psu.jpg)\\n\\n*Figure 12: Internal PC Hardware Diagnostics and Power Supply Unit (PSU) Replacement*\\n"
    fig_13_md = "\\n\\n![Figure 13: System Audit and UEFI Image Deployment at Circulation Counter Workstations](../media/report-figures/system-backup-counter-audit.jpg)\\n\\n*Figure 13: System Audit and UEFI Image Deployment at Circulation Counter Workstations*\\n"
    fig_14_md = "\\n\\n![Figure 14: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk](../media/report-figures/koha-self-checkout-kiosk.jpg)\\n\\n*Figure 14: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk*\\n"
    fig_15_md = "\\n\\n![Figure 15: Branch Network Deployment and Facility Assessment at PPAPP @ Rumah Buku Seberang Jaya](../media/report-figures/branch-deployment-rumah-buku.jpg)\\n\\n*Figure 15: Branch Network Deployment and Facility Assessment at PPAPP @ Rumah Buku Seberang Jaya*\\n"
    fig_16_md = "\\n\\n![Figure 16: PPAPP Community Outreach and Reading Carnival Booth at SK Macang Bubok](../media/report-figures/school-outreach-sk-macang-bubok.jpg)\\n\\n*Figure 16: PPAPP Community Outreach and Reading Carnival Booth at SK Macang Bubok*\\n"
    fig_17_md = "\\n\\n![Figure 17: Reference Information Showcase: Microfilm Services and Special Collections Advisory](../media/report-figures/reference-services-showcase.jpg)\\n\\n*Figure 17: Reference Information Showcase: Microfilm Services and Special Collections Advisory*\\n"
    fig_18_md = "\\n\\n![Figure 18: Official PPAPP Merdeka Day Exhibition Pavilion and Community Engagement Counter](../media/report-figures/merdeka-outreach-exhibition.jpg)\\n\\n*Figure 18: Official PPAPP Merdeka Day Exhibition Pavilion and Community Engagement Counter*\\n"
    fig_19_md = "\\n\\n![Figure 19: Interactive 360-Degree Panoramic Mapping and Tripod Staging Session at PPAPP Branch](../media/report-figures/virtual-tour-360-mapping-session.jpg)\\n\\n*Figure 19: Interactive 360-Degree Panoramic Mapping and Tripod Staging Session at PPAPP Branch*\\n"
    fig_20_md = "\\n\\n![Figure 20: Promotional Virtual Tour Access Card and Interactive QR Code Portal](../media/report-figures/ppapp_virtual_tour_card.png)\\n\\n*Figure 20: Promotional Virtual Tour Access Card and Interactive QR Code Portal*\\n"

    ch3_clean = re.sub(r'(##\\s*3\\.1\\s*Overview of Training Schedule[\\s\\S]*?)(##\\s*3\\.2)', r'\\1' + fig_8_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.2\\.1\\s*Bibliographic Record Creation[\\s\\S]*?)(###\\s*3\\.2\\.2)', r'\\1' + fig_9_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.2\\.3\\s*Holdings Creation[\\s\\S]*?)(###\\s*3\\.2\\.4)', r'\\1' + fig_10_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.2\\.4\\s*Physical End-Processing[\\s\\S]*?)(###\\s*3\\.2\\.5)', r'\\1' + fig_11_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.3\\.1\\s*PC Hardware Maintenance[\\s\\S]*?)(###\\s*3\\.3\\.2)', r'\\1' + fig_12_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.3\\.2\\s*System Image Backup[\\s\\S]*?)(###\\s*3\\.3\\.3)', r'\\1' + fig_13_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.4\\.1\\s*Public Counter Operations[\\s\\S]*?)(###\\s*3\\.4\\.2)', r'\\1' + fig_14_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.5\\.1\\s*Branch Library Deployments[\\s\\S]*?)(###\\s*3\\.5\\.2)', r'\\1' + fig_15_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.5\\.3\\s*Library Outreach and Community Programmes[\\s\\S]*?)(##\\s*3\\.6)', r'\\1' + fig_16_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.6\\.1\\s*Reference Desk Inquiries[\\s\\S]*?)(###\\s*3\\.6\\.2)', r'\\1' + fig_17_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(##\\s*3\\.7\\s*Library Outreach and National Day Programme[\\s\\S]*?)(##\\s*3\\.8)', r'\\1' + fig_18_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.8\\.1\\s*Planning and Panoramic Photography[\\s\\S]*?)(###\\s*3\\.8\\.2)', r'\\1' + fig_19_md + r'\\n\\2', ch3_clean)
    ch3_clean = re.sub(r'(###\\s*3\\.8\\.2\\s*Tour Assembly and Presentation[\\s\\S]*?)(##\\s*3\\.9)', r'\\1' + fig_20_md + r'\\n\\2', ch3_clean)"""

text = text.replace(old_ch3_figs, new_ch3_figs)

with open(SCRIPT_PATH, "w", encoding="utf-8") as f:
    f.write(text)

print("generate_complete_report_markdown.py successfully updated to 20 figures!")
