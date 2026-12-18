#!/usr/bin/env python3
"""Python runner and input validator for pro-promotion-brag-doc-packet."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "481",
  "slug": "pro-promotion-brag-doc-packet",
  "title": "Maintaining a Continuous Brag Document for Promotions and Raises",
  "description": "Establishes a lightweight continuous brag document system and converts raw weekly accomplishments into a persuasive, evidence-backed promotion or compensation review packet.",
  "category": "Career, Productivity & Creator",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Raw Work History / Notes",
      "detail": "List of shipped projects, incident responses, mentorship, docs, and feedback from the review period."
    },
    {
      "field": "Current & Target Level Rubric",
      "detail": "Company career ladder expectations (or standard industry equivalents) for current vs. next level."
    },
    {
      "field": "Review Cycle Timeline",
      "detail": "Upcoming calibration/review date and required packet format or length limits."
    },
    {
      "field": "Peer & Stakeholder Feedback",
      "detail": "Saved Slack/email praise, 360 feedback snippets, or cross-functional partner quotes."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Set Up the Continuous Brag Doc Structure",
      "actions": [
        "Create a structured living document with sections: Major Projects, Cross-Team Impact, Mentorship/Hiring, Operational Excellence, and Kudos/Links.",
        "Schedule a recurring 15-minute Friday bi-weekly calendar block to log 3-5 bulleted wins with links."
      ]
    },
    {
      "stepTitle": "Map Accomplishments to Next-Level Competencies",
      "actions": [
        "Tag each logged achievement against target-level rubric pillars (e.g., Technical Depth, Ambiguity, Leadership, Execution).",
        "Identify weak rubric pillars early so new stretch projects can be requested before calibration."
      ]
    },
    {
      "stepTitle": "Synthesize the Promotion / Review Packet",
      "actions": [
        "Group scattered tasks into 3-5 cohesive themes rather than a chronological laundry list.",
        "Write each theme with Problem/Context, Your Specific Leadership/Action, Quantified Outcome, and Artifact Links."
      ]
    },
    {
      "stepTitle": "Draft the Manager Alignment & Pre-Read Plan",
      "actions": [
        "Prepare a crisp 1-page executive summary for the manager to use as ammunition in calibration meetings.",
        "Draft talking points for a pre-review 1:1 to confirm readiness and close any perceived gaps."
      ]
    },
    {
      "stepTitle": "Curate Supporting Peer Feedback",
      "actions": [
        "Select 3-5 cross-functional reviewers who directly observed your next-level work and provide them brief context reminders.",
        "Archive final calibration feedback and outcomes to seed the next cycle's brag document."
      ]
    }
  ],
  "rules": [
    "Bi-Weekly 15-Minute Rule: Never let more than 14 days pass without logging shipped work and metrics.",
    "Calibration Ammunition Rule: Write your self-review so your manager can copy-paste 80% of it directly into the calibration doc.",
    "Glue Work Visibility Rule: Quantify invisible work (onboarding docs, on-call improvements, code reviews) by time saved across the team."
  ],
  "pitfalls": [
    "Writing a 10-page chronological diary of every minor ticket closed instead of 3-5 high-impact themes.",
    "Waiting until the week before performance reviews to reconstruct 12 months of work from memory.",
    "Assuming 'my manager knows how hard I worked' without giving them written metrics to defend you to peers.",
    "Using purely technical descriptions without tying the work to business, customer, or team outcomes."
  ],
  "checklist": [
    "Reusable continuous Brag Document markdown template.",
    "Synthesized 1-to-2 page promotion or annual review packet.",
    "Rubric gap analysis identifying any missing next-level evidence.",
    "Manager alignment 1:1 agenda and peer reviewer prompt template."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
