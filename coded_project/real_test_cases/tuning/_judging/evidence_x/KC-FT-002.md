# Evidence for story KC-FT-002

Product: keycloak

Documentation folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/extracted_docs_md/keycloak

Repository folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/repos/keycloak

## Story block

As a platform engineer, I want to package our identity server as a container image that talks to our production database and includes our custom extensions, so that every deployment starts the same way without extra setup.

Acceptance criteria:

1. Database login details must never be stored in plain text inside the image or exposed to people who can read the image.
2. The image must start with the production database already chosen, so operators do not repeat that setup at every container start.
3. The public address of the server must be set correctly for production and must not stay at a local test value.
4. Custom extensions must be added to the image before the server is prepared, so the final image really contains them.
5. Only the files needed to run the server are copied into the final image, which keeps the image small and reduces attack surface.

## System description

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

This product has no fact sheet and no documentation excerpts in this file. Check each project-specific claim of an item by search: first the documentation folder, then the repository folder.
