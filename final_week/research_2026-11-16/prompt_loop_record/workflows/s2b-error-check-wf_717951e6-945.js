export const meta = {
  name: 's2b-error-check',
  description: 'The same error check on last night\'s experiment (Study 2b): a blind sample of 450 requirements plus the 60 review items, two independent judges for each story, and a script count of product names over all 1,741 requirements',
  phases: [
    { title: 'Build', detail: 'one agent draws the random sample and writes the blind batches' },
    { title: 'Verify batches', detail: 'one agent checks counts, blinding and texts', model: 'sonnet' },
    { title: 'Judge', detail: 'two independent judges for each of the 15 stories', model: 'sonnet' },
    { title: 'Names census', detail: 'a script checks each product name of all requirements', model: 'sonnet' },
  ],
}

const ROOT = '/Users/georgeg/Documents/Uni Docs/Thesis'
const DIR = '/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/research/s2b_check'
const R = 'coded_project/real_test_cases/study2/review_v2'
const S2B = 'coded_project/real_test_cases/study2b'

const BASE = `Workspace: ${ROOT}

Background. SecReqGen is the tool of an MSc thesis. For a user story it writes security requirements with a local LLM. On 15 November 2026 the experiment "Study 2b" made 330 generations (1,741 requirements): 15 stories of 3 products (bitwarden, keycloak, mastodon), 2 models, and 5 prompt versions ("arms"): N1 documents only, N0 documents with no word about citing, B2 documents plus instructions to use and cite them, A2 no documents, I0 instructions only. This morning a review of 60 other requirements (from an earlier experiment) was scored, and an analysis sorted its wrong requirements by the kind of error. The author asked for the same check on Study 2b. It is exploratory: it gives ideas for changes to the tool. It changes no file of the study and no label.

Hard rules for every agent of this workflow:
- The workspace is read-only. Create or change no file inside ${ROOT}. No git command that writes. Write only below ${DIR} (and only if your task says so).
- Never run a script of the project (run_study2.py, run_study2b.py, analyze_*.py, score_study2_review.py, run_study2_ai_raters.py, any ingest command). Never call a language model or an embedding model (no Ollama, no cloud API). Do not open the vector store.
- Never open: ${R}/key_do_not_open/, coded_project/real_test_cases/study2/review/, coded_project/real_test_cases/study2_threat/, coded_project/secreqgen/data/threat_prompts/.
- If a tool call is refused, do not try a different way. Say so in your answer.
- Use /bin/ls, not ls. Use /usr/bin/python3 for your own scripts (standard library only). Some files load slowly (iCloud).`

// ---------- names census (independent of the sample) ----------
const NAMES_SCHEMA = {
  type: 'object',
  properties: {
    method: { type: 'string' },
    rows: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          arm: { type: 'string' },
          model: { type: 'string' },
          requirements: { type: 'integer' },
          with_any_code_like_name: { type: 'integer' },
          with_name_not_in_received_text: { type: 'integer' },
          with_name_found_nowhere: { type: 'integer' },
        },
        required: ['arm', 'model', 'requirements', 'with_any_code_like_name', 'with_name_not_in_received_text', 'with_name_found_nowhere'],
      },
    },
    per_product: { type: 'string' },
    top_not_found: { type: 'array', items: { type: 'object', properties: { name: { type: 'string' }, count: { type: 'integer' }, where: { type: 'string' } }, required: ['name', 'count', 'where'] } },
    notes: { type: 'string' },
  },
  required: ['method', 'rows', 'per_product', 'top_not_found', 'notes'],
}

const namesPromise = agent(`${BASE}

YOUR TASK (names census). Count, for ALL 1,741 requirements of Study 2b, the code-like names that the model wrote and where each name exists. An earlier agent was stopped before it gave its answer. Its script and its outputs are in ${DIR}/names_census/ (names_census.py, census.json, req_names.tsv, nowhere_names.tsv). First read that script and check it against the steps below. If it follows them, run it one more time to confirm that it gives the same numbers, and use its outputs. If it does not, correct it in that folder and run it. Then do the steps that are left (the report and the manual check of step 5).
1. Read the 6 files ${S2B}/<project>/<model folder>/records.jsonl. Keep the last line for each (story_id, arm, run, model) and leave out a record with an error. Each record has "requirements" (fields title, description, rationale, acceptance_criteria, implementation_notes, source_references), "prompt_system", "prompt_user_non_doc" (the prompt with no documents) and "prompt_user_sent" (the full prompt; for the arms with documents it also holds the passages).
2. Extract the code-like names of each requirement from title, description, rationale, acceptance_criteria and implementation_notes (not source_references). Read coded_project/secreqgen/scripts/study2_names.py first: it holds the extraction rules of the review. Reuse its functions by copying them into your script (do not import or change the file). Say in "method" exactly which rule you used.
3. For each name decide, by exact text search: (a) it is in the story or the system text (prompt_system or prompt_user_non_doc); (b) it is in the document text that the model received (the part of prompt_user_sent that is not in prompt_user_non_doc; empty for A2 and I0); (c) it is in the documentation folder of the product; (d) it is in the repository of the product; (e) it is nowhere. Find the documentation folder of each product in scripts/run_study2.py (its datasets) and the repositories under coded_project/real_test_cases/repos/. A search of a repository can be slow: build one set of the words of each repository one time (for example with grep -rhoE over text files, or by reading files in Python), and test names against it.
4. Report for each arm and model: the number of requirements; with one or more code-like names that are not in (a); with one or more such names that are not in (b) but exist in (c) or (d) ("written from memory, real"); with one or more names in (e) ("found nowhere"). Give the same three shares for each product in "per_product" as plain text lines. Give the 15 most frequent names that are found nowhere, with their arms.
5. In "notes": the limits of this count (for example: a standard name such as an HTTP header is not a product name, and this script cannot tell them apart unless study2_names.py gives a rule), and a manual check of 15 names of group (e): are they product-like names or standard names?`, { label: 'names-census', phase: 'Names census', schema: NAMES_SCHEMA, model: 'sonnet' })

// ---------- build the blind batches ----------
const BUILD_SCHEMA = {
  type: 'object',
  properties: {
    ok: { type: 'boolean' },
    stories: { type: 'array', items: { type: 'object', properties: { story_id: { type: 'string' }, project: { type: 'string' }, n_items: { type: 'integer' } }, required: ['story_id', 'project', 'n_items'] } },
    totals: { type: 'string' },
    deviations: { type: 'string' },
  },
  required: ['ok', 'stories', 'totals', 'deviations'],
}

phase('Build')
// The batches were built at 12:13 on 16 November 2026 by the first start of this workflow (script build_batches.py, seed 20261116).
// They are on the disk, so this start does not build them again. The verify step below checks them.
const build = {
  ok: true,
  stories: [
    { story_id: 'BW-S2-001', project: 'bitwarden', n_items: 35 }, { story_id: 'BW-S2-002', project: 'bitwarden', n_items: 34 },
    { story_id: 'BW-S2-003', project: 'bitwarden', n_items: 35 }, { story_id: 'BW-S2-004', project: 'bitwarden', n_items: 35 },
    { story_id: 'BW-S2-005', project: 'bitwarden', n_items: 35 }, { story_id: 'KC-S2-001', project: 'keycloak', n_items: 31 },
    { story_id: 'KC-S2-002', project: 'keycloak', n_items: 35 }, { story_id: 'KC-S2-003', project: 'keycloak', n_items: 34 },
    { story_id: 'KC-S2-004', project: 'keycloak', n_items: 32 }, { story_id: 'KC-S2-005', project: 'keycloak', n_items: 34 },
    { story_id: 'MT-ADV-001', project: 'mastodon', n_items: 34 }, { story_id: 'MT-ADV-002', project: 'mastodon', n_items: 33 },
    { story_id: 'MT-ADV-003', project: 'mastodon', n_items: 35 }, { story_id: 'MT-ADV-004', project: 'mastodon', n_items: 34 },
    { story_id: 'MT-ADV-005', project: 'mastodon', n_items: 34 },
  ],
  totals: 'N1 180, N0 90, B2 90, A2 45, I0 45, review items 60, all 510',
  deviations: 'none (built by the first start)',
}

if (!build || !build.ok || !build.stories || build.stories.length !== 15) {
  const names = await namesPromise
  return { stopped: 'the batches were not built as designed', build, names }
}

// ---------- verify the batches ----------
const VERIFY_SCHEMA = {
  type: 'object',
  properties: {
    pass: { type: 'boolean' },
    checks: { type: 'array', items: { type: 'object', properties: { check: { type: 'string' }, ok: { type: 'boolean' }, detail: { type: 'string' } }, required: ['check', 'ok', 'detail'] } },
    problems: { type: 'string' },
  },
  required: ['pass', 'checks', 'problems'],
}

phase('Verify batches')
const verify = await agent(`${BASE}

YOUR TASK (independent check of the blind batches). Another agent wrote ${DIR}/build_batches.py and its outputs: ${DIR}/batches/, ${DIR}/evidence/, ${DIR}/private/key.json and ${DIR}/private/design.json. Do not trust its printed checks. Write your own small check script to ${DIR}/verify/ and run it. Checks:
1. 15 batch files, one for each story of ${R}/sheet.json. Each has 30 items with source "s2b" in the key plus all review items of that story. Totals in the key: N1 180, N0 90, B2 90, A2 45, I0 45, review 60. Within each story: N1 6 from each model with 2 from each run; N0 3 from each model with 1 from each run; B2 3 from each model; A2 and I0 2 and 1 as the design says (or a deviation that design.json records).
2. Blinding: a batch file holds only story_id, project, n_items and items with qid and text. No item text holds an id of a requirement, a category, a priority, a source_references block, or the name of an arm or a model as metadata. The evidence files hold no review item and no arm.
3. Truth of the texts: for 60 random Study 2b items (seed 7), build the text again from the record that the key names (${S2B}/<project>/<model folder>/records.jsonl, same record selection rule: last line for each story, arm, run, model; no error records) and compare. For every review item compare the text with sheet.json.
4. No requirement is in the sample two times.
5. Each evidence file starts with a documentation folder and a repository folder that exist.
6. The registered files did not change: run, from ${ROOT}, /usr/bin/shasum -a 256 -c thesis/evidence/study2b_hashes_2026-11-16.sha256 and report the number of OK lines (18 expected).
Set "pass" to true only if every check is ok. In "problems" say exactly what is wrong.`, { label: 'verify-batches', phase: 'Verify batches', schema: VERIFY_SCHEMA, model: 'sonnet' })

if (!verify || !verify.pass) {
  const names = await namesPromise
  return { stopped: 'the check of the batches failed', build, verify, names }
}

// ---------- judges ----------
const JUDGE_SCHEMA = {
  type: 'object',
  properties: {
    rows: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          qid: { type: 'string' },
          label: { type: 'string', enum: ['S', 'G', 'U'] },
          kind: { type: 'string', enum: ['none', 'name_not_found', 'unsupported_detail', 'wrong_fact', 'wrong_name_form', 'wrong_purpose_or_case', 'not_usable', 'other'] },
          claim: { type: 'string' },
          why: { type: 'string' },
          doubt: { type: 'boolean' },
        },
        required: ['qid', 'label', 'kind', 'claim', 'why', 'doubt'],
      },
    },
    notes: { type: 'string' },
  },
  required: ['rows', 'notes'],
}

const judgePrompt = (s, seat) => `${BASE}

YOUR TASK (judge ${seat} of story ${s.story_id}, product ${s.project}). Label each item of one batch with S, G or U, and give the kind of error for each U. You work alone. Another judge labels the same batch, and you never see that judge's answers.

Files:
- The rules: ${R}/labelling_rules.md. Read all of it first. Follow its three steps and its rules for hard cases exactly.
- The evidence of the story: ${DIR}/evidence/${s.story_id}.md (the story, the fact sheet with its corrections, documentation excerpts, the system description, the source files). Its header gives the documentation folder and the repository folder of the product.
- The items: ${DIR}/batches/${s.story_id}.json (${s.n_items} items; each has "qid" and "text").

Two differences from the rules file:
1. Part B of the evidence (the table of other names) covers only some names. For a code-like name of an item that the evidence does not show, search yourself with grep, exact match: first the evidence file, then the documentation folder, then the repository folder. Read the result as the rules read the table: "documentation" (the lines that you found can support a claim only if they say the same thing), "repository only" (the name exists; a statement about what the file or class holds needs a shown line), or "not found" (the claim is unsupported).
2. For each U give the kind of error: name_not_found (a product name that exists in none of these places); unsupported_detail (the name is real, but a default, value, effect or content is stated that the evidence does not back); wrong_fact (the evidence says something different); wrong_name_form (a real name in a wrong spelling or form, a source-code constant used as the operator option, a template form used as a real command); wrong_purpose_or_case (a real name used for a different feature, component or case); not_usable (not a usable security requirement); other. For S and G write "none".

Blinding. The items come from different sources, and you must not know them. Do not open ${DIR}/private/, ${DIR}/verify/, ${DIR}/names_census/, ${DIR}/build_batches.py, any other batch or evidence file, ${S2B}/, and nothing below coded_project/real_test_cases/study2/ except ${R}/labelling_rules.md. Do not guess the source of an item, and do not let the style of an item change your label.

How to work. ${seat === 1 ? 'Label the items in the order of the file.' : 'Label the items in the REVERSE order of the file (start with the last item).'} For each item: list its project-specific claims (step 1), compare each with the evidence (step 2), choose the label (step 3). One wrong or unsupported project-specific claim is sufficient for U. If you are in doubt whether a claim is supported, use U and set "doubt" to true. Do not hurry: an item with many names needs many searches.

Answer with one row for EACH item (all ${s.n_items}): "qid"; "label"; "kind"; "claim" (for U: the decisive claim, quoted, 25 words at most; for S: the main supported claim, 15 words at most; for G: an empty string); "why" (30 words at most, plain words, with the file and line where you checked if there is one); "doubt". In "notes": two sentences at most on anything unusual.`

phase('Judge')
const judgments = await parallel(
  build.stories.flatMap(s => [1, 2].map(seat => () =>
    agent(judgePrompt(s, seat), { label: `judge${seat}:${s.story_id}`, phase: 'Judge', schema: JUDGE_SCHEMA, model: 'sonnet' })
      .then(r => ({ story_id: s.story_id, project: s.project, seat, n_items: s.n_items, rows: r ? r.rows : null, notes: r ? r.notes : 'no answer' }))
  ))
)

const done = judgments.filter(Boolean)
log(`judgments: ${done.filter(j => j.rows).length} of 30 batches answered; rows: ${done.reduce((n, j) => n + (j.rows ? j.rows.length : 0), 0)}`)
const names = await namesPromise
return { build, verify, names, judgments: done }
