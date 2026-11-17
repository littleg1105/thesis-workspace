# Evidence for story BW-TR-002

Product: bitwarden

Documentation folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden-test-data

Repository folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/repos/bitwarden-server

## Story block

As a passkey owner, I want the account label shown beside my saved login to be easy to read, so that I can pick the right account quickly.

Acceptance criteria:

1. Each saved login shows a readable account label that a person can understand at a glance.
2. The label is shown in the screen where the user picks which saved login to use.
3. Two saved logins for different accounts can be told apart by their labels.

## System description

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

This product has no fact sheet and no documentation excerpts in this file. Check each project-specific claim of an item by search: first the documentation folder, then the repository folder.
