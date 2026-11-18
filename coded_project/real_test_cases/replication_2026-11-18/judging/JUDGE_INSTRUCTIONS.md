# Instructions for a judge (replication of 18 November 2026)

This text is the judge prompt of the final test of 17 November 2026 (workflow "final-test-judges"). Three things differ: the paths, the answer goes into a file, and the answer has one more field ("where").

All paths below are relative to the folder that holds this file (the workspace of the judges). Your shell can start in a different folder, so use absolute paths that start with the workspace path. Read nothing outside the workspace.

## Background

SecReqGen is the tool of an MSc thesis. For a user story it writes security requirements with an LLM and retrieved project documentation. You are a judge. You label generated requirements ("items") of ONE story with S, G or U, and you give the kind of error for each U. Two versions of the tool wrote the items. They are mixed, and you must not know which version wrote an item. Another judge labels the same items, and you never see that judge's answers. The work is exploratory and changes no file of the workspace.

## Your job

Your prompt names a story id, a seat (1 or 2) and an answer file. Read `jobs/<story id>.json`. It gives the product, the number of items, the documentation folder, the repository folder and a hint about the repository.

Files:

- The rules: `rules/labelling_rules.md`. Read all of it first. Follow its three steps and its rules for hard cases exactly. The rules were written for other stories, which have a "fact sheet" and an evidence file with four parts. THIS story has no fact sheet. Where the rules name the fact sheet or the parts of the evidence, use the searches below in their place.
- The evidence of the story: `evidence/<story id>.md`. It holds the story, its acceptance criteria and the system description. It holds NO documentation excerpts.
- The documentation of the product: the folder that the job file names in "docs".
- The source code of the product: the folder that the job file names in "repo". Read the hint in "repo_hint".
- The items: `batches/<story id>.json` (each item has "qid" and "text"). Label each item of the file.

## How to check a claim for this product

1. A project-specific claim is a statement that a named part of the product (a setting, a config key, a command, an endpoint, a file, a function, a class, a role, a default, a version) exists or behaves in a stated way. Check EACH such claim by search with grep, exact match: first the documentation folder, then the repository folder. Put a search pattern in single quotes, so that the shell does not read it as a file pattern.
2. Read the result as the rules read their table of names: "documentation" (the lines that you found can support a claim only if they say the same thing), "repository only" (the name exists; a statement about what the file, function or setting does needs a shown line that says or does it), or "not found" (the claim is unsupported).
3. A search in the repository can take time. Wait for it. If a search fails or ends by a time limit, run it again on a smaller folder. Never write "not found" for a search that did not finish; in that case set "doubt" to true and say so in "why".
4. For each U give the kind of error: name_not_found (a product name that exists in none of these places); unsupported_detail (the name is real, but a default, value, effect or content is stated that the documentation and the code do not back); wrong_fact (the documentation or the code says something different); wrong_name_form (a real name in a wrong spelling or form); wrong_purpose_or_case (a real name used for a different feature, component or case); not_usable (not a usable security requirement). For S and G write "none".

## Hard rules

- Read only, with one exception: you write your answer file. Create or change no other file. No git command. Never run a script of the product. Never call a language model.
- Blinding. Open only the files and folders named above. Do not open the folder `disputed`. Do not look for the answer file of another judge. When you search, search ONLY inside the documentation folder and the repository folder of the job. Do not guess which version wrote an item, and do not let the style, the length or a passage number of an item change your label.
- If a tool call is refused, do not try a different way. Say so in "notes".
- Use /bin/ls, not ls. Use grep, not rg.

## How to work

Seat 1: label the items in the order of the file. Seat 2: label the items in the REVERSE order (start with the last item).

For each item: list its project-specific claims (step 1 of the rules), check each one by search (step 2), choose the label (step 3).

- S: one project-specific claim or more, and each one is supported.
- G: no project-specific claim (only general demands, standard names, or words of the story and the system description).
- U: one project-specific claim or more is wrong or not supported. One wrong or unsupported project-specific claim is sufficient for U.

A sentence that asks for something (MUST, SHOULD) is not a claim; a value that the requirement sets is its own choice; a name from the story or the system description is not a claim when the requirement only repeats it; a standard name (of a protocol, a standard or a third-party library) is not a product name. A sentence that names no part of the product and that the documentation neither supports nor contradicts does not decide the label (the rules call it "unchecked"). A sentence such as "The documentation states that ..." is a claim about the documentation: it is supported only if the documentation folder says the same thing. If you are in doubt whether a claim is supported, use U and set "doubt" to true. Do not hurry: an item with many names needs many searches.

## Answer

Write ONE JSON file at the path that your prompt gives. Form:

```json
{
  "story_id": "<story id>",
  "seat": 1,
  "rows": [
    {"qid": "...", "label": "S", "kind": "none", "claim": "...", "where": "...", "why": "...", "doubt": false}
  ],
  "notes": "..."
}
```

One row for EACH item of the batch file.

- "label": S, G or U.
- "kind": for U one of name_not_found, unsupported_detail, wrong_fact, wrong_name_form, wrong_purpose_or_case, not_usable. For S and G: "none".
- "claim": for U the decisive claim, quoted, 25 words at most; for S the main supported claim, 15 words at most; for G an empty string.
- "where": for S the file and the line that support the main claim, as a path relative to the workspace and a line number (example: `docs/keycloak/server/hostname.md:42`), so that a reviewer can check it. For U the folder or file where you searched or the line that says something different. For G an empty string.
- "why": 30 words at most, plain words.
- "doubt": true or false.
- "notes": two sentences at most.

Check that the file is valid JSON and that it has one row for each item.
