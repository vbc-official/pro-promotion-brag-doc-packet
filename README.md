# Maintaining a Continuous Brag Document for Promotions and Raises (Duy trì Brag Document liên tục cho hồ sơ thăng tiến và tăng lương)

> **Category / Danh mục:** Career, Productivity & Creator | **Repository:** `vbc-official/pro-promotion-brag-doc-packet` | **License:** MIT

- **EN:** Establishes a lightweight continuous brag document system and converts raw weekly accomplishments into a persuasive, evidence-backed promotion or compensation review packet.
- **VI:** **Duy trì Brag Document liên tục cho hồ sơ thăng tiến và tăng lương** - Thiết lập hệ thống ghi chép thành tích liên tục nhẹ nhàng và chuyển hóa ghi chú hàng tuần thành bộ hồ sơ đề xuất thăng chức hoặc xét tăng lương giàu bằng chứng thuyết phục.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Maintaining a Continuous Brag Document for Promotions and Raises** (**Duy trì Brag Document liên tục cho hồ sơ thăng tiến và tăng lương**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Preparing for annual performance reviews, mid-year calibrations, or promotion committee packets.
- Setting up a recurring 15-minute bi-weekly habit to log wins so nothing is forgotten at review time.
- Making a business case for a market-adjustment raise or scope expansion.
- Demonstrating sustained next-level performance against a company engineering or career ladder.

**Sample Prompts (EN / VI):**
- *"Use `pro-promotion-brag-doc-packet` to execute Maintaining a Continuous Brag Document for Promotions and Raises for my current project."*
- *"Áp dụng skill `pro-promotion-brag-doc-packet` (Duy trì Brag Document liên tục cho hồ sơ thăng tiến và tăng lương) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Maintaining a Continuous Brag Document for Promotions and Raises."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Recency Bias Defense: Managers forget 70% of what happened more than 3 months ago unless it is documented.
- Next-Level Evidence: Promotions reward demonstrated performance at the next level, not just excelling at current-level tasks.
- Business & Org Impact: Frame work around team velocity, revenue, reliability, risk reduction, and unblocking others.
- Verified Artifacts: Link PRs, design docs, incident post-mortems, dashboards, and peer kudos directly as proof.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Raw Work History / Notes** | List of shipped projects, incident responses, mentorship, docs, and feedback from the review period. |
| **Current & Target Level Rubric** | Company career ladder expectations (or standard industry equivalents) for current vs. next level. |
| **Review Cycle Timeline** | Upcoming calibration/review date and required packet format or length limits. |
| **Peer & Stakeholder Feedback** | Saved Slack/email praise, 360 feedback snippets, or cross-functional partner quotes. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Raw Work History / Notes": "<List of shipped projects, incident responses, me>",
  "Current & Target Level Rubric": "<Company career ladder expectations (or standard >",
  "Review Cycle Timeline": "<Upcoming calibration/review date and required pa>",
  "Peer & Stakeholder Feedback": "<Saved Slack/email praise, 360 feedback snippets,>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Set Up the Continuous Brag Doc Structure
  - Create a structured living document with sections: Major Projects, Cross-Team Impact, Mentorship/Hiring, Operational Excellence, and Kudos/Links.
  - Schedule a recurring 15-minute Friday bi-weekly calendar block to log 3-5 bulleted wins with links.

### Step 2: Map Accomplishments to Next-Level Competencies
  - Tag each logged achievement against target-level rubric pillars (e.g., Technical Depth, Ambiguity, Leadership, Execution).
  - Identify weak rubric pillars early so new stretch projects can be requested before calibration.

### Step 3: Synthesize the Promotion / Review Packet
  - Group scattered tasks into 3-5 cohesive themes rather than a chronological laundry list.
  - Write each theme with Problem/Context, Your Specific Leadership/Action, Quantified Outcome, and Artifact Links.

### Step 4: Draft the Manager Alignment & Pre-Read Plan
  - Prepare a crisp 1-page executive summary for the manager to use as ammunition in calibration meetings.
  - Draft talking points for a pre-review 1:1 to confirm readiness and close any perceived gaps.

### Step 5: Curate Supporting Peer Feedback
  - Select 3-5 cross-functional reviewers who directly observed your next-level work and provide them brief context reminders.
  - Archive final calibration feedback and outcomes to seed the next cycle's brag document.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Bi-Weekly 15-Minute Rule: Never let more than 14 days pass without logging shipped work and metrics.
- Calibration Ammunition Rule: Write your self-review so your manager can copy-paste 80% of it directly into the calibration doc.
- Glue Work Visibility Rule: Quantify invisible work (onboarding docs, on-call improvements, code reviews) by time saved across the team.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Writing a 10-page chronological diary of every minor ticket closed instead of 3-5 high-impact themes.
- [!] Waiting until the week before performance reviews to reconstruct 12 months of work from memory.
- [!] Assuming 'my manager knows how hard I worked' without giving them written metrics to defend you to peers.
- [!] Using purely technical descriptions without tying the work to business, customer, or team outcomes.

### Verification Checklist
- [ ] Reusable continuous Brag Document markdown template.
- [ ] Synthesized 1-to-2 page promotion or annual review packet.
- [ ] Rubric gap analysis identifying any missing next-level evidence.
- [ ] Manager alignment 1:1 agenda and peer reviewer prompt template.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pro-promotion-brag-doc-packet.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pro-promotion-brag-doc-packet` (Windows) or `~/.gemini/config/plugins/pro-promotion-brag-doc-packet` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pro-promotion-brag-doc-packet/` into `.agents/skills/pro-promotion-brag-doc-packet` or `.claude/skills/pro-promotion-brag-doc-packet`.

### Repository Layout / Cấu trúc tệp
```text
pro-promotion-brag-doc-packet/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pro-promotion-brag-doc-packet/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
