#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="481"
SKILL_SLUG="pro-promotion-brag-doc-packet"
REPO_URL="https://github.com/vbc-official/pro-promotion-brag-doc-packet.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Raw Work History / Notes" "List of shipped projects, incident responses, mentorship, docs, and feedback from the review period."
  printf '  - %s: %s\n' "Current & Target Level Rubric" "Company career ladder expectations (or standard industry equivalents) for current vs. next level."
  printf '  - %s: %s\n' "Review Cycle Timeline" "Upcoming calibration/review date and required packet format or length limits."
  printf '  - %s: %s\n' "Peer & Stakeholder Feedback" "Saved Slack/email praise, 360 feedback snippets, or cross-functional partner quotes."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Reusable continuous Brag Document markdown template."
  printf '%s\n' "2. [ ] Synthesized 1-to-2 page promotion or annual review packet."
  printf '%s\n' "3. [ ] Rubric gap analysis identifying any missing next-level evidence."
  printf '%s\n' "4. [ ] Manager alignment 1:1 agenda and peer reviewer prompt template."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
