"""Create a portfolio-ready PNG preview from the actual churn model run."""
from pathlib import Path
import json
import matplotlib.pyplot as plt
import numpy as np
from train import main as train_main

ROOT = Path(__file__).parent
OUT = ROOT / "docs" / "screenshots" / "customer-churn-model-comparison.png"

def main():
    train_main()
    data = json.loads((ROOT / "results" / "model-results.json").read_text(encoding="utf-8"))
    models = data["models"]
    names = [m["model"] for m in models]
    f1 = [m["f1"] for m in models]
    auc = [m["roc_auc"] for m in models]
    best = max(models, key=lambda m: m["f1"])
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
    fig = plt.figure(figsize=(6.95, 4.9), dpi=144, facecolor="#f3f6fb")
    fig.text(.055, .94, "HIMANSHU SHARMA  /  PROJECT PORTFOLIO", fontsize=7, weight="bold", color="#52657d")
    fig.text(.055, .885, "Customer Churn Prediction", fontsize=20, weight="bold", color="#172b4d")
    fig.text(.055, .845, "Three-model comparison · stratified holdout · imbalance-aware metrics", fontsize=8, color="#60738d")
    churn_rate = data["dataset"]["churn_rate"]
    cards = [("CUSTOMERS", f"{data['dataset']['samples']:,}"), ("CHURN RATE", f"{churn_rate:.1%}"), ("MODELS", "3"), ("HIGHEST F1", f"{best['f1']:.3f}")]
    for i, (label, value) in enumerate(cards):
        x = .055 + i * .23
        fig.text(x, .765, label, fontsize=6.5, weight="bold", color="#73839a")
        fig.text(x, .715, value, fontsize=15, weight="bold", color="#19385f")
    ax1 = fig.add_axes([.10, .25, .38, .36], facecolor="white")
    x = np.arange(len(names)); width = .34
    ax1.bar(x-width/2, f1, width, label="F1", color="#397bc4")
    ax1.bar(x+width/2, auc, width, label="ROC-AUC", color="#8db4df")
    ax1.set_xticks(x); ax1.set_xticklabels(["Logistic\nRegression","Random\nForest","Gradient\nBoosting"], fontsize=6)
    ax1.set_ylim(0, 1); ax1.set_title("Model metric comparison", loc="left", fontsize=9, weight="bold", color="#203653", pad=10)
    ax1.legend(frameon=False, fontsize=6); ax1.grid(axis="y", alpha=.16); ax1.spines[["top","right","left"]].set_visible(False)
    ax2 = fig.add_axes([.57, .25, .36, .36], facecolor="white")
    ax2.axis("off")
    table = [["Model","Accuracy","Precision","Recall","F1","ROC-AUC"]]
    for m in models:
        table.append([m["model"].replace(" ","\n",1), f'{m["accuracy"]:.3f}', f'{m["precision"]:.3f}', f'{m["recall"]:.3f}', f'{m["f1"]:.3f}', f'{m["roc_auc"]:.3f}'])
    t = ax2.table(cellText=table[1:], colLabels=table[0], loc="center", cellLoc="center")
    t.auto_set_font_size(False); t.set_fontsize(6.1); t.scale(1.0, 2.0)
    for (r,c), cell in t.get_celld().items():
        cell.set_edgecolor("#e3eaf2")
        if r == 0:
            cell.set_facecolor("#e8f0fa"); cell.set_text_props(weight="bold", color="#25476e")
        else:
            cell.set_facecolor("#ffffff")
    fig.text(.055, .14, f"Interpretation: best F1 is {best['f1']:.3f} ({best['model']}). Default-threshold recall is low; threshold tuning is a key next step.", fontsize=6.8, color="#344b67")
    fig.text(.055, .075, "Synthetic customer data only · Model metrics are illustrative, not production performance.", fontsize=6.5, color="#7a8798")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=144, facecolor=fig.get_facecolor(), bbox_inches="tight", pad_inches=.18)
    plt.close(fig)
    print(f"Created {OUT}")

if __name__ == "__main__":
    main()
