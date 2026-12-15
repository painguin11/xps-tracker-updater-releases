"""Date completeness must fail closed before any workbook access."""
import ast
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

source = Path(__file__).resolve().parents[1] / "app" / "reno_scan_updater.py"
tree = ast.parse(source.read_text(encoding="utf-8-sig"))
ns = {"datetime": datetime}
helpers = [node for node in tree.body if isinstance(node, ast.FunctionDef)
           and node.name in ("_future_date", "_undated_update_rows")]
assert len(helpers) == 2
exec(compile(ast.Module(body=helpers, type_ignores=[]), str(source), "exec"), ns)
check = ns["_undated_update_rows"]
today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
yesterday = today - timedelta(days=1)
tomorrow = today + timedelta(days=1)

# All activity types and tickets must have a date. Overnight dates remain valid.
records = [{"kind": kind, "date": date} for kind, date in
           (("Pipe", yesterday), ("Cleaning", today), ("Manhole", today))]
assert check(records, [{"date": today}]) == []
for bad in (None, "", "12/15/2026", tomorrow):
    for index in range(len(records)):
        rows = [dict(row) for row in records]
        rows[index]["date"] = bad
        assert len(check(rows, [{"date": today}])) == 1
    assert len(check(records, [{"date": bad}])) == 1
assert len(check(records, [{}])) == 1
assert len(check(records, [{"date": today, "_future_date_rejected": True}])) == 1
assert len(check([{"date": None, "skip_update": True}], [])) == 1

app = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == "App")
methods = {node.name: node for node in app.body if isinstance(node, ast.FunctionDef)}
guard = methods["_require_all_update_dates"]
update = methods["update_master"]
errors = []
statuses = []
ns["messagebox"] = SimpleNamespace(showerror=lambda *args: errors.append(args))
exec(compile(ast.Module(body=[guard], type_ignores=[]), str(source), "exec"), ns)
fake = SimpleNamespace(records=records, trouble_tickets=[{}],
                       status=SimpleNamespace(set=statuses.append))
assert ns["_require_all_update_dates"](fake) is False
assert errors and "Trouble Ticket row 1" in errors[-1][1]
assert "No spreadsheet changes" in errors[-1][1]
fake.trouble_tickets = [{"date": today}]
assert ns["_require_all_update_dates"](fake) is True

# Both gates must return before backup creation and Excel dispatch, including
# a second check after any update-time review or confirmation dialogs.
calls = [node.lineno for node in ast.walk(update) if isinstance(node, ast.Call)
         and isinstance(node.func, ast.Attribute)
         and node.func.attr == "_require_all_update_dates"]
assert len(calls) == 2
backup = next(node.lineno for node in ast.walk(update) if isinstance(node, ast.Call)
              and isinstance(node.func, ast.Attribute) and node.func.attr == "copy2")
excel = next(node.lineno for node in ast.walk(update) if isinstance(node, ast.Call)
             and isinstance(node.func, ast.Attribute) and node.func.attr == "DispatchEx")
assert max(calls) < min(backup, excel)
assert sum(1 for stmt in update.body if isinstance(stmt, ast.If)
           and isinstance(stmt.test, ast.UnaryOp)
           and isinstance(stmt.test.operand, ast.Call)
           and isinstance(stmt.test.operand.func, ast.Attribute)
           and stmt.test.operand.func.attr == "_require_all_update_dates"
           and any(isinstance(node, ast.Return) for node in stmt.body)) == 2
print("Required row date regression passed.")
