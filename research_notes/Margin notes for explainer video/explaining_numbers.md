# Explaining numbers to a non-specialist viewer: evidence and rules for short margin notes

Scope: short notes (10 to 25 words) in a margin column beside a diagram, in a narrated explainer video about an MSc thesis. Viewer: a junior cybersecurity engineer. Example numbers: similarity scores 0.466, 0.653, 0.727 on a 0 to 1 scale; a threshold of 0.7; a setting top_k = 5; a count "1 of 8 questions"; a fixed length "41 characters".

Source quality legend used below:
- [Full text read] means I read the paper or page myself.
- [Abstract or summary only] means I saw only an abstract, a publisher page or a search summary. Check before you quote it in the thesis.

## What helps people understand a number

### Takeaway
The best measured evidence is for "perspectives": one short added sentence that restates the number as a ratio, a rank or a familiar unit. In three experiments with over 3,200 people, this raised exact recall from about 40% to nearly 55% on one item, and people remembered "roughly half" of numbers with perspectives against "a third" without. Rounding and "x of y" counts also help, but the measured gains are smaller or less direct.

### Cited Findings

Perspective sentences (Barrio, Goldstein and Hofman 2016) [Full text read]
- Citation: Barrio, P. J., Goldstein, D. G., and Hofman, J. M. (2016). Improving comprehension of numbers in the news. Proceedings of CHI 2016, pp. 2729-2739. DOI 10.1145/2858036.2858510. [PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/05/p2729-barrio.pdf)
- A "perspective" is a short sentence that uses "ratios, ranks, and unit changes" to make a number easier to understand. The paper ran "randomized, online experiments involving over 3,200 participants" and tested recall, estimation and error detection. [Barrio et al. 2016](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/05/p2729-barrio.pdf)
- Example: "300 million firearms" restated as "about equal to 1 firearm for every person in the United States." Only 40% of people who saw the original quote recalled the number exactly; "nearly 55%" of people who saw the perspective did. [Barrio et al. 2016](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/05/p2729-barrio.pdf)
- Recall experiment (819 Mechanical Turk workers): with a perspective, "approximately 67% of responses have a log-error of 10% or less, while in the original format only 57% do." The perspective condition gave "a significant 3.2 percentage point improvement in relative log error" (p < 0.001). [Barrio et al. 2016](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/05/p2729-barrio.pdf)
- Summary of recall: "With the aid of perspectives people remember roughly half of the numbers they see, compared to a third of numbers without them." The benefit was larger than simple repetition of the quote. [Barrio et al. 2016](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/05/p2729-barrio.pdf)
- Estimation experiment: about 39% of estimates were within 10% relative log error with perspectives, against 33% without. "Perspectives reduce relative log error by 7.1 percentage points (p < .001)"; among well-informed participants the reduction was 11.8 percentage points. Perspectives also helped people reject wrong middle values by "5 to 9 percentage points." [Barrio et al. 2016](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/05/p2729-barrio.pdf)
- Error detection experiment: "an average improvement of 3.2 percentage points," up to 15 points for one quote, but a 5 point decrease for another ("7.9 billion dollar" quote). Participants said "plausible" about two thirds of the time when only half of the values were correct. [Barrio et al. 2016](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/05/p2729-barrio.pdf)
- The benefit varied by item. "300 million firearms" as "1 firearm per person" helped a lot; "7.9 billion dollars" as "$25 per person" did not. Gains were weak where people already estimated well without help. [Barrio et al. 2016](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/05/p2729-barrio.pdf)
- 76% of the perspectives that crowd workers wrote used "a percentage or multiplier." [Barrio et al. 2016](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/05/p2729-barrio.pdf)

Concrete re-expressions with familiar objects (Hullman et al. 2018) [Full text read]
- Citation: Hullman, J., Kim, Y.-S., Nguyen, F., Speers, L., and Agrawala, M. (2018). Improving Comprehension of Measurements Using Concrete Re-Expression Strategies. CHI 2018. [PDF](https://mucollective.northwestern.edu/files/2018-MeasurementsConcreteReexpressions-CHI.pdf)
- Three strategies tested: "adding familiar context, reunitization and proportional analogy." [Hullman et al. 2018](https://mucollective.northwestern.edu/files/2018-MeasurementsConcreteReexpressions-CHI.pdf)
- Estimation study (120 workers): "Adding Familiar Context" reduced mean absolute percentage error "by 0.08 (i.e., 8%; 95% CI: [5, 12])" against no re-expression. Reunitization (restating in a new unit) "did not reliably reduce error." [Hullman et al. 2018](https://mucollective.northwestern.edu/files/2018-MeasurementsConcreteReexpressions-CHI.pdf)
- Helpfulness: with Adding Familiar Context, people rated content "2.1 pts (out of 7) higher" and were "20.6 times more likely" to say the content helped. [Hullman et al. 2018](https://mucollective.northwestern.edu/files/2018-MeasurementsConcreteReexpressions-CHI.pdf)
- The paper summarises Barrio et al. as showing that re-expressions improve recall and estimation "by roughly 10 to 15%." [Hullman et al. 2018](https://mucollective.northwestern.edu/files/2018-MeasurementsConcreteReexpressions-CHI.pdf)
- Their rounding rule for multipliers: round, and if the rounding error "is greater than 5% we retain as many additional decimal places as are needed to keep error below 5%." [Hullman et al. 2018](https://mucollective.northwestern.edu/files/2018-MeasurementsConcreteReexpressions-CHI.pdf)

Rounding [Abstract or summary only]
- Nguyen, Hofman and Goldstein (2022), "Round Numbers Can Sharpen Cognition," CHI 2022: in a pre-registered randomized experiment, rounded numbers helped readers approximate the precise values, and precise numbers made them worse. The page gives no effect sizes. People wanted more precision when numbers were written as digits only ("2,500,000") than with words ("2.5 million"). [Microsoft Research page](https://www.microsoft.com/en-us/research/?p=834043)
- UK Analysis Function example: change "32.14%" to "about one-third (32%)". [Writing about data](https://analysisfunction.civilservice.gov.uk/policy-store/writing-about-data)
- ONS: "Rounding numbers can make them easier to read and compare, although this must be balanced against the loss of precision." For comparisons, round to two effective digits. "Always use the lowest level possible for the intended user." The same figure for three users: 260,000 (inquiring citizen), 264,300 (information forager), 264,337 (expert analyst). [ONS service manual: rounding](https://service-manual.ons.gov.uk/content/numbers/rounding) [Full text read]
- AP style, as summarised by Poynter: do not use more than two decimal places in text unless there are "special circumstances." [Poynter 2016](https://www.poynter.org/educators-students/2016/some-guidelines-for-rounding-off-long-numbers/) [Abstract or summary only]

"x of y" frequencies versus decimals or percentages
- Natural frequencies: a meta-analysis (McDowell and Jacobs 2017, Psychological Bulletin 143(12), 1273-1312) found that natural frequency format "increases performance rates to 24% compared to only 4%" with probability format on Bayesian reasoning tasks. Three quarters still failed in frequency format. [Weber, Binder and Krauss 2018, Frontiers in Psychology 9:1833](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.01833/full) [Secondary report of the meta-analysis]
- Spiegelhalter and colleagues report that medical students are now taught to say "out of 100 patients like you, we would expect 16 to have a heart attack or stroke in the next ten years" instead of "a 16% chance," and advise whole numbers, preferably between 1 and 100, with no decimal places. [Spiegelhalter and Gage, ICOTS9 2014](https://icots.info/icots/9/data/ICOTS9_PL2_SPIEGELHALTER.pdf); [Cambridge University Press excerpt](https://assets.cambridge.org/97813166/05899/excerpt/9781316605899_excerpt.pdf) [Abstract or summary only: the PDFs did not download, so these quotes come from search summaries]
- Caution on "1 in X": "1-in-X" ratios (for example 1 in 100) make a probability seem larger than the same value as "N in N times X" (for example 10 in 1,000). Sirota et al. 2014 pooled g = 0.42, but 3 of 5 replications were not significant. Sirota et al. 2019 (three experiments, 1,912 UK adults) found Hedges' g = -0.36 on perceived probability and OR = 1.32 on decisions. [Sirota et al. 2014, Medical Decision Making 34(4)](https://econpapers.repec.org/RePEc:sae:medema:v:34:y:2014:i:4:p:419-429); [Sirota et al. 2019, Medical Decision Making 39(1)](https://econpapers.repec.org/RePEc:sae:medema:v:39:y:2019:i:1:p:32-40) [Abstract or summary only]
- "1-in-X" was the most common format for medical probabilities on the NHS website (45.7%). [Sirota et al. 2018](https://digibug.ugr.es/handle/10481/52767) [Abstract or summary only]

Comparisons and context in official guidance [Full text read]
- Analysis Function: ask if a number is significant, for example "is a 2% rise unusual compared to previous years, other countries, or the policy target?" and "make comparisons between groups to show important differences." Their worked example turns "bottom income decile" into "One in ten full-time employees earned less than £276 per week." [Writing about data](https://analysisfunction.civilservice.gov.uk/policy-store/writing-about-data)

Heath and Starr, "Making Numbers Count" (2022) [Abstract or summary only]
- Summaries say the book recommends turning numbers into something tangible and personal, with the example of the Amazon river's water compared to the next 11 largest rivers combined. Sources disagree on how many principles the book has (Penguin says six; a summary site says four). [Penguin](https://www.penguin.co.uk/books/1120573/making-numbers-count/9781473594234.html); [summaries.com](https://summaries.com/blog/making-numbers-count); [review in Numeracy](https://digitalcommons.usf.edu/numeracy/vol16/iss1/art7)

### Inferences
- The strongest single tool for a margin note is one perspective clause. Example for "41 characters": the note can say what the 41 characters are. Per the project CLAUDE.md, 41 is the length of the fixed fallback text "No relevant security documentation found." (I counted it: 41 characters with the full stop.) That is a unit change from "a length" to "one known sentence," which is the Barrio type of perspective.
- Perspectives help most when the viewer has no feel for the number. A junior engineer has no feel for "0.466 cosine similarity," so a perspective will likely help there more than for "8 stories."
- For small, exact counts, keep "1 of 8." Do not write "12.5%": the decimal adds false precision and loses the denominator. If two counts are compared, use the same denominator ("1 of 8" against "5 of 8").
- The "1-in-X" bias is about risk judgments. "1 of 8 questions" is a literal count, so the bias is probably small here, but "1 of 8" may still feel bigger than "a few." Keep the plain count.
- For the scores, two decimals are enough: 0.47, 0.65, 0.73 (two effective digits, as ONS advises). Use three decimals only when two would hide a difference that matters, for example when a value sits within 0.005 of the threshold.

### Gaps
- I could not open the full text of Riederer, Hofman and Goldstein (2018), "To Put That in Perspective" (CHI 2018, DOI 10.1145/3173574.3174122), so I have no numbers from it. [Microsoft Research page](https://www.microsoft.com/en-us/research/?p=594019)
- No effect sizes found for Nguyen et al. (2022) on rounding; only the direction of the effect.
- The 24% against 4% natural-frequency figures come from a citing paper, not from the meta-analysis text itself.
- The Spiegelhalter quotes come from search summaries; both PDFs refused automated download.
- All evidence above is on news readers, patients or crowd workers, not on technical viewers or on video. I found no study of margin notes in explainer videos.

## How to explain a score on a bounded scale and a threshold on that scale

### Takeaway
Two experiments show that labels on a scale change how people use the number. Peters et al. (2009) added boundary lines and good/bad labels and found people used the numbers more, with the largest effect for less numerate people. Zikmund-Fisher et al. (2018, 1,618 adults) added one labelled reference point and found it lowered needless alarm about near-threshold values. So name the ends of the scale, mark the threshold with words, and say what happens on each side.

### Cited Findings

Evaluative categories (Peters et al. 2009) [Abstract or summary only]
- Citation: Peters, E., Dieckmann, N. F., Västfjäll, D., Mertz, C. K., Slovic, P. (2009). Bringing meaning to numbers: The impact of evaluative categories on decisions. Journal of Experimental Psychology: Applied, 15(3), 213-227. DOI 10.1037/a0016978. [Chalmers record](https://research.chalmers.se/en/publication/100926)
- Across four experiments, visual boundary lines plus evaluative labels (good/bad categories) improved judgments and choices. The manipulation led to more use of numeric quality information and less reliance on an irrelevant mood, among the less numerate. [Chalmers record](https://research.chalmers.se/en/publication/100926); [AMiner abstract](https://www.aminer.org/pub/53e9b62db7602d9704184e24/bringing-meaning-to-numbers-the-impact-of-evaluative-categories-on-decisions)
- A reaction-time test suggested the labels work by making feelings about the value more accessible; recall tests did not show deeper processing of the numbers. [Chalmers record](https://research.chalmers.se/en/publication/100926)

Harm anchors on a number line (Zikmund-Fisher et al. 2018) [Abstract or summary only]
- Citation: Zikmund-Fisher, B. J., et al. (2018). Effect of Harm Anchors in Visual Displays of Test Results on Patient Perceptions of Urgency About Near-Normal Values: Experimental Study. Journal of Medical Internet Research, 20(3), e98. DOI 10.2196/jmir.8889. [JMIR](https://jmir.org/2018/3/e98)
- 1,618 US adults saw number-line displays of lab results. One version added a "harm anchor" labelled "Many doctors are not concerned until here," beside the standard range. Other versions showed the standard range only, the range plus evaluative categories, or a colour gradient. [JMIR](https://jmir.org/2018/3/e98); [SMDM 2016 abstract](https://smdm.confex.com/smdm/2016bc/webprogram/Paper10381.html)
- The harm anchor significantly reduced perceived urgency of near-normal results for two of three tests (P < .001), but not generally for the third (platelets). It also "substantially reduced" the number of people who wanted to contact their doctor urgently or go to hospital. Display type did not change views of extreme results. [JMIR](https://jmir.org/2018/3/e98); [correction notice, PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12004014/)
- An earlier paper on number-line graphics for lab results: "Graphics help patients distinguish between urgent and non-urgent deviations in laboratory test results," JAMIA 2017, DOI 10.1093/jamia/ocw169. I did not get its results.

Ranges and reference lines in chart guidance [Full text read]
- Datawrapper: reference lines "highlight thresholds/benchmarks (a target, a baseline, a competitor's figure, etc.)." Range highlights can mark an acceptable span, such as "normal blood pressure, a confidence interval, etc." Ranges "usually cover a lot of space in your chart, but they're rarely the most important elements," so tone them down. [Datawrapper Academy](https://www.datawrapper.de/academy/range-highlights-and-lines)
- UK Analysis Function: "When there is a important point on a scale, such as a policy target or a relevant average, you should always include it." [Data visualisation: charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/)

Showing where typical values fall
- Barrio et al. found perspectives helped people reject implausible middle values, and that people already rejected extreme values well ("over 80% of responses correctly rejecting these values"). People had most trouble with values near the true one. [Barrio et al. 2016](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/05/p2729-barrio.pdf) [Full text read]

### Inferences
- A score on a 0 to 1 scale means nothing to a newcomer until the ends get words. Suggested anchors for cosine similarity: "0 = unrelated, 1 = same meaning." This follows the Peters labelling idea.
- The ends alone are not enough. For embedding models, real scores usually sit in a narrow band, not across 0 to 1. The note should show the band seen in this project (for example "on this corpus, real matches scored about A to B"). Fill A and B from the data; I did not check them.
- A threshold note should answer three things in order: where the line is, what happens above and below it, and what that caused here. This mirrors the harm anchor, which states a consequence ("not concerned until here"), not just a value.
- Project check needed: the project CLAUDE.md says all-mpnet-base-v2 cosine scores "never reach" 0.7 on this corpus, and that the locked threshold is now 0.4. The example score 0.727 is above 0.7. Before the video uses 0.727 as a similarity score, confirm what it measures (for example, another model, a reranker score, or a different corpus). Otherwise the video may contradict the audit story.
- Draft notes (no dashes, 10 to 25 words each; values rounded to two decimals):
  - Scale note: "Similarity runs from 0 (unrelated) to 1 (same meaning). In this project, real matches scored between A and B."
  - Score 0.466: "0.47: related text, but not a close match. It passes the new cut-off of 0.4." (Check that this is true for the case shown.)
  - Threshold 0.7: "The cut-off was 0.7. The search dropped every chunk below it. Real scores stayed below 0.7, so every search came back empty."
  - Threshold side effect: "Below the line: the chunk is thrown away. Above it: the chunk goes to the model."

### Gaps
- I could not get the exact percentages from the harm anchor study (the JMIR and PMC pages blocked automated reading).
- I found no effect sizes for Peters et al. (2009) beyond the abstract.
- I found no study on explaining similarity or confidence scores of AI systems to newcomers. The evidence is from health and news numbers.
- I did not research showing distributions (for example dot plots of all scores) as a separate topic; no source above measures it.

## How to explain a parameter or setting value (for example "top_k = 5") to a newcomer

### Takeaway
I found no study on explaining configuration values to newcomers. The best support comes from documentation style guides (say what each value does, then the default) and from the perspective research (restate the number in terms of what it causes). For "top_k = 5", say what the setting controls and what the value 5 does in plain words.

### Cited Findings
- Google developer documentation style guide, parameters: "explain what each value or range of values does, then state the default." For boolean parameters, "state what happens when the value is true and when it's false." Begin descriptions with "The" or "A" if possible. [Google developer documentation style guide](https://developers.google.com/style/api-reference-comments) [Full text read]
- UK Analysis Function: assume no technical knowledge and "explain any technical terms." Keep sentences to "up to or around 25 words." [Writing about data](https://analysisfunction.civilservice.gov.uk/policy-store/writing-about-data) [Full text read]
- Re-expressing a value with familiar context lowered estimation error by 8% (95% CI 5 to 12), while restating it in another unit alone did not reliably help. [Hullman et al. 2018](https://mucollective.northwestern.edu/files/2018-MeasurementsConcreteReexpressions-CHI.pdf) [Full text read]

### Inferences
- Do not lead with the code name. A newcomer reads "top_k" as jargon. Lead with the plain meaning, then give the code name once so the viewer can match it to the diagram: "The search keeps the 5 best-scoring text chunks (top_k = 5) and sends them to the model."
- Say what the number controls, not how it is computed. The style guide pattern (what the value does, then the default) fits a margin note well.
- If the note has room, add the trade-off in one clause. For top_k, more chunks give the model more context but also more unrelated text. This is general RAG knowledge, not a measured result from this thesis; only state an effect if the thesis measured it.
- Draft note: "top_k = 5: the search passes only the 5 best-matching chunks to the model. The rest are ignored." (18 words)

### Gaps
- No peer-reviewed study found on explaining software settings or model hyperparameters to newcomers.
- I did not check how this thesis pipeline uses top_k with the reranker (for example, 30 candidates reranked down to 5). Check the code before the note says where the 5 comes from.

## Risks: false precision, numbers without context, too many numbers

### Takeaway
Extra digits make a speaker look more confident, so false precision can mislead. Rounded numbers are remembered and approximated better. Working memory holds about four chunks, and official chart guidance caps many chart elements at four. For a short margin note, one number plus its anchor is the safe limit; two numbers only when the note compares them.

### Cited Findings
- Precision signals confidence: Jerez-Fernandez, Angulo and Oppenheimer (2014, Psychological Science) found that people judged answers with more digits as coming from more confident people, and preferred advice from more precise advisors. The authors noted this concerns perceived confidence, not true expertise. [APS summary](https://www.psychologicalscience.org/news/were-only-human/precisely-right-no-doubt-trust-me.html) [Abstract or summary only]
- A later replication (Collins and Mandel 2019, Judgment and Decision Making 14(6), 683-695) found the effect held in some conditions but reversed for low-probability accurate forecasts and disappeared for high-probability forecasts. [JDM 2019](https://dlab.sauder.ubc.ca/sjdm/journal/19/190912/jdm190912.html) [Abstract or summary only]
- Precise numbers worsened, and rounded numbers improved, readers' approximation of the true values. [Nguyen, Hofman and Goldstein 2022](https://www.microsoft.com/en-us/research/?p=834043) [Abstract or summary only]
- Working memory: Cowan (2001) argues for "a single, central capacity limit averaging about four chunks," and that Miller's "seven" was more a rough estimate than a real limit. Citation: Cowan, N. (2001). The magical number 4 in short-term memory. Behavioral and Brain Sciences, 24(1), 87-114. [PubMed](https://pubmed.ncbi.nlm.nih.gov/11515286/) [Abstract or summary only]
- UK Analysis Function chart limits: "Aim for a maximum for four lines" on a line chart; "Aim for a maximum of four categories within each stack"; "a limit of four bars per cluster"; pie value labels only "as long as the pie is limited to four categories or fewer"; gridlines "a maximum of ten." It also asks: "Am I trying to communicate too many messages within one chart?" [Data visualisation: charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/) [Full text read]
- UK Analysis Function writing guidance: "limit each paragraph to one idea or trend" and "be specific about the point you are making." [Writing about data](https://analysisfunction.civilservice.gov.uk/policy-store/writing-about-data) [Full text read]
- Numbers without context: the same guidance asks writers to compare a number with previous years, other groups or a target, and to "highlight any implications of the data." [Writing about data](https://analysisfunction.civilservice.gov.uk/policy-store/writing-about-data) [Full text read]
- Perspectives can backfire: in error detection, one perspective lowered accuracy by 5 percentage points. Perspectives also gave little gain where people already knew the rough size. [Barrio et al. 2016](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/05/p2729-barrio.pdf) [Full text read]

### Inferences
- The "four chunks" limit applies to everything the viewer holds at once: the narration, the diagram and the note. A video viewer also cannot re-read at their own pace. So aim for one new number per note, with words around it. Two numbers are fine when the note's whole point is a comparison (for example "0.65 is below the 0.7 cut-off").
- Avoid three decimals in a note unless the third digit changes the meaning. "0.466" suggests the third digit matters; "0.47" does not.
- Every number in a note needs at least one of: its scale, a comparison or its consequence. A bare "0.653" fails this test.
- Do not stack a number in the narration and a different number in the margin note at the same moment. I found no source that tests this for video, so treat it as a working rule.
- If the source of the "too many numbers" complaint is the narration script, the same rules apply there: one idea per sentence, round, and give each number an anchor.

### Gaps
- I found no study that measures how many numbers per sentence or per screen a viewer can absorb. Cowan's limit is about general short-term memory, not numbers on screen.
- I did not research multimedia learning work (for example Mayer's principles on narration plus on-screen text). That literature may give video-specific limits.
- The Jerez-Fernandez sample sizes I saw (187 and 163) come from a news article, so I left them out.

## Guidance from data-visualisation and statistics communication experts on labels, values on bars and threshold annotations

### Takeaway
Official UK guidance and Datawrapper agree: label every axis, label lines directly, put annotations close to the data they explain, always show an important point on the scale (a target or threshold), and let the title state the message. Value labels on bars are allowed but should be tested for contrast.

### Cited Findings
- Labels: "All axes, series, sectors and bars used in charts should be clearly labelled so it is clear what the graph is showing." Axis text "should always be horizontal." [Analysis Function: charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/) [Full text read]
- Direct labels: "In line charts legends can be avoided by labelling the lines directly." [Analysis Function: charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/)
- Values on bars: "Putting labels on the bars can cause issues with text contrast." and "if you want to use value labels on bars we advise you to test your approach." [Analysis Function: charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/)
- Annotations: "Use annotations if they will help to tell the story." and "Place them as close as possible to the data points of interest." [Analysis Function: charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/)
- Thresholds and targets: "When there is a important point on a scale, such as a policy target or a relevant average, you should always include it." [Analysis Function: charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/)
- Titles: "The headline title should communicate the headline message of the chart." [Analysis Function: charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/)
- Axes: breaking the numerical axis on a bar chart "is problematic and highly controversial"; "If starting the numerical axis at zero stops you from telling the story clearly, consider an alternative chart." [Analysis Function: charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/)
- Integrate text and charts: "make sure that charts or tables are explained and integrated with the text." [Writing about data](https://analysisfunction.civilservice.gov.uk/policy-store/writing-about-data)
- Reference lines mark "thresholds/benchmarks"; lines can take a darker, more opaque colour depending on importance; "Annotations are always rendered on top of both ranges and lines." [Datawrapper Academy](https://www.datawrapper.de/academy/range-highlights-and-lines) [Full text read]
- Evaluative labels and boundary lines on displays helped less numerate people use numbers (Peters et al. 2009), and a labelled harm anchor reduced needless alarm (Zikmund-Fisher et al. 2018). See the bounded-scale section above for citations.

### Inferences
- For the diagram beside each note: draw the 0.7 (or 0.4) threshold as a labelled line, not just a number in the note. Put the label on the line itself, close to the data, as the Analysis Function advises.
- Show the scores as dots or bars with their values printed next to them (rounded to two decimals). Then the margin note does not have to repeat the values; it can explain them.
- If the diagram shows the 0 to 1 scale, a bar axis should start at 0. If the real scores sit in a narrow band, say so in the note instead of cutting the axis.
- Use the note like a chart headline: state the message ("All scores fell below the cut-off"), and let the diagram carry the exact values.

### Gaps
- I did not retrieve primary text from Tufte, Few, the Financial Times chart guidance or Fagerlin's risk-communication papers (for example Fagerlin, Zikmund-Fisher and Ubel 2011, "Helping patients decide: ten steps to better risk communication," JNCI). They are relevant, but nothing from them is cited here.
- I did not open Spiegelhalter's books ("The Art of Statistics"; "The Art of Uncertainty"). The only Spiegelhalter material above comes from search summaries.
