# Blind check of the Sonnet judge by Opus judges (round 2, 4 stories, 96 requirements)

Agreement on the label: 87 of 96.
- v0_old: 44 of 48
- v2_passage_notes: 43 of 48

Cohen's kappa: 0.84

## Table: Sonnet label (rows) against Opus label (columns)

| Sonnet | Opus S | Opus G | Opus U |
|---|---|---|---|
| S | 48 | 1 | 1 |
| G | 2 | 12 | 0 |
| U | 5 | 0 | 27 |

## S, G, U for each version (48 requirements each)

| version | judge | S | G | U |
|---|---|---|---|---|
| v0_old | sonnet | 20 | 1 | 27 |
| v0_old | opus | 22 | 2 | 24 |
| v2_passage_notes | sonnet | 30 | 13 | 5 |
| v2_passage_notes | opus | 33 | 11 | 4 |

## By story (12 requirements for each version)

| story | version | Sonnet S/G/U | Opus S/G/U |
|---|---|---|---|
| BW-S2-001 | v0_old | 6/0/6 | 8/0/4 |
| BW-S2-001 | v2_passage_notes | 6/6/0 | 6/6/0 |
| KC-S2-001 | v0_old | 5/0/7 | 6/0/6 |
| KC-S2-001 | v2_passage_notes | 9/2/1 | 10/1/1 |
| KC-S2-002 | v0_old | 2/0/10 | 2/0/10 |
| KC-S2-002 | v2_passage_notes | 5/4/3 | 5/4/3 |
| MT-ADV-002 | v0_old | 7/1/4 | 6/2/4 |
| MT-ADV-002 | v2_passage_notes | 10/1/1 | 12/0/0 |

## Each disagreement

- BW-S2-001-c05 (v0_old, gemma4:26b): Sonnet U, Opus S (none). Claim: 'Client-side credentials' are stored in persistent storage embedded in the authenticator, client, or client device. | Why: Docs credentials.md:56-60 give this storage modality, the quoted text, and that it is the only way to sync across devices.
- BW-S2-001-c23 (v0_old, qwen3.8:27b): Sonnet U, Opus S (none). Claim: twoFactorToken carries the email 2FA code; email 2FA used for JIT SSO users. | Why: twoFactorToken on fact sheet (index.md:296). The JIT email statement is backed by repository line AccountController.cs:700; the rest are requests.
- KC-S2-001-c08 (v2_passage_notes, qwen3.8:27b): Sonnet G, Opus S (none). Claim: Proxy only main port (8080); do not proxy management port 9000 | Why: server-reverseproxy.md lines 264-286: 8080 with HTTP enabled; 9000 is management, health, metrics, and should not be proxied.
- KC-S2-001-c14 (v0_old, gemma4:26b): Sonnet U, Opus S (none). Claim: trust-proxy-verification true only when the proxy verifies the certificate chain | Why: Evidence lines 529-536 match. 'Forged spi-...ssl-client-cert header' reads as shorthand for the configured header.
- KC-S2-002-c01 (v2_passage_notes, qwen3.8:27b): Sonnet U, Opus S (none). Claim: The 'bootstrap-admin service' command creates a temporary admin service account | Why: Evidence source file lines 354, 434 show the bootstrap-admin service command. Repo fine-grain-v2.adoc:25 shows the `admin` role in the master realm makes server administrators.
- KC-S2-002-c11 (v2_passage_notes, qwen3.8:27b): Sonnet S, Opus U (wrong_name_form). Claim: Use the Keycloak Admin API `DELETE /admin/realms/{realm}/users/{id}/credentials/{credentialId}` | Why: This exact path is in neither the docs nor the repo. Evidence line 395 shows only the kcadm form `delete users/{userId}/credentials/{credentialId}`.
- MT-ADV-002-c08 (v2_passage_notes, gemma4:26b): Sonnet G, Opus S (none). Claim: LIMITED_FEDERATION_MODE=true disables all public pages and some REST APIs | Why: admin_config.md:207 in the evidence says the same.
- MT-ADV-002-c10 (v2_passage_notes, qwen3.8:27b): Sonnet U, Opus S (none). Claim: In limited federation mode domain blocks are ignored and domain allows enforced | Why: admin_config.md:211 in the evidence. Admin interface management is a target.
- MT-ADV-002-c15 (v0_old, qwen3.8:27b): Sonnet S, Opus G (none). Claim:  | Why: Audit logging details are own choices; Rails logging is a standard name. Admin user ID on an env var change is an implied claim at most.
