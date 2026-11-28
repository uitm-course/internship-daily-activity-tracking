from pathlib import Path

p = Path('scripts/build_and_audit_senior_report.py')
text = p.read_text(encoding='utf-8')

# 1. Update List of Figures entry
old_tof = '("Figure 6: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling", "#figure-6-physical-end-processing-property-stamping-rfid-tag-integration-and-spine-labelling")'
new_tof = '("Figure 6: Official PPAPP Cataloguing Manual - Panduan untuk Mengkatalog Bahan (Buku)", "#figure-6-official-ppapp-cataloguing-manual---panduan-untuk-mengkatalog-bahan-buku")'

if old_tof in text:
    text = text.replace(old_tof, new_tof)
    print("Replaced Figure 6 in List of Figures.")
else:
    print("Warning: old_tof not found!")

# 2. Update narrative and Figure 6 block in Section 3.2.1
old_block = '''    md.append(
        "After finishing bibliographic data entry, I was creating holdings copy records in Koha using code 942 for book type and code 952 for item barcodes. "
        "Under the patient guidance of Encik Parmeswaran A/L Balasubramaniam, I was preparing physical books by stamping the official PPAPP ink stamp onto "
        "the title page and on a secret page inside the book to prove ownership. We were pasting printed call number stickers exactly two point five "
        "centimeters from the bottom of each spine and sticking thin silver RFID security strips deep inside the back cover groove. Expensive volumes were "
        "receiving clear protective plastic wrapping. When books were completely processed, I was sorting them into wooden transit crates for branch dispatch. "
        "Crate packing was very satisfying. Teamwork made processing smooth.\\n"
    )
    md.append("![Figure 6: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling](../media/report-figures/physical-end-processing-stamping.jpg)\\n")
    md.append("*Figure 6: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling*\\n")'''

new_block = '''    md.append(
        "To guarantee uniformity across all cataloguing records, cataloguers follow the official internal manual called Panduan untuk Mengkatalog Bahan (Buku) "
        "shown in Figure 6. This technical standard specifies exact tagging conventions and call number prefixes for all library acquisitions. "
        "After finishing bibliographic data entry, I was creating holdings copy records in Koha using code 942 for book type and code 952 for item barcodes. "
        "Under the patient guidance of Encik Parmeswaran A/L Balasubramaniam, I was preparing physical books by stamping the official PPAPP ink stamp onto "
        "the title page and on a secret page inside the book to prove ownership. We were pasting printed call number stickers exactly two point five "
        "centimeters from the bottom of each spine and sticking thin silver RFID security strips deep inside the back cover groove. Expensive volumes were "
        "receiving clear protective plastic wrapping. When books were completely processed, I was sorting them into wooden transit crates for branch dispatch. "
        "Crate packing was very satisfying. Teamwork made processing smooth.\\n"
    )
    md.append("![Figure 6: Official PPAPP Cataloguing Manual - Panduan untuk Mengkatalog Bahan (Buku)](../media/report-figures/ppapp-panduan-mengkatalog-manual.jpg)\\n")
    md.append("*Figure 6: Official PPAPP Cataloguing Manual - Panduan untuk Mengkatalog Bahan (Buku)*\\n")'''

if old_block in text:
    text = text.replace(old_block, new_block)
    print("Replaced Figure 6 and narrative in Section 3.2.1.")
else:
    print("Warning: old_block not found!")

p.write_text(text, encoding='utf-8')
print("Successfully saved updates to scripts/build_and_audit_senior_report.py")
