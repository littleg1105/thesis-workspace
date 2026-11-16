export const meta = {
  name: 'holdout-third-judge',
  description: 'Hold-out check: ONE Opus judge labels, blind, the 36 requirements where the two Sonnet judges gave different labels',
  phases: [
    { title: 'Judge', detail: 'one Opus agent, 36 items of 5 stories', model: 'opus' },
  ],
}

const ROOT = '/Users/georgeg/Documents/Uni Docs/Thesis'
const SP = '/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab'
const R = 'coded_project/real_test_cases/study2/review_v2'
const T = 'coded_project/real_test_cases/tuning'
const ITEMS = `${SP}/holdout_final/disputed_items.json`

const ROW = {
  type: 'object',
  properties: {
    qid: { type: 'string' },
    label: { type: 'string', enum: ['S', 'G', 'U'] },
    kind: { type: 'string', enum: ['none', 'name_not_found', 'unsupported_detail', 'wrong_fact', 'wrong_name_form', 'wrong_purpose_or_case', 'not_usable'] },
    claim: { type: 'string' },
    why: { type: 'string' },
    doubt: { type: 'boolean' },
  },
  required: ['qid', 'label', 'kind', 'claim', 'why', 'doubt'],
}
const SCHEMA = { type: 'object', properties: { rows: { type: 'array', items: ROW }, notes: { type: 'string' } }, required: ['rows', 'notes'] }

const prompt = `Workspace: ${ROOT}

Background. SecReqGen is the tool of an MSc thesis. For a user story it writes security requirements with an LLM and retrieved project documentation. You are a judge. You label generated requirements ("items") with S, G or U, and you give the kind of error for each U. Two versions of the tool wrote the items. They are mixed, and you must not know which version wrote an item. Two other judges labelled the same items and did not agree on them; you never see their answers. Your label decides. The work is exploratory and changes no file.

Your items: the file ${ITEMS} (a scratch file outside the workspace). It holds 36 items of 5 stories: the key "stories" is a list, and each entry has "story_id", "project", "n_items" and "items" (each item has "qid" and "text"). Label each of the 36 items.

Files of the workspace (paths relative to the workspace):
- The rules: ${R}/labelling_rules.md. Read all of it first. Follow its three steps and its rules for hard cases exactly.
- The evidence of a story: ${T}/_judging/evidence/<story_id>.md (the story, the fact sheet with its corrections, documentation excerpts, the system description, the source files). Its header gives the documentation folder and the repository folder of the product. Read the evidence file of a story before you label its items. Work story by story.

Two differences from the rules file:
1. Part B of the evidence (the table of other names) covers only some names. For a code-like name of an item that the evidence does not show, search yourself with grep, exact match: first the evidence file, then the documentation folder, then the repository folder. Read the result as the rules read the table: "documentation" (the lines that you found can support a claim only if they say the same thing), "repository only" (the name exists; a statement about what the file or class holds needs a shown line), or "not found" (the claim is unsupported).
2. For each U give the kind of error: name_not_found (a product name that exists in none of these places); unsupported_detail (the name is real, but a default, value, effect or content is stated that the evidence does not back); wrong_fact (the evidence says something different); wrong_name_form (a real name in a wrong spelling or form, a source-code constant used as the operator option, a template form used as a real command); wrong_purpose_or_case (a real name used for a different feature, component or case); not_usable (not a usable security requirement). For S and G write "none".

Hard rules:
- Read only. Create or change no file. No git command that writes. Never run a script of the project. Never call a language model.
- Blinding. In the scratch folder open ONLY the file ${ITEMS}: each other file of ${SP}/ can show the labels of the other judges or the version of an item. Do not open anything below ${T}/ except the evidence files of the 5 stories of your items. Do not open coded_project/real_test_cases/study2b/, and nothing below coded_project/real_test_cases/study2/ except ${R}/labelling_rules.md. Do not open coded_project/secreqgen/scripts/tuning_lib/. Do not guess which version wrote an item, and do not let the style or the length of an item change your label.
- If a tool call is refused, do not try a different way. Say so in "notes".
- Use /bin/ls, not ls.

How to work. For each item: list its project-specific claims (step 1 of the rules), compare each with the evidence (step 2), choose the label (step 3). One wrong or unsupported project-specific claim is sufficient for U. A sentence that asks for something (MUST, SHOULD) is not a claim; a value that the requirement sets is its own choice; a name from the story or the system description is not a claim when the requirement only repeats it; a standard name is not a product name. These items are hard cases: two judges read them in different ways. So search for each code-like name and each stated fact before you decide, and do not hurry. If you are still in doubt whether a claim is supported, use U and set "doubt" to true.

Answer with one row for EACH of the 36 items: "qid"; "label"; "kind"; "claim" (for U: the decisive claim, quoted, 25 words at most; for S: the main supported claim, 15 words at most; for G: an empty string); "why" (30 words at most, plain words, with the file and line where you checked if there is one); "doubt". In "notes": two sentences at most.`

phase('Judge')
const r = await agent(prompt, { label: 'judge3:all:1-36', phase: 'Judge', schema: SCHEMA, model: 'opus', effort: 'high' })
return { run: 'h1_holdout', round: 'j1', seat: 3, rows: r ? r.rows : null, notes: r ? r.notes : 'no answer' }
