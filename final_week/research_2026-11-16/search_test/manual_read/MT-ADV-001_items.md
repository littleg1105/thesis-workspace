# Manual reading: MT-ADV-001 (83 requirements, mixed, the option is hidden)

**Story.** CAS SSO with assume-email-verified. As an admin of a corporate Mastodon instance, I want to configure CAS single sign-on with CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true so my employees can log in using their existing CAS identities without re-verifying email.

**Criteria.**
1. CAS authentication is enabled via the documented environment variables
2. User identifier comes from the configured CAS attribute, not from CAS principal
3. Email verification step is skipped when the documented flag is set
4. Mastodon usernames are derived in the documented @uid@domain format

## R001

**Title.** CAS email attribute must be mapped correctly for account creation

**Description.** The system must use the attribute specified in CAS_EMAIL_KEY to set the user's email address during CAS authentication. If the email is assumed verified, this email must be stored as the verified email for the account.

**Rationale.** The documentation lists CAS_EMAIL_KEY as a configuration variable (passage 5). Proper email mapping is essential for account identification and communication.

**Acceptance criteria.**
- The user's email address is set from the attribute named in CAS_EMAIL_KEY
- If CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true, the email from CAS_EMAIL_KEY is marked as verified
- If CAS_EMAIL_KEY is not set, the system handles the missing email gracefully

**Implementation notes.** Ensure the OmniAuth CAS strategy maps the email attribute correctly to the user model.

## R002

**Title.** Secure CAS Communication

**Description.** The system must enforce secure communication with the CAS server. The configuration must support SSL/TLS for the connection, and if SSL verification is disabled via CAS_DISABLE_SSL_VERIFICATION, this must be an explicit administrative decision. The CAS_URL and CAS_VALIDATE_URL must be configured to use HTTPS to prevent credential interception.

**Rationale.** The documentation lists CAS_SSL and CAS_DISABLE_SSL_VERIFICATION as configuration options (passage 6). Given the high security profile of the platform and the transmission of authentication tokens, ensuring encrypted communication with the identity provider is a standard security requirement for SSO integrations.

**Acceptance criteria.**
- CAS connections are made over HTTPS by default or when CAS_SSL is true.
- If CAS_DISABLE_SSL_VERIFICATION is set to true, the system logs a warning or requires explicit confirmation, as this poses a security risk.
- Credentials and tokens are not transmitted over unencrypted HTTP connections.

**Implementation notes.** Ensure the HTTP client used for CAS validation respects the SSL settings and does not silently fall back to HTTP.

## R003

**Title.** CAS Authentication Enabled via Environment Variables

**Description.** The system must enable CAS single sign-on authentication when the CAS_ENABLED environment variable is set to true, utilizing the documented CAS configuration variables for URL, host, port, SSL, and validation endpoints.

**Rationale.** The documentation lists CAS_ENABLED and related variables (CAS_URL, CAS_HOST, CAS_PORT, CAS_SSL, CAS_VALIDATE_URL) as the configuration mechanism for CAS SSO (passage 5).

**Acceptance criteria.**
- Setting CAS_ENABLED=true activates the CAS OmniAuth strategy.
- The system correctly reads CAS_URL, CAS_HOST, CAS_PORT, and CAS_SSL to establish the connection to the CAS server.
- The system uses CAS_VALIDATE_URL to validate CAS tickets.

**Implementation notes.** Ensure the OmniAuth CAS strategy is initialized with the environment variables defined in config/initializers/3_omniauth.rb.

## R004

**Title.** CAS SSL Verification

**Description.** The system must verify the SSL certificate of the CAS server unless explicitly disabled via CAS_DISABLE_SSL_VERIFICATION. If disabled, the connection should be flagged as insecure in logs or admin interfaces.

**Rationale.** The documentation lists CAS_DISABLE_SSL_VERIFICATION as a configuration option (passage 6). Disabling SSL verification is a security risk that should be explicitly managed.

**Acceptance criteria.**
- By default, SSL certificates are verified during CAS communication.
- Setting CAS_DISABLE_SSL_VERIFICATION=true allows connections with invalid certificates.

**Implementation notes.** Ensure that disabling SSL verification does not silently occur; it should be a conscious admin decision.

## R005

**Title.** CAS Authentication Configuration via Environment Variables

**Description.** The system must enable CAS single sign-on authentication when the CAS_ENABLED environment variable is set to true, utilizing the documented CAS_* environment variables for connection details and attribute mapping.

**Rationale.** The documentation lists specific environment variables (CAS_ENABLED, CAS_URL, etc.) required to configure the CAS provider (passage 6). The user story requires enabling CAS SSO via these documented variables.

**Acceptance criteria.**
- Setting CAS_ENABLED=true initializes the CAS OmniAuth strategy.
- CAS connection parameters (URL, Host, Port, SSL) are read from their respective environment variables.
- The system fails gracefully or logs an error if required CAS variables are missing when CAS_ENABLED is true.

**Implementation notes.** Ensure the OmniAuth CAS strategy is registered in the application configuration only when CAS_ENABLED is true.

## R006

**Title.** CAS UID Attribute Mapping

**Description.** The system must derive the Mastodon username from the attribute specified in the CAS_UID_KEY environment variable, not from the CAS principal directly. The resulting username must follow the format @uid@domain.tld.

**Rationale.** The documentation states that CAS_UID_KEY is 'The key to the username to use for the account' and that 'The created account will be @uid@domain.tld' (passage 1). Using the correct attribute ensures consistent identity mapping.

**Acceptance criteria.**
- When CAS_UID_KEY is set to a specific attribute, the created account username matches the value of that attribute.
- The account handle is formatted as @<value>@<instance_domain>.

**Implementation notes.** Ensure the OmniAuth CAS strategy is configured to read the uid from the specified key in the CAS response.

## R007

**Title.** CAS User Identifier and Username Derivation

**Description.** The system must use the configured CAS attribute as the user identifier and derive Mastodon usernames in the @uid@domain.tld format.

**Rationale.** The documentation states that the created account will be @uid@domain.tld using the key to the username (passage 6).

**Acceptance criteria.**
- The user identifier is sourced from the configured CAS attribute.
- The resulting Mastodon username follows the @uid@domain.tld pattern.

**Implementation notes.** (none)

## R008

**Title.** CAS User Identifier and Username Derivation

**Description.** The system must use the configured CAS attribute as the user identifier and derive Mastodon usernames in the @uid@domain.tld format.

**Rationale.** The documentation states that the created account will be @uid@domain.tld using the key to the username (CAS_UID_KEY) (passage 6).

**Acceptance criteria.**
- The user identifier is pulled from the configured CAS attribute
- The resulting Mastodon username follows the @uid@domain.tld pattern

**Implementation notes.** (none)

## R009

**Title.** CAS SSL Verification Configuration

**Description.** The system must enforce SSL certificate verification for CAS connections unless the environment variable CAS_DISABLE_SSL_VERIFICATION is explicitly set to disable it. When disabled, the connection should be logged as a security risk.

**Rationale.** The documentation lists CAS_DISABLE_SSL_VERIFICATION as a configuration option (passage 1). Disabling SSL verification exposes the authentication flow to man-in-the-middle attacks, so it must be a conscious, explicit administrative decision.

**Acceptance criteria.**
- By default, SSL certificate verification is enabled for CAS connections.
- If CAS_DISABLE_SSL_VERIFICATION is set to true, the system proceeds without verifying the CAS server's certificate.
- An audit log entry or warning is generated when CAS_DISABLE_SSL_VERIFICATION is active.

**Implementation notes.** Ensure the OmniAuth CAS provider respects the SSL verification setting. Monitor for this flag in production environments.

## R010

**Title.** CAS SSL Verification Configuration

**Description.** The system must enforce SSL certificate verification for CAS connections unless the environment variable CAS_DISABLE_SSL_VERIFICATION is explicitly set to disable it. The CAS_CA_PATH should be used to specify the trusted CA bundle if the CAS server uses a private CA.

**Rationale.** The documentation lists CAS_SSL, CAS_CA_PATH, and CAS_DISABLE_SSL_VERIFICATION as configuration options (passage 1). Disabling SSL verification is a significant security risk and should be a deliberate, documented administrative decision.

**Acceptance criteria.**
- By default, SSL certificate verification is enabled for CAS connections.
- If CAS_DISABLE_SSL_VERIFICATION is set, the system logs a warning or requires explicit confirmation in the admin interface.

**Implementation notes.** Ensure that CAS_DISABLE_SSL_VERIFICATION defaults to false. If set to true, the connection should still be encrypted but trust is relaxed.

## R011

**Title.** CAS Attribute Mapping for Profile Data

**Description.** The system must map CAS attributes to user profile fields using the configured keys: CAS_NAME_KEY, CAS_EMAIL_KEY, CAS_NICKNAME_KEY, CAS_FIRST_NAME_KEY, CAS_LAST_NAME_KEY, CAS_LOCATION_KEY, CAS_IMAGE_KEY, and CAS_PHONE_KEY.

**Rationale.** The documentation lists these specific environment variables for mapping CAS attributes to user profile data (passage 6).

**Acceptance criteria.**
- User profile fields are populated from the corresponding CAS attributes based on the configured keys.
- If a key is not configured, the default attribute name is used or the field is left empty.

**Implementation notes.** Ensure that image URLs from CAS_IMAGE_KEY are validated to be supported formats (JPEG/PNG) as per documentation.

## R012

**Title.** CAS Attribute Security Mapping

**Description.** The system must map user profile attributes (name, email, nickname, etc.) from the CAS response using the keys specified in CAS_NAME_KEY, CAS_EMAIL_KEY, CAS_NICKNAME_KEY, CAS_FIRST_NAME_KEY, CAS_LAST_NAME_KEY, CAS_LOCATION_KEY, CAS_IMAGE_KEY, and CAS_PHONE_KEY.

**Rationale.** The documentation defines these specific environment variables for mapping CAS attributes to Mastodon user fields (passage 1). Correct mapping ensures that user data is populated accurately from the trusted identity provider.

**Acceptance criteria.**
- User profile fields are populated from the corresponding CAS attributes based on the configured keys.
- If a key is not configured, the default attribute name is used as per the implementation.

**Implementation notes.** Ensure that the CAS_IMAGE_KEY value is validated to be a supported format (JPEG or PNG) as noted in the documentation.

## R013

**Title.** CAS Attribute Sanitization

**Description.** Attributes retrieved from the CAS response (such as email, name, and image URL) must be validated and sanitized before being stored in the user profile. Specifically, the image URL from CAS_IMAGE_KEY must be validated to ensure it points to a supported format (JPEG or PNG) and is not an SVG.

**Rationale.** The documentation states for CAS_IMAGE_KEY: 'It is important to use a supported file format (JPEG or PNG, not SVG)' (passage 1). Storing unvalidated URLs or data from an external IdP can lead to XSS or other injection attacks.

**Acceptance criteria.**
- If the CAS image URL points to an SVG file, the system rejects the image or strips the attribute.
- Email addresses from CAS_EMAIL_KEY are validated for format before storage.

**Implementation notes.** Implement strict validation for the image URL content-type or extension if possible, or rely on the frontend to reject SVGs as per documentation hint.

## R014

**Title.** Email Verification Bypass for CAS

**Description.** When the environment variable CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to 'true', the system must skip the email verification step for users authenticating via CAS. The system must treat the email address provided by the CAS provider as verified.

**Rationale.** The documentation defines CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED as a flag to assume email verification (passage 6). The source code shows this flag is passed to the OmniAuth CAS strategy's security options (passage 24). The user story explicitly requires skipping email verification when this flag is set.

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true, new CAS users are not prompted to verify their email.
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is not 'true', standard email verification procedures apply to CAS users.
- The email address used for the account is taken from the attribute specified in CAS_EMAIL_KEY.

**Implementation notes.** Verify that the OmniAuth CAS strategy respects the assume_email_is_verified security option to bypass the verification queue.

## R015

**Title.** CAS Email Verification Bypass

**Description.** The system must skip the email verification step when CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to true.

**Rationale.** The source code shows that cas_options[:security][:assume_email_is_verified] is set based on whether ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] is equal to 'true' (passage 24).

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is 'true', users are not required to re-verify their email during CAS login

**Implementation notes.** The implementation should check if the environment variable is exactly the string 'true' (passage 24).

## R016

**Title.** User Identifier Derivation from Configured CAS Attribute

**Description.** The system must derive the Mastodon username from the attribute specified in the CAS_UID_KEY environment variable, rather than using the default CAS principal, and format it as @uid@domain.tld.

**Rationale.** The documentation states that CAS_UID_KEY defines the key to the username to use for the account, and the created account will be @uid@domain.tld (passage 6). The user story acceptance criteria explicitly require the identifier to come from the configured attribute.

**Acceptance criteria.**
- The username is extracted from the CAS response attribute defined by CAS_UID_KEY.
- The resulting Mastodon account handle follows the format @<uid>@<domain>.
- If CAS_UID_KEY is not set, the system uses the default behavior defined by the OmniAuth CAS strategy.

**Implementation notes.** Map the CAS_UID_KEY environment variable to the :uid_key option in the OmniAuth CAS configuration.

## R017

**Title.** CAS Username Derivation from UID Key

**Description.** The system shall derive the Mastodon username using the format @uid@domain.tld, where the uid is determined by the CAS_UID_KEY.

**Rationale.** The documentation states that the CAS_UID_KEY is the key to the username to use for the account and the created account will be @uid@domain.tld (passage 1).

**Acceptance criteria.**
- The username is constructed using the value provided by the key specified in CAS_UID_KEY.
- The resulting username follows the @uid@domain.tld pattern.

**Implementation notes.** (none)

## R018

**Title.** CAS UID Attribute Mapping

**Description.** The system must derive the Mastodon username from the attribute specified in the CAS_UID_KEY environment variable, not from the CAS principal directly. The resulting username must follow the format @uid@domain.tld.

**Rationale.** The documentation states that CAS_UID_KEY is 'The key to the username to use for the account' and that 'The created account will be @uid@domain.tld' (passage 1). Using the correct attribute ensures consistent identity mapping.

**Acceptance criteria.**
- When CAS_UID_KEY is set to a specific attribute, the created account username matches the value of that attribute.
- The account handle is formatted as @<uid_value>@<instance_domain>.

**Implementation notes.** Ensure the OmniAuth CAS strategy is configured to read the uid from the specified key in the CAS response.

## R019

**Title.** CAS Attribute Mapping for Profile Data

**Description.** The system must map CAS attributes to user profile fields using the keys specified in CAS_NAME_KEY, CAS_EMAIL_KEY, CAS_NICKNAME_KEY, CAS_FIRST_NAME_KEY, CAS_LAST_NAME_KEY, CAS_LOCATION_KEY, CAS_IMAGE_KEY, and CAS_PHONE_KEY.

**Rationale.** The documentation defines these keys as mapping specific CAS attributes to user profile data such as name, email, and avatar (passage 6).

**Acceptance criteria.**
- The user's display name is populated from the attribute specified in CAS_NAME_KEY.
- The user's email address is populated from the attribute specified in CAS_EMAIL_KEY.
- The user's avatar is populated from the URL in the attribute specified in CAS_IMAGE_KEY, if provided.
- Missing attributes in the CAS response do not cause login failure but result in empty profile fields.

**Implementation notes.** Ensure that the CAS_IMAGE_KEY value is a valid URL to a supported image format (JPEG or PNG) as per documentation. Handle missing attributes gracefully.

## R020

**Title.** CAS Username Derivation from UID Key

**Description.** The system shall derive the Mastodon username using the format @uid@domain.tld, where the uid is determined by the configured CAS_UID_KEY.

**Rationale.** The documentation states that the created account will be @uid@domain.tld and the CAS_UID_KEY is the key to the username to use for the account (passage 6).

**Acceptance criteria.**
- The username is constructed using the value from the attribute specified by CAS_UID_KEY.
- The resulting username follows the @uid@domain.tld pattern.

**Implementation notes.** (none)

## R021

**Title.** CAS User Identifier Mapping

**Description.** The system must derive the Mastodon username from the attribute specified in CAS_UID_KEY. The resulting username must follow the format @uid@domain.tld, where uid is the value from the CAS attribute.

**Rationale.** The documentation states that CAS_UID_KEY defines the key to the username and that the created account will be @uid@domain.tld (passage 6).

**Acceptance criteria.**
- The username is extracted from the attribute defined in CAS_UID_KEY.
- The final username format is @<value_of_uid_key>@<instance_domain>.

**Implementation notes.** Ensure the UID value is sanitized to prevent invalid characters in the local part of the username.

## R022

**Title.** CAS User Identifier Configuration

**Description.** The system must allow the user identifier to be configured using the CAS_UID_KEY attribute.

**Rationale.** The documentation states that CAS_UID_KEY is the key to the username to use for the account (passage 5).

**Acceptance criteria.**
- The account username is derived from the attribute specified in CAS_UID_KEY.

**Implementation notes.** (none)

## R023

**Title.** CAS User Identifier Configuration

**Description.** The system shall use the key specified by CAS_UID_KEY to determine the username for the created account.

**Rationale.** The documentation states that CAS_UID_KEY is the key to the username to use for the account (passage 5).

**Acceptance criteria.**
- The account username is derived from the attribute specified in CAS_UID_KEY.

**Implementation notes.** (none)

## R024

**Title.** Skip Email Verification When Flag is Set

**Description.** The system must skip the email verification step for new users authenticating via CAS when the CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED environment variable is set to 'true'.

**Rationale.** The documentation states that CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED controls whether the email is assumed verified (passage 5). The source code shows this flag is passed to the OmniAuth CAS security options (passage 14).

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true, new CAS users are not required to verify their email address before accessing the account.
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is not 'true', the standard email verification flow is enforced for new CAS users.

**Implementation notes.** Ensure the boolean value from ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] is correctly parsed and passed to the OmniAuth CAS strategy's security.assume_email_is_verified option.

## R025

**Title.** CAS Username Format

**Description.** Accounts created via CAS must follow the @uid@domain.tld format, where the username is derived from the configured CAS UID key.

**Rationale.** The documentation states that the created account will be @uid@domain.tld (passage 5).

**Acceptance criteria.**
- A user authenticated via CAS has a username in the format @[UID]@domain.tld.

**Implementation notes.** (none)

## R026

**Title.** Email verification must be skipped when CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is true

**Description.** When the environment variable CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to 'true', the system must skip the email verification step for users logging in via CAS. The email address provided by the CAS provider must be treated as verified.

**Rationale.** The documentation states that CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED controls whether the email is assumed verified (passage 5). The source code shows this flag is parsed as a boolean string comparison (passage 14). This allows corporate instances to trust their IdP's email verification.

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true, new CAS users are not sent email verification links
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true, the user's email status is marked as verified
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is not 'true', standard email verification applies

**Implementation notes.** In config/initializers/3_omniauth.rb, the flag is set via cas_options[:security][:assume_email_is_verified] (passage 14). Ensure the OmniAuth CAS strategy respects this flag.

## R027

**Title.** CAS Email Verification Bypass Configuration

**Description.** The system must support skipping the email verification step when the CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED environment variable is set to 'true'.

**Rationale.** The documentation states that cas_options[:security][:assume_email_is_verified] is set to true if ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] is 'true' (passage 14).

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to 'true', users authenticated via CAS do not undergo a separate email verification process.

**Implementation notes.** The value is parsed from the environment variable in config/initializers/3_omniauth.rb.

## R028

**Title.** CAS Email Verification Assumption Configuration

**Description.** The system shall allow the administrator to skip the email verification step when using CAS authentication by setting the CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED configuration to true.

**Rationale.** The documentation states that cas_options[:security][:assume_email_is_verified] is set based on whether the ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] environment variable is 'true' (passage 2).

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to 'true', the system does not require email verification for users authenticating via CAS.
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is not 'true', the system does not assume the email is verified.

**Implementation notes.** The setting is implemented in config/initializers/3_omniauth.rb via cas_options[:security][:assume_email_is_verified].

## R029

**Title.** CAS Authentication Configuration

**Description.** The system must support CAS single sign-on authentication using the provided CAS environment variables.

**Rationale.** The documentation lists several CAS configuration variables including CAS_ENABLED, CAS_URL, CAS_HOST, CAS_PORT, CAS_SSL, CAS_VALIDATE_URL, CAS_CALLBACK_URL, CAS_LOGOUT_URL, CAS_LOGIN_URL, CAS_UID_FIELD, CAS_CA_PATH, CAS_DISABLE_SSL_VERIFICATION, CAS_UID_KEY, CAS_NAME_KEY, CAS_EMAIL_KEY, CAS_NICKNAME_KEY, CAS_FIRST_NAME_KEY, CAS_LAST_NAME_KEY, CAS_LOCATION_KEY, CAS_IMAGE_KEY, CAS_PHONE_KEY, and CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED (passage 6).

**Acceptance criteria.**
- CAS authentication can be enabled via CAS_ENABLED
- All documented CAS environment variables are functional

**Implementation notes.** (none)

## R030

**Title.** CAS SSL Verification Configuration

**Description.** The system must allow administrators to configure SSL verification for the CAS server via CAS_SSL and CAS_DISABLE_SSL_VERIFICATION. If CAS_DISABLE_SSL_VERIFICATION is enabled, the system must not verify the CAS server's SSL certificate.

**Rationale.** The documentation lists CAS_SSL and CAS_DISABLE_SSL_VERIFICATION as configuration options (passage 1). Proper SSL configuration is critical for secure SSO communication.

**Acceptance criteria.**
- When CAS_SSL is true, the connection to the CAS server uses HTTPS.
- When CAS_DISABLE_SSL_VERIFICATION is true, SSL certificate validation is skipped for the CAS connection.

**Implementation notes.** Ensure that disabling SSL verification is clearly logged or warned about in the admin interface to prevent accidental misconfiguration.

## R031

**Title.** CAS Email Verification Assumption Configuration

**Description.** The system shall allow the administrator to skip the email verification step when using CAS authentication by setting the CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED environment variable to 'true'.

**Rationale.** The documentation states that cas_options[:security][:assume_email_is_verified] is set based on whether the ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] environment variable is 'true' (passage 2).

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to 'true', the system does not require email verification for CAS users.
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is not 'true', the system does not assume the email is verified.

**Implementation notes.** The setting is implemented in config/initializers/3_omniauth.rb (passage 2).

## R032

**Title.** Skip Email Verification for CAS Users

**Description.** When the CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED environment variable is set to 'true', the system must mark the user's email address as verified upon CAS login, bypassing the standard email verification step.

**Rationale.** The source code shows that cas_options[:security][:assume_email_is_verified] is set based on the ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] == 'true' check (passage 12). The user story requires skipping email verification when this flag is set.

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is 'true', new users created via CAS have their email status marked as verified.
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is not 'true', standard email verification procedures apply to CAS users.
- The email address used for verification status is derived from the CAS attribute specified in CAS_EMAIL_KEY.

**Implementation notes.** Ensure the security option assume_email_is_verified is correctly passed to the OmniAuth CAS strategy as shown in the initializer code.

## R033

**Title.** CAS Email Verification Bypass

**Description.** The system must skip the email verification step for CAS users when the CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED environment variable is set to 'true'.

**Rationale.** The source code shows that cas_options[:security][:assume_email_is_verified] is set to true if ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] == 'true' (passage 24).

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is 'true', users are not required to re-verify their email
- The setting is correctly read from the environment variable

**Implementation notes.** (none)

## R034

**Title.** CAS Authentication Configuration

**Description.** The system must support enabling CAS single sign-on via the environment variable CAS_ENABLED. When enabled, the system must use the configured CAS_URL, CAS_HOST, CAS_PORT, and CAS_SSL settings to establish the connection to the CAS server.

**Rationale.** The documentation lists CAS_ENABLED and related connection variables as the method to configure CAS authentication (passage 6).

**Acceptance criteria.**
- Setting CAS_ENABLED=true activates the CAS login option.
- The system connects to the CAS server using the specified host, port, and SSL settings.

**Implementation notes.** Ensure the CAS client library is correctly initialized with the environment variables.

## R035

**Title.** User Identifier Derivation from CAS Attributes

**Description.** The system must derive the Mastodon username from the attribute specified in CAS_UID_KEY, not from the CAS principal directly. The resulting account username must follow the format @uid@domain.tld, where uid is the value of the configured CAS attribute.

**Rationale.** The documentation states that CAS_UID_KEY is 'The key to the username to use for the account' and that 'The created account will be @uid@domain.tld' (passage 6).

**Acceptance criteria.**
- When a user logs in via CAS, the system extracts the value from the attribute defined in CAS_UID_KEY.
- The generated Mastodon account handle matches the pattern @<value_of_CAS_UID_KEY>@<instance_domain>.
- If CAS_UID_KEY is not set, the system uses the default behavior defined in the code or documentation, but the requirement specifies using the configured key.

**Implementation notes.** Map the CAS response attribute specified by CAS_UID_KEY to the user's local username field during account creation or login.

## R036

**Title.** Skip Email Verification for CAS

**Description.** When the environment variable CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to 'true', the system must mark the user's email address as verified upon CAS login, bypassing the standard email verification step.

**Rationale.** The source code shows that cas_options[:security][:assume_email_is_verified] is set based on this environment variable (passage 24). The documentation lists this variable under CAS settings (passage 6).

**Acceptance criteria.**
- If CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true, new users created via CAS have their email marked as verified.
- If the variable is not 'true', standard email verification procedures apply.

**Implementation notes.** This setting relies on the trustworthiness of the CAS provider to supply accurate email addresses.

## R037

**Title.** Mastodon Username Format Compliance

**Description.** The system must construct the Mastodon username in the format @uid@domain.tld, where uid is the value from the configured CAS attribute and domain.tld is the instance's domain.

**Rationale.** The documentation states that the created account will be @uid@domain.tld (passage 5) and that Mastodon usernames consist of a local username and the domain (passage 12).

**Acceptance criteria.**
- The resulting Mastodon account handle matches the pattern @<cas_uid_value>@<instance_domain>.
- The local part of the username is exactly the value retrieved from the CAS_UID_KEY attribute.

**Implementation notes.** Ensure the account creation logic correctly concatenates the CAS-provided uid with the instance domain.

## R038

**Title.** Mitigation of Account Hijacking via External Providers

**Description.** The system must ensure that allowing existing users to log in via external providers using the same email address does not facilitate account hijacking.

**Rationale.** The documentation warns that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is a potential security risk because it allows attackers to hijack an account if they create a new identity with a target's email address on a configured provider (passage 3).

**Acceptance criteria.**
- The system configuration must account for the risks associated with reattaching external providers to existing email addresses.

**Implementation notes.** (none)

## R039

**Title.** CAS Username Format Construction

**Description.** When creating accounts via CAS, the username must be constructed using the format @uid@domain.tld.

**Rationale.** The documentation states that the created account will be @uid@domain.tld using the CAS_UID_KEY (passage 5).

**Acceptance criteria.**
- New accounts created via CAS follow the @uid@domain.tld pattern.

**Implementation notes.** (none)

## R040

**Title.** Secure Communication with CAS Server

**Description.** The system must support secure communication with the CAS server by respecting the CAS_SSL and CAS_CA_PATH settings. If CAS_DISABLE_SSL_VERIFICATION is set, the system must allow disabling SSL verification, but this should be treated as a high-risk configuration.

**Rationale.** The documentation lists CAS_SSL, CAS_CA_PATH, and CAS_DISABLE_SSL_VERIFICATION as configuration options for the CAS provider (passage 6).

**Acceptance criteria.**
- When CAS_SSL is true, the connection to the CAS server uses HTTPS.
- If CAS_CA_PATH is provided, the system uses the specified CA certificate for verification.
- If CAS_DISABLE_SSL_VERIFICATION is true, SSL certificate verification is skipped, and a warning is logged or the configuration is flagged as insecure.

**Implementation notes.** Configure the HTTP client used for CAS validation to respect the SSL and CA path settings. Log a security warning if SSL verification is disabled.

## R041

**Title.** Secure Handling of CAS Credentials

**Description.** The system must ensure that CAS configuration variables, including any sensitive keys or URLs, are stored securely and not exposed in client-side code or logs. If CAS_SSL is used, SSL verification must be enforced unless explicitly disabled by CAS_DISABLE_SSL_VERIFICATION.

**Rationale.** General security best practice for SSO configurations. Passage 5 lists CAS_SSL and CAS_DISABLE_SSL_VERIFICATION as configuration options, implying SSL is the default secure transport. Passage 3 notes that external auth providers can be a security risk if not managed correctly.

**Acceptance criteria.**
- CAS configuration values are not visible in browser network requests or client-side JavaScript.
- SSL certificate verification is performed for CAS connections unless CAS_DISABLE_SSL_VERIFICATION is explicitly set to true.

**Implementation notes.** Audit logs to ensure no CAS tokens or attributes are logged in plaintext.

## R042

**Title.** CAS Authentication and Username Derivation

**Description.** The system must support CAS authentication using configured environment variables and derive usernames in the @uid@domain.tld format based on the configured CAS_UID_KEY.

**Rationale.** The documentation states that CAS_UID_KEY is the key to the username to use for the account, and the created account will be @uid@domain.tld (passage 6).

**Acceptance criteria.**
- CAS authentication is enabled via documented environment variables
- Usernames are created in the @uid@domain.tld format
- The username is derived from the attribute specified by CAS_UID_KEY

**Implementation notes.** (none)

## R043

**Title.** CAS Username Format

**Description.** Accounts created via CAS must follow the @uid@domain.tld format, where uid is the identifier from the CAS provider.

**Rationale.** The documentation states that the created account will be @uid@domain.tld (passage 5).

**Acceptance criteria.**
- The resulting username follows the pattern @[CAS_UID]@domain.tld.

**Implementation notes.** (none)

## R044

**Title.** CAS Email Verification Assumption Configuration

**Description.** The system shall skip the email verification step for CAS users when the CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED environment variable is set to 'true'.

**Rationale.** The source code shows that cas_options[:security][:assume_email_is_verified] is set to true if ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] is 'true' (passage 12).

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to 'true', users authenticated via CAS are treated as having verified emails.
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is not 'true', the email verification assumption is not applied.

**Implementation notes.** (none)

## R045

**Title.** CAS Email Verification Assumption Configuration

**Description.** The system must allow skipping the email verification step when the CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED environment variable is set to 'true'.

**Rationale.** The documentation states that cas_options[:security][:assume_email_is_verified] is set based on whether ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] is 'true' (passage 2).

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is 'true', users authenticated via CAS are not required to re-verify their email in Mastodon.
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is not 'true', the email verification step is not skipped.

**Implementation notes.** The setting is implemented in config/initializers/3_omniauth.rb via cas_options[:security][:assume_email_is_verified].

## R046

**Title.** CAS Email Verification Bypass

**Description.** The system must skip the email verification step when the CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED environment variable is set to 'true'.

**Rationale.** The source code in config/initializers/3_omniauth.rb shows that cas_options[:security][:assume_email_is_verified] is set to true if ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] == 'true' (passage 24).

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is 'true', users are not required to re-verify their email during CAS login.
- The email verification status is assumed to be verified based on the environment variable setting.

**Implementation notes.** (none)

## R047

**Title.** CAS Email Verification Assumption Configuration

**Description.** The system shall support skipping the email verification step when the CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED environment variable is set to 'true'.

**Rationale.** The documentation states that cas_options[:security][:assume_email_is_verified] is set based on whether ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] is 'true' (passage 12).

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to 'true', users authenticated via CAS are treated as having verified emails.
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is not 'true', the email verification assumption is not applied.

**Implementation notes.** The implementation should follow the logic in config/initializers/3_omniauth.rb where the value is compared to the string 'true'.

## R048

**Title.** CAS Username Derivation from UID Key

**Description.** The system must derive the Mastodon username using the format @uid@domain.tld, where the uid is determined by the CAS_UID_KEY.

**Rationale.** The documentation states that the created account will be @uid@domain.tld and CAS_UID_KEY is the key to the username to use for the account (passage 1).

**Acceptance criteria.**
- The username is constructed using the value provided by the key specified in CAS_UID_KEY.
- The resulting username follows the @uid@domain.tld pattern.

**Implementation notes.** (none)

## R049

**Title.** User Identifier Derived from Configured CAS Attribute

**Description.** The system must derive the Mastodon username from the attribute specified in the CAS_UID_KEY environment variable, rather than using the default CAS principal, to ensure correct account mapping.

**Rationale.** The documentation states that CAS_UID_KEY defines 'The key to the username to use for the account' and that the created account will be @uid@domain.tld (passage 5).

**Acceptance criteria.**
- When CAS_UID_KEY is set to a specific attribute (e.g., 'username'), the system uses that attribute's value for the local part of the Mastodon username.
- The system does not default to the CAS principal if CAS_UID_KEY is explicitly configured.

**Implementation notes.** Map the CAS_UID_KEY value to the OmniAuth CAS strategy's uid_key option.

## R050

**Title.** CAS Username Derivation from UID

**Description.** The system shall derive the Mastodon username using the format @uid@domain.tld, where the uid is obtained from the configured CAS_UID_KEY.

**Rationale.** The documentation states that the created account will be @uid@domain.tld using the key to the username (passage 6).

**Acceptance criteria.**
- The username follows the @uid@domain.tld pattern.
- The uid component is sourced from the attribute specified by CAS_UID_KEY.

**Implementation notes.** (none)

## R051

**Title.** Secure Handling of CAS SSL Verification

**Description.** The system must enforce SSL certificate verification for CAS connections unless explicitly disabled via the CAS_DISABLE_SSL_VERIFICATION environment variable, and if disabled, this must be logged as a security warning.

**Rationale.** The documentation lists CAS_DISABLE_SSL_VERIFICATION as a configuration option (passage 6). Disabling SSL verification is a significant security risk for authentication traffic, so it should be treated with caution and visibility.

**Acceptance criteria.**
- SSL verification is enabled by default for CAS connections.
- If CAS_DISABLE_SSL_VERIFICATION is set to true, the system logs a security warning at startup.
- The CAS_CA_PATH environment variable is used to specify custom CA certificates if provided.

**Implementation notes.** Map CAS_DISABLE_SSL_VERIFICATION and CAS_CA_PATH to the corresponding OmniAuth CAS security options.

## R052

**Title.** Mitigation of Account Hijacking via External Providers

**Description.** The system must ensure that allowing existing users to log in using external authentication providers they have not previously used (via ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH) is managed carefully to prevent account hijacking via email address matching.

**Rationale.** The documentation states that allowing existing users to log in using external authentication providers they have not previously used via the same e-mail address is a potential security risk, as it allows attackers to hijack an account if they manage to create a new identity with their target's e-mail address on any configured provider (passage 3).

**Acceptance criteria.**
- Administrators are aware of the risk associated with ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH when using CAS with assumed email verification.

**Implementation notes.** (none)

## R053

**Title.** CAS UID Attribute Mapping

**Description.** The system must derive the Mastodon username from the attribute specified by the CAS_UID_KEY environment variable, not from the CAS principal directly. The resulting username must follow the format @uid@domain.tld.

**Rationale.** The documentation states that CAS_UID_KEY is 'The key to the username to use for the account' and that 'The created account will be @uid@domain.tld' (passage 1). This ensures consistent identity mapping from the external IdP to the local instance.

**Acceptance criteria.**
- When CAS_UID_KEY is set to a specific attribute (e.g., 'username'), the created account uses the value of that attribute.
- The final account handle matches the pattern @<value_of_uid_key>@<instance_domain>.
- The system does not use the raw CAS principal string if it differs from the configured UID key value.

**Implementation notes.** Ensure the OmniAuth CAS strategy is configured to read the specific attribute defined in CAS_UID_KEY from the CAS response XML/JSON.

## R054

**Title.** CAS Authentication Configuration

**Description.** The system must support CAS single sign-on authentication using the provided CAS environment variables.

**Rationale.** The documentation lists several CAS configuration variables including CAS_ENABLED, CAS_URL, CAS_HOST, CAS_PORT, CAS_SSL, CAS_VALIDATE_URL, CAS_CALLBACK_URL, CAS_LOGOUT_URL, CAS_LOGIN_URL, CAS_UID_FIELD, CAS_CA_PATH, CAS_DISABLE_SSL_VERIFICATION, CAS_UID_KEY, CAS_NAME_KEY, CAS_EMAIL_KEY, CAS_NICKNAME_KEY, CAS_FIRST_NAME_KEY, CAS_LAST_NAME_KEY, CAS_LOCATION_KEY, CAS_IMAGE_KEY, CAS_PHONE_KEY, and CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED (passage 6).

**Acceptance criteria.**
- CAS authentication can be enabled and configured via environment variables.
- The system correctly utilizes the CAS configuration parameters for authentication.

**Implementation notes.** (none)

## R055

**Title.** Email Verification Bypass via CAS Security Flag

**Description.** When the environment variable `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED` is set to 'true', the system must skip the email verification step for users authenticating via CAS. The system must treat the email address provided by the CAS provider as verified.

**Rationale.** The documentation defines `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED` as a setting (passage 6). The source code in `config/initializers/3_omniauth.rb` shows that this environment variable is parsed and passed to the CAS options as `assume_email_is_verified` (passage 12). The user story explicitly requires skipping email verification when this flag is set.

**Acceptance criteria.**
- When `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED` is 'true', new users created via CAS do not receive an email verification request.
- When `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED` is not 'true', standard email verification procedures apply to CAS users.
- The internal security option `assume_email_is_verified` is set to true only when the environment variable is exactly 'true'.

**Implementation notes.** Verify that the boolean conversion of the environment variable matches the logic in `config/initializers/3_omniauth.rb` (strict equality with 'true').

## R056

**Title.** Skip Email Verification for CAS Users

**Description.** When the environment variable CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to 'true', the system must mark the user's email address as verified upon the first successful CAS login, bypassing the standard email confirmation step.

**Rationale.** The source code in config/initializers/3_omniauth.rb shows that the option assume_email_is_verified is set based on the environment variable CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED (passage 14). The user story explicitly requires skipping email verification when this flag is set.

**Acceptance criteria.**
- A new user logging in via CAS with CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true has their email marked as verified immediately.
- No email confirmation link is sent to the user when this flag is true.

**Implementation notes.** Verify that the user record's email_confirmed_at timestamp is set during the CAS callback when the flag is active.

## R057

**Title.** Email Verification Bypass via CAS Flag

**Description.** When the environment variable CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to 'true', the system must skip the email verification step for users authenticating via CAS, treating their email address as verified.

**Rationale.** The documentation defines CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED as a flag to assume email is verified (passage 6). The source code shows this flag is parsed as a boolean string comparison (passage 24).

**Acceptance criteria.**
- If CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is 'true', new CAS users are marked as email-verified without sending a confirmation email.
- If CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is not 'true' (or is unset), standard email verification procedures apply to CAS users.
- The flag is evaluated as a string comparison against 'true'.

**Implementation notes.** In the OmniAuth CAS configuration, set the security option assume_email_is_verified based on the environment variable. Ensure this flag does not bypass other security checks like account existence checks.

## R058

**Title.** Prevention of Account Hijacking via Email Reuse

**Description.** The system must prevent attackers from hijacking existing accounts by creating a new CAS identity with the same email address as a target user, unless explicitly allowed. If the feature to allow re-attachment of external providers (ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH) is enabled, the system must ensure that the email address matches exactly and warn administrators of the risk.

**Rationale.** The documentation states that allowing existing users to log in with new external providers using the same email is a potential security risk for account hijacking (passage 5). While the user story focuses on initial login, the security of the SSO integration must account for this known risk vector in the OmniAuth configuration.

**Acceptance criteria.**
- By default, a user cannot link a new CAS provider to an existing account if the email matches, unless ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is true.
- If ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is true, the system must verify that the email address from the CAS provider matches the existing account's email exactly.
- Administrators are informed of the security implications of enabling ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH.

**Implementation notes.** Review the OmniAuth configuration to ensure the re-attach logic is strictly controlled and logged.

## R059

**Title.** CAS Email Verification Assumption

**Description.** When the CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED environment variable is set to 'true', the system must skip the email verification step for users authenticating via CAS.

**Rationale.** The documentation states that cas_options[:security][:assume_email_is_verified] is set to true if ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] is 'true' (passage 14).

**Acceptance criteria.**
- Setting CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED to 'true' results in users being logged in without a separate email verification step.
- Setting CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED to any value other than 'true' does not skip email verification.

**Implementation notes.** The value is determined by checking if the environment variable equals the string 'true' (passage 14).

## R060

**Title.** CAS Authentication Configuration

**Description.** The system must support enabling CAS single sign-on via the environment variable CAS_ENABLED. When enabled, the system must utilize the configured CAS attributes for user identification, specifically using the key defined in CAS_UID_KEY to determine the username component of the Mastodon account.

**Rationale.** The documentation lists CAS_ENABLED and CAS_UID_KEY as the specific variables for enabling CAS and defining the username source (passage 6). The user story requires CAS authentication to be enabled and identifiers to come from configured attributes.

**Acceptance criteria.**
- Setting CAS_ENABLED=true activates the CAS login flow.
- The Mastodon username is derived from the attribute specified in CAS_UID_KEY.
- The resulting username format is @uid@domain.tld.

**Implementation notes.** Ensure the OmniAuth CAS strategy is correctly initialized with the options hash including the uid_key.

## R061

**Title.** CAS SSO must be enabled via documented environment variables

**Description.** The system must support enabling CAS single sign-on by setting the CAS_ENABLED environment variable to true. The configuration must include CAS_URL, CAS_HOST, CAS_PORT, CAS_SSL, CAS_VALIDATE_URL, CAS_CALLBACK_URL, CAS_LOGOUT_URL, CAS_LOGIN_URL, and CAS_UID_FIELD as documented.

**Rationale.** The documentation lists specific environment variables required for CAS configuration (passage 5). Enabling CAS requires these variables to be set correctly for the OmniAuth provider to function.

**Acceptance criteria.**
- Setting CAS_ENABLED=true activates the CAS login option
- All required CAS_* environment variables are validated and present when CAS is enabled
- The CAS login button is visible on the login page when CAS is enabled

**Implementation notes.** Ensure all CAS_* variables from passage 5 are validated during startup if CAS_ENABLED is true.

## R062

**Title.** CAS Username Derivation from UID Key

**Description.** The system must derive the Mastodon username in the format @uid@domain.tld using the key specified by CAS_UID_KEY.

**Rationale.** The documentation states that the created account will be @uid@domain.tld using the key to the username to use for the account, which is CAS_UID_KEY (passage 6).

**Acceptance criteria.**
- The generated username follows the @uid@domain.tld pattern.
- The 'uid' portion of the username is retrieved from the attribute specified in CAS_UID_KEY.

**Implementation notes.** (none)

## R063

**Title.** CAS SSL Verification Control

**Description.** The system must allow administrators to disable SSL certificate verification for the CAS server connection via the CAS_DISABLE_SSL_VERIFICATION environment variable, while defaulting to verification enabled.

**Rationale.** The documentation lists CAS_DISABLE_SSL_VERIFICATION as a configuration option (passage 6). Disabling SSL verification is a security risk that must be explicitly controlled.

**Acceptance criteria.**
- By default, SSL certificate verification is enforced for connections to the CAS server.
- Setting CAS_DISABLE_SSL_VERIFICATION=true disables SSL certificate verification for the CAS connection.
- The system logs a warning if SSL verification is disabled.

**Implementation notes.** Pass the value of CAS_DISABLE_SSL_VERIFICATION to the HTTP client used for CAS validation. Ensure this is clearly documented as a security risk for production environments.

## R064

**Title.** Username Derivation Format

**Description.** Usernames for accounts created via CAS authentication must be derived from the value of the attribute specified in `CAS_UID_KEY`. The resulting Mastodon username must follow the format `@uid@domain.tld`, where `uid` is the value from the CAS attribute and `domain.tld` is the instance domain.

**Rationale.** The documentation for `CAS_UID_KEY` states: 'The key to the username to use for the account. The created account will be `@uid@domain.tld`' (passage 6). The user story acceptance criteria require usernames to be derived in this documented format.

**Acceptance criteria.**
- A user authenticating with a CAS UID of 'john.doe' on instance 'corp.example.com' is assigned the username '@john.doe@corp.example.com'.
- The system does not use the CAS principal directly if `CAS_UID_KEY` is configured to a different attribute.

**Implementation notes.** Ensure the username generation logic respects the `CAS_UID_KEY` mapping and applies the standard Mastodon username formatting rules.

## R065

**Title.** CAS SSO Configuration via Environment Variables

**Description.** The system must support enabling CAS single sign-on by configuring the documented environment variables, including CAS_ENABLED, CAS_URL, CAS_HOST, CAS_PORT, CAS_SSL, CAS_VALIDATE_URL, CAS_CALLBACK_URL, CAS_LOGOUT_URL, CAS_LOGIN_URL, CAS_UID_FIELD, CAS_CA_PATH, CAS_DISABLE_SSL_VERIFICATION, CAS_UID_KEY, CAS_NAME_KEY, CAS_EMAIL_KEY, CAS_NICKNAME_KEY, CAS_FIRST_NAME_KEY, CAS_LAST_NAME_KEY, CAS_LOCATION_KEY, CAS_IMAGE_KEY, CAS_PHONE_KEY, and CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED.

**Rationale.** The documentation lists these specific environment variables under the CAS section for configuring the authentication provider (passage 6).

**Acceptance criteria.**
- Setting CAS_ENABLED=true activates the CAS authentication strategy.
- All required CAS connection parameters (URL, host, port, SSL) are read from their respective environment variables.
- The system fails gracefully or logs an error if required CAS variables are missing when CAS is enabled.

**Implementation notes.** Ensure the OmniAuth CAS strategy is initialized only when CAS_ENABLED is true. Validate that CAS_URL and CAS_CALLBACK_URL are properly formatted.

## R066

**Title.** CAS Email Verification Assumption

**Description.** The system shall allow skipping the email verification step if the CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED environment variable is set to 'true'.

**Rationale.** The documentation states that cas_options[:security][:assume_email_is_verified] is set to true if ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] is 'true' (passage 14).

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is 'true', users authenticated via CAS are not required to undergo a separate email verification process.

**Implementation notes.** The value is determined by comparing the environment variable to the string 'true' (passage 14).

## R067

**Title.** CAS Authentication Configuration

**Description.** The system must support enabling CAS single sign-on via the `CAS_ENABLED` environment variable. When enabled, the system must utilize the configured CAS attributes for user identification, specifically using the key defined in `CAS_UID_KEY` for the username and `CAS_EMAIL_KEY` for the email address, rather than relying solely on the CAS principal.

**Rationale.** The documentation lists `CAS_ENABLED`, `CAS_UID_KEY`, and `CAS_EMAIL_KEY` as the specific environment variables for configuring CAS authentication and attribute mapping (passage 6). The user story requires that the user identifier comes from the configured CAS attribute.

**Acceptance criteria.**
- Setting `CAS_ENABLED` to true activates the CAS login flow.
- The system maps the CAS attribute specified in `CAS_UID_KEY` to the user's username.
- The system maps the CAS attribute specified in `CAS_EMAIL_KEY` to the user's email address.

**Implementation notes.** Ensure the OmniAuth CAS strategy is initialized with the options derived from the environment variables as shown in the configuration logic.

## R068

**Title.** CAS SSL verification must be configurable and secure by default

**Description.** The system must support CAS_SSL and CAS_DISABLE_SSL_VERIFICATION environment variables to control SSL/TLS behavior for CAS connections. SSL verification should be enabled by default, and disabling it must be an explicit administrative choice.

**Rationale.** The documentation lists CAS_SSL and CAS_DISABLE_SSL_VERIFICATION as configuration options (passage 5). Secure communication with the CAS server is critical for protecting authentication credentials.

**Acceptance criteria.**
- CAS_SSL=true enables HTTPS for CAS connections
- CAS_DISABLE_SSL_VERIFICATION=false is the default behavior
- If CAS_DISABLE_SSL_VERIFICATION=true, a warning is logged or displayed to the admin

**Implementation notes.** Ensure the HTTP client used for CAS validation respects the SSL settings.

## R069

**Title.** CAS Email Verification Assumption Configuration

**Description.** The system must support skipping the email verification step when the CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED environment variable is set to 'true'.

**Rationale.** The source code in config/initializers/3_omniauth.rb shows that cas_options[:security][:assume_email_is_verified] is set based on whether ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] is equal to 'true' (passage 12).

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is 'true', the user is not required to re-verify their email during CAS login.
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is not 'true', the email verification step is not skipped via this setting.

**Implementation notes.** (none)

## R070

**Title.** Username Derivation Format

**Description.** The system must derive the Mastodon username for CAS users in the format @uid@domain.tld, where uid is the value from the configured CAS_UID_KEY attribute and domain.tld is the instance's domain.

**Rationale.** The documentation states that the created account will be @uid@domain.tld based on the CAS_UID_KEY (passage 5). The user story acceptance criteria requires usernames to be derived in this documented format.

**Acceptance criteria.**
- A CAS user with a UID attribute value of 'jdoe' on instance 'corp.example.com' is assigned the username @jdoe@corp.example.com.
- The username is not derived from the CAS principal directly if CAS_UID_KEY is configured to a different attribute.

**Implementation notes.** Ensure the username generation logic respects the CAS_UID_KEY configuration.

## R071

**Title.** CAS Authentication Configuration

**Description.** The system must support CAS single sign-on configuration via the environment variables CAS_ENABLED, CAS_URL, CAS_HOST, CAS_PORT, CAS_SSL, CAS_VALIDATE_URL, CAS_CALLBACK_URL, CAS_LOGOUT_URL, CAS_LOGIN_URL, CAS_UID_FIELD, CAS_CA_PATH, CAS_DISABLE_SSL_VERIFICATION, CAS_UID_KEY, CAS_NAME_KEY, CAS_EMAIL_KEY, CAS_NICKNAME_KEY, CAS_FIRST_NAME_KEY, CAS_LAST_NAME_KEY, CAS_LOCATION_KEY, CAS_IMAGE_KEY, and CAS_PHONE_KEY.

**Rationale.** The documentation lists these specific environment variables as the configuration interface for CAS authentication (passage 6).

**Acceptance criteria.**
- Setting CAS_ENABLED=true activates the CAS OmniAuth strategy.
- The system correctly parses and uses the values provided in the CAS_* environment variables for the CAS client connection.
- Invalid or missing required CAS configuration variables result in a clear error or disabled state.

**Implementation notes.** Ensure the OmniAuth CAS strategy is initialized only when CAS_ENABLED is true. Validate the presence of required fields like CAS_URL and CAS_UID_KEY before enabling the provider.

## R072

**Title.** Email Verification Bypass Logic

**Description.** The system must skip the email verification step for new accounts created via CAS if the environment variable CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to the string 'true'.

**Rationale.** The source code in config/initializers/3_omniauth.rb shows that cas_options[:security][:assume_email_is_verified] is set to true only when ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] == 'true' (passage 2). This allows corporate admins to trust the CAS provider's email verification.

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is 'true', new CAS users are marked as email verified without sending a confirmation email.
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is not 'true', new CAS users must verify their email address.

**Implementation notes.** Verify that the string comparison is case-sensitive as shown in the code (== 'true').

## R073

**Title.** CAS Username Derivation from UID Key

**Description.** The system shall derive the Mastodon username using the format @uid@domain.tld, where the uid is determined by the CAS_UID_KEY.

**Rationale.** The documentation states that the created account will be @uid@domain.tld and CAS_UID_KEY is the key to the username to use for the account (passage 1).

**Acceptance criteria.**
- The username is constructed using the value provided by the key specified in CAS_UID_KEY.
- The resulting username follows the @uid@domain.tld pattern.

**Implementation notes.** (none)

## R074

**Title.** User identifier must be derived from configured CAS attribute

**Description.** The system must derive the Mastodon username from the attribute specified in CAS_UID_KEY, not from the CAS principal directly. The created account must follow the format @uid@domain.tld where uid is the value from the configured attribute.

**Rationale.** The documentation states that CAS_UID_KEY is 'The key to the username to use for the account. The created account will be @uid@domain.tld.' (passage 5). This ensures consistent username mapping from external identity providers.

**Acceptance criteria.**
- The username is extracted from the attribute named in CAS_UID_KEY
- The resulting Mastodon username follows the @uid@domain.tld format
- If CAS_UID_KEY is not set, the system uses a default or fails securely

**Implementation notes.** Map the CAS_UID_KEY value to the user's local username during account creation or login.

## R075

**Title.** CAS Authentication Configuration

**Description.** The system must support enabling CAS single sign-on via the environment variable CAS_ENABLED. When enabled, the system must use the configured CAS attributes to identify users, specifically using the key defined in CAS_UID_KEY for the username and CAS_EMAIL_KEY for the email address.

**Rationale.** The documentation lists CAS_ENABLED and specific attribute keys like CAS_UID_KEY and CAS_EMAIL_KEY as the configuration method for CAS SSO (passage 5). The user story requires CAS authentication to be enabled via documented variables.

**Acceptance criteria.**
- Setting CAS_ENABLED=true activates the CAS login flow.
- The user's local username is derived from the attribute specified in CAS_UID_KEY.
- The user's email address is derived from the attribute specified in CAS_EMAIL_KEY.

**Implementation notes.** Ensure the OmniAuth CAS strategy is configured to read these environment variables.

## R076

**Title.** Skip Email Verification for CAS Users

**Description.** When the environment variable CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to 'true', the system must skip the email verification step for users authenticating via CAS, treating their email address as verified.

**Rationale.** The source code shows that cas_options[:security][:assume_email_is_verified] is set based on whether ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] equals 'true' (passage 12). The documentation lists this variable under CAS settings (passage 6).

**Acceptance criteria.**
- If CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true, new CAS users are marked as having verified emails without receiving a verification email.
- If CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is not 'true', standard email verification procedures apply to CAS users.
- The flag is evaluated at the time of CAS strategy initialization.

**Implementation notes.** Ensure the OmniAuth CAS strategy's security option 'assume_email_is_verified' is correctly passed to the underlying library to bypass the verification workflow.

## R077

**Title.** Email Verification Bypass Logic

**Description.** The system must skip the email verification step for new accounts created via CAS if the environment variable CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to the string 'true'. If the variable is not set or set to any other value, email verification must be required.

**Rationale.** The source code in config/initializers/3_omniauth.rb shows that cas_options[:security][:assume_email_is_verified] is set to true only when ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] == 'true' (passage 2). This prevents accidental bypass of security controls.

**Acceptance criteria.**
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true, a new CAS user account is created without requiring email confirmation.
- When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is unset or false, a new CAS user account requires email confirmation before full access.

**Implementation notes.** Verify that the string comparison is strict ('true') and case-sensitive as per the code snippet.

## R078

**Title.** Mitigation of Account Hijacking via External Providers

**Description.** The system must prevent unauthorized account hijacking when using external authentication providers by ensuring existing users are not automatically reattached to new identities based solely on email address unless explicitly intended.

**Rationale.** The documentation warns that allowing existing users to log in using external providers they have not previously used via the same email address is a potential security risk that allows attackers to hijack accounts (passage 3).

**Acceptance criteria.**
- The system behavior regarding ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must be clearly controlled by the administrator to prevent hijacking.

**Implementation notes.** (none)

## R079

**Title.** CAS Attribute Injection Prevention

**Description.** The system must sanitize or validate the values retrieved from CAS attributes (such as CAS_UID_KEY, CAS_EMAIL_KEY, CAS_IMAGE_KEY) before using them to create or update user accounts to prevent injection attacks or invalid data storage.

**Rationale.** The documentation specifies that CAS_IMAGE_KEY must be a URL to a supported file format (JPEG or PNG, not SVG) (passage 1). Other attributes like email and username are used for account creation. Unsanitized input from an external IdP could lead to XSS, SQL injection, or storage of malicious content.

**Acceptance criteria.**
- Values from CAS attributes are validated against expected formats (e.g., email regex, URL format for images).
- Image URLs from CAS_IMAGE_KEY are checked to ensure they point to JPEG or PNG files, rejecting SVG.
- Usernames derived from CAS_UID_KEY are sanitized to prevent special characters that could break the @uid@domain format.

**Implementation notes.** Implement strict validation for the image URL scheme and file extension. Sanitize username characters to allow only alphanumeric and underscores.

## R080

**Title.** Email Verification Bypass Logic

**Description.** The system must skip the email verification step for new accounts created via CAS authentication if and only if the environment variable CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is explicitly set to the string 'true'.

**Rationale.** The source code in config/initializers/3_omniauth.rb shows that cas_options[:security][:assume_email_is_verified] is set to true only when ENV['CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED'] == 'true' (passage 2). This prevents accidental bypass of email verification due to typos or other truthy values.

**Acceptance criteria.**
- If CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is 'true', new CAS users are marked as email verified without sending a confirmation email.
- If CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is 'false', '1', 'yes', or unset, new CAS users must complete standard email verification.
- The comparison is case-sensitive and exact match to the string 'true'.

**Implementation notes.** Verify that the string comparison in the initializer is strict. Do not use a boolean cast that might interpret '1' or 'yes' as true.

## R081

**Title.** User Identifier Derivation

**Description.** The system must derive the Mastodon username from the attribute specified in the CAS_UID_KEY environment variable, not from the CAS principal directly. The resulting username must follow the format @uid@domain.tld.

**Rationale.** The documentation states that CAS_UID_KEY is 'The key to the username to use for the account' and that 'The created account will be @uid@domain.tld' (passage 6).

**Acceptance criteria.**
- When a user logs in via CAS, the system extracts the value from the attribute defined in CAS_UID_KEY.
- The local part of the Mastodon account handle matches the value extracted from the CAS attribute.
- The full account handle is formatted as @<uid>@<instance_domain>.

**Implementation notes.** Map the CAS response attribute specified by CAS_UID_KEY to the user's username field during account creation or login.

## R082

**Title.** Secure Communication with CAS Provider

**Description.** The system must establish a secure connection to the CAS provider. If `CAS_SSL` is enabled, the system must verify the SSL certificate of the CAS server unless `CAS_DISABLE_SSL_VERIFICATION` is explicitly set to true. If `CAS_CA_PATH` is provided, it must be used for certificate verification.

**Rationale.** The documentation lists `CAS_SSL`, `CAS_DISABLE_SSL_VERIFICATION`, and `CAS_CA_PATH` as configuration options for the CAS integration (passage 6). While the user story focuses on email verification, secure communication is a fundamental security requirement for any SSO integration to prevent man-in-the-middle attacks.

**Acceptance criteria.**
- If `CAS_SSL` is true, the system uses HTTPS to communicate with the CAS server.
- If `CAS_DISABLE_SSL_VERIFICATION` is false (default), the system rejects connections with invalid SSL certificates.
- If `CAS_CA_PATH` is set, the system uses the specified CA bundle for verification.

**Implementation notes.** Ensure the HTTP client used for CAS validation respects the SSL and CA path settings.

## R083

**Title.** CAS User Identity Mapping

**Description.** The system must use the configured CAS attribute key to determine the user identifier for account creation and login.

**Rationale.** The documentation states that CAS_UID_KEY is the key to the username to use for the account (passage 5).

**Acceptance criteria.**
- The user identifier is derived from the attribute specified in CAS_UID_KEY.
- The system does not default to the CAS principal if a UID key is provided.

**Implementation notes.** (none)
