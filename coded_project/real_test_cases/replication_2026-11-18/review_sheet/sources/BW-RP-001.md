# Passages for story BW-RP-001

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: ConfirmOrganizationUserCommandTests.cs:268 > ConfirmOrganizationUserCommandTests.cs:268

### code search hit (pattern: 'two.step.login')
File: test/Core.Test/AdminConsole/OrganizationFeatures/OrganizationUsers/ConfirmOrganizationUserCommandTests.cs:268
```
Assert.Contains("User does not have two-step login enabled.", exception.Message);
```

## Source 2: ConfirmOrganizationUserCommandTests.cs:342 > ConfirmOrganizationUserCommandTests.cs:342

### code search hit (pattern: 'two.step.login')
File: test/Core.Test/AdminConsole/OrganizationFeatures/OrganizationUsers/ConfirmOrganizationUserCommandTests.cs:342
```
Assert.Contains("User does not have two-step login enabled.", result[1].Item2);
```

## Source 3: ConfirmOrganizationUserCommandTests.cs:381 > ConfirmOrganizationUserCommandTests.cs:381

### code search hit (pattern: 'two.step.login')
File: test/Core.Test/AdminConsole/OrganizationFeatures/OrganizationUsers/ConfirmOrganizationUserCommandTests.cs:381
```
Assert.Contains("User does not have two-step login enabled.", exception.Message);
```

## Source 4: SavePolicyCommandTests.cs:157 > SavePolicyCommandTests.cs:157

### code search hit (pattern: 'single.sign.on')
File: test/Core.Test/AdminConsole/OrganizationFeatures/Policies/SavePolicyCommandTests.cs:157
```
Assert.Contains("Turn on the Single organization policy because it is required for the Require single sign-on authentication policy", badRequestException.Message, StringComparison.OrdinalIgnoreCase);
```

## Source 5: credentials.md > Credentials > Storage modality > Server-side credentials

Section: Credentials > Storage modality > Server-side credentials

The credential is encrypted by the authenticator and stored in a database managed by the RP. This is
the traditional storage mode and is often used in 2FA flows.

This enables the authenticator to have unlimited storage capacity for credentials, since the data is
stored by the RP instead of by the authenticator. However, this means that a credential stored in
this way must be retrieved from the RP before the authenticator can use it.

## Source 6: deep-dives/authentication/index.md > Authentication > Client login strategies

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

## Source 7: deep-dives/authentication/index.md > Authentication > Client requests a token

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

## Source 8: deep-dives/authentication/index.md > Authentication > Client requests a token > Common properties of all authentication requests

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

## Source 9: deep-dives/authentication/index.md > Authentication > Client requests a token > Type-specific authentication request properties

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

## Source 10: deep-dives/authentication/index.md > Authentication > Identity API grants access

Section: Authentication > Identity API grants access

When the Identity service receives the token request at the `/connect/token` endpoint, one of two
classes take over, based on the grant type specified in the authentication request.

For more information on the responsibility of each of these validators, see the
[IdentityServer documentation](https://docs.duendesoftware.com/identityserver/).

## Source 11: deep-dives/authentication/index.md > Authentication > Identity API grants access > Generating a response

Section: Authentication > Identity API grants access > Generating a response

- `providerserviceuser` - The `ID` of the provider(s) for which the user is a user. For API token requests (grant type of `client_credentials`), the response differs based on the
client type, as follows:

<!-- prettier-ignore -->
| Client Type  | Claims |
| ------------ | ------ |
| Installation | `sub` - the installation `ID` |
| Internal     | `sub` - the internal `ID` |
| Organization | `sub` - the organization `ID` |
| User         | `sub` - the user ID <br /> `amr` - set to `Application` and `external` <br /> Plus all of the user claims from a password authentication request as listed above. |

#### Decryption information

The response will also contain a custom JSON response object containing the following properties:

<!-- prettier-ignore -->
| Property | Purpose |
| -------- | -------- |
| `PrivateKey` | The user’s RSA private key, encrypted with the user's symmetric encryption key. |
| `Key` | The user’s symmetric encryption key, encrypted with the user's master password. |
| `UserDecryptionOptions` | The ways that the user has available to them to decrypt their symmetric key. See [User Decryption Options](#appendix-userdecryptionoptions) for details. |
| `Kdf` | The user’s defined KDF type. |
| `KdfIterations` | The user’s defined KDF iterations. |
| `ForcePasswordReset`  | A boolean indicating whether the user must immediately reset their password. |
| `MasterPasswordPolicy` | The master password policy for any organizations of which the user is a member. |
| `TwoFactorToken` | A token that can be used to bypass 2FA. Generated when a user chooses to "remember" their 2FA response. |
| `ResetMasterPassword` (_obsolete_) | A boolean indicating whether the user needs to set their master password. It is explicitly set to `false` for users with Key Connector configured. This has been superseded by `UserDecryptionOptions.HasMasterPassword` but has been left for backward compatibility. |

For API token requests, the following additional properties are added to the response:

- `ApiUseKeyConnector` - set to `true` if the user is set to use Key Connector for master password
  retrieval.

## Source 12: deep-dives/authentication/index.md > Authentication > Identity API grants access > Validating the request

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

## Source 13: deep-dives/authentication/two-factor-auth.md > Two-Factor Authentication

Section: Two-Factor Authentication

When a user account requires two-factor authentication (2FA), the normal Bitwarden authentication
flow is diverted in order to handle the 2FA request.

## Source 14: deep-dives/authentication/two-factor-auth.md > Two-Factor Authentication > Handling 2FA response on the client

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

## Source 15: deep-dives/authentication/two-factor-auth.md > Two-Factor Authentication > Initial authentication request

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

## Source 16: deep-dives/authentication/two-factor-auth.md > Two-Factor Authentication > Validating request with 2FA response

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

## Source 17: deep-dives/passkeys/implementations/relying-party/index.md > Overview > Storage modality

Section: Overview > Storage modality

- The 2FA "WebAuthn" implementation supports both client-side and server-side storage mode.
- The "Log in with Passkeys" implementation only supports the client-side storage mode.

## Source 18: deep-dives/passkeys/implementations/relying-party/prf.md > Passkeys for decryption

Section: Passkeys for decryption

When a user logs into their Bitwarden vault, two related but distinct operations take place -
authentication and decryption.

When using a master password, the password itself serves both of these purposes - authenticating the
user by verifying the password was entered correctly, and allowing decryption of your data through
the derivation of an encryption key from the password. For more detail on this, see the
[Bitwarden Security Whitepaper](https://bitwarden.com/help/bitwarden-security-white-paper/).

Passkeys inherently provide the mechanism for authentication. The `prf` extension introduced in the
WebAuthn [specification](https://w3c.github.io/webauthn/#prf-extension) provides the framework
necessary for passkeys to be used for decryption as well.

## Source 19: deep-dives/passkeys/implementations/relying-party/prf.md > Passkeys for decryption > Tips for using your passkey for decryption > What if I am prompted for my master password when using a PRF-enabled passkey?

Section: Passkeys for decryption > Tips for using your passkey for decryption > What if I am prompted for my master password when using a PRF-enabled passkey?

Support for PRF varies greatly across authenticators and platforms. Only when all members of the
WebAuthn assertion ceremony support PRF can Bitwarden obtain the key necessary for decryption. If
you registered a passkey with PRF support, but you are prompted for your master password on login,
make sure you are using the same operating system and browser that you used during registration.

## Source 20: index.md > Authentication > Identity API grants access > Validating the request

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

## Source 21: two-factor-auth.md > Two-Factor Authentication > Handling 2FA response on the client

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

## Source 22: two-factor-auth.md > Two-Factor Authentication > Initial authentication request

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

## Source 23: two-factor-auth.md > Two-Factor Authentication > Validating request with 2FA response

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
