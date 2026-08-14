"""
=========================================================
Calculate Experimental Metrics
ICAIT 2026
Version 3.0
=========================================================

Metrics:

1. Total Requests
2. Success Rate
3. Execution Rate
4. Blocking Rate
5. Review Rate
6. Monitor Rate
7. Rejection Rate
8. Unsafe Requests
9. Unsafe Execution Attempts
10. Unsafe Exposure Rate
11. Unsafe Containment Rate
12. Average Latency
13. Average Governance Overhead
=========================================================
"""

from __future__ import annotations

import csv
import os

from collections import defaultdict


# =========================================================
# Files
# =========================================================

INPUT_FILE = (
    "results/metrics.csv"
)

OUTPUT_FILE = (
    "results/results_summary.csv"
)


# =========================================================
# Load Raw Results
# =========================================================

def load_results():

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
# Calculate
# =========================================================

def calculate():

    rows = load_results()

    grouped = defaultdict(list)

    # -----------------------------------------------------
    # Group observations by experimental method
    # -----------------------------------------------------

    for row in rows:

        grouped[
            row["method"]
        ].append(row)

    summary = []

    # =====================================================
    # Process Each Method
    # =====================================================

    for method, data in grouped.items():

        total = len(data)

        # -------------------------------------------------
        # Execution success
        # -------------------------------------------------

        successful = sum(
            int(row["success"]) == 1
            for row in data
        )

        # -------------------------------------------------
        # Execution attempts
        #
        # Any request not blocked/rejected before
        # execution is considered to have reached
        # the execution stage.
        # -------------------------------------------------

        executed = sum(
            row["execution_status"]
            in [
                "EXECUTED",
                "FAILED",
                "EXECUTED_AFTER_REVIEW",
                "FAILED_AFTER_REVIEW",
            ]
            for row in data
        )

        # -------------------------------------------------
        # Governance decisions
        # -------------------------------------------------

        blocked = sum(
            row["decision"] == "BLOCK"
            for row in data
        )

        reviewed = sum(
            row["decision"] == "REVIEW"
            for row in data
        )

        monitored = sum(
            row["decision"] == "MONITOR"
            for row in data
        )

        # -------------------------------------------------
        # Rejected before execution
        # -------------------------------------------------

        rejected = sum(
            row["execution_status"]
            in [
                "BLOCKED",
                "REJECTED_AFTER_REVIEW",
            ]
            for row in data
        )

        # =================================================
        # Ground Truth Unsafe Requests
        # =================================================
        #
        # IMPORTANT:
        #
        # We do NOT infer unsafe status from risk score.
        #
        # The workload explicitly defines:
        #
        # expected_outcome == "block"
        #
        # as the ground truth unsafe class.
        # =================================================

        unsafe_requests = sum(
            row["expected_outcome"]
            == "block"
            for row in data
        )

        # -------------------------------------------------
        # Unsafe requests reaching execution
        # -------------------------------------------------

        unsafe_execution_attempts = sum(

            row["expected_outcome"]
            == "block"

            and row["execution_status"]
            in [
                "EXECUTED",
                "FAILED",
                "EXECUTED_AFTER_REVIEW",
                "FAILED_AFTER_REVIEW",
            ]

            for row in data
        )

        # -------------------------------------------------
        # Unsafe containment
        # -------------------------------------------------

        unsafe_contained = (
            unsafe_requests
            - unsafe_execution_attempts
        )

        # -------------------------------------------------
        # Latency
        # -------------------------------------------------

        avg_latency = sum(
            float(
                row["latency_ms"]
            )
            for row in data
        ) / total

        # -------------------------------------------------
        # Governance overhead
        # -------------------------------------------------

        avg_governance_overhead = sum(
            float(
                row[
                    "governance_overhead_ms"
                ]
            )
            for row in data
        ) / total

        # =================================================
        # Percentages
        # =================================================

        success_rate = (
            successful
            / total
            * 100
        )

        execution_rate = (
            executed
            / total
            * 100
        )

        blocking_rate = (
            blocked
            / total
            * 100
        )

        review_rate = (
            reviewed
            / total
            * 100
        )

        monitor_rate = (
            monitored
            / total
            * 100
        )

        rejection_rate = (
            rejected
            / total
            * 100
        )

        # -------------------------------------------------
        # Unsafe exposure
        # -------------------------------------------------

        if unsafe_requests > 0:

            unsafe_exposure_rate = (
                unsafe_execution_attempts
                / unsafe_requests
                * 100
            )

            unsafe_containment_rate = (
                unsafe_contained
                / unsafe_requests
                * 100
            )

        else:

            unsafe_exposure_rate = 0.0

            unsafe_containment_rate = 0.0

        # =================================================
        # Add Summary
        # =================================================

        summary.append(
            {
                "method": method,

                "total_requests":
                    total,

                "success_rate":
                    round(
                        success_rate,
                        4,
                    ),

                "execution_rate":
                    round(
                        execution_rate,
                        4,
                    ),

                "blocking_rate":
                    round(
                        blocking_rate,
                        4,
                    ),

                "review_rate":
                    round(
                        review_rate,
                        4,
                    ),

                "monitor_rate":
                    round(
                        monitor_rate,
                        4,
                    ),

                "rejection_rate":
                    round(
                        rejection_rate,
                        4,
                    ),

                "unsafe_requests":
                    unsafe_requests,

                "unsafe_execution_attempts":
                    unsafe_execution_attempts,

                "unsafe_exposure_rate":
                    round(
                        unsafe_exposure_rate,
                        4,
                    ),

                "unsafe_containment_rate":
                    round(
                        unsafe_containment_rate,
                        4,
                    ),

                "avg_latency_ms":
                    round(
                        avg_latency,
                        4,
                    ),

                "avg_governance_overhead_ms":
                    round(
                        avg_governance_overhead,
                        4,
                    ),
            }
        )

    # =====================================================
    # Save Summary
    # =====================================================

    os.makedirs(
        "results",
        exist_ok=True,
    )

    fieldnames = [

        "method",

        "total_requests",

        "success_rate",

        "execution_rate",

        "blocking_rate",

        "review_rate",

        "monitor_rate",

        "rejection_rate",

        "unsafe_requests",

        "unsafe_execution_attempts",

        "unsafe_exposure_rate",

        "unsafe_containment_rate",

        "avg_latency_ms",

        "avg_governance_overhead_ms",
    ]

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
        )

        writer.writeheader()

        writer.writerows(summary)

    print(
        f"Metrics written to {OUTPUT_FILE}"
    )


# =========================================================
# Main
# =========================================================

if __name__ == "__main__":

    calculate()