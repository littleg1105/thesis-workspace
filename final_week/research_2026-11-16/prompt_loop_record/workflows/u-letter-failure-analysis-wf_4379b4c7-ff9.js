export const meta = {
  name: 'u-letter-failure-analysis',
  description: 'Exploratory: classify why review items got the letter U (wrong or unsupported statement), per project, with an independent second check',
  phases: [{ title: 'Classify', detail: 'one agent per project reads the U items and the rater notes' }, { title: 'Verify', detail: 'a second agent checks each row against the evidence' }],
}

const ROOT = '/Users/georgeg/Documents/Uni Docs/Thesis'
const R = 'coded_project/real_test_cases/study2/review_v2'
const PROJECTS = ['bitwarden', 'keycloak', 'mastodon']

const COMMON = `Workspace: ${ROOT}

Background. This MSc thesis has a tool (SecReqGen) that writes security requirements for a user story with a local AI model. A blinded review labelled 60 generated requirements ("items", R01 to R60) of 15 stories in 3 open-source projects (bitwarden, keycloak, mastodon). In part 2 of the review, two AI raters (Gemini and GPT) gave each item one letter: S (specific and supported), G (generic and correct) or U (one or more project-specific claims are wrong or unsupported, or the text is not a usable security requirement). The key of the review was opened today, and the result is final. The author now wants to IMPROVE THE TOOL. The letter U is the main quality problem. Your work is an exploratory failure analysis: for each item with a U, find the kind of error. The result gives ideas for changes to the tool. It is not a test, it changes no label, and it does not judge which rater is right.

Files (relative to the workspace):
- ${R}/labelling_rules.md : the rules for S, G and U (read it first, in full).
- ${R}/sheet.json : field "stories" is a list of 15 stories; each has "project", "story_id", "title", "story_block", "evidence", "source_files" and "items" (the generated requirements of that story, with their item ids and texts).
- ${R}/review_sheet.md and the folder ${R}/evidence/ : the same content as the raters saw it.
- ${R}/labels_support_gemini_run1.csv and ${R}/labels_support_gpt_run1.csv : columns item,label,note. These are the labels of record. Each row has a short note of the rater.

Hard rules:
- Read only. Do not create, edit, move or delete a file. No git command that writes. Do not run a script of the project (never score_study2_review.py, run_study2_ai_raters.py, run_study2.py, run_study2b.py, an analyze script). A short python3 command that only reads the files named above is permitted.
- Do not open: ${R}/key_do_not_open/, coded_project/real_test_cases/study2/review/, ${R}/labels_names_george.csv, ${R}/ai_runs/, ${R}/ai_runs_smoke/, coded_project/real_test_cases/study2b/, coded_project/real_test_cases/study2_threat/, coded_project/secreqgen/data/threat_prompts/, and the Study 2 records (coded_project/real_test_cases/study2/<project>/results/). Do not try to find out which method ("arm") wrote an item.
- If a tool call is refused, do not try a different way. Say so.
- Use /bin/ls, not ls.

Categories for the kind of error (choose the one that fits the MAIN reason for the U; use the rater notes first, then confirm with the evidence of the story):
- name_not_found: the requirement uses a name of the product (setting, class, file, command, endpoint, role ...) that the evidence does not contain.
- unsupported_detail: the name is real, but the requirement states a detail about it (a default, a value, an effect, what a file holds) that the evidence does not back.
- wrong_fact: the evidence says something different (another value, default, effect or behaviour).
- wrong_name_form: a real name in a wrong spelling or form (for example a source-code constant used as the operator option, or a template form used as a real command).
- wrong_purpose_or_case: a real name used for the wrong purpose, or the evidence backs the statement only for a different case, mode or component.
- not_usable: the text is not a usable security requirement.
- other: none of these (explain).`

const ROW_SCHEMA = {
  type: 'object',
  properties: {
    rows: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          item: { type: 'string' },
          story_id: { type: 'string' },
          gemini_label: { type: 'string' },
          gpt_label: { type: 'string' },
          u_by: { type: 'string', enum: ['both', 'gemini_only', 'gpt_only'] },
          category: { type: 'string', enum: ['name_not_found', 'unsupported_detail', 'wrong_fact', 'wrong_name_form', 'wrong_purpose_or_case', 'not_usable', 'other'] },
          claim: { type: 'string' },
          why_u: { type: 'string' },
          evidence_checked: { type: 'string' },
          tool_idea: { type: 'string' },
        },
        required: ['item', 'story_id', 'gemini_label', 'gpt_label', 'u_by', 'category', 'claim', 'why_u', 'evidence_checked', 'tool_idea'],
      },
    },
    counts: { type: 'string' },
    notes: { type: 'string' },
  },
  required: ['rows', 'counts', 'notes'],
}

const VERIFY_SCHEMA = {
  type: 'object',
  properties: {
    checks: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          item: { type: 'string' },
          agree: { type: 'boolean' },
          category: { type: 'string', enum: ['name_not_found', 'unsupported_detail', 'wrong_fact', 'wrong_name_form', 'wrong_purpose_or_case', 'not_usable', 'other'] },
          reason: { type: 'string' },
        },
        required: ['item', 'agree', 'category', 'reason'],
      },
    },
    missed_items: { type: 'string' },
    notes: { type: 'string' },
  },
  required: ['checks', 'missed_items', 'notes'],
}

const results = await pipeline(
  PROJECTS,
  project => agent(`${COMMON}

Your part: the project "${project}" only.

Steps:
1. Read labelling_rules.md.
2. From sheet.json take the stories with project "${project}" and their items. From the two label files take the label and the note of each of these items.
3. Make one row for EACH item of this project that has the letter U from one or both raters. Do not make a row for an item with no U.
4. For each row: "claim" = the one project-specific claim (quote it in a few words) that is the main reason for the U; "why_u" = one or two short sentences in plain words; "evidence_checked" = what you looked at in the evidence of the story to confirm it (one short sentence; say "not confirmed" if the evidence does not let you confirm the note); "category" = one category of the list; "tool_idea" = one short, concrete idea of what a requirements tool could do so that this kind of error does not occur (for example: give the model the passage that holds the default; forbid a name that is not in the given passages; ask for an exact quote for each named setting; write fewer requirements). Keep each field short.
5. "counts": one line with the number of items of this project, the number with U from both raters, from Gemini only and from GPT only, and the number of rows for each category. "notes": anything that the author must know (two sentences at most).`,
    { label: `classify:${project}`, phase: 'Classify', schema: ROW_SCHEMA }),
  (first, project) => agent(`${COMMON}

Your part: an independent check of a first analysis for the project "${project}". A first agent made the rows below (JSON). Be a skeptic. For EACH row: read the item text in sheet.json, the two rater notes and the evidence of the story, and decide the category yourself BEFORE you read the first agent's category. Then set "agree" to true if your category is the same, else false, and give your own category and one short reason. Also check that no item of this project with a U from one or both raters is missing from the rows (say which ones in "missed_items", or "none").

Rows of the first agent:
${JSON.stringify(first && first.rows ? first.rows.map(r => ({ item: r.item, story_id: r.story_id, u_by: r.u_by, category: r.category, claim: r.claim, why_u: r.why_u })) : [])}`,
    { label: `verify:${project}`, phase: 'Verify', schema: VERIFY_SCHEMA })
    .then(v => ({ project, first, verify: v })),
)

const out = results.filter(Boolean)
log(`projects done: ${out.length} of ${PROJECTS.length}`)
return out
