import subprocess
import json
from collections import defaultdict
from pathlib import Path

def analyze_complexity(repo_path):
    """
    Runs radon cyclomatic complexity (-j JSON) and returns:
    {
      "files": [
         {"path": "pkg/module.py", "functions": [{"name": "foo", "complexity": 7, "rank": "B"}], "avg": 5.5}
      ],
      "summary": {"files": 3, "functions": 12, "avg_complexity": 4.2}
    }
    """
    try:
        result = subprocess.run(
            ["radon", "cc", repo_path, "-s", "-j"],  # -s: show blocks, -j: JSON
            capture_output=True, text=True, check=True
        )
        data = json.loads(result.stdout or "{}")

        files = []
        total_complexity = 0
        total_functions = 0

        for file_path, entries in data.items():
            functions = []
            for e in entries:
                functions.append({
                    "name": f"{e.get('classname','')}{'.' if e.get('classname') else ''}{e.get('name','')}",
                    "complexity": e.get("complexity"),
                    "rank": e.get("rank")
                })
            if functions:
                avg = sum(f["complexity"] for f in functions) / len(functions)
            else:
                avg = 0
            files.append({
                "path": str(Path(file_path).as_posix()),
                "functions": functions,
                "avg": round(avg, 2)
            })
            total_complexity += sum(f["complexity"] for f in functions)
            total_functions += len(functions)

        summary = {
            "files": len(files),
            "functions": total_functions,
            "avg_complexity": round(total_complexity / total_functions, 2) if total_functions else 0
        }

        # Sort by avg complexity desc
        files.sort(key=lambda x: x["avg"], reverse=True)

        return {"files": files, "summary": summary}
    except Exception as e:
        return {"error": f"Error running complexity analysis: {e}"}
