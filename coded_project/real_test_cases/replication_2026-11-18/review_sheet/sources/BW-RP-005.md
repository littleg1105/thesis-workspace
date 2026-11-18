# Passages for story BW-RP-005

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: AccountController.cs:700 > AccountController.cs:700

### code search hit (pattern: '(2fa|two-factor|mfa|otp).*(email|backup|secondary)')
File: bitwarden_license/src/Sso/Controllers/AccountController.cs:700
```
// If the organization has 2fa policy enabled, make sure to default jit user 2fa to email
```

## Source 2: AccountController.cs:700 > AccountController.cs:700

### code search hit (pattern: 'two.factor|2fa|otp')
File: bitwarden_license/src/Sso/Controllers/AccountController.cs:700
```
// If the organization has 2fa policy enabled, make sure to default jit user 2fa to email
```

## Source 3: IdentityApplicationFactory.cs:54 > IdentityApplicationFactory.cs:54

### code search hit (pattern: 'send.*(otp|verification|login).*(email|backup)')
File: test/IntegrationTestCommon/Factories/IdentityApplicationFactory.cs:54
```
return await Server.PostAsync("/accounts/register/send-verification-email", JsonContent.Create(model));
```

## Source 4: IdentityServerTwoFactorTests.cs:35 > IdentityServerTwoFactorTests.cs:35

### code search hit (pattern: '(2fa|two-factor|mfa|otp).*(email|backup|secondary)')
File: test/Identity.IntegrationTest/Endpoints/IdentityServerTwoFactorTests.cs:35
```
const string _testEmail = "test+2farequired@email.com";
```

## Source 5: IdentityServerTwoFactorTests.cs:37 > IdentityServerTwoFactorTests.cs:37

### code search hit (pattern: '(2fa|two-factor|mfa|otp).*(email|backup|secondary)')
File: test/Identity.IntegrationTest/Endpoints/IdentityServerTwoFactorTests.cs:37
```
const string _userEmailTwoFactor = """{"1": { "Enabled": true, "MetaData": { "Email": "test+2farequired@email.com"}}}""";
```

## Source 6: ProviderBillingService.cs:103 > ProviderBillingService.cs:103

### code search hit (pattern: 'two.factor|2fa|otp')
File: bitwarden_license/src/Commercial.Core/Billing/Providers/Services/ProviderBillingService.cs:103
```
organization.UseTotp = plan.HasTotp;
```

## Source 7: ProviderBillingService.cs:104 > ProviderBillingService.cs:104

### code search hit (pattern: 'two.factor|2fa|otp')
File: bitwarden_license/src/Commercial.Core/Billing/Providers/Services/ProviderBillingService.cs:104
```
organization.Use2fa = plan.Has2fa;
```

## Source 8: deep-dives/authentication/index.md > Authentication > Client login strategies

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

## Source 9: deep-dives/authentication/index.md > Authentication > Client requests a token

Section: Authentication > Client requests a token

For each of these strategies, the client forms a
[`TokenRequest`](https://github.com/bitwarden/clients/blob/main/libs/common/src/auth/models/request/identity-token/token.request.ts)
though one of its subclasses:

- [`PasswordTokenRequest`](https://github.com/bitwarden/clients/blob/main/libs/common/src/auth/models/request/identity-token/password-token.request.ts) -
  used by Password and Passwordless Login Strategy
- [`UserApiTokenRequest`](https://github.com/bitwarden/clients/blob/main/libs/common/src/auth/models/request/identity-token/user-api-token.request.ts) -
  used by API Login Strategy
- [`SSOTokenRequest`](https://github.com/bitwarden/clients/blob/main/libs/common/src/auth/models/request/identity-token/user-api-token.request.ts) -
  used by SSO Login Strategy

Each of these requests overrides the `toIdentityToken()` method, which is responsible for
translating the information in the `TokenRequest` into the payload that will be sent to the
`/connect/token` endpoint on our Identity server.

## Source 10: deep-dives/authentication/index.md > Authentication > Client requests a token > Common properties of all authentication requests

Section: Authentication > Client requests a token > Common properties of all authentication requests

The following properties are common to authentication requests generated from all of our login
strategies.

<!-- prettier-ignore -->
| Property | Purpose |
| --- | --- |
| `deviceType` | The [`DeviceType`](https://github.com/bitwarden/clients/blob/main/libs/common/src/enums/device-type.enum.ts) for the requesting device. |
| `deviceName` | The string representation of the [`DeviceType`](https://github.com/bitwarden/clients/blob/main/libs/common/src/enums/device-type.enum.ts) for the requesting device. |
| `deviceIdentifier` | The unique identifier for the device, generated on the device when the application is installed.
| `twoFactorToken` | For users who have two-factor authentication enabled, contains the token generated by the 2FA provider. Empty otherwise. See [Two-Factor Authentication](./two-factor-auth.md) for details. |
| `twoFactorTokenProvider` | The 2FA provider that generated the token in `twoFactorToken`. Empty otherwise. |
| `twoFactorRemember` | Indicates whether the user has requested to remember their 2FA choice. |

## Source 11: deep-dives/authentication/index.md > Authentication > Client requests a token > Type-specific authentication request properties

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

## Source 12: deep-dives/authentication/index.md > Authentication > Identity API grants access

Section: Authentication > Identity API grants access

When the Identity service receives the token request at the `/connect/token` endpoint, one of two
classes take over, based on the grant type specified in the authentication request.

For more information on the responsibility of each of these validators, see the
[IdentityServer documentation](https://docs.duendesoftware.com/identityserver/).

## Source 13: deep-dives/authentication/index.md > Authentication > Identity API grants access > Generating a response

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

## Source 14: deep-dives/authentication/index.md > Authentication > Identity API grants access > Validating the request

Section: Authentication > Identity API grants access > Validating the request

#### Password token validation (`ResourceOwnerPasswordValidator`)

:::tip What grant type?

This validator is responsible for issuing tokens for `password` grant type.

:::

In order for the request to be validated, the following must be true:

- The request does not require 2FA, or if it does a valid `twoFactorToken` is provided (see
  [2FA documentation](two-factor-auth.md))
- If the request has an `authRequest` property (i.e. is a Passwordless request), the access code is
  valid and the request has not expired.
- The password is correct. This could be either:
  - The master password hash matches the database record for the user, or
  - The Login with Device access code has not expired and matches the server-side code on the
    `authRequest` presented by the client.
- The user is not part of an organization that requires SSO.

#### API token request validation (`CustomTokenRequestValidator`)

:::tip What grant type?

This validator is responsible for issuing tokens for `client_credential` grant type.

:::

There are different types of clients that can request access with the client_credential grant type:

<!-- prettier-ignore -->
| Client Type  | Purpose |
| ------------ | ------- |
| Installation | Used for private client communication from the self-hosted API to the push relay for mobile push notifications. Each self-hosted installation authenticates as itself and has access to submit push notification requests. |
| Internal     | Used for communication between the API and Notifications services. This is only used for self-hosted installations, where notifications are sent directly to the SignalR notification hub instead of going to an Azure Queue. |
| Organization | Used for organizations to make changes on behalf of the organization and not individual users. |
| User         | Used for individual users to perform actions using their own API token. In this case, the user’s claims are added to the `access_token` as if the user were logging in via the password flow. |

## Source 15: deep-dives/authentication/two-factor-auth.md > Two-Factor Authentication

Section: Two-Factor Authentication

When a user account requires two-factor authentication (2FA), the normal Bitwarden authentication
flow is diverted in order to handle the 2FA request.

## Source 16: deep-dives/authentication/two-factor-auth.md > Two-Factor Authentication > Handling 2FA response on the client

Section: Two-Factor Authentication > Handling 2FA response on the client

If the client detects a
[`IdentityTwoFactorResponse`](https://github.com/bitwarden/clients/blob/main/libs/common/src/auth/models/response/identity-two-factor.response.ts)
when attempting to log in, it extracts the available 2FA providers from the `CustomResponse` and
presents those to the user.

Each 2FA method has its own UI, but in all cases the user will generate a "token" of some sort to
capture the user's response. This token is captured on the
[`TwoFactorComponent`](https://github.com/bitwarden/clients/blob/main/apps/desktop/src/auth/two-factor.component.ts)
when the user completes the 2FA process.

Once the user has entered their 2FA, a new authentication request is `POST`ed to the
`/connect/token` endpoint with the same contents as the original, failed request, with the following
additions to the request body:

- `twoFactorToken` is set to the token generated by the user's 2FA response
- `twoFactorProvider` is set to the provider used for 2FA
- `twoFactorRemember` is set based on whether the user chose to "remember" their 2FA response

## Source 17: deep-dives/authentication/two-factor-auth.md > Two-Factor Authentication > Initial authentication request

Section: Two-Factor Authentication > Initial authentication request

When the Identity API receives an authentication request for a user, part of the
[validation process](./#validating-the-request) is to ensure that the user's account does not
require two-factor authentication.

If the account (or the user's organization) requires 2FA, the `/connect/token` endpoint returns a
response with an HTTP status code `400`, an `Error` value of `invalid_grant`, and an `ErrorMessage`
of "_Two factor required_". The response will also include a `CustomResponse` with the following
JSON data:

```json
{
    { "TwoFactorProviders", [2FA provider keys] },
    { "TwoFactorProviders2", [2FA provider data] },
    { "MasterPasswordPolicy", [Master password policy] },
    // Only if the user has email 2FA
    { "SsoEmail2faSessionToken", [Token to allow email to be passed through SSO flow] }
}
```

## Source 18: deep-dives/authentication/two-factor-auth.md > Two-Factor Authentication > Validating request with 2FA response

Section: Two-Factor Authentication > Validating request with 2FA response

When the Identity API receives the second authentication request that includes the additional 2FA
properties, it performs the authentication process again.

This time, the server is able to validate the 2FA response. To do this, it calls `ValidateAsync` on
the relevant `IUserTwoFactorTokenProvider` implementation for the `twoFactorProvider` sent by the
client in the request.

If the token is valid, a successful response is
[generated and returned to the client](./index.md#generating-a-response). If the user chose to
remember their 2FA entry, this response includes a token in the `TwoFactorToken` property that can
be included on subsequent requests to bypass 2FA.

## Source 19: deep-dives/passkeys/implementations/relying-party/index.md > Overview

Section: Overview

Bitwarden can act as a Relying Party (RP) for passkeys. This means that you can log in to Bitwarden
using a passkey. Bitwarden supports passkeys as a second factor of authentication (2FA) and as a
primary factor of authentication. When used as a primary factor of authentication, Bitwarden will
not require you to enter a username or password when logging in. In cases where your passkey
[supports encryption](prf.md), your passkey will be able to decrypt your data as well. If your
passkey does not support encryption, Bitwarden will prompt you to enter a password to unlock your
vault.

## Source 20: deep-dives/passkeys/implementations/relying-party/index.md > Overview > Implementations

Section: Overview > Implementations

Bitwarden currently has two implementations for authenticating users using passkeys:

- Older 2FA "WebAuthn" implementation
- Newer "Log in with Passkeys" implementation

Both implementations use the same FIDO2 technologies, but are completely separate and share almost
no code. From a user perspective "Log in with Passkeys" is a first-factor authentication method,
while the older "WebAuthn" implementation is a second-factor. "Log in with Passkeys" takes advantage
of FIDO2 User Verification and therefore completely replaces the other existing 2FA methods.

The 2FA implementation will eventually be consolidated with the newer "Log in with Passkey"
implementation.

## Source 21: index.md > FIDO2 and Passkeys > Architecture

Section: FIDO2 and Passkeys > Architecture

FIDO2 can be broken down into two main components: WebAuthn and CTAP2. WebAuthn is a web standard
that allows for the creation and use of passkeys through a well-defined JavaScript interface, and
CTAP2 is a protocol for communicating with external authenticators (also know as roaming
authenticators), such as hardware security keys (e.g. YubiKeys).

The interaction between these two components can vary depending on the use case:

- When using platform credentials, the interaction is always between the browser and the platform
  authenticator (i.e. the operating system) using native APIs.
- When using roaming authenticators, the interaction can be either:
  - Mediated by the platform, or
  - Directly between the browser and the authenticator using e.g. USB/HID or BLE protocols.

## Source 22: index.md > FIDO2 and Passkeys > What are passkeys?

Section: FIDO2 and Passkeys > What are passkeys?

Passkeys are another name given to the credentials defined by the two specifications:

- [World Wide Web Consortium’s (W3C) Web Authentication (WebAuthn)](https://www.w3.org/TR/webauthn-3/)
- [FIDO Alliance’s Client-to-Authenticator Protocol v2 (CTAP2)](https://fidoalliance.org/specs/fido-v2.1-ps-20210615/fido-client-to-authenticator-protocol-v2.1-ps-20210615.html)

which together make up what is usually referred to as the FIDO2 standard.

At its core, FIDO2 is based on public-key cryptography, where each passkey contains a unique
public/private key-pair. The public key is given to an application during the initial credential
creation operation, while the private key is never shared. The private key is then used in all
subsequent requests to sign challenges from the application to prove ownership of the key.

## Source 23: index.md > Overview > Implementations

Section: Overview > Implementations

Bitwarden currently has two implementations for authenticating users using passkeys:

- Older 2FA "WebAuthn" implementation
- Newer "Log in with Passkeys" implementation

Both implementations use the same FIDO2 technologies, but are completely separate and share almost
no code. From a user perspective "Log in with Passkeys" is a first-factor authentication method,
while the older "WebAuthn" implementation is a second-factor. "Log in with Passkeys" takes advantage
of FIDO2 User Verification and therefore completely replaces the other existing 2FA methods.

The 2FA implementation will eventually be consolidated with the newer "Log in with Passkey"
implementation.

## Source 24: mj-bw-hero.js:13 > mj-bw-hero.js:13

### code search hit (pattern: '(primary|backup).*email')
File: src/Core/MailTemplates/Mjml/components/mj-bw-hero.js:13
```
title: "string", // REQUIRED: large text stating primary purpose of the email
```

## Source 25: operations.md > Operations > Registering a passkey

Section: Operations > Registering a passkey

10. **Registration Completion**: Finally, the server responds to the client, indicating that the
    registration process was successful. At this point, the user has successfully registered a FIDO2
    credential that can be used for future authentication.

The private key generated during the credential creation process is always protected by the
authenticator/passkey provider, ensuring that the user's credentials are protected even if the
server is compromised.
