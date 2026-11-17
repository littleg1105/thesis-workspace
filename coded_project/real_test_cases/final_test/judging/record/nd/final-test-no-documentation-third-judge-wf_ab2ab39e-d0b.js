export const meta = {
  name: 'final-test-no-documentation-third-judge',
  description: 'Final test, added round (lock step 6 and 6a): ONE Opus judge for each product labels, blind to the version, the requirements where the two Sonnet judges gave different labels (2 agents: Mastodon 1 item, Keycloak 8 items)',
  phases: [{ title: 'Judge', detail: 'one Opus agent for the disputed items of one product', model: 'opus' }],
}

// args: { root, items_root, products: [{ project, n_items, n_stories, n_doc_files, repo_hint, docs_dir, repo_name }] }
// The text of the judge prompt is the text of the workflow "final-test-third-judge" (rounds std and oth). Differences: the
// workspace is a clean folder outside iCloud Drive (args.root), the sentence about absolute paths, and the items file
// is alone in its folder.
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

const prompt = (p) => {
  const P = `coded_project/real_test_cases/${p.project}`
  const DOCS = `coded_project/real_test_cases/${p.docs_dir}`
  const REPO = `coded_project/real_test_cases/repos/${p.repo_name}`
  const ITEMS = `${A.items_root}/${p.project}/disputed_items.json`
  const N = p.n_items
  return `Workspace: ${ROOT}

All paths of the workspace below are relative to this workspace. Your shell can start in a different folder, so use absolute paths that start with the workspace path. Read nothing outside the workspace, except the one items file named below.

Background. SecReqGen is the tool of an MSc thesis. For a user story it writes security requirements with an LLM and retrieved project documentation. You are a judge. You label generated requirements ("items") with S, G or U, and you give the kind of error for each U. Two versions of the tool wrote the items. They are mixed, and you must not know which version wrote an item. Two other judges labelled the same items and did not agree on them; you never see their answers. The work is exploratory and changes no file.

Your items: the file ${ITEMS} (a scratch file outside the workspace). It holds ${N} items of ${p.n_stories} stories of the product ${p.project}: the key "stories" is a list, and each entry has "story_id", "n_items" and "items" (each item has "qid" and "text"). Label each of the ${N} items.

Files of the workspace (paths relative to the workspace):
- The rules: ${R}/labelling_rules.md. Read all of it first. Follow its three steps and its rules for hard cases exactly. The rules were written for other stories, which have a "fact sheet" and an evidence file with four parts. THESE stories have no fact sheet. Where the rules name the fact sheet or the parts of the evidence, use the searches below in their place.
- The evidence of a story: ${T}/_judging/evidence_x/<story_id>.md. It holds the story (with its acceptance criteria, if it has any) and the system description. It holds NO documentation excerpts.
- The documentation of the product: the folder ${DOCS} (${p.n_doc_files} Markdown files).
- The source code of the product: the folder ${REPO}. ${p.repo_hint}

How to check a claim for this product:
1. A project-specific claim is a statement that a named part of the product (a setting, a config key, a command, an endpoint, a file, a function, a class, a role, a default, a version) exists or behaves in a stated way. Check EACH such claim by search with grep, exact match: first the documentation folder, then the repository folder. Put a search pattern in single quotes, so that the shell does not read it as a file pattern.
2. Read the result as the rules read their table of names: "documentation" (the lines that you found can support a claim only if they say the same thing), "repository only" (the name exists; a statement about what the file, function or setting does needs a shown line that says or does it), or "not found" (the claim is unsupported).
3. For each U give the kind of error: name_not_found (a product name that exists in none of these places); unsupported_detail (the name is real, but a default, value, effect or content is stated that the documentation and the code do not back); wrong_fact (the documentation or the code says something different); wrong_name_form (a real name in a wrong spelling or form); wrong_purpose_or_case (a real name used for a different feature, component or case); not_usable (not a usable security requirement). For S and G write "none".

Hard rules:
- Read only. Create or change no file. No git command that writes. Never run a script of the project. Never call a language model.
- Blinding and closed folders. Outside the workspace open ONLY the file ${ITEMS}. Do not open: anything below ${T}/ except the evidence files of the stories of your items; the folder ${F}/ (each file and folder below it); the files ${P}/ground_truth.json and ${P}/user_stories.json; each folder of ${P}/ with a name that starts with "results"; coded_project/real_test_cases/study2/ except ${R}/labelling_rules.md; coded_project/real_test_cases/study2b/; coded_project/secreqgen/scripts/tuning_lib/. When you search, search ONLY inside ${DOCS} and ${REPO}. Do not guess which version wrote an item, and do not let the style, the length or a passage number of an item change your label.
- If a tool call is refused, do not try a different way. Say so in "notes".
- Use /bin/ls, not ls.

How to work. For each item: list its project-specific claims (step 1 of the rules), check each one by search (step 2), choose the label (step 3). S: one project-specific claim or more, and each one is supported. G: no project-specific claim (only general demands, standard names, or words of the story and the system description). U: one project-specific claim or more is wrong or not supported. A sentence that asks for something (MUST, SHOULD) is not a claim; a value that the requirement sets is its own choice; a name from the story or the system description is not a claim when the requirement only repeats it; a standard name (of a protocol, a standard or a third-party library) is not a product name. A sentence that names no part of the product and that the documentation neither supports nor contradicts does not decide the label (the rules call it "unchecked"). A sentence such as "The documentation states that ..." is a claim about the documentation: it is supported only if the documentation folder says the same thing. Where the documentation and the source code say different things about the same part (for example a default value), say so in "why" and name both lines. These items are hard cases: two judges read them in different ways. So search for each code-like name and each stated fact before you decide. If you are still in doubt whether a claim is supported, use U and set "doubt" to true.

Answer with one row for EACH of the ${N} items: "qid"; "label"; "kind"; "claim" (for U: the decisive claim, quoted, 25 words at most; for S: the main supported claim, 15 words at most; for G: an empty string); "why" (40 words at most, plain words, with the file and line where you checked); "doubt". In "notes": two sentences at most.`
}

phase('Judge')
const out = await parallel(A.products.map(p => () =>
  agent(prompt(p), { label: `judge3:${p.project}:1-${p.n_items}`, phase: 'Judge', schema: SCHEMA, model: 'opus', effort: 'high' })
    .then(r => ({ project: p.project, seat: 3, n_expected: p.n_items, n_rows: r ? r.rows.length : 0, answered: !!r, notes: r ? r.notes : 'no answer' }))
))
return { judgments: out.filter(Boolean) }
