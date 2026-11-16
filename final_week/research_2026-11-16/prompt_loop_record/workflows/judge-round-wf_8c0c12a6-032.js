export const meta = {
  name: 'judge-round',
  description: 'Blind judging of one round of the prompt loop: Sonnet judges give S, G or U to each drawn requirement, story by story',
  phases: [{ title: 'Judge', detail: 'one Sonnet agent for each story, seat and chunk', model: 'sonnet' }],
}

// args: { run, round, seats, chunk_size, stories: [{story_id, project, n_items}] }
const A = args
const ROOT = '/Users/georgeg/Documents/Uni Docs/Thesis'
const R = 'coded_project/real_test_cases/study2/review_v2'
const T = 'coded_project/real_test_cases/tuning'
const RUNDIR = `${T}/${A.run}`
const ROUND = `${RUNDIR}/judging/${A.round}`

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

const prompt = (s, seat, from, to) => `Workspace: ${ROOT}

Background. SecReqGen is the tool of an MSc thesis. For a user story it writes security requirements with an LLM and retrieved project documentation. You are a judge. You label generated requirements ("items") of ONE story with S, G or U, and you give the kind of error for each U. Several versions of the tool wrote the items. They are mixed, and you must not know which version wrote an item. Another judge can label the same items, and you never see that judge's answers. The work is exploratory and changes no file.

Story ${s.story_id}, product ${s.project}. Files (paths relative to the workspace):
- The rules: ${R}/labelling_rules.md. Read all of it first. Follow its three steps and its rules for hard cases exactly.
- The evidence of the story: ${T}/_judging/evidence/${s.story_id}.md (the story, the fact sheet with its corrections, documentation excerpts, the system description, the source files). Its header gives the documentation folder and the repository folder of the product.
- The items: ${ROUND}/batches/${s.story_id}.json (${s.n_items} items; each has "qid" and "text"). YOUR PART: the items at the positions ${from} to ${to} of the list "items" (the first item has position 1). Label these ${to - from + 1} items and no others.

Two differences from the rules file:
1. Part B of the evidence (the table of other names) covers only some names. For a code-like name of an item that the evidence does not show, search yourself with grep, exact match: first the evidence file, then the documentation folder, then the repository folder. Read the result as the rules read the table: "documentation" (the lines that you found can support a claim only if they say the same thing), "repository only" (the name exists; a statement about what the file or class holds needs a shown line), or "not found" (the claim is unsupported).
2. For each U give the kind of error: name_not_found (a product name that exists in none of these places); unsupported_detail (the name is real, but a default, value, effect or content is stated that the evidence does not back); wrong_fact (the evidence says something different); wrong_name_form (a real name in a wrong spelling or form, a source-code constant used as the operator option, a template form used as a real command); wrong_purpose_or_case (a real name used for a different feature, component or case); not_usable (not a usable security requirement). For S and G write "none".

Hard rules:
- Read only. Create or change no file. No git command that writes. Never run a script of the project. Never call a language model.
- Blinding. Do not open: ${ROUND}/private/, any other file or folder below ${RUNDIR}/ except the batch file named above, any other folder below ${T}/ except ${T}/_judging/evidence/${s.story_id}.md, coded_project/real_test_cases/study2b/, and nothing below coded_project/real_test_cases/study2/ except ${R}/labelling_rules.md. Do not open coded_project/secreqgen/scripts/tuning_lib/. Do not guess which version wrote an item, and do not let the style or the length of an item change your label.
- If a tool call is refused, do not try a different way. Say so in "notes".
- Use /bin/ls, not ls.

How to work. ${seat === 1 ? 'Label your items in the order of the file.' : 'Label your items in the REVERSE order (start with the last item of your part).'} For each item: list its project-specific claims (step 1 of the rules), compare each with the evidence (step 2), choose the label (step 3). One wrong or unsupported project-specific claim is sufficient for U. A sentence that asks for something (MUST, SHOULD) is not a claim; a value that the requirement sets is its own choice; a name from the story or the system description is not a claim when the requirement only repeats it; a standard name is not a product name. If you are in doubt whether a claim is supported, use U and set "doubt" to true. Do not hurry: an item with many names needs many searches.

Answer with one row for EACH item of your part: "qid"; "label"; "kind"; "claim" (for U: the decisive claim, quoted, 25 words at most; for S: the main supported claim, 15 words at most; for G: an empty string); "why" (30 words at most, plain words, with the file and line where you checked if there is one); "doubt". In "notes": two sentences at most.`

const jobs = []
for (const s of A.stories) {
  for (let seat = 1; seat <= A.seats; seat++) {
    for (let from = 1; from <= s.n_items; from += A.chunk_size) {
      const to = Math.min(s.n_items, from + A.chunk_size - 1)
      jobs.push({ s, seat, from, to })
    }
  }
}
// Optional args.only: [{story_id, seat, from}] runs only these jobs again (for an agent that gave a broken answer).
const selected = A.only ? jobs.filter(j => A.only.some(o => o.story_id === j.s.story_id && o.seat === j.seat && o.from === j.from)) : jobs
log(`judging jobs: ${selected.length} of ${jobs.length}`)
phase('Judge')
const out = await parallel(selected.map(j => () =>
  agent(prompt(j.s, j.seat, j.from, j.to), { label: `judge${j.seat}:${j.s.story_id}:${j.from}-${j.to}`, phase: 'Judge', schema: SCHEMA, model: 'sonnet' })
    .then(r => ({ story_id: j.s.story_id, seat: j.seat, from: j.from, to: j.to, rows: r ? r.rows : null, notes: r ? r.notes : 'no answer' }))
))
const done = out.filter(Boolean)
log(`answered: ${done.filter(x => x.rows).length} of ${selected.length}; rows: ${done.reduce((n, x) => n + (x.rows ? x.rows.length : 0), 0)}`)
return { run: A.run, round: A.round, judgments: done }
