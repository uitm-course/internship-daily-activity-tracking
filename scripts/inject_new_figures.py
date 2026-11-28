import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
PAYLOAD_PATH = REPO_ROOT / "data" / "report_payload.json"
ASSETS_DIR = REPO_ROOT / "report" / "assets"

with open(PAYLOAD_PATH, "r", encoding="utf-8") as f:
    payload = json.load(f)

# Define figures to inject by section number
figures_to_inject = {
    "3.2.3": [
        {
            "caption": "Figure 3.3: Holdings Creation, Barcode Affixing and Branch Allocation Preparation",
            "image_path": str(ASSETS_DIR / "holdings-barcode-preparation.jpg"),
            "width_inches": 5.5
        }
    ],
    "3.2.4": [
        {
            "caption": "Figure 3.4: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling",
            "image_path": str(ASSETS_DIR / "physical-end-processing-stamping.jpg"),
            "width_inches": 5.5
        }
    ],
    "3.3.1": [
        {
            "caption": "Figure 3.5: Internal PC Hardware Diagnostics and Power Supply Unit (PSU) Replacement",
            "image_path": str(ASSETS_DIR / "pc-hardware-maintenance-psu.jpg"),
            "width_inches": 5.5
        }
    ],
    "3.3.2": [
        {
            "caption": "Figure 3.6: System Audit and UEFI Image Deployment at Circulation Counter Workstations",
            "image_path": str(ASSETS_DIR / "system-backup-counter-audit.jpg"),
            "width_inches": 5.5
        }
    ],
    "3.4.1": [
        {
            "caption": "Figure 3.7: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk",
            "image_path": str(ASSETS_DIR / "koha-self-checkout-kiosk.jpg"),
            "width_inches": 5.5
        }
    ],
    "3.5.1": [
        {
            "caption": "Figure 3.8: Branch Network Deployment and Facility Assessment at PPAPP @ Rumah Buku Seberang Jaya",
            "image_path": str(ASSETS_DIR / "branch-deployment-rumah-buku.jpg"),
            "width_inches": 5.5
        }
    ],
    "3.6": [
        {
            "caption": "Figure 3.9: PPAPP Community Outreach and Reading Carnival Booth at SK Macang Bubok",
            "image_path": str(ASSETS_DIR / "school-outreach-sk-macang-bubok.jpg"),
            "width_inches": 5.5
        }
    ],
    "3.7.1": [
        {
            "caption": "Figure 3.10: Reference Information Showcase: Microfilm Services and Special Collections Advisory",
            "image_path": str(ASSETS_DIR / "reference-services-showcase.jpg"),
            "width_inches": 5.5
        }
    ],
    "3.8": [
        {
            "caption": "Figure 3.11: Official PPAPP Merdeka Day Exhibition Pavilion and Community Engagement Counter",
            "image_path": str(ASSETS_DIR / "merdeka-outreach-exhibition.jpg"),
            "width_inches": 5.5
        }
    ],
    "3.9.1": [
        {
            "caption": "Figure 3.12: Interactive 360-Degree Panoramic Mapping and Tripod Staging Session at PPAPP Branch",
            "image_path": str(ASSETS_DIR / "virtual-tour-360-mapping-session.jpg"),
            "width_inches": 5.5
        }
    ],
    "3.9.2": [
        {
            "caption": "Figure 3.13: Promotional Virtual Tour Access Card and Interactive QR Code Portal",
            "image_path": str(ASSETS_DIR / "ppapp_virtual_tour_card.png"),
            "width_inches": 5.0
        }
    ]
}

injected_count = 0
for section in payload["sections"]:
    sec_num = section.get("number")
    if sec_num in figures_to_inject:
        section["figures"] = figures_to_inject[sec_num]
        injected_count += len(figures_to_inject[sec_num])
        print(f"Injected {len(figures_to_inject[sec_num])} figure(s) into Section {sec_num} ({section.get('title')})")

with open(PAYLOAD_PATH, "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2, ensure_ascii=False)

print(f"\nSuccessfully injected {injected_count} figures into {PAYLOAD_PATH.name}.")
