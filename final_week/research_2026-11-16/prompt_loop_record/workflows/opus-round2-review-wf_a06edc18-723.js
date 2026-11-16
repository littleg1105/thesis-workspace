export const meta = {
  name: 'opus-round2-review',
  description: 'Round 2 of the prompt loop: one Opus agent proposes changes from the wrong and the generic requirements; four Opus judges label a blind sample again as a check of the Sonnet judge',
  phases: [
    { title: 'Propose', detail: 'one Opus agent reads the judged requirements of round 2 and proposes changes', model: 'opus' },
    { title: 'Check', detail: 'four Opus judges label 24 blind items each (old prompt and best short prompt, mixed)', model: 'opus' },
  ],
}

const ROOT = '/Users/georgeg/Documents/Uni Docs/Thesis'
const SP = '/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab'
const D = `${SP}/opus_r2`
const R = 'coded_project/real_test_cases/study2/review_v2'
const T = 'coded_project/real_test_cases/tuning'
const DEV = ['BW-S2-001', 'BW-S2-002', 'BW-S2-005', 'KC-S2-001', 'KC-S2-002', 'KC-S2-003', 'KC-S2-005', 'MT-ADV-002', 'MT-ADV-003', 'MT-ADV-004']
const HOLD = ['BW-S2-003', 'BW-S2-004', 'KC-S2-004', 'MT-ADV-001', 'MT-ADV-005']

const proposerPrompt = `Workspace: ${ROOT}

Background. SecReqGen is the tool of an MSc thesis. For a user story it writes security requirements with a local LLM (Qwen 3.8 27b or Gemma 4 26b) and with passages of the product documentation that a search selected. A "prompt loop" looks for the best prompt on 10 development stories of three products (Bitwarden, Keycloak, Mastodon). In round 2, nine prompt versions wrote requirements for the same stories: v0_old (the old prompt, 15,148 characters), t_drop_hits (the old prompt, with the one-line code-search hits removed from the passage block) and seven short versions (v2_*, 1,700 to 3,300 characters, each with the code-search hits removed). One Sonnet judge labelled a blind sample of 120 requirements for each version: S (specific to the product and supported by the evidence), G (generic: no project-specific claim), U (a project-specific claim that is wrong or not supported). The aim of the loop is the highest share of S together with the lowest share of U. G is a correct answer, but it is less useful than S.

Your task. A rule of the loop says: "One Opus agent proposes changes from the wrong requirements. The main session decides and writes the version." You are that agent. Find the patterns behind the U and the G requirements of the short versions. Then propose changes that are likely to give more S, or fewer U with no loss of S, on NEW stories of OTHER products. A change that only fits these 10 stories has no value.

Files to read (the folder ${D}/ is a scratch folder outside the workspace):
- ${D}/summary.md: S, G, U for each version, model and story; kinds of U. Read it first.
- ${D}/u_items_short_versions.md: each of the 75 requirements of the seven short versions with label U, with the words of the judge. Read all of it.
- ${D}/g_items_two_leading_versions.md: each of the 74 requirements of v2_passage_notes and v2_core with label G. Read all of it.
- ${D}/old_prompt_s_and_u_items.md: the S and U requirements of v0_old and t_drop_hits. It is large: read only the parts that you need (see part A4).
- ${D}/s_items_two_leading_versions.md: the S requirements of the two leading versions (read parts of it if you need them).
- ${D}/passage_notes_stats.md: for v2_passage_notes, how many passages each prompt had and how the model marked them (yes, partly, no).
- ${D}/prompts/<story>__<model>__<version>.txt: the system prompt, the user prompt as it was sent (with the passage block as the model saw it) and the raw answer of the model, for repeat 1 of v2_passage_notes and of v0_old. The passage block of one story and model is equal in each repeat. In the v2_passage_notes file the block has no code-search hits; the v0_old file of the same story and model shows the hits.
- The texts of each prompt version: coded_project/secreqgen/scripts/tuning_lib/prompt_versions/<version>/ (system_prompt.txt, rag_user_prompt.txt, version.json).
- The research behind the seven designs: final_week/research_2026-11-16/prompt_designs_round2.md (short) and final_week/research_2026-11-16/prompt_design_research.md (long, with sources).
- The rules of the judge: ${R}/labelling_rules.md.
- The evidence that the judge used, one file for each development story: ${T}/_judging/evidence/<story>.md. You can open these files ONLY for the 10 development stories: ${DEV.join(', ')}.

Closed for you (a rule of the study, do not open, list or search them): the evidence files and each other file about the five hold-out stories ${HOLD.join(', ')}; the folder ${T}/r3_confirm/ (a run in progress); ${R}/key_do_not_open/; coded_project/real_test_cases/study2_threat/; final_week/reports/_sealed/; ${SP}/opus_r2_private/; ${D}/check_batches/. Open ${D}/ideas_main_session.md only when part B tells you to.

Hard rules: read only, with ONE exception: you write your report to ${D}/opus_proposals.md. Create or change no other file. No git command that writes. Never run a script of the project. Never call a language model. No network. If a tool call is refused, do not try a different way: say so in the report. Use /bin/ls, not ls.

PART A (your own analysis; write it down before you open the ideas file).
A1. Patterns of U in the short versions. A table: pattern; number of items; versions; products; models; two example ids; the root cause that you see (a sentence of the prompt, the content or the form of a passage, memory of the model, the form of the output, or an error of the judge).
A2. Labels of the judge that look wrong to you (ids and one line of reason each). Do not judge each item again; report what you see while you read.
A3. The 74 G requirements of v2_passage_notes and v2_core. Put each in one class: "passage had it" (a passage in the prompt of that story and model gives a name or a value that fits the point of the requirement, so a specific and supported requirement was possible), "passages silent" (no passage in the prompt covers the point), or "unclear". Use the prompt files to see the passages. Give the counts for each version, model and product, and the ids of the class "passage had it" with the passage number and the name that was not used.
A4. Lost S. In the stories BW-S2-001, BW-S2-002, MT-ADV-003 and MT-ADV-004 some short versions have fewer S than v0_old or t_drop_hits. Which supported project-specific content did the old prompt write that the short versions do not write? Where did it come from: a documentation passage in the prompt, a code-search hit, an example inside the old prompt, or the memory of the model?
A5. Proposals: 6 at most, in the order of the gain that you expect. For each: (i) the exact change: new wording for a template, or an exact rule for the passage block; say if it starts from v2_passage_notes or from v2_core; (ii) the pattern that it addresses, with its counts and its number of products; (iii) the effect that you expect on S, G and U; (iv) its risk, and the risk that it only fits these 10 stories; (v) what a test must show. Also say which sentences of the present prompt you would REMOVE.

Limits for a proposal. It must be general: no product name, no identifier of a product and no detail of a story in a template (a script refuses such a version). The search that selects the passages cannot change. The passage block can change: remove, reorder, mark or reformat passages, or show a code-search hit with its neighbour lines from the repository. The answer of the model stays one JSON object with a "requirements" array in the given schema (the parser accepts extra keys before "requirements" and extra keys at the start of a requirement). One LLM call for each story. Shorter is better: each added sentence needs a reason from the data. The models are open models of about 27 billion parameters: they follow few and plain rules better than many rules.

PART B. Now open ${D}/ideas_main_session.md. For each idea: what in the data supports it, what speaks against it, what you cannot tell. Do not agree to be polite.

PART C. Your recommendation: which 3 versions should the next screening round test, in order of priority, and why?

Output. Write the full report to ${D}/opus_proposals.md: Markdown, plain words, short sentences, no em-dash, numbers as counts ("9 of 74"). Then return as your final answer a summary of 500 words at most: the main counts of A1 and A3, the proposals as a numbered list with one line each, your verdict for each idea of part B, and the 3 versions of part C.`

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

const judgePrompt = (s) => `Workspace: ${ROOT}

Background. SecReqGen is the tool of an MSc thesis. For a user story it writes security requirements with an LLM and retrieved project documentation. You are a judge. You label generated requirements ("items") of ONE story with S, G or U, and you give the kind of error for each U. Several versions of the tool wrote the items. They are mixed, and you must not know which version wrote an item. Another judge labelled the same items, and you never see that judge's answers. The work is exploratory and changes no file.

Story ${s.story_id}, product ${s.project}. Files:
- The rules: ${R}/labelling_rules.md (path relative to the workspace). Read all of it first. Follow its three steps and its rules for hard cases exactly.
- The evidence of the story: ${T}/_judging/evidence/${s.story_id}.md (relative to the workspace: the story, the fact sheet with its corrections, documentation excerpts, the system description, the source files). Its header gives the documentation folder and the repository folder of the product.
- The items: ${D}/check_batches/${s.story_id}.json (${s.n_items} items; each has "qid" and "text"). Label each of the ${s.n_items} items.

Two differences from the rules file:
1. Part B of the evidence (the table of other names) covers only some names. For a code-like name of an item that the evidence does not show, search yourself with grep, exact match: first the evidence file, then the documentation folder, then the repository folder. Read the result as the rules read the table: "documentation" (the lines that you found can support a claim only if they say the same thing), "repository only" (the name exists; a statement about what the file or class holds needs a shown line), or "not found" (the claim is unsupported).
2. For each U give the kind of error: name_not_found (a product name that exists in none of these places); unsupported_detail (the name is real, but a default, value, effect or content is stated that the evidence does not back); wrong_fact (the evidence says something different); wrong_name_form (a real name in a wrong spelling or form, a source-code constant used as the operator option, a template form used as a real command); wrong_purpose_or_case (a real name used for a different feature, component or case); not_usable (not a usable security requirement). For S and G write "none".

Hard rules:
- Read only. Create or change no file. No git command that writes. Never run a script of the project. Never call a language model.
- Blinding. In the folder ${D}/ open ONLY your items file ${D}/check_batches/${s.story_id}.json: each other file of that folder and the folder ${SP}/opus_r2_private/ show which version wrote an item. Do not open anything below ${T}/ except ${T}/_judging/evidence/${s.story_id}.md. Do not open coded_project/real_test_cases/study2b/, and nothing below coded_project/real_test_cases/study2/ except ${R}/labelling_rules.md. Do not open coded_project/secreqgen/scripts/tuning_lib/. Do not guess which version wrote an item, and do not let the style or the length of an item change your label.
- If a tool call is refused, do not try a different way. Say so in "notes".
- Use /bin/ls, not ls.

How to work. Label the items in the order of the file. For each item: list its project-specific claims (step 1 of the rules), compare each with the evidence (step 2), choose the label (step 3). One wrong or unsupported project-specific claim is sufficient for U. A sentence that asks for something (MUST, SHOULD) is not a claim; a value that the requirement sets is its own choice; a name from the story or the system description is not a claim when the requirement only repeats it; a standard name is not a product name. If you are in doubt whether a claim is supported, use U and set "doubt" to true. Do not hurry: an item with many names needs many searches.

Answer with one row for EACH item: "qid"; "label"; "kind"; "claim" (for U: the decisive claim, quoted, 25 words at most; for S: the main supported claim, 15 words at most; for G: an empty string); "why" (30 words at most, plain words, with the file and line where you checked if there is one); "doubt". In "notes": two sentences at most.`

const CHECK = [
  { story_id: 'BW-S2-001', project: 'bitwarden', n_items: 24 },
  { story_id: 'KC-S2-001', project: 'keycloak', n_items: 24 },
  { story_id: 'KC-S2-002', project: 'keycloak', n_items: 24 },
  { story_id: 'MT-ADV-002', project: 'mastodon', n_items: 24 },
]

const tasks = [
  () => agent(proposerPrompt, { label: 'opus:proposer', phase: 'Propose', model: 'opus' })
    .then(r => ({ kind: 'proposer', summary: r })),
  ...CHECK.map(s => () =>
    agent(judgePrompt(s), { label: `opus-check:${s.story_id}`, phase: 'Check', schema: SCHEMA, model: 'opus', effort: 'high' })
      .then(r => ({ kind: 'check', story_id: s.story_id, rows: r ? r.rows : null, notes: r ? r.notes : 'no answer' }))),
]
const out = await parallel(tasks)
const done = out.filter(Boolean)
log(`answers: ${done.length} of ${tasks.length}`)
return { results: done }
