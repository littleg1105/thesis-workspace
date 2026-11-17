Script: /private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/measure_search.py (I used the session scratchpad, not /tmp). It is read-only. No model was called. No closed folder was opened. No tool call was refused.
Basis: 15 stories, 167 needed names (mastodon 30, keycloak 66, bitwarden 71). Match rule: exact, case-sensitive substring. Sections come from the real chunker (levels 1 to 3, front matter removed, "Section: A > B" prefix added). The mpnet tokenizer loaded offline. The cut is 382 word pieces (384 minus 2 special tokens).

## 1. Where the needed names are
| group | names | in story text | in no doc file | in 1 file | in >1 file | median sections | max sections |
|---|---|---|---|---|---|---|---|
| mastodon | 30 | 7 | 4 | 18 | 8 | 1 | 4 |
| keycloak | 66 | 0 | 1 | 46 | 19 | 2 | 20 |
| bitwarden | 71 | 0 | 0 | 60 | 11 | 1 | 7 |
| total | 167 | 7 | 5 | 124 | 38 | 1 | 20 |

Form of the first occurrence in each name-section pair (365 pairs in total):
| group | heading | table row | backticks | fenced code | plain prose |
|---|---|---|---|---|---|
| mastodon | 23 | 0 | 15 | 3 | 1 |
| keycloak | 4 | 0 | 68 | 17 | 93 |
| bitwarden | 11 | 10 | 49 | 40 | 31 |
| total | 38 | 10 | 132 | 60 | 125 |

Meaning: Only 7 of 167 names are in the story text. All 7 are in mastodon. Keycloak and bitwarden stories give none of their needed names, so a search must find them from meaning alone. 5 names are in no doc file: CAS_DISPLAYNAME_KEY, OIDC_, followers_synchronisation, /api/v1/follows/synchronize and --vault=keycloak. Search cannot find these in the docs. In mastodon, names are mostly in headings (h4 keys). In keycloak, names are mostly in prose and backticks. In bitwarden, names are often in backticks and code blocks. A search step that reads only headings would miss most keycloak and bitwarden names.

## 2. The cut of the embedder
| group | occurrences inside cut | occurrences after cut | name-section pairs only after cut | names only after the cut in every section (section view) | same, after the chunker's own 512-token split |
|---|---|---|---|---|---|
| mastodon | 54 | 11 | 5 of 42 | 3 of 26 | 0 |
| keycloak | 245 | 26 | 9 of 182 | 1 of 65 | 0 |
| bitwarden | 180 | 22 | 10 of 141 | 4 of 71 | 2 |
| total | 479 | 59 | 24 of 365 | 8 of 162 | 2 |

Per story, names only after the cut in every section: MT-ADV-002 2 of 3, MT-ADV-005 1 of 2, KC-S2-005 1 of 19, BW-S2-002 1 of 14, BW-S2-003 1 of 14, BW-S2-005 2 of 14. All other stories: 0. In the real chunker, hidden names (after the 512-token split) are 2: one in BW-S2-002 and one in BW-S2-003.
Meaning: 168 of 809 sections are longer than 382 word pieces. Still, only 59 of 538 occurrences (11 percent) are after the cut. The chunker already splits sections above 512 tiktoken tokens (71 sections), and this rescues most names. The cut hides only 2 of 162 names in the real index. Mastodon sections are the exception in the section view, because one h3 section holds many h4 keys. The cut is a small problem. It is not a main cause of misses.

## 3. What the present search missed, and why
Totals (the two models got the same documentation passages, so the counts are the same). "Missed" means the name is not in the documentation passages of the stored block.
| project | names | in passages | missed | a: right page, wrong section | b: wrong page | c: nowhere in docs |
|---|---|---|---|---|---|---|
| mastodon (each model) | 30 | 26 | 4 | 0 | 0 | 4 |
| keycloak (each model) | 66 | 29 | 37 | 30 | 6 | 1 |
| bitwarden (each model) | 71 | 22 | 49 | 26 | 23 | 0 |
| total (each model) | 167 | 77 | 90 | 56 | 29 | 5 |

Per story missed (names): MT 0 to 2 per story; KC-S2-001 6 of 9, 002 3 of 11, 003 5 of 11, 004 13 of 16, 005 10 of 19; BW-S2-001 17 of 19, 002 5 of 14, 003 9 of 14, 004 6 of 10, 005 12 of 14. Gemma and qwen give the same numbers. The code hits rescue only 2 (qwen) or 1 (gemma) of the 90 missed names.
Meaning: 90 of 167 names (54 percent) are missed. 56 of these 90 are on a page that the block already used, in another section. 29 are on a page that the block never touched. Only 5 are in no doc file. For keycloak, 30 of 37 misses are "right page, wrong section". Typical case: the block took server-containers or server-enabletls, but the option names stand in server-all-config or another section. A search step that, after a hit, adds the sibling sections of the same file, or that expands to the whole file, would reach most of these. For bitwarden, 23 of 49 are "wrong page" (passkeys, API key, two-factor pages). That needs better first retrieval, for example more files or a rewrite of the query.

## 4. Words that mislead
Names by number of files: 1 file 124, 2 to 3 files 34, 4 or more files 3, no file 5 (166 unique project-name pairs). So 124 of 161 found names stand in one file only. The 10 names in the most files:
| name | project | files | file names |
|---|---|---|---|
| strict | keycloak | 12 | jwt-authorization-grant, oidc-layers, partials-fapi-support, server-caching, server-configuration, server-containers, server-db, server-fips, server-hostname, server-importExport, server-keycloak-truststore, server-logging (all .md) |
| --optimized | keycloak | 7 | server-bootstrap-admin-recovery, server-configuration-provider, server-configuration, server-containers, server-db, server-importExport, server-update-compatibility |
| http-enabled | keycloak | 4 | server-containers, server-enabletls, server-hostname, server-reverseproxy |
| S3_ALIAS_HOST | mastodon | 3 | admin_config, admin_optional_object_storage, admin_optional_object_storage_proxy |
| S3_HOSTNAME | mastodon | 3 | same three files |
| conf/server.keystore | keycloak | 3 | server-containers, server-enabletls, server-fips |
| https-key-store-password | keycloak | 3 | server-containers, server-enabletls, server-fips |
| https-key-store-type | keycloak | 3 | server-enabletls, server-fips, server-mutual-tls |
| https-protocols | keycloak | 3 | oidc-layers, partials-fapi-support, server-enabletls |
| credentialId | bitwarden | 3 | deep-dives/passkeys/credentials, .../provider/browser-extension, .../operations |

Meaning: Few names are shared. Most names are unique, so a match on the exact name works as a precise key. The shared ones are mostly generic words ("strict" is also a substring of "restrict" and "strictly") or topic pairs (TLS: server-enabletls, server-containers, server-fips). Mastodon S3 names appear in 3 files, and a passage about the proxy can be taken for the main one. Exact-name search can be a useful add-on, but it needs a whole-token match, and it needs a filter for generic words.

## 5. Labels for parts of a product
Rule 1: label = the file name prefix before the first "_" or "-" (for bitwarden: the first folder). README.md and SECURITY.md get no label.
| folder | md files | label counts | files with no label |
|---|---|---|---|
| mastodon | 20 | admin 9, user 5, spec 4 | README.md, SECURITY.md |
| keycloak | 70 | partials 32, server 25, client 2, mod 2, saml 2, docker 1, jwt 1, mcp 1, oidc 1, overview 1, specifications 1, token 1 | none |
| bitwarden | 17 | deep-dives 13, architecture 4 | none (also user_stories.json and one .png, not md) |
| mattermost | 45 | onboard 12, configure 10, comply 8, security 8, deployment 5 | README.md, SECURITY.md |
| gitlab | 47 | security 26, integration 12, auth 8 | README.md |

Rule 2 for keycloak partials-* (32 files), a keyword in file name or first heading: saml-adapter 15, oidc-adapter 3, unlabelled 14 (partials-available-endpoints, -basic-steps, -debugging, -error_handling, -installation, -jboss-adapter-samesite-setting, -logout, -multi-tenancy, -recommendations, -required_per_war_configuration, -roleidentifiers_element, -sp-keys, -supported-grant-types, -terminology).
Full file name lists: mastodon admin_config, admin_install, admin_moderation, admin_optional_captcha, admin_optional_object_storage, admin_optional_object_storage_proxy, admin_optional_sso, admin_roles, admin_setup, spec_activitypub, spec_oauth, spec_security, spec_webfinger, user_moderating, user_network, user_posting, user_profile, user_signup. Keycloak: 70 files, listed in the raw output of the script. Bitwarden: architecture/{0022-server-authorization, crypto-guide, index, server}, deep-dives/{authorization, authentication/index, authentication/two-factor-auth, passkeys/*}. Mattermost and gitlab: names as in the table prefixes.
Meaning: Mastodon, mattermost and gitlab file names carry a clean label by prefix (about 98 percent of the 112 md files). Those labels are about topic or audience (admin, user, spec, configure, comply), not about server or client. Bitwarden folders give only "architecture" versus "deep-dives". In keycloak, the "server" prefix (25 files) and "partials" (32) are useful but "partials" is too wide: it mixes adapter pages (saml, oidc) with generic ones. A label from the file name can work as a filter or a boost term, but not as a server or client split. A split such as server, client and adapter needs a keyword rule or a model.

## 6. Small records
Counts of needed names that stand in at least one place in a form a script can turn into "name plus describing text":
| group | names | heading + body text | table row with other cells | definition list | backticks + sentence | any usable form | in docs but no usable form |
|---|---|---|---|---|---|---|---|
| mastodon | 30 | 7 | 0 | 0 | 9 | 15 | 11 |
| keycloak | 66 | 0 | 0 | 0 | 28 | 28 | 37 |
| bitwarden | 71 | 4 | 10 | 0 | 23 | 33 | 38 |
| total | 167 | 11 | 10 | 0 | 60 | 76 | 86 |

Also: 16 mastodon names stand in a heading with an empty body (the #### key has no text, for example CAS_CA_PATH and CAS_EMAIL_KEY). A name can have more than one form, so the form columns add up to more than "any usable form".
Meaning: A simple script can build a record for 76 of 162 doc-held names (47 percent). The rest are in prose, code blocks or empty headings. Mastodon's empty h4 headings mean the real description is in the Mastodon source (code) or nowhere. Keycloak has no table or definition list forms in the matched places, so its records would come only from "backticks + sentence". A record builder helps for about half of the names. It does not cover the rest.

## Limits
- "In the block" and "in docs" use substring match. Generic names (strict, OIDC_, prf) can match inside other words, so counts of "found" may be a little too high, and counts for point 4 are too high for such names.
- Category a, b, c use file names only. A block header holds only the base name. In the three corpora the base names are unique, so this is safe. Category a also covers the case where the section is in the block but cut off. I did not test that.
- Point 2 is measured on whole heading sections as you asked, and also on the real chunker chunks. The real index may differ slightly: I counted the cut with the mpnet tokenizer, but the chunk split uses cl100k tokens. I did not check what the sentence-transformers package truncates in practice (max_seq_length was not read).
- Form detection in points 1 and 6 uses simple rules. Backtick-plus-sentence needs at least three words after the closing backtick on the same line. Definition lists need a ":" line after the name. Table rows with only one other empty cell do not count. Real use may be higher.
- Point 5: label rules are my own. I did not judge if a label is "right", only if a rule can make it. The first heading of several files is a title or a badge, so a first-heading rule would not work for mattermost README.
- The stored blocks have 4 to 5 doc passages and 3 to 4 code hits. I did not check whether other parts of the pipeline (for example the code agent output outside the block) gave the LLM more text.