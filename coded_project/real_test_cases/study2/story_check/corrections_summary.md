# Corrections to the fact sheets of Study 2: the list for your approval

*Made on 14 November 2026 by `final_week/tools/make_corrections_files.py`. It contains inputs only (stories, fact sheets, documentation). It contains no result of the study.*

**Read only this first page. Do not read the full list below before your labels are locked:** it says which names a model can write with no documents, and that can influence a label.

## How the list was made

1. An AI wrote the 15 fact sheets on 2 November, before the study ran.
2. You gave the 10 Keycloak and Bitwarden stories to Codex (GPT) and Gemini 4 Argon. They wrote corrections.
3. Two Claude agents (Opus and Sonnet) checked each story against the documents, independently. They judged each correction of GPT and Gemini, and they looked for more errors in all 15 stories. An Opus arbiter decided each point on which the two did not agree.
4. Result: 86 corrections accepted, 22 not accepted. Of the corrections of GPT and Gemini, 45 were accepted and 9 were not.

## What the corrections are

| Code | Meaning | Accepted |
|---|---|---|
| E1 | A name on the fact sheet is not in the documents, or it is not a name of the project. | 7 |
| E2 | A name on the fact sheet is a standard name. A model can write it with no documents. | 37 |
| E3 | A name that was listed as standard is a name of the project. | 1 |
| E4 | A fact, or a part of the story, says more than the documents, or says something different. | 29 |
| E5 | The story text contains a name of the fact sheet, so the model gets it for free. | 7 |
| E6 | A good answer to the story is possible with no documents. | 5 |

## What changes, and what does not

- The stories and the fact sheets do not change. They are the scoring key of a study that is complete.
- The review sheet shows the corrections of the codes E1 to E4 below each fact sheet, so that the raters use correct facts.
- The automated score is calculated a second time with a corrected key: the names with code E1 and E2 give no credit, and the names with code E3 give credit. The thesis reports both scores.
- In the review sheet, 11 of the E2 names stay names of the project, because the project itself defines them (for example a Bitwarden class).
- The thesis says who wrote the fact sheets, who checked them, and how many corrections there were.

## Your approval

You approved this list as a whole on 2026-11-14T19:25:56+02:00 (your words: "All approved"). You did not check the technical content, and the thesis says so.

## The three points that matter most

1. **Many names on the fact sheets are standard names (37).** Examples: names from ASP.NET Core, WebAuthn and Bouncy Castle. A model can write them with no documents, so they make the automated score less strict.
2. **Some names are not in the documents, or are not real names of the project (7).** A requirement that uses such a name did not get it from the documents.
3. **The Mastodon fact sheets have the most serious faults.** Several of their facts are not in the Mastodon documents. An AI wrote these fact sheets from an earlier answer key, and nobody checked them against the documents before today.

---

## The full list (do not read before your labels are locked)


### KC-S2-001 (keycloak): 1 corrections

- **E4, fact 7** (found by the Claude check, confirmed by both verifiers): The fact says port 9000 'must not be exposed'. The documentation says you 'should not proxy port 9000'. This makes the rule stronger than the source. The correct text is: you only need to proxy 8443 (or 8080), and you should not proxy 9000.

Not accepted (1): E3 9000.

### KC-S2-002 (keycloak): 2 corrections

- **E3, master realm** (found by GPT and Gemini, confirmed by both verifiers): The master realm is the administration realm that Keycloak itself defines and names. No standard or third-party framework defines it. By the owner test it is a project name, so it must be an identifier.
- **E6, story** (found by the Claude check, confirmed by the arbiter): The acceptance criteria give the documented design: secrets in environment variables, a temporary account that is removed, recovery with a service account, and OTP removal through the admin API. A model can write good requirements without the documentation. Only option names and conditions need it.

Not accepted (4): E4 fact 7; E1 kcadm; E2 --no-prompt; E3 credentialId.

### KC-S2-003 (keycloak): 4 corrections

- **E1, --vault=keycloak** (found by GPT and Gemini, confirmed by both verifiers): This option is not in the documentation. The documentation gives only two vault build options: --vault=file and --vault=keystore. Remove this identifier.
- **E1, ldapBc** (found by the Claude check, confirmed by both verifiers): ldapBc is a sample secret name that the doc author chose for one example. Keycloak does not define it. It is not a configuration key, option or class. A requirement that cites it only copies the example, so it must not give credit.
- **Standard names (1):** `keytool -importpass` (Java JDK).
- **E4, fact 3** (found by GPT and Gemini, confirmed by the arbiter): Fact 3 says vault files are named ${vault.<realmname>_<secretname>}. The worked examples show the file name has no ${vault.} wrapper: it is <realmname>_<secretname>, for example secrettest_ldapBc. The ${vault.<alias>} form is the admin console placeholder.

### KC-S2-004 (keycloak): 1 corrections

- **E4, fact 5** (found by GPT and Gemini, confirmed by both verifiers): Fact 5 says the reload period has a minimum of 30 seconds. The documentation says the value must be greater than 30 seconds. So exactly 30 seconds is not permitted. The difference is small but real.

### KC-S2-005 (keycloak): 12 corrections

- **Standard names (10):** `Approved Mode` (NIST FIPS 140-2 / Bouncy Castle FIPS); `BCFIPS` (Bouncy Castle); `BCFKS` (Bouncy Castle); `bc-fips` (Bouncy Castle); `bctls-fips` (Bouncy Castle); `bcpkix-fips` (Bouncy Castle); `bcutil-fips` (Bouncy Castle); `strict` (English word (value of the Keycloak option fips-mode)); `pbkdf2-sha512` (PBKDF2 (RFC 8018 / NIST SP 800-132), common algorithm label); `pbkdf2-sha256` (PBKDF2 (RFC 8018 / NIST SP 800-132), common algorithm label).
- **E4, fact 3** (found by the Claude check, confirmed by both verifiers): Fact 3 says pkcs12 and jks are not supported for client/IdP keystores. The docs give OIDC or SAML client keystores and the java-keystore realm-keys provider as examples. They do not name IdP keystores. The fact adds IdP and leaves out realm keys.
- **E4, criterion 3** (found by GPT and Gemini, confirmed by the arbiter): The story promises that existing users can still log in. The docs say users with argon2 hashes (default since Keycloak 25) cannot log in after the switch to FIPS and must reset their password. Padding helps only PBKDF2 hashes.

Not accepted (3): E2 non-strict; E5 story; E4 fact 6.

### BW-S2-001 (bitwarden): 4 corrections

- **Standard names (3):** `/connect/token` (Duende IdentityServer); `IUserTwoFactorTokenProvider` (ASP.NET Core Identity); `ResourceOwnerPasswordValidator` (Duende IdentityServer (IResourceOwnerPasswordValidator; ResourceOwnerPasswordValidator<TUser> in the AspNetIdentity package)).
- **E4, fact 9** (found by GPT and Gemini, confirmed by both verifiers): Fact 9 lists all checks as always required. The documentation says the access code check applies only when the request has authRequest, and the password check passes with either the master password hash or the Login with Device access code.

Not accepted (2): E4 fact 7; E4 fact 7 / twoFactorTokenProvider.

### BW-S2-002 (bitwarden): 10 corrections

- **E1, NotFoundError** (found by GPT and Gemini, confirmed by both verifiers): The prose says AuthorizeOrThrowAsync throws a NotFoundError, but the code that it describes throws NotFoundException. NotFoundError is a slip in the documentation, not a real name in the project. Remove it from identifiers.
- **Standard names (7):** `AuthorizeAsync` (ASP.NET Core); `context.Succeed` (ASP.NET Core); `HandleRequirementAsync` (ASP.NET Core); `AuthorizationHandlerContext` (ASP.NET Core); `AddScoped<IAuthorizationHandler` (Microsoft.Extensions.DependencyInjection / ASP.NET Core); `_authorizationService` (ASP.NET Core (C# naming convention)); `NotFoundException` (common C# / web-framework convention (Bitwarden reuses the name)).
- **E4, criterion 3** (found by GPT and Gemini, confirmed by the arbiter): Criterion 3 says that controllers do the authorization check. The documentation permits the check in the controller endpoint or in the query/command class. Raters must also accept a check in the command class. All user actions must be authorized.
- **E6, story** (found by the Claude check, confirmed by the arbiter): The story does not need the documentation. The pattern is standard ASP.NET Core resource-based authorization. Microsoft and OWASP guidance cover all five criteria. The story uses a new resource type, so the Cipher names do not apply.

Not accepted (1): E4 criterion 3.

### BW-S2-003 (bitwarden): 7 corrections

- **Standard names (4):** `CoseEncrypt0` (IETF COSE (RFC 9052) / coset Rust crate); `content-encryption-key` (IETF (RFC 5652 CMS, RFC 7516 JWE)); `key-management team` (generic organizational term (a Bitwarden team role, not a technical name)); `MasterKey` (generic password-manager term (also a struct name in the Bitwarden SDK, bitwarden-crypto)).
- **E4, criterion 2** (found by GPT and Gemini, confirmed by both verifiers): The criterion says the authentication value is derived separately from the unlock key. The documentation says the opposite: the same master key is used for unlock and authentication, and the hash is derived from that master key.
- **E4, fact 7** (found by GPT and Gemini, confirmed by both verifiers): The fact says files must use a content-encryption key. The documentation makes this mandatory only for files encrypted for new purposes. For existing EncArrayBuffer attachments, the key is usually used but not enforced.
- **E4, fact 2** (found by GPT and Gemini, confirmed by the arbiter): Fact 2 says new crypto code belongs in the SDK, with no condition. The documentation says new crypto code "should" go in the SDK "if possible". Existing TypeScript use cases can continue for now and will be migrated later.

Not accepted (1): E4 criterion 4.

### BW-S2-004 (bitwarden): 8 corrections

- **Standard names (7):** `prf` (W3C WebAuthn); `hmac-secret` (FIDO Alliance (CTAP2)); `credentialId` (W3C WebAuthn / FIDO2); `rpId` (W3C WebAuthn); `userHandle` (W3C WebAuthn); `allowCredentials` (W3C WebAuthn); `residentKey` (W3C WebAuthn).
- **E6, story** (found by the Claude check, confirmed by the arbiter): The story needs little documentation. The criteria already state the standard PRF key-wrapping design: secret stays on the client, MAC check before decryption, master-password fallback, rotation without each passkey. Only the RSA indirection and the three key-blob names come from the documents.

Not accepted (1): E4 criterion 3.

### BW-S2-005 (bitwarden): 7 corrections

- **Standard names (4):** `ClientStore` (IdentityServer (Duende), interface IClientStore); `Command Query Separation` (General software design (Bertrand Meyer)); `primitive obsession` (General refactoring literature (Fowler, Beck)); `CustomTokenRequestValidator` (IdentityServer (Duende / IdentityServer4), interface ICustomTokenRequestValidator).
- **E4, fact 2** (found by GPT and Gemini, confirmed by both verifiers): The fact applies command rules to queries too. The documentation names queries after the data, not the action. The public-method rule and the five steps are for commands only, and the steps are 'usually', not always.
- **E4, fact 4** (found by the Claude check, confirmed by both verifiers): The fact makes 'take and return whole objects' an absolute rule. The documentation says 'where practical'. The documented query example itself takes a Guid and an enum. The fact drops this condition.
- **E4, criterion 2** (found by GPT and Gemini, confirmed by the arbiter): Criterion 2 is too strict. The documentation does not ask for a single public entry point: it allows public methods that run the complete action, and suggests overloads as different entry points. It asks for whole objects only 'where practical'.

Not accepted (2): E4 fact 6; E4 criterion 2.

### MT-ADV-001 (mastodon): 8 corrections

- **E1, CAS_DISPLAYNAME_KEY** (found by the Claude check, confirmed by both verifiers): The documentation does not contain CAS_DISPLAYNAME_KEY. The CAS section lists CAS_DISPLAY_NAME and CAS_NAME_KEY. Remove this name or replace it with a documented name.
- **Standard names (1):** `@uid@` (Fediverse / WebFinger acct handle format).
- **E4, fact 1** (found by the Claude check, confirmed by both verifiers): The documentation does not give a default value 'user' for CAS_UID_KEY. It also does not say "not the CAS principal". It only says that the key gives the username and the account is @uid@domain.tld.
- **E4, fact 2** (found by the Claude check, confirmed by both verifiers): The documentation lists CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED as a heading only. It has no description. The documentation does not say that Mastodon skips email verification or treats the CAS email as confirmed. The fact comes from the name only.
- **E4, fact 3** (found by the Claude check, confirmed by both verifiers): CAS_CA_PATH and CAS_DISABLE_SSL_VERIFICATION are headings with no text. The documentation gives no CA bundle behaviour, no default value, and no rule for production environments.
- **E4, criterion 2** (found by the Claude check, confirmed by the arbiter): Criterion 2 and fact 1 say the identifier must not come from the CAS principal. Fact 1 also gives a default 'user'. The documentation says neither. It says only: CAS_UID_KEY is the key to the username for the account.
- **E5, CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED** (found by the Claude check, confirmed by the arbiter): The story text gives the identifier CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED. A model can cite it without the documentation and get credit. Do not give credit for this identifier.
- **E5, story** (found by the Claude check, confirmed by the arbiter): The story text and the criteria leak scored names. The story gives CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED and criterion 4 gives @uid@domain. Both are on the identifier list. This is the same leak as the identifier items.

Not accepted (2): E4 criterion 3; E6 story.

### MT-ADV-002 (mastodon): 3 corrections

- **E4, fact 2** (found by the Claude check, confirmed by both verifiers): The fact says the mode disables the unauthenticated part of the REST API. The documentation says only "some REST APIs". It does not say which ones, and it does not say they are the unauthenticated ones.
- **E4, story** (found by the Claude check, confirmed by the arbiter): The story says the instance does not expose public pages or REST APIs. The documentation says the mode disables all public pages and only some REST APIs. The story makes the REST API scope too wide.
- **E5, LIMITED_FEDERATION_MODE** (found by the Claude check, confirmed by the arbiter): The story text names LIMITED_FEDERATION_MODE, the first identifier on the fact sheet. The model can copy the name from the story and get credit without the documentation. Do not count this identifier as evidence of documentation use.

Not accepted (4): E4 fact 3; E4 fact 1; E1 DISALLOW_UNAUTHENTICATED_API_ACCESS; E4 criterion 4.

### MT-ADV-003 (mastodon): 6 corrections

- **E4, fact 1** (found by the Claude check, confirmed by both verifiers): The fact says the backend uses S3_HOSTNAME for uploads and reads. That is wrong. S3_HOSTNAME only builds the media URLs for clients. The backend writes through S3_ENDPOINT, S3_REGION and S3_BUCKET. Clients do reads anonymously. S3_ALIAS_HOST can replace S3_HOSTNAME.
- **E4, fact 2** (found by the Claude check, confirmed by both verifiers): The fact says read access to objects MAY be public, and only when the alias host serves them. The documentation says all objects MUST be publicly readable, with or without an alias host. Mastodon does all reads as anonymous GET requests.
- **E4, fact 3** (found by the Claude check, confirmed by both verifiers): The documentation only says that you must set AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY to your credentials. It does not say where to store them. It also does not say that they must stay out of logs, error pages or HTML. This fact is general good practice, not documented behaviour.
- **E4, criterion 2** (found by the Claude check, confirmed by the arbiter): Criterion 2 is wrong. S3_HOSTNAME is not the bucket or region setting. It is the host in the media URLs that clients get when S3_ALIAS_HOST is not set. S3_BUCKET, S3_REGION and S3_ENDPOINT set the storage location.
- **E5, S3_HOSTNAME** (found by the Claude check, confirmed by both verifiers): The story text and criterion 2 contain the exact name S3_HOSTNAME. The model gets this identifier for free, so a citation of it does not show that retrieval helped.
- **E5, S3_ALIAS_HOST** (found by the Claude check, confirmed by both verifiers): The story text and criterion 3 contain the exact name S3_ALIAS_HOST. The model gets this identifier for free, so a citation of it does not show that retrieval helped.

Not accepted (1): E4 criterion 4.

### MT-ADV-004 (mastodon): 6 corrections

- **E1, OIDC_** (found by the Claude check, confirmed by both verifiers): The prefix OIDC_ does not occur in the Mastodon documentation. The docs name no OIDC_ variable. The word OIDC occurs only twice, in the ONE_CLICK_SSO_LOGIN text. Remove this identifier.
- **E4, fact 1** (found by the Claude check, confirmed by both verifiers): The docs give no default value for this variable. Other variables have a 'Defaults to' line; this one does not. The docs also cover all external providers (CAS, SAML, OIDC), not only OIDC. The 'MUST default to false' claim is not in the docs.
- **E4, fact 2** (found by the Claude check, confirmed by both verifiers): The docs do not describe any explicit, authenticated linking action, such as a login with existing credentials and then a confirmation. The fact invents this procedure. The docs only describe the flag and its risk.
- **E4, criterion 3** (found by the Claude check, confirmed by both verifiers): Criterion 3 asks for 'an explicit action documented by Mastodon'. The Mastodon docs document no such user action for re-attachment. So a requirement cannot meet this criterion from the documentation.
- **E5, ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH** (found by the Claude check, confirmed by the arbiter): The story text and acceptance criterion 1 contain the credited identifier ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH word for word. A model can copy it from the prompt without retrieval. Do not give credit for this identifier.
- **E6, story** (found by the Claude check, confirmed by both verifiers): The story already gives the variable name, its purpose and the email-match takeover risk. These are all the docs say. The docs add only the version (4.2.6) and the scope (any configured provider). A good answer is possible without retrieval.

### MT-ADV-005 (mastodon): 7 corrections

- **E1, followers_synchronisation** (found by the Claude check, confirmed by both verifiers): This British spelling is not in the documentation. The documentation uses only the US spelling "followers_synchronization". No requirement can cite a documented name with this spelling.
- **E1, /api/v1/follows/synchronize** (found by the Claude check, confirmed by both verifiers): This endpoint path is not in the documentation. The documented partial collection URL is the actor path ending in /followers_synchronization, given in an example. The fact sheet invented this REST path.
- **E4, fact 1** (found by the Claude check, confirmed by both verifiers): The documentation does not give status 401. It also does not say that bad signatures MUST be rejected. The url attribute says the collection SHOULD be accessible only with a signed query, not MUST. Only the later GET sentence says the request "must be signed".
- **E4, fact 3** (found by the Claude check, confirmed by both verifiers): The documentation has no keyId domain check for this endpoint. It does not say that the keyId domain must match a domain in the URL. The only domain rule is that the url must be on the same domain as the sending actor.
- **E4, criterion 4** (found by the Claude check, confirmed by the arbiter): Criterion 4 makes domain rejection a hard rule. The docs say the GET must be signed, and the url SHOULD be accessible only with a signed query from the receiver's instance. No status code or domain-mismatch rejection is documented.
- **E5, followers_synchronization** (found by the Claude check, confirmed by both verifiers): The name is in the documentation, in an example URL. But the story text and criterion 1 both contain this exact name. So the model gets the identifier for free, and citing it does not show any use of the documentation.
- **E6, story** (found by the Claude check, confirmed by the arbiter): The story and criteria already give the security answer: signed requests, and only followers from the requesting domain. The three facts only repeat this. Only the Collection-Synchronization header and the digest need the documentation.
