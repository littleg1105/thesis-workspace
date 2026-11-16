# Study 2b: the prompt differences

This page shows each new Study 2b prompt file that differs from its registered base. The registered files are in `data/winning_prompts_idea21/`. The new files are in `data/winning_prompts_s2b/`. `scripts/check_s2b_prompts.py` checks each difference below. A second model reads this page for condition 3 of plan section 6.

## Files with no difference

These files are byte copies of the registered files.

- `rep/system_prompt.txt`, `rep/zero_shot_user_prompt.txt`, `rep/rag_user_prompt.txt`: arms A2 and B2, the drift check.
- `i0/system_prompt.txt`, `i0/zero_shot_user_prompt.txt`, `i0/rag_user_prompt.txt`: arm I0. Its change is in the passages, not in a file. The script puts the line "No project documentation was retrieved for this story." where arm B has the stored passages.
- `n1/system_prompt.txt`, `n1/zero_shot_user_prompt.txt`.

## n1/rag_user_prompt.txt (arm N1)

This file is the registered zero-shot template of arm A plus one plain block with the stored passages, in the place where arm B has its documentation block. So N1 differs from A only by the documents.

```diff
--- registered/zero_shot_user_prompt.txt
+++ n1/rag_user_prompt.txt
@@ -141,6 +141,13 @@
 ## System Context
 $system_context
 
+## Project Documentation
+The passages below come from the project's own documentation and source code.
+
+$retrieved_context
+
+---
+
 ## User Story to Analyze
 **ID:** $story_id
 **Title:** $story_title
```

## n0/system_prompt.txt (arm N0)

This file removes three parts of the registered system prompt, so that no sentence of the system prompt asks the model to use or cite the documents. S1 is the words about project documentation in the task sentence. S2 is "or provided documentation" in guideline 5. S3 is the whole GROUNDED CITATION RULE block.

```diff
--- registered/system_prompt.txt
+++ n0/system_prompt.txt
@@ -4,20 +4,14 @@
 - Cloud security (AWS, Azure, GCP)
 - Common web application vulnerabilities and mitigations
 
-Your task is to generate specific, actionable, and testable security requirements based on user stories AND the project-specific terminology that appears in the project's own documentation.
+Your task is to generate specific, actionable, and testable security requirements based on user stories.
 
 Guidelines:
 1. Be SPECIFIC - avoid generic requirements; tailor to the system context
 2. Be ACTIONABLE - each requirement should have clear implementation guidance
 3. Be TESTABLE - include acceptance criteria that can be verified
 4. PRIORITIZE correctly - critical items affect authentication, authorization, or data protection
-5. CITE sources - reference ASVS requirements, security standards, or provided documentation
+5. CITE sources - reference ASVS requirements or security standards
 6. Consider THREATS - think about who might attack this functionality and how
 
-GROUNDED CITATION RULE (CRITICAL):
-- When a "Project-Specific Tokens" list is provided, EACH requirement MUST reference at least one token from that list by its exact name (e.g., a configuration key like AUTH_PROVIDER_ATTRIBUTE_KEY, an environment variable like WORKER_UPLOAD_ALIAS_HOST, an endpoint path, a class name, or a named feature — those two example names are fictitious).
-- Do NOT paraphrase project-specific tokens into generic OWASP language. If the docs name a configuration key, cite that key by name.
-- Cite tokens only when materially relevant; do NOT enumerate tokens for the sake of it. A requirement should be about a real security concern, with the relevant token naturally appearing in its description or implementation notes.
-- If the token list is empty, generate requirements without forced citations.
-
 Always respond with valid JSON matching the specified schema.
```

## n0/rag_user_prompt.txt (arm N0)

This file is the N1 template with two more changes: line 1 (U0) and line 3 (U1). U0 removes the words "AND project-specific citation" from the heading of the examples. The design did not name U0: the second model that read this page on 14 November found the heading, and it was removed before the note went to the author. U1 removes the clause about how to cite tokens and the clause about replacing them with tokens from the project documentation, so that no sentence of the user template asks the model to cite the documents. The diff is against its registered base, the zero-shot template, so it shows the N1 block and U1.

```diff
--- registered/zero_shot_user_prompt.txt
+++ n0/rag_user_prompt.txt
@@ -1,6 +1,6 @@
-## Few-shot exemplars (anchor format, depth, ASVS mapping, AND project-specific citation)
+## Few-shot exemplars (anchor format, depth, ASVS mapping)
 
-The following two examples show the level of specificity expected, AND how to cite project-specific tokens by name. The exemplar tokens (AUTH_PROVIDER_ATTRIBUTE_KEY, WORKER_UPLOAD_BACKEND, /api/v2/session/revoke) are FICTITIOUS — they are deliberately drawn from a hypothetical project and are not from any real codebase. Do not copy their content; use them to calibrate the form, and replace them with the actual tokens from YOUR project's documentation when such documentation is provided; when none is provided, generate standard OWASP-grounded requirements in the same form.
+The following two examples show the level of specificity expected. The exemplar tokens (AUTH_PROVIDER_ATTRIBUTE_KEY, WORKER_UPLOAD_BACKEND, /api/v2/session/revoke) are FICTITIOUS — they are deliberately drawn from a hypothetical project and are not from any real codebase. Do not copy their content; use them to calibrate the form.
 
 ### Example 1
 USER STORY: User Login with SSO and 2FA
@@ -141,6 +141,13 @@
 ## System Context
 $system_context
 
+## Project Documentation
+The passages below come from the project's own documentation and source code.
+
+$retrieved_context
+
+---
+
 ## User Story to Analyze
 **ID:** $story_id
 **Title:** $story_title
```

## n0/zero_shot_user_prompt.txt

This file has the same changes U0 (line 1) and U1 (line 3). No arm sends it, because N0 uses the rag template. It is in the folder because the prompt builder silently uses a built-in default when a file is missing.

```diff
--- registered/zero_shot_user_prompt.txt
+++ n0/zero_shot_user_prompt.txt
@@ -1,6 +1,6 @@
-## Few-shot exemplars (anchor format, depth, ASVS mapping, AND project-specific citation)
+## Few-shot exemplars (anchor format, depth, ASVS mapping)
 
-The following two examples show the level of specificity expected, AND how to cite project-specific tokens by name. The exemplar tokens (AUTH_PROVIDER_ATTRIBUTE_KEY, WORKER_UPLOAD_BACKEND, /api/v2/session/revoke) are FICTITIOUS — they are deliberately drawn from a hypothetical project and are not from any real codebase. Do not copy their content; use them to calibrate the form, and replace them with the actual tokens from YOUR project's documentation when such documentation is provided; when none is provided, generate standard OWASP-grounded requirements in the same form.
+The following two examples show the level of specificity expected. The exemplar tokens (AUTH_PROVIDER_ATTRIBUTE_KEY, WORKER_UPLOAD_BACKEND, /api/v2/session/revoke) are FICTITIOUS — they are deliberately drawn from a hypothetical project and are not from any real codebase. Do not copy their content; use them to calibrate the form.
 
 ### Example 1
 USER STORY: User Login with SSO and 2FA
```

## For reference: arm B against arm N1

This is not a new file compared with its base. It shows what arm B has and N1 does not have: the "You MUST use this" heading, the "Prioritize" sentence, the GROUNDED-CITATION INSTRUCTIONS and the "FIRST, derive requirements from the security documentation" list. Line 3 also differs. In arm B it refers to a "Project-Specific Tokens" list that arm B does not get.

```diff
--- registered/rag_user_prompt.txt (arm B)
+++ n1/rag_user_prompt.txt (arm N1)
@@ -1,6 +1,6 @@
 ## Few-shot exemplars (anchor format, depth, ASVS mapping, AND project-specific citation)
 
-The following two examples show the level of specificity expected, AND how to cite project-specific tokens by name. The exemplar tokens (AUTH_PROVIDER_ATTRIBUTE_KEY, WORKER_UPLOAD_BACKEND, /api/v2/session/revoke) are FICTITIOUS — they are deliberately drawn from a hypothetical project and are not from any real codebase. Do not copy their content; use them to calibrate the form, and replace them with the actual tokens from YOUR project's documentation and the "Project-Specific Tokens" list provided below.
+The following two examples show the level of specificity expected, AND how to cite project-specific tokens by name. The exemplar tokens (AUTH_PROVIDER_ATTRIBUTE_KEY, WORKER_UPLOAD_BACKEND, /api/v2/session/revoke) are FICTITIOUS — they are deliberately drawn from a hypothetical project and are not from any real codebase. Do not copy their content; use them to calibrate the form, and replace them with the actual tokens from YOUR project's documentation when such documentation is provided; when none is provided, generate standard OWASP-grounded requirements in the same form.
 
 ### Example 1
 USER STORY: User Login with SSO and 2FA
@@ -141,9 +141,8 @@
 ## System Context
 $system_context
 
-## Project Security Documentation (CRITICAL - You MUST use this)
-The following security documentation is from the project's own documentation and standards.
-You MUST reference this documentation when generating requirements.
+## Project Documentation
+The passages below come from the project's own documentation and source code.
 
 $retrieved_context
 
@@ -159,21 +158,13 @@
 $acceptance_criteria
 
 ## Task
-Generate security requirements for this user story. Prioritize requirements that are supported by the Project Security Documentation above. Match the level of specificity, detail, and ASVS mapping shown in the two examples — do not copy their content, but copy their form.
+Generate security requirements for this user story. Match the level of specificity, detail, and ASVS mapping shown in the two examples — do not copy their content, but copy their form.
 
-GROUNDED-CITATION INSTRUCTIONS:
-1. The section labeled "## PROJECT-SPECIFIC TOKENS (CITE BY NAME)" above lists configuration keys, environment variables, endpoint paths, class names, and named features that appear in the Project Security Documentation and are relevant to this user story.
-2. EVERY requirement MUST cite AT LEAST ONE token from that list BY ITS EXACT NAME — in the title, description, acceptance criteria, or implementation notes.
-3. Do NOT paraphrase a token into a generic phrase. If the list contains "AUTH_PROVIDER_ATTRIBUTE_KEY", write "AUTH_PROVIDER_ATTRIBUTE_KEY", not "a configurable user identifier key".
-4. Cite tokens only when materially relevant; do NOT enumerate every token. Each requirement should be about a real security concern, with the relevant token appearing naturally in the requirement's prose.
-5. If the token list is empty or contains only weakly related items, fall back to standard OWASP-grounded requirements without forced citations.
-
 GENERAL INSTRUCTIONS:
-1. FIRST, derive requirements from the security documentation above - use specific parameters mentioned (iteration counts, key sizes, algorithms)
-2. THEN, supplement with OWASP ASVS best practices for any gaps not covered by the documentation
-3. When documentation mentions HOW something works, derive requirements that ensure it is implemented SECURELY
-4. Use SPECIFIC values when available (e.g., "600,000 iterations" not "sufficient iterations")
-5. Generate 4-6 requirements per user story covering: authentication, authorization, cryptography, data protection
+1. Derive requirements from the user story and system context, applying OWASP ASVS and security best practices
+2. Include specific implementation guidance for the system's technology stack
+3. Use SPECIFIC values when available (e.g., "600,000 iterations" not "sufficient iterations")
+4. Generate 4-6 requirements per user story covering: authentication, authorization, cryptography, data protection
 
 ## Output Format
 Respond with a JSON object containing a "requirements" array. Each requirement must have:
```

Note: the dashes inside the code blocks are part of the registered prompt files, quoted without change.

## What the second model found (condition 3 of plan section 6)

A Sonnet model that did not write the prompts read each new file and each difference on 14 November 2026.

- **No difference that the design does not explain.** No changed character, no white space change. The `i0` and `rep` files are byte copies of the registered files.
- **The inserted block of N1 and N0** has a heading, one sentence that says where the passages come from, the passages and a rule. The sentence is a description, not an instruction.
- **N0, before the correction:** one part still pointed to citation: the heading "Few-shot exemplars (anchor format, depth, ASVS mapping, AND project-specific citation)". It is now removed (U0). After U0, no sentence of N0 tells the model to use or cite the documents.
- **N0, parts that stay on purpose:** "Use SPECIFIC values when available" (each arm has it, arm A too), and the two examples, which cite invented settings by name (each arm has them). So N0 means "no sentence that tells the model to use or cite the documents". It does not mean "no example of citing".
- **N1** keeps the registered system prompt and line 3 of the registered template. With documents in the prompt, these parts become active. The note lists them as residue. This is the reason for N0.
- **I0** is the registered prompt of arm B with one fixed line in the place of the passages. The model gets the order to use the documentation and, in the next line, the statement that there is none. Several sentences of the template then point to text that is not there. So I0 measures "instructions with no documents". It is not a neutral prompt.
- **The stored passages** hold no part of a prompt template: no token list and no "cite by name" text. A count on the 30 stored passages found the word MUST 6 times and "you must" or "you should" 4 times, each inside the text of the product documentation.
