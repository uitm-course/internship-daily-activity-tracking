from pathlib import Path

# 1. Update scripts/consistent_s32_snippets.py
p_snip = Path("scripts/consistent_s32_snippets.py")
snip_text = p_snip.read_text(encoding="utf-8")

# Remove Figure 10 from SECTION_324
old_fig10 = '''    md.append("![Figure 10: Regional Branch Library Operations and Community Outreach at Penanti Branch](../media/report-figures/branch-deployment-rumah-buku.jpg)\\n")
    md.append("*Figure 10: Regional Branch Library Operations and Community Outreach at Penanti Branch*\\n")\n'''

if old_fig10 in snip_text:
    snip_text = snip_text.replace(old_fig10, "")
    print("Removed Figure 10 from consistent_s32_snippets.py")
else:
    print("Warning: old_fig10 not found in consistent_s32_snippets.py")

# Renumber Figure 11 -> Figure 10
snip_text = snip_text.replace("Figure 11: Reference Advisory and Local Heritage Research Services",
                              "Figure 10: Reference Advisory and Local Heritage Research Services")

# Renumber Figure 12 -> Figure 11
snip_text = snip_text.replace("Figure 12: School Reading Outreach and Storytelling Session at SK Macang Bubok",
                              "Figure 11: School Reading Outreach and Storytelling Session at SK Macang Bubok")

# Renumber Figure 13 -> Figure 12
snip_text = snip_text.replace("Figure 13: 360-Degree Panoramic Photography Mapping Session for Virtual Tour",
                              "Figure 12: 360-Degree Panoramic Photography Mapping Session for Virtual Tour")

p_snip.write_text(snip_text, encoding="utf-8")
print("Saved updated scripts/consistent_s32_snippets.py.")

# 2. Update scripts/build_and_audit_senior_report.py
p_build = Path("scripts/build_and_audit_senior_report.py")
build_text = p_build.read_text(encoding="utf-8")

# Update docstring
build_text = build_text.replace("13 core milestone figures (Figure 1 to Figure 13)",
                                "12 core milestone figures (Figure 1 to Figure 12)")

# Update lof_items
old_lof_block = '''        ("Figure 9: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk", "#figure-9-koha-ils-self-checkout-terminals-and-patron-service-advisory-desk"),
        ("Figure 10: Regional Branch Library Operations and Community Outreach at Penanti Branch", "#figure-10-regional-branch-library-operations-and-community-outreach-at-penanti-branch"),
        ("Figure 11: Reference Advisory and Local Heritage Research Services", "#figure-11-reference-advisory-and-local-heritage-research-services"),
        ("Figure 12: School Reading Outreach and Storytelling Session at SK Macang Bubok", "#figure-12-school-reading-outreach-and-storytelling-session-at-sk-macang-bubok"),
        ("Figure 13: 360-Degree Panoramic Photography Mapping Session for Virtual Tour", "#figure-13-360-degree-panoramic-photography-mapping-session-for-virtual-tour")'''

new_lof_block = '''        ("Figure 9: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk", "#figure-9-koha-ils-self-checkout-terminals-and-patron-service-advisory-desk"),
        ("Figure 10: Reference Advisory and Local Heritage Research Services", "#figure-10-reference-advisory-and-local-heritage-research-services"),
        ("Figure 11: School Reading Outreach and Storytelling Session at SK Macang Bubok", "#figure-11-school-reading-outreach-and-storytelling-session-at-sk-macang-bubok"),
        ("Figure 12: 360-Degree Panoramic Photography Mapping Session for Virtual Tour", "#figure-12-360-degree-panoramic-photography-mapping-session-for-virtual-tour")'''

if old_lof_block in build_text:
    build_text = build_text.replace(old_lof_block, new_lof_block)
    print("Updated lof_items in build_and_audit_senior_report.py")
else:
    print("Warning: old_lof_block not found in build_and_audit_senior_report.py")

p_build.write_text(build_text, encoding="utf-8")
print("Saved updated scripts/build_and_audit_senior_report.py.")
