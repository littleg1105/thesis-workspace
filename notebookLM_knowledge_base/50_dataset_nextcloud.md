# Dataset: Nextcloud (hand-curated, CVE-grounded)

Path A verdict: positive — per-run d_z = +0.90, p = 0.0028. KB is tiny (9 chunks), like mastodon — another counter-example to the KB-size hypothesis.

Path A N=20 result: see `60_results_path_a_reports.md` for the full `multi_run_report.json`.

---

## real_test_cases/nextcloud/user_stories.json

```json
{
  "project": "Nextcloud",
  "version": "28.x",
  "description": "Self-hosted file sync, sharing and collaboration platform",
  "user_stories": [
    {
      "id": "NC-US-001",
      "title": "File Sharing with Link",
      "story": "As a user, I want to share files via public links so that external collaborators can access them without creating an account",
      "acceptance_criteria": [
        "Public link can be generated for files and folders",
        "Link can be password protected",
        "Expiration date can be set on the link",
        "Download/view permissions can be controlled"
      ]
    },
    {
      "id": "NC-US-002",
      "title": "External Storage Integration",
      "story": "As an administrator, I want to configure external storage backends (S3, SMB) so that users can access existing file repositories through Nextcloud",
      "acceptance_criteria": [
        "Admin can add S3, SMB, SFTP storage backends",
        "Connection credentials are stored securely",
        "Users can browse and upload to external storage",
        "Storage can be mounted for specific users or groups"
      ]
    },
    {
      "id": "NC-US-003",
      "title": "Two-Factor Authentication",
      "story": "As a security administrator, I want to enforce two-factor authentication for all users so that account security is strengthened",
      "acceptance_criteria": [
        "TOTP authenticator can be enrolled",
        "WebAuthn/U2F devices can be registered",
        "2FA can be enforced for specific groups",
        "Backup codes are available for recovery"
      ]
    },
    {
      "id": "NC-US-004",
      "title": "OAuth2 Provider for Apps",
      "story": "As a developer, I want Nextcloud to act as an OAuth2 provider so that third-party apps can authenticate users and access their files",
      "acceptance_criteria": [
        "OAuth2 clients can be registered with redirect URIs",
        "Authorization code flow is supported",
        "Scopes can be requested for file access levels",
        "Users can revoke app access"
      ]
    },
    {
      "id": "NC-US-005",
      "title": "File Upload via WebDAV",
      "story": "As a user, I want to upload files via WebDAV so that I can sync files from desktop clients and mobile apps",
      "acceptance_criteria": [
        "Files can be uploaded via PUT request",
        "Large files support chunked uploads",
        "Conflicts are detected and handled",
        "Upload quotas are enforced"
      ]
    },
    {
      "id": "NC-US-006",
      "title": "User and Group Management",
      "story": "As an administrator, I want to manage users and groups so that I can control access to shared resources",
      "acceptance_criteria": [
        "Users can be created, disabled, and deleted",
        "Groups can be created and managed",
        "Users can be assigned to multiple groups",
        "Group admins can manage their own groups"
      ]
    },
    {
      "id": "NC-US-007",
      "title": "File Preview Generation",
      "story": "As a user, I want to see previews of images and documents so that I can quickly identify files without downloading them",
      "acceptance_criteria": [
        "Thumbnails are generated for images",
        "PDF and document previews are available",
        "Previews respect file permissions",
        "Preview generation handles various file formats"
      ]
    },
    {
      "id": "NC-US-008",
      "title": "Server-Side Encryption",
      "story": "As a security-conscious user, I want my files encrypted at rest so that storage administrators cannot read my data",
      "acceptance_criteria": [
        "Files are encrypted before storage",
        "Encryption keys are user-controlled",
        "Key recovery mechanism exists",
        "Encrypted files can still be shared"
      ]
    }
  ]
}

```

---

## real_test_cases/nextcloud/ground_truth.json

```json
{
  "project": "Nextcloud",
  "description": "Ground truth security requirements derived from CVEs and OWASP ASVS for Nextcloud file sharing platform",
  "sources": [
    "CVE-2024-37313 - 2FA bypass via non-expiring OAuth codes",
    "CVE-2024-37314 - OAuth2 client secrets stored in recoverable format",
    "CVE-2025-66512 - SVG sanitization allows CSP bypass",
    "CVE-2024-40749 - External storage credentials changeable without re-auth",
    "OWASP ASVS v4.0",
    "80+ documented CVEs"
  ],
  "ground_truth": [
    {
      "story_id": "NC-US-001",
      "requirements": [
        {
          "id": "NC-GT-001",
          "title": "Share Link Token Entropy",
          "description": "Public share link tokens must have at least 128 bits of entropy using CSPRNG. Predictable or sequential tokens must be prevented",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.3.1"
        },
        {
          "id": "NC-GT-002",
          "title": "Share Password Hashing",
          "description": "Share link passwords must be stored using bcrypt/Argon2, not MD5 or SHA1. Password verification must be timing-attack resistant",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.4.1"
        },
        {
          "id": "NC-GT-003",
          "title": "Share Link Brute Force Protection",
          "description": "Public share links must implement rate limiting on password attempts. Maximum 10 attempts per minute with lockout after repeated failures",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.2.1"
        },
        {
          "id": "NC-GT-004",
          "title": "Expiration Enforcement",
          "description": "Share expiration must be enforced server-side at access time. Expired shares must return 410 Gone, not cached content",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        }
      ]
    },
    {
      "story_id": "NC-US-002",
      "requirements": [
        {
          "id": "NC-GT-005",
          "title": "Re-Authentication for Credential Changes",
          "description": "Changing external storage credentials must require password re-entry. Admin password must be verified before updating sensitive storage configuration (CVE-2024-40749)",
          "asvs_category": "V2: Authentication",
          "cve_reference": "CVE-2024-40749"
        },
        {
          "id": "NC-GT-006",
          "title": "Storage Credential Encryption",
          "description": "External storage credentials must be encrypted at rest using AES-256. Credentials must never appear in logs or error messages",
          "asvs_category": "V8: Data Protection",
          "cve_reference": "ASVS V8.3.1"
        },
        {
          "id": "NC-GT-007",
          "title": "SSRF Prevention in Storage Config",
          "description": "External storage endpoints must be validated against SSRF attacks. Private/internal IPs must be blocked unless explicitly allowed",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.2.5"
        },
        {
          "id": "NC-GT-008",
          "title": "Storage Path Traversal Prevention",
          "description": "External storage paths must prevent directory traversal attacks. Paths containing .. or absolute paths must be rejected",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.3.1"
        }
      ]
    },
    {
      "story_id": "NC-US-003",
      "requirements": [
        {
          "id": "NC-GT-009",
          "title": "2FA Code Expiration",
          "description": "Two-factor authentication codes must expire after single use or within 30 seconds. OAuth flows must require fresh 2FA verification, not cached approval (CVE-2024-37313)",
          "asvs_category": "V2: Authentication",
          "cve_reference": "CVE-2024-37313"
        },
        {
          "id": "NC-GT-010",
          "title": "2FA Replay Prevention",
          "description": "TOTP codes must track recently used codes and reject replays within the validity window. Each code can only be used once",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.8.5"
        },
        {
          "id": "NC-GT-011",
          "title": "Backup Code Single Use",
          "description": "2FA backup codes must be marked as used immediately upon successful authentication. Used codes must be rejected on subsequent attempts",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.8.4"
        },
        {
          "id": "NC-GT-012",
          "title": "2FA Bypass Prevention",
          "description": "All authentication paths must require 2FA when enabled. API endpoints, app passwords, and OAuth must not bypass 2FA requirement",
          "asvs_category": "V2: Authentication",
          "cve_reference": "CVE-2024-37313"
        }
      ]
    },
    {
      "story_id": "NC-US-004",
      "requirements": [
        {
          "id": "NC-GT-013",
          "title": "OAuth Client Secret Storage",
          "description": "OAuth2 client secrets must be stored hashed, not encrypted or plaintext. Even with database access, secrets should not be recoverable (CVE-2024-37314)",
          "asvs_category": "V2: Authentication",
          "cve_reference": "CVE-2024-37314"
        },
        {
          "id": "NC-GT-014",
          "title": "Authorization Code Single Use",
          "description": "OAuth authorization codes must be single-use with maximum 60 second lifetime. Reuse of codes must invalidate all tokens from that grant",
          "asvs_category": "V2: Authentication",
          "cve_reference": "RFC 6749"
        },
        {
          "id": "NC-GT-015",
          "title": "Redirect URI Exact Match",
          "description": "OAuth redirect URIs must be validated with exact string match. No wildcards, partial matching, or query parameter variations allowed",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.1.5"
        },
        {
          "id": "NC-GT-016",
          "title": "Scope Validation",
          "description": "OAuth scopes must be validated against registered client scopes. Requesting unregistered scopes must fail authorization",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        }
      ]
    },
    {
      "story_id": "NC-US-005",
      "requirements": [
        {
          "id": "NC-GT-017",
          "title": "WebDAV Path Canonicalization",
          "description": "WebDAV request paths must be canonicalized before access control checks. URL encoding, double slashes, and path traversal must be normalized",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.1.3"
        },
        {
          "id": "NC-GT-018",
          "title": "Quota Enforcement Before Upload",
          "description": "Upload quota must be checked before accepting file data. Oversized uploads must be rejected early, not after transfer completes",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.1.1"
        },
        {
          "id": "NC-GT-019",
          "title": "Chunked Upload Security",
          "description": "Chunked upload sessions must be authenticated per-chunk. Session hijacking must not allow unauthorized chunk uploads",
          "asvs_category": "V3: Session Management",
          "cve_reference": "ASVS V3.5.1"
        },
        {
          "id": "NC-GT-020",
          "title": "Upload Filename Sanitization",
          "description": "Uploaded filenames must be sanitized to remove path separators, null bytes, and dangerous extensions. Files must not execute on the server",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.3.4"
        }
      ]
    },
    {
      "story_id": "NC-US-006",
      "requirements": [
        {
          "id": "NC-GT-021",
          "title": "Admin Action Authorization",
          "description": "Administrative actions must verify current user has admin privileges. Privilege checks must occur at each action, not just login",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "NC-GT-022",
          "title": "User Enumeration Prevention",
          "description": "API responses must not reveal whether a username exists. Login failures and user lookups must return consistent errors",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.5.3"
        },
        {
          "id": "NC-GT-023",
          "title": "Group Admin Scope Limits",
          "description": "Group administrators can only manage users within their groups. Cross-group user management must be prevented",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.2.1"
        }
      ]
    },
    {
      "story_id": "NC-US-007",
      "requirements": [
        {
          "id": "NC-GT-024",
          "title": "SVG Sanitization",
          "description": "SVG file previews must strip all JavaScript, event handlers, and external references. CSP bypass via SVG must be prevented (CVE-2025-66512)",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "CVE-2025-66512"
        },
        {
          "id": "NC-GT-025",
          "title": "Preview Permission Check",
          "description": "Preview generation and access must respect file permissions. Users without file access must not see previews",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.3"
        },
        {
          "id": "NC-GT-026",
          "title": "Preview Size Limits",
          "description": "Preview generation must limit processing time and output size to prevent DoS. Large files must use progressive preview generation",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.1.2"
        }
      ]
    },
    {
      "story_id": "NC-US-008",
      "requirements": [
        {
          "id": "NC-GT-027",
          "title": "Encryption Key Derivation",
          "description": "File encryption keys must be derived using PBKDF2/Argon2 with user password. Master keys must not be stored in recoverable form",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.2.1"
        },
        {
          "id": "NC-GT-028",
          "title": "Key Recovery Security",
          "description": "Recovery keys must be stored encrypted and require admin authentication to use. Key recovery must be logged and auditable",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.4.2"
        },
        {
          "id": "NC-GT-029",
          "title": "Encrypted Sharing Keys",
          "description": "When sharing encrypted files, share keys must be re-encrypted for the recipient. Original encryption keys must never be shared directly",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.2.6"
        }
      ]
    }
  ]
}

```

---

## real_test_cases/nextcloud/system_context.yaml

```yaml
# System Context for Nextcloud
# Self-Hosted File Sync and Collaboration Platform

system:
  name: "Nextcloud"
  description: "Self-hosted file sync, sharing and collaboration platform with extensive app ecosystem"
  version: "28.x"
  type: "file_sharing_platform"

architecture:
  type: "web_application"
  deployment: "on_premise"
  cloud_provider: "self_hosted"

  components:
    - name: "nextcloud_server"
      type: "web_application"
      technology: "PHP"
      description: "Core Nextcloud application"

    - name: "web_interface"
      type: "spa"
      technology: "Vue.js"
      description: "Web-based user interface"

    - name: "database"
      type: "relational"
      technology: "PostgreSQL/MySQL/SQLite"
      description: "Metadata and user storage"

    - name: "object_storage"
      type: "file_storage"
      technology: "Local/S3/Swift"
      description: "File storage backend"

    - name: "redis_cache"
      type: "cache"
      technology: "Redis"
      description: "Session and file locking cache"

  protocols:
    - name: "WebDAV"
      description: "File sync protocol"
    - name: "CalDAV"
      description: "Calendar sync"
    - name: "CardDAV"
      description: "Contact sync"
    - name: "OCS API"
      description: "Nextcloud-specific REST API"

security:
  authentication:
    methods:
      - "password"
      - "totp"
      - "webauthn"
      - "saml"
      - "ldap"
      - "app_passwords"
    mfa_enabled: true
    session_type: "server_side"

  authorization:
    model: "rbac"
    features:
      - "file_permissions"
      - "share_permissions"
      - "group_folders"
      - "admin_delegation"

  data_classification:
    - category: "user_files"
      sensitivity: "variable"
      examples: ["documents", "photos", "videos"]

    - category: "credentials"
      sensitivity: "critical"
      examples: ["passwords", "app_passwords", "oauth_secrets"]

    - category: "encryption_keys"
      sensitivity: "critical"
      examples: ["master_keys", "user_keys", "recovery_keys"]

    - category: "metadata"
      sensitivity: "high"
      examples: ["file_names", "share_links", "activity_logs"]

    - category: "external_storage"
      sensitivity: "high"
      examples: ["s3_credentials", "smb_passwords", "sftp_keys"]

compliance:
  frameworks:
    - "OWASP ASVS"
    - "ISO 27001"

  regulations:
    - "GDPR"
    - "HIPAA"

threat_model:
  assets:
    - "User files"
    - "Authentication credentials"
    - "Encryption keys"
    - "Share links"
    - "External storage credentials"
    - "User metadata"

  threat_agents:
    - category: "external_attacker"
      capability: "advanced"
      motivation: "data_theft"
      attack_vectors: ["public_share_abuse", "authentication_bypass", "injection"]

    - category: "malicious_user"
      capability: "intermediate"
      motivation: "privilege_escalation"
      attack_vectors: ["share_manipulation", "quota_bypass", "unauthorized_access"]

    - category: "storage_admin"
      capability: "advanced"
      motivation: "data_exfiltration"
      attack_vectors: ["encryption_bypass", "backup_access"]

known_vulnerabilities:
  - cve: "CVE-2024-37313"
    severity: "High"
    type: "2FA Bypass"
    description: "OAuth codes not expiring, allowing indefinite reuse"

  - cve: "CVE-2024-37314"
    severity: "High"
    type: "Credential Storage"
    description: "OAuth2 client secrets stored in recoverable format"

  - cve: "CVE-2025-66512"
    severity: "Medium"
    type: "XSS/CSP Bypass"
    description: "Missing SVG sanitization allows CSP bypass"

  - cve: "CVE-2024-40749"
    severity: "Medium"
    type: "ACL Violation"
    description: "Admins could change storage credentials without password confirmation"

```
