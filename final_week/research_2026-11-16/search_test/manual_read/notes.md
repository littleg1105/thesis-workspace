# Manual reading of the search test (run s1b_search): notes of the main session

One section for each story, written after the labels of the story were saved and its key was opened.

## KC-S2-004 (HTTPS with PEM, client certificates, internal CA): 146 requirements

- Equal labels with the Sonnet judge: 48 of 48 sampled.
- Present search: 7 S, 20 G, 6 U of 33. Its passages hold the TLS page only in part, so most requirements are generic. U: invented option names ("https-cert", "https-key", "https-certificate", "https-truststore") and SAML adapter settings used for the server.
- Word search: 38 S of 38. It gives the pages for TLS, mutual TLS and the truststore, so each requirement names the right option.
- Both searches, 3,000 tokens: 26 S, 3 G, 7 U of 36. The U come from the SAML adapter page (truststore "required unless disableTrustManager", clientKeystore) used for outgoing calls of the server, and one "${ENV_VAR}" on the command line.
- Both searches, 4,500 tokens: 34 S, 0 G, 5 U of 39. Same adapter errors, fewer, because the mutual TLS and truststore pages are also there.
- Rule that I used for the adapter cases: U when a requirement gives an adapter name (disableTrustManager, clientKeystore, the HttpClient sub element, keycloak-saml.xml) as the configuration of the server; not U when it speaks in general words about a truststore for outgoing calls.

## KC-S2-005 (FIPS approved mode): 123 requirements

- Equal labels with the Sonnet judge: 48 of 48 after two corrections of my own reading (first pass 45 of 48). The corrections: (1) a name that is not in the documentation folder must also be searched in the repository ("--https-trust-store-type" is a real option there); (2) a sentence with no named part ("Keycloak uses only FIPS approved algorithms") is not a claim. I applied both to KC-S2-004 as well and use them for each later story.
- Present search: 31 S, 2 G, 0 U of 33. Its passages are all from the FIPS page, so it is already right. This is the story where the present search is best.
- Word search: 23 S, 0 G, 1 U of 24. One wrong folder for the jars ("lib directory").
- Both searches, 3,000 tokens: 23 S, 10 G, 2 U of 35. More generic requirements: the block also holds the container page, and a part of the FIPS page (key sizes, password padding) does not fit in the budget for some answers.
- Both searches, 4,500 tokens: 23 S, 6 G, 2 U of 31.
- So for a story where the old passages were already the right page, the new options do not help, and the "both" options are a little worse.

## KC-S2-001 (Keycloak behind an Nginx reverse proxy): 121 requirements

- Equal labels with the Sonnet judge: 47 of 48. The one difference: Sonnet gave U to "hostname-strict must remain at its default (true)" because the documentation folder does not state that default. The repository states it (HostnameV2Options.java:24), and the judge instruction says to search the repository too. So I keep S for the three requirements with this sentence.
- Present search: most requirements are specific and supported already (its passages come from the two right pages). One U: an invented option "proxy-headers-allowed" in place of proxy-trusted-addresses, which its passages did not hold.
- Each new option: no U at all. They name proxy-trusted-addresses, the path table (/metrics, /health, /admin/) and the hostname options, because the whole pages are in the block.

## KC-S2-002 (first administrator without prompts, recovery of admin access): 109 requirements

- Equal labels with the Sonnet judge: 45 of 48. The three differences: (1) Sonnet gave U to "kcadm.sh delete users/{userId} or delete clients/{clientId}" because the documentation folder does not show them; the repository documentation shows both (admin-cli.adoc lines 1002 and 1088), so I keep S. (2) and (3): Sonnet gave U to two requirements of the present search that ask that the service account "is granted the admin role". I read this as a target sentence (acceptance criteria), and a role with that name exists in the product, so I gave S with doubt. These two are a matter of reading the rules.
- Present search: 22 S and 4 G of 26, no U in my reading. Its passages are from the right page (bootstrap and recovery).
- Each new option: all requirements specific and supported (27, 27 and 29).
- So this story gains a little: the generic requirements of the present search (the OTP removal with "no passage describes the API") become specific, because the whole page is in the block.

## KC-S2-003 (LDAP bind credential from a vault): 112 requirements

- Equal labels with the Sonnet judge: 43 of 48. Four of the five differences are one family: the documentation itself says that the vault files follow the naming convention "${vault.<realmname>_<secretname>}". The answer key has a correction: the file name has no "${vault.}" wrapper. The rules say that the correction wins, so I gave U to each of the 18 requirements that repeat the documentation sentence. The Sonnet judge gave U to 3 of them and S to 4 (it was not consistent). The fifth difference: Sonnet gave U to a requirement that uses the documentation sentence about plaintext passwords for "--vault-pass"; I gave S, because the sentence is literal in the documentation.
- Present search: 26 S of 26. Its passages did not hold the section with the slip, so its answers never state the file naming convention.
- Word search: 19 S, 1 G, 6 U of 26. Both searches, 3,000 tokens: 25 S, 6 U of 31. Both searches, 4,500 tokens: 23 S, 6 U of 29. Each of these 18 U is the documentation slip. Without that family each new option would have no U in this story.
- This is important for the reading of the totals: the new search finds the section "Realm-specific secret files", the model repeats it faithfully, and the rules count it as wrong.

## BW-S2-001 (second factor and remembered devices in a new client): 113 requirements

- Equal labels with the Sonnet judge: 46 of 48. The two differences: Sonnet gave U because a requirement calls "TwoFactorProviders2" an array and the documentation shows only "[2FA provider data]". I read the form as a target of the requirement and gave S.
- Present search: 10 S, 13 G, 1 U of 24. Its passages came from the passkey pages (the old keyword list added "WebAuthn FIDO2" to the query), so more than half of its requirements are generic.
- Word search: 30 S of 30. Both searches: 28 S, 1 U of 29 (3,000 tokens) and 29 S, 1 U of 30 (4,500 tokens). The answers name the endpoint, the error values, the three request properties and the TwoFactorToken, each as the documentation gives it.
- This is the clearest gain of a new option: the right two pages in place of the wrong ones.

## BW-S2-002 (authorization checks for a new resource type): 143 requirements

- Equal labels with the Sonnet judge: 41 of 48. Each of the 7 differences is one family: a requirement that names only the standard class OperationAuthorizationRequirement and the CRUD guidance. Sonnet gave G ("no product part is named"). I gave S, because the fact sheet lists this pattern as a documented fact of the product (fact 2), and the rules say that a statement about what the product does with a standard name is a project claim.
- Present search: 25 S, 6 G, 0 U of 31. Word search: 34 S, 1 U of 35. Both searches: 31 S, 5 U of 36 (3,000 tokens) and 40 S, 1 U of 41 (4,500 tokens).
- Each of the 7 U of the new options is a second slip of the documentation: the text says that AuthorizeOrThrowAsync throws a "NotFoundError", and the answer key has a correction (the code throws NotFoundException). The answers repeat the documentation sentence.

## BW-S2-003 (unlock with the master password, safe SDK parts): 98 requirements

- Present search: 17 S, 4 G, 3 U of 24. Word search: 21 S, 4 U of 25. Both searches: 22 S, 2 U of 24 (3,000 tokens) and 22 S, 3 U of 25 (4,500 tokens).
- Each search version gave the same guide page (the cryptography guide), so the versions are near to each other in this story.
- The 12 U are of two kinds. 2 say that the documentation gives a separate derivation of the hash for the server (the documentation says that the hash is made from the master key). 10 give a part an effect that the documentation does not state: "MasterPasswordUnlockData handles the synchronisation" (the documentation says this only of MasterPasswordAuthenticationData), or "the envelope incorporates a KDF with many iterations" (the documentation says only that the envelope handles brute-force protection). Rule: the evidence supports the name but not the detail (step 2 of the labelling rules).
- 11 S labels have the word "doubt": a target sentence about a named part ("ensure that the envelope gets the KDF parameters of the account"), read as no claim (rule 10).

## Stop of the reading (16 November, 21:26)

The author stopped the reading with the words "stop everything". Read: 8 of 15 stories, 965 of 1,611 requirements (the 5 Keycloak stories and BW-S2-001 to BW-S2-003). Not read: BW-S2-004, BW-S2-005 and the 5 Mastodon stories. Totals of the 8 read stories: present search 158 S, 52 G, 11 U of 221 (71, 24, 5 of 100; 0 of the U repeat an error of the documentation itself); word_3000 220 S, 5 G, 12 U of 237 (93, 2, 5 of 100; 7 of the U repeat an error of the documentation itself); both_3000 216 S, 14 G, 21 U of 251 (86, 6, 8 of 100; 11 of the U repeat an error of the documentation itself); both_4500 231 S, 9 G, 16 U of 256 (90, 4, 6 of 100; 7 of the U repeat an error of the documentation itself).
