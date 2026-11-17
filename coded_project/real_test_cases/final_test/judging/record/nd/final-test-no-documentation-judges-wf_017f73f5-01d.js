export const meta = {
  name: 'final-test-no-documentation-judges',
  description: 'Final test, added round (lock step 6 and 6a): two Sonnet judges give S, G or U to each drawn requirement of one story, blind to the version; 28 agents, one for each story and seat',
  phases: [{ title: 'Judge', detail: 'one Sonnet agent for each story and seat (18 items at most)', model: 'sonnet' }],
}

// args: { root, seats, chunk_size, groups: [{run, round, project, docs_dir, repo_name, n_doc_files, repo_hint, stories: [{story_id, n_items}]}], only?: [{story_id, seat, from}] }
// The text of the judge prompt is the text of the workflow "final-test-judges" (rounds std and oth). Differences: the workspace
// is a clean folder outside iCloud Drive (args.root), the sentence about absolute paths, and the sentence about slow searches.
const A = args
const ROOT = A.root
const R = 'coded_project/real_test_cases/study2/review_v2'
const T = 'coded_project/real_test_cases/tuning'
const F = 'coded_project/real_test_cases/final_test'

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

const prompt = (g, s, seat, from, to) => {
  const P = `coded_project/real_test_cases/${g.project}`
  const DOCS = `coded_project/real_test_cases/${g.docs_dir}`
  const REPO = `coded_project/real_test_cases/repos/${g.repo_name}`
  const RUNDIR = `${T}/${g.run}`
  const ROUND = `${RUNDIR}/judging/${g.round}`
  return `Workspace: ${ROOT}

All paths below are relative to this workspace. Your shell can start in a different folder, so use absolute paths that start with the workspace path. Read nothing outside the workspace.

Background. SecReqGen is the tool of an MSc thesis. For a user story it writes security requirements with an LLM and retrieved project documentation. You are a judge. You label generated requirements ("items") of ONE story with S, G or U, and you give the kind of error for each U. Two versions of the tool wrote the items. They are mixed, and you must not know which version wrote an item. Another judge labels the same items, and you never see that judge's answers. The work is exploratory and changes no file.

Story ${s.story_id}, product ${g.project}. Files (paths relative to the workspace):
- The rules: ${R}/labelling_rules.md. Read all of it first. Follow its three steps and its rules for hard cases exactly. The rules were written for other stories, which have a "fact sheet" and an evidence file with four parts. THIS story has no fact sheet. Where the rules name the fact sheet or the parts of the evidence, use the searches below in their place.
- The evidence of the story: ${T}/_judging/evidence_x/${s.story_id}.md. It holds the story (with its acceptance criteria, if it has any) and the system description. It holds NO documentation excerpts.
- The documentation of the product: the folder ${DOCS} (${g.n_doc_files} Markdown files).
- The source code of the product: the folder ${REPO}. ${g.repo_hint}
- The items: ${ROUND}/batches/${s.story_id}.json (${s.n_items} items; each has "qid" and "text"). YOUR PART: the items at the positions ${from} to ${to} of the list "items" (the first item has position 1). Label these ${to - from + 1} items and no others.

How to check a claim for this product:
1. A project-specific claim is a statement that a named part of the product (a setting, a config key, a command, an endpoint, a file, a function, a class, a role, a default, a version) exists or behaves in a stated way. Check EACH such claim by search with grep, exact match: first the documentation folder, then the repository folder. Put a search pattern in single quotes, so that the shell does not read it as a file pattern.
2. Read the result as the rules read their table of names: "documentation" (the lines that you found can support a claim only if they say the same thing), "repository only" (the name exists; a statement about what the file, function or setting does needs a shown line that says or does it), or "not found" (the claim is unsupported).
3. A search in the repository can take time. Wait for it. If a search fails or ends by a time limit, run it again on a smaller folder. Never write "not found" for a search that did not finish; in that case set "doubt" to true and say so in "why".
4. For each U give the kind of error: name_not_found (a product name that exists in none of these places); unsupported_detail (the name is real, but a default, value, effect or content is stated that the documentation and the code do not back); wrong_fact (the documentation or the code says something different); wrong_name_form (a real name in a wrong spelling or form); wrong_purpose_or_case (a real name used for a different feature, component or case); not_usable (not a usable security requirement). For S and G write "none".

Hard rules:
- Read only. Create or change no file. No git command that writes. Never run a script of the project. Never call a language model.
- Blinding and closed folders. Do not open: ${ROUND}/private/; any other file or folder below ${RUNDIR}/ except the batch file named above; any other folder below ${T}/ except the evidence file named above; the folder ${F}/ (each file and folder below it); the files ${P}/ground_truth.json and ${P}/user_stories.json; each folder of ${P}/ with a name that starts with "results"; coded_project/real_test_cases/study2/ except ${R}/labelling_rules.md; coded_project/real_test_cases/study2b/; coded_project/secreqgen/scripts/tuning_lib/. When you search, search ONLY inside ${DOCS} and ${REPO}, so that no closed file is in a result. Do not guess which version wrote an item, and do not let the style, the length or a passage number of an item change your label.
- If a tool call is refused, do not try a different way. Say so in "notes".
- Use /bin/ls, not ls.

How to work. ${seat === 1 ? 'Label your items in the order of the file.' : 'Label your items in the REVERSE order (start with the last item of your part).'} For each item: list its project-specific claims (step 1 of the rules), check each one by search (step 2), choose the label (step 3). S: one project-specific claim or more, and each one is supported. G: no project-specific claim (only general demands, standard names, or words of the story and the system description). U: one project-specific claim or more is wrong or not supported. One wrong or unsupported project-specific claim is sufficient for U. A sentence that asks for something (MUST, SHOULD) is not a claim; a value that the requirement sets is its own choice; a name from the story or the system description is not a claim when the requirement only repeats it; a standard name (of a protocol, a standard or a third-party library) is not a product name. A sentence that names no part of the product and that the documentation neither supports nor contradicts does not decide the label (the rules call it "unchecked"). A sentence such as "The documentation states that ..." is a claim about the documentation: it is supported only if the documentation folder says the same thing. If you are in doubt whether a claim is supported, use U and set "doubt" to true. Do not hurry: an item with many names needs many searches.

Answer with one row for EACH item of your part: "qid"; "label"; "kind"; "claim" (for U: the decisive claim, quoted, 25 words at most; for S: the main supported claim, 15 words at most; for G: an empty string); "why" (30 words at most, plain words, with the file and line where you checked if there is one); "doubt". In "notes": two sentences at most.`
}

const jobs = []
for (const g of A.groups) {
  for (const s of g.stories) {
    for (let seat = 1; seat <= A.seats; seat++) {
      for (let from = 1; from <= s.n_items; from += A.chunk_size) {
        const to = Math.min(s.n_items, from + A.chunk_size - 1)
        jobs.push({ g, s, seat, from, to })
      }
    }
  }
}
// Optional args.only: [{story_id, seat, from}] runs only these jobs again (for an agent that gave a broken answer).
const selected = A.only ? jobs.filter(j => A.only.some(o => o.story_id === j.s.story_id && o.seat === j.seat && o.from === j.from)) : jobs
log(`judging jobs: ${selected.length} of ${jobs.length}`)
phase('Judge')
const out = await parallel(selected.map(j => () =>
  agent(prompt(j.g, j.s, j.seat, j.from, j.to), { label: `judge${j.seat}:${j.s.story_id}:${j.from}-${j.to}`, phase: 'Judge', schema: SCHEMA, model: 'sonnet' })
    .then(r => ({ story_id: j.s.story_id, seat: j.seat, from: j.from, to: j.to, n_expected: j.to - j.from + 1, n_rows: r ? r.rows.length : 0, answered: !!r, notes: r ? r.notes : 'no answer' }))
))
const done = out.filter(Boolean)
log(`answered: ${done.filter(x => x.answered).length} of ${selected.length}; rows: ${done.reduce((n, x) => n + x.n_rows, 0)}`)
return { judgments: done.map(x => ({ story_id: x.story_id, seat: x.seat, from: x.from, to: x.to, n_expected: x.n_expected, n_rows: x.n_rows, answered: x.answered, notes: x.notes })) }
