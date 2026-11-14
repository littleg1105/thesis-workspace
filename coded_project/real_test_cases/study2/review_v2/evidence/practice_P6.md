# Evidence for practice item P6 (BW-S2-002: Add server-side authorization checks for a new resource type)

### A. Documentation excerpts for the identifiers of the fact sheet

For each identifier: up to three places in the documentation, each with two lines before and after. The search is a plain text search.

- `CipherOperationRequirement` (7 lines in the documentation):
  - [authorization.md:16](../../../bitwarden-test-data/deep-dives/authorization.md#L16): "```cs public class CipherOperationRequirement : OperationAuthorizationRequirement { } public static class CipherOperations"
  - [authorization.md:22](../../../bitwarden-test-data/deep-dives/authorization.md#L22): "public static readonly CipherOperationRequirement Create = new() { Name = nameof(Create) }; public static readonly CipherOperationRequirement Read = new() { Name = nameof(Read) }; public static readonly CipherOperationRequirement Update = new() { Name = nameof(Update) }; public static readonly CipherOperationRequirement Delete = new() { Name = nameof(Delete) }; }"
  - [authorization.md:32](../../../bitwarden-test-data/deep-dives/authorization.md#L32): "```cs public class CipherAuthorizationHandler : AuthorizationHandler\<CipherOperationRequirement, Cipher> { }"
- `CipherOperations` (8 lines in the documentation):
  - [authorization.md:18](../../../bitwarden-test-data/deep-dives/authorization.md#L18): "public class CipherOperationRequirement : OperationAuthorizationRequirement { } public static class CipherOperations { public static readonly CipherOperationRequirement Create = new() { Name = nameof(Create) };"
  - [authorization.md:48](../../../bitwarden-test-data/deep-dives/authorization.md#L48): "switch (requirement) { case not null when requirement == CipherOperations.Create: authorized = await CanCreate(context.User, cipher); // this is a private method that contains the authorization check break;"
  - [authorization.md:89](../../../bitwarden-test-data/deep-dives/authorization.md#L89): "```cs var cipher = cipherRequestModel.ToCipher(); await \_authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Create); await \_cipherRepository.Create(cipher);"
- `CipherAuthorizationHandler` (2 lines in the documentation):
  - [authorization.md:32](../../../bitwarden-test-data/deep-dives/authorization.md#L32): "```cs public class CipherAuthorizationHandler : AuthorizationHandler\<CipherOperationRequirement, Cipher> { }"
  - [authorization.md:65](../../../bitwarden-test-data/deep-dives/authorization.md#L65): "```cs services.AddScoped<IAuthorizationHandler, CipherAuthorizationHandler>(); ```"
- `AuthorizeOrThrowAsync` (7 lines in the documentation):
  - [authorization.md:80](../../../bitwarden-test-data/deep-dives/authorization.md#L80): "``` We provide an extension method, `AuthorizeOrThrowAsync`, which encapsulates this pattern of throwing a `NotFoundError` if the check fails."
  - [authorization.md:89](../../../bitwarden-test-data/deep-dives/authorization.md#L89): "```cs var cipher = cipherRequestModel.ToCipher(); await \_authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Create); await \_cipherRepository.Create(cipher);"
  - [authorization.md:100](../../../bitwarden-test-data/deep-dives/authorization.md#L100): "```cs var cipher = \_cipherRepository.GetByIdAsync(id); await \_authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Read); return new CipherResponseModel(cipher);"
- `AuthorizeAsync` (1 line in the documentation):
  - [authorization.md:73](../../../bitwarden-test-data/deep-dives/authorization.md#L73): "```cs var authorizationResult = await \_authorizationService.AuthorizeAsync(User, resource, operation); if (!authorizationResult.Succeeded) {"
- `NotFoundException` (1 line in the documentation):
  - [authorization.md:76](../../../bitwarden-test-data/deep-dives/authorization.md#L76): "if (!authorizationResult.Succeeded) { throw new NotFoundException(); } ```"
- `NotFoundError` (1 line in the documentation):
  - [authorization.md:81](../../../bitwarden-test-data/deep-dives/authorization.md#L81): "We provide an extension method, `AuthorizeOrThrowAsync`, which encapsulates this pattern of throwing a `NotFoundError` if the check fails. ### Create"
- `context.Succeed` (2 lines in the documentation):
  - [authorization.md:38](../../../bitwarden-test-data/deep-dives/authorization.md#L38): "4. Implement the `HandleRequirementAsync` method. It should handle all possible requirements, and call `context.Succeed` if the user is authorized: ```cs"
  - [authorization.md:57](../../../bitwarden-test-data/deep-dives/authorization.md#L57): "if (authorized) { context.Succeed(requirement); } }"
- `HandleRequirementAsync` (2 lines in the documentation):
  - [authorization.md:37](../../../bitwarden-test-data/deep-dives/authorization.md#L37): "``` 4. Implement the `HandleRequirementAsync` method. It should handle all possible requirements, and call `context.Succeed` if the user is authorized:"
- `AuthorizationHandlerContext` (1 line in the documentation):
  - [authorization.md:41](../../../bitwarden-test-data/deep-dives/authorization.md#L41): "```cs protected override async Task HandleRequirementAsync(AuthorizationHandlerContext context, CipherOperationRequirement requirement, Cipher cipher) {"
- `AddScoped<IAuthorizationHandler` (1 line in the documentation):
  - [authorization.md:65](../../../bitwarden-test-data/deep-dives/authorization.md#L65): "```cs services.AddScoped<IAuthorizationHandler, CipherAuthorizationHandler>(); ```"
- `_authorizationService` (7 lines in the documentation):
  - [authorization.md:73](../../../bitwarden-test-data/deep-dives/authorization.md#L73): "```cs var authorizationResult = await \_authorizationService.AuthorizeAsync(User, resource, operation); if (!authorizationResult.Succeeded) {"
  - [authorization.md:89](../../../bitwarden-test-data/deep-dives/authorization.md#L89): "```cs var cipher = cipherRequestModel.ToCipher(); await \_authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Create); await \_cipherRepository.Create(cipher);"
  - [authorization.md:100](../../../bitwarden-test-data/deep-dives/authorization.md#L100): "```cs var cipher = \_cipherRepository.GetByIdAsync(id); await \_authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Read); return new CipherResponseModel(cipher);"
- `ToCipher` (1 line in the documentation):
  - [authorization.md:88](../../../bitwarden-test-data/deep-dives/authorization.md#L88): "```cs var cipher = cipherRequestModel.ToCipher(); await \_authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Create);"
- `CipherResponseModel` (1 line in the documentation):
  - [authorization.md:102](../../../bitwarden-test-data/deep-dives/authorization.md#L102): "await \_authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Read); return new CipherResponseModel(cipher); ```"

### B. Other code-like names in the requirements

A script took each word that looks like a setting, an option, a command, a file, an endpoint or a class from the requirements. It searched for the whole name in the documentation folder of the project (file contents and file names), in the system description (part C), and in the source repository of the project (file contents and file names). The repository also holds source files of documentation that are not in the documentation folder. Names that are on the fact sheet are not repeated here. A note after a name says when it is a standard name (a programming language, a library, a framework, a vendor or a standard defines it) or not a name. AI models made these notes from general knowledge. The table is an aid. It can miss a name, and it can list a word that is not a name of the product.

| Name | Where the search found it | Lines |
|---|---|---|
| `AuthorizationService` (standard name: ASP.NET Core) | documentation. | [0022-server-authorization.md:91](../../../bitwarden-test-data/architecture/0022-server-authorization.md#L91): "- Handlers provide good encapsulation of authorization logic, separate to other concerns and the `AuthorizationService` implementation itself. - The fixed `AuthorizationService` interface enforces a consistent usage across our teams."; [authorization.md:85](../../../bitwarden-test-data/deep-dives/authorization.md#L85): "Instantiate the object you want to save, then pass it to `AuthorizationService`."; [authorization.md:96](../../../bitwarden-test-data/deep-dives/authorization.md#L96): "Read the object from the database, then pass it to `AuthorizationService`." (6 lines in total) |
| `IAuthorizationService` (standard name: ASP.NET Core) | documentation. | [0022-server-authorization.md:83](../../../bitwarden-test-data/architecture/0022-server-authorization.md#L83): "Authorization checks are handled by the default implementation of `IAuthorizationService`, which calls each authorization handler for the resource to find at least 1 that will authorize the action." |
| `NewResourceAuthorizationHandler` | **not found** in the documentation folder, the system description and the repository | |
| `services.AddScoped` (standard name: .NET dependency injection) | documentation. | [authorization.md:65](../../../bitwarden-test-data/deep-dives/authorization.md#L65): "```cs services.AddScoped<IAuthorizationHandler, CipherAuthorizationHandler>(); ```" |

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

- [deep-dives/authorization.md](../../../bitwarden-test-data/deep-dives/authorization.md) (247 lines)
