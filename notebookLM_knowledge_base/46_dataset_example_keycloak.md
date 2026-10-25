# Dataset Example: Keycloak (hand-curated, CVE-grounded)

This is the **complete dataset** for keycloak as used in Path A. It illustrates the hand-curated track: user stories written manually based on the project's actual feature set, and ground truth derived from real CVE history plus OWASP ASVS controls.

**Project context:** Keycloak is an Identity and Access Management (IAM) solution supporting OpenID Connect, OAuth 2.0, and SAML. Path A result for keycloak: per-run d_z = +1.544, p = 0.0002 (significant POSITIVE RAG effect).

**Why keycloak is 'the anchor':** It is the only project with three independent pilots that all agree the methodology returns the same verdict — v2 N=10 gave d_z=+1.95, v3 N=10 gave +1.07, Path A N=20 gave +1.54. Same project, same hand-curated CVE-aligned ground truth, methodology-stable result.

---

## real_test_cases/keycloak/user_stories.json

```json
{
  "project": "Keycloak",
  "version": "23.0.x",
  "description": "Identity and Access Management (IAM) solution supporting OpenID Connect, OAuth 2.0, and SAML",
  "user_stories": [
    {
      "id": "KC-US-001",
      "title": "OIDC Authorization Code Flow",
      "story": "As an application developer, I want to integrate my application with Keycloak using OpenID Connect authorization code flow so that users can authenticate securely without my application handling credentials directly",
      "acceptance_criteria": [
        "Application can register as an OIDC client with Keycloak",
        "Users are redirected to Keycloak for authentication",
        "Authorization code is exchanged for tokens",
        "ID token contains user identity claims",
        "Access token can be used to access protected resources"
      ]
    },
    {
      "id": "KC-US-002",
      "title": "Redirect URI Configuration",
      "story": "As an application administrator, I want to configure allowed redirect URIs for my OIDC client so that after authentication users are redirected back to my application",
      "acceptance_criteria": [
        "Admin can specify multiple redirect URIs per client",
        "Redirect URIs support wildcards for subdomains",
        "Invalid redirect URIs are rejected during authorization",
        "Users are redirected to the specified URI after login"
      ]
    },
    {
      "id": "KC-US-003",
      "title": "OAuth2 Token Management",
      "story": "As a resource server, I want to validate and introspect OAuth2 tokens so that I can authorize API requests from clients",
      "acceptance_criteria": [
        "Access tokens can be validated locally using public keys",
        "Token introspection endpoint returns token status",
        "Expired tokens are rejected",
        "Revoked tokens are invalidated across all services"
      ]
    },
    {
      "id": "KC-US-004",
      "title": "Multi-Factor Authentication Setup",
      "story": "As a security administrator, I want to enforce multi-factor authentication for users so that account compromise requires more than just stolen passwords",
      "acceptance_criteria": [
        "Users can enroll TOTP authenticators",
        "WebAuthn/FIDO2 devices can be registered",
        "MFA can be required conditionally based on role or risk",
        "Backup codes are available for account recovery"
      ]
    },
    {
      "id": "KC-US-005",
      "title": "User Federation with LDAP",
      "story": "As an enterprise administrator, I want to federate user authentication with our existing LDAP directory so that employees can use their corporate credentials",
      "acceptance_criteria": [
        "LDAP connection can be configured with bind credentials",
        "Users can authenticate using LDAP credentials",
        "User attributes are synchronized from LDAP",
        "Group memberships are mapped to Keycloak roles"
      ]
    },
    {
      "id": "KC-US-006",
      "title": "Client Registration",
      "story": "As a developer, I want to register new OIDC/OAuth2 clients with Keycloak so that my applications can authenticate users and request API access",
      "acceptance_criteria": [
        "Client ID and secret are generated during registration",
        "Client can be configured as public or confidential",
        "Allowed grant types can be specified",
        "Token lifetimes can be customized per client"
      ]
    },
    {
      "id": "KC-US-007",
      "title": "JWT Token Signing",
      "story": "As a security architect, I want Keycloak to sign JWT tokens with strong cryptographic algorithms so that tokens cannot be forged or tampered with",
      "acceptance_criteria": [
        "Tokens are signed using RS256 or stronger algorithm",
        "Public keys are available via JWKS endpoint",
        "Key rotation is supported without service interruption",
        "Signature validation is required for token acceptance"
      ]
    },
    {
      "id": "KC-US-008",
      "title": "Session Management",
      "story": "As a security administrator, I want to manage user sessions across all applications so that I can enforce security policies and respond to incidents",
      "acceptance_criteria": [
        "Active sessions are visible in admin console",
        "Sessions can be terminated individually or globally",
        "Session timeouts are configurable",
        "Concurrent session limits can be enforced"
      ]
    }
  ]
}

```

---

## real_test_cases/keycloak/ground_truth.json

```json
{
  "project": "Keycloak",
  "description": "Ground truth security requirements derived from CVEs and OWASP ASVS for Keycloak OIDC/OAuth2 features",
  "sources": [
    "CVE-2023-6927 - Open redirect via wildcard bypass",
    "CVE-2023-6291 - Redirect validation bypass via HTTP Basic Auth",
    "OWASP ASVS v4.0",
    "RFC 6749 OAuth 2.0",
    "OpenID Connect Core 1.0"
  ],
  "ground_truth": [
    {
      "story_id": "KC-US-001",
      "requirements": [
        {
          "id": "KC-GT-001",
          "title": "Authorization Code PKCE Enforcement",
          "description": "The authorization code flow must enforce PKCE (Proof Key for Code Exchange) for all public clients to prevent authorization code interception attacks",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.1.11"
        },
        {
          "id": "KC-GT-002",
          "title": "State Parameter Validation",
          "description": "The OAuth2 state parameter must be validated to prevent CSRF attacks during the authorization flow. The state must be cryptographically bound to the user session",
          "asvs_category": "V3: Session Management",
          "cve_reference": "ASVS V3.5.2"
        },
        {
          "id": "KC-GT-003",
          "title": "Authorization Code Single Use",
          "description": "Authorization codes must be single-use and expire within 60 seconds. Reuse of codes must invalidate all tokens issued with that code",
          "asvs_category": "V2: Authentication",
          "cve_reference": "RFC 6749 Section 4.1.2"
        }
      ]
    },
    {
      "story_id": "KC-US-002",
      "requirements": [
        {
          "id": "KC-GT-004",
          "title": "Exact Redirect URI Matching",
          "description": "Redirect URIs must be validated using exact string matching. Wildcard patterns in redirect URIs must be rejected or strictly validated to prevent open redirect attacks (CVE-2023-6927)",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "CVE-2023-6927"
        },
        {
          "id": "KC-GT-005",
          "title": "URL Canonicalization Before Redirect Validation",
          "description": "Redirect URIs must be canonicalized (URL decoded, normalized) before comparison. HTTP Basic Auth credentials embedded in URIs must be stripped before validation (CVE-2023-6291)",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "CVE-2023-6291"
        },
        {
          "id": "KC-GT-006",
          "title": "Redirect URI Scheme Restriction",
          "description": "Redirect URIs must only allow https:// scheme for web applications in production. Custom URI schemes must be validated against a whitelist for native applications",
          "asvs_category": "V9: Communication",
          "cve_reference": "ASVS V9.1.1"
        },
        {
          "id": "KC-GT-007",
          "title": "Localhost Redirect Restriction",
          "description": "Localhost redirect URIs (127.0.0.1, localhost) must only be allowed for development or explicitly configured native clients, not production web clients",
          "asvs_category": "V14: Configuration",
          "cve_reference": "OAuth 2.0 Security BCP"
        }
      ]
    },
    {
      "story_id": "KC-US-003",
      "requirements": [
        {
          "id": "KC-GT-008",
          "title": "Token Signature Verification",
          "description": "All JWT tokens must have their signatures cryptographically verified before accepting any claims. Unsigned tokens (alg: none) must be rejected",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.2.1"
        },
        {
          "id": "KC-GT-009",
          "title": "Token Expiration Enforcement",
          "description": "Token expiration claims (exp) must be validated with clock skew tolerance no greater than 60 seconds. Expired tokens must be rejected immediately",
          "asvs_category": "V3: Session Management",
          "cve_reference": "ASVS V3.5.3"
        },
        {
          "id": "KC-GT-010",
          "title": "Token Audience Validation",
          "description": "The audience (aud) claim must be validated to ensure the token was issued for the validating resource server. Tokens with mismatched audience must be rejected",
          "asvs_category": "V4: Access Control",
          "cve_reference": "RFC 7519 Section 4.1.3"
        },
        {
          "id": "KC-GT-011",
          "title": "Token Revocation Propagation",
          "description": "Token revocation must propagate to all resource servers within 5 minutes. Introspection endpoints must return revocation status accurately",
          "asvs_category": "V3: Session Management",
          "cve_reference": "RFC 7009"
        }
      ]
    },
    {
      "story_id": "KC-US-004",
      "requirements": [
        {
          "id": "KC-GT-012",
          "title": "MFA Token Rate Limiting",
          "description": "TOTP and OTP verification must implement rate limiting to prevent brute force attacks. Maximum 5 attempts per minute with exponential backoff",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.4.1"
        },
        {
          "id": "KC-GT-013",
          "title": "WebAuthn Origin Validation",
          "description": "WebAuthn authentication must validate the origin matches the relying party ID to prevent phishing attacks",
          "asvs_category": "V2: Authentication",
          "cve_reference": "WebAuthn Spec"
        },
        {
          "id": "KC-GT-014",
          "title": "Backup Code Secure Storage",
          "description": "MFA backup codes must be stored hashed with a per-user salt. Plain text backup codes must never be stored or logged",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V2.4.4"
        }
      ]
    },
    {
      "story_id": "KC-US-005",
      "requirements": [
        {
          "id": "KC-GT-015",
          "title": "LDAP Bind Credential Protection",
          "description": "LDAP bind credentials must be encrypted at rest using AES-256 or equivalent. Credentials must not appear in logs or error messages",
          "asvs_category": "V8: Data Protection",
          "cve_reference": "ASVS V8.3.1"
        },
        {
          "id": "KC-GT-016",
          "title": "LDAP Injection Prevention",
          "description": "All user inputs used in LDAP queries must be sanitized to prevent LDAP injection attacks. Special characters must be escaped according to RFC 2254",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.3.7"
        },
        {
          "id": "KC-GT-017",
          "title": "LDAPS Transport Security",
          "description": "LDAP connections must use LDAPS (TLS) or StartTLS. Plain LDAP connections must be disabled in production",
          "asvs_category": "V9: Communication",
          "cve_reference": "ASVS V9.1.1"
        }
      ]
    },
    {
      "story_id": "KC-US-006",
      "requirements": [
        {
          "id": "KC-GT-018",
          "title": "Client Secret Entropy",
          "description": "Generated client secrets must have at least 256 bits of entropy using a cryptographically secure random number generator",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.3.1"
        },
        {
          "id": "KC-GT-019",
          "title": "Client Secret Hashing",
          "description": "Client secrets must be stored hashed using bcrypt, scrypt, or Argon2. Plain text secrets must never be stored in the database",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.4.1"
        },
        {
          "id": "KC-GT-020",
          "title": "Client Authentication Verification",
          "description": "Confidential clients must authenticate on every token request. Public clients must not be allowed to use client credentials grant",
          "asvs_category": "V4: Access Control",
          "cve_reference": "RFC 6749 Section 2.3"
        }
      ]
    },
    {
      "story_id": "KC-US-007",
      "requirements": [
        {
          "id": "KC-GT-021",
          "title": "Algorithm None Rejection",
          "description": "JWT tokens with algorithm 'none' or empty algorithm must be rejected. Only explicitly configured algorithms must be accepted",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V3.5.3"
        },
        {
          "id": "KC-GT-022",
          "title": "Minimum RSA Key Size",
          "description": "RSA signing keys must be at least 2048 bits. Keys smaller than 2048 bits must be rejected during configuration",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.2.5"
        },
        {
          "id": "KC-GT-023",
          "title": "Key Rotation Without Downtime",
          "description": "Key rotation must support overlap period where both old and new keys are valid. JWKS endpoint must serve all active keys",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "Best Practice"
        }
      ]
    },
    {
      "story_id": "KC-US-008",
      "requirements": [
        {
          "id": "KC-GT-024",
          "title": "Session Fixation Prevention",
          "description": "Session identifiers must be regenerated after successful authentication to prevent session fixation attacks",
          "asvs_category": "V3: Session Management",
          "cve_reference": "ASVS V3.2.1"
        },
        {
          "id": "KC-GT-025",
          "title": "Session Timeout Configuration",
          "description": "Session idle timeout and absolute timeout must be configurable. Default idle timeout should not exceed 30 minutes",
          "asvs_category": "V3: Session Management",
          "cve_reference": "ASVS V3.3.1"
        },
        {
          "id": "KC-GT-026",
          "title": "Concurrent Session Limits",
          "description": "Administrators must be able to configure maximum concurrent sessions per user. Exceeding limits must terminate oldest sessions",
          "asvs_category": "V3: Session Management",
          "cve_reference": "ASVS V3.7.1"
        },
        {
          "id": "KC-GT-027",
          "title": "Session Audit Logging",
          "description": "Session creation, termination, and administrative actions must be logged with user identity, IP address, and timestamp",
          "asvs_category": "V7: Error Handling and Logging",
          "cve_reference": "ASVS V7.1.1"
        }
      ]
    }
  ]
}

```

---

## real_test_cases/keycloak/system_context.yaml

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
