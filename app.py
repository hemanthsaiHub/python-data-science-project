# ============================================================
#  DATA SCIENCE DASHBOARD — Basic Python Project
#  Libraries used: pandas, numpy, seaborn, matplotlib, flask
# ============================================================

import os
import io
import base64
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")          # Non-interactive backend (needed on servers)
import matplotlib.pyplot as plt
import seaborn as sns
from flask import Flask, render_template, jsonify

app = Flask(__name__)

# ─────────────────────────────────────────
#  1. CREATE A SAMPLE DATASET WITH PANDAS + NUMPY
# ─────────────────────────────────────────
def make_dataset():
    """
    Build a small fake 'student scores' dataset.
    numpy  → generate random numbers
    pandas → store them in a DataFrame (like an Excel table)
    """
    np.random.seed(42)               # So results are the same every run
    n = 100                          # 100 students

    df = pd.DataFrame({
        "student_id": range(1, n + 1),
        "math":       np.random.randint(40, 100, n),
        "science":    np.random.randint(35, 100, n),
        "english":    np.random.randint(30, 100, n),
        "grade":      np.random.choice(["A", "B", "C", "D"], n,
                                       p=[0.25, 0.35, 0.25, 0.15]),
    })

    # pandas: add a new column = average of three subjects
    df["average"] = df[["math", "science", "english"]].mean(axis=1).round(2)
    return df


df = make_dataset()   # Create dataset once when the app starts


# ─────────────────────────────────────────
#  HELPER — turn a matplotlib figure into a base64 image string
#  (so we can embed charts directly in HTML)
# ─────────────────────────────────────────
def fig_to_base64(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight",
                facecolor="white", dpi=120)
    buf.seek(0)
    img_b64 = base64.b64encode(buf.read()).decode("utf-8")
    plt.close(fig)
    return img_b64


# ─────────────────────────────────────────
#  2. CHART A — Histogram (score distribution)
#  matplotlib + seaborn
# ─────────────────────────────────────────
def chart_histogram():
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.histplot(df["average"], bins=15, kde=True,
                 color="#4f86c6", ax=ax)
    ax.set_title("Distribution of Average Scores", fontsize=14, pad=12)
    ax.set_xlabel("Average Score")
    ax.set_ylabel("Number of Students")
    return fig_to_base64(fig)


# ─────────────────────────────────────────
#  3. CHART B — Bar chart (mean score per grade)
# ─────────────────────────────────────────
def chart_bar():
    # pandas groupby → group rows by grade, then compute mean
    grade_means = (df.groupby("grade")[["math", "science", "english"]]
                     .mean()
                     .reset_index())

    fig, ax = plt.subplots(figsize=(7, 4))
    x = np.arange(len(grade_means))   # numpy: positions for each bar group
    width = 0.25

    ax.bar(x - width, grade_means["math"],    width, label="Math",    color="#4f86c6")
    ax.bar(x,          grade_means["science"], width, label="Science", color="#e07b39")
    ax.bar(x + width, grade_means["english"], width, label="English", color="#5cb85c")

    ax.set_xticks(x)
    ax.set_xticklabels(grade_means["grade"])
    ax.set_title("Average Score per Grade (by Subject)", fontsize=14, pad=12)
    ax.set_ylabel("Score")
    ax.legend()
    return fig_to_base64(fig)


# ─────────────────────────────────────────
#  4. CHART C — Scatter plot (math vs science)
# ─────────────────────────────────────────
def chart_scatter():
    fig, ax = plt.subplots(figsize=(7, 4))
    grade_colors = {"A": "#4f86c6", "B": "#5cb85c", "C": "#e07b39", "D": "#d9534f"}
    for grade, grp in df.groupby("grade"):
        ax.scatter(grp["math"], grp["science"],
                   label=f"Grade {grade}",
                   color=grade_colors[grade], alpha=0.7, s=50)
    ax.set_title("Math vs Science Scores", fontsize=14, pad=12)
    ax.set_xlabel("Math Score")
    ax.set_ylabel("Science Score")
    ax.legend(title="Grade")
    return fig_to_base64(fig)


# ─────────────────────────────────────────
#  5. CHART D — Heatmap (correlation matrix)
#  seaborn heatmap — shows how subjects relate to each other
# ─────────────────────────────────────────
def chart_heatmap():
    # pandas corr() → correlation between numeric columns
    corr = df[["math", "science", "english", "average"]].corr()

    fig, ax = plt.subplots(figsize=(6, 4))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="Blues",
                linewidths=0.5, ax=ax)
    ax.set_title("Correlation Heatmap", fontsize=14, pad=12)
    return fig_to_base64(fig)


# ─────────────────────────────────────────
#  6. CHART E — Box plot (score spread per grade)
# ─────────────────────────────────────────
def chart_boxplot():
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.boxplot(data=df, x="grade", y="average",
                order=["A", "B", "C", "D"],
                palette="Blues", ax=ax)
    ax.set_title("Score Spread by Grade", fontsize=14, pad=12)
    ax.set_xlabel("Grade")
    ax.set_ylabel("Average Score")
    return fig_to_base64(fig)


# ─────────────────────────────────────────
#  ROUTES
# ─────────────────────────────────────────
@app.route("/")
def index():
    """Main page — shows all charts and a summary table."""
    # pandas describe() → quick statistics (min, max, mean, std, etc.)
    stats = df[["math", "science", "english", "average"]].describe().round(2)
    stats_html = stats.to_html(classes="stats-table", border=0)

    charts = {
        "histogram": chart_histogram(),
        "bar":       chart_bar(),
        "scatter":   chart_scatter(),
        "heatmap":   chart_heatmap(),
        "boxplot":   chart_boxplot(),
    }
    return render_template("index.html",
                           stats_html=stats_html,
                           charts=charts,
                           total=len(df))


@app.route("/api/data")
def api_data():
    """JSON endpoint — returns first 10 rows of the dataset."""
    # pandas to_dict() → converts DataFrame to list of dicts (JSON-friendly)
    return jsonify(df.head(10).to_dict(orient="records"))


@app.route("/api/summary")
def api_summary():
    """JSON endpoint — returns grade distribution counts."""
    grade_counts = df["grade"].value_counts().to_dict()
    numpy_example = {
        "mean_avg":   float(np.mean(df["average"])),
        "std_avg":    float(np.std(df["average"])),
        "min_avg":    float(np.min(df["average"])),
        "max_avg":    float(np.max(df["average"])),
    }
    return jsonify({"grade_counts": grade_counts,
                    "numpy_stats": numpy_example})


# ─────────────────────────────────────────
#  START THE SERVER
# ─────────────────────────────────────────
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))   # Render sets PORT automatically
    app.run(host="0.0.0.0", port=port, debug=False)
