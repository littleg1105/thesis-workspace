export const meta = {
  name: 'name-classification',
  description: 'Classify each code-like name of the review evidence tables as a standard name (of a language, library, framework, vendor or standard) or a name of the product: two independent classifiers for each project (Opus and Sonnet) and an Opus arbiter for each disagreement',
  phases: [
    { title: 'Classify', detail: 'Opus and Sonnet classify the names of each project independently' },
    { title: 'Arbitrate', detail: 'Opus decides each name on which the two disagree', model: 'opus' },
  ],
}

const ROOT = '/Users/georgeg/Documents/Uni Docs/Thesis'
const RV = ROOT + '/coded_project/real_test_cases/study2/review_v2'
const PROJECTS = [
  ['keycloak', 'KC-S2', 'Keycloak (an identity and access management server, written in Java on Quarkus)'],
  ['bitwarden', 'BW-S2', 'Bitwarden (a password manager; the server is written in C# on ASP.NET Core, the clients use a Rust SDK and TypeScript)'],
  ['mastodon', 'MT-ADV', 'Mastodon (a federated social network server, written in Ruby on Rails)'],
]

const COMMON = `You classify technical names for a blinded review in an MSc thesis. A stronger orchestrator model merges your return value with the return value of a second, independent agent. Your return value is data, not a message to a person.

RULES
1. Read-only. Do not create, edit or delete any file. Do not run a script of the project.
2. Open ONLY the evidence files that the task names. Never open a folder named "key_do_not_open", "results", "story_check" or "_sealed", and no records.jsonl. You do not need them.
3. Paths contain spaces: quote them. Use grep, not rg.
4. Use your general knowledge of programming languages, standard libraries, frameworks, cloud vendors, protocols and standards. You may use the web to confirm that a name belongs to a library or a standard. Send no personal data.

BACKGROUND
A tool generated security requirements for user stories of three open-source products. A script took each code-like name from the requirement texts and searched the product documentation and the product source code for it. A human rater, a junior engineer who does not know these products or their programming languages, will decide for each requirement if it uses names of the product, and if each of those names exists. He cannot tell if a name such as Net::HTTP belongs to the product or to the programming language. You tell him.

THE QUESTION FOR EACH NAME
Who defines this exact name?
- "standard": a programming language or its standard library, a third-party library or framework, a cloud vendor, an operating system, a protocol or a published standard defines this exact name. An engineer who has never seen this product can know it. Give the owner (for example "Ruby standard library", "ASP.NET Core", "AWS IAM", "OpenID Connect", "Rails").
- "product": this product defines the name (its own setting, option, command, class, file, endpoint, role, attribute), or the name is written as if it were such a name. This is also the class for a name that looks like a name of the product but that you do not know: say so in the note.
- "not_a_name": the text is not a name of anything: a placeholder (for example a word in angle brackets or in capital letters that stands for a value that the user must fill in), an example value, a path or a value that the requirement itself chose, an ordinary word, or a fragment.
The search status of the name (found in the documentation, only in the repository, not found) is in the table. It is information, not the answer: a standard name can be in the documentation of the product, and a product name can be "not found" because the requirement invented it.
`

const SCHEMA = {
  type: 'object',
  properties: {
    project: { type: 'string' },
    names: { type: 'array', items: {
      type: 'object',
      properties: {
        story_id: { type: 'string' },
        name: { type: 'string', description: 'exactly as in the first column of the table, without the backticks' },
        class: { type: 'string', enum: ['standard', 'product', 'not_a_name'] },
        owner: { type: 'string', description: 'for standard: who defines it; for product: the product; for not_a_name: empty' },
        note: { type: 'string', description: 'at most 20 words: why; say "unsure" when you are not sure' },
        confidence: { type: 'number', description: '1 (unsure) to 5 (certain)' },
      },
      required: ['story_id', 'name', 'class', 'owner', 'note', 'confidence'],
    } },
  },
  required: ['project', 'names'],
}

const ARB_SCHEMA = {
  type: 'object',
  properties: {
    project: { type: 'string' },
    decisions: { type: 'array', items: {
      type: 'object',
      properties: {
        story_id: { type: 'string' }, name: { type: 'string' },
        class: { type: 'string', enum: ['standard', 'product', 'not_a_name'] },
        owner: { type: 'string' }, reason: { type: 'string', description: 'one sentence' },
      },
      required: ['story_id', 'name', 'class', 'owner', 'reason'],
    } },
  },
  required: ['project', 'decisions'],
}

function classifyPrompt(project, prefix, about) {
  return `${COMMON}
YOUR PROJECT: ${about}.
The evidence files: "${RV}/evidence/${prefix}-001.md" to "${RV}/evidence/${prefix}-005.md" (five files; do not open the files whose names start with "practice"). In each file, part B is a table with the columns Name, Where the search found it, Lines. Read part B of all five files. You may read the shown lines and part A and part C of the same file to understand a name.

Return one entry for EACH row of the five tables (story_id is the file name without ".md"). Do not skip a row. Do not add a name that is not in a table.`
}

function arbiterPrompt(project, about, disputed) {
  return `${COMMON}
YOUR PROJECT: ${about}.
TASK: you are the arbiter. Two independent classifiers did not agree on the names below. Decide each one yourself with the question above. Do not count votes. You may read part B of the evidence file "${RV}/evidence/<story_id>.md" for the row of the name, and you may use the web to confirm an owner.

THE DISPUTED NAMES (JSON; "a" is the first classifier, "b" the second):
${JSON.stringify(disputed, null, 1)}`
}

const out = await pipeline(
  PROJECTS,
  async ([project, prefix, about]) => {
    const [a, b] = await parallel([
      () => agent(classifyPrompt(project, prefix, about), { label: `classify-A:${project}`, phase: 'Classify', model: 'opus', schema: SCHEMA }),
      () => agent(classifyPrompt(project, prefix, about), { label: `classify-B:${project}`, phase: 'Classify', model: 'sonnet', schema: SCHEMA }),
    ])
    return { a, b }
  },
  async ({ a, b }, [project, prefix, about]) => {
    const key = x => x.story_id + '|' + x.name
    const A = new Map(((a && a.names) || []).map(x => [key(x), x]))
    const B = new Map(((b && b.names) || []).map(x => [key(x), x]))
    const agreed = [], disputed = []
    for (const k of new Set([...A.keys(), ...B.keys()])) {
      const x = A.get(k), y = B.get(k)
      if (x && y && x.class === y.class) agreed.push({ story_id: x.story_id, name: x.name, class: x.class, owner: x.owner || y.owner, note: x.note, decided_by: 'both classifiers' })
      else disputed.push({ story_id: (x || y).story_id, name: (x || y).name, a: x ? { class: x.class, owner: x.owner, note: x.note } : null, b: y ? { class: y.class, owner: y.owner, note: y.note } : null })
    }
    let arb = null
    if (disputed.length) {
      arb = await agent(arbiterPrompt(project, about, disputed), { label: `arbiter:${project}`, phase: 'Arbitrate', model: 'opus', effort: 'high', schema: ARB_SCHEMA })
      for (const d of (arb && arb.decisions) || []) agreed.push({ story_id: d.story_id, name: d.name, class: d.class, owner: d.owner, note: d.reason, decided_by: 'arbiter' })
    }
    const undecided = disputed.filter(q => !((arb && arb.decisions) || []).some(d => d.story_id === q.story_id && d.name === q.name))
    return { project, n_a: A.size, n_b: B.size, names: agreed, undecided }
  }
)
const done = out.filter(Boolean)
log(`Names classified: ${done.reduce((n, r) => n + r.names.length, 0)}. Undecided: ${done.reduce((n, r) => n + r.undecided.length, 0)}.`)
return { projects: done }
