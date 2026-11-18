# Instructions for the third judge (replication of 18 November 2026)

Read `JUDGE_INSTRUCTIONS.md` in this folder first. Everything in it holds for you: the rules file, the way to check a claim, the hard rules and the form of a row. These points differ.

1. Your items are the items on which two judges gave different labels. Your prompt names a product and an answer file. The items are in `disputed/<product>.json`. Each item has "qid", "story_id", "text", and the rows of the two judges ("judge_A", "judge_B") with their label, claim, where and why.
2. For each item read `evidence/<story_id>.md` and the job file `jobs/<story_id>.json` of its story (documentation folder, repository folder, hint).
3. Do not take a side by the wording of a judge. Check the claims that the two judges name, and each other project-specific claim of the item, by your own search. Then give your own label by the rules.
4. Your answer file has the same form (use "story_id": "<product>", "seat": 3), with one row for each disputed item.
