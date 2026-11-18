# Rules for the story writers (replication of 18 November 2026)

Fixed on 18 November 2026, before the first candidate was read by a writer.

## What you get

1. `stories/candidates/<product>.json`: real feature requests from the public tracker of the project, in a random order that a script fixed. Each has `order`, `id`, `url`, `title`, `created` and `first_post` (the text of the first post only).
2. `stories/earlier_titles/<product>.json`: the titles and story sentences of the stories that earlier experiments used for this product.

You read these two files and this rules file. You read nothing else: no documentation, no source code, no web page, no other file of the workspace. You do not use what you remember about the product or about how the project later built the feature.

## Screening

Go through the candidates in the given order, from `order` 1. Decide each one: accept or reject. Stop when you have accepted five. Do not look at later candidates. Do not go back and change an earlier decision because a later candidate is better.

Accept a candidate only if each point is true:

- E1. It asks for a new or changed behaviour of the product (a feature or an enhancement). Reject a bug report, a question, a task about code structure, tests, build, documentation or translation, and a list of many unrelated requests.
- E2. The behaviour belongs to the product itself (the server or web application of the project). Reject a request about a separate client application, a browser extension, a mobile app, a plugin of a third party, or a hosting service.
- E3. The request has a security aspect: authentication, authorization, sessions, secrets, exposure of data, audit records, abuse prevention, or input from a party that is not trusted.
- E4. The first post says what is wanted clearly enough to write a story and three to five acceptance criteria from it alone.
- E5. It is not the same feature as an earlier accepted candidate, and not the same feature as a story in the earlier titles.

Record one decision for each candidate that you read, with the first point that failed (`E1` to `E5`) or `ok`, and a reason of 25 words at most.

## Writing a story

For each accepted candidate write:

- `title`: 8 words at most.
- `story`: one sentence, "As a <role>, I want <capability> so that <benefit>."
- `acceptance_criteria`: three to five short lines (20 words at most each). Each line says a behaviour that the requester asked for, in a form that a tester can observe.

Rules for the text:

- Use only what the first post says. Add no behaviour that the requester did not ask for.
- Do not add security controls. The tool under test must find the security requirements itself. A criterion can name a security behaviour only when the requester asked for it.
- Keep names of product features, settings and screens as the requester wrote them. Leave out names of classes, functions, files, database tables and code paths, and leave out a proposed implementation.
- Leave out anything about how or when the project answered the request (a fix, a pull request, a version, a workaround).
- Plain English. No name of a person.

## Output

Write one file, `stories/screening/<product>.json`:

```json
{
  "product": "<product>",
  "decisions": [
    {"order": 1, "id": "<candidate id>", "decision": "accept" or "reject", "point": "ok" or "E1".."E5", "reason": "..."}
  ],
  "stories": [
    {"id": "<PREFIX>-RP-001", "title": "...", "story": "...", "acceptance_criteria": ["...", "..."],
     "source_id": "<candidate id>", "source_url": "<url>", "source_title": "<title of the request>", "source_created": "<date>"}
  ]
}
```

Story ids count from 001 in the order of acceptance. If the candidates end before you have five, write the stories that you have and say so in your answer.
