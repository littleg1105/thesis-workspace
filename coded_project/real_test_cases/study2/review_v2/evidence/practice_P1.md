# Evidence for practice item P1 (BW-S2-005: Rotate an organization API key used for machine-to-machine access)

### A. Documentation excerpts for the identifiers of the fact sheet

For each identifier: up to three places in the documentation, each with two lines before and after. The search is a plain text search.

- `RotateOrganizationApiKeyCommand` (3 lines in the documentation):
  - [server.md:17](../../../bitwarden-test-data/architecture/server.md#L17): "### Commands vs. queries \*\*Commands\*\* are write operations, e.g. `RotateOrganizationApiKeyCommand`. They change the state of the system. They may have no return value, or may return the operation result only (e.g. the updated object or an error message)."
  - [server.md:29](../../../bitwarden-test-data/architecture/server.md#L29): "Each query or command should have a single responsibility. For example: delete a user, get a license file, rotate an API key. They are designed around verbs or actions (e.g. `RotateOrganizationApiKeyCommand`), not domains or entities (e.g. `ApiKeyService`). Which you use will often follow the HTTP verb: a POST operation will generally call a command,"
  - [server.md:40](../../../bitwarden-test-data/architecture/server.md#L40): "```csharp public class RotateOrganizationApiKeyCommand : IRotateOrganizationApiKeyCommand { public async Task\<OrganizationApiKey> RotateApiKeyAsync(OrganizationApiKey organizationApiKey)"
- `IRotateOrganizationApiKeyCommand` (1 line in the documentation):
  - [server.md:40](../../../bitwarden-test-data/architecture/server.md#L40): "```csharp public class RotateOrganizationApiKeyCommand : IRotateOrganizationApiKeyCommand { public async Task\<OrganizationApiKey> RotateApiKeyAsync(OrganizationApiKey organizationApiKey)"
- `RotateApiKeyAsync` (1 line in the documentation):
  - [server.md:42](../../../bitwarden-test-data/architecture/server.md#L42): "public class RotateOrganizationApiKeyCommand : IRotateOrganizationApiKeyCommand { public async Task\<OrganizationApiKey> RotateApiKeyAsync(OrganizationApiKey organizationApiKey) { ..."
- `GetOrganizationApiKeyQuery` (2 lines in the documentation):
  - [server.md:21](../../../bitwarden-test-data/architecture/server.md#L21): "object or an error message). \*\*Queries\*\* are read operations, e.g. `GetOrganizationApiKeyQuery`. They should only return a value and should never change the state of the system."
  - [server.md:80](../../../bitwarden-test-data/architecture/server.md#L80): "```csharp public interface IGetOrganizationApiKeyQuery { Task\<OrganizationApiKey> GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType organizationApiKeyType);"
- `IGetOrganizationApiKeyQuery` (1 line in the documentation):
  - [server.md:80](../../../bitwarden-test-data/architecture/server.md#L80): "```csharp public interface IGetOrganizationApiKeyQuery { Task\<OrganizationApiKey> GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType organizationApiKeyType);"
- `GetOrganizationApiKeyAsync` (1 line in the documentation):
  - [server.md:82](../../../bitwarden-test-data/architecture/server.md#L82): "public interface IGetOrganizationApiKeyQuery { Task\<OrganizationApiKey> GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType organizationApiKeyType); } ```"
- `OrganizationApiKey` (7 lines in the documentation):
  - [server.md:17](../../../bitwarden-test-data/architecture/server.md#L17): "### Commands vs. queries \*\*Commands\*\* are write operations, e.g. `RotateOrganizationApiKeyCommand`. They change the state of the system. They may have no return value, or may return the operation result only (e.g. the updated object or an error message)."
  - [server.md:29](../../../bitwarden-test-data/architecture/server.md#L29): "Each query or command should have a single responsibility. For example: delete a user, get a license file, rotate an API key. They are designed around verbs or actions (e.g. `RotateOrganizationApiKeyCommand`), not domains or entities (e.g. `ApiKeyService`). Which you use will often follow the HTTP verb: a POST operation will generally call a command,"
  - [server.md:40](../../../bitwarden-test-data/architecture/server.md#L40): "```csharp public class RotateOrganizationApiKeyCommand : IRotateOrganizationApiKeyCommand { public async Task\<OrganizationApiKey> RotateApiKeyAsync(OrganizationApiKey organizationApiKey)"
- `OrganizationApiKeyType` (1 line in the documentation):
  - [server.md:82](../../../bitwarden-test-data/architecture/server.md#L82): "public interface IGetOrganizationApiKeyQuery { Task\<OrganizationApiKey> GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType organizationApiKeyType); } ```"
- `CustomTokenRequestValidator` (2 lines in the documentation):
  - [index.md:116](../../../bitwarden-test-data/deep-dives/authentication/index.md#L116): "- The user is not part of an organization that requires SSO. #### API token request validation (`CustomTokenRequestValidator`) :::tip What grant type?"
  - [index.md:148](../../../bitwarden-test-data/deep-dives/authentication/index.md#L148): "\| User \| Ensure that the provided `client_secret` matches the API key for the user ID provided in `client_id`. \| #### SSO token request validation (`CustomTokenRequestValidator`) :::tip What grant type?"
- `ClientStore` (3 lines in the documentation):
  - [index.md:135](../../../bitwarden-test-data/deep-dives/authentication/index.md#L135): "The different API client types all have different validation. The key to `client_credentials` grant type validation is the `ClientStore` that is built in to IdentityServer (and [overridden](https://github.com/bitwarden/server/blob/main/src/Identity/IdentityServer/ClientStore.cs) in our code). The `ClientStore` is queried on each request in the .NET request middleware pipeline"
- `api.organization` (1 line in the documentation):
  - [index.md:73](../../../bitwarden-test-data/deep-dives/authentication/index.md#L73): "\| `client_id` \| `client_id` provided by API client \| \| `client_secret` \| `client_secret` provided by API client \| \| `scope` \| `api.organization` if the `client_id` starts with “organization”, `api` otherwise \| #### SSO token requests"
- `InternalIdentityKey` (1 line in the documentation):
  - [index.md:144](../../../bitwarden-test-data/deep-dives/authentication/index.md#L144): "\| ------------ \| ---------------- \| \| Installation \| Ensure that the provided `client_secret` matches the installation key for the installation ID provided in `client_id`. \| \| Internal \| Ensure that the provided `client_secret` matches the `InternalIdentityKey` configured in Global Settings. If Identity and API are sharing the same configuration, these will match by definition. \| \| Organization \| Ensure t…"
- `Command Query Separation` (2 lines in the documentation):
  - [server.md:7](../../../bitwarden-test-data/architecture/server.md#L7): "# Server Architecture ## Command Query Separation (CQS) Our server architecture uses the Command Query Separation (CQS) pattern."
- `primitive obsession` (2 lines in the documentation):
  - [server.md:65](../../../bitwarden-test-data/architecture/server.md#L65): "Some teams have defined their own request and result objects to pass data to and from commands and validators. This is optional but can be useful to avoid primitive obsession and have strongly typed interfaces."
  - [server.md:86](../../../bitwarden-test-data/architecture/server.md#L86): "``` ### Avoid [primitive obsession](https://refactoring.guru/smells/primitive-obsession) Where practical, your commands and queries should take and return whole objects (e.g. `User`) rather"

### B. Other code-like names in the requirements

A script took each word that looks like a setting, an option, a command, a file, an endpoint or a class from the requirements. It searched for the whole name in the documentation folder of the project (file contents and file names), in the system description (part C), and in the source repository of the project (file contents and file names). The repository also holds source files of documentation that are not in the documentation folder. Names that are on the fact sheet are not repeated here. A note after a name says when it is a standard name (a programming language, a library, a framework, a vendor or a standard defines it) or not a name. AI models made these notes from general knowledge. The table is an aid. It can miss a name, and it can list a word that is not a name of the product.

The script found no other code-like name.

### C. The system description that each generator received

Each generator received this description of the system, in each arm of the study. So a name or a fact from it does not show that documentation was used.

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

### D. The source files of this story

These files of the documentation folder belong to the evidence. Read them when the excerpts are not sufficient. Do not use other files.

- [architecture/server.md](../../../bitwarden-test-data/architecture/server.md) (99 lines)
- [deep-dives/authentication/index.md](../../../bitwarden-test-data/deep-dives/authentication/index.md) (320 lines)
