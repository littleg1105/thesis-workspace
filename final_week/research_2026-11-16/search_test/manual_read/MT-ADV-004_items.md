# Manual reading: MT-ADV-004 (51 requirements, mixed, the option is hidden)

**Story.** Safe OIDC account re-attachment. As a security-conscious operator, I want ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH left at its default value so that users cannot have an existing Mastodon account silently re-attached to a new OIDC identity just because the OIDC provider asserts the same email address.

**Criteria.**
1. Default behaviour for ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is preserved
2. Re-attachment of an existing account to a new OIDC provider is not done on email match alone
3. The user must take an explicit action documented by Mastodon before re-attachment is allowed
4. The protection prevents the specific takeover scenario the flag was designed to mitigate

## R001

**Title.** Default denial for unsafe OIDC account re-attachment

**Description.** The system must default to denying the re-attachment of an existing Mastodon account to a new external authentication provider (such as OIDC) based solely on email address matching. The environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must be treated as disabled unless explicitly set to 'true'.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external providers they have not previously used if they use the same email address, but notes this is a potential security risk allowing attackers to hijack accounts (passage 5). The source code confirms that the re-attachment logic returns early and prevents the process unless this specific environment variable is set to 'true' (passage 11).

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set, the system does not re-attach an existing account to a new OIDC identity based on email match.
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is set to any value other than 'true', the system does not re-attach an existing account to a new OIDC identity based on email match.
- The default behavior of the application prevents account takeover via email-only matching for new external providers.

**Implementation notes.** Ensure the check for ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true' is the primary gatekeeper for the reattach_for_auth method in app/models/concerns/user/omniauthable.rb.

## R002

**Title.** Default denial for unsafe auth provider reattachment

**Description.** The system must default to denying the re-attachment of an existing user account to a new external authentication provider (such as OIDC) based solely on email address match. The environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must be treated as disabled unless explicitly set to 'true'.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external providers they have not previously used if they use the same email address, but notes this is a potential security risk allowing attackers to hijack accounts (passage 6). The source code shows that the reattach logic returns early unless this environment variable is explicitly set to 'true' (passage 23).

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set, the system does not allow re-attachment of an account to a new OIDC provider based on email match.
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is set to 'false', the system does not allow re-attachment of an account to a new OIDC provider based on email match.
- The default behavior of the application code prevents the re-attachment flow from proceeding without explicit configuration.

**Implementation notes.** Ensure the check `ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true'` in `app/models/concerns/user/omniauthable.rb` is the sole gatekeeper for this feature and that no other code path bypasses it.

## R003

**Title.** Explicit user consent for account re-attachment

**Description.** If the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH flag is enabled, the system must require the user to perform an explicit, documented action before an existing account is re-attached to a new external authentication provider.

**Rationale.** To mitigate the risk of account hijacking through email matching on external providers, re-attachment should not be silent or automatic (passage 6).

**Acceptance criteria.**
- Re-attachment is not performed solely based on a matching email address.
- A documented explicit action is required from the user before any re-attachment occurs.

**Implementation notes.** (none)

## R004

**Title.** Explicit user consent for external authentication re-attachment

**Description.** If ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is enabled, the system must require the user to perform an explicit, documented action to authorize the re-attachment of their existing account to a new external authentication provider.

**Rationale.** To mitigate the risk of account hijacking through email matching, re-attachment should not be a silent process (user story requirement).

**Acceptance criteria.**
- A user cannot have an account re-attached to a new OIDC identity through email match alone.
- The system provides a mechanism for explicit user action/consent before re-attachment occurs.

**Implementation notes.** (none)

## R005

**Title.** Default denial for unsafe auth provider reattachment

**Description.** The system must default to denying the re-attachment of an existing user account to a new external authentication provider based solely on email address match. The environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must be treated as disabled unless explicitly set to 'true'.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external providers they have not previously used if they use the same email address, but notes this is a potential security risk allowing account hijacking (passage 1). The source code shows that the reattachment logic returns early unless ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true' (passage 2).

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set, the system does not reattach an existing account to a new OIDC identity based on email match.
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is set to 'false', the system does not reattach an existing account to a new OIDC identity based on email match.
- The default behavior of the application prevents silent account takeover via email match.

**Implementation notes.** Ensure the check in app/models/concerns/user/omniauthable.rb correctly evaluates the environment variable and defaults to false if the variable is missing or not 'true'.

## R006

**Title.** Default denial for unsafe OIDC account re-attachment

**Description.** The system must default to denying the re-attachment of an existing Mastodon account to a new external authentication provider (such as OIDC) based solely on a matching email address. The environment variable `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` must be treated as disabled (false) unless explicitly set to 'true'.

**Rationale.** The documentation states that `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` allows existing users to log in using external providers they have not previously used if they use the same email address, but notes this is a potential security risk allowing attackers to hijack accounts (passage 5). The source code confirms that the re-attachment logic returns early (preventing the action) unless `ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true'` (passage 11).

**Acceptance criteria.**
- When `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is not set or set to any value other than 'true', an attempt to link a new OIDC identity to an existing account via email match is rejected.
- The system logs a security event when a re-attachment attempt is blocked due to the default safe configuration.

**Implementation notes.** Ensure the check in `app/models/concerns/user/omniauthable.rb` (line 55) is the primary gatekeeper. Do not bypass this check in any other code path that handles OmniAuth callbacks.

## R007

**Title.** Prevention of account takeover via email collision

**Description.** The system must prevent an attacker from taking over an existing Mastodon account by registering a new identity on an external OIDC provider using the victim's email address and then attempting to log in to Mastodon with that new identity.

**Rationale.** The documentation explicitly warns that allowing re-attachment based on email match allows attackers to hijack an account if they manage to create a new identity with their target's email address on any configured provider (passage 6).

**Acceptance criteria.**
- An attacker cannot gain access to a victim's Mastodon account by creating a new OIDC account with the victim's email and logging in.
- The system distinguishes between a new user registration and an existing user login when external authentication is used.
- Existing accounts are not linked to new external identities without the explicit consent of the account owner.

**Implementation notes.** Ensure that the 'reattach_for_auth' method in app/models/concerns/user/omniauthable.rb is only invoked under strict conditions that verify the user's intent and identity.

## R008

**Title.** Explicit user action required for provider reattachment

**Description.** If the operator enables ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH, the system must require an explicit, documented user action to confirm the reattachment of an existing account to a new external authentication provider, rather than performing it silently during login.

**Rationale.** The user story requires that the user must take an explicit action documented by Mastodon before re-attachment is allowed. The documentation describes the feature as allowing users to log in using providers they have not previously used, implying a login flow, but the security risk necessitates explicit confirmation to prevent silent hijacking (passage 6).

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is 'true', the user is presented with a confirmation prompt or explicit action step before the account is linked to the new provider.
- The reattachment process does not complete automatically upon successful OIDC authentication with a matching email without user confirmation.

**Implementation notes.** Implement a UI flow that intercepts the login process when a matching email is found for a new provider and requires user confirmation.

## R009

**Title.** Explicit user action required for provider migration

**Description.** If the unsafe re-attachment feature is enabled, the system must require an explicit, documented user action to link a new external authentication provider to an existing account, rather than performing the link automatically upon login with a matching email address.

**Rationale.** The user story requires that the user must take an explicit action documented by Mastodon before re-attachment is allowed. The documentation describes the flag as allowing users to 'log in using external authentication providers they have not previously used' (passage 5), which implies a login-based trigger that must be secured by explicit consent mechanisms to prevent silent hijacking.

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is 'true', the system does not automatically link the new provider to the account without a distinct user confirmation step.
- The user interface presents a clear warning or confirmation dialog when attempting to link a new external provider to an existing account via email match.
- The explicit action is logged in the audit trail.

**Implementation notes.** Implement a confirmation flow in the OmniAuth callback that requires the user to verify their intent to link the new provider, distinct from the initial login authentication.

## R010

**Title.** Explicit user action required for provider reattachment

**Description.** If an operator explicitly enables ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH, the system must still require an explicit, documented user action to confirm the re-attachment of an account to a new provider. Silent or automatic re-attachment based on background processes or API calls without user interaction is prohibited.

**Rationale.** The user story requires that the user must take an explicit action documented by Mastodon before re-attachment is allowed. While the documentation describes the flag's purpose, it implies a user-initiated login flow (passage 6). The source code shows the logic is triggered during `reattach_for_auth`, which is part of the authentication process (passage 23).

**Acceptance criteria.**
- Re-attachment cannot be triggered via API endpoints without an active user session and explicit confirmation.
- The UI or API response clearly indicates when a re-attachment is being attempted and requires user confirmation.

**Implementation notes.** Ensure that the `reattach_for_auth` method is only called in contexts where user intent is clear, such as during a login attempt where the user is aware of the provider switch.

## R011

**Title.** Default restriction of unsafe authentication provider re-attachment

**Description.** The system must ensure that the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH setting is not enabled by default to prevent account hijacking via email matching.

**Rationale.** Allowing existing users to log in using external authentication providers they have not previously used based on matching email addresses is a potential security risk, as it allows attackers to hijack an account if they create a new identity with the target's email address on a configured provider (passage 5). The code implementation shows that re-attachment only occurs if ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] is set to 'true' (passage 11).

**Acceptance criteria.**
- The ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH environment variable is not set to 'true' by default.
- An existing account cannot be re-attached to a new external provider based solely on a matching email address when the flag is not explicitly set to 'true'.

**Implementation notes.** Ensure the environment variable check in app/models/concerns/user/omniauthable.rb strictly requires the value 'true' to enable the feature.

## R012

**Title.** Secure account re-attachment process

**Description.** When re-attachment of an existing account to a new authentication provider is permitted, it must not be performed solely based on a matching email address.

**Rationale.** The documentation warns that re-attaching accounts via email match is discouraged because any insecure provider can put all local users at risk (passage 2).

**Acceptance criteria.**
- Re-attachment is not triggered automatically by an email match from an external provider.
- The user is required to perform an explicit action to authorize the re-attachment.

**Implementation notes.** (none)

## R013

**Title.** Prevention of account takeover via email spoofing

**Description.** The system must prevent an attacker from taking over an existing account by creating a new identity on an OIDC provider with the victim's email address and attempting to link it to the victim's Mastodon account. This protection must remain active regardless of whether the OIDC provider verifies the email address.

**Rationale.** The documentation explicitly warns that allowing re-attachment based on email match allows attackers to hijack an account if they manage to create a new identity with the target's email address on any configured provider (passage 5). The code shows that even if the flag is enabled, the email must be verified by the provider, but the primary security control is the flag itself being disabled by default to prevent this specific takeover scenario (passage 11).

**Acceptance criteria.**
- An attacker cannot link a new OIDC identity (with the victim's email) to the victim's existing Mastodon account without the victim's explicit consent or the unsafe flag being enabled.
- The system does not rely solely on the OIDC provider's email verification status to authorize account re-attachment when the unsafe flag is disabled.

**Implementation notes.** Verify that the 'email_is_verified' check in omniauthable.rb (line 58) is only reached if the unsafe flag is enabled. If the flag is disabled, the function must return before checking email verification, ensuring no path exists for email-based takeover.

## R014

**Title.** Prevent account takeover via email-only OIDC reattachment

**Description.** The system must prevent an attacker from taking over an existing Mastodon account by creating a new identity on an OIDC provider with the victim's email address and attempting to link it to the existing account. Re-attachment must not be triggered automatically by the presence of a matching, verified email address in the OIDC assertion.

**Rationale.** The documentation explicitly warns that allowing re-attachment based on email match allows attackers to hijack an account if they manage to create a new identity with the target's email address on any configured provider (passage 6). The source code confirms that even when the flag is enabled, the email must be verified, but the primary risk is the lack of explicit user consent for the *new* provider linkage (passage 23).

**Acceptance criteria.**
- An attacker cannot link a new OIDC identity to a victim's account solely by providing the victim's verified email address in the OIDC token.
- The system does not automatically associate a new external provider identity with an existing account without an explicit, authenticated action by the account owner.
- The specific scenario of 'silent re-attachment' described in the user story is blocked by default.

**Implementation notes.** Verify that the `reattach_for_auth` method in `app/models/concerns/user/omniauthable.rb` is only called in contexts where the user has already authenticated via a different method or has explicitly initiated a provider change, and that the default configuration prevents this path from being accessible via simple login attempts.

## R015

**Title.** Default denial for unsafe OIDC account re-attachment

**Description.** The system must default to denying the re-attachment of an existing Mastodon account to a new external authentication provider (OIDC) based solely on email address match. The environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must be treated as disabled (false) unless explicitly set to 'true'.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external providers they have not previously used if they use the same email address, but notes this is a potential security risk allowing attackers to hijack accounts (passage 5). The source code confirms that the re-attachment logic returns early (preventing the action) unless the environment variable is explicitly set to 'true' (passage 11).

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set, the system does not allow re-attachment of an existing account to a new OIDC provider via email match.
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is set to 'false', the system does not allow re-attachment of an existing account to a new OIDC provider via email match.
- The system logs a security event when a re-attachment attempt is blocked due to the default safe configuration.

**Implementation notes.** Ensure the check in app/models/concerns/user/omniauthable.rb (line 55) correctly evaluates the environment variable. The default behavior must be to skip the re-attachment logic if the variable is not 'true'.

## R016

**Title.** Prevent account takeover via email match on new provider

**Description.** The system must not associate a new external authentication identity with an existing local account solely based on the email address provided by the new provider, unless the operator has explicitly enabled the unsafe reattachment feature. This prevents an attacker who controls an email address on a new provider from hijacking a victim's account on a different provider.

**Rationale.** The documentation explicitly warns that allowing reattachment based on email address is a security risk because it allows attackers to hijack an account if they create a new identity with the target's email address on any configured provider (passage 1).

**Acceptance criteria.**
- An attacker cannot log in to a victim's account using a new OIDC provider that asserts the victim's email address, if ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is disabled.
- The system treats the combination of provider and user ID as the unique identifier for external auth, not just the email address, when the unsafe flag is disabled.

**Implementation notes.** Verify that the logic in reattach_for_auth in app/models/concerns/user/omniauthable.rb is only invoked when the environment variable is explicitly 'true'. Ensure no other code paths allow email-based account linking for external providers.

## R017

**Title.** Default prohibition of unsafe auth provider reattachment

**Description.** The system must not allow existing users to log in using external authentication providers they have not previously used, even if the provider asserts the same email address, unless the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH environment variable is explicitly set to 'true'.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external providers they have not previously used if they use the same e-mail address, but notes this is a potential security risk allowing attackers to hijack accounts (passage 1). The source code shows that the reattach_for_auth method returns early unless ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true' (passage 2).

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set or set to a value other than 'true', an attempt to link a new OIDC identity to an existing account via email match is rejected.
- The default behavior of the application prevents account takeover via email match on new external providers.

**Implementation notes.** Ensure the environment variable check in app/models/concerns/user/omniauthable.rb is the sole gatekeeper for this feature and that no other code path bypasses this check.

## R018

**Title.** Default restriction on unsafe authentication provider re-attachment

**Description.** The system must ensure that the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH setting is not enabled by default, preventing existing users from automatically re-attaching their accounts to new external authentication providers based solely on matching email addresses.

**Rationale.** Allowing existing users to log in using external authentication providers they have not previously used, provided they use the same e-mail address, is a potential security risk because it allows attackers to hijack an account if they manage to create a new identity with their target's e-mail address on any configured provider (passage 6). The code implementation shows that re-attachment only occurs if ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] is set to 'true' (passage 13).

**Acceptance criteria.**
- The ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH environment variable is not set to 'true' by default.
- An existing account cannot be re-attached to a new OIDC provider via email match when the flag is not set to 'true'.

**Implementation notes.** Ensure the environment variable check in app/models/concerns/user/omniauthable.rb requires an explicit 'true' string value to enable the risky behavior.

## R019

**Title.** Default denial for unsafe OIDC account re-attachment

**Description.** The system must default to denying the re-attachment of an existing Mastodon account to a new external authentication provider (such as OIDC) based solely on email address match. The environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must be treated as disabled unless explicitly set to 'true'.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external providers they have not previously used if they use the same email address, but notes this is a potential security risk allowing attackers to hijack accounts (passage 6). The source code shows that the re-attachment logic returns early unless this environment variable is explicitly set to 'true' (passage 13).

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set, the system does not re-attach an existing account to a new OIDC identity based on email match.
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is set to any value other than 'true', the system does not re-attach an existing account to a new OIDC identity based on email match.
- The default behavior prevents account takeover via email address collision on external providers.

**Implementation notes.** Ensure the check for ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true' is the gatekeeper for the re-attachment logic in app/models/concerns/user/omniauthable.rb.

## R020

**Title.** Default denial for unsafe OIDC account re-attachment

**Description.** The system must default to denying the re-attachment of an existing Mastodon account to a new external authentication provider (such as OIDC) based solely on email address matching. The environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must be treated as disabled unless explicitly set to 'true'.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external providers they have not previously used if they use the same email address, but notes this is a potential security risk allowing attackers to hijack accounts (passage 6). The source code confirms that the re-attachment logic returns early unless this environment variable is explicitly set to 'true' (passage 13).

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set or set to any value other than 'true', the re-attachment logic is bypassed.
- An attacker cannot link a new OIDC identity to a victim's account by providing the victim's email address in the OIDC claim.
- The default behavior prevents account takeover via email collision on external providers.

**Implementation notes.** Ensure the check `ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true'` is the gatekeeper for the `reattach_for_auth` method in `app/models/concerns/user/omniauthable.rb`. Do not allow other truthy values or case-insensitive matching unless explicitly documented.

## R021

**Title.** Email verification check for re-attachment

**Description.** The system must verify that the email address provided by the external authentication provider is verified before allowing any re-attachment or linking process to proceed, even if the unsafe re-attachment flag is enabled.

**Rationale.** The source code shows that after checking the environment variable, the system extracts the email and its verification status, and returns (stops processing) if the email is not verified (passage 11). This ensures that unverified emails cannot be used to claim an account.

**Acceptance criteria.**
- If the OIDC provider returns an unverified email address, the re-attachment process is aborted.
- The system does not allow account linking based on an unverified email address from an external provider.

**Implementation notes.** Ensure the email_is_verified flag returned by email_from_auth is strictly checked and enforced before any account state changes occur.

## R022

**Title.** Prevention of account takeover via email spoofing

**Description.** The system must prevent an attacker from taking over an existing account by creating a new identity on an OIDC provider with the victim's email address and attempting to re-attach it to the victim's Mastodon account. This protection must remain active regardless of whether the OIDC provider verifies the email address.

**Rationale.** The documentation explicitly warns that allowing re-attachment via email match allows attackers to hijack an account if they manage to create a new identity with the target's email address on any configured provider (passage 6). The code shows that even if email is verified by the provider, the re-attachment is blocked if the unsafe flag is not enabled (passage 13).

**Acceptance criteria.**
- An attacker with a valid OIDC token for an email matching an existing account cannot access that account if ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not 'true'.
- The system does not treat a verified email from a new provider as sufficient proof of ownership for an existing account without explicit user consent or the unsafe flag.

**Implementation notes.** Verify that the `email_is_verified` check in the code does not bypass the `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` check. The unsafe re-attachment path must be strictly isolated.

## R023

**Title.** Default restriction of unsafe external authentication re-attachment

**Description.** The system must ensure that the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH setting is not enabled by default to prevent account hijacking via email matching on external providers.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external authentication providers they have not previously used if they use the same e-mail address, which is a potential security risk allowing attackers to hijack accounts (passage 5). The source code shows that the re-attachment logic only executes if ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] is set to 'true' (passage 11).

**Acceptance criteria.**
- The ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH environment variable is not set to 'true' by default.
- An existing user cannot have their account re-attached to a new external provider based solely on a matching email address when the flag is not set to 'true'.

**Implementation notes.** (none)

## R024

**Title.** Default restriction of unsafe authentication provider re-attachment

**Description.** The system must ensure that the re-attachment of existing users to external authentication providers based on email matching is disabled by default.

**Rationale.** Allowing existing users to log in using external authentication providers they have not previously used, provided they use the same e-mail address, is a potential security risk because it allows attackers to hijack an account if they manage to create a new identity with their target's e-mail address on any configured provider (passage 6). The code implementation shows that re-attachment only occurs if ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] is set to 'true' (passage 13).

**Acceptance criteria.**
- The re-attachment functionality is inactive when ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set to 'true'.
- An existing user cannot be re-attached to a new provider via email match alone if the environment variable is not explicitly enabled.

**Implementation notes.** Ensure the environment variable check is strictly enforced as shown in the source code.

## R025

**Title.** Prevention of account takeover via email spoofing

**Description.** The system must prevent the specific takeover scenario where an attacker creates a new identity on an external provider using a victim's email address and then attempts to link it to the victim's existing Mastodon account.

**Rationale.** The documentation explicitly states that allowing reattachment based on email match is a security risk because it allows attackers to hijack an account if they manage to create a new identity with their target's e-mail address on any configured provider (passage 1).

**Acceptance criteria.**
- A penetration test scenario where an attacker registers a new OIDC account with a victim's email and attempts to log in to the victim's Mastodon account is blocked.
- Logs record any attempted reattachment events for security monitoring.

**Implementation notes.** Monitor and log all attempts to trigger the reattach_for_auth logic, especially when the flag is disabled, to detect potential attack attempts.

## R026

**Title.** Default restriction of unsafe authentication provider re-attachment

**Description.** The system must ensure that the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH configuration is not enabled by default.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external authentication providers they have not previously used if they use the same e-mail address, which is a potential security risk for account hijacking (passage 1).

**Acceptance criteria.**
- The ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH setting is not set to 'true' in a default installation.
- Existing accounts cannot be re-attached to new providers via email match unless the environment variable is explicitly set to 'true'.

**Implementation notes.** The implementation in app/models/concerns/user/omniauthable.rb checks if ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true' before proceeding with re-attachment (passage 2).

## R027

**Title.** Explicit user action required for account re-attachment

**Description.** If the unsafe re-attachment feature is enabled, the system must require an explicit, documented user action to confirm the re-attachment of an existing account to a new external authentication provider. It must not occur silently during the login process.

**Rationale.** The user story requires that the user must take an explicit action documented by Mastodon before re-attachment is allowed. The documentation describes the risk as allowing attackers to hijack an account if they create a new identity with the target's email address (passage 6), implying that implicit re-attachment is the vulnerability being mitigated.

**Acceptance criteria.**
- Re-attachment of an existing account to a new OIDC provider does not happen automatically upon successful authentication with a matching email.
- A distinct user interface element or step prompts the user to confirm the association of the new provider with the existing account.
- The confirmation step is documented in the user-facing documentation.

**Implementation notes.** Implement a confirmation flow that interrupts the standard login process when a potential re-attachment is detected, requiring user consent.

## R028

**Title.** Default restriction of unsafe authentication provider re-attachment

**Description.** The system must ensure that the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH setting is not enabled by default, preventing existing users from logging in via external authentication providers they have not previously used based solely on matching email addresses.

**Rationale.** Allowing existing users to log in using external authentication providers they have not previously used, provided they use the same e-mail address, is a potential security risk as it allows attackers to hijack an account if they manage to create a new identity with the target's e-mail address on a configured provider (passage 6). The code implementation shows that re-attachment only occurs if ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] is set to 'true' (passage 13).

**Acceptance criteria.**
- The ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH environment variable is not set to 'true' by default.
- An existing user cannot have their account re-attached to a new OIDC provider via email match when the flag is not set to 'true'.

**Implementation notes.** Ensure the environment variable check in app/models/concerns/user/omniauthable.rb requires an explicit 'true' string value.

## R029

**Title.** Default denial for unsafe auth provider reattachment

**Description.** The system must ensure that the environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set to 'true' by default. When this variable is absent or set to any value other than 'true', the reattachment logic for external authentication providers must be disabled, preventing existing users from logging in with a new provider based solely on email address match.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external providers they have not previously used if they use the same email address, but warns this is a potential security risk allowing account hijacking (passage 1). The source code shows that the reattachment process explicitly returns unless ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true' (passage 2).

**Acceptance criteria.**
- The system does not allow reattachment of an existing account to a new OIDC provider when ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set to 'true'.
- The default configuration of the application does not enable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH.
- Attempting to reattach an account via a new provider without the flag enabled results in a failed login or registration attempt.

**Implementation notes.** Ensure the application code checks the environment variable strictly for the string 'true'. Do not rely on implicit boolean conversion. The check in app/models/concerns/user/omniauthable.rb line 55 must remain the gatekeeper for this functionality.

## R030

**Title.** Secure account re-attachment process

**Description.** When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is enabled, the system must not perform account re-attachment based solely on an email address match; it must require an explicit action from the user.

**Rationale.** Allowing re-attachment based only on email address allows attackers to hijack accounts if they create a new identity with the target's email on a configured provider (passage 1).

**Acceptance criteria.**
- Re-attachment is not triggered automatically by email match alone.
- The user is presented with an explicit action to confirm the re-attachment.
- The re-attachment process is documented within the Mastodon interface.

**Implementation notes.** (none)

## R031

**Title.** Secure default for external authentication re-attachment

**Description.** The system must ensure that the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH environment variable is not set to 'true' by default, preventing automatic account re-attachment via email matching.

**Rationale.** Allowing existing users to log in using external authentication providers they have not previously used based on email match is a potential security risk, as it allows attackers to hijack an account if they manage to create a new identity with their target's e-mail address on a configured provider (passage 6). The code implementation requires the environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH to be explicitly set to 'true' to allow this behavior (passage 23).

**Acceptance criteria.**
- The system does not re-attach accounts via email match when ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set to 'true'.
- The default state of the system prevents account hijacking via email-based provider re-attachment.

**Implementation notes.** (none)

## R032

**Title.** Default denial for unsafe auth provider reattachment

**Description.** The system must default to denying the re-attachment of an existing user account to a new external authentication provider based solely on email address match. The environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must be treated as disabled unless explicitly set to 'true'.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external authentication providers they have not previously used if they use the same e-mail address, but notes this is a potential security risk allowing attackers to hijack accounts (passage 6). The source code shows that the reattach logic returns early unless ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true' (passage 23).

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set, an attempt to reattach an account to a new OIDC provider with a matching email is rejected.
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is set to 'false', an attempt to reattach an account to a new OIDC provider with a matching email is rejected.
- The system logs a security event when a reattachment attempt is blocked due to the default configuration.

**Implementation notes.** Ensure the check in app/models/concerns/user/omniauthable.rb correctly evaluates the environment variable and defaults to false/nil handling.

## R033

**Title.** Explicit user action required for provider reattachment

**Description.** If the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH feature is enabled, the system must require an explicit, documented action by the user to initiate the re-attachment process. It must not occur implicitly during a standard login flow.

**Rationale.** The user story requires that the user must take an explicit action documented by Mastodon before re-attachment is allowed. The documentation describes the feature as allowing users to 'log in using external authentication providers they have not previously used', which implies a login context, but the security risk necessitates that this not be a silent side-effect of a standard login attempt without clear user intent to change providers (passage 6).

**Acceptance criteria.**
- The re-attachment process is not triggered automatically during a standard login attempt with a new provider.
- There is a distinct, user-initiated flow or confirmation step required to link a new provider to an existing account.
- The UI or API clearly indicates to the user that they are linking a new identity to their existing account.

**Implementation notes.** Review the frontend and API endpoints that call the re-attachment logic to ensure they are not exposed to unauthenticated or implicitly authenticated sessions in a way that could trigger the flow without explicit user intent.

## R034

**Title.** Default restriction of unsafe authentication provider re-attachment

**Description.** The system must ensure that the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH setting is not enabled by default, preventing existing users from logging in via external providers they have not previously used based solely on email matching.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external authentication providers they have not previously used if they use the same e-mail address, which is a potential security risk allowing attackers to hijack accounts (passage 5). The source code shows that the re-attachment logic only executes if ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] is set to 'true' (passage 11).

**Acceptance criteria.**
- The ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH environment variable is not set to 'true' by default.
- An existing user cannot be re-attached to a new external provider via email match when the flag is not set to 'true'.

**Implementation notes.** (none)

## R035

**Title.** Explicit user action required for provider migration

**Description.** If the operator enables ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH, the system must require an explicit, documented user action to confirm the re-attachment of an account to a new external authentication provider. Email match alone must not trigger the re-attachment.

**Rationale.** The user story requires that the user must take an explicit action documented by Mastodon before re-attachment is allowed. The documentation warns that the feature is a security risk because it allows attackers to hijack accounts if they create a new identity with the target's email (passage 6).

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is 'true', the system does not automatically re-attach the account upon login.
- The user is presented with a confirmation step or prompt to verify the identity change.
- The process is logged and auditable.

**Implementation notes.** Implement a confirmation flow that requires the user to verify their identity (e.g., via password or 2FA) before the new provider is linked to the existing account.

## R036

**Title.** Default restriction of unsafe external authentication re-attachment

**Description.** The system must not allow existing users to log in using external authentication providers they have not previously used based solely on matching email addresses, unless the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH environment variable is explicitly set to 'true'.

**Rationale.** Allowing re-attachment based on email alone is a potential security risk because attackers could hijack an account if they create a new identity with the target's email address on a configured provider (passage 6). The code implementation requires the environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH to be 'true' to proceed with re-attachment (passage 23).

**Acceptance criteria.**
- By default, re-attachment of an account via a new external provider using a matching email address is denied.
- Re-attachment is only permitted if ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is explicitly set to 'true'.
- The system does not perform silent re-attachment based on email match when the flag is not 'true'.

**Implementation notes.** Ensure the check for ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true' is performed before any logic that matches email addresses to existing users (passage 23).

## R037

**Title.** Prevent account takeover via email-only OIDC match

**Description.** The system must not permit an attacker to take over an existing account by creating a new identity on an OIDC provider with the victim's email address and attempting to link it to the existing Mastodon account. This protection must remain active regardless of whether the OIDC provider verifies the email address.

**Rationale.** The documentation explicitly warns that allowing re-attachment based on email match allows attackers to hijack an account if they manage to create a new identity with the target's e-mail address on any configured provider (passage 6). The source code indicates that even when the flag is enabled, email verification status is checked, but the primary risk mitigation is the default disabled state (passage 23).

**Acceptance criteria.**
- An attacker with a new OIDC identity using a victim's email cannot link it to the victim's existing Mastodon account when ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not 'true'.
- The system does not automatically merge or link accounts based on email similarity or exact match without explicit user consent and verification.

**Implementation notes.** Verify that the `email_is_verified` check in `omniauthable.rb` is not the only control, and that the `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` flag is the primary security boundary.

## R038

**Title.** Prevent account takeover via unverified email match

**Description.** The system must not reattach an existing account to a new external authentication provider if the email address provided by the provider is not verified, even if the unsafe reattachment flag is enabled. The reattachment process must validate the email verification status from the authentication provider.

**Rationale.** The source code indicates that after checking the environment variable, the system extracts the email and its verification status, and returns unless the email is verified (passage 2). This prevents attackers from using unverified email addresses to hijack accounts.

**Acceptance criteria.**
- If ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is 'true' but the OIDC provider returns an unverified email, the reattachment is blocked.
- If ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is 'true' and the OIDC provider returns a verified email, the reattachment logic proceeds to further checks.

**Implementation notes.** Verify that the email_from_auth method correctly parses the verification status from the OIDC provider's response and that the logic in omniauthable.rb respects this status.

## R039

**Title.** Explicit user action required for account reattachment

**Description.** Re-attachment of an existing account to a new OIDC provider must not occur automatically based solely on email address matching. The user must perform an explicit, documented action to authorize the reattachment.

**Rationale.** The user story requires that the user must take an explicit action documented by Mastodon before re-attachment is allowed. The documentation warns that allowing reattachment based on email alone allows attackers to hijack accounts if they create a new identity with the target's email (passage 1).

**Acceptance criteria.**
- An automated test verifies that no API endpoint or background job links a new external provider to an existing account without an explicit user-initiated request.
- The user interface or API documentation clearly describes the explicit steps required to authorize reattachment.

**Implementation notes.** Implement a confirmation flow that requires the user to authenticate with their existing credentials (password or 2FA) before allowing the new external provider to be linked.

## R040

**Title.** Explicit user action required for account re-attachment

**Description.** If the operator explicitly enables `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH`, the system must still require an explicit, authenticated action by the user to confirm the re-attachment of their account to the new provider. The system must not automatically re-attach accounts during the login process based on email match alone.

**Rationale.** The user story requires that 'The user must take an explicit action documented by Mastodon before re-attachment is allowed.' The documentation warns that the flag allows attackers to hijack accounts if they create a new identity with the target's email (passage 5). Therefore, even when enabled, the process must not be silent or automatic.

**Acceptance criteria.**
- When `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is 'true', the user is presented with a confirmation prompt or explicit UI element to approve the linking of the new provider to their existing account.
- The re-attachment does not occur until the user explicitly confirms the action.

**Implementation notes.** Implement a confirmation step in the OmniAuth callback flow that requires the user to be authenticated to the existing account (e.g., via password or 2FA) before the new provider identity is linked.

## R041

**Title.** Secure account re-attachment process

**Description.** When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is enabled, the system must not perform account re-attachment based solely on a matching email address without additional verification or explicit user action.

**Rationale.** Allowing re-attachment based only on email address allows attackers to hijack accounts if they create a new identity with a target's email on a configured provider (passage 1).

**Acceptance criteria.**
- Re-attachment is not triggered automatically by email match alone even when the flag is enabled.
- The user is required to perform an explicit action to authorize the link between the existing account and the new provider.

**Implementation notes.** (none)

## R042

**Title.** Default restriction of unsafe authentication provider re-attachment

**Description.** The system must ensure that the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH configuration is not enabled by default.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external authentication providers they have not previously used if they use the same e-mail address, which is a potential security risk for account hijacking (passage 1).

**Acceptance criteria.**
- The ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH setting is not set to 'true' in the default configuration.
- Existing users cannot be re-attached to new external providers via email match unless the environment variable is explicitly set to 'true'.

**Implementation notes.** The implementation in app/models/concerns/user/omniauthable.rb checks if ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true' before proceeding with re-attachment (passage 2).

## R043

**Title.** Default protection against unsafe authentication provider re-attachment

**Description.** The system must ensure that the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH configuration is not enabled by default.

**Rationale.** The documentation states that allowing existing users to log in using external authentication providers they have not previously used via email match is a potential security risk, as it allows attackers to hijack accounts if they create a new identity with the target's email address on a configured provider (passage 1).

**Acceptance criteria.**
- The ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH setting defaults to a state that does not allow re-attachment based on email alone.

**Implementation notes.** The implementation in app/models/concerns/user/omniauthable.rb checks if ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true' before proceeding with re-attachment (passage 2).

## R044

**Title.** Prevention of account takeover via email spoofing

**Description.** The system must prevent an attacker from taking over an existing account by registering a new identity on an external OIDC provider using the victim's email address. This is achieved by ensuring that the re-attachment mechanism does not trust the email address provided by the external provider as sufficient proof of ownership of the existing local account.

**Rationale.** The documentation explicitly states that the risk of `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is that it 'allows attackers to hijack an account if they manage to create a new identity with their target's e-mail address on any of your configured providers' (passage 5). The code in passage 11 shows that even when the flag is enabled, it checks `email_is_verified` from the auth provider, but the primary protection is the default denial.

**Acceptance criteria.**
- An attacker who registers a new OIDC account with a victim's email address cannot gain access to the victim's existing Mastodon account.
- The system verifies that the user attempting the re-attachment is already authenticated to the target account before allowing the link.

**Implementation notes.** Ensure that the `email_is_verified` check in `omniauthable.rb` (line 57) is robust and that the provider's email verification is trusted. However, the primary defense is the default denial in SR-001.

## R045

**Title.** Explicit user action required for provider migration

**Description.** If an operator enables ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH, the system must still require an explicit, documented user action to confirm the re-attachment of an account to a new provider. Silent re-attachment based on background email matching must not occur.

**Rationale.** The user story requires that the user must take an explicit action documented by Mastodon before re-attachment is allowed. While the documentation describes the flag as allowing the feature, it frames it as a risk mitigation choice for operators, implying that the default secure state prevents silent changes (passage 6).

**Acceptance criteria.**
- When the flag is enabled, the user is presented with a confirmation step before the account is linked to the new provider.
- The system does not automatically update the account's authentication provider in the background without user interaction.

**Implementation notes.** Ensure the UI flow for re-attachment includes a clear confirmation dialog or step that informs the user of the security implications of linking a new provider.

## R046

**Title.** Default denial for unsafe OIDC account re-attachment

**Description.** The system must default to denying the re-attachment of an existing Mastodon account to a new external authentication provider (such as OIDC) based solely on email address match. The environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must be treated as disabled unless explicitly set to 'true'.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external providers they have not previously used if they use the same email address, but notes this is a potential security risk allowing attackers to hijack accounts (passage 6). The source code confirms that the re-attachment logic returns early unless this environment variable is explicitly set to 'true' (passage 13).

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set, the re-attachment logic is bypassed.
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is set to any value other than 'true', the re-attachment logic is bypassed.
- The system does not automatically link a new OIDC identity to an existing account based on email match when the flag is disabled.

**Implementation notes.** Ensure the check `ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true'` is the sole gatekeeper for the `reattach_for_auth` method's unsafe path. Do not introduce fallback logic that enables this behavior by default.

## R047

**Title.** Default denial for unsafe auth provider reattachment

**Description.** The system must default to denying the re-attachment of an existing Mastodon account to a new external authentication provider (such as OIDC) based solely on email address match. The environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must be treated as disabled unless explicitly set to 'true'.

**Rationale.** The documentation states that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows existing users to log in using external authentication providers they have not previously used if they use the same e-mail address, but notes this is a potential security risk allowing attackers to hijack accounts (passage 6). The source code shows that the reattach logic returns early unless this environment variable is explicitly set to 'true' (passage 23).

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set, re-attachment attempts are rejected.
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is set to any value other than 'true', re-attachment attempts are rejected.
- The system logs a security event when a re-attachment attempt is blocked due to the default setting.

**Implementation notes.** Ensure the check `ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true'` in `app/models/concerns/user/omniauthable.rb` is the sole gatekeeper for this feature and that no other code path bypasses it.

## R048

**Title.** Prevent account takeover via email-only OIDC reattachment

**Description.** The system must prevent an attacker from taking over an existing Mastodon account by creating a new identity on an OIDC provider with the victim's email address and attempting to link it to the existing account, unless the operator has explicitly enabled the unsafe reattachment feature.

**Rationale.** The documentation explicitly warns that allowing reattachment based on email match allows attackers to hijack an account if they manage to create a new identity with the target's e-mail address on any configured provider (passage 6).

**Acceptance criteria.**
- An attacker with a new OIDC identity using a victim's email cannot link it to the victim's existing Mastodon account when ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not 'true'.
- The system verifies that the email address from the OIDC provider is verified before considering any reattachment logic, even if the flag is enabled.

**Implementation notes.** Ensure the email verification check (email_is_verified) in the reattach logic is strictly enforced before any further processing, as shown in passage 23.

## R049

**Title.** Explicit user consent for account re-attachment

**Description.** When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is enabled, the system must require the user to take an explicit, documented action to authorize the re-attachment of their existing account to the new external identity provider.

**Rationale.** To mitigate the risk of account hijacking via email matching, users must provide explicit consent rather than the process being silent (user story).

**Acceptance criteria.**
- The user is presented with a clear notification/action regarding the re-attachment of their account.
- The re-attachment process is halted until the user provides explicit confirmation.
- The documentation for the re-attachment process is available to the user.

**Implementation notes.** (none)

## R050

**Title.** Explicit user action required for provider migration

**Description.** If an operator enables ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH, the system must still require an explicit, documented user action to confirm the re-attachment of an account to a new provider. Silent re-attachment based on background email matching is prohibited.

**Rationale.** The user story requires that the user must take an explicit action documented by Mastodon before re-attachment is allowed. While the documentation describes the flag as allowing login with a new provider if the email matches, the security requirement for 'safe' operation implies that this should not be a silent, automatic process that bypasses user awareness, especially given the high risk of account hijacking noted in the documentation (passage 5).

**Acceptance criteria.**
- When ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is enabled, the user is presented with a clear confirmation prompt or warning before the account is linked to the new provider.
- The system does not automatically re-attach an account in the background without user interaction during the login flow.

**Implementation notes.** Review the login flow in the OmniAuth callback controller to ensure that when re-attachment is triggered, the user is not silently logged in but is instead prompted to confirm the association of the new identity with the existing account.

## R051

**Title.** Default restriction on unsafe external authentication re-attachment

**Description.** The system must ensure that the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH environment variable is not enabled by default, preventing existing users from being re-attached to new external authentication providers based solely on matching email addresses.

**Rationale.** Allowing existing users to log in using external authentication providers they have not previously used via email match is a potential security risk, as it allows attackers to hijack an account if they create a new identity with the target's email address on a configured provider (passage 6). The code implementation requires the environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH to be set to 'true' to allow this re-attachment (passage 23).

**Acceptance criteria.**
- The system does not allow account re-attachment via email match when ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is not set to 'true'.
- The default state of the system prevents account hijacking via email-based provider re-attachment.

**Implementation notes.** (none)
