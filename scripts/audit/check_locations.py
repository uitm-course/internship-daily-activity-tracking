import importlib.util

spec = importlib.util.spec_from_file_location("humanize", "scripts/logbook/humanize_all_logbooks.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

for i in range(16, len(mod.DAYS_DATA)):
    d = mod.DAYS_DATA[i]
    print(f"Day {d['day_num']}: location = {d.get('location')}")
