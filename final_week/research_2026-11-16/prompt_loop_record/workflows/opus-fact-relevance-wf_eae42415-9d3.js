export const meta = {
  name: 'opus-fact-relevance',
  description: 'Round 4 of the prompt loop: four Opus judges check on 80 requirements if the documented fact that a requirement cites is in the passage and supports the point of the requirement',
  phases: [
    { title: 'Check', detail: 'four Opus judges, one for each group of stories', model: 'opus' },
  ],
}

const SP = '/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab'
const D = `${SP}/opus_r4`

const ROW = {
  type: 'object',
  properties: {
    id: { type: 'string' },
    cited_fact: { type: 'string' },
    fact_in_passage: { type: 'string', enum: ['yes', 'partly', 'no'] },
    supports_requirement: { type: 'string', enum: ['direct', 'loose', 'none'] },
    requirement_uses_fact: { type: 'string', enum: ['yes', 'no'] },
    note: { type: 'string' },
  },
  required: ['id', 'cited_fact', 'fact_in_passage', 'supports_requirement', 'requirement_uses_fact', 'note'],
}
const SCHEMA = { type: 'object', properties: { rows: { type: 'array', items: ROW }, notes: { type: 'string' } }, required: ['rows', 'notes'] }

const prompt = (g) => `Background. SecReqGen is the tool of an MSc thesis. For a user story it writes security requirements with an LLM. The LLM gets numbered passages of the product documentation (and sometimes a passage with lines of source code). A new instruction asks the LLM to write, in the rationale of a requirement, the documented fact that the requirement uses, with the number of its passage, for example "The documentation states that ... (passage 3)." A first judge gives such a requirement the label "specific and supported" when the fact is true. That judge does not test if the fact has anything to do with the requirement. You make this second test. The work is exploratory and changes no file.

Your files (a scratch folder):
- Items: ${D}/items_${g.group}.json. It holds ${g.n} items. Each item has "id", "story_id", "block_file" and "text" (one generated requirement: title, description, rationale, acceptance criteria, implementation notes).
- For each item, the file ${D}/blocks/<block_file> holds what the LLM saw for that answer: the numbered passages (each starts with "### [n]") and after them the user story with its acceptance criteria. Read the block file of an item before you judge the item. Several items share a block file.

For EACH of the ${g.n} items give:
1. "cited_fact": the fact that the rationale gives with a passage number, in 25 words at most. If the rationale gives several, take the one that matters most for this requirement.
2. "fact_in_passage":
   - "yes": the cited passage states this fact.
   - "partly": the passage states only a part of it, or a different passage of the block states it and not the cited one, or the rationale makes the passage say a little more than it says.
   - "no": no passage of the block states it, or the passage says something different.
3. "supports_requirement": does this fact give a ground for what THIS requirement demands?
   - "direct": the requirement applies, enforces, protects or builds on exactly what the fact describes (the same mechanism, setting, component or rule).
   - "loose": the fact is about the same general topic, but it gives no ground for this demand. The demand comes from the story or from general practice, and the fact only stands beside it.
   - "none": the fact is about a different thing.
4. "requirement_uses_fact": "yes" if the description, the acceptance criteria or the implementation notes of the requirement also use the names or the values of the fact, so that the requirement itself is specific to the product. "no" if the fact stands only in the rationale and the other fields are general.
5. "note": 25 words at most, plain words: the reason for your answers 2 and 3.

How to judge. Be strict and fair. A true fact is not sufficient for "direct". Ask: if a developer reads this requirement, does the cited fact tell them why this demand holds for this product, or where it applies? If yes, "direct". If the fact could be removed and the demand would lose nothing, "loose". Do not guess which version of the tool wrote an item, and do not let the length or the style of an item change your answer. Judge each item alone.

Hard rules: Read only. Open only your items file and the block files that it names. Do not open another file of the folder ${D}/ and nothing in ${SP}/opus_r4_private/. Create or change no file. Never run a script of a project. Never call a language model. No network. If a tool call is refused, do not try a different way: say so in "notes". Use /bin/ls, not ls.

Answer with one row for each item, in the order of the items file. In "notes": two sentences at most.`

const GROUPS = [
  { group: 'bw', n: 24 },
  { group: 'kc_a', n: 16 },
  { group: 'kc_b', n: 16 },
  { group: 'mt', n: 24 },
]
phase('Check')
const out = await parallel(GROUPS.map(g => () =>
  agent(prompt(g), { label: `opus-relevance:${g.group}`, phase: 'Check', schema: SCHEMA, model: 'opus', effort: 'high' })
    .then(r => ({ group: g.group, rows: r ? r.rows : null, notes: r ? r.notes : 'no answer' }))
))
const done = out.filter(Boolean)
log(`answers: ${done.filter(x => x.rows).length} of ${GROUPS.length}; rows: ${done.reduce((n, x) => n + (x.rows ? x.rows.length : 0), 0)}`)
return { results: done }
