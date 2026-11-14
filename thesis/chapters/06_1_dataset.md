## Evaluation dataset

The evaluation uses two datasets. The dataset of May 2026 has an answer key for each story. The dataset of Study 2 has a fact sheet for each story. The registered plan of 3 January 2026 named {{lit:25}} user stories from OWASP Juice Shop and {{lit:15}} or more synthetic high-risk stories. The delivered work used stories from open-source projects instead.

### The dataset of May 2026

The May dataset covers {{n:fact.may.n_projects}} open-source projects. Mastodon is a federated social network, and Keycloak is an identity and access management server. Bitwarden is a password manager, GitLab is a platform for source code and software delivery, and Mattermost is a chat platform for teams. Each project has user stories (`user_stories.json`), an answer key (`ground_truth.json`) and a documentation folder. It also has a short system description that each prompt receives (`system_context.yaml`, Section 4.4). The ingestion step reads only the Markdown files of that folder. The code-search agent also searches a copy of the source repository (Section 4.7).

{{tbl:may-dataset}} gives the counts for each project. On 20 May 2026, after the audit, the GitLab and Mattermost folders were enriched from the public documentation of the two projects. Before that, they held one and two files.

| Project | Stories | Ground-truth requirements | Markdown documentation files | Licence of the source repository |
|---|---|---|---|---|
| Mastodon | {{n:fact.may.mastodon.n_stories}} | {{n:fact.may.mastodon.n_ground_truth}} | {{n:fact.may.mastodon.docs_md_files}} | GNU AGPL v3 |
| Keycloak | {{n:fact.may.keycloak.n_stories}} | {{n:fact.may.keycloak.n_ground_truth}} | {{n:fact.may.keycloak.docs_md_files}} | Apache License 2.0 |
| Bitwarden | {{n:fact.may.bitwarden.n_stories}} | {{n:fact.may.bitwarden.n_ground_truth}} | {{n:fact.may.bitwarden.docs_md_files}} | GNU AGPL v3, with some parts under the Bitwarden License v1 |
| GitLab | {{n:fact.may.gitlab.n_stories}} | {{n:fact.may.gitlab.n_ground_truth}} | {{n:fact.may.gitlab.docs_md_files}} | MIT (Expat), with the `doc/` folder under CC BY-SA 4.0 and the `ee/` folder under its own licence |
| Mattermost | {{n:fact.may.mattermost.n_stories}} | {{n:fact.may.mattermost.n_ground_truth}} | {{n:fact.may.mattermost.docs_md_files}} | GNU AGPL v3 or a commercial licence; some folders under Apache License 2.0 |
| Total | {{n:fact.may.n_stories}} | {{n:fact.may.n_ground_truth}} | | |

: {{tbl:may-dataset}}: The dataset of May 2026: stories, ground-truth requirements and documentation files for each project.

In {{tbl:may-dataset}}, AGPL is the GNU Affero General Public License, and CC BY-SA is the Creative Commons Attribution-ShareAlike licence. The Markdown files of Study 2 are the same files.

An AI (artificial intelligence) model wrote the ground truth of the {{n:fact.may.n_stories}} May stories. Each story has {{n:fact.may.gt_per_story_min}} to {{n:fact.may.gt_per_story_max}} requirements. So the May F1 score compares the output of an AI with an answer key that an AI wrote. F1 is the harmonic mean of precision and recall. Each ground-truth file names its sources, for example CVE (Common Vulnerabilities and Exposures) entries and OWASP ASVS. OWASP ASVS is the Application Security Verification Standard of the Open Worldwide Application Security Project. Such a key is small. Section 6.2 explains what this means for the F1 score.

### The dataset of Study 2

Study 2 uses {{n:fact.study2.n_stories}} user stories in {{n:fact.study2.n_projects}} projects: Mastodon, Keycloak and Bitwarden, with {{n:fact.study2.mastodon.n_stories}} stories each. The stories were written so that a correct answer needs the documentation. A good requirement names a documented setting of the project, for example a configuration key, a command-line option or a class name. The story texts avoid these names on purpose.

Each story has a fact sheet. Its identifiers are the project-specific names that the documentation gives for the story, and the primary automated outcome counts them (Section 6.5). Its generic terms are standard names that a model can write from its training data, and the outcome does not score them. Its facts are the documented behaviour that a correct requirement can rely on, for the AI raters of part 2 of the review (Section 6.6). It also names its source files.

An AI assistant drafted the Keycloak and Bitwarden stories and fact sheets on 2 November 2026, before the study ran. It used the same documentation that the retriever indexes. So the scoring key and the supplied documentation share one source (Section 6.8). The Mastodon stories are the stories of the probe of May 2026 (Section 6.4). Their fact sheets come from the May ground truth and the vocabulary of lab notebook sections 11 and 12. So for Mastodon, Study 2 re-uses the probe stories and is not an independent replication.

{{tbl:s2-sheets}} gives the size of the fact sheets. Appendix B lists the stories and their fact sheets.

| Project | Stories | Identifiers | Generic terms | Facts | Markdown documentation files |
|---|---|---|---|---|---|
| Mastodon | {{n:fact.study2.mastodon.n_stories}} | {{n:fact.study2.mastodon.n_identifiers}} | {{n:fact.study2.mastodon.n_generic_terms}} | {{n:fact.study2.mastodon.n_facts}} | {{n:fact.study2.mastodon.docs_md_files}} |
| Keycloak | {{n:fact.study2.keycloak.n_stories}} | {{n:fact.study2.keycloak.n_identifiers}} | {{n:fact.study2.keycloak.n_generic_terms}} | {{n:fact.study2.keycloak.n_facts}} | {{n:fact.study2.keycloak.docs_md_files}} |
| Bitwarden | {{n:fact.study2.bitwarden.n_stories}} | {{n:fact.study2.bitwarden.n_identifiers}} | {{n:fact.study2.bitwarden.n_generic_terms}} | {{n:fact.study2.bitwarden.n_facts}} | {{n:fact.study2.bitwarden.docs_md_files}} |
| Total | {{n:fact.study2.n_stories}} | {{n:fact.study2.n_identifiers}} | {{n:fact.study2.n_generic_terms}} | {{n:fact.study2.n_facts}} | |

: {{tbl:s2-sheets}}: The dataset of Study 2: stories and the parts of their fact sheets for each project.

### The check of the fact sheets

The registration of Study 2 said that the author would check the Keycloak and Bitwarden fact sheets against the documentation before the run. This did not happen, and the stories ran while their status was "DRAFT". The check came on 14 November 2026, after the results of Study 2 were read. The author could not check the technical content himself. At his request, two models checked: GPT-6 Astra (an OpenAI model, used through the Codex tool) and Gemini 4 Argon. They checked the {{lit:10}} Keycloak and Bitwarden stories and proposed corrections. Then two Claude verifiers (Opus and Sonnet) checked all {{n:fact.study2.n_stories}} stories against the documentation, each on its own. They judged each proposal, and they searched for more errors. A Claude Opus arbiter decided each point on which the two verifiers did not agree.

The check accepted {{n:fact.storycheck.accepted}} corrections and did not accept {{n:fact.storycheck.rejected}}. Of the corrections that GPT and Gemini proposed, {{n:fact.storycheck.proposed_accepted}} were accepted and {{n:fact.storycheck.proposed_rejected}} were not. The Claude check found {{n:fact.storycheck.new_accepted}} more corrections that were accepted. {{tbl:story-check}} gives the accepted corrections for each error code.

| Code | Meaning | Accepted corrections |
|---|---|---|
| E1 | A name on the fact sheet is not in the documentation, or it is not a name of the project. | {{n:fact.storycheck.e1}} |
| E2 | A name on the fact sheet is a standard name that a model can write with no documentation. | {{n:fact.storycheck.e2}} |
| E3 | A name that the fact sheet lists as a generic term is a name of the project. | {{n:fact.storycheck.e3}} |
| E4 | A fact, or a part of the story, differs from the documentation or says more than it. | {{n:fact.storycheck.e4}} |
| E5 | The story text contains an identifier of the fact sheet. | {{n:fact.storycheck.e5}} |
| E6 | The story needs the documentation only in part: a good answer is possible without it. | {{n:fact.storycheck.e6}} |

: {{tbl:story-check}}: The accepted corrections to the fact sheets of Study 2, by error code.

The summary of the check names the Mastodon fact sheets as having the most serious faults. Several of their facts are not in the Mastodon documentation, because an AI wrote them from an earlier answer key. The author approved the list of corrections as a whole on 14 November 2026. He did not verify its technical content.

The stories and fact sheets did not change, because they are the scoring key of a finished study. Their SHA-256 hashes (file fingerprints) match the run manifests. No story ran again, although the lab notebook had promised a new run for each changed story. The corrected key gives a second score, the sensitivity row V4 (Section 6.5). In that key, names with code E1 or E2 give no credit, and names with code E3 give credit. The key as run stays primary. The sheet of part 2 of the review shows the corrections of codes E1 to E4 below each fact sheet (Section 6.6).

This check is a limit of the study. The scoring key of Study 2 rests on fact sheets that an AI wrote and that AI models checked. No human expert checked them. Each Study 2 verdict also gives the number of stories with code E6 ({{n:fact.storycheck.e6_stories}}).

### Data and ethics

All sources are public: the documentation and the source code of the open-source projects above. {{tbl:may-dataset}} gives the licence of each source repository, as its licence file states it. The thesis states a licence for a documentation source only where it could check one.

- The Keycloak documentation comes from the `docs/documentation` folder of the Keycloak repository. That folder holds an Apache License 2.0 file.
- The GitLab documentation comes from the `doc/` folder of the GitLab repository. The licence file of the repository puts that folder under CC BY-SA 4.0.
- The Mattermost, Mastodon and Bitwarden documentation come from separate documentation repositories. Their public repository pages show these statements. Mattermost: a README that names CC BY-NC-SA 3.0, and a label that says BSD-3-Clause. Mastodon: the label GFDL-1.3. Bitwarden: a README that puts the `docs` folder under CC BY-NC-ND. The thesis did not check these statements file by file, and it did not check which file came from which repository.

The files serve only as inputs to the experiments, and the thesis quotes short excerpts with their source.

The work uses no personal data. The stories describe features of the products, not real users. The code-search agent reads only source files, selected by their file extension, and not the commit history.

The generator calls of the experiments went to Ollama, the local model server. The client reads the setting `OLLAMA_HOST` and otherwise uses `localhost`. No record stores the value of that setting. The records still point to local runs. The Study 2 notebook entry says the run took place on the author's laptop (an Apple M4 Max). The plan for a cloud GPU stopped before any GPU existed (`docs/vultr_migration.md`). The `host` field of the Study 2 manifests is only the name of the machine that ran the script. The May records hold no host name. So the thesis says that the generators ran locally, as far as the records show. Two other steps sent material to external AI services. For the check of the fact sheets, GPT, Gemini and Claude received the stories, the fact sheets and the public documentation. For the blinded review, the two AI raters (Gemini 4 Argon and GPT) receive the rules of both parts, the {{lit:60}} sampled requirements with their tables of names, the stories and the fact sheets with their corrections. For part 2 they also receive the system descriptions, excerpts of the public documentation and the source files of each story (Section 6.6). The messages to the AI raters of the review hold no name and no personal data. But the command tools that call GPT and Gemini add their own system text to each call, and that text can hold the name of the local user account in file paths. The same may be true for the check of the fact sheets, which used similar tools. The records do not settle this.
