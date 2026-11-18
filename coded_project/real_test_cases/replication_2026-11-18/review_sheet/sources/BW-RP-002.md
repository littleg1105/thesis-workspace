# Passages for story BW-RP-002

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: 0022-server-authorization.md > 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

Section: 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

#### Summary

[Resource-based authorization](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-8.0)
makes authorization decisions based on the **resource** being accessed, the **user** accessing the
resource, and the **operations** (actions) they wish to take on the resource.

To define authorization logic, developers implement one or more `IAuthorizationHandler` classes for
the resource being accessed.

Authorization checks are handled by the default implementation of `IAuthorizationService`, which
calls each authorization handler for the resource to find at least 1 that will authorize the action.

#### Advantages

- Included in ASP.NET - standard C# code, no additional dependencies.
- Already used by Secrets Manager and for some collection operations in Password Manager.
- Handlers provide good encapsulation of authorization logic, separate to other concerns and the
  `AuthorizationService` implementation itself.
- The fixed `AuthorizationService` interface enforces a consistent usage across our teams.
- Teams can write and have code ownership over their own authorization handlers.
- Flexibly supports additional sources of authorization (e.g. scoped user API keys) by defining
  additional handlers.

#### Disadvantages

- The interface works well for specific resources, but less well for bulk read operations (e.g.
  reading all items the user has access to). Bulk read operations are likely to duplicate some of
  the authorization logic in another class or database query.
- Server-side solution only - client code needs to maintain its own logic to enable/disable UI flows
  (although given the offline requirements of our clients, this is difficult to avoid).
- We need to be mindful of database calls within authorization handlers, as they may be called in a
  loop for each resource being authorized.

## Source 2: 0022-server-authorization.md > 0022 - Authorization > Context and problem statement

Section: 0022 - Authorization > Context and problem statement

Authorization logic decides whether a user is permitted to carry out an action. Our current
authorization logic is dispersed throughout different layers of our server codebase and follows
different patterns, some of which are no longer suitable for our changing permissions structures.

We should decide on a single, consistent solution to how we manage authorization in our
applications. This is primarily concerned with the main Bitwarden server and client code (including
Password Manager, Admin Console and Provider Portal) but could be extended to other products.

## Source 3: 0022-server-authorization.md > 0022 - Authorization > Context and problem statement > Requirements

Section: 0022 - Authorization > Context and problem statement > Requirements

Our authorization requirements have increased in complexity, particularly with the release of
collection management enhancements. Today, the outcome of an authorization decision relevant to an
organization resource could depend on the user's role, their collection relationships, organization
settings, provider relationships, and other factors.

A solution to this problem should:

- Separate authorization logic from other concerns.
- Centralize authorization logic in a single location or pattern as much as possible.
- Separate authorization logic from authorization checks/enforcement.
- Be reusable between endpoints that access the same resource.
- Support a range of authorization logic (e.g. based on role, resource, relationships, etc.).

## Source 4: AccountController.cs:851 > AccountController.cs:851

### code search hit (pattern: '(allow|restrict|validate|check).*(ip|cidr|country|location|geo|network)')
File: bitwarden_license/src/Sso/Controllers/AccountController.cs:851
```
/// by first checking for an existing user relationship, and if none is found,
```

## Source 5: OrganizationDataOwnershipPolicyValidatorTests.cs:25 > OrganizationDataOwnershipPolicyValidatorTests.cs:25

### code search hit (pattern: '(ip|country|geo|location).*(restrict|allow|deny|block|whitelist|blacklist|policy|rule)')
File: test/Core.Test/AdminConsole/OrganizationFeatures/Policies/PolicyValidators/OrganizationDataOwnershipPolicyValidatorTests.cs:25
```
[PolicyUpdate(PolicyType.OrganizationDataOwnership, false)] PolicyUpdate policyUpdate,
```

## Source 6: OrganizationDataOwnershipPolicyValidatorTests.cs:48 > OrganizationDataOwnershipPolicyValidatorTests.cs:48

### code search hit (pattern: '(ip|country|geo|location).*(restrict|allow|deny|block|whitelist|blacklist|policy|rule)')
File: test/Core.Test/AdminConsole/OrganizationFeatures/Policies/PolicyValidators/OrganizationDataOwnershipPolicyValidatorTests.cs:48
```
[PolicyUpdate(PolicyType.OrganizationDataOwnership, true)] PolicyUpdate policyUpdate,
```

## Source 7: OrganizationDataOwnershipPolicyValidatorTests.cs:74 > OrganizationDataOwnershipPolicyValidatorTests.cs:74

### code search hit (pattern: '(ip|country|geo|location).*(restrict|allow|deny|block|whitelist|blacklist|policy|rule)')
File: test/Core.Test/AdminConsole/OrganizationFeatures/Policies/PolicyValidators/OrganizationDataOwnershipPolicyValidatorTests.cs:74
```
[PolicyUpdate(PolicyType.OrganizationDataOwnership, false)] PolicyUpdate policyUpdate,
```

## Source 8: RemoveOrganizationFromProviderCommand.cs:97 > RemoveOrganizationFromProviderCommand.cs:97

### code search hit (pattern: '(allow|restrict|validate|check).*(ip|cidr|country|location|geo|network)')
File: bitwarden_license/src/Commercial.Core/AdminConsole/Providers/RemoveOrganizationFromProviderCommand.cs:97
```
/// When a client organization is unlinked from a provider, we have to check if they're Stripe-enabled
```

## Source 9: SecretAccessPoliciesUpdatesAuthorizationHandler.cs:87 > SecretAccessPoliciesUpdatesAuthorizationHandler.cs:87

### code search hit (pattern: '(service.?account|sa).*(ip|network|access|restrict|limit|bind)')
File: bitwarden_license/src/Commercial.Core/SecretsManager/AuthorizationHandlers/AccessPolicies/SecretAccessPoliciesUpdatesAuthorizationHandler.cs:87
```
// Users can only create access policies for service accounts they have access to.
```

## Source 10: Startup.cs:122 > Startup.cs:122

### code search hit (pattern: '(access_control|authorization|policy).*(ip|location|network|source_ip)')
File: bitwarden_license/src/Scim/Startup.cs:122
```
// Add authentication and authorization to the request pipeline.
```

## Source 11: UpcomingInvoiceHandlerTests.cs:46 > UpcomingInvoiceHandlerTests.cs:46

### code search hit (pattern: '(allow|restrict|validate|check).*(ip|cidr|country|location|geo|network)')
File: test/Billing.Test/Services/UpcomingInvoiceHandlerTests.cs:46
```
private readonly IValidateSponsorshipCommand _validateSponsorshipCommand;
```

## Source 12: architecture/0022-server-authorization.md > 0022 - Authorization

Section: 0022 - Authorization

<AdrTable frontMatter={frontMatter}></AdrTable>

## Source 13: architecture/0022-server-authorization.md > 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

Section: 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

#### Summary

[Resource-based authorization](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-8.0)
makes authorization decisions based on the **resource** being accessed, the **user** accessing the
resource, and the **operations** (actions) they wish to take on the resource.

To define authorization logic, developers implement one or more `IAuthorizationHandler` classes for
the resource being accessed.

Authorization checks are handled by the default implementation of `IAuthorizationService`, which
calls each authorization handler for the resource to find at least 1 that will authorize the action.

#### Advantages

- Included in ASP.NET - standard C# code, no additional dependencies.
- Already used by Secrets Manager and for some collection operations in Password Manager.
- Handlers provide good encapsulation of authorization logic, separate to other concerns and the
  `AuthorizationService` implementation itself.
- The fixed `AuthorizationService` interface enforces a consistent usage across our teams.
- Teams can write and have code ownership over their own authorization handlers.
- Flexibly supports additional sources of authorization (e.g. scoped user API keys) by defining
  additional handlers.

#### Disadvantages

- The interface works well for specific resources, but less well for bulk read operations (e.g.
  reading all items the user has access to). Bulk read operations are likely to duplicate some of
  the authorization logic in another class or database query.
- Server-side solution only - client code needs to maintain its own logic to enable/disable UI flows
  (although given the offline requirements of our clients, this is difficult to avoid).
- We need to be mindful of database calls within authorization handlers, as they may be called in a
  loop for each resource being authorized.

## Source 14: architecture/0022-server-authorization.md > 0022 - Authorization > Context and problem statement

Section: 0022 - Authorization > Context and problem statement

Authorization logic decides whether a user is permitted to carry out an action. Our current
authorization logic is dispersed throughout different layers of our server codebase and follows
different patterns, some of which are no longer suitable for our changing permissions structures.

We should decide on a single, consistent solution to how we manage authorization in our
applications. This is primarily concerned with the main Bitwarden server and client code (including
Password Manager, Admin Console and Provider Portal) but could be extended to other products.

## Source 15: architecture/0022-server-authorization.md > 0022 - Authorization > Context and problem statement > Current patterns

Section: 0022 - Authorization > Context and problem statement > Current patterns

To date, we have broadly used the following authorization patterns:

- In the individual user context, we match the user ID in the JWT to the resource being accessed.
  This is usually a one-to-one match (e.g. the JWT user ID should match the cipher user ID) without
  additional requirements.
- In organizational contexts, we use role-based authorization, where the user is assigned a role in
  an organization and permission is granted or denied based on that role. This closely tracks
  [how access control is presented to the user](https://bitwarden.com/help/user-types-access-control/).
  However, the expansion of collections has complicated this simple model, and it now looks more
  like
  [attribute-based access control](https://en.wikipedia.org/wiki/Attribute-based_access_control).

This logic is spread throughout controllers in the API layer, JWT claims accessed via
`CurrentContext`, the core service layer, and database queries.

## Source 16: architecture/0022-server-authorization.md > 0022 - Authorization > Context and problem statement > Terminology

Section: 0022 - Authorization > Context and problem statement > Terminology

- **Authentication** is the process of verifying a user's identity. ("Who are you?") It tells you
  who they are, but not what they can do.
- **Authorization** is the process of determining who can access or modify a resource. ("Are you
  allowed to do this?") It may or may not require authentication.
- **Validation** is the process of determining whether a request is valid according to business
  logic. ("Can this be done?") Unlike authorization, it usually does not depend on the user's
  identity (authentication) or permissions (authorization). For example, a vault item cannot be
  restored unless it has first been (soft) deleted.
- **Resources** are data on the server that a user may try to access or modify - such as a vault
  item, organization, collection, or group.
- **User verification** is a Bitwarden-specific UI flow aimed at re-establishing a user's identity
  before they perform a sensitive action. e.g. entering your password again before viewing an api
  key. This is an aspect of authentication, because it relates to verifying the user's identity.

## Source 17: deep-dives/authentication/index.md > Authentication > Appendix: `UserDecryptionOptions`

Section: Authentication > Appendix: `UserDecryptionOptions`

The token response will contain an instance of `UserDecryptionOptions`. This object contains the
following properties, which describe how a user will be able to decrypt their vault.

- `HasMasterPassword` - Will be `true` if the user has a master password in the database.
- `TrustedDeviceOption` - Contains the properties defining whether a user can decrypt their
  symmetric key using Trusted Device Encryption.
  - `HasAdminApproval` - Will be `true` if a user can use Admin Approval to request approval for a
    new Trusted Device.
  - `HasLoginApprovingDevice` - Will be `true` if a user has any eligible devices that can be used
    to request approval for a new Trusted Device.
  - `HasManageResetPasswordPermission` - Will be `true` if the user has the `ManageResetPassword`
    permission. This is required so that the receiving client can know whether to require the user
    to set a master password.
  - `EncryptedPrivateKey` - If the device making the request is trusted, this will contain the a
    device-specific private key, encrypted with the device key that exists only on the Trusted
    Device.
  - `EncryptedUserKey` - If the device making the request is trusted, this will contain the user's
    symmetric encryption key, encrypted with the public key corresponding to the private key in
    `EncryptedPrivateKey` above.
- `KeyConnectorOption` - Contains the properties defining whether a user can decrypt their symmetric
  key using Key Connector.
  - `KeyConnectorUrl` - The URL for the Key Connector instance.

## Source 18: deep-dives/authentication/index.md > Authentication > Client handles the response > Use the Authentication information to set up the user’s account

Section: Authentication > Client handles the response > Use the Authentication information to set up the user’s account

The response contains a JWT `access_token` that contains user claims and that can be provided on
subsequent API requests to authenticate the user, as well as a `refresh_token` that can be used to
request a new `access_token` without prompting the user to authenticate again.

The claims on the `access_token` are used to initialize the user's `AccountProfile` in state, and
the `access_token` and `refresh_token` are stored on the `AccountTokens` in state for use on
subsequent API requests.

## Source 19: deep-dives/authentication/index.md > Authentication > Client handles the response > Use the decryption information to prepare for decryption

Section: Authentication > Client handles the response > Use the decryption information to prepare for decryption

The `AccountKeys` (stored in `account.keys` in state) are also set up in the user's account using
the information provided in the token response.

The important keys that are set at this point are:

#### Device key (`deviceKey`)

The Device Key is the symmetric encryption key stored on the user's trusted device and is used to
decrypt the user's symmetric encryption key when using Trusted Device Encryption.

It is not returned on the request (as it never leaves the device), but it is set on the
authenticated user's account state at this point.

#### User key (`userKey`)

The User Key is the symmetric encryption key used to decrypt the user's vault.

The specifics of how the User Key is set are defined in each login strategy:

- **Password and Login with Device strategies**
  - The `Key` in the token response is stored in `userKeyMasterKey` in the account state, and the
    `masterKey` already in state from the user entering their master password is used to decrypt and
    store the `userKey`.
- **API strategy**
  - The `Key` in the token response is stored in `userKeyMasterKey` in the account state.
  - If the `ApiUseKeyConnector` property is set on the token response, we retrieve the `masterKey`
    from state and use it to decrypt and store the `userKey`.
- **SSO strategy**
  - Trusted Device Encryption presents us with multiple ways to obtain the User Key, and these are
    handled here, in the SSO login strategy.
  - These include:
    - Using the device key if the user is on a Trusted Device
    - Using an approved Admin Approval request to receive the key
    - Using the master key if the user has a master password

#### User private key (`privateKey`)

If a `PrivateKey` is provided in the response, it is stored in `privateKey.encrypted` in the user's
account state.

## Source 20: deep-dives/authentication/index.md > Authentication > Client login strategies

Section: Authentication > Client login strategies

Our authentication methods are defined via “strategies” in our client code. These strategies are:

- Password Login Strategy: Authentication with an email address and master password.
- Passwordless Login Strategy: Authentication with a
  [Login with Device](https://bitwarden.com/help/log-in-with-device/) one-time access code.
- API Login Strategy: Authentication with an API key and secret.
- SSO Login Strategy: Authentication with an SSO IdP through SAML or OpenIDConnect.

Regardless of the strategy, “logging in” to Bitwarden requires `POST`ing a request to the
`/connect/token` endpoint on our Identity server. The contents of this request vary by several
factors, but the most important is the login strategy.

## Source 21: deep-dives/authentication/index.md > Authentication > Client requests a token > Type-specific authentication request properties

Section: Authentication > Client requests a token > Type-specific authentication request properties

#### Password token requests

- **Grant Type**: `password`

<!-- prettier-ignore -->
| Content Property | Description |
| ----------------- | ------------ |
| `client_id`       | The `ClientType` enum value for the type of client making the request. |
| `scope`           | `api` `offline access` |
| `username`        | Email address |
| `password`        | Master Password Hash or access code if Login with Device |
| `authRequest`     | The Login with Device authentication request ID, if this is a Login with Device request |

#### API token requests

- **Grant Type**: `client_credentials`
- **Headers**: None

| Content Property | Description                                                                       |
| ---------------- | --------------------------------------------------------------------------------- |
| `client_id`      | `client_id` provided by API client                                                |
| `client_secret`  | `client_secret` provided by API client                                            |
| `scope`          | `api.organization` if the `client_id` starts with “organization”, `api` otherwise |

#### SSO token requests

- **Grant Type**: `authorization_code`
- **Headers**: None

| Content Property | Description                                                           |
| ---------------- | --------------------------------------------------------------------- |
| `code`           | Code provided on SSO login in the code query string parameter         |
| `code_verifier`  | Unique 64-digit verifier generated prior to SSO request on the client |
| `redirect_uri`   | Set to `/sso-connector.html` in `SsoComponent` and `LinkSsoComponent` |

## Source 22: deep-dives/authentication/index.md > Authentication > Identity API grants access

Section: Authentication > Identity API grants access

When the Identity service receives the token request at the `/connect/token` endpoint, one of two
classes take over, based on the grant type specified in the authentication request.

For more information on the responsibility of each of these validators, see the
[IdentityServer documentation](https://docs.duendesoftware.com/identityserver/).

## Source 23: deep-dives/authentication/index.md > Authentication > Identity API grants access > Generating a response

Section: Authentication > Identity API grants access > Generating a response

Once the request has been validated through the appropriate logic for the given grant type, the
Identity API will generate a response. At Bitwarden, this response contains an `access_token` with
claims and also a custom JSON object that contains essential information to start the vault
decryption process.

:::info Known Device

It is at this point, when the token request has been validated, that the requesting device is stored
and associated with the user as a “known device”.

:::

#### Authentication information

For a validated password and SSO token requests (grant types of `password` and
`authorization_code`), the response will contain an `access_token`, which is a JWT with the
following claims:

- `device` - the device identifier.
- `premium` - a boolean indicating whether they have access to premium features.
- `email` - the user’s email address.
- `email_verified` - whether the user has verified their email address.
- `sstamp` - the user’s security stamp (a unique GUID for the user stored in the `User` table and
  regenerated when a new password or key is generated). A changed `sstamp` indicates that the user
  should re-authenticate.
- `name` - The user’s name.
- **Organization claims**
  - `orgowner` - The `ID` of any org(s) for which the user is the owner.
  - `orgadmin` - The `ID` of any org(s) for which the user is the administrator.
  - `orgmanager` - The `ID` of the org(s) for which the user is the manager.
  - `orguser` - The `ID` of the org(s) for which the user is a user.
  - `orgcustom` - The `ID` of the org(s) for which the user has custom permissions. In this case,
    the user will also have custom claims added as defined for that org.
- **Provider claims**
  - `providerprovideradmin` - The `ID` of the provider(s) for which the user is an admin.
  - `providerserviceuser` - The `ID` of the provider(s) for which the user is a user.

For API token requests (grant type of `client_credentials`), the response differs based on the
client type, as follows:

## Source 24: index.md > Authentication > Client handles the response > Use the decryption information to prepare for decryption

Section: Authentication > Client handles the response > Use the decryption information to prepare for decryption

The `AccountKeys` (stored in `account.keys` in state) are also set up in the user's account using
the information provided in the token response.

The important keys that are set at this point are:

#### Device key (`deviceKey`)

The Device Key is the symmetric encryption key stored on the user's trusted device and is used to
decrypt the user's symmetric encryption key when using Trusted Device Encryption.

It is not returned on the request (as it never leaves the device), but it is set on the
authenticated user's account state at this point.

#### User key (`userKey`)

The User Key is the symmetric encryption key used to decrypt the user's vault.

The specifics of how the User Key is set are defined in each login strategy:

- **Password and Login with Device strategies**
  - The `Key` in the token response is stored in `userKeyMasterKey` in the account state, and the
    `masterKey` already in state from the user entering their master password is used to decrypt and
    store the `userKey`.
- **API strategy**
  - The `Key` in the token response is stored in `userKeyMasterKey` in the account state.
  - If the `ApiUseKeyConnector` property is set on the token response, we retrieve the `masterKey`
    from state and use it to decrypt and store the `userKey`.
- **SSO strategy**
  - Trusted Device Encryption presents us with multiple ways to obtain the User Key, and these are
    handled here, in the SSO login strategy.
  - These include:
    - Using the device key if the user is on a Trusted Device
    - Using an approved Admin Approval request to receive the key
    - Using the master key if the user has a master password

#### User private key (`privateKey`)

If a `PrivateKey` is provided in the response, it is stored in `privateKey.encrypted` in the user's
account state.
