export const meta = {
  name: 's2b-final-judges',
  description: 'Study 2b error check, levels 2 and 3: one Opus judge for each story gives a second opinion on the two Sonnet opinions, then one Fable judge for each story makes the final call',
  phases: [
    { title: 'Second opinion', detail: 'one Opus judge for each of the 15 stories', model: 'opus' },
    { title: 'Final call', detail: 'one Fable judge for each of the 15 stories', model: 'fable' },
  ],
}

const ROOT = '/Users/georgeg/Documents/Uni Docs/Thesis'
const DIR = '/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/research/s2b_check'
const R = 'coded_project/real_test_cases/study2/review_v2'
const S2B = 'coded_project/real_test_cases/study2b'

const STORIES = [
  { story_id: 'BW-S2-001', project: 'bitwarden', n_items: 35 }, { story_id: 'BW-S2-002', project: 'bitwarden', n_items: 34 },
  { story_id: 'BW-S2-003', project: 'bitwarden', n_items: 35 }, { story_id: 'BW-S2-004', project: 'bitwarden', n_items: 35 },
  { story_id: 'BW-S2-005', project: 'bitwarden', n_items: 35 }, { story_id: 'KC-S2-001', project: 'keycloak', n_items: 31 },
  { story_id: 'KC-S2-002', project: 'keycloak', n_items: 35 }, { story_id: 'KC-S2-003', project: 'keycloak', n_items: 34 },
  { story_id: 'KC-S2-004', project: 'keycloak', n_items: 32 }, { story_id: 'KC-S2-005', project: 'keycloak', n_items: 34 },
  { story_id: 'MT-ADV-001', project: 'mastodon', n_items: 34 }, { story_id: 'MT-ADV-002', project: 'mastodon', n_items: 33 },
  { story_id: 'MT-ADV-003', project: 'mastodon', n_items: 35 }, { story_id: 'MT-ADV-004', project: 'mastodon', n_items: 34 },
  { story_id: 'MT-ADV-005', project: 'mastodon', n_items: 34 },
]

const base = s => `Workspace: ${ROOT}

Background. SecReqGen is the tool of an MSc thesis. For a user story it writes security requirements with an LLM. A batch of ${s.n_items} generated requirements ("items") of ONE story must get a label: S (specific and supported), G (generic and correct) or U (one or more project-specific claims are wrong or unsupported, or the text is not a usable security requirement). The labels show the author where the tool makes errors. The work is exploratory and changes no file.

Story ${s.story_id}, product ${s.project}. Files:
- The rules: ${R}/labelling_rules.md. Read all of it first. Follow its three steps and its rules for hard cases exactly.
- The evidence of the story: ${DIR}/evidence/${s.story_id}.md (the story, the fact sheet with its corrections, documentation excerpts, the system description, the source files). Its header gives the documentation folder and the repository folder of the product.
- The items: ${DIR}/batches/${s.story_id}.json (each has "qid" and "text").
- The opinions of two first judges, who worked alone: ${DIR}/judgments/${s.story_id}.json (for each qid: "judge1" and "judge2", each with label, kind, claim, why, doubt).

Two differences from the rules file:
1. Part B of the evidence (the table of other names) covers only some names. For a code-like name of an item that the evidence does not show, search with grep, exact match: first the evidence file, then the documentation folder, then the repository folder. Read the result as the rules read the table: "documentation" (the lines can support a claim only if they say the same thing), "repository only" (the name exists; a statement about what the file or class holds needs a shown line), or "not found" (the claim is unsupported).
2. For each U give the kind of error: name_not_found (a product name that exists in none of these places); unsupported_detail (the name is real, but a default, value, effect or content is stated that the evidence does not back); wrong_fact (the evidence says something different); wrong_name_form (a real name in a wrong spelling or form, a source-code constant used as the operator option, a template form used as a real command); wrong_purpose_or_case (a real name used for a different feature, component or case); not_usable (not a usable security requirement); other. For S and G write "none".

Hard rules:
- The workspace is read-only. Create or change no file. No git command that writes. Never run a script of the project. Never call a language model.
- Blinding: the items come from different sources that you must not know. Do not open ${DIR}/private/, ${DIR}/verify/, ${DIR}/names_census/, ${DIR}/build_batches.py, ${DIR}/stage1.py, a batch, evidence or judgments file of another story, ${S2B}/, and nothing below coded_project/real_test_cases/study2/ except ${R}/labelling_rules.md. Do not guess the source of an item, and do not let the style of an item change your label.
- If a tool call is refused, do not try a different way. Say so in "notes".
- Use /bin/ls, not ls.`

const ROW = {
  type: 'object',
  properties: {
    qid: { type: 'string' },
    label: { type: 'string', enum: ['S', 'G', 'U'] },
    kind: { type: 'string', enum: ['none', 'name_not_found', 'unsupported_detail', 'wrong_fact', 'wrong_name_form', 'wrong_purpose_or_case', 'not_usable', 'other'] },
    claim: { type: 'string' },
    why: { type: 'string' },
    doubt: { type: 'boolean' },
    basis: { type: 'string', enum: ['full_check', 'cited_line_check', 'accepted_common_label'] },
  },
  required: ['qid', 'label', 'kind', 'claim', 'why', 'doubt', 'basis'],
}
const SCHEMA = { type: 'object', properties: { rows: { type: 'array', items: ROW }, notes: { type: 'string' } }, required: ['rows', 'notes'] }

const opusPrompt = s => `${base(s)}

YOUR TASK: you are the SECOND-LEVEL judge. Give your own label for EACH of the ${s.n_items} items.
- If the two first judges differ, or one of them set "doubt": do the full three steps yourself, with your own searches. Set "basis" to "full_check".
- If the two first judges agree and have no doubt: open the evidence at the place that they cite (or search for the decisive claim) and check that their reason is true. If it is, you can keep the label: set "basis" to "cited_line_check". If their reason is not true, or you see a project-specific claim that they did not check, do the full three steps: "full_check".
- Two judges who agree can both be wrong. Do not follow them without your own look at the evidence. One wrong or unsupported project-specific claim is sufficient for U. If you are in doubt whether a claim is supported after your own check, use U and set "doubt" to true.
Answer with one row for EACH item: "qid"; "label"; "kind"; "claim" (for U: the decisive claim, quoted, 25 words at most; for S: the main supported claim, 15 words at most; for G: an empty string); "why" (30 words at most, with the file and line where you checked); "doubt"; "basis". In "notes": two sentences at most.`

const fablePrompt = (s, opus) => `${base(s)}

YOUR TASK: you are the FINAL judge. Your label is the final one for each of the ${s.n_items} items. Three opinions exist for each item: the two first judges (in the judgments file) and a second-level judge (its rows are below as JSON).
1. FULL CHECK. Do the full three steps yourself, with your own searches, for each item where one or more of these is true: (a) the three labels are not all equal; (b) the second-level judge set "doubt"; (c) the number at the end of the qid can be divided by 6 (q06, q12, q18, q24, q30: these are a control sample, check them also when all three agree). Set "basis" to "full_check". Do not count votes: decide from the evidence. A majority can be wrong.
2. THE OTHER ITEMS (three equal labels, no doubt of the second-level judge, not in the control sample): read the item and the reasons. Accept the common label if the reasons fit the item and the rules: "accepted_common_label". If something looks wrong (a claim that nobody checked, a reason that does not fit the rules), do the full check: "full_check".
3. For each U give the final kind of error.
Take care with the rules that judges often break: a sentence that asks for something (MUST, SHOULD) is not a claim; a value that the requirement sets is its own choice; a name from the story or the system description is not a claim when the requirement only repeats it; a standard name is not a product name; "documentation" in the table shows only that a name exists; a name that is real but used for a different feature is a wrong claim only when the evidence shows the purpose.
Answer with one row for EACH item: "qid"; "label"; "kind"; "claim" (for U: the decisive claim, quoted, 25 words at most; for S: the main supported claim, 15 words at most; for G: an empty string); "why" (30 words at most, with the file and line where you checked); "doubt" (true only if the evidence cannot decide the case); "basis". In "notes": three sentences at most, for example a rule that the other judges applied wrongly several times.

ROWS OF THE SECOND-LEVEL JUDGE:
${JSON.stringify((opus && opus.rows) ? opus.rows.map(r => ({ qid: r.qid, label: r.label, kind: r.kind, claim: r.claim, why: r.why, doubt: r.doubt, basis: r.basis })) : [])}`

const out = await pipeline(
  STORIES,
  s => agent(opusPrompt(s), { label: `opus:${s.story_id}`, phase: 'Second opinion', schema: SCHEMA, model: 'opus' }),
  (opus, s) => {
    if (!opus || !opus.rows || opus.rows.length === 0) return { story_id: s.story_id, opus: null, final: null, note: 'no second opinion' }
    return agent(fablePrompt(s, opus), { label: `final:${s.story_id}`, phase: 'Final call', schema: SCHEMA, model: 'fable' })
      .then(f => ({ story_id: s.story_id, project: s.project, n_items: s.n_items, opus, final: f }))
  },
)
const done = out.filter(Boolean)
log(`stories with a final call: ${done.filter(x => x.final && x.final.rows).length} of 15`)
return done
