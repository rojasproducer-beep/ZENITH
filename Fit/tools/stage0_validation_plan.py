#!/usr/bin/env python
"""
Stage 0 V26 validation plan printer.

Purpose:
- Provide an ordered execution plan for parallel team tracks.
- Print required output file paths so evidence lands in one place.

This script does not execute validation and does not produce pass/fail results.
"""

from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
FIT_DIR = REPO_ROOT / "Fit"
EVIDENCE_DIR = FIT_DIR / "evidence"

RIG_CHECKLIST = EVIDENCE_DIR / "RIG-CHECKLIST-V26.md"
UE5_CHECKLIST = EVIDENCE_DIR / "UE5-IMPORT-CHECKLIST-V26.md"
PROGRESS_REPORT = EVIDENCE_DIR / "PROGRESS-REPORT.md"

RIG_OUTPUT = EVIDENCE_DIR / "validation-rig-v26"
UE5_OUTPUT = EVIDENCE_DIR / "validation-ue5-v26"


def main() -> None:
    steps = [
        "1) Read baseline docs: PROGRESS-REPORT + both V26 checklists.",
        "2) Launch Rig Track lead: capture seat/canopy/steering/wheel/suspension/arm evidence.",
        "3) Launch UE5 Track lead: import V26 GLB into D:/UE_5.9 and run import checklist.",
        "4) Consolidate observations only (no approvals) into each track notes file.",
        "5) Update PROGRESS-REPORT section 'Parallel validation tracks' with real run status.",
        "6) Escalate blockers; do not mark Stage 0 approved from planning artifacts.",
    ]

    outputs = [
        ("Rig checklist", RIG_CHECKLIST),
        ("UE5 checklist", UE5_CHECKLIST),
        ("Progress report", PROGRESS_REPORT),
        ("Rig evidence root", RIG_OUTPUT),
        ("UE5 evidence root", UE5_OUTPUT),
        ("Rig notes file", RIG_OUTPUT / "RIG-OBSERVATIONS-V26.md"),
        ("UE5 notes file", UE5_OUTPUT / "UE5-OBSERVATIONS-V26.md"),
    ]

    print("=== Stage 0 V26 parallel validation plan ===")
    print()
    print("Execution order:")
    for line in steps:
        print(f"  {line}")

    print()
    print("Required outputs:")
    for label, path in outputs:
        print(f"  - {label}: {path}")


if __name__ == "__main__":
    main()
