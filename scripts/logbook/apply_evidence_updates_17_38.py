import os
import sys
import re
import json

sys.path.append('scripts/audit')
from calibrate_days_17_38 import CALIBRATED as DRAFTS

# 1. Update DAY_OVERRIDES in scripts/logbook/generate_all_html_logbooks.py
gen_file = 'scripts/logbook/generate_all_html_logbooks.py'
with open(gen_file, 'r', encoding='utf-8') as f:
    gen_content = f.read()

# Build the replacement string for Days 17 to 38
overrides_code_parts = []
for d in range(17, 39):
    txt = DRAFTS[d]
    overrides_code_parts.append(f"    {d}: '''{txt}''',")

overrides_replacement = "\n\n".join(overrides_code_parts)
# replace from "    17: '''" to the end of Day 38
pattern = r"    17: '''.*?    38: '''.*?'''"
if re.search(pattern, gen_content, re.DOTALL):
    # Notice we don't have trailing comma on 38 in original or we can add it
    new_gen_content = re.sub(pattern, overrides_replacement[:-1], gen_content, flags=re.DOTALL)
    with open(gen_file, 'w', encoding='utf-8') as f:
        f.write(new_gen_content)
    print("Successfully updated DAY_OVERRIDES in generate_all_html_logbooks.py")
else:
    print("ERROR: Could not find regex match for DAY_OVERRIDES 17-38")

# 2. Update DAYS_DATA in scripts/logbook/humanize_all_logbooks.py
hum_file = 'scripts/logbook/humanize_all_logbooks.py'
with open(hum_file, 'r', encoding='utf-8') as f:
    hum_content = f.read()

# Define the updated metadata for DAYS_DATA
UPDATED_DAYS_METADATA = {
    17: {
        "department": "Bahagian Rangkaian Perpustakaan - PPAPP @ Penanti & Rumah Buku Seberang Jaya",
        "supervisors": "Pegawai Pengelola Perpustakaan Desa Penanti, Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Penyodok Longkang, Pencakar Besi, 4-PC Community ICT Workstations, DDC Classification Open Shelves, Surat Khabar Harian.",
        "activities": [
            "Checked premises of PPAPP @ Rumah Buku Seberang Jaya and transitioned to PPAPP @ Penanti.",
            "Participated in community gotong-royong cleaning drains and raking fallen leaves across front compound.",
            "Audited rural library reading room, four public ICT workstations and daily newspaper racks.",
            "Guided local village students to study tables and provided reading assistance.",
            "Shelved returned Malay fiction and revision books according to DDC schedules."
        ]
    },
    18: {
        "department": "Bahagian Rangkaian Perpustakaan & Unit Promosi - Outreach SK Macang Bubok & PPAPP @ AEON Mall Alma",
        "supervisors": "Pn. Roshita binti Ibrahim (Penyelaras SK Macang Bubok), Pegawai Pengelola AEON Alma, Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Buku Program Rasmi, Kain Rentang PPAPP, Info Hunt Activity Sheets, Koha Branch System, Rak Pameran Buku Kelompok.",
        "activities": [
            "Traveled to SK Macang Bubok for morning library outreach exhibition and reading carnival.",
            "Assembled exhibition booth, displayed mass collections and managed student registration.",
            "Facilitated interactive Info Hunt activity guiding pupils through reference book indexes.",
            "Reported to PPAPP @ AEON Mall Alma for afternoon shopping mall library service.",
            "Handled circulation counter loans and reshelved returned fiction in family reading lounge."
        ]
    },
    19: {
        "department": "Bahagian Rangkaian Perpustakaan - PPAPP @ Digital Tasek Gelugor (PDTG)",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Pegawai Pengelola PDTG)",
        "systems_tools": "Kiosk Kendiri Pintar RFID, Kindle E-Readers, Desktop Workstations Multimedia Lab, Troli Buku Pukal, DDC Classification Schedules.",
        "activities": [
            "Received massive consignment of bulk books dispatched from headquarters technical division.",
            "Conducted intensive full-day mass book sorting and shelf realignment across stacks.",
            "Shelved hundreds of newly arrived volumes across adult, teen and children sections according to DDC.",
            "Tested functionality of public digital learning workstations and Kindle e-reader units.",
            "Inspected RFID smart self-checkout terminal and reviewed community service charter."
        ]
    },
    20: {
        "department": "Bahagian Rangkaian Perpustakaan - Perpustakaan Pekan Bagan Ajam (PBA)",
        "supervisors": "Kak Manja (Pegawai Pengelola PBA), Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Kelab Permainan Interaktif Kanak-Kanak, Mainan Kognitif Edukatif, Rod Kayu Surat Khabar, Notis Tarif Percetakan, Peti Book Drop.",
        "activities": [
            "Toured two-story branch facilities and reviewed youth engagement strategies with Kak Manja.",
            "Conducted inventory of cognitive educational toys in the interactive children play club.",
            "Fixed daily newspapers onto wooden reading rods in the ground-floor reading lounge.",
            "Processed returned books from morning trolleys and cleared the external book drop box.",
            "Manned the circulation desk to assist local visitors with book borrowing and renewals."
        ]
    },
    21: {
        "department": "Bahagian Rangkaian Perpustakaan - PPAPP @ Bertam (Daerah SPU)",
        "supervisors": "Encik Hazwan (Pegawai Bertugas Cawangan Bertam), Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Galeri TYT Tun Abdul Rahman Abbas, Platform Digital Pickatale, Surat Khabar 4 Bahasa, Koha Circulation Module.",
        "activities": [
            "Conducted branch orientation with Encik Hazwan covering regional district operations.",
            "Examined archival collections inside Galeri Khazanah TYT Tun Abdul Rahman Abbas (7th Governor).",
            "Guided junior patrons in exploring early literacy e-books on the Pickatale digital platform.",
            "Arranged daily newspapers across four languages in the main reading lounge.",
            "Managed circulation counter duties during busy Saturday afternoon family attendance."
        ]
    },
    22: {
        "department": "Bahagian Perkhidmatan Perpustakaan dan Maklumat (BPPM) - Unit Gerakan Literasi (UGL) & Bilik Snoezelen",
        "supervisors": "Pegawai Unit Gerakan Literasi (UGL), Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Bilik Snoezelen Multi-Sensori, Buku Cerita Taktil Tekstur, Kusyen Lantai Interaktif, Bahan Promosi Malaysia #QuranHour.",
        "activities": [
            "Reported to headquarters to begin Week 5 under Unit Gerakan Literasi and Children Library.",
            "Received briefing on statewide community reading campaigns and Malaysia #QuranHour preparations.",
            "Inspected multi-sensory equipment and tactile textured books in Bilik Snoezelen.",
            "Assisted visiting parents and children with junior storybook selections.",
            "Arranged floor cushions and puzzle games in preparation for weekend literacy workshops."
        ]
    },
    23: {
        "department": "BPPM - Unit Gerakan Literasi & Pemuliharaan Bahan (Book Care)",
        "supervisors": "Cik Ummil Khairiah binti Azhar (Penolong Pustakawan S6), Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Gam Pemuliharaan Neutral-pH, Pita Pembaikan Bebas Asid (Acid-Free Tape), Pita Kain Tulang Buku (Linen Tape), Tulang Pelipat (Bone Folder).",
        "activities": [
            "Inspected returned books to identify damaged copies requiring physical conservation.",
            "Repaired torn pages using acid-free archival mending tape to prevent future yellowing.",
            "Re-glued detached book covers using archival neutral-pH adhesive and bone folders.",
            "Reinforced weakened book spines using durable linen cloth binding tape.",
            "Maintained book care preservation logbook and reshelved restored copies."
        ]
    },
    24: {
        "department": "BPPM - Unit Gerakan Literasi & Khidmat Komuniti (Majlis Malaysia #QuranHour)",
        "supervisors": "Puan Norma Binti Abdullah @ Omar, Pegawai Unit Gerakan Literasi",
        "systems_tools": "Sistem Audio Auditorium, Mikrofon Tanpa Wayar, Buku Program #QuranHour, Kaunter Pendaftaran Peserta, Kaunter Sirkulasi Koha.",
        "activities": [
            "Set up Main Auditorium seating, stage furniture and audio sound system for Malaysia #QuranHour.",
            "Tested handheld wireless microphones and managed attendee arrival registration.",
            "Welcomed community participants, senior citizens and official religious dignitaries.",
            "Received official certificate of appreciation for supporting the state literacy ceremony.",
            "Assisted main circulation desk during the afternoon post-event borrowing peak."
        ]
    },
    25: {
        "department": "Unit Promosi & Unit Gerakan Literasi - Karnival Ambang Merdeka Sahabat MADANI @ UiTM Permatang Pauh",
        "supervisors": "Puan Dayah (Pegawai Promosi PPAPP), Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Reruai Promosi PPAPP, Portal u-Pustaka, Aplikasi PPAPP eLib, Tablet Pendaftaran Mudah Alih, Penanda Buku Merdeka.",
        "activities": [
            "Deployed to UiTM Cawangan Pulau Pinang Kampus Permatang Pauh for Sahabat MADANI Carnival.",
            "Erected outdoor promotional canopy and curated patriotic book displays on campus.",
            "Demonstrated u-Pustaka national digital portal and PPAPP eLib mobile reading app.",
            "Registered university students and staff as active public library members via tablets.",
            "Conducted interactive Merdeka history quizzes and distributed commemorative bookmarks."
        ]
    },
    26: {
        "department": "BPPM - Perpustakaan Kanak-Kanak & Kaunter Sirkulasi Utama",
        "supervisors": "Cik Ummil Khairiah binti Azhar (Penolong Pustakawan S6), Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Pelekat Tulang DDC, Pita Perlindungan Lutsinar, Sistem Koha, Bungkusan Cenderahati Kanak-Kanak, Bendera Jalur Gemilang Mini.",
        "activities": [
            "Affixed DDC spine call number labels onto newly catalogued junior storybooks.",
            "Protected book spine labels with transparent heavy-duty adhesive tape.",
            "Assisted visiting families at circulation desk by entering patron ID numbers into Koha.",
            "Packed one hundred children gift bags with stationery and mini flags for National Day parade.",
            "Maintained orderly book displays and reading areas across the children department."
        ]
    },
    27: {
        "department": "Unit Promosi & Outreach Negeri - Sambutan Hari Kebangsaan Peringkat Negeri @ Padang Kota Lama",
        "supervisors": "Puan Norma Binti Abdullah @ Omar, Pegawai Protokol SUK Pulau Pinang, Warga Kerja PPAPP",
        "systems_tools": "Khemah Pameran Luar, Banner Jalur Gemilang, Tablet Pendaftaran Keahlian, Kuiz Patriotik Kanak-Kanak, Penanda Buku Peringatan.",
        "activities": [
            "Mobilized before sunrise at 4.00 AM across Penang Bridge to Esplanade George Town.",
            "Assembled outdoor exhibition tent and hung Jalur Gemilang banners with state protocol officers.",
            "Engaged holiday crowds with patriotic trivia quizzes and distributed reading tokens.",
            "Registered over sixty new public library members using mobile electronic tablets.",
            "Dismantled exhibition infrastructure and packed supplies safely into the library van."
        ]
    },
    28: {
        "department": "BPPM - Perpustakaan Kanak-Kanak & Zon E-Sport / Kaunter Sirkulasi",
        "supervisors": "Cik Ummil Khairiah binti Azhar (Penolong Pustakawan S6), Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Buku Cerita The Smart Crow, Konsol Permainan PS5, Simulator Perlumbaan, Sistem Koha, Buku Log Giliran E-Sport.",
        "activities": [
            "Welcomed kindergarten study tour from Tadika Kota Konstantinopel to children library.",
            "Delivered animated storytelling session of 'The Smart Crow' with interactive voice acting.",
            "Supervised youth E-Sport zone managing PlayStation 5 console and racing simulator turns.",
            "Monitored digital gaming time limits and verified participant membership in Koha.",
            "Audited patron borrower accounts and updated contact details in the circulation system."
        ]
    },
    29: {
        "department": "Perpustakaan Cawangan KOMTAR (Tingkat 3) - Khidmat Media Digital & Sirkulasi",
        "supervisors": "Pegawai Pengelola Perpustakaan KOMTAR, Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Kamera Video Digital, Tripod Studio, Novel Remaja 'KL Tower of Terror' (Nayli Nasran), Perisian Suntingan Video, Facebook Creator Studio.",
        "activities": [
            "Traveled to urban commercial branch at KOMTAR Level 3 in George Town.",
            "Evaluated branch layout and selected youth novel 'KL Tower of Terror' for video review.",
            "Drafted spoken script highlighting core moral values and plot lessons.",
            "Recorded video book review using digital camera and lighting equipment.",
            "Edited video recording with logos for publication on official PPAPP @ KOMTAR Facebook.",
            "Managed circulation counter loans and shelf maintenance during afternoon hours."
        ]
    },
    30: {
        "department": "Perpustakaan Cawangan Daerah Timur Laut (Georgetown, JKR 2936)",
        "supervisors": "Kak Sabrina & Encik Ismail (Pegawai Pengelola Perpustakaan DTL), Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Koleksi Lincoln Corner, Rak Surat Khabar 4 Bahasa, Bilik I-Play Sensori Kanak-Kanak, Kiosk Layan Diri RFID, Kaunter Sirkulasi Koha.",
        "activities": [
            "Reported to historic heritage branch along Jalan Scotland and sorted 4-language newspapers.",
            "Conducted shelf-reading across open stacks and organized American Lincoln Corner collection.",
            "Inspected sensory facilities inside early childhood I-Play room for safety and neatness.",
            "Verified operation of RFID self-checkout kiosks and monitored study table plug fee policies.",
            "Assisted visiting researchers at reference counter with local historical street name inquiries."
        ]
    },
    31: {
        "department": "Bahagian Teknologi Maklumat (BTM) - Projek Khas Lawatan Maya 360°",
        "supervisors": "Puan Norma Binti Abdullah @ Omar, Encik Hairul Fikri Bin Omar (Penolong Pegawai Teknologi Maklumat FA5)",
        "systems_tools": "Pelan Lantai Arkitek, Carta Perbatuan Projek, Pita Pelekat Biru Penanda Lantai, Templat Poster Kesedaran Integriti.",
        "activities": [
            "Attended Special Project kickoff meeting with supervisor Puan Norma and IT officer Encik Hairul.",
            "Appointed as Group Leader to direct photography fieldwork schedules and technical coding.",
            "Finalized project scope: 360-Degree Virtual Tour covering seven selected PPAPP branches.",
            "Mapped shooting nodes on architectural floor plans and established blue-tape marking rules.",
            "Designed workplace integrity advocacy graphic templates in graphic design suite."
        ]
    },
    32: {
        "department": "Projek Khas - Fotografi Bertam & Pangkalan Data Web (BTM)",
        "supervisors": "Encik Hairul Fikri Bin Omar, Pegawai Pengelola Cawangan Bertam, Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Kamera Panorama 360°, Tripod Tugas Berat (1.5m), Pita Penanda Biru, Analisis Metadata u-Pustaka, Repositori GitHub.",
        "activities": [
            "Conducted first panoramic photography fieldwork session at Bertam branch library.",
            "Calibrated 360-degree camera on heavy-duty tripod at standard eye level (1.5 metres).",
            "Marked fifteen spatial floor nodes across lobby, stacks, and study halls with blue tape.",
            "Analyzed u-Pustaka digital metadata to prepare descriptive information modals.",
            "Initialized HTML web virtual tour codebase and established project GitHub repository."
        ]
    },
    33: {
        "department": "Projek Khas - Fotografi Jawi & Kod Navigasi (BTM)",
        "supervisors": "Encik Hairul Fikri Bin Omar, Pegawai Pengelola Cawangan Jawi, Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Kamera Panorama 360° Insta360, Kawalan Pendedahan HDR, Perisian Cantuman Panorama, Skrip Navigasi JavaScript.",
        "activities": [
            "Traveled to South Seberang Perai to conduct 360 photography fieldwork at Jawi branch.",
            "Adjusted HDR multi-exposure settings to compensate for high contrast from perimeter windows.",
            "Marked fourteen floor photography nodes across reading areas and outdoor garden walkway.",
            "Stitched circular dual-fisheye files into equirectangular panoramic image scenes.",
            "Programmed interactive JavaScript navigation arrows connecting adjacent branch rooms."
        ]
    },
    34: {
        "department": "Projek Khas - Fotografi Bukit Mertajam & AEON Mall Alma (BTM)",
        "supervisors": "Encik Hairul Fikri Bin Omar, Pegawai Pengelola Cawangan BM & Alma, Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Kamera Panorama 360°, Tripod Kompak, Pita Penanda Lantai, Pemacu Sandaran Luaran, Perisian Semakan Foto.",
        "activities": [
            "Conducted panoramic photography at Bukit Mertajam town branch covering twelve spatial nodes.",
            "Documented classic study areas, local newspaper racks and reference bookshelves.",
            "Relocated to PPAPP @ AEON Mall Alma for afternoon commercial branch photography.",
            "Observed patron privacy protocols by pausing shots until shoppers cleared the camera frame.",
            "Backed up master equirectangular panoramic files onto external hard drives at headquarters."
        ]
    },
    35: {
        "department": "Projek Khas - Fotografi KOMTAR & Georgetown / DTL (BTM)",
        "supervisors": "Encik Hairul Fikri Bin Omar, Pegawai Pengelola KOMTAR & DTL, Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Kamera Panorama 360°, Tripod Tugas Berat, Fasad Warisan JKR 2936, Pangkalan Data Panorama, Pemacu Sandaran Keras.",
        "activities": [
            "Captured ten panoramic scene nodes across modern urban layout at PPAPP @ KOMTAR Level 3.",
            "Documented computer stations, digital media zones and panoramic city-view windows.",
            "Photographed twelve scene nodes at historic Georgetown branch along Jalan Scotland.",
            "Captured classic wooden archways, Lincoln Corner and historic JKR 2936 exterior facade.",
            "Organized image database by branch folders and verified lighting consistency across scenes."
        ]
    },
    36: {
        "department": "Projek Khas - Fotografi Ibu Pejabat & Integrasi Pangkalan Data Negeri (BTM)",
        "supervisors": "Puan Norma Binti Abdullah @ Omar, Encik Hairul Fikri Bin Omar",
        "systems_tools": "Kamera 360°, Papan Carta Organisasi Rasmi PPAPP, Repositori GitHub (github.com/aplikasi-perpustakaan), Pelayar Web Pelbagai Platform.",
        "activities": [
            "Mapped ground-floor spaces at Seberang Jaya headquarters across twenty panoramic nodes.",
            "Documented corporate lobby and official PPAPP organizational chart board for hotspot links.",
            "Aggregated panoramic datasets of all seven branches into single centralized navigation menu.",
            "Conducted cross-platform browser testing across desktop, tablet and mobile devices.",
            "Pushed finalized code to GitHub repository (github.com/aplikasi-perpustakaan) for review."
        ]
    },
    37: {
        "department": "Projek Khas - Dokumentasi Teknikal & Latihan Pembentangan (BTM)",
        "supervisors": "Encik Hairul Fikri Bin Omar, Puan Norma Binti Abdullah @ Omar",
        "systems_tools": "Manual Pengguna & Penyelenggaraan Marzipano, Slaid Pembentangan Canva, Pelayar Ujian Prestasi, Projektor Bilik Mesyuarat.",
        "activities": [
            "Authored comprehensive technical user manual explaining virtual tour scene maintenance.",
            "Documented procedures for adding new hotspots and embedding tour iframe into official website.",
            "Conducted pre-presentation rehearsal before Puan Norma and Encik Hairul in meeting room.",
            "Refined slide deck structure and tested live web walkthrough demonstration cues.",
            "Finalized executive project summary and presentation slides for final evaluation."
        ]
    },
    38: {
        "department": "Pentadbiran & BTM - Pembentangan Akhir Projek Khas & Penutup Fieldworks",
        "supervisors": "Puan Norma Binti Abdullah @ Omar, Encik Hairul Fikri Bin Omar, Ketua-Ketua Bahagian PPAPP",
        "systems_tools": "Sistem Web Lawatan Maya 360° PPAPP, Projektor Auditorium, Repositori GitHub (github.com/aplikasi-perpustakaan), Borang Penilaian Akhir UiTM.",
        "activities": [
            "Conducted final User Acceptance Testing walkthrough with IT supervisor Encik Hairul Fikri.",
            "Delivered executive oral presentation and live interactive demonstration of 360 Virtual Tour.",
            "Demonstrated seamless navigation across seven Penang library branches on auditorium projector.",
            "Addressed panel inquiries during technical question-and-answer session with high clarity.",
            "Formally transferred master code, panoramic media files and GitHub repository rights to PPAPP.",
            "Completed exit interview with supervisor Puan Norma and obtained final training sign-off."
        ]
    }
}

# Update DAYS_DATA in humanize_all_logbooks.py using regex replacements for each day dict
for day_num, meta in UPDATED_DAYS_METADATA.items():
    # find the block for day_num
    pat = rf'(\{{\s*\"day_num\":\s*{day_num},.*?\n\s*\}})'
    m = re.search(pat, hum_content, re.DOTALL)
    if m:
        old_block = m.group(1)
        # Parse fields to update
        # Replace department
        new_block = re.sub(r'\"department\":\s*\"[^\"]+\"', f'\"department\": \"{meta["department"]}\"', old_block)
        # Replace supervisors
        new_block = re.sub(r'\"supervisors\":\s*\"[^\"]+\"', f'\"supervisors\": \"{meta["supervisors"]}\"', new_block)
        # Replace systems_tools
        new_block = re.sub(r'\"systems_tools\":\s*\"[^\"]+\"', f'\"systems_tools\": \"{meta["systems_tools"]}\"', new_block)
        # Replace activities
        act_json = json.dumps(meta["activities"], ensure_ascii=False)
        new_block = re.sub(r'\"activities\":\s*\[.*?\]', f'\"activities\": {act_json}', new_block, flags=re.DOTALL)
        
        hum_content = hum_content.replace(old_block, new_block)
    else:
        print(f"WARNING: Could not find block for day {day_num} in humanize_all_logbooks.py")

with open(hum_file, 'w', encoding='utf-8') as f:
    f.write(hum_content)
print("Successfully updated DAYS_DATA in humanize_all_logbooks.py")
