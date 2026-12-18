import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
