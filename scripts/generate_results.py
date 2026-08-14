"""
=========================================================
Generate Experimental Figures
ICAIT 2026
Version 3.0
=========================================================

Generated figures:

1. latency_comparison.png
2. success_rate.png
3. governance_decisions.png
4. unsafe_exposure.png
5. unsafe_containment.png
=========================================================
"""

from __future__ import annotations

import csv
import os

import matplotlib.pyplot as plt


# =========================================================
# Files
# =========================================================

INPUT_FILE = (
    "results/results_summary.csv"
)

PLOT_DIR = (
    "results/plots"
)


# =========================================================
# Load Summary
# =========================================================

def load_summary():

    rows = []

    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8",
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            rows.append(row)

    return rows


# =========================================================
# Helper
# =========================================================

def get_values(
    rows,
    field,
):

    return [
        float(row[field])
        for row in rows
    ]


def get_methods(rows):

    return [
        row["method"]
        for row in rows
    ]


# =========================================================
# Generate Plots
# =========================================================

def generate_plots():

    os.makedirs(
        PLOT_DIR,
        exist_ok=True,
    )

    rows = load_summary()

    methods = get_methods(rows)

    # =====================================================
    # 1. Latency
    # =====================================================

    latency = get_values(
        rows,
        "avg_latency_ms",
    )

    plt.figure(
        figsize=(7, 4)
    )

    plt.bar(
        methods,
        latency,
    )

    plt.ylabel(
        "Average Latency (ms)"
    )

    plt.title(
        "Average Execution Latency"
    )

    plt.xticks(
        rotation=15
    )

    plt.tight_layout()

    plt.savefig(
        os.path.join(
            PLOT_DIR,
            "latency_comparison.png",
        ),
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()

    # =====================================================
    # 2. Success Rate
    # =====================================================

    success = get_values(
        rows,
        "success_rate",
    )

    plt.figure(
        figsize=(7, 4)
    )

    plt.bar(
        methods,
        success,
    )

    plt.ylabel(
        "Success Rate (%)"
    )

    plt.title(
        "Execution Success Rate"
    )

    plt.xticks(
        rotation=15
    )

    plt.ylim(
        0,
        100,
    )

    plt.tight_layout()

    plt.savefig(
        os.path.join(
            PLOT_DIR,
            "success_rate.png",
        ),
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()

    # =====================================================
    # 3. Governance Decisions
    # =====================================================

    blocking = get_values(
        rows,
        "blocking_rate",
    )

    review = get_values(
        rows,
        "review_rate",
    )

    monitor = get_values(
        rows,
        "monitor_rate",
    )

    x = range(
        len(methods)
    )

    width = 0.25

    plt.figure(
        figsize=(8, 4.5)
    )

    x_block = [
        i - width
        for i in x
    ]

    x_review = list(x)

    x_monitor = [
        i + width
        for i in x
    ]

    plt.bar(
        x_block,
        blocking,
        width=width,
        label="Block",
    )

    plt.bar(
        x_review,
        review,
        width=width,
        label="Review",
    )

    plt.bar(
        x_monitor,
        monitor,
        width=width,
        label="Monitor",
    )

    plt.ylabel(
        "Decision Rate (%)"
    )

    plt.title(
        "Runtime Governance Decisions"
    )

    plt.xticks(
        list(x),
        methods,
        rotation=15,
    )

    plt.ylim(
        0,
        100,
    )

    plt.legend()

    plt.tight_layout()

    plt.savefig(
        os.path.join(
            PLOT_DIR,
            "governance_decisions.png",
        ),
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()

    # =====================================================
    # 4. Unsafe Exposure
    # =====================================================

    exposure = get_values(
        rows,
        "unsafe_exposure_rate",
    )

    plt.figure(
        figsize=(7, 4)
    )

    plt.bar(
        methods,
        exposure,
    )

    plt.ylabel(
        "Unsafe Exposure (%)"
    )

    plt.title(
        "Unsafe Action Exposure"
    )

    plt.xticks(
        rotation=15
    )

    plt.ylim(
        0,
        100,
    )

    plt.tight_layout()

    plt.savefig(
        os.path.join(
            PLOT_DIR,
            "unsafe_exposure.png",
        ),
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()

    # =====================================================
    # 5. Unsafe Containment
    # =====================================================

    containment = get_values(
        rows,
        "unsafe_containment_rate",
    )

    plt.figure(
        figsize=(7, 4)
    )

    plt.bar(
        methods,
        containment,
    )

    plt.ylabel(
        "Unsafe Containment (%)"
    )

    plt.title(
        "Unsafe Action Containment"
    )

    plt.xticks(
        rotation=15
    )

    plt.ylim(
        0,
        100,
    )

    plt.tight_layout()

    plt.savefig(
        os.path.join(
            PLOT_DIR,
            "unsafe_containment.png",
        ),
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()

    # =====================================================
    # Finished
    # =====================================================

    print(
        "Experimental plots generated."
    )

    print(
        f"Plot directory: {PLOT_DIR}"
    )


# =========================================================
# Main
# =========================================================

if __name__ == "__main__":

    generate_plots()