# Dataset: Bitwarden (hand-curated, CVE-grounded)

Path A verdict: NULL — per-run d_z = +0.029, p = 0.97. Notable because pilot v1's single-run framing had reported '+100% RAG benefit' on bitwarden; the multi-run methodology revealed that headline was a sampling artefact.

Path A N=20 result: see `60_results_path_a_reports.md` for the full `multi_run_report.json`.

---

## real_test_cases/bitwarden/user_stories.json

```json
{
  "project": "Bitwarden",
  "description": "Password manager with zero-knowledge encryption",
  "user_stories": [
    {
      "id": "BW-US-001",
      "title": "User Registration and Account Creation",
      "story": "As a new user, I want to create a Bitwarden account with my email and master password so I can start storing my credentials securely",
      "acceptance_criteria": [
        "User provides email and master password",
        "Password hint can be optionally provided",
        "Account is created with encrypted vault",
        "Email verification is sent"
      ]
    },
    {
      "id": "BW-US-002",
      "title": "Vault Unlock with Master Password",
      "story": "As a user, I want to unlock my vault using my master password so I can access my stored credentials",
      "acceptance_criteria": [
        "User enters master password",
        "Vault decryption key is derived from password",
        "Vault items are decrypted client-side",
        "Failed attempts are tracked"
      ]
    },
    {
      "id": "BW-US-003",
      "title": "Biometric Unlock Setup",
      "story": "As a user, I want to enable biometric unlock (fingerprint/face) so I can access my vault more conveniently on my device",
      "acceptance_criteria": [
        "User has previously authenticated with master password",
        "Biometric key is securely stored on device",
        "Biometric unlock works without network access",
        "User can disable biometric unlock"
      ]
    },
    {
      "id": "BW-US-004",
      "title": "Two-Factor Authentication Setup",
      "story": "As a user, I want to enable 2FA with TOTP or WebAuthn so I have an additional layer of security on my account",
      "acceptance_criteria": [
        "User can enable TOTP authenticator",
        "User can register WebAuthn/FIDO2 devices",
        "Backup codes are provided",
        "2FA is required on new device logins"
      ]
    },
    {
      "id": "BW-US-005",
      "title": "Credential Storage and Retrieval",
      "story": "As a user, I want to store and retrieve my passwords, notes, and card details securely in my vault",
      "acceptance_criteria": [
        "Items are encrypted before storage",
        "Decryption happens client-side only",
        "Custom fields can be added",
        "Items can be organized in folders"
      ]
    },
    {
      "id": "BW-US-006",
      "title": "File Attachment Upload",
      "story": "As a user, I want to attach files to my vault items so I can store sensitive documents alongside credentials",
      "acceptance_criteria": [
        "Files are encrypted before upload",
        "Each file has unique encryption key",
        "File size limits are enforced",
        "Files can be downloaded and decrypted"
      ]
    },
    {
      "id": "BW-US-007",
      "title": "Organization Vault Sharing",
      "story": "As an organization admin, I want to share credentials with team members through collections so we can manage shared access securely",
      "acceptance_criteria": [
        "Items can be shared to collections",
        "Collection access is role-based",
        "Encryption keys are shared securely",
        "Access can be revoked"
      ]
    },
    {
      "id": "BW-US-008",
      "title": "API Token Authentication",
      "story": "As a developer, I want to authenticate to the Bitwarden API using tokens so I can programmatically access my vault",
      "acceptance_criteria": [
        "Personal API keys can be generated",
        "Tokens have configurable expiration",
        "Tokens can be revoked",
        "Rate limiting is applied"
      ]
    }
  ]
}

```

---

## real_test_cases/bitwarden/ground_truth.json

```json
{
  "project": "Bitwarden",
  "description": "Ground truth security requirements derived from CVEs and OWASP ASVS for Bitwarden password manager",
  "sources": [
    "CVE-2023-27706 - Biometric keys accessible to unprivileged processes on Windows",
    "CVE-2023-38840 - Sensitive info extractable from Bitwarden.exe process memory",
    "Cure53 security audit reports 2018-2024",
    "OWASP ASVS v4.0"
  ],
  "ground_truth": [
    {
      "story_id": "BW-US-001",
      "requirements": [
        {
          "id": "BW-GT-001",
          "title": "Master Password Strength Enforcement",
          "description": "Registration must enforce minimum master password strength: 12 characters minimum, reject commonly breached passwords. Weak passwords must be rejected with clear guidance",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.1.1"
        },
        {
          "id": "BW-GT-002",
          "title": "Key Derivation Security",
          "description": "Master password must be processed through PBKDF2-SHA256 with minimum 600,000 iterations before use. Raw password must never be transmitted or stored",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.4.1"
        },
        {
          "id": "BW-GT-003",
          "title": "Email Verification Required",
          "description": "Account activation must require email verification. Unverified accounts must have restricted functionality to prevent abuse",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.1.4"
        },
        {
          "id": "BW-GT-004",
          "title": "Secure Vault Initialization",
          "description": "New vault must be initialized with randomly generated encryption keys using cryptographically secure random number generator. Keys must be derived from master password using approved KDF",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.2.1"
        }
      ]
    },
    {
      "story_id": "BW-US-002",
      "requirements": [
        {
          "id": "BW-GT-005",
          "title": "Client-Side Decryption Only",
          "description": "Vault decryption must occur exclusively on client side. Server must never receive or process plaintext vault data or master password",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "Zero-Knowledge Architecture"
        },
        {
          "id": "BW-GT-006",
          "title": "Memory Protection for Secrets",
          "description": "Decrypted vault data and master password must be cleared from memory immediately after use. Memory must be overwritten to prevent extraction (CVE-2023-38840)",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "CVE-2023-38840"
        },
        {
          "id": "BW-GT-007",
          "title": "Failed Unlock Attempt Throttling",
          "description": "Repeated failed unlock attempts must trigger progressive delays or temporary lockout. Brute force attacks must be detected and blocked",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.2.1"
        },
        {
          "id": "BW-GT-008",
          "title": "Vault Auto-Lock Timeout",
          "description": "Vault must automatically lock after configurable idle timeout. Default timeout must be security-conscious (e.g., 15 minutes). Lock must clear decrypted data from memory",
          "asvs_category": "V3: Session Management",
          "cve_reference": "ASVS V3.3.1"
        }
      ]
    },
    {
      "story_id": "BW-US-003",
      "requirements": [
        {
          "id": "BW-GT-009",
          "title": "Biometric Key OS-Level Protection",
          "description": "Biometric unlock keys must be stored in OS-provided secure storage (Windows DPAPI, macOS Keychain, Android Keystore) with process-level isolation. Keys must not be accessible to other processes (CVE-2023-27706)",
          "asvs_category": "V2: Authentication",
          "cve_reference": "CVE-2023-27706"
        },
        {
          "id": "BW-GT-010",
          "title": "Biometric Key Scope Restriction",
          "description": "Biometric keys must be bound to specific device and user. Keys must not be exportable or transferable. Compromise of one device must not affect other devices",
          "asvs_category": "V2: Authentication",
          "cve_reference": "CVE-2023-27706"
        },
        {
          "id": "BW-GT-011",
          "title": "Master Password Fallback Requirement",
          "description": "Biometric unlock must require periodic master password verification (e.g., every 14 days). Master password must be required after biometric failures",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.8.3"
        }
      ]
    },
    {
      "story_id": "BW-US-004",
      "requirements": [
        {
          "id": "BW-GT-012",
          "title": "TOTP Seed Secure Storage",
          "description": "TOTP authenticator seeds must be encrypted at rest with user's vault key. Seeds must never be logged or exposed in error messages",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V2.4.1"
        },
        {
          "id": "BW-GT-013",
          "title": "WebAuthn Challenge-Response Security",
          "description": "WebAuthn registration and authentication must use cryptographically secure random challenges. Challenge reuse and replay attacks must be prevented",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.8.1"
        },
        {
          "id": "BW-GT-014",
          "title": "Backup Code Single-Use Enforcement",
          "description": "Recovery/backup codes must be single-use and invalidated immediately after use. Used codes must be tracked to prevent reuse attacks",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.8.4"
        },
        {
          "id": "BW-GT-015",
          "title": "2FA Bypass Prevention",
          "description": "2FA must be enforced on all authentication endpoints. Session tokens must not allow 2FA bypass once enabled",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.8.2"
        }
      ]
    },
    {
      "story_id": "BW-US-005",
      "requirements": [
        {
          "id": "BW-GT-016",
          "title": "End-to-End Encryption for Vault Items",
          "description": "All vault item fields (username, password, notes, custom fields) must be encrypted with AES-256 before leaving client. Server must only store ciphertext",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.1.1"
        },
        {
          "id": "BW-GT-017",
          "title": "Per-Item Encryption Key Derivation",
          "description": "Each vault item must use unique derived encryption key. Compromise of one item's key must not expose other items",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.2.2"
        },
        {
          "id": "BW-GT-018",
          "title": "Cryptographic Authentication of Ciphertext",
          "description": "All encrypted vault data must include authentication tag (HMAC or AEAD). Tampered ciphertext must be detected and rejected before decryption",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.2.3"
        }
      ]
    },
    {
      "story_id": "BW-US-006",
      "requirements": [
        {
          "id": "BW-GT-019",
          "title": "File Attachment Individual Encryption",
          "description": "Each file attachment must be encrypted with its own unique key before upload. File encryption must use authenticated encryption (AEAD)",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.1.1"
        },
        {
          "id": "BW-GT-020",
          "title": "File Type Validation",
          "description": "Uploaded file types must be validated by content (magic bytes) not just extension. Malicious file types must be rejected",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.3.1"
        },
        {
          "id": "BW-GT-021",
          "title": "File Size and Quota Enforcement",
          "description": "File size limits must be enforced both client-side and server-side. Total attachment quota per vault must be enforced",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.3.2"
        }
      ]
    },
    {
      "story_id": "BW-US-007",
      "requirements": [
        {
          "id": "BW-GT-022",
          "title": "Secure Key Exchange for Sharing",
          "description": "Shared item encryption keys must be exchanged using asymmetric encryption (RSA-2048 minimum). Shared keys must never traverse network in plaintext",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.2.4"
        },
        {
          "id": "BW-GT-023",
          "title": "Role-Based Collection Access Control",
          "description": "Collection access must be enforced based on user role (Owner, Admin, Manager, User). Role escalation must require authorization",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "BW-GT-024",
          "title": "Access Revocation Immediacy",
          "description": "When user access is revoked, all shared encryption keys must be re-encrypted excluding revoked user. Revocation must take effect immediately",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.3.1"
        }
      ]
    },
    {
      "story_id": "BW-US-008",
      "requirements": [
        {
          "id": "BW-GT-025",
          "title": "API Token Secure Generation",
          "description": "API tokens must be generated using cryptographically secure random number generator with minimum 256 bits of entropy. Tokens must be unique and unpredictable",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.5.1"
        },
        {
          "id": "BW-GT-026",
          "title": "Token Scope Restriction",
          "description": "API tokens must be scopable to specific permissions. Full-access tokens must require explicit acknowledgment of risk",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.2"
        },
        {
          "id": "BW-GT-027",
          "title": "API Rate Limiting",
          "description": "API endpoints must enforce rate limiting per token and per IP. Excessive requests must result in temporary blocking",
          "asvs_category": "V13: API and Web Service",
          "cve_reference": "ASVS V13.2.5"
        }
      ]
    }
  ]
}

```

---

## real_test_cases/bitwarden/system_context.yaml

```yaml
project:
  name: Bitwarden Server
  description: Open-source password manager with zero-knowledge architecture, providing secure credential storage, sync, and sharing across devices
  tech_stack:
    - language: C#
    - framework: ASP.NET Core
    - database: SQL Server
    - deployment: Docker containers
  security_profile: Critical - handles highly sensitive credential data

features:
  authentication:
    - Email/password authentication with master password
    - Two-factor authentication (TOTP, WebAuthn/FIDO2, Email, Duo)
    - Biometric unlock (fingerprint, face recognition)
    - Password hint recovery
    - Account recovery via emergency access

  encryption:
    - Zero-knowledge architecture - server never has plaintext access
    - AES-256-CBC for vault encryption
    - PBKDF2-SHA256 for key derivation (600,000 iterations)
    - RSA-2048 for asymmetric operations
    - Encrypted key exchange for sharing

  vault_management:
    - Password/credential storage with encryption
    - Secure notes with full encryption
    - File attachments with per-file encryption
    - Folder organization
    - Custom fields support

  organization_features:
    - Team/organization vaults with shared items
    - Role-based access control (Owner, Admin, Manager, User)
    - Collection-based item grouping
    - Policy enforcement (password requirements, 2FA mandate)
    - Event logging and audit trails

  sync_and_access:
    - Real-time sync across browser extensions, desktop, mobile
    - API access with OAuth2 tokens
    - CLI tool with session tokens
    - Emergency access delegation
    - Account takeover protection

data_sensitivity:
  critical:
    - Master passwords (never stored plaintext)
    - Vault encryption keys
    - TOTP seeds
    - Recovery codes
  high:
    - User credentials
    - API tokens
    - Session tokens
    - Organization policies
  medium:
    - User preferences
    - Device information
    - Sync metadata

compliance:
  - SOC 2 Type II certified
  - GDPR compliant
  - HIPAA compliant (with BAA)
  - Third-party security audits by Cure53

```
