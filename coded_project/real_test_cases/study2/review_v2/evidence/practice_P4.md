# Evidence for practice item P4 (KC-S2-004: Serve HTTPS with our certificate and require client certificates from internal services)

### A. Documentation excerpts for the identifiers of the fact sheet

For each identifier: up to three places in the documentation, each with two lines before and after. The search is a plain text search.

- `https-certificate-file` (1 line in the documentation):
  - [server-enabletls.md:27](../../../extracted_docs_md/keycloak/server-enabletls.md#L27): "following command: \<@kc.start parameters="--https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem"/>"
- `https-certificate-key-file` (1 line in the documentation):
  - [server-enabletls.md:28](../../../extracted_docs_md/keycloak/server-enabletls.md#L28): "\<@kc.start parameters="--https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem"/> {project_name} creates a keystore out of these files in memory and uses"
- `https-key-store-file` (1 line in the documentation):
  - [server-enabletls.md:40](../../../extracted_docs_md/keycloak/server-enabletls.md#L40): "As an alternative, you can use an existing keystore by running the following command: \<@kc.start parameters="--https-key-store-file=/path/to/existing-keystore-file"/> Recognized file extensions for a keystore:"
- `https-key-store-password` (2 lines in the documentation):
  - [server-enabletls.md:56](../../../extracted_docs_md/keycloak/server-enabletls.md#L56): "You can set a secure password for your keystore using the `https-key-store-password` option: \<@kc.start parameters="--https-key-store-password=\<value>"/>"
- `https-key-store-type` (2 lines in the documentation):
  - [server-enabletls.md:51](../../../extracted_docs_md/keycloak/server-enabletls.md#L51): "If your keystore does not have an extension matching its file type, you will also need to set the `https-key-store-type` option. ## Setting the Keystore password"
  - [server-mutual-tls.md:65](../../../extracted_docs_md/keycloak/server-mutual-tls.md#L65): "If your truststore does not have an extension matching its file type, you will also need to set the `https-key-store-type` option. # Additional resources"
- `https-protocols` (2 lines in the documentation):
  - [server-enabletls.md:76](../../../extracted_docs_md/keycloak/server-enabletls.md#L76): "\<@kc.start parameters="--https-protocols=\<protocol>\[,\<protocol>\]"/> For example to only enable TLSv1.3, use a command such as the following:"
- `https-port` (1 line in the documentation):
  - [server-enabletls.md:85](../../../extracted_docs_md/keycloak/server-enabletls.md#L85): "{project_name} listens for HTTPS traffic on port `8443`. To change this port, use the following command: \<@kc.start parameters="--https-port=\<port>"/> # Certificate and Key Reloading"
- `https-certificates-reload-period` (1 line in the documentation):
  - [server-enabletls.md:93](../../../extracted_docs_md/keycloak/server-enabletls.md#L93): "where your server keys may need frequent rotation, this allows that to happen without a server restart. You may override the default via the `https-certificates-reload-period` option. Interval on which to reload key store, trust store, and certificate files referenced by `https-*` options. The value may be a java.time.Duration value, an integer number"
- `https-client-auth` (3 lines in the documentation):
  - [server-enabletls.md:100](../../../extracted_docs_md/keycloak/server-enabletls.md#L100): "\<@opts.printRelevantOptions includedOptions="https-\\* http-enabled" excludedOptions="https-trust-store-\\* https-client-auth https-management-\\* https-management-client-auth">"
  - [server-mutual-tls.md:7](../../../extracted_docs_md/keycloak/server-mutual-tls.md#L7): "\<@tmpl.guide title="Configuring trusted certificates for mTLS" summary="Configure Mutual TLS to verify clients that are connecting to {project_name}." includedOptions="https-trust-store-\\* https-client-auth https-management-client-auth">"
  - [server-mutual-tls.md:26](../../../extracted_docs_md/keycloak/server-mutual-tls.md#L26): "\<@kc.start parameters="--https-client-auth=\<none\\|request\\|required>"/> Using the value `required` sets up {project_name} to always ask for"
- `https-trust-store-file` (1 line in the documentation):
  - [server-mutual-tls.md:53](../../../extracted_docs_md/keycloak/server-mutual-tls.md#L53): "If you need to use a dedicated truststore for mTLS, you can configure the location of this truststore by running the following command: \<@kc.start parameters="--https-trust-store-file=/path/to/file --https-trust-store-password=\<value>"/>"
- `https-trust-store-password` (1 line in the documentation):
  - [server-mutual-tls.md:54](../../../extracted_docs_md/keycloak/server-mutual-tls.md#L54): "the location of this truststore by running the following command: \<@kc.start parameters="--https-trust-store-file=/path/to/file --https-trust-store-password=\<value>"/> Recognized file extensions for a truststore:"
- `https-management-client-auth` (4 lines in the documentation):
  - [server-enabletls.md:101](../../../extracted_docs_md/keycloak/server-enabletls.md#L101): "\<@opts.printRelevantOptions includedOptions="https-\\* http-enabled" excludedOptions="https-trust-store-\\* https-client-auth https-management-\\* https-management-client-auth"> ## Management server"
  - [server-mutual-tls.md:8](../../../extracted_docs_md/keycloak/server-mutual-tls.md#L8): "summary="Configure Mutual TLS to verify clients that are connecting to {project_name}." includedOptions="https-trust-store-\\* https-client-auth https-management-client-auth"> In order to properly validate client certificates and enable certain"
  - [server-mutual-tls.md:43](../../../extracted_docs_md/keycloak/server-mutual-tls.md#L43): "> server, including mTLS settings. It means when mTLS is set, it is also > enabled for the management interface. To override the behavior, use > the `https-management-client-auth` property. # Using a dedicated truststore for mTLS"
- `truststore-paths` (4 lines in the documentation):
  - [server-keycloak-truststore.md:6](../../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L6): "\<@tmpl.guide title="Configuring trusted certificates" summary="Configure the {project_name} Truststore to communicate through TLS." includedOptions="truststore-paths tls-hostname-verifier"> When {project_name} communicates with external services or has an"
  - [server-keycloak-truststore.md:27](../../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L27): "unencrypted - meaning no password is expected. If you need an alternative path, use the `--truststore-paths` option to specify additional files or directories where PEM or PKCS12 files are located. Paths are relative to where you launched {project_name}, so"
  - [server-keycloak-truststore.md:40](../../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L40): "\<@kc.start parameters="--truststore-paths=/opt/truststore/myTrustStore.pfx,/opt/other-truststore/myOtherTrustStore.pem" />"
- `conf/truststores` (1 line in the documentation):
  - [server-keycloak-truststore.md:22](../../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L22): "you need additional certificates, which will be the case if you have self-signed or internal certificate authorities that are not recognized by the JRE, they can be included in the `conf/truststores` directory or subdirectories. The certs may be in PEM files, or PKCS12 files with extension `.p12`, `.pfx`, or `.pkcs12`. If in PKCS12, the certs must be"
- `conf/server.keystore` (1 line in the documentation):
  - [server-enabletls.md:36](../../../extracted_docs_md/keycloak/server-enabletls.md#L36): "When no keystore file is explicitly configured, but `http-enabled` is set to false, {project_name} looks for a `conf/server.keystore` file. As an alternative, you can use an existing keystore by running the"
- `tls-hostname-verifier` (2 lines in the documentation):
  - [server-keycloak-truststore.md:6](../../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L6): "\<@tmpl.guide title="Configuring trusted certificates" summary="Configure the {project_name} Truststore to communicate through TLS." includedOptions="truststore-paths tls-hostname-verifier"> When {project_name} communicates with external services or has an"
  - [server-keycloak-truststore.md:50](../../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L50): "You may refine how hostnames are verified by TLS connections with the `tls-hostname-verifier` property. - `DEFAULT` (the default) allows wildcards in subdomain names (e.g."

### B. Other code-like names in the requirements

A script took each word that looks like a setting, an option, a command, a file, an endpoint or a class from the requirements. It searched for the whole name in the documentation folder of the project (file contents and file names), in the system description (part C), and in the source repository of the project (file contents and file names). The repository also holds source files of documentation that are not in the documentation folder. Names that are on the fact sheet are not repeated here. A note after a name says when it is a standard name (a programming language, a library, a framework, a vendor or a standard defines it) or not a name. AI models made these notes from general knowledge. The table is an aid. It can miss a name, and it can list a word that is not a name of the product.

| Name | Where the search found it | Lines |
|---|---|---|
| `keycloak_server` | system description (part C). Each generator received this text. | See part C. |
| `KEYCLOAK_SSL_KEYSTORE_PASSWORD` | **not found** in the documentation folder, the system description and the repository | |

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

- [server-enabletls.md](../../../extracted_docs_md/keycloak/server-enabletls.md) (110 lines)
- [server-mutual-tls.md](../../../extracted_docs_md/keycloak/server-mutual-tls.md) (85 lines)
- [server-keycloak-truststore.md](../../../extracted_docs_md/keycloak/server-keycloak-truststore.md) (72 lines)
