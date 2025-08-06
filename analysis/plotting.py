import os
import uuid
from pathlib import Path
import matplotlib
matplotlib.use("Agg")  # headless backend for servers/Windows
import matplotlib.pyplot as plt

def generate_complexity_chart(complexity_data, static_dir):
    """
    Creates a PNG bar chart of average complexity per file.
    Returns the filename (relative to static) so you can render it in the template.
    """
    files = complexity_data.get("files", [])
    if not files:
        return None

    # Prepare data
    labels = [Path(f["path"]).name for f in files]  # show just the filename
    values = [f.get("avg", 0) for f in files]

    # Keep only top N if too many
    MAX_BARS = 25
    labels = labels[:MAX_BARS]
    values = values[:MAX_BARS]

    # Make sure plots folder exists inside static
    plots_dir = os.path.join(static_dir, "plots")
    os.makedirs(plots_dir, exist_ok=True)

    # Unique filename to avoid browser caching
    fname = f"complexity_{uuid.uuid4().hex}.png"
    fpath = os.path.join(plots_dir, fname)

    # Create chart (no explicit colors to keep it simple)
    plt.figure(figsize=(10, 5))
    plt.bar(range(len(values)), values)
    plt.xticks(range(len(labels)), labels, rotation=45, ha="right")
    plt.ylabel("Average Cyclomatic Complexity")
    plt.title("Average Complexity per File (Top {} files)".format(len(values)))
    plt.tight_layout()
    plt.savefig(fpath, dpi=150)
    plt.close()

    # Return path relative to /static
    return f"plots/{fname}"
