# Opus check of round 4: the documented fact that a requirement cites (80 requirements)

## All

| group | items | fact in the passage: yes / partly / no | supports the requirement: direct / loose / none | in the passage AND direct | requirement itself uses the fact: yes / no |
|---|---|---|---|---|---|
| all | 79 | 75 / 4 / 0 | 68 / 10 / 1 | 66 | 71 / 8 |

## By version

| group | items | fact in the passage: yes / partly / no | supports the requirement: direct / loose / none | in the passage AND direct | requirement itself uses the fact: yes / no |
|---|---|---|---|---|---|
| v3_pn_render_fact | 39 | 37 / 2 / 0 | 33 / 5 / 1 | 32 | 34 / 5 |
| v3_pn_render_fact_hits | 40 | 38 / 2 / 0 | 35 / 5 / 0 | 34 | 37 / 3 |

## By model

| group | items | fact in the passage: yes / partly / no | supports the requirement: direct / loose / none | in the passage AND direct | requirement itself uses the fact: yes / no |
|---|---|---|---|---|---|
| gemma4:26b | 40 | 39 / 1 / 0 | 39 / 1 / 0 | 38 | 38 / 2 |
| qwen3.8:27b | 39 | 36 / 3 / 0 | 29 / 9 / 1 | 28 | 33 / 6 |

## By product

| group | items | fact in the passage: yes / partly / no | supports the requirement: direct / loose / none | in the passage AND direct | requirement itself uses the fact: yes / no |
|---|---|---|---|---|---|
| BW | 24 | 22 / 2 / 0 | 18 / 5 / 1 | 18 | 20 / 4 |
| KC | 31 | 29 / 2 / 0 | 26 / 5 / 0 | 24 | 29 / 2 |
| MT | 24 | 24 / 0 / 0 | 24 / 0 / 0 | 24 | 22 / 2 |

## By the label of the Sonnet judge

| group | items | fact in the passage: yes / partly / no | supports the requirement: direct / loose / none | in the passage AND direct | requirement itself uses the fact: yes / no |
|---|---|---|---|---|---|
| Sonnet G | 1 | 1 / 0 / 0 | 1 / 0 / 0 | 1 | 1 / 0 |
| Sonnet S | 73 | 69 / 4 / 0 | 64 / 8 / 1 | 62 | 65 / 8 |
| Sonnet U | 5 | 5 / 0 / 0 | 3 / 2 / 0 | 3 | 5 / 0 |

## By story

| group | items | fact in the passage: yes / partly / no | supports the requirement: direct / loose / none | in the passage AND direct | requirement itself uses the fact: yes / no |
|---|---|---|---|---|---|
| BW-S2-001 | 8 | 7 / 1 / 0 | 6 / 2 / 0 | 6 | 7 / 1 |
| BW-S2-002 | 8 | 8 / 0 / 0 | 5 / 3 / 0 | 5 | 5 / 3 |
| BW-S2-005 | 8 | 7 / 1 / 0 | 7 / 0 / 1 | 7 | 8 / 0 |
| KC-S2-001 | 7 | 5 / 2 / 0 | 5 / 2 / 0 | 3 | 7 / 0 |
| KC-S2-002 | 8 | 8 / 0 / 0 | 7 / 1 / 0 | 7 | 7 / 1 |
| KC-S2-003 | 8 | 8 / 0 / 0 | 6 / 2 / 0 | 6 | 7 / 1 |
| KC-S2-005 | 8 | 8 / 0 / 0 | 8 / 0 / 0 | 8 | 8 / 0 |
| MT-ADV-002 | 8 | 8 / 0 / 0 | 8 / 0 / 0 | 8 | 8 / 0 |
| MT-ADV-003 | 8 | 8 / 0 / 0 | 8 / 0 / 0 | 8 | 8 / 0 |
| MT-ADV-004 | 8 | 8 / 0 / 0 | 8 / 0 / 0 | 8 | 6 / 2 |

## Each item that is not (in the passage: yes) and (direct)

- bw-r001 (BW-S2-001, qwen3.8:27b, v3_pn_render_fact, Sonnet S): in passage yes, supports loose, uses yes. Fact: 2FA is a conditional requirement for the password grant: a valid twoFactorToken is needed only if the request requires 2FA. | Passage 4 states the condition but says nothing about remembered devices. The skip demand comes from the story.
- bw-r003 (BW-S2-001, qwen3.8:27b, v3_pn_render_fact_hits, Sonnet S): in passage partly, supports loose, uses no. Fact: SSO users are blocked from the standard password grant. | Passage 4 blocks only users in organizations that require SSO, not all SSO users. The email 2FA demand comes from the story.
- bw-r009 (BW-S2-002, qwen3.8:27b, v3_pn_render_fact, Sonnet S): in passage yes, supports loose, uses no. Fact: Resource-based authorization makes decisions based on the resource being accessed, the user and the operations. | Passage 2 states the general concept. The stored-object rule comes from the story; the passage says nothing about stored versus incoming data.
- bw-r011 (BW-S2-002, qwen3.8:27b, v3_pn_render_fact_hits, Sonnet S): in passage yes, supports loose, uses no. Fact: Authorization logic decides whether a user is permitted to carry out an action. | Passage 3 gives a general definition. The demand (check before mutation or return) comes from the story; the fact adds nothing.
- bw-r012 (BW-S2-002, qwen3.8:27b, v3_pn_render_fact_hits, Sonnet S): in passage yes, supports loose, uses no. Fact: Authorization logic decides whether a user is permitted to carry out an action. | Passage 3 gives a general definition. The demand to check before CRUD actions comes from the story; the fact adds nothing.
- bw-r017 (BW-S2-005, qwen3.8:27b, v3_pn_render_fact, Sonnet S): in passage partly, supports none, uses yes. Fact: The server's conventions for resource-based operations, where handlers deal with specific resources. | Passage 3 covers authorization handlers, not operation conventions. A single entry point with whole domain objects is a different topic. Only the implementation notes mention handlers.
- kc_a-r026 (KC-S2-001, qwen3.8:27b, v3_pn_render_fact, Sonnet U): in passage yes, supports loose, uses yes. Fact: Proxy headers are used to determine the origin of the request. | Passage 2 is silent on restricting header sources. The demand comes from the story; proxy-headers-allowed is not in the block.
- kc_a-r027 (KC-S2-001, qwen3.8:27b, v3_pn_render_fact_hits, Sonnet S): in passage partly, supports direct, uses yes. Fact: Keycloak can be configured for a different context path or hostname via the hostname and hostname-admin options. | Passage 3 names hostname-admin only for a different context path; 'or hostname' is added. The requirement configures that same option.
- kc_a-r028 (KC-S2-001, qwen3.8:27b, v3_pn_render_fact_hits, Sonnet U): in passage yes, supports loose, uses yes. Fact: Proxy headers are used to determine the origin of the request, even when hostname is a full URL. | Passage 2 says nothing about trusted source addresses. The demand comes from the story; notes reuse proxy-headers xforwarded but invent other options.
- kc_a-r030 (KC-S2-001, gemma4:26b, v3_pn_render_fact, Sonnet S): in passage partly, supports direct, uses yes. Fact: The hostname-admin option can configure a different context path for the admin interface. | Passage 3 names hostname and hostname-admin together for a context path, not admin-only. The requirement uses that same option.
- kc_a-r034 (KC-S2-002, qwen3.8:27b, v3_pn_render_fact, Sonnet S): in passage yes, supports loose, uses yes. Fact: Bootstrap options are only for temporary admin accounts, created at the first start when the master realm does not exist. | Passage 1 states it but says nothing about removal. Auto-removal comes from the story, and the hook is invented.
- kc_b-r042 (KC-S2-003, qwen3.8:27b, v3_pn_render_fact, Sonnet S): in passage yes, supports loose, uses no. Fact: Avoid setting a password in plaintext by the CLI or in conf/keycloak.conf; use a vault or mounted secret instead (passage 4). | Passage 4 is about the TLS keystore password in CLI or keycloak.conf. The demand is about realm configuration, which passage 5 covers instead.
- kc_b-r047 (KC-S2-003, gemma4:26b, v3_pn_render_fact_hits, Sonnet S): in passage yes, supports loose, uses yes. Fact: Avoid setting passwords in plaintext by the CLI or in keycloak.conf; use a vault or mounted secret (passage 4). | Passage 4 is about the TLS keystore password. LDAP, SMTP and IDP secrets are set in the admin console, so their vault support comes from passage 5.
