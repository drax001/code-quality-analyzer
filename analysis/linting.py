import subprocess
import json
from pathlib import Path
from collections import defaultdict

def analyze_linting(repo_path):
    """
    Runs pylint in JSON format and returns:
    {
      "issues": [ { "type": "warning", "symbol": "unused-import", "path": "a/b.py", "line": 12, "message": "..." }, ... ],
      "counts": { "convention": 3, "refactor": 1, "warning": 5, "error": 0, "fatal": 0 },
      "by_file": { "a/b.py": 3, "c.py": 1 }
    }
    """
    try:
        result = subprocess.run(
            ["pylint", repo_path, "--disable=R,C", "-f", "json"],  # disable refactor/convention to reduce noise initially
            capture_output=True, text=True
        )
        # Pylint returns non-zero exit codes even when just finding issues; don't check=True
        data = json.loads(result.stdout or "[]")

        issues = []
        counts = {"convention": 0, "refactor": 0, "warning": 0, "error": 0, "fatal": 0}
        by_file = defaultdict(int)

        for item in data:
            path = str(Path(item.get("path","")).as_posix())
            typ = item.get("type", "warning")
            issues.append({
                "type": typ,
                "symbol": item.get("symbol"),
                "path": path,
                "line": item.get("line"),
                "message": item.get("message")
            })
            if typ in counts:
                counts[typ] += 1
            else:
                counts["warning"] += 1
            by_file[path] += 1

        return {
            "issues": issues,
            "counts": counts,
            "by_file": dict(sorted(by_file.items(), key=lambda x: x[1], reverse=True))
        }
    except Exception as e:
        return {"error": f"Error running linting: {e}", "issues": [], "counts": {}, "by_file": {}}
