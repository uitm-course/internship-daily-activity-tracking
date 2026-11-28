import importlib.util

spec = importlib.util.spec_from_file_location("humanize", "scripts/logbook/humanize_all_logbooks.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

for i in range(16, len(mod.DAYS_DATA)):
    d = mod.DAYS_DATA[i]
    day_num = d.get('day_num')
    date_str = d.get('date_str')
    dept = d.get('department')
    sup = d.get('supervisors')
    tools = d.get('systems_tools')
    act = d.get('activities')
    print(f"=== DAY {day_num} ({date_str}) ===")
    print(f"  Department: {dept}")
    print(f"  Supervisors: {sup}")
    print(f"  Tools: {tools}")
    print(f"  Activities count: {len(act)}")
    for a in act:
        print(f"    - {a}")
    print()
