# Evidence for practice item P3 (KC-S2-003: Keep the LDAP bind password out of the realm configuration)

### A. Documentation excerpts for the identifiers of the fact sheet

For each identifier: up to three places in the documentation, each with two lines before and after. The search is a plain text search.

- `--vault=file` (1 line in the documentation):
  - [server-vault.md:36](../../../extracted_docs_md/keycloak/server-vault.md#L36): "using the following build option: \<@kc.build parameters="--vault=file"/> Analogically, for the Java KeyStore-based you need to specify the"
- `--vault=keycloak`: no line in the documentation contains this text.
- `--vault=keystore` (1 line in the documentation):
  - [server-vault.md:41](../../../extracted_docs_md/keycloak/server-vault.md#L41): "following build option: \<@kc.build parameters="--vault=keystore"/> # Configuring the file-based vault"
- `vault-dir` (1 line in the documentation):
  - [server-vault.md:50](../../../extracted_docs_md/keycloak/server-vault.md#L50): "directory where these files should be mounted, enter this command: \<@kc.start parameters="--vault-dir=/my/path"/> ## Realm-specific secret files"
- `vault-file` (1 line in the documentation):
  - [server-vault.md:80](../../../extracted_docs_md/keycloak/server-vault.md#L80): "You can then start {project_name} using the following runtime options: \<@kc.start parameters=" --vault-file=/path/to/keystore.p12 --vault-pass=\<value> --vault-type=\<value>"/>"
- `vault-pass` (1 line in the documentation):
  - [server-vault.md:81](../../../extracted_docs_md/keycloak/server-vault.md#L81): "\<@kc.start parameters=" --vault-file=/path/to/keystore.p12 --vault-pass=\<value> --vault-type=\<value>"/> Note that the `--vault-type` parameter is optional and defaults to"
- `vault-type` (2 lines in the documentation):
  - [server-vault.md:81](../../../extracted_docs_md/keycloak/server-vault.md#L81): "\<@kc.start parameters=" --vault-file=/path/to/keystore.p12 --vault-pass=\<value> --vault-type=\<value>"/> Note that the `--vault-type` parameter is optional and defaults to"
- `${vault.` (3 lines in the documentation):
  - [server-vault.md:59](../../../extracted_docs_md/keycloak/server-vault.md#L59): "``` bash ${r"${vault.<realmname>_<secretname>}"} ```"
  - [server-vault.md:88](../../../extracted_docs_md/keycloak/server-vault.md#L88): "Secrets stored in the vault can then be accessed in a realm via the following placeholder (assuming using the `REALM_UNDERSCORE_KEY` key resolver): `${r"${vault.realm-name_alias}"}`. # Using underscores in the secret names"
  - [server-vault.md:150](../../../extracted_docs_md/keycloak/server-vault.md#L150): "You can then use this secret from the Admin Console by using `${r"${vault.ldapBc}"}` as the value for the `Bind` `Credential` when configuring your LDAP User federation."
- `REALM_UNDERSCORE_KEY` (3 lines in the documentation):
  - [server-vault.md:73](../../../extracted_docs_md/keycloak/server-vault.md#L73): "and then enter a value you want to store in the vault. Note that the format of the `-alias` parameter depends on the key resolver used. The default key resolver is `REALM_UNDERSCORE_KEY`. This by default results to storing the value in a form of generic PBEKey"
  - [server-vault.md:87](../../../extracted_docs_md/keycloak/server-vault.md#L87): "Secrets stored in the vault can then be accessed in a realm via the following placeholder (assuming using the `REALM_UNDERSCORE_KEY` key resolver): `${r"${vault.realm-name_alias}"}`."
  - [server-vault.md:93](../../../extracted_docs_md/keycloak/server-vault.md#L93): "To process the secret correctly, you double all underscores in the \<secretname>. When `REALM_UNDERSCORE_KEY` key resolver is used, underscores in \<realmname> are also doubled and \<secretname> and \<realmname> is separated by a single underscore."
- `keytool -importpass` (1 line in the documentation):
  - [server-vault.md:68](../../../extracted_docs_md/keycloak/server-vault.md#L68): "``` bash keytool -importpass -alias <realm-name>_<alias> -keystore keystore.p12 -storepass keystorepassword ```"
- `ldapBc` (3 lines in the documentation):
  - [server-vault.md:135](../../../extracted_docs_md/keycloak/server-vault.md#L135): "- A realm named `secrettest` - A desired Name `ldapBc` for the bind Credential - Resulting file name: `secrettest_ldapBc`"
  - [server-vault.md:150](../../../extracted_docs_md/keycloak/server-vault.md#L150): "You can then use this secret from the Admin Console by using `${r"${vault.ldapBc}"}` as the value for the `Bind` `Credential` when configuring your LDAP User federation."

### B. Other code-like names in the requirements

A script took each word that looks like a setting, an option, a command, a file, an endpoint or a class from the requirements. It searched for the whole name in the documentation folder of the project (file contents and file names), in the system description (part C), and in the source repository of the project (file contents and file names). The repository also holds source files of documentation that are not in the documentation folder. Names that are on the fact sheet are not repeated here. A note after a name says when it is a standard name (a programming language, a library, a framework, a vendor or a standard defines it) or not a name. AI models made these notes from general knowledge. The table is an aid. It can miss a name, and it can list a word that is not a name of the product.

| Name | Where the search found it | Lines |
|---|---|---|
| `view-events` | repository only (31 files). The documentation folder does not contain it. | "docs/documentation/server_admin/topics/admin-console-permissions/master-realm.adoc:45:\* view-events"; "docs/documentation/server_admin/topics/admin-console-permissions/per-realm.adoc:26:\* view-events" |

### C. The system description that each generator received

Each generator received this description of the system, in each arm of the study. So a name or a fact from it does not show that documentation was used.

```yaml
# System Context for Keycloak
# Identity and Access Management Solution

system:
  name: "Keycloak"
  description: "Open-source Identity and Access Management (IAM) solution for modern applications and services"
  version: "23.0.x"
  type: "identity_provider"

architecture:
  type: "web_application"
  deployment: "cloud"
  cloud_provider: "any"

  components:
    - name: "keycloak_server"
      type: "identity_provider"
      technology: "Java/Quarkus"
      description: "Main Keycloak server handling authentication and authorization"

    - name: "admin_console"
      type: "spa"
      technology: "React"
      description: "Web-based administration interface"

    - name: "account_console"
      type: "spa"
      technology: "React"
      description: "User self-service account management"

    - name: "database"
      type: "relational"
      technology: "PostgreSQL"
      description: "Persistent storage for users, clients, realms"

    - name: "cache_layer"
      type: "cache"
      technology: "Infinispan"
      description: "Distributed cache for sessions and authentication data"

  protocols:
    - name: "OpenID Connect 1.0"
      description: "Primary authentication protocol"
    - name: "OAuth 2.0"
      description: "Authorization framework"
    - name: "SAML 2.0"
      description: "Enterprise SSO support"

security:
  authentication:
    methods:
      - "password"
      - "otp_totp"
      - "webauthn"
      - "social_login"
      - "ldap"
      - "kerberos"
    mfa_enabled: true
    mfa_methods: ["totp", "webauthn", "backup_codes"]

  authorization:
    model: "rbac"
    features:
      - "realm_roles"
      - "client_roles"
      - "group_membership"
      - "fine_grained_permissions"

  token_types:
    - type: "access_token"
      format: "JWT"
      signing: "RS256"
    - type: "id_token"
      format: "JWT"
      signing: "RS256"
    - type: "refresh_token"
      format: "opaque"

  data_classification:
    - category: "credentials"
      sensitivity: "critical"
      examples: ["passwords", "client_secrets", "signing_keys"]

    - category: "pii"
      sensitivity: "high"
      examples: ["email", "name", "phone", "address"]

    - category: "session_data"
      sensitivity: "high"
      examples: ["access_tokens", "refresh_tokens", "session_ids"]

    - category: "configuration"
      sensitivity: "medium"
      examples: ["client_configs", "realm_settings", "ldap_mappings"]

compliance:
  frameworks:
    - "OWASP ASVS"
    - "OAuth 2.0 Security BCP"
    - "OpenID Connect Security"

  regulations:
    - "GDPR"
    - "SOC 2"

threat_model:
  assets:
    - "User credentials"
    - "OAuth tokens"
    - "Signing keys"
    - "Session data"
    - "Client secrets"
    - "User PII"

  threat_agents:
    - category: "external_attacker"
      capability: "advanced"
      motivation: "credential_theft"
      attack_vectors: ["phishing", "open_redirect", "token_theft"]

    - category: "malicious_application"
      capability: "intermediate"
      motivation: "unauthorized_access"
      attack_vectors: ["redirect_manipulation", "token_interception"]

    - category: "insider_threat"
      capability: "intermediate"
      motivation: "data_exfiltration"
      attack_vectors: ["admin_abuse", "credential_extraction"]

known_vulnerabilities:
  - cve: "CVE-2023-6927"
    severity: "High"
    type: "Open Redirect"
    description: "Wildcard bypass in redirect URI validation"

  - cve: "CVE-2023-6291"
    severity: "High"
    type: "Redirect Bypass"
    description: "HTTP Basic Auth in redirect URI bypasses validation"
```

### D. The source files of this story

These files of the documentation folder belong to the evidence. Read them when the excerpts are not sufficient. Do not use other files.

- [server-vault.md](../../../extracted_docs_md/keycloak/server-vault.md) (155 lines)
