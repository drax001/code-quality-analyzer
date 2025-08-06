import os
import shutil
from flask import Flask, render_template, request
from config import Config
from analysis.complexity import analyze_complexity
from analysis.linting import analyze_linting
from analysis.utils import clone_repo
from analysis.plotting import generate_complexity_chart   # ← add this import

app = Flask(__name__)
app.config.from_object(Config)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        repo_url = request.form.get("repo_url")
        repo_path = clone_repo(repo_url, app.config["TEMP_CLONE_DIR"])
        if not repo_path:
            return render_template("index.html", error="Failed to clone repository. Check the URL and your internet connection.")

        complexity_data = analyze_complexity(repo_path)
        linting_data = analyze_linting(repo_path)

        # 🔍 Create chart image under static/plots and get relative filename
        chart_filename = None
        if isinstance(complexity_data, dict) and "files" in complexity_data:
            static_dir = os.path.join(os.path.dirname(__file__), "static")
            chart_filename = generate_complexity_chart(complexity_data, static_dir)

        # Clean up cloned repo
        shutil.rmtree(repo_path, ignore_errors=True)

        return render_template(
            "results.html",
            complexity=complexity_data,
            linting=linting_data,
            repo_url=repo_url,
            chart_filename=chart_filename,   # ← pass to template
        )

    return render_template("index.html")

if __name__ == "__main__":
    os.makedirs(Config.TEMP_CLONE_DIR, exist_ok=True)
    app.run(debug=True)
