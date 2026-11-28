from pathlib import Path

builder_path = Path('scripts/build_and_audit_senior_report.py')
text = builder_path.read_text(encoding='utf-8')

old_s = '"in the evening when helping at weekend counters, recording my daily logbook and observing how each division is operating.'
new_s = '"in the evening when helping at weekend counters, completing a full nine-hour working shift including a one-hour break whilst recording my daily logbook and observing how each division is operating.'

text = text.replace('and from 9.30 in the morning until 6.00 ', 'and from 9.00 in the morning until 6.00 ')
text = text.replace(old_s, new_s)

builder_path.write_text(text, encoding='utf-8')
print("Successfully patched Section 3.1 working hours in scripts/build_and_audit_senior_report.py!")
