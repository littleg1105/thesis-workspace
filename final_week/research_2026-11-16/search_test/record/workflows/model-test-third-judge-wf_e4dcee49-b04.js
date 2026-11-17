export const meta = {
  name: 'model-test-third-judge',
  description: 'Model test: ONE Opus judge labels, blind, the requirements where the two Sonnet judges gave different labels (five products)',
  phases: [
    { title: 'Judge', detail: 'one Opus agent for the disputed items of five products', model: 'opus' },
  ],
}

// args: { n_items, products: [{ project, docs_dir, repo_name, n_doc_files, repo_hint }] }
const A = args
const ROOT = '/Users/georgeg/Documents/Uni Docs/Thesis'
const SP = '/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab'
const R = 'coded_project/real_test_cases/study2/review_v2'
const T = 'coded_project/real_test_cases/tuning'
const ITEMS = `${SP}/m1_final/disputed_items.json`
const N = A.n_items
const productLines = A.products.map(p => `- ${p.project}: documentation folder coded_project/real_test_cases/${p.docs_dir} (${p.n_doc_files} Markdown files); source code coded_project/real_test_cases/repos/${p.repo_name}. ${p.repo_hint} Closed for you: coded_project/real_test_cases/${p.project}/ground_truth.json, coded_project/real_test_cases/${p.project}/user_stories.json and each folder of coded_project/real_test_cases/${p.project}/ with a name that starts with "results".`).join('\n')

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

Background. SecReqGen is the tool of an MSc thesis. For a user story it writes security requirements with an LLM and retrieved project documentation. You are a judge. You label generated requirements ("items") with S, G or U, and you give the kind of error for each U. Two AI models wrote the items with the same version of the tool. They are mixed, and you must not know which model wrote an item. Two other judges labelled the same items and did not agree on them; you never see their answers. The work is exploratory and changes no file.

Your items: the file ${ITEMS} (a scratch file outside the workspace). It holds ${N} items of five products: the key "products" is a list; each entry has "project" and "stories"; each story has "story_id", "n_items" and "items" (each item has "qid" and "text"). Label each of the ${N} items. Work product by product.

Files of the workspace (paths relative to the workspace):
- The rules: ${R}/labelling_rules.md. Read all of it first. Follow its three steps and its rules for hard cases exactly. The rules were written for other stories, which have a "fact sheet" and an evidence file with four parts. THESE stories have no fact sheet. Where the rules name the fact sheet or the parts of the evidence, use the searches below in their place.
- The evidence of a story: ${T}/_judging/evidence_x/<story_id>.md. It holds the story with its acceptance criteria and the system description. It holds NO documentation excerpts.
- The documentation and the source code of each product:
${productLines}

How to check a claim:
1. A project-specific claim is a statement that a named part of the product (a setting, a config key, a command, an endpoint, a file, a function, a class, a role, a default, a version) exists or behaves in a stated way. Check EACH such claim by search with grep, exact match: first the documentation folder of the product, then its repository folder. Put a search pattern in single quotes, so that the shell does not read it as a file pattern.
2. Read the result as the rules read their table of names: "documentation" (the lines that you found can support a claim only if they say the same thing), "repository only" (the name exists; a statement about what the file, function or setting does needs a shown line that says or does it), or "not found" (the claim is unsupported).
3. A name must be written as the documentation writes it (rule 3 of the rules file). When the documentation and the code use different names for the same thing, the name of the documentation is correct for a requirement.
4. For each U give the kind of error: name_not_found (a product name that exists in none of these places); unsupported_detail (the name is real, but a default, value, effect or content is stated that the documentation and the code do not back); wrong_fact (the documentation or the code says something different); wrong_name_form (a real name in a wrong spelling or form); wrong_purpose_or_case (a real name used for a different feature, component or case); not_usable (not a usable security requirement). For S and G write "none".

Hard rules:
- Read only. Create or change no file. No git command that writes. Never run a script of the project. Never call a language model.
- Blinding and closed folders. In the scratch folder open ONLY the file ${ITEMS}: each other file of ${SP}/ can show the labels of the other judges or the model of an item. Do not open: anything below ${T}/ except the evidence files of the stories of your items; the closed files and folders named in the product list above; coded_project/real_test_cases/study2/ except ${R}/labelling_rules.md; coded_project/real_test_cases/study2b/; coded_project/secreqgen/scripts/tuning_lib/. When you search, search ONLY inside the documentation folder and the repository folder of the product of the item. Do not guess which model wrote an item, and do not let the style, the length or a passage number of an item change your label.
- If a tool call is refused, do not try a different way. Say so in "notes".
- Use /bin/ls, not ls.

How to work. For each item: list its project-specific claims (step 1 of the rules), check each one by search (step 2), choose the label (step 3). S: one project-specific claim or more, and each one is supported. G: no project-specific claim (only general demands, standard names, or words of the story and the system description). U: one project-specific claim or more is wrong or not supported. A sentence that asks for something (MUST, SHOULD) is not a claim; a value that the requirement sets is its own choice; a name from the story or the system description is not a claim when the requirement only repeats it; a standard name (of a protocol, a standard or a third-party library) is not a product name. A sentence that names no part of the product and that the documentation neither supports nor contradicts does not decide the label (the rules call it "unchecked"). A sentence such as "The documentation states that ..." is a claim about the documentation: it is supported only if the documentation folder says the same thing. These items are hard cases: two judges read them in different ways. So search for each code-like name and each stated fact before you decide. If you are still in doubt whether a claim is supported, use U and set "doubt" to true.

Answer with one row for EACH of the ${N} items: "qid"; "label"; "kind"; "claim" (for U: the decisive claim, quoted, 25 words at most; for S: the main supported claim, 15 words at most; for G: an empty string); "why" (40 words at most, plain words, with the file and line where you checked); "doubt". In "notes": two sentences at most.`

phase('Judge')
const r = await agent(prompt, { label: `judge3:models:1-${N}`, phase: 'Judge', schema: SCHEMA, model: 'opus', effort: 'high' })
return { round: 'j1', seat: 3, n_rows: r && r.rows ? r.rows.length : 0, notes: r ? r.notes : 'no answer' }
