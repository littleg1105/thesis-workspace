# Evidence for story BW-TR-001

Product: bitwarden

Documentation folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden-test-data

Repository folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/repos/bitwarden-server

## Story block

As a regular user, I want to tick a box to skip the extra sign-in check on my own laptop next time, so that I can log in faster.

Acceptance criteria:

1. The sign-in check screen offers a clear box that the user can tick when the device is their own.
2. When the box is ticked, the next sign-in from the same device does not ask for the extra check.
3. When the box is not ticked, every sign-in still asks for the extra check as before.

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
