# Is the passage text of the new search needlessly large? (read-only check, 16 November 2026, 22:12)

The author's words at about 22:07: "I don't mind about cost. I do mind about needlessly large prompts. We had this issue before (Dont change it) reason me through it". Nothing of the tool was changed. Three scripts in this folder read the stored answers and the stored passages. No AI text model was called.

## 1. What the AI models say about the passages (their own passage notes; each of the 504 answers has them)

| Run | Search | Passages | Passage text (tokens) | Marked "yes" (share of text) | "partly" | "no" | Passages that one answer cites |
|---|---|---|---|---|---|---|---|
| 15 used stories | old | 4.2 | 1,392 | 45% | 23% | 32% | 2.6 |
| 15 used stories | word 3,000 | 14.8 | 3,310 | 38% | 9% | 53% | 5.1 |
| 15 used stories | embeddings + words 3,000 | 15.6 | 3,349 | 37% | 10% | 53% | 4.7 |
| 15 used stories | embeddings + words 4,500 | 23.4 | 5,043 | 26% | 8% | 66% | 5.1 |
| Mattermost | old | 3.8 | 1,000 | 45% | 31% | 24% | 2.5 |
| Mattermost | word 3,000 | 14.8 | 3,434 | 32% | 17% | 52% | 4.4 |
| Mattermost | embeddings + words 3,000 | 15.1 | 3,442 | 30% | 18% | 52% | 4.2 |

- A passage that an answer marks "no" is cited by that answer in 0 to 2 of 100 cases. A passage marked "yes": 71 to 93 of 100.
- Text in passages that 5 or 6 of the 6 answers of a story mark "no": old 29% and 14%; word 3,000 48% and 46%; embeddings + words 3,000 50% and 42%; embeddings + words 4,500 63%.
- Text in passages that none of the 6 answers of a story cites: old 29% and 20%; word 3,000 54% and 50%; embeddings + words 3,000 59% and 50%; embeddings + words 4,500 67%.
- The passage notes are a part of each answer: 181 and 132 tokens with the old search, 523 and 486 with the word search, 791 with 4,500 tokens of passages.

## 2. The size curve (count with no AI model; 167 needed names of the answer keys of the 15 used stories)

| Limit (tokens) | Word search | Embeddings + words |
|---|---|---|
| 500 | 70 | 67 |
| 1,000 | 106 | 97 |
| 1,500 | 124 | 108 |
| 2,000 | 130 | 124 |
| 2,500 | 139 | 135 |
| 3,000 | 146 | 142 |
| 4,500 | 147 | 146 |

The old search holds 77 of the 167 names in about 1,400 tokens.

## 3. Reading

- The useful text (marked "yes" or "partly") is about 2 times that of the old search: about 1,550 to 1,700 tokens against 750 to 950.
- The text that does not fit the story is about 4 to 7 times that of the old search: about 1,750 to 1,800 tokens against 250 to 450.
- The models leave the "no" passages alone, and the share of wrong requirements is not higher at 3,000 tokens. At 4,500 tokens the result is not better and Qwen has more wrong requirements (13 against 8 of 100 in the Sonnet sample).
- A smaller limit removes needed text together with needless text: 1,500 tokens hold 124 of the 146 names of 3,000 tokens.
- Not tested: a limit below 3,000 with the AI models.
