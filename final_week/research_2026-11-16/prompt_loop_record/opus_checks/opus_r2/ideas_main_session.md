# Candidate changes of the main session (open this file only after you wrote your own proposals)

These are ideas, not decisions. For each one say: what in the data supports it, what speaks against it, and what you cannot tell.

1. **Code lines with their neighbour lines.** The short versions remove each one-line code-search hit from the passage block. Idea: keep each hit, and show it with about 10 lines before and after it from the same file of the repository, so that a name comes with code that shows what it does. The search that selects the hits does not change. Observation behind it: in story MT-ADV-004 the old prompt gets more S than the short versions, and one hit of that story is the line `return unless ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true'`, which shows the default of a setting that the documentation passage does not state.

2. **One more field in each passage note.** In `v2_passage_notes` each note has "passage", "about" and "fits_story". Idea: add "gives": the names and the values of this passage that the story can use, copied exactly, or "none". Aim: fewer generic requirements where a passage that fits gives a name, and fewer names in a wrong form.

3. **Rendered template text.** The Keycloak documentation holds template markup (for example a placeholder for the product name, or a macro call in place of a command line). Idea: replace this markup in the passage block by the text that the reader of the published documentation sees (a passage change that exists already: `render_markup`).

4. **One sentence that asks for the use of a passage that fits.** Idea: add to the task "If a passage that fits gives a name or a value for a point of the story, use it in the requirement." Aim: fewer generic requirements. Risk: more wrong statements.
