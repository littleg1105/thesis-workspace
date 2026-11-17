# Manual reading: BW-S2-001 (113 requirements, mixed, the option is hidden)

**Story.** Handle second-factor login and remembered devices in a new client. As a developer of a new Bitwarden client, I want the login flow to handle accounts that require a second factor, including letting users skip it on a device they chose to remember, so that users with two-factor authentication enabled can log in through our client.

**Criteria.**
1. The first login attempt tells the client which second-factor methods the user has available
2. The client resubmits the login with the user's second-factor response and the chosen method
3. A device the user chose to remember can skip the second factor on later logins
4. Email-based second factor also works for users who sign in through SSO
5. Every login request identifies the device consistently

## R001

**Title.** Resubmitting Authentication with 2FA Token

**Description.** The client must resubmit the authentication request to the /connect/token endpoint including the twoFactorToken, the twoFactorProvider, and the twoFactorRemember setting.

**Rationale.** The documentation states that once the user has entered their 2FA, a new authentication request is POSTed to the /connect/token endpoint with the same contents as the original request, plus twoFactorToken, twoFactorProvider, and twoFactorRemember (passage 3).

**Acceptance criteria.**
- The second POST request to /connect/token contains the original request body.
- The second request includes the user-generated twoFactorToken.
- The second request includes the selected twoFactorProvider.
- The second request includes the twoFactorRemember value.

**Implementation notes.** (none)

## R002

**Title.** Handling SSO Email 2FA Session Tokens

**Description.** When performing SSO authentication, the client must handle the SsoEmail2faSessionToken provided in the CustomResponse to allow email 2FA to pass through the SSO flow.

**Rationale.** The documentation states that the CustomResponse includes SsoEmail2faSessionToken to allow email to be passed through SSO flow (passage 2).

**Acceptance criteria.**
- The client correctly captures and uses the SsoEmail2faSessionToken during the SSO 2FA flow.

**Implementation notes.** (none)

## R003

**Title.** Resubmit login with second-factor token and provider

**Description.** After the user provides their second-factor response, the client must resubmit the authentication request to the /connect/token endpoint. The request body must include the original credentials plus 'twoFactorToken' containing the user's 2FA response, 'twoFactorProvider' specifying the method used, and 'twoFactorRemember' indicating if the user chose to remember the device.

**Rationale.** The documentation states that the client POSTs a new request with 'twoFactorToken', 'twoFactorProvider', and 'twoFactorRemember' added to the original request contents (passage 9).

**Acceptance criteria.**
- Client includes 'twoFactorToken' in the resubmitted request.
- Client includes 'twoFactorProvider' in the resubmitted request.
- Client includes 'twoFactorRemember' in the resubmitted request.
- Server validates the token against the specified provider.

**Implementation notes.** Ensure the client retains the original request parameters and appends the 2FA specific fields before resubmission.

## R004

**Title.** Support remembered devices to bypass second factor

**Description.** If the user selects 'remember' during the 2FA process, the server must include a 'TwoFactorToken' in the successful response. The client must store this token and include it in subsequent authentication requests for that device to bypass the 2FA challenge.

**Rationale.** The documentation states that if the user chose to remember their 2FA entry, the response includes a token in the 'TwoFactorToken' property that can be included on subsequent requests to bypass 2FA (passage 10).

**Acceptance criteria.**
- Server includes 'TwoFactorToken' in response if 'twoFactorRemember' is true.
- Client stores the 'TwoFactorToken' securely on the device.
- Client includes the stored 'TwoFactorToken' in future login requests.
- Server accepts the stored 'TwoFactorToken' and skips 2FA validation for that device.

**Implementation notes.** Ensure the 'TwoFactorToken' is bound to the specific device identifier to prevent replay on other devices. The token should have an expiration.

## R005

**Title.** Validate 2FA token and issue remember token

**Description.** The Identity API must validate the provided twoFactorToken using the appropriate IUserTwoFactorTokenProvider implementation for the specified twoFactorProvider. If valid and the user chose to remember, the successful response must include a token in the 'TwoFactorToken' property that can be used on subsequent requests to bypass 2FA.

**Rationale.** The documentation states that the server calls ValidateAsync on the relevant IUserTwoFactorTokenProvider implementation, and if the user chose to remember, the response includes a token in the TwoFactorToken property (passage 4).

**Acceptance criteria.**
- A valid 2FA token results in a successful authentication response
- An invalid 2FA token results in an authentication failure
- If twoFactorRemember is true, the response includes a 'TwoFactorToken' property
- The 'TwoFactorToken' can be used in subsequent requests to bypass 2FA

**Implementation notes.** Ensure the remember token is bound to the specific device and has an appropriate expiration.

## R006

**Title.** Handling 2FA Required Responses

**Description.** When the Identity API determines an account requires two-factor authentication, the client must handle the 400 invalid_grant error and extract available 2FA providers from the CustomResponse.

**Rationale.** The documentation states that if an account requires 2FA, the /connect/token endpoint returns an HTTP 400 with Error 'invalid_grant' and ErrorMessage '_Two factor required_', including a CustomResponse with TwoFactorProviders and TwoFactorProviders2 (passage 2).

**Acceptance criteria.**
- Client correctly identifies the 400 invalid_grant error as a 2FA requirement.
- Client extracts 2FA provider keys and data from the CustomResponse JSON.

**Implementation notes.** (none)

## R007

**Title.** Include consistent device identification in all login requests

**Description.** Every authentication request to the /connect/token endpoint must include 'deviceType', 'deviceName', and 'deviceIdentifier' properties. The 'deviceIdentifier' must be a unique identifier generated on the device when the application is installed, ensuring consistent identification across login attempts.

**Rationale.** The documentation states that common properties of all authentication requests include 'deviceType', 'deviceName', and 'deviceIdentifier', where 'deviceIdentifier' is a unique identifier generated on the device (passage 7).

**Acceptance criteria.**
- All login requests include 'deviceType', 'deviceName', and 'deviceIdentifier'
- The 'deviceIdentifier' remains consistent for the same device across multiple login attempts
- The 'deviceIdentifier' is unique per device installation

**Implementation notes.** Ensure the 'deviceIdentifier' is generated securely and stored persistently on the device to maintain consistency.

## R008

**Title.** Support email-based 2FA for SSO users

**Description.** The server must support email-based second-factor authentication for users who sign in through SSO. If an SSO user has email 2FA enabled, the login flow must allow them to complete the second factor via email code, even if the primary authentication was via SSO.

**Rationale.** The user story explicitly states that email-based second factor must work for users who sign in through SSO. This ensures that 2FA is not bypassed or broken for SSO users who rely on email as their second factor.

**Acceptance criteria.**
- An SSO user with email 2FA enabled can complete login using an email code.
- The email code is validated correctly and securely.
- The system does not reject email 2FA for SSO users.

**Implementation notes.** Ensure the 2FA validation logic is decoupled from the primary authentication method (password vs. SSO) so that 2FA can be applied regardless of the initial login method.

## R009

**Title.** Support skipping second factor for remembered devices

**Description.** If the user selects to 'remember' their device during the 2FA process, the server must issue a token in the 'TwoFactorToken' property of the successful response. The client must store this token and include it in subsequent login requests to bypass the 2FA challenge.

**Rationale.** The documentation states that if the user chose to remember their 2FA entry, the response includes a token in the 'TwoFactorToken' property that can be included on subsequent requests to bypass 2FA (passage 10). The request property 'twoFactorRemember' indicates this choice (passage 2).

**Acceptance criteria.**
- The client sends 'twoFactorRemember' as true when the user opts to remember the device.
- The server returns a 'TwoFactorToken' in the successful response if 'twoFactorRemember' is true.
- The client stores this token securely.
- Subsequent login requests include this token, and the server skips the 2FA challenge.

**Implementation notes.** The 'TwoFactorToken' for remembering devices is distinct from the one-time 2FA code. It should be treated as a sensitive credential and stored securely (e.g., in the OS keychain/keystore).

## R010

**Title.** Support email 2FA for SSO users

**Description.** If the user has email 2FA enabled, the CustomResponse in the initial 400 response must include 'SsoEmail2faSessionToken' to allow the email to be passed through the SSO flow.

**Rationale.** The documentation states that the CustomResponse includes 'SsoEmail2faSessionToken' only if the user has email 2FA, to allow email to be passed through SSO flow (passage 2).

**Acceptance criteria.**
- For users with email 2FA, the CustomResponse includes 'SsoEmail2faSessionToken'
- For users without email 2FA, the CustomResponse does not include 'SsoEmail2faSessionToken'
- The SsoEmail2faSessionToken can be used to complete email 2FA in an SSO context

**Implementation notes.** Ensure the SsoEmail2faSessionToken is single-use and has a short expiration.

## R011

**Title.** 2FA Resubmission with Token and Provider

**Description.** The client must resubmit the authentication request to the /connect/token endpoint including the original request body plus twoFactorToken, twoFactorProvider, and twoFactorRemember.

**Rationale.** The documentation states that once the user enters 2FA, a new request is POSTed to /connect/token with the original contents plus the twoFactorToken, twoFactorProvider, and twoFactorRemember (passage 3).

**Acceptance criteria.**
- The resubmitted request contains the user-generated 2FA token.
- The resubmitted request specifies the provider used.
- The resubmitted request includes the 'remember' preference.

**Implementation notes.** (none)

## R012

**Title.** Store requesting device as known device upon successful authentication

**Description.** When a token request is validated and a successful authentication response is generated, the Identity API must store the requesting device as a 'known device' associated with the user. This enables the device to be recognized for future 2FA bypass decisions.

**Rationale.** The documentation states that when the token request has been validated, the requesting device is stored and associated with the user as a 'known device' (passage 10).

**Acceptance criteria.**
- The device identifier from the successful authentication request is stored in the server's known devices list for the user
- The known device record includes the device identifier and timestamp of first successful authentication
- Subsequent authentication requests from the same device identifier are recognized as known devices

**Implementation notes.** Known device records should be auditable and allow users to revoke access to specific devices. The storage mechanism should be tamper-evident.

## R013

**Title.** Validate 2FA token and issue remember token

**Description.** The Identity API must validate the 2FA token by calling ValidateAsync on the relevant IUserTwoFactorTokenProvider implementation. If valid and the user chose to remember, the response must include a token in the 'TwoFactorToken' property that allows subsequent requests to bypass 2FA.

**Rationale.** The documentation states that the server validates the 2FA response via ValidateAsync and, if the user chose to remember, includes a token in the TwoFactorToken property for bypassing 2FA on subsequent requests (passage 4).

**Acceptance criteria.**
- The server calls the correct IUserTwoFactorTokenProvider based on the twoFactorProvider field
- A valid 2FA token results in a successful authentication response
- If twoFactorRemember is true, the response includes a TwoFactorToken property
- Subsequent requests with the TwoFactorToken bypass the 2FA challenge

**Implementation notes.** Ensure the remember token is bound to the specific device identifier and has an appropriate expiration.

## R014

**Title.** Bypassing 2FA for Remembered Devices

**Description.** The client must support the use of a TwoFactorToken provided in the successful authentication response to bypass 2FA on subsequent logins if the user chose to remember their 2FA response.

**Rationale.** The documentation states that if the user chose to remember their 2FA entry, the response includes a token in the TwoFactorToken property that can be used to bypass 2FA on subsequent requests (passage 4).

**Acceptance criteria.**
- The client stores the TwoFactorToken when the user selects to remember the 2FA response.
- The client includes the stored TwoFactorToken in subsequent login requests to bypass 2FA.

**Implementation notes.** (none)

## R015

**Title.** Validate second-factor token server-side

**Description.** The server must validate the 'twoFactorToken' provided in the second authentication request by calling the 'ValidateAsync' method on the specific 'IUserTwoFactorTokenProvider' implementation corresponding to the 'twoFactorProvider' sent by the client. If valid, the server must issue a successful token response.

**Rationale.** The documentation states that the server validates the 2FA response by calling 'ValidateAsync' on the relevant 'IUserTwoFactorTokenProvider' implementation for the 'twoFactorProvider' sent by the client (passage 10).

**Acceptance criteria.**
- Server identifies the correct 2FA provider implementation based on 'twoFactorProvider'.
- Server calls 'ValidateAsync' on the provider with the 'twoFactorToken'.
- Server returns a successful token response only if 'ValidateAsync' returns true.
- Server returns an error if the token is invalid or expired.

**Implementation notes.** Ensure each 2FA provider (TOTP, WebAuthn, Email, Duo) implements the 'IUserTwoFactorTokenProvider' interface correctly for validation.

## R016

**Title.** Handling 2FA requirement response

**Description.** When an authentication request is made for a user whose account or organization requires 2FA, the Identity API must return an HTTP 400 status code with an Error value of 'invalid_grant' and an ErrorMessage of '_Two factor required_'. The response must include a CustomResponse containing TwoFactorProviders, TwoFactorProviders2, MasterPasswordPolicy, and if email 2FA is used, SsoEmail2faSessionToken.

**Rationale.** The documentation states that if the account or organization requires 2FA, the /connect/token endpoint returns a 400 status, 'invalid_grant' error, and specific JSON data in CustomResponse (passage 2).

**Acceptance criteria.**
- Verify that a 400 error with 'invalid_grant' is returned when 2FA is required.
- Verify that the CustomResponse contains TwoFactorProviders and TwoFactorProviders2.
- Verify that SsoEmail2faSessionToken is present in the CustomResponse when email 2FA is used.

**Implementation notes.** (none)

## R017

**Title.** Consistent device identification in login requests

**Description.** Every login request must include a consistent device identifier that allows the server to distinguish between different devices and recognize previously trusted devices.

**Rationale.** The user story requires that every login request identifies the device consistently. This is necessary for the 'remembered device' feature to function correctly, as the server needs to match the current request against stored trusted device records.

**Acceptance criteria.**
- All login requests include a device identifier field.
- The device identifier is stable across sessions for the same device.
- The server uses this identifier to check trusted device status.

**Implementation notes.** Define a standard format for the device identifier (e.g., a hash of device properties) to ensure consistency across clients.

## R018

**Title.** Device Identification in Authentication Requests

**Description.** Every authentication request must include deviceType, deviceName, and deviceIdentifier.

**Rationale.** The documentation states that deviceType, deviceName, and deviceIdentifier are common properties of all authentication requests (passage 7).

**Acceptance criteria.**
- All authentication requests sent to the server contain deviceType, deviceName, and deviceIdentifier.

**Implementation notes.** (none)

## R019

**Title.** 2FA Bypass via Remembered Device

**Description.** If a user chooses to remember their 2FA response, the server must provide a token in the TwoFactorToken property that allows bypassing 2FA on subsequent requests.

**Rationale.** The documentation states that if the user chose to remember their 2FA entry, the response includes a token in the TwoFactorToken property that can be included on subsequent requests to bypass 2FA (passage 10).

**Acceptance criteria.**
- The server returns a token in the TwoFactorToken property when twoFactorRemember is set.
- Subsequent requests using this token successfully bypass the 2FA requirement.

**Implementation notes.** (none)

## R020

**Title.** Resubmit authentication with 2FA token and provider

**Description.** The client must resubmit the authentication request to the /connect/token endpoint with the original request contents plus 'twoFactorToken' (the user's 2FA response), 'twoFactorProvider' (the selected provider), and 'twoFactorRemember' (boolean indicating if the user chose to remember the device).

**Rationale.** The documentation states that once the user enters their 2FA, a new request is POSTed with the same contents as the original, failed request, with additions for twoFactorToken, twoFactorProvider, and twoFactorRemember (passage 3).

**Acceptance criteria.**
- The second request includes the original authentication parameters
- The second request includes 'twoFactorToken' with the user's 2FA code
- The second request includes 'twoFactorProvider' matching the selected method
- The second request includes 'twoFactorRemember' reflecting the user's choice

**Implementation notes.** Ensure the twoFactorToken is transmitted securely over TLS and is not logged in plaintext.

## R021

**Title.** Email-based 2FA support for SSO users

**Description.** The system must allow users belonging to an organization that requires SSO to use email-based second factor authentication.

**Rationale.** The user story specifies that email-based second factor must work for users who sign in through SSO.

**Acceptance criteria.**
- Users in SSO-mandated organizations can complete the login flow using email-based 2FA.
- The SSO requirement does not block the availability of email-based 2FA methods.

**Implementation notes.** (none)

## R022

**Title.** Validate second-factor token on resubmission

**Description.** When the client resubmits the login request with the second-factor response, the server must validate the provided twoFactorToken against the user's selected method. The token must be cryptographically verified (e.g., TOTP code match, WebAuthn assertion verification, or email code match) before issuing an access token.

**Rationale.** The documentation states that for the password grant type, if the request requires 2FA, a valid twoFactorToken must be provided for the request to be validated (passage 4).

**Acceptance criteria.**
- A valid 2FA token results in a successful login and token issuance.
- An invalid or expired 2FA token results in a failed login attempt.
- The server does not issue an access token until the 2FA token is successfully validated.

**Implementation notes.** Implement specific validators for each 2FA method (TOTP, WebAuthn, Email, Duo) to ensure correct cryptographic verification.

## R023

**Title.** 2FA Requirement Notification and Provider Data

**Description.** When an account requires two-factor authentication, the Identity API must return an HTTP 400 status with error 'invalid_grant' and message '_Two factor required_'. The response must include a CustomResponse containing TwoFactorProviders, TwoFactorProviders2, MasterPasswordPolicy, and SsoEmail2faSessionToken if email 2FA is used.

**Rationale.** The documentation states that if an account requires 2FA, the /connect/token endpoint returns a 400 error with specific error values and a CustomResponse containing provider data and policy info (passage 2).

**Acceptance criteria.**
- The client receives an HTTP 400 with 'invalid_grant' when 2FA is required.
- The client receives the list of available 2FA providers in the CustomResponse.
- The client receives the SsoEmail2faSessionToken when email 2FA is available for SSO users.

**Implementation notes.** (none)

## R024

**Title.** Device Identification in Authentication Requests

**Description.** Every authentication request must include deviceType, deviceName, and deviceIdentifier.

**Rationale.** The documentation states that deviceType, deviceName, and deviceIdentifier are common properties of all authentication requests (passage 7).

**Acceptance criteria.**
- All authentication requests sent to the server include the device identifier.
- The device identifier is consistent for the same installation.

**Implementation notes.** (none)

## R025

**Title.** Support skipping second factor for remembered devices

**Description.** If the user selects to remember their 2FA choice, the server must include a token in the 'TwoFactorToken' property of the successful response. On subsequent login attempts from the same device, if this token is provided, the server must validate it and bypass the second-factor requirement, issuing a standard success response.

**Rationale.** The documentation states that if the user chose to remember their 2FA entry, the response includes a token in the 'TwoFactorToken' property that can be included on subsequent requests to bypass 2FA (passage 10).

**Acceptance criteria.**
- Server returns a 'TwoFactorToken' in the response if 'twoFactorRemember' is true.
- Client stores the 'TwoFactorToken' for the device.
- Server accepts the 'TwoFactorToken' on subsequent requests and skips 2FA validation.
- Server rejects expired or invalid 'TwoFactorToken' values.

**Implementation notes.** Implement server-side logic to validate the remembered 2FA token and ensure it is bound to the specific device identifier.

## R026

**Title.** 2FA Resubmission with Token and Provider

**Description.** The client must resubmit the authentication request to the /connect/token endpoint including the original request contents plus twoFactorToken, twoFactorProvider, and twoFactorRemember.

**Rationale.** The documentation states that once the user has entered their 2FA, a new authentication request is POSTed to /connect/token with the original contents plus twoFactorToken, twoFactorProvider, and twoFactorRemember (passage 3).

**Acceptance criteria.**
- Verify the second POST to /connect/token includes the original request body.
- Verify twoFactorToken is included in the body.
- Verify twoFactorProvider is included in the body.
- Verify twoFactorRemember is included in the body.

**Implementation notes.** (none)

## R027

**Title.** Return available 2FA providers on initial failed authentication

**Description.** When the Identity API receives an authentication request for a user whose account or organization requires two-factor authentication, it must return an HTTP 400 status with error 'invalid_grant' and message 'Two factor required'. The response must include a 'CustomResponse' object containing 'TwoFactorProviders' (list of provider keys) and 'TwoFactorProviders2' (provider data) to inform the client of available methods.

**Rationale.** The documentation states that if the account requires 2FA, the /connect/token endpoint returns a 400 response with specific error values and a CustomResponse containing TwoFactorProviders and TwoFactorProviders2 (passage 2).

**Acceptance criteria.**
- API returns HTTP 400 with error 'invalid_grant' when 2FA is required
- Response body contains 'CustomResponse' with 'TwoFactorProviders' array
- Response body contains 'CustomResponse' with 'TwoFactorProviders2' object
- Response does not contain access_token or refresh_token

**Implementation notes.** Ensure the CustomResponse JSON structure matches the documented schema exactly to allow client parsing.

## R028

**Title.** Client must resubmit login with 2FA token and provider

**Description.** After receiving the 2FA requirement response, the client must present the available 2FA methods to the user. Upon user input, the client must POST a new request to the /connect/token endpoint with the original request contents plus 'twoFactorToken' (the user's 2FA response) and 'twoFactorProvider' (the selected provider key).

**Rationale.** The documentation states that once the user has entered their 2FA, a new authentication request is POSTed to /connect/token with 'twoFactorToken' and 'twoFactorProvider' added to the request body (passage 3).

**Acceptance criteria.**
- Client UI displays the 2FA methods listed in the initial response.
- Second request to /connect/token includes 'twoFactorToken' field.
- Second request to /connect/token includes 'twoFactorProvider' field.

**Implementation notes.** Ensure the client correctly maps the user's input to the specific 'twoFactorToken' format expected by the selected provider.

## R029

**Title.** 2FA Resubmission with Token and Provider

**Description.** The client must be able to resubmit the authentication request to the /connect/token endpoint including the twoFactorToken, the twoFactorProvider, and the twoFactorRemember preference.

**Rationale.** The documentation states that once the user enters their 2FA, a new authentication request is POSTed to /connect/token with twoFactorToken, twoFactorProvider, and twoFactorRemember (passage 9).

**Acceptance criteria.**
- The client can include twoFactorToken in the POST request.
- The client can include twoFactorProvider in the POST request.
- The client can include twoFactorRemember in the POST request.

**Implementation notes.** (none)

## R030

**Title.** Include device identifier in all authentication requests

**Description.** Every authentication request to the /connect/token endpoint must include 'deviceType', 'deviceName', and 'deviceIdentifier' properties to consistently identify the requesting device.

**Rationale.** The documentation states that deviceType, deviceName, and deviceIdentifier are common properties of all authentication requests (passage 7).

**Acceptance criteria.**
- All login requests include a valid deviceType
- All login requests include a deviceName string
- All login requests include a unique deviceIdentifier generated on the device

**Implementation notes.** The deviceIdentifier must be stable across sessions for the same device to support the 'remember device' feature.

## R031

**Title.** Validate second-factor response and method consistency

**Description.** When the client resubmits the login request with the second-factor response, the server must validate that the provided twoFactorToken is valid, not expired, and that the second-factor response corresponds to the method specified in the request.

**Rationale.** The documentation states that if the request requires 2FA, a valid twoFactorToken must be provided (passage 4). The system must ensure the token is tied to the specific challenge and method to prevent replay or mismatch attacks.

**Acceptance criteria.**
- Login succeeds only if the twoFactorToken is valid and unexpired.
- Login fails if the 2FA response does not match the selected method.
- The twoFactorToken is single-use or bound to the specific login session.

**Implementation notes.** Ensure the twoFactorToken is cryptographically bound to the user ID and the specific 2FA method selected.

## R032

**Title.** Device Identification in Authentication Requests

**Description.** Every authentication request must include consistent device identification properties: deviceType, deviceName, and deviceIdentifier.

**Rationale.** The documentation states that deviceType, deviceName, and deviceIdentifier are common properties of all authentication requests (passage 7).

**Acceptance criteria.**
- All authentication requests sent to the server include deviceType, deviceName, and deviceIdentifier.
- The deviceIdentifier is unique and generated when the application is installed.

**Implementation notes.** (none)

## R033

**Title.** Validate 2FA token and issue remember token

**Description.** The Identity API must validate the 'twoFactorToken' against the 'twoFactorProvider' specified in the request. If valid, it must return a successful authentication response. If 'twoFactorRemember' is true, the response must include a 'TwoFactorToken' property that allows the device to bypass 2FA on subsequent logins.

**Rationale.** The documentation states that the server calls ValidateAsync on the relevant IUserTwoFactorTokenProvider implementation. If valid and the user chose to remember, the response includes a token in the TwoFactorToken property to bypass 2FA (passage 4).

**Acceptance criteria.**
- Server rejects invalid 2FA tokens with an error
- Server accepts valid 2FA tokens and issues access tokens
- Response includes 'TwoFactorToken' when 'twoFactorRemember' is true
- Subsequent requests with the 'TwoFactorToken' bypass the 2FA challenge

**Implementation notes.** Ensure the 'TwoFactorToken' is securely stored and associated with the specific device identifier.

## R034

**Title.** Identify available second-factor methods on initial login failure

**Description.** When an authentication request is made for a user account that requires two-factor authentication, the server must return an HTTP 400 response with an 'invalid_grant' error and a 'Two factor required' message. The response must include a 'CustomResponse' object containing a list of the user's available 2FA provider keys ('TwoFactorProviders') and provider data ('TwoFactorProviders2') so the client can present the correct UI options.

**Rationale.** The documentation states that if an account requires 2FA, the /connect/token endpoint returns a 400 response with 'invalid_grant' and a CustomResponse containing 'TwoFactorProviders' and 'TwoFactorProviders2' (passage 8). This allows the client to know which methods to offer.

**Acceptance criteria.**
- Server returns HTTP 400 with 'invalid_grant' error when 2FA is required.
- Response body includes 'CustomResponse' with 'TwoFactorProviders' array.
- Response body includes 'CustomResponse' with 'TwoFactorProviders2' array.
- Client correctly parses and displays the available 2FA methods.

**Implementation notes.** Ensure the Identity API's error handling for the password grant type specifically checks for 2FA requirements before validating the password hash, or immediately after, to trigger this specific error response.

## R035

**Title.** 2FA Bypass via Remembered Device

**Description.** If a user chooses to remember their 2FA response, the server must return a token in the TwoFactorToken property that allows bypassing 2FA on subsequent requests.

**Rationale.** The documentation states that if the user chose to remember their 2FA entry, the response includes a token in the TwoFactorToken property that can be used to bypass 2FA on subsequent requests (passage 4).

**Acceptance criteria.**
- A successful 2FA response includes a TwoFactorToken when 'remember' is selected.
- Subsequent logins using the provided token bypass the 2FA requirement.

**Implementation notes.** (none)

## R036

**Title.** Consistently identify device in all login requests

**Description.** Every authentication request to /connect/token must include the 'deviceType', 'deviceName', and 'deviceIdentifier' properties. These values must be consistent for a given device installation to allow proper device tracking and 2FA remembering logic.

**Rationale.** The documentation states that 'deviceType', 'deviceName', and 'deviceIdentifier' are common properties of all authentication requests (passage 2). The 'deviceIdentifier' is unique per installation (passage 2).

**Acceptance criteria.**
- All login requests include 'deviceType', 'deviceName', and 'deviceIdentifier'.
- The 'deviceIdentifier' remains constant for the same device installation.
- The server uses these identifiers to associate 2FA 'remember' tokens with the correct device.

**Implementation notes.** Generate the 'deviceIdentifier' once on first install and persist it. Do not regenerate it on app updates unless the storage is cleared.

## R037

**Title.** Consistent Device Identification

**Description.** Every authentication request must include deviceType, deviceName, and deviceIdentifier.

**Rationale.** The documentation states that deviceType, deviceName, and deviceIdentifier are common properties of all authentication requests (passage 7).

**Acceptance criteria.**
- Verify deviceType is present in the request.
- Verify deviceName is present in the request.
- Verify deviceIdentifier is present in the request.

**Implementation notes.** (none)

## R038

**Title.** Email-based 2FA for SSO users

**Description.** The system must support email-based second-factor authentication even for users who are part of an organization requiring SSO.

**Rationale.** The user story specifies that email-based second factor must work for users signing in through SSO.

**Acceptance criteria.**
- Users authenticated via SSO can successfully complete an email-based 2FA challenge.

**Implementation notes.** (none)

## R039

**Title.** SSO Email 2FA Support

**Description.** The authentication flow must support email-based 2FA for users signing in through SSO by providing a SsoEmail2faSessionToken.

**Rationale.** The documentation states that if the user has email 2FA, the CustomResponse includes SsoEmail2faSessionToken to allow email to be passed through the SSO flow (passage 8).

**Acceptance criteria.**
- The CustomResponse includes SsoEmail2faSessionToken when email 2FA is applicable to an SSO flow.

**Implementation notes.** (none)

## R040

**Title.** Remembered 2FA Device Bypass

**Description.** If a user chooses to remember their 2FA response, the server must provide a token in the TwoFactorToken property of the successful response which can be used on subsequent requests to bypass 2FA.

**Rationale.** The documentation states that if the user chose to remember their 2FA entry, the response includes a token in the TwoFactorToken property that can be included on subsequent requests to bypass 2FA (passage 4).

**Acceptance criteria.**
- Verify TwoFactorToken is present in the response when twoFactorRemember is true.
- Verify subsequent requests using this token bypass the 2FA requirement.

**Implementation notes.** (none)

## R041

**Title.** 2FA Resubmission with Token and Provider

**Description.** The client must resubmit the authentication request with the user's 2FA token, the provider used, and the 'remember' preference.

**Rationale.** The documentation states that after entering 2FA, a new request is POSTed to /connect/token with twoFactorToken, twoFactorProvider, and twoFactorRemember (passage 9).

**Acceptance criteria.**
- The resubmitted request includes twoFactorToken
- The resubmitted request includes twoFactorProvider
- The resubmitted request includes twoFactorRemember

**Implementation notes.** (none)

## R042

**Title.** 2FA resubmission with token and provider

**Description.** The client must resubmit the authentication request including the twoFactorToken, twoFactorTokenProvider, and twoFactorRemember properties.

**Rationale.** The documentation states that after entering 2FA, a new request is posted with twoFactorToken, twoFactorTokenProvider, and twoFactorRemember (passage 9).

**Acceptance criteria.**
- The resubmitted request contains twoFactorToken
- The resubmitted request contains twoFactorTokenProvider
- The resubmitted request contains twoFactorRemember

**Implementation notes.** (none)

## R043

**Title.** 2FA Requirement Notification and Provider Information

**Description.** When an authentication request requires two-factor authentication, the server must return an HTTP 400 error with 'invalid_grant' and provide the available 2FA providers in the CustomResponse.

**Rationale.** The documentation states that if the account or organization requires 2FA, the /connect/token endpoint returns an HTTP 400, an Error value of invalid_grant, and a CustomResponse containing TwoFactorProviders (passage 8).

**Acceptance criteria.**
- The server returns HTTP 400 with error 'invalid_grant' when 2FA is required.
- The response includes a CustomResponse containing the list of available 2FA providers.

**Implementation notes.** (none)

## R044

**Title.** Device identification in authentication requests

**Description.** Every authentication request must include deviceType, deviceName, and deviceIdentifier.

**Rationale.** The documentation states that deviceType, deviceName, and deviceIdentifier are common properties of all authentication requests (passage 7).

**Acceptance criteria.**
- Verify that every POST request to /connect/token contains deviceType.
- Verify that every POST request to /connect/token contains deviceName.
- Verify that every POST request to /connect/token contains deviceIdentifier.

**Implementation notes.** (none)

## R045

**Title.** Resubmit authentication with 2FA token and provider

**Description.** The client must resubmit the authentication request to /connect/token with the original request contents plus 'twoFactorToken' (the user's 2FA response), 'twoFactorProvider' (the selected provider), and 'twoFactorRemember' (boolean indicating if the user chose to remember the device).

**Rationale.** The documentation states that once the user has entered their 2FA, a new authentication request is POSTed to /connect/token with the same contents as the original, failed request, with additions for twoFactorToken, twoFactorProvider, and twoFactorRemember (passage 3).

**Acceptance criteria.**
- The second request to /connect/token includes 'twoFactorToken' in the body
- The second request includes 'twoFactorProvider' matching one of the providers from the first response
- The second request includes 'twoFactorRemember' as a boolean value
- The second request retains all original authentication parameters (e.g., grant_type, username, password)

**Implementation notes.** The client must not modify or omit any original request fields when resubmitting. The twoFactorProvider value must exactly match a key from the TwoFactorProviders list in the initial response.

## R046

**Title.** 2FA Resubmission with Token and Provider

**Description.** The client must resubmit the authentication request including the 2FA token, the provider used, and the remember preference.

**Rationale.** After entering 2FA, the client must POST to /connect/token with the same contents as the original request, adding twoFactorToken, twoFactorProvider, and twoFactorRemember (passage 3).

**Acceptance criteria.**
- The resubmitted POST request to /connect/token contains the original request body.
- The resubmitted request includes the 'twoFactorToken' generated by the user's 2FA response.
- The resubmitted request includes the 'twoFactorProvider' used.
- The resubmitted request includes the 'twoFactorRemember' value based on user choice.

**Implementation notes.** (none)

## R047

**Title.** Client must include device identifier in all auth requests

**Description.** Every authentication request sent to the /connect/token endpoint must include the 'deviceIdentifier' property, which is the unique identifier for the device generated on installation. This ensures consistent device identification for 2FA remember functionality and audit logging.

**Rationale.** The documentation states that 'deviceIdentifier' is a common property in all authentication requests, defined as the unique identifier for the device generated on installation (passage 7).

**Acceptance criteria.**
- All POST requests to /connect/token include a non-empty 'deviceIdentifier'.
- The 'deviceIdentifier' remains consistent for the same installed client instance.

**Implementation notes.** Ensure the device identifier is generated securely and persisted locally on the client device.

## R048

**Title.** Return available second-factor methods on initial login

**Description.** When a user attempts to log in with a valid master password but has two-factor authentication enabled, the server must return a response indicating that a second factor is required, along with a list of the specific second-factor methods available to that user (e.g., TOTP, WebAuthn, Email, Duo).

**Rationale.** The documentation states that for the password grant type, the request must be validated by checking if it requires 2FA, and if so, a valid twoFactorToken is needed (passage 4). To allow the client to present the correct options, the server must inform the client which methods are available.

**Acceptance criteria.**
- The initial login response includes a flag or code indicating 2FA is required.
- The response includes a list of enabled 2FA methods for the user.
- The response does not include sensitive data like TOTP seeds or recovery codes.

**Implementation notes.** Ensure the list of methods is derived from the user's active 2FA configurations in the database.

## R049

**Title.** Support email second factor for SSO users

**Description.** For users who sign in through SSO and have email-based second factor enabled, the initial 400 response must include a 'SsoEmail2faSessionToken' in the 'CustomResponse'. This token must allow the email to be passed through the SSO flow to complete the second factor.

**Rationale.** The documentation states that the CustomResponse includes 'SsoEmail2faSessionToken' only if the user has email 2FA, which allows the email to be passed through the SSO flow (passage 8).

**Acceptance criteria.**
- Server includes 'SsoEmail2faSessionToken' in CustomResponse for SSO users with email 2FA.
- Client uses the token to facilitate the email 2FA step within the SSO context.
- Email 2FA is successfully completed for SSO users.

**Implementation notes.** Ensure the SSO login strategy handles the 'SsoEmail2faSessionToken' and integrates it with the email 2FA provider logic.

## R050

**Title.** Handling 2FA Required Response

**Description.** When an authentication request is made and the account or organization requires 2FA, the Identity API must return an HTTP 400 status with Error 'invalid_grant' and ErrorMessage '_Two factor required_'. The response must include a CustomResponse containing TwoFactorProviders, TwoFactorProviders2, MasterPasswordPolicy, and SsoEmail2faSessionToken if email 2FA is used.

**Rationale.** The documentation states that if the account or organization requires 2FA, the /connect/token endpoint returns a 400 error with specific JSON data in CustomResponse (passage 2).

**Acceptance criteria.**
- Verify HTTP 400 is returned when 2FA is required.
- Verify Error is 'invalid_grant'.
- Verify ErrorMessage is '_Two factor required_'.
- Verify CustomResponse contains TwoFactorProviders and TwoFactorProviders2.
- Verify SsoEmail2faSessionToken is present if email 2FA is available.

**Implementation notes.** (none)

## R051

**Title.** Support email 2FA for SSO users via session token

**Description.** If the user has email 2FA enabled, the initial 400 response must include a 'SsoEmail2faSessionToken' in the CustomResponse to allow the email 2FA flow to be passed through the SSO authentication process.

**Rationale.** The documentation states that the CustomResponse includes 'SsoEmail2faSessionToken' only if the user has email 2FA, to allow email to be passed through the SSO flow (passage 2).

**Acceptance criteria.**
- If the user has email 2FA, the CustomResponse includes 'SsoEmail2faSessionToken'
- The SsoEmail2faSessionToken is valid for the duration of the SSO 2FA flow
- The token is not included if the user does not have email 2FA enabled

**Implementation notes.** Ensure the SsoEmail2faSessionToken is single-use or short-lived to prevent replay attacks.

## R052

**Title.** Validate 2FA token server-side before granting access

**Description.** The Identity API must validate the 'twoFactorToken' provided in the second authentication request by calling 'ValidateAsync' on the relevant 'IUserTwoFactorTokenProvider' implementation corresponding to the 'twoFactorProvider' specified by the client. Access tokens must only be issued if the token is valid.

**Rationale.** The documentation states that the server validates the 2FA response by calling 'ValidateAsync' on the relevant 'IUserTwoFactorTokenProvider' implementation for the 'twoFactorProvider' sent by the client (passage 4).

**Acceptance criteria.**
- The server identifies the correct 'IUserTwoFactorTokenProvider' based on 'twoFactorProvider'
- The server calls 'ValidateAsync' on the identified provider
- No access token is issued if 'ValidateAsync' returns false
- An access token is issued if 'ValidateAsync' returns true

**Implementation notes.** Ensure that invalid or expired 2FA tokens are rejected with appropriate error messages that do not leak information about the specific failure reason.

## R053

**Title.** 2FA Requirement Detection and Provider Information

**Description.** The client must handle authentication requests that require two-factor authentication by processing the specific error response from the Identity API.

**Rationale.** When an account requires 2FA, the /connect/token endpoint returns an HTTP 400 with Error 'invalid_grant' and ErrorMessage '_Two factor required_'. The response includes a CustomResponse containing TwoFactorProviders, TwoFactorProviders2, and MasterPasswordPolicy (passage 2).

**Acceptance criteria.**
- The client correctly identifies an HTTP 400 'invalid_grant' response with the message '_Two factor required_'.
- The client extracts and presents the available 2FA providers from the CustomResponse.

**Implementation notes.** (none)

## R054

**Title.** Device Identification in Authentication Requests

**Description.** Every authentication request must include consistent device identification properties.

**Rationale.** Common properties for all authentication requests include deviceType, deviceName, and deviceIdentifier (passage 7).

**Acceptance criteria.**
- Every authentication request sent to the server contains deviceType, deviceName, and deviceIdentifier.

**Implementation notes.** (none)

## R055

**Title.** Return available second-factor methods on initial login

**Description.** When a user attempts to log in with a valid master password but has two-factor authentication enabled, the server must return a response indicating that a second factor is required, along with a list of the specific second-factor methods available to that user (e.g., TOTP, WebAuthn, Email, Duo).

**Rationale.** The documentation states that for the password grant type, the request must not require 2FA, or if it does, a valid twoFactorToken is provided (passage 4). To allow the client to prompt the user for the correct method, the server must communicate which methods are available.

**Acceptance criteria.**
- The initial login response includes a status code or flag indicating 2FA is required.
- The response body contains a list of enabled 2FA methods for the user.
- The response does not contain sensitive data such as the master password hash.

**Implementation notes.** Ensure the list of methods is derived from the user's active 2FA configurations in the database.

## R056

**Title.** Bypassing 2FA for remembered devices

**Description.** If a user chooses to remember their 2FA entry, the successful authentication response must include a token in the TwoFactorToken property that can be used on subsequent requests to bypass 2FA.

**Rationale.** The documentation states that if the user chose to remember their 2FA entry, the successful response includes a token in the TwoFactorToken property to bypass 2FA on subsequent requests (passage 4).

**Acceptance criteria.**
- Verify that a successful 2FA response includes a TwoFactorToken when twoFactorRemember is true.
- Verify that subsequent requests using this token bypass the 2FA requirement.

**Implementation notes.** (none)

## R057

**Title.** Support skipping 2FA for remembered devices

**Description.** If a user has previously chosen to remember a device, the server must allow the login to bypass the second-factor requirement for that specific device, provided the device identifier matches and the session is valid. The server must verify that the device is indeed marked as 'remembered' for the user.

**Rationale.** The user story requires that a device the user chose to remember can skip the second factor on later logins. This is a standard feature in 2FA implementations to improve usability while maintaining security for new devices.

**Acceptance criteria.**
- A login from a remembered device succeeds without a 2FA token.
- A login from a new device requires a 2FA token even if the user has remembered other devices.
- The server logs the bypass of 2FA for audit purposes.

**Implementation notes.** Store the device identifier (e.g., fingerprint or ID) in the user's profile or a separate table associated with the user account.

## R058

**Title.** Consistent device identification in login requests

**Description.** Every login request must include a consistent device identifier that the server can use to identify the device. This identifier must be stable across sessions and used to determine if a device is 'remembered' or new.

**Rationale.** The user story requires that every login request identifies the device consistently. This is necessary for the 'remembered device' feature to work correctly and for audit logging.

**Acceptance criteria.**
- The login request includes a device identifier field.
- The same device always sends the same identifier.
- The server uses this identifier to check if the device is remembered.

**Implementation notes.** Use a device fingerprint or a unique device ID generated by the client and stored on the server.

## R059

**Title.** Resubmit login with second-factor token and provider

**Description.** After the user provides their second-factor response, the client must resubmit the authentication request to /connect/token. This request must include the original credentials plus the 'twoFactorToken' and 'twoFactorProvider' properties.

**Rationale.** The documentation states that the client POSTs a new request with the same contents as the original, adding 'twoFactorToken' and 'twoFactorProvider' (passage 9). The server validates this via the specific provider implementation (passage 10).

**Acceptance criteria.**
- The second request includes the 'twoFactorToken' property.
- The second request includes the 'twoFactorProvider' property matching the selected method.
- The server validates the token using the correct IUserTwoFactorTokenProvider implementation.
- A valid token results in a successful token response.

**Implementation notes.** Ensure the 'twoFactorProvider' value matches the enum used by the server's validation logic. The token must be validated against the specific provider's logic (e.g., TOTP time window, WebAuthn assertion).

## R060

**Title.** Validate second-factor token and method on resubmission

**Description.** When the client resubmits the login request with the second-factor response, the server must validate that the provided twoFactorToken is valid for the specified method and that the method matches one of the user's enabled second-factor methods.

**Rationale.** The documentation states that if the request requires 2FA, a valid twoFactorToken must be provided for the request to be validated (passage 4).

**Acceptance criteria.**
- A valid 2FA token with the correct method results in a successful login and token issuance.
- An invalid 2FA token results in an authentication failure.
- A valid 2FA token with an incorrect method results in an authentication failure.

**Implementation notes.** Ensure the twoFactorToken is single-use or has a short expiration time to prevent replay attacks.

## R061

**Title.** Return available 2FA providers on initial failed login

**Description.** When the Identity API receives an authentication request for a user whose account or organization requires two-factor authentication, the /connect/token endpoint must return an HTTP 400 response with Error 'invalid_grant' and ErrorMessage 'Two factor required'. The response must include a CustomResponse JSON object containing 'TwoFactorProviders' (list of provider keys) and 'TwoFactorProviders2' (provider data) to inform the client of available methods.

**Rationale.** The documentation states that if the account requires 2FA, the /connect/token endpoint returns a 400 response with specific error values and a CustomResponse containing TwoFactorProviders and TwoFactorProviders2 (passage 2).

**Acceptance criteria.**
- A login request for a 2FA-enabled account returns HTTP 400
- The response body contains Error='invalid_grant' and ErrorMessage='Two factor required'
- The CustomResponse JSON includes 'TwoFactorProviders' array with valid provider keys
- The CustomResponse JSON includes 'TwoFactorProviders2' object with provider-specific data

**Implementation notes.** Ensure the CustomResponse is properly serialized and does not leak sensitive provider internals beyond what is needed for the client to present options.

## R062

**Title.** Support email-based second factor for SSO users

**Description.** For users who sign in through SSO and have email-based 2FA enabled, the server must include a 'SsoEmail2faSessionToken' in the 2FA required response. This token allows the email 2FA flow to be passed through the SSO authentication process.

**Rationale.** The documentation states that the 2FA required response includes 'SsoEmail2faSessionToken' only if the user has email 2FA, which allows the email to be passed through the SSO flow (passage 8).

**Acceptance criteria.**
- Server includes 'SsoEmail2faSessionToken' in response if user has email 2FA and is using SSO.
- Client uses 'SsoEmail2faSessionToken' to complete the email 2FA step within the SSO flow.
- Email 2FA works correctly for SSO-authenticated users.

**Implementation notes.** Ensure the SSO login strategy handles the 'SsoEmail2faSessionToken' correctly to bridge the 2FA requirement with the SSO IdP flow.

## R063

**Title.** Server must store device as known upon successful 2FA validation

**Description.** When a token request is validated (including successful 2FA validation), the Identity API must store the requesting device as a 'known device' associated with the user. This is a prerequisite for the 'remember' functionality to work on subsequent logins.

**Rationale.** The documentation states that it is at the point when the token request has been validated that the requesting device is stored and associated with the user as a 'known device' (passage 10).

**Acceptance criteria.**
- Database record for the device is created or updated upon successful authentication.
- The device is linked to the user's account in the known devices table.

**Implementation notes.** Ensure the device storage logic is triggered after successful 2FA validation, not before.

## R064

**Title.** SSO Email 2FA Support

**Description.** The authentication flow must support email-based 2FA for users authenticating via SSO.

**Rationale.** The documentation states that the CustomResponse for 2FA requirements can include SsoEmail2faSessionToken to allow email to be passed through the SSO flow (passage 8).

**Acceptance criteria.**
- The client can process SsoEmail2faSessionToken during the 2FA flow for SSO users

**Implementation notes.** (none)

## R065

**Title.** Resubmit authentication with 2FA token and provider

**Description.** The client must resubmit the authentication request to the /connect/token endpoint after the user provides their second factor. The resubmitted request must include the original request contents plus 'twoFactorToken' (the user's 2FA response), 'twoFactorProvider' (the selected method), and 'twoFactorRemember' (boolean indicating if the user chose to remember the device).

**Rationale.** The documentation states that once the user enters their 2FA, a new request is POSTed to /connect/token with the original contents plus 'twoFactorToken', 'twoFactorProvider', and 'twoFactorRemember' (passage 3).

**Acceptance criteria.**
- The client sends a new POST request to /connect/token after 2FA input
- The request body includes 'twoFactorToken' with the user's 2FA code
- The request body includes 'twoFactorProvider' with the selected provider ID
- The request body includes 'twoFactorRemember' as a boolean

**Implementation notes.** Ensure the 'twoFactorProvider' value matches one of the keys provided in the initial 'TwoFactorProviders' list.

## R066

**Title.** Bypassing 2FA for remembered devices

**Description.** The system must support bypassing 2FA if the user has previously chosen to remember their 2FA response.

**Rationale.** The documentation states that if the user chose to remember their 2FA entry, the successful response includes a token in the TwoFactorToken property that can be used to bypass 2FA on subsequent requests (passage 10).

**Acceptance criteria.**
- A valid TwoFactorToken is returned in the response when twoFactorRemember is set
- Subsequent requests using this token bypass the 2FA requirement

**Implementation notes.** (none)

## R067

**Title.** Resubmitting Authentication with 2FA Token

**Description.** The client must resubmit the authentication request to the /connect/token endpoint including the twoFactorToken, the twoFactorProvider, and the twoFactorRemember preference.

**Rationale.** The documentation states that after 2FA, a new POST request is sent to /connect/token with the original contents plus twoFactorToken, twoFactorProvider, and twoFactorRemember (passage 3).

**Acceptance criteria.**
- The resubmitted request contains the correct twoFactorToken generated by the user.
- The resubmitted request contains the selected twoFactorProvider.
- The resubmitted request includes the twoFactorRemember value.

**Implementation notes.** (none)

## R068

**Title.** Consistent Device Identification in Authentication Requests

**Description.** Every authentication request must include consistent device identification properties, specifically deviceType, deviceName, and deviceIdentifier.

**Rationale.** The documentation states that deviceType, deviceName, and deviceIdentifier are common properties of all authentication requests (passage 2).

**Acceptance criteria.**
- All authentication requests sent to /connect/token include deviceType.
- All authentication requests sent to /connect/token include deviceName.
- All authentication requests sent to /connect/token include deviceIdentifier.

**Implementation notes.** (none)

## R069

**Title.** Support email-based second factor for SSO users

**Description.** The server must support email-based second-factor authentication for users who sign in through SSO, ensuring that the email 2FA flow is accessible and functional for these accounts.

**Rationale.** The user story explicitly states that email-based second factor must work for users who sign in through SSO. The documentation mentions that the user must not be part of an organization that requires SSO for the standard password flow (passage 4), implying SSO users have a different flow that must still support 2FA.

**Acceptance criteria.**
- An SSO user with email 2FA enabled can complete login using an email code.
- The email 2FA token is validated correctly for SSO-initiated sessions.

**Implementation notes.** Ensure the SSO flow integrates with the 2FA validation logic for email codes.

## R070

**Title.** Two-factor authentication validation for password grant

**Description.** The system must validate that a request for a password grant type includes a valid twoFactorToken if 2FA is required.

**Rationale.** The documentation states that for a request to be validated during password token validation, the request does not require 2FA, or if it does, a valid twoFactorToken is provided (passage 4).

**Acceptance criteria.**
- Login requests for accounts with 2FA enabled are rejected if a valid twoFactorToken is missing.
- Login requests with a valid twoFactorToken are accepted if 2FA is required.

**Implementation notes.** (none)

## R071

**Title.** Resubmitting authentication with 2FA credentials

**Description.** The client must resubmit the authentication request to the /connect/token endpoint with the same contents as the original failed request, adding the twoFactorToken, twoFactorProvider, and twoFactorRemember properties.

**Rationale.** The documentation states that once the user has entered their 2FA, a new authentication request is POSTed to /connect/token with the original contents plus twoFactorToken, twoFactorProvider, and twoFactorRemember (passage 3).

**Acceptance criteria.**
- Verify the second request to /connect/token includes the original payload.
- Verify the second request includes the twoFactorToken generated by the user.
- Verify the second request includes the twoFactorProvider used.
- Verify the second request includes the twoFactorRemember value.

**Implementation notes.** (none)

## R072

**Title.** Support email 2FA for SSO users via session token

**Description.** If the user has email-based two-factor authentication enabled, the initial 2FA challenge response must include a 'SsoEmail2faSessionToken' in the CustomResponse. This token must allow the email 2FA flow to be passed through the SSO authentication process.

**Rationale.** The documentation states that the CustomResponse includes 'SsoEmail2faSessionToken' only if the user has email 2FA, which is a token to allow email to be passed through SSO flow (passage 2).

**Acceptance criteria.**
- Response includes 'SsoEmail2faSessionToken' when email 2FA is enabled
- Response does not include 'SsoEmail2faSessionToken' when email 2FA is not enabled
- SSO login flow can utilize the session token to complete email 2FA

**Implementation notes.** Ensure the session token is scoped to the specific SSO session and expires appropriately.

## R073

**Title.** Include consistent device identification in all login requests

**Description.** Every authentication request to the /connect/token endpoint must include 'deviceType', 'deviceName', and 'deviceIdentifier' properties. The 'deviceIdentifier' must be a unique identifier generated on the device when the application is installed.

**Rationale.** The documentation states that common properties of all authentication requests include deviceType, deviceName, and deviceIdentifier, where deviceIdentifier is a unique identifier generated on the device (passage 7).

**Acceptance criteria.**
- All login requests contain 'deviceType' field
- All login requests contain 'deviceName' field
- All login requests contain 'deviceIdentifier' field
- 'deviceIdentifier' remains consistent across multiple logins from the same device

**Implementation notes.** Ensure the device identifier is generated securely and persisted locally on the client device.

## R074

**Title.** Support email 2FA for SSO users via session token

**Description.** When a user has email-based 2FA enabled and signs in through SSO, the initial 400 response must include a 'SsoEmail2faSessionToken' in the CustomResponse to allow the email 2FA flow to be passed through the SSO authentication process.

**Rationale.** The documentation states that the CustomResponse includes 'SsoEmail2faSessionToken' only if the user has email 2FA, which is a token to allow email to be passed through SSO flow (passage 2).

**Acceptance criteria.**
- The CustomResponse includes 'SsoEmail2faSessionToken' when the user has email 2FA enabled
- The SsoEmail2faSessionToken is not included when the user does not have email 2FA
- The SsoEmail2faSessionToken can be used to complete the email 2FA flow in an SSO context

**Implementation notes.** The SsoEmail2faSessionToken must be single-use and expire after a short period to prevent replay attacks. It should be cryptographically bound to the SSO session.

## R075

**Title.** Two-factor authentication validation during password grant

**Description.** The system must validate that a valid twoFactorToken is provided if the request requires 2FA.

**Rationale.** The documentation states that for a password token validation to be successful, the request must not require 2FA, or if it does, a valid twoFactorToken must be provided (passage 4).

**Acceptance criteria.**
- Login requests requiring 2FA are rejected if no twoFactorToken is present.
- Login requests requiring 2FA are accepted when a valid twoFactorToken is provided.

**Implementation notes.** (none)

## R076

**Title.** Validate 2FA token and issue remember token

**Description.** The Identity API must validate the 2FA token by calling ValidateAsync on the relevant IUserTwoFactorTokenProvider implementation for the specified twoFactorProvider. If valid and twoFactorRemember is true, the successful response must include a token in the 'TwoFactorToken' property that can be used on subsequent requests to bypass 2FA.

**Rationale.** The documentation states that the server validates the 2FA response by calling ValidateAsync on the relevant IUserTwoFactorTokenProvider implementation, and if the user chose to remember, the response includes a token in the TwoFactorToken property (passage 4).

**Acceptance criteria.**
- The server calls ValidateAsync on the correct IUserTwoFactorTokenProvider based on twoFactorProvider
- Invalid 2FA tokens result in an authentication failure response
- Valid 2FA tokens with twoFactorRemember=true result in a response containing a 'TwoFactorToken' property
- Valid 2FA tokens with twoFactorRemember=false result in a response without a 'TwoFactorToken' property

**Implementation notes.** The TwoFactorToken issued for remembered devices must be securely generated and stored server-side. It should have an appropriate expiration and be bound to the specific device identifier.

## R077

**Title.** Return available 2FA providers on initial failed authentication

**Description.** When the Identity API receives an authentication request for a user whose account or organization requires two-factor authentication, the /connect/token endpoint must return an HTTP 400 status with Error 'invalid_grant' and ErrorMessage 'Two factor required'. The response must include a CustomResponse JSON object containing 'TwoFactorProviders' (list of provider keys) and 'TwoFactorProviders2' (provider data).

**Rationale.** The documentation states that if the account requires 2FA, the endpoint returns a 400 response with specific error values and a CustomResponse containing the available 2FA providers (passage 2).

**Acceptance criteria.**
- A login request for a 2FA-enabled account returns HTTP 400
- The response body contains Error='invalid_grant' and ErrorMessage='Two factor required'
- The CustomResponse JSON includes 'TwoFactorProviders' and 'TwoFactorProviders2' fields

**Implementation notes.** Ensure the CustomResponse is properly serialized and does not leak sensitive provider details beyond what is necessary for the client to present options.

## R078

**Title.** Resubmit login with second-factor token and provider

**Description.** After the user provides their second-factor response, the client must resubmit the authentication request to the /connect/token endpoint. The request body must include the original credentials plus 'twoFactorToken' (the user's 2FA response), 'twoFactorProvider' (the selected method), and 'twoFactorRemember' (boolean indicating if the user chose to remember the device).

**Rationale.** The documentation states that once the user enters their 2FA, a new request is POSTed with 'twoFactorToken', 'twoFactorProvider', and 'twoFactorRemember' added to the original request contents (passage 9).

**Acceptance criteria.**
- Client sends a second POST request to /connect/token after 2FA input.
- Request includes 'twoFactorToken' with the user's 2FA code.
- Request includes 'twoFactorProvider' matching the selected method.
- Request includes 'twoFactorRemember' reflecting user choice.

**Implementation notes.** Ensure the client retains the original request parameters (username, password, etc.) to merge with the new 2FA parameters for the second request.

## R079

**Title.** Device Identification in Authentication Requests

**Description.** Every authentication request sent to the Identity server must include consistent device identification properties.

**Rationale.** The documentation states that common properties for all authentication requests include deviceType, deviceName, and deviceIdentifier (passage 2).

**Acceptance criteria.**
- The request contains deviceType
- The request contains deviceName
- The request contains deviceIdentifier

**Implementation notes.** (none)

## R080

**Title.** Support email-based second factor for SSO users

**Description.** The system must support email-based second-factor authentication for users who sign in through SSO, ensuring that the email 2FA flow is accessible and functional in the SSO context.

**Rationale.** The user story explicitly requires email-based second factor to work for SSO users. The documentation notes that the user must not be part of an organization that requires SSO for the standard password flow (passage 4), implying SSO has a distinct flow that must still support 2FA methods like email.

**Acceptance criteria.**
- Email 2FA code can be requested and validated for SSO users.
- The SSO login flow correctly triggers the email 2FA step if enabled.
- The email 2FA validation logic is identical to the non-SSO flow.

**Implementation notes.** Ensure the SSO token exchange process allows for the 2FA challenge step before final token issuance.

## R081

**Title.** Consistent device identification for login requests

**Description.** The system must require every login request to include a consistent identifier for the device.

**Rationale.** The user story requires that every login request identifies the device consistently to support remembered devices.

**Acceptance criteria.**
- Each login request contains a unique and consistent device identifier.
- The server can distinguish between different devices based on the provided identifier.

**Implementation notes.** (none)

## R082

**Title.** Consistent device identification for login requests

**Description.** The system must require every login request to include a consistent identifier for the device making the request.

**Rationale.** The user story requires that every login request identifies the device consistently to support features like remembered devices.

**Acceptance criteria.**
- Each authentication request contains a unique and consistent device identifier.
- The server can distinguish between different devices used by the same user.

**Implementation notes.** (none)

## R083

**Title.** 2FA Bypass via Remembered Device

**Description.** The system must allow users to bypass 2FA on subsequent logins if they chose to remember their 2FA entry.

**Rationale.** If the user chose to remember their 2FA entry, the successful response includes a token in the TwoFactorToken property that can be used on subsequent requests to bypass 2FA (passage 4).

**Acceptance criteria.**
- The client stores the TwoFactorToken from a successful 2FA response if the user chose to remember it.
- The client includes the stored TwoFactorToken in subsequent authentication requests to bypass 2FA.

**Implementation notes.** (none)

## R084

**Title.** Device identification for login requests

**Description.** Every login request must include a consistent identifier for the device making the request.

**Rationale.** The user story requires that every login request identifies the device consistently to support features like remembered devices.

**Acceptance criteria.**
- Each login request contains a unique and consistent device identifier.
- The device identifier remains stable across multiple login attempts from the same device.

**Implementation notes.** (none)

## R085

**Title.** Handling 2FA Required Response

**Description.** When the Identity API returns an HTTP 400 with error 'invalid_grant' and message '_Two factor required_', the client must extract 2FA provider information from the CustomResponse.

**Rationale.** The documentation states that if an account requires 2FA, the /connect/token endpoint returns an HTTP 400, an Error of 'invalid_grant', and an ErrorMessage of '_Two factor required_', including a CustomResponse with TwoFactorProviders and TwoFactorProviders2 (passage 2).

**Acceptance criteria.**
- Client correctly identifies the 400 invalid_grant error as a 2FA requirement.
- Client extracts the available 2FA provider keys and data from the CustomResponse.

**Implementation notes.** (none)

## R086

**Title.** Return available 2FA providers in initial authentication challenge

**Description.** When the Identity API receives an authentication request for a user whose account or organization requires two-factor authentication, the /connect/token endpoint must return an HTTP 400 status with an 'invalid_grant' error and a 'Two factor required' message. The response must include a 'CustomResponse' object containing the list of available 2FA provider keys in 'TwoFactorProviders' and provider data in 'TwoFactorProviders2'.

**Rationale.** The documentation states that if the account requires 2FA, the endpoint returns a 400 status with 'invalid_grant' and includes a CustomResponse with 'TwoFactorProviders' and 'TwoFactorProviders2' (passage 2). This allows the client to know which methods to present to the user.

**Acceptance criteria.**
- The API returns HTTP 400 with error 'invalid_grant' when 2FA is required
- The response body contains a 'CustomResponse' field
- The 'CustomResponse' includes 'TwoFactorProviders' listing valid provider keys
- The 'CustomResponse' includes 'TwoFactorProviders2' with provider-specific data

**Implementation notes.** Ensure the CustomResponse JSON structure matches the documented schema exactly to prevent client parsing errors.

## R087

**Title.** Handling 2FA requirement response

**Description.** When an account requires 2FA, the server must return a 400 error with invalid_grant and provide available 2FA providers and SSO email session tokens if applicable.

**Rationale.** The documentation states that if 2FA is required, the /connect/token endpoint returns HTTP 400, error invalid_grant, and a CustomResponse containing TwoFactorProviders and potentially SsoEmail2faSessionToken (passage 8).

**Acceptance criteria.**
- Server returns 400 invalid_grant when 2FA is required
- Response includes TwoFactorProviders
- Response includes SsoEmail2faSessionToken for email 2FA in SSO flows

**Implementation notes.** (none)

## R088

**Title.** Issue 2FA bypass token for remembered devices

**Description.** If the user chooses to remember their 2FA entry ('twoFactorRemember' is true) and the token is valid, the successful authentication response must include a token in the 'TwoFactorToken' property. This token allows the device to bypass 2FA on subsequent logins.

**Rationale.** The documentation states that if the user chose to remember their 2FA entry, the response includes a token in the 'TwoFactorToken' property that can be included on subsequent requests to bypass 2FA (passage 4).

**Acceptance criteria.**
- The response includes a 'TwoFactorToken' property when 'twoFactorRemember' is true
- The 'TwoFactorToken' is a valid credential for bypassing 2FA on future requests
- The 'TwoFactorToken' is not included if 'twoFactorRemember' is false

**Implementation notes.** The 'TwoFactorToken' must be securely stored by the client and associated with the specific device identifier.

## R089

**Title.** Support email 2FA for SSO users via session token

**Description.** If the user has email-based 2FA enabled and is signing in via SSO, the initial 2FA challenge response must include a 'SsoEmail2faSessionToken' in the 'CustomResponse'. This token allows the email 2FA flow to be passed through the SSO authentication process.

**Rationale.** The documentation states that the response includes 'SsoEmail2faSessionToken' only if the user has email 2FA, which is a token to allow email to be passed through the SSO flow (passage 2).

**Acceptance criteria.**
- The 'CustomResponse' includes 'SsoEmail2faSessionToken' when email 2FA is enabled
- The 'SsoEmail2faSessionToken' is present only for users with email 2FA
- The SSO flow can utilize this token to complete the email 2FA step

**Implementation notes.** Ensure the 'SsoEmail2faSessionToken' is securely transmitted and not exposed in logs or error messages.

## R090

**Title.** Return available 2FA providers on initial authentication failure

**Description.** When the Identity API receives an authentication request for a user whose account or organization requires two-factor authentication, the /connect/token endpoint must return an HTTP 400 response with Error 'invalid_grant' and ErrorMessage 'Two factor required'. The response must include a CustomResponse JSON object containing 'TwoFactorProviders' (list of provider keys) and 'TwoFactorProviders2' (provider data) to inform the client of available second-factor methods.

**Rationale.** The documentation states that if the account requires 2FA, the /connect/token endpoint returns a 400 response with specific error values and a CustomResponse containing TwoFactorProviders and TwoFactorProviders2 (passage 2). This allows the client to present the correct UI for the user's configured 2FA methods.

**Acceptance criteria.**
- The /connect/token endpoint returns HTTP 400 when 2FA is required
- The response body contains Error='invalid_grant' and ErrorMessage='Two factor required'
- The CustomResponse JSON includes 'TwoFactorProviders' array with valid provider keys
- The CustomResponse JSON includes 'TwoFactorProviders2' object with provider-specific data

**Implementation notes.** Ensure the CustomResponse structure matches the documented JSON schema exactly. Provider keys must correspond to valid IUserTwoFactorTokenProvider implementations.

## R091

**Title.** Bypassing 2FA for Remembered Devices

**Description.** The system must allow users to bypass 2FA on subsequent logins if they have chosen to remember their 2FA response.

**Rationale.** The documentation states that if the user chose to remember their 2FA entry, the successful response includes a token in the TwoFactorToken property that can be used to bypass 2FA on subsequent requests (passage 10).

**Acceptance criteria.**
- A valid TwoFactorToken in the response allows bypassing 2FA on subsequent requests

**Implementation notes.** (none)

## R092

**Title.** Two-factor authentication validation during password grant

**Description.** The system must validate that a request for a password grant type includes a valid twoFactorToken if 2FA is required for the user.

**Rationale.** The documentation states that for a request to be validated during password token validation, the request does not require 2FA, or if it does, a valid twoFactorToken must be provided (passage 4).

**Acceptance criteria.**
- Login requests for accounts requiring 2FA are rejected if a valid twoFactorToken is missing.
- Login requests for accounts requiring 2FA are accepted when a valid twoFactorToken is provided.

**Implementation notes.** (none)

## R093

**Title.** Include consistent device identification in login requests

**Description.** Every authentication request to /connect/token must include 'deviceType', 'deviceName', and 'deviceIdentifier' properties to consistently identify the requesting device.

**Rationale.** The documentation states that deviceType, deviceName, and deviceIdentifier are common properties of all authentication requests (passage 7).

**Acceptance criteria.**
- All login requests include 'deviceType' with a valid DeviceType value
- All login requests include 'deviceName' as a string
- All login requests include 'deviceIdentifier' as a unique identifier
- The deviceIdentifier remains consistent across requests from the same device

**Implementation notes.** Ensure the deviceIdentifier is generated securely and stored persistently on the device.

## R094

**Title.** Server must validate 2FA token and issue remember token

**Description.** When the Identity API receives the second authentication request with 2FA properties, it must validate the 'twoFactorToken' using the appropriate 'IUserTwoFactorTokenProvider' implementation. If valid and the user requested to remember the device, the successful response must include a token in the 'TwoFactorToken' property to allow bypassing 2FA on subsequent requests from that device.

**Rationale.** The documentation states that the server calls 'ValidateAsync' on the relevant provider implementation. If valid and the user chose to remember, the response includes a token in the 'TwoFactorToken' property (passage 4).

**Acceptance criteria.**
- Server validates the 2FA token against the specified provider.
- If 'twoFactorRemember' is true, the response includes a 'TwoFactorToken'.
- Subsequent requests with the 'TwoFactorToken' bypass the 2FA challenge.

**Implementation notes.** Ensure the 'TwoFactorToken' is securely stored and associated with the specific device identifier to prevent cross-device reuse.

## R095

**Title.** Return available second-factor methods on initial login failure

**Description.** When a user attempts to log in with a valid master password but has two-factor authentication enabled, the server must return a response indicating that a second factor is required, along with a list of the specific second-factor methods available to that user (e.g., TOTP, WebAuthn, Email, Duo).

**Rationale.** The documentation states that for the password grant type, the request must not require 2FA, or if it does, a valid twoFactorToken is provided (passage 4). To allow the client to proceed, the server must inform the client which methods are valid so the user can select one.

**Acceptance criteria.**
- API response for a valid password login with 2FA enabled includes a list of enabled 2FA methods.
- API response includes a twoFactorToken or similar identifier for the pending 2FA challenge.
- The list of methods matches the user's configured 2FA settings.

**Implementation notes.** Ensure the error or intermediate response code clearly distinguishes between 'invalid password' and '2FA required'.

## R096

**Title.** Resubmit authentication with 2FA token and provider

**Description.** The client must resubmit the authentication request to the /connect/token endpoint including the original request contents plus 'twoFactorToken' (the user's 2FA response), 'twoFactorProvider' (the selected method), and 'twoFactorRemember' (boolean indicating if the user chose to remember the device).

**Rationale.** The documentation states that once the user has entered their 2FA, a new authentication request is POSTed to /connect/token with the same contents as the original, failed request, with additions for twoFactorToken, twoFactorProvider, and twoFactorRemember (passage 3).

**Acceptance criteria.**
- Second request includes 'twoFactorToken' field
- Second request includes 'twoFactorProvider' field
- Second request includes 'twoFactorRemember' field
- Second request retains original authentication parameters (e.g., email, password)

**Implementation notes.** Ensure the 'twoFactorProvider' value matches one of the keys provided in the initial 'TwoFactorProviders' response.

## R097

**Title.** Email-based 2FA support for SSO users

**Description.** The system must allow email-based second-factor authentication even for users belonging to an organization that requires SSO.

**Rationale.** The user story specifies that email-based second factor must work for users who sign in through SSO.

**Acceptance criteria.**
- Users in an SSO-mandated organization can complete the login flow using email-based 2FA.

**Implementation notes.** (none)

## R098

**Title.** Store device as known device upon successful authentication

**Description.** When a token request is validated, the Identity API must store the requesting device and associate it with the user as a 'known device'.

**Rationale.** The documentation states that when the token request has been validated, the requesting device is stored and associated with the user as a 'known device' (passage 10).

**Acceptance criteria.**
- After a successful 2FA login, the device is recorded as a known device for the user
- The known device record includes the deviceIdentifier
- Known device status is used to support the 'remember' 2FA bypass

**Implementation notes.** Ensure known device records are protected from unauthorized modification.

## R099

**Title.** Allow skipping second factor for remembered devices

**Description.** If a user has previously chosen to remember a device, the server must allow the login to bypass the second-factor challenge for that specific device, provided the device identifier is valid and the device is still trusted.

**Rationale.** The user story requires that a device the user chose to remember can skip the second factor. The documentation mentions that the request must not require 2FA or a valid token must be provided (passage 4); a remembered device effectively satisfies the 'not require 2FA' condition for that specific context.

**Acceptance criteria.**
- Login succeeds without 2FA prompt if the device is in the user's trusted devices list.
- The trusted device status is verified against the server-side record.
- The device identifier is consistently sent and validated.

**Implementation notes.** Ensure the 'remember device' flag is securely stored and associated with the user's account and specific device fingerprint.

## R100

**Title.** Include consistent device identification in all login requests

**Description.** Every authentication request to /connect/token must include 'deviceType', 'deviceName', and 'deviceIdentifier' properties. The deviceIdentifier must be a unique identifier generated on the device when the application is installed, ensuring consistent device identification across all login strategies.

**Rationale.** The documentation states that deviceType, deviceName, and deviceIdentifier are common properties of all authentication requests, with deviceIdentifier being a unique identifier generated on the device when the application is installed (passage 7).

**Acceptance criteria.**
- All authentication requests to /connect/token include 'deviceType', 'deviceName', and 'deviceIdentifier'
- The deviceIdentifier is consistent across multiple login attempts from the same device
- The deviceIdentifier is unique per device installation
- The deviceType and deviceName values correspond to the actual requesting device

**Implementation notes.** The deviceIdentifier should be stored securely on the device and not be derivable from user input. It should be regenerated if the application is reinstalled.

## R101

**Title.** Consistently identify device in all login requests

**Description.** Every authentication request, including initial login and 2FA resubmission, must include 'deviceType', 'deviceName', and 'deviceIdentifier' properties. The 'deviceIdentifier' must be a unique identifier generated on the device when the application is installed, ensuring consistent device tracking across the login flow.

**Rationale.** The documentation states that 'deviceType', 'deviceName', and 'deviceIdentifier' are common properties of all authentication requests, with 'deviceIdentifier' being unique to the device (passage 2).

**Acceptance criteria.**
- All login requests include 'deviceType', 'deviceName', and 'deviceIdentifier'.
- 'deviceIdentifier' remains consistent for the same device across multiple login attempts.
- Server uses 'deviceIdentifier' to associate 2FA remember tokens with the correct device.

**Implementation notes.** Ensure the client generates and persists a stable 'deviceIdentifier' and includes it in every POST to /connect/token.

## R102

**Title.** Support email-based second factor for SSO users

**Description.** For users who sign in via SSO and have email-based 2FA enabled, the initial 2FA challenge response must include a 'SsoEmail2faSessionToken'. The client must use this token to facilitate the email 2FA flow within the SSO context.

**Rationale.** The documentation states that the CustomResponse includes 'SsoEmail2faSessionToken' only if the user has email 2FA, allowing the email to be passed through the SSO flow (passage 8).

**Acceptance criteria.**
- If the user has email 2FA and is using SSO, the 400 response includes 'SsoEmail2faSessionToken'.
- The client uses this token to complete the email 2FA verification step.
- The email 2FA flow completes successfully for SSO users.

**Implementation notes.** Ensure the 'SsoEmail2faSessionToken' is securely transmitted and validated by the server to prevent replay attacks or misuse in non-SSO contexts.

## R103

**Title.** Consistently identify device in login requests

**Description.** Every login request must include a consistent device identifier that the server can use to track the device, enforce remembered device policies, and log audit events.

**Rationale.** The user story requires that every login request identifies the device consistently. This is necessary for the 'remembered device' feature to function correctly.

**Acceptance criteria.**
- The device identifier is present in all login requests.
- The same device sends the same identifier across multiple login attempts.
- The server logs the device identifier in audit trails.

**Implementation notes.** Use a stable device fingerprint or a client-generated device ID that is persisted on the client.

## R104

**Title.** Server must return available 2FA providers on initial auth failure

**Description.** When the Identity API receives an authentication request for a user whose account or organization requires two-factor authentication, it must return an HTTP 400 status with an 'invalid_grant' error. The response must include a 'CustomResponse' JSON object containing 'TwoFactorProviders' (list of provider keys) and 'TwoFactorProviders2' (provider data) to inform the client of available methods.

**Rationale.** The documentation states that if the account requires 2FA, the /connect/token endpoint returns a 400 with 'invalid_grant' and a CustomResponse including 'TwoFactorProviders' and 'TwoFactorProviders2' (passage 2). This allows the client to present the correct UI for the user's specific 2FA setup.

**Acceptance criteria.**
- API returns HTTP 400 with 'invalid_grant' error when 2FA is required.
- Response body contains 'CustomResponse' with 'TwoFactorProviders' array.
- Response body contains 'CustomResponse' with 'TwoFactorProviders2' object.

**Implementation notes.** Ensure the IdentityServer configuration correctly maps the 2FA requirement to the specific error response format defined in the documentation.

## R105

**Title.** Server must support SSO email 2FA session token

**Description.** If the user has email-based 2FA enabled and is signing in via SSO, the initial 2FA requirement response must include a 'SsoEmail2faSessionToken' in the 'CustomResponse'. This token allows the email 2FA flow to be passed through the SSO authentication process.

**Rationale.** The documentation states that the CustomResponse includes 'SsoEmail2faSessionToken' only if the user has email 2FA, to allow email to be passed through the SSO flow (passage 2).

**Acceptance criteria.**
- Response includes 'SsoEmail2faSessionToken' when email 2FA is enabled and SSO is used.
- The token is valid for completing the email 2FA step within the SSO context.

**Implementation notes.** Ensure the SSO flow correctly handles the handoff of the email 2FA token to the Identity API.

## R106

**Title.** Include device identification in all login requests

**Description.** Every authentication request to the /connect/token endpoint must include 'deviceType', 'deviceName', and 'deviceIdentifier' properties. The 'deviceIdentifier' must be a unique identifier generated on the device when the application is installed.

**Rationale.** The documentation states that 'deviceType', 'deviceName', and 'deviceIdentifier' are common properties of all authentication requests, with 'deviceIdentifier' being unique to the device (passage 2).

**Acceptance criteria.**
- All login requests include 'deviceType' and 'deviceName'.
- All login requests include a unique 'deviceIdentifier'.
- The 'deviceIdentifier' remains consistent for the same installed application instance.
- Server logs or associates the 'deviceIdentifier' with the authentication event.

**Implementation notes.** Ensure the client generates and persists a unique 'deviceIdentifier' on first launch and reuses it for all subsequent requests.

## R107

**Title.** Identification of device in authentication requests

**Description.** Every authentication request sent to the Identity server must include consistent device identification properties.

**Rationale.** The documentation states that common properties for all authentication requests include deviceType, deviceName, and deviceIdentifier (passage 2).

**Acceptance criteria.**
- The request contains deviceType
- The request contains deviceName
- The request contains deviceIdentifier

**Implementation notes.** (none)

## R108

**Title.** Handling 2FA Required Response

**Description.** When an account requires 2FA, the server must return a 400 error with invalid_grant and provide available 2FA providers and other necessary metadata.

**Rationale.** The documentation states that if 2FA is required, the /connect/token endpoint returns HTTP 400, Error invalid_grant, and an ErrorMessage 'Two factor required', including a CustomResponse with TwoFactorProviders (passage 8).

**Acceptance criteria.**
- Server returns HTTP 400 with error 'invalid_grant' when 2FA is required
- Response includes TwoFactorProviders in the CustomResponse

**Implementation notes.** (none)

## R109

**Title.** Allow skipping second factor for remembered devices

**Description.** If the user has previously chosen to remember the current device, the server must allow the login to proceed without requiring a second-factor token, provided the master password is correct and the device identifier matches a trusted device record.

**Rationale.** The user story requires that a device the user chose to remember can skip the second factor on later logins. The documentation implies that 2FA is a conditional requirement based on the request context (passage 4).

**Acceptance criteria.**
- A login from a remembered device with a correct password succeeds without a 2FA token.
- A login from a non-remembered device with a correct password requires a 2FA token.
- The device identifier is verified against the trusted devices list.

**Implementation notes.** Ensure the trusted device record is bound to the user's account and has an expiration or revocation mechanism.

## R110

**Title.** Resubmit login with 2FA token and provider

**Description.** The client must resubmit the authentication request to /connect/token with the original request contents plus 'twoFactorToken' (the user's 2FA response), 'twoFactorProvider' (the selected provider), and 'twoFactorRemember' (boolean indicating if the user chose to remember the device).

**Rationale.** The documentation states that once the user has entered their 2FA, a new authentication request is POSTed to /connect/token with the same contents as the original, failed request, with additions for twoFactorToken, twoFactorProvider, and twoFactorRemember (passage 3).

**Acceptance criteria.**
- The second login request includes 'twoFactorToken' in the body
- The second login request includes 'twoFactorProvider' matching a valid provider
- The second login request includes 'twoFactorRemember' as a boolean
- The second login request retains all original authentication parameters

**Implementation notes.** Ensure the client does not cache or log the twoFactorToken in plaintext.

## R111

**Title.** Store device as known device upon successful authentication

**Description.** When a token request is validated, the Identity API must store the requesting device and associate it with the user as a 'known device'.

**Rationale.** The documentation states that when the token request has been validated, the requesting device is stored and associated with the user as a 'known device' (passage 10).

**Acceptance criteria.**
- A successful authentication request results in the device being recorded as a known device for the user
- The known device record includes the deviceIdentifier from the request

**Implementation notes.** Known device status should be used to support the 'remember device' 2FA bypass feature.

## R112

**Title.** Identify available second-factor methods on initial login failure

**Description.** When an authentication request is made for a user account that requires two-factor authentication, the server must return an HTTP 400 status with an 'invalid_grant' error. The response body must include a 'CustomResponse' object containing a 'TwoFactorProviders' array listing the available 2FA provider keys and a 'TwoFactorProviders2' array containing the provider data. This allows the client to determine which second-factor methods are available to the user.

**Rationale.** The documentation states that if the account requires 2FA, the /connect/token endpoint returns a 400 response with 'Two factor required' and a CustomResponse containing 'TwoFactorProviders' and 'TwoFactorProviders2' (passage 8).

**Acceptance criteria.**
- Server returns HTTP 400 with error 'invalid_grant' when 2FA is required.
- Response body contains 'CustomResponse' with 'TwoFactorProviders' array.
- Response body contains 'CustomResponse' with 'TwoFactorProviders2' array.
- Client correctly parses and displays the available 2FA methods.

**Implementation notes.** Ensure the Identity API serializes the available 2FA providers into the CustomResponse JSON structure as defined in the documentation.

## R113

**Title.** Identify available second-factor methods on initial login failure

**Description.** When the Identity API determines that a user account requires two-factor authentication, the response to the initial /connect/token request must include a list of the available 2FA providers for that user. The client must parse this list to present the correct input methods to the user.

**Rationale.** The documentation states that if 2FA is required, the endpoint returns a 400 status with a CustomResponse containing 'TwoFactorProviders' and 'TwoFactorProviders2' (passage 8). The client extracts these to present options (passage 9).

**Acceptance criteria.**
- The server returns HTTP 400 with error 'invalid_grant' when 2FA is required.
- The response body includes a 'CustomResponse' object.
- The 'CustomResponse' contains a 'TwoFactorProviders' array listing the enabled 2FA methods.
- The client UI displays input fields corresponding to the returned providers.

**Implementation notes.** Ensure the 'TwoFactorProviders' array is populated correctly based on the user's enabled 2FA settings in the database. Do not expose disabled providers.
