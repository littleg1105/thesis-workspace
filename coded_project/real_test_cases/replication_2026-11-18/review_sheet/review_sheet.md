# Blinded review sheet (replication of 18 November 2026)

Read `README.md` first.


---

# Product: mastodon

- System description: `inputs/mastodon/system_context.yaml`
- Documentation folder: `mastodon/docs` (below `coded_project/real_test_cases/`)
- Source tree: `repos/mastodon` (below `coded_project/real_test_cases/`)


## Item MT-H01

**Story MT-RP-004: Split Manage Federation into granular permissions.** As an instance administrator, I want the Manage Federation permission split into smaller permissions so that moderators can limit servers without suspending them.

Acceptance criteria of the story:

- A moderator can be given the right to limit a remote server only.
- Destroying all known data of a domain needs a separate permission.
- Halting delivery for a domain needs a separate permission.
- Suspending an account needs a separate permission.

Passages for this story: `sources/MT-RP-004.md`

**The requirement:**

**Title.** Role-based access control for moderation UI visibility

**Description.** The moderation UI MUST dynamically hide or disable moderation actions that the current user does not have permission to perform. A moderator with only 'limit' permission MUST NOT see the 'Destroy', 'Halt Delivery', or 'Suspend' buttons in the UI. The UI MUST use the `role_ids` from `app/models/account_filter.rb` to determine which actions are available to the current user. This prevents confusion and reduces the risk of accidental misuse of permissions.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be enforced server-side, but UI visibility should also reflect permissions to improve usability and reduce errors. The documentation mentions that 'limit' is reversible and does not affect federation, while other actions are more severe, so hiding unavailable actions in the UI helps prevent accidental misuse.

**Acceptance criteria.**
- A moderator with only 'limit' permission does not see the 'Destroy' button in the moderation UI
- A moderator with only 'limit' permission does not see the 'Halt Delivery' button in the moderation UI
- A moderator with only 'limit' permission does not see the 'Suspend' button in the moderation UI
- The UI uses `role_ids` from `app/models/account_filter.rb` to determine which actions are available

**Implementation notes.** Update the moderation UI components to check the current user's `role_ids` against the granular permission set. Use `app/models/account_filter.rb` to filter which roles are visible or applicable in the moderation UI. Ensure that the UI does not rely solely on client-side checks; server-side enforcement is still required.



## Item MT-H02

**Story MT-RP-001: Granular permissions for trends administration.** As an instance administrator, I want separate read and write permissions for trends so that I can limit what staff can do with trends.

Acceptance criteria of the story:

- A permission exists for reading trends in the admin area.
- A permission exists for changing trends in the admin area.
- Both permissions are enforced on the /admin/trends pages and actions.
- Role flags and admin permissions give the same result for trends.

Passages for this story: `sources/MT-RP-001.md`

**The requirement:**

**Title.** Consistency between role flags and granular permissions

**Description.** The authorization logic MUST ensure that if a user has a role flag (e.g., :moderator or :admin) that traditionally grants full access, it correctly maps to both 'read' and 'write' permissions for trends. Conversely, if a user has granular permissions assigned directly, they MUST NOT be overridden by a lack of role flags. The permission resolution logic MUST be deterministic and logged for audit purposes.

**Rationale.** OWASP ASVS V4.1.4 — Access control decisions must be consistent. Inconsistencies between role-based and permission-based checks can lead to privilege escalation or denial of service for legitimate admins.

**Acceptance criteria.**
- A user with the :admin role can access both read and write trends endpoints
- A user with only the 'read' granular permission (and no admin role) can read but not write
- A user with only the 'write' granular permission (and no admin role) can write (and implicitly read) but not other admin functions

**Implementation notes.** Use a centralized authorization service (e.g., Pundit or CanCanCan) that resolves permissions from both roles and direct grants. Add unit tests for all combinations of roles and permissions.



## Item MT-H03

**Story MT-RP-002: Webhooks for media attachments.** As an instance administrator, I want webhooks for media attachments so that a scanning tool can check media before a post is published.

Acceptance criteria of the story:

- A webhook event is sent when a media attachment is created.
- The event is sent before the related status is published.
- An external scanning tool can receive the event.
- Status webhooks keep working as before.

Passages for this story: `sources/MT-RP-002.md`

**The requirement:**

**Title.** Webhook delivery reliability and external accessibility

**Description.** The system must ensure that webhook events for media attachments are delivered to configured external endpoints reliably, allowing external scanning tools to receive them.

**Rationale.** The user story states that an external scanning tool can receive the event. The documentation mentions that webhooks enable integrations with external applications, implying the system must support outbound HTTP requests to external services.

**Acceptance criteria.**
- Webhook events are sent via HTTPS to the configured external URL.
- The system handles delivery failures with appropriate retry logic or logging.
- External tools can successfully parse the webhook payload.

**Implementation notes.** Use a robust HTTP client with timeouts and retry mechanisms. Ensure the webhook endpoint is configurable by the instance administrator.



## Item MT-H04

**Story MT-RP-005: Show authentication lockout duration.** As a user, I want the lockout message to say how long I must wait so that I know when I can try again.

Acceptance criteria of the story:

- The message after too many authentication attempts states the wait time.
- The stated time matches the real lockout length.
- The message is shown on the login form.

Passages for this story: `sources/MT-RP-005.md`

**The requirement:**

**Title.** Preventing account enumeration via lockout messages

**Description.** The lockout message displayed on the login form MUST NOT distinguish between a lockout caused by a valid account and a lockout caused by an invalid account. The application MUST use a generic error response that indicates a security delay is in effect, regardless of the account's existence.

**Rationale.** OWASP ASVS V2.1.1 — Authentication responses must not allow an attacker to distinguish between valid and invalid users. Providing a specific 'Account [user] is locked' message allows for user enumeration.

**Acceptance criteria.**
- An attacker attempting to brute-force a known user receives the same lockout message as an attacker attempting to brute-force a non-existent user
- The response time for invalid users is consistent with the response time for locked users

**Implementation notes.** Use a unified error handling path for all authentication failures that result in a lockout state.



## Item MT-H05

**Story MT-RP-003: Audit log entry when report statuses change.** As a moderator, I want changes to the statuses of a report to be recorded in the audit log so that others can see the report was modified.

Acceptance criteria of the story:

- Adding a status to a report creates an audit log entry.
- Removing a status from a report creates an audit log entry.
- Other moderators can see these entries in the audit log.

Passages for this story: `sources/MT-RP-003.md`

**The requirement:**

**Title.** Audit logging for report status changes

**Description.** The system must record an entry in the audit log whenever a status is added to or removed from a report.

**Rationale.** The documentation states that the Moderator role includes the permission 'View Audit Log' and that reports can include attached statuses. Logging these changes ensures accountability and visibility for other moderators.

**Acceptance criteria.**
- An audit log entry is generated when a status is attached to an existing report.
- An audit log entry is generated when a status is detached from an existing report.
- The audit log entry contains sufficient information to identify the change and the report involved.

**Implementation notes.** (none)



## Item MT-H06

**Story MT-RP-004: Split Manage Federation into granular permissions.** As an instance administrator, I want the Manage Federation permission split into smaller permissions so that moderators can limit servers without suspending them.

Acceptance criteria of the story:

- A moderator can be given the right to limit a remote server only.
- Destroying all known data of a domain needs a separate permission.
- Halting delivery for a domain needs a separate permission.
- Suspending an account needs a separate permission.

Passages for this story: `sources/MT-RP-004.md`

**The requirement:**

**Title.** Granular Federation Permission: Halt Delivery

**Description.** The system shall provide a distinct permission flag, separate from other federation permissions, that allows a user to halt delivery of activities for a specific domain.

**Rationale.** The user story explicitly states that 'Halting delivery for a domain needs a separate permission.' This allows for a middle-ground moderation action that stops communication without fully limiting or destroying data.

**Acceptance criteria.**
- A role can be configured with the 'Halt Delivery' permission without the 'Limit Remote Server', 'Destroy Domain Data', or 'Suspend Account' permissions.
- A user with only the 'Halt Delivery' permission can stop delivery for a domain.
- A user with only the 'Halt Delivery' permission cannot limit, destroy data for, or suspend accounts on a domain.

**Implementation notes.** Add a new permission flag (e.g., `manage_federation_halt`) to the Role entity. Ensure the backend logic checks this specific flag before executing the halt delivery action.



## Item MT-H07

**Story MT-RP-001: Granular permissions for trends administration.** As an instance administrator, I want separate read and write permissions for trends so that I can limit what staff can do with trends.

Acceptance criteria of the story:

- A permission exists for reading trends in the admin area.
- A permission exists for changing trends in the admin area.
- Both permissions are enforced on the /admin/trends pages and actions.
- Role flags and admin permissions give the same result for trends.

Passages for this story: `sources/MT-RP-001.md`

**The requirement:**

**Title.** Trend Permission Enforcement via Role Priority

**Description.** Access to trend administration actions must be enforced based on the user's assigned role priority. A user cannot modify trends if their role priority is equal to or lower than the priority of the role required for the action, unless they have the specific permission.

**Rationale.** The documentation states that a logged in user with permission to Manage Roles cannot modify roles that exceed or are equal to their assigned role's priority. This logic should apply to administrative actions like trend management.

**Acceptance criteria.**
- Trend modification actions are restricted to users whose role priority allows them to perform the action.
- The enforcement logic respects the hierarchy where higher priority roles can perform actions that lower priority roles cannot.

**Implementation notes.** (none)



## Item MT-H08

**Story MT-RP-003: Audit log entry when report statuses change.** As a moderator, I want changes to the statuses of a report to be recorded in the audit log so that others can see the report was modified.

Acceptance criteria of the story:

- Adding a status to a report creates an audit log entry.
- Removing a status from a report creates an audit log entry.
- Other moderators can see these entries in the audit log.

Passages for this story: `sources/MT-RP-003.md`

**The requirement:**

**Title.** Access to audit log entries must be restricted to moderators

**Description.** Access to audit log entries related to report status changes MUST be restricted to users with the moderator role. Non-moderator users, including regular users and administrators without the moderator role, MUST NOT be able to view these entries. This ensures that sensitive moderation information is not exposed to unauthorized users.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be enforced to prevent unauthorized access to sensitive data. Audit log entries for report status changes may contain sensitive information about moderation decisions, and exposing this information to unauthorized users could compromise the integrity of the moderation process.

**Acceptance criteria.**
- Non-moderator users receive a 403 Forbidden error when attempting to access audit log entries for report status changes
- Moderators can view audit log entries for report status changes
- Administrators without the moderator role cannot view audit log entries for report status changes

**Implementation notes.** Implement role-based access control (RBAC) to restrict access to audit log entries. Ensure that the moderator role is correctly assigned and enforced at the API and database levels. Use middleware or filters to check the user's role before allowing access to the audit log.



## Item MT-H09

**Story MT-RP-005: Show authentication lockout duration.** As a user, I want the lockout message to say how long I must wait so that I know when I can try again.

Acceptance criteria of the story:

- The message after too many authentication attempts states the wait time.
- The stated time matches the real lockout length.
- The message is shown on the login form.

Passages for this story: `sources/MT-RP-005.md`

**The requirement:**

**Title.** Display accurate lockout duration in authentication error message

**Description.** When a user is locked out due to too many failed authentication attempts, the error message displayed on the login form must explicitly state the remaining wait time until the lockout expires. The stated duration must match the actual server-side lockout timer.

**Rationale.** Providing accurate lockout information improves user experience and reduces support burden. It also prevents users from repeatedly attempting to log in during the lockout period, which could be interpreted as a brute-force attack if the system does not clearly communicate the state.

**Acceptance criteria.**
- The login form displays a message indicating the user is locked out.
- The message includes a specific time duration (e.g., '5 minutes', '1 hour').
- The displayed duration matches the actual remaining lockout time on the server.
- The message is visible without requiring additional actions like page refresh.

**Implementation notes.** Ensure the backend returns the exact remaining lockout time in the API response or error object. The frontend should format this time in a human-readable way (e.g., minutes, hours) and display it in the error message area of the login form.



## Item MT-H10

**Story MT-RP-002: Webhooks for media attachments.** As an instance administrator, I want webhooks for media attachments so that a scanning tool can check media before a post is published.

Acceptance criteria of the story:

- A webhook event is sent when a media attachment is created.
- The event is sent before the related status is published.
- An external scanning tool can receive the event.
- Status webhooks keep working as before.

Passages for this story: `sources/MT-RP-002.md`

**The requirement:**

**Title.** Webhook endpoint authorization and rate limiting

**Description.** The webhook registration endpoint MUST require administrator privileges. Only users with the `admin` role can create, update, or delete webhook configurations. The system MUST implement rate limiting on webhook registration and delivery to prevent abuse. For example, a maximum of 10 webhook registrations per hour per administrator. This prevents an attacker who compromises an admin account from flooding the system with malicious webhook endpoints or causing excessive load on the scanning tool.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be enforced for administrative functions. Webhook configuration is a sensitive operation that can impact system security and performance. Rate limiting prevents abuse and DoS attacks.

**Acceptance criteria.**
- Non-admin users cannot access the webhook registration endpoint
- Admin users can create, update, and delete webhook configurations
- Webhook registration is rate-limited to 10 per hour per admin
- Excessive webhook deliveries are throttled

**Implementation notes.** Use `CanCanCan` or a similar authorization gem to restrict webhook management to admins. Implement rate limiting using `Rack::Attack` or a similar middleware. Log all webhook registration attempts for auditing.



---

# Product: keycloak

- System description: `inputs/keycloak/system_context.yaml`
- Documentation folder: `extracted_docs_md/keycloak` (below `coded_project/real_test_cases/`)
- Source tree: `repos/keycloak` (below `coded_project/real_test_cases/`)


## Item KC-H01

**Story KC-RP-001: Re-authenticate with exchanged token as target client.** As a frontend application developer, I want a public client to restart its session with a token from standard token exchange so that the Keycloak JS adapter can use the exchanged refresh and access token.

Acceptance criteria of the story:

- A client exchanges a token for a target client using standard token exchange.
- The exchanged token has the target client as its AZP.
- The Keycloak JS adapter restarts with the exchanged refresh token and access token.
- A refresh request with the exchanged token does not fail with a client mismatch error.

Passages for this story: `sources/KC-RP-001.md`

**The requirement:**

**Title.** Enforce AZP claim consistency in exchanged tokens

**Description.** When a standard token exchange is performed, the resulting access token MUST contain an `azp` (Authorized Party) claim that matches the `client_id` of the `requester-client` (the client performing the exchange), NOT the `initial-client` (the subject token's original audience). The Keycloak server MUST validate that the `azp` claim in the exchanged token matches the client making the subsequent refresh request. If a mismatch is detected, the refresh request MUST be rejected with HTTP 400 and error code `invalid_grant` or `invalid_client`. This prevents a malicious client from using an exchanged token intended for another client to refresh its own session.

**Rationale.** OWASP ASVS V4.1.1 — Authorization tokens must be bound to the specific client that requested them. The `azp` claim is the primary mechanism for binding a token to its intended recipient. Without strict validation, a token exchanged for `target-client` could be misused by `initial-client` or a third party, leading to privilege escalation or session hijacking. The documentation notes that the exchanged token has the target client as its AZP, which must be enforced.

**Acceptance criteria.**
- Exchanged access token contains `azp` claim equal to the `client_id` of the requester client
- Refresh request using an exchanged token where `azp` does not match the presenting client returns HTTP 400
- Audit log records the `azp` value for every token exchange operation

**Implementation notes.** Implement a token introspection check in the refresh token grant flow that compares the `azp` claim in the presented access token (or the associated session's client context) against the `client_id` of the request. Use the `TOKEN_EXCHANGE_SUBJECT_CLIENT` constant to track the original subject client for audit purposes, but ensure the `azp` claim reflects the current requester.



## Item KC-H02

**Story KC-RP-005: Events for each user changed by LDAP sync.** As an administrator, I want admin events with details of the users added or updated by an LDAP synchronization so that I can notify third-party applications of user changes.

Acceptance criteria of the story:

- An LDAP synchronization produces events that identify each user added or updated.
- The event details show which users changed, not only the counts.
- An event provider, such as RabbitMQ, receives these details.

Passages for this story: `sources/KC-RP-005.md`

**The requirement:**

**Title.** Dynamic Client Registration must not expose LDAP sync events

**Description.** The dynamic client registration endpoint (/realms/{realm-name}/clients-registrations/openid-connect) MUST NOT expose LDAP sync events or allow clients to subscribe to them. LDAP sync events are internal administrative events and MUST NOT be accessible to external clients. The event provider configuration MUST be restricted to internal use only.

**Rationale.** OWASP ASVS V13.1.1 — API and Web Service. Exposing internal administrative events to external clients via dynamic client registration could leak sensitive information about user changes and system operations. This violates the principle of least privilege.

**Acceptance criteria.**
- Dynamic client registration does not allow clients to subscribe to LDAP sync events
- LDAP sync events are not accessible via the OpenID Connect API
- Event provider configuration is restricted to internal use only

**Implementation notes.** Ensure that the event provider configuration is not exposed via the dynamic client registration endpoint. Restrict access to LDAP sync events to internal administrative interfaces only.



## Item KC-H03

**Story KC-RP-003: Remember Me in reset password and register flows.** As a mobile app user, I want to set the remember me flag in the reset password and register flows so that my refresh token lifetime follows my choice.

Acceptance criteria of the story:

- The reset password flow lets the user set the remember me flag.
- The register flow lets the user set the remember me flag.
- Events for these flows show the remember_me value the user chose.
- Refresh tokens issued after these flows follow the remember me choice.

Passages for this story: `sources/KC-RP-003.md`

**The requirement:**

**Title.** Remember Me flag in reset password and register flows

**Description.** The reset password and registration user interface must allow users to select a remember me option.

**Rationale.** The user story requires users to set the flag in these specific flows.

**Acceptance criteria.**
- A remember me checkbox or toggle is present in the reset password flow.
- A remember me checkbox or toggle is present in the registration flow.

**Implementation notes.** (none)



## Item KC-H04

**Story KC-RP-002: Configurable token issuer or issuer validation.** As a platform operator, I want to set the token issuer value, or control its validation, so that users can use one refresh token across several subdomains.

Acceptance criteria of the story:

- An administrator can explicitly set the issuer value, for example to a URN.
- When no issuer is set, Keycloak keeps its current behaviour.
- A user who signed in on one subdomain can refresh the token through another subdomain.
- A single page application can reach Keycloak by a relative path on the current subdomain.

Passages for this story: `sources/KC-RP-002.md`

**The requirement:**

**Title.** TLS enforcement for token exchange and issuer validation

**Description.** All interactions involving token exchange, issuer validation, and JWKS fetching MUST be encrypted with TLS (HTTPS). The server MUST reject any HTTP (non-TLS) requests to the token endpoint or JWKS endpoint. The `https-protocols` and `https-cipher-suites` options MUST be configured to enforce TLSv1.3 or higher, as per the FAPI support documentation. This ensures that tokens and issuer information are not intercepted in transit.

**Rationale.** OWASP ASVS V9.1.1 — Confidentiality in transit is critical for token-based authentication. The project documentation explicitly states that all interactions shall be encrypted with TLS, and TLSv1.3 is the default. Downgrading TLS could expose tokens to man-in-the-middle attacks.

**Acceptance criteria.**
- HTTP requests to the token endpoint are rejected with 301 redirect to HTTPS
- JWKS fetching over HTTP is rejected
- The server is configured to use TLSv1.3 by default
- Weak cipher suites (e.g., TLSv1.0, TLSv1.1) are disabled

**Implementation notes.** Configure the Quarkus server to enforce HTTPS for all endpoints. Use the `https-protocols` and `https-cipher-suites` options to restrict to strong TLS versions and ciphers. Monitor for any HTTP requests and log them as security events.



## Item KC-H05

**Story KC-RP-001: Re-authenticate with exchanged token as target client.** As a frontend application developer, I want a public client to restart its session with a token from standard token exchange so that the Keycloak JS adapter can use the exchanged refresh and access token.

Acceptance criteria of the story:

- A client exchanges a token for a target client using standard token exchange.
- The exchanged token has the target client as its AZP.
- The Keycloak JS adapter restarts with the exchanged refresh token and access token.
- A refresh request with the exchanged token does not fail with a client mismatch error.

Passages for this story: `sources/KC-RP-001.md`

**The requirement:**

**Title.** Token Audience and Client Validation

**Description.** When performing a token exchange, the system must allow specifying the target client's client_id as the audience in the request.

**Rationale.** The documentation states that the audience parameter specifies the client_id of the client which is supposed to be used as the token audience.

**Acceptance criteria.**
- The exchanged token contains the requested audience.
- The token is valid for use by the target client.

**Implementation notes.** (none)



## Item KC-H06

**Story KC-RP-005: Events for each user changed by LDAP sync.** As an administrator, I want admin events with details of the users added or updated by an LDAP synchronization so that I can notify third-party applications of user changes.

Acceptance criteria of the story:

- An LDAP synchronization produces events that identify each user added or updated.
- The event details show which users changed, not only the counts.
- An event provider, such as RabbitMQ, receives these details.

Passages for this story: `sources/KC-RP-005.md`

**The requirement:**

**Title.** Integrity of LDAP synchronization event data

**Description.** The event details identifying added or updated users must be protected against unauthorized modification during the event generation and transmission process.

**Rationale.** To ensure third-party applications receive accurate information regarding user changes for correct downstream processing.

**Acceptance criteria.**
- Events received by the event provider match the actual changes performed by the LDAP synchronization.
- Tampering with event data in transit is detectable.

**Implementation notes.** (none)



## Item KC-H07

**Story KC-RP-002: Configurable token issuer or issuer validation.** As a platform operator, I want to set the token issuer value, or control its validation, so that users can use one refresh token across several subdomains.

Acceptance criteria of the story:

- An administrator can explicitly set the issuer value, for example to a URN.
- When no issuer is set, Keycloak keeps its current behaviour.
- A user who signed in on one subdomain can refresh the token through another subdomain.
- A single page application can reach Keycloak by a relative path on the current subdomain.

Passages for this story: `sources/KC-RP-002.md`

**The requirement:**

**Title.** Default Issuer Behavior Preservation

**Description.** When no explicit issuer value is configured, the system shall maintain its current default behavior for determining the token issuer.

**Rationale.** The acceptance criteria state that when no issuer is set, Keycloak keeps its current behaviour. This ensures backward compatibility.

**Acceptance criteria.**
- If the issuer configuration is empty or null, the 'iss' claim in issued tokens matches the previous default behavior.
- No errors are thrown during token issuance when the issuer is not explicitly set.

**Implementation notes.** Verify that the default logic is not bypassed when the configuration field is empty.



## Item KC-H08

**Story KC-RP-004: Limit storage time of external IdP tokens.** As an operator under regulatory and privacy rules, I want stored external IdP tokens removed after first retrieval or after a set time so that Keycloak does not keep them forever.

Acceptance criteria of the story:

- An option removes the stored external IdP token after its first retrieval.
- An option removes stored external IdP tokens after a set amount of time.
- An option keeps the token only for the current session in cache, not in the database.
- The destination application can still retrieve the external IdP token.

Passages for this story: `sources/KC-RP-004.md`

**The requirement:**

**Title.** Ensure token retrievability by destination application

**Description.** The system shall ensure that the destination application can successfully retrieve the external IdP token via the standard API or mechanism, regardless of which storage retention policy (first-retrieval, TTL, or cache-only) is active.

**Rationale.** The user story acceptance criteria state that the destination application must still be able to retrieve the external IdP token, ensuring functionality is not compromised by the new security controls.

**Acceptance criteria.**
- The destination application receives the valid external IdP token when requested, provided the token has not yet been deleted or expired according to the active policy.
- The retrieval mechanism remains consistent across all three storage modes (persistent with deletion, persistent with TTL, and cache-only).

**Implementation notes.** Ensure the token retrieval endpoint abstracts the underlying storage location (DB vs Cache) and returns the token value if it exists and is valid.



## Item KC-H09

**Story KC-RP-003: Remember Me in reset password and register flows.** As a mobile app user, I want to set the remember me flag in the reset password and register flows so that my refresh token lifetime follows my choice.

Acceptance criteria of the story:

- The reset password flow lets the user set the remember me flag.
- The register flow lets the user set the remember me flag.
- Events for these flows show the remember_me value the user chose.
- Refresh tokens issued after these flows follow the remember me choice.

Passages for this story: `sources/KC-RP-003.md`

**The requirement:**

**Title.** Audit log must record the resolved remember_me value

**Description.** The server MUST record the final resolved value of the remember_me flag in the audit log for both the reset password and register flows. The log entry MUST use the constant REMEMBER_ME defined in Details.java as the key. The value logged MUST be the effective value after realm policy validation, not the raw user input. This ensures that security auditors can verify that the session lifetime matches the user's intent and the realm's policy.

**Rationale.** OWASP ASVS V7.1.1 — Security events must be logged. Recording the resolved remember_me value is critical for forensic analysis of session hijacking or unauthorized access, as it indicates whether the session was intended to be long-lived (remember me) or short-lived (standard).

**Acceptance criteria.**
- A successful reset password flow with remember_me=true generates an audit log entry with REMEMBER_ME=true
- A successful register flow with remember_me=false generates an audit log entry with REMEMBER_ME=false
- If the realm policy overrides the user input, the log reflects the overridden value

**Implementation notes.** Use the Details.REMEMBER_ME constant when adding the detail to the authentication event. Ensure the event is persisted to the database or external log store.



## Item KC-H10

**Story KC-RP-004: Limit storage time of external IdP tokens.** As an operator under regulatory and privacy rules, I want stored external IdP tokens removed after first retrieval or after a set time so that Keycloak does not keep them forever.

Acceptance criteria of the story:

- An option removes the stored external IdP token after its first retrieval.
- An option removes stored external IdP tokens after a set amount of time.
- An option keeps the token only for the current session in cache, not in the database.
- The destination application can still retrieve the external IdP token.

Passages for this story: `sources/KC-RP-004.md`

**The requirement:**

**Title.** One-time retrieval policy for external tokens

**Description.** The system MUST provide a configuration mechanism to ensure that once an external token is retrieved during an external to internal token exchange, the token is immediately purged from the persistent database. This purge MUST occur regardless of whether the exchange succeeds or fails, provided the token was successfully accessed by the exchange logic.

**Rationale.** OWASP ASVS V8.3.1 — sensitive data should only be stored for the minimum time necessary. Reducing the lifecycle of an external token to a single use minimizes the window of opportunity for an attacker to exfiltrate high-value credentials from the database.

**Acceptance criteria.**
- When the 'one-time retrieval' flag is enabled, the external token is deleted from the database immediately after the first successful or failed exchange attempt
- Subsequent attempts to retrieve the same external token return a 'token not found' error

**Implementation notes.** Integrate the purge logic within the 'External token to internal token exchange' workflow to ensure atomicity between retrieval and deletion.



---

# Product: bitwarden

- System description: `inputs/bitwarden/system_context.yaml`
- Documentation folder: `bitwarden-test-data` (below `coded_project/real_test_cases/`)
- Source tree: `repos/bitwarden-server` (below `coded_project/real_test_cases/`)


## Item BW-H01

**Story BW-RP-005: Primary and backup email for two-step login.** As a user, I want to enter more than one email address in the 2FA email setup so that I have a backup email if my primary account is compromised or not available.

Acceptance criteria of the story:

- The 2FA email setup accepts a primary and a backup email address.
- The user can use the backup email address to receive the login code.
- The user can use this option when a mobile authenticator app is not allowed at work.

Passages for this story: `sources/BW-RP-005.md`

**The requirement:**

**Title.** Protect backup email address from unauthorized disclosure

**Description.** The backup email address must be treated as sensitive data. It shall not be exposed in API responses, logs, or error messages to unauthorized users. Access to the backup email address should be restricted to the authenticated user and system administrators as per existing access control policies.

**Rationale.** The system context classifies user credentials and related data as high sensitivity. The backup email is an alternative authentication vector and thus sensitive. General security principles apply as the documentation does not specify email 2FA data handling.

**Acceptance criteria.**
- The backup email address is not included in API responses intended for other users.
- The backup email address is not logged in plain text in application logs.
- Only the account owner can view or modify their backup email address.

**Implementation notes.** Ensure that any serialization of the 2FA configuration object masks or omits the backup email field when accessed by non-privileged endpoints.



## Item BW-H02

**Story BW-RP-005: Primary and backup email for two-step login.** As a user, I want to enter more than one email address in the 2FA email setup so that I have a backup email if my primary account is compromised or not available.

Acceptance criteria of the story:

- The 2FA email setup accepts a primary and a backup email address.
- The user can use the backup email address to receive the login code.
- The user can use this option when a mobile authenticator app is not allowed at work.

Passages for this story: `sources/BW-RP-005.md`

**The requirement:**

**Title.** Secure handling of primary and backup email addresses

**Description.** The system MUST support the storage of both a primary and a backup email address for 2FA purposes. To prevent account takeover via email spoofing, the system MUST validate that the backup email is distinct from the primary email. When sending 2FA codes, the system MUST use the email templates defined in the mj-bw-hero.js component to ensure consistent, non-phishable branding and clear purpose statements for the user.

**Rationale.** OWASP ASVS V2.1.1 — Authentication mechanisms must be robust. Allowing a backup email increases availability but introduces a secondary attack vector; ensuring they are distinct and use verified templates prevents confusion and phishing.

**Acceptance criteria.**
- System rejects registration if backup email is identical to primary email
- 2FA emails sent to backup addresses utilize the mj-bw-hero.js component structure
- The 'title' field in mj-bw-hero.js is populated with a clear, non-ambiguous purpose statement

**Implementation notes.** Ensure the mj-bw-hero.js component is used as the base for all 2FA-related email communications to maintain visual trust.



## Item BW-H03

**Story BW-RP-002: Restrict vault and service account access by IP.** As a secrets manager administrator, I want to restrict access to the secrets vault by country or IP and limit a service account to a set of IPs so that production secrets are only reachable from approved locations.

Acceptance criteria of the story:

- An admin can restrict access to the entire secrets vault by country or IP.
- An admin can restrict a service account to a particular set of IPs.
- Access from a location outside the allowed set is not permitted.
- Production secrets can be reached only from the allowed locations.

Passages for this story: `sources/BW-RP-002.md`

**The requirement:**

**Title.** Service Account IP Restriction

**Description.** The system shall allow administrators to restrict a specific service account to a defined set of IP addresses. Any request made by the service account from an IP address not in the allowed set must be denied.

**Rationale.** The user story explicitly requires limiting a service account to a set of IPs. The documentation mentions that authorization logic is spread throughout controllers and uses role-based authorization, but this requirement adds a specific constraint for service accounts based on network origin. The documentation defines authorization as determining if a user is allowed to do something, which applies to service accounts as well.

**Acceptance criteria.**
- An administrator can assign a specific list of allowed IPs to a service account.
- Service account requests from allowed IPs are permitted.
- Service account requests from disallowed IPs are denied.
- The restriction is enforced at the API level for all service account operations.

**Implementation notes.** Store allowed IP ranges for service accounts in the database. Validate the source IP of incoming requests against this list during the authorization phase for service account tokens.



## Item BW-H04

**Story BW-RP-004: Assign granular permissions to groups.** As an organization admin, I want to assign granular permissions to groups instead of to each user so that I can change access quickly when staff change positions or business needs change.

Acceptance criteria of the story:

- An admin can assign granular permissions to a group.
- Members of the group get the permissions assigned to the group.
- When an admin changes the permissions of a group, all members see the change.
- Per-user granular permissions still work as they do today.

Passages for this story: `sources/BW-RP-004.md`

**The requirement:**

**Title.** Granular permission evaluation in SecretAccessPoliciesUpdatesAuthorizationHandler

**Description.** When processing updates to secret access, the `SecretAccessPoliciesUpdatesAuthorizationHandler` MUST iterate through the `GroupAccessPolicyUpdates` collection to validate that the administrator has the authority to grant the specific permissions being requested. The handler MUST verify that the `groupIds` being modified are within the administrator's organizational scope.

**Rationale.** OWASP ASVS V4.3.1 — Users must not be able to escalate their own privileges or those of others via group membership. The handler must explicitly validate the contents of `GroupAccessPolicyUpdates` to prevent unauthorized permission assignment.

**Acceptance criteria.**
- The `SecretAccessPoliciesUpdatesAuthorizationHandler` rejects updates where the `groupIds` belong to a different organization
- The handler validates that the requested permission level does not exceed the administrator's own maximum permission level
- The logic correctly handles the `resource.GroupAccessPolicyUpdates.Select` operation to ensure all updates are inspected

**Implementation notes.** The handler must be careful with performance; since it may be called in a loop, ensure the `groupIds` check is optimized to avoid N+1 database query issues.



## Item BW-H05

**Story BW-RP-004: Assign granular permissions to groups.** As an organization admin, I want to assign granular permissions to groups instead of to each user so that I can change access quickly when staff change positions or business needs change.

Acceptance criteria of the story:

- An admin can assign granular permissions to a group.
- Members of the group get the permissions assigned to the group.
- When an admin changes the permissions of a group, all members see the change.
- Per-user granular permissions still work as they do today.

Passages for this story: `sources/BW-RP-004.md`

**The requirement:**

**Title.** Return 404 for unauthorized group permission changes

**Description.** If a user attempts to assign or modify group permissions without the necessary authorization, the system must return a 404 Not Found error to the client. It must not return a 401 Unauthorized or 403 Forbidden error.

**Rationale.** The documentation states that if authorization fails, return a 404 Not Found error to the client to avoid disclosing whether the resource exists to a user who is not permitted to access it, preventing enumeration.

**Acceptance criteria.**
- A non-admin user attempting to modify group permissions receives a 404 response.
- The response body does not contain details about the user's lack of permission.
- The response code is strictly 404, not 401 or 403.

**Implementation notes.** Use the `AuthorizeOrThrowAsync` extension method which encapsulates the pattern of throwing a `NotFoundError` if the check fails.



## Item BW-H06

**Story BW-RP-002: Restrict vault and service account access by IP.** As a secrets manager administrator, I want to restrict access to the secrets vault by country or IP and limit a service account to a set of IPs so that production secrets are only reachable from approved locations.

Acceptance criteria of the story:

- An admin can restrict access to the entire secrets vault by country or IP.
- An admin can restrict a service account to a particular set of IPs.
- Access from a location outside the allowed set is not permitted.
- Production secrets can be reached only from the allowed locations.

Passages for this story: `sources/BW-RP-002.md`

**The requirement:**

**Title.** Configuration validation for IP/Country allow-lists

**Description.** When an administrator configures IP or Country restrictions for the Secrets Vault or a Service Account, the server MUST validate the input. IP addresses MUST be valid IPv4 or IPv6 addresses or CIDR blocks. Country codes MUST be valid ISO 3166-1 alpha-2 codes. Invalid configurations MUST be rejected with a clear error message. The configuration MUST be stored in an encrypted or secure manner to prevent tampering. Changes to these configurations MUST require re-authentication or a strong confirmation step.

**Rationale.** OWASP ASVS V5.1.1 — Input validation is critical to prevent injection or misconfiguration. Invalid IP/Country configurations could lead to unintended access or denial of service. Requiring re-authentication for sensitive configuration changes prevents accidental or malicious modification of access controls.

**Acceptance criteria.**
- An invalid IP address (e.g., '999.999.999.999') is rejected with a validation error
- An invalid country code (e.g., 'XX') is rejected with a validation error
- Changing IP/Country restrictions requires the administrator to re-authenticate or provide a strong confirmation
- The configuration is stored securely and cannot be tampered with by unauthorized users

**Implementation notes.** Use standard validation libraries for IP and Country codes. Implement a 'step-up authentication' flow for modifying access control policies. Store the configuration in the database with appropriate access controls. Consider using a separate, highly-privileged role for modifying these settings.



## Item BW-H07

**Story BW-RP-006: Alternative channels for emergency access notices.** As a vault owner, I want to set up alternative channels such as SMS or a messaging app for emergency access request notices so that I do not miss a request and my vault does not open unintentionally.

Acceptance criteria of the story:

- The vault owner can set up alternative notification channels for an emergency access request.
- The channels can include SMS, WhatsApp, Signal, Telegram or a phone call.
- The owner is notified on these channels when a designated user requests emergency access.
- Email notification stays available as it is today.

Passages for this story: `sources/BW-RP-006.md`

**The requirement:**

**Title.** Rate limiting and abuse prevention for notification dispatch

**Description.** The server MUST implement rate limiting on the dispatch of emergency access notifications to alternative channels. A single emergency access request MUST trigger notifications to all configured channels only once. Subsequent requests from the same user within a defined window (e.g., 15 minutes) MUST be throttled. The system MUST detect and block patterns indicative of abuse, such as rapid creation/deletion of channels or mass notification attempts, and log these events for security review.

**Rationale.** OWASP ASVS V11.4.1 - Business logic must be protected against abuse. Emergency access notifications are a potential vector for spam or denial of service if an attacker can trigger them repeatedly. Rate limiting ensures that the feature is used as intended and prevents resource exhaustion or user harassment.

**Acceptance criteria.**
- Triggering an emergency access request sends notifications to all configured channels exactly once
- A second request from the same user within 15 minutes does not trigger new notifications
- Rapid creation of 10+ channels in 1 minute triggers a security alert and blocks further creation
- All notification dispatch events are logged with the user ID, channel type, and timestamp

**Implementation notes.** Implement a sliding window rate limiter for the notification dispatch endpoint. Use a distributed cache (e.g., Redis) to track notification counts per user and per emergency access grant. Integrate with the existing event logging system for audit trails.



## Item BW-H08

**Story BW-RP-006: Alternative channels for emergency access notices.** As a vault owner, I want to set up alternative channels such as SMS or a messaging app for emergency access request notices so that I do not miss a request and my vault does not open unintentionally.

Acceptance criteria of the story:

- The vault owner can set up alternative notification channels for an emergency access request.
- The channels can include SMS, WhatsApp, Signal, Telegram or a phone call.
- The owner is notified on these channels when a designated user requests emergency access.
- Email notification stays available as it is today.

Passages for this story: `sources/BW-RP-006.md`

**The requirement:**

**Title.** Secure Storage of Alternative Notification Channel Credentials

**Description.** The system must securely store the credentials and configuration for alternative notification channels (SMS, WhatsApp, Signal, Telegram, Phone) associated with emergency access. These credentials must be encrypted at rest using the same zero-knowledge architecture principles as other sensitive data, ensuring the server cannot access plaintext channel secrets or phone numbers without the user's explicit decryption key.

**Rationale.** The system context states that the product uses a zero-knowledge architecture where the server never has plaintext access to sensitive data. Alternative channel credentials (like API keys for messaging apps or phone numbers) are sensitive data that could be used for social engineering or account takeover if leaked. Storing them in plaintext would violate the core security profile.

**Acceptance criteria.**
- Alternative channel credentials are encrypted before being persisted to the database.
- The server-side database does not contain plaintext phone numbers or messaging API keys.
- Decryption of channel credentials requires the user's master password or derived keys.

**Implementation notes.** Use the existing AES-256-CBC vault encryption mechanism or a similar client-side encryption scheme for storing channel-specific secrets. Ensure that the encryption key is derived from the user's master password.



## Item BW-H09

**Story BW-RP-001: Policy to forbid two-step login for members.** As an Enterprise organization admin, I want an enterprise policy that forbids users from enabling two-step login so that MFA is enforced at the identity provider and I can still help users who lost a second factor.

Acceptance criteria of the story:

- An enterprise policy exists that forbids members from enabling two-step login.
- The policy can depend on the Require single sign-on authentication policy being enabled.
- The policy does not apply to owners and admins of the organization.
- Admins can still help members who lost a second factor.

Passages for this story: `sources/BW-RP-001.md`

**The requirement:**

**Title.** Identity API 2FA requirement enforcement

**Description.** The Identity API must respect organization-level 2FA requirements during the authentication process.

**Rationale.** The documentation states that part of the validation process is to ensure that the user's account or organization does not require two-factor authentication, and if it does, the /connect/token endpoint returns a 400 error with 'invalid_grant' and 'Two factor required'.

**Acceptance criteria.**
- The API returns the appropriate error and CustomResponse when 2FA is required by the organization.

**Implementation notes.** (none)



## Item BW-H10

**Story BW-RP-001: Policy to forbid two-step login for members.** As an Enterprise organization admin, I want an enterprise policy that forbids users from enabling two-step login so that MFA is enforced at the identity provider and I can still help users who lost a second factor.

Acceptance criteria of the story:

- An enterprise policy exists that forbids members from enabling two-step login.
- The policy can depend on the Require single sign-on authentication policy being enabled.
- The policy does not apply to owners and admins of the organization.
- Admins can still help members who lost a second factor.

Passages for this story: `sources/BW-RP-001.md`

**The requirement:**

**Title.** Exclude Owners and Admins from Forbid Two-Step Login policy

**Description.** The 'Forbid Two-Step Login' policy MUST NOT apply to users with the 'Owner' or 'Admin' role within the organization. When the Identity API processes an authentication request for a user in these roles, the 2FA requirement check MUST bypass the organization-level 'Forbid Two-Step Login' policy. This ensures that administrative accounts retain the ability to use local 2FA methods (TOTP, WebAuthn) even if the organization mandates SSO-only MFA for members.

**Rationale.** OWASP ASVS V4.1.1 — Privileged accounts require robust authentication. Excluding admins from a policy that might disable their local 2FA options could weaken the security of the most privileged accounts if the SSO provider is compromised or unavailable. It also aligns with the acceptance criterion that the policy does not apply to owners and admins.

**Acceptance criteria.**
- A user with the 'Admin' role can successfully enable and use TOTP 2FA even if the organization has 'Forbid Two-Step Login' enabled
- A user with the 'Owner' role is not blocked from using WebAuthn 2FA by the organization policy
- A user with the 'User' role is blocked from enabling 2FA if the policy is active and SSO is required

**Implementation notes.** In the `ResourceOwnerPasswordValidator` or the 2FA validation logic, check the user's organization role before applying the 'Forbid Two-Step Login' policy. If the role is Owner or Admin, skip the policy check for 2FA enforcement.



---

# Product: gitlab

- System description: `inputs/gitlab/system_context.yaml`
- Documentation folder: `gitlab/docs` (below `coded_project/real_test_cases/`)
- Source tree: `repos/gitlab` (below `coded_project/real_test_cases/`)


## Item GL-H01

**Story GL-RP-004: OAuth2 for Gmail incoming email.** As a GitLab administrator, I want OAuth2 support for Gmail IMAP so that incoming email features keep working after Google ends basic authentication.

Acceptance criteria of the story:

- Incoming email can connect to Gmail IMAP using OAuth2.
- Service Desk and reply by email work with the Gmail OAuth2 connection.
- The setup works after Google requires OAuth2 for IMAP.
- The Gmail option is documented like the existing Microsoft Graph OAuth2 option.

Passages for this story: `sources/GL-RP-004.md`

**The requirement:**

**Title.** Secure DNS Resolution for SMTP/IMAP via Gitlab::HTTP_V2::UrlBlocker

**Description.** All outbound connections to Gmail services (SMTP/IMAP) MUST be subject to the `Gitlab::HTTP_V2::UrlBlocker` logic to prevent SSRF. While `smtp_address: 'smtp.gmail.com'` is used in previews, the production implementation MUST ensure that the resolved IP addresses for Gmail endpoints are validated against a blocklist of internal/private IP ranges to prevent an attacker from redirecting email traffic to internal infrastructure.

**Rationale.** OWASP ASVS V14.1.1 — Prevent Server-Side Request Forgery (SSRF). Using external mail providers like Gmail requires strict validation of the destination to ensure the application cannot be coerced into communicating with internal services.

**Acceptance criteria.**
- Connection attempts to internal IP ranges (e.g., 127.0.0.1, 169.254.169.254) via Gmail configuration are blocked
- The `Gitlab::HTTP_V2::UrlBlocker` is invoked during the connection phase for Gmail IMAP/SMTP
- DNS rebinding attacks are mitigated by validating the IP after resolution

**Implementation notes.** Ensure the `UrlBlocker` is applied not just to HTTP, but to the underlying socket connections used by the IMAP/SMTP clients.



## Item GL-H02

**Story GL-RP-005: Audit event for model switching.** As a compliance auditor, I want an audit event when a model is selected so that I can see who made specific model selections.

Acceptance criteria of the story:

- Selecting or switching a model creates an audit event at namespace level.
- The audit event shows who made the model selection.
- The new event type is added to the published audit event types documentation.

Passages for this story: `sources/GL-RP-005.md`

**The requirement:**

**Title.** Model selection audit events must be retained for compliance period

**Description.** Audit events for model selection MUST be retained for a minimum period defined by the organization's compliance policy (e.g., 1 year). The retention period MUST be configurable and MUST NOT be shorter than the period required for legal or regulatory compliance. The audit events MUST be stored in a secure, access-controlled location that is separate from the application database to prevent accidental deletion or modification.

**Rationale.** OWASP ASVS V7.2.3 — Audit logs must be retained for a sufficient period to support incident investigation and compliance. The project documentation implies that audit events are used for long-term compliance and incident response, so retention is critical.

**Acceptance criteria.**
- Audit events for model selection are retained for at least the minimum compliance period
- The retention period is configurable and documented
- Audit events are stored in a secure, access-controlled location
- Audit events cannot be deleted by any user, including Administrators, before the retention period expires

**Implementation notes.** Configure the audit log retention policy to meet the organization's compliance requirements. Ensure that the audit log storage is separate from the application database and has restricted access.



## Item GL-H03

**Story GL-RP-003: Auditor access to security inventory.** As an Auditor user, I want to view a group or project security inventory so that I do not need manual workarounds for read-only access.

Acceptance criteria of the story:

- An Auditor user can open the security inventory of a group.
- An Auditor user can open the security inventory of a project.
- The access is read-only.
- Access works for all groups and projects without manual workarounds.

Passages for this story: `sources/GL-RP-003.md`

**The requirement:**

**Title.** Auditor user read-only access to security inventory

**Description.** The Auditor user must be granted read-only access to the security inventory of all groups and projects.

**Rationale.** The documentation states that Auditor users provide read-only access to all groups, projects, and other resources except the Admin area and project or group settings.

**Acceptance criteria.**
- An Auditor user can view the security inventory of a group.
- An Auditor user can view the security inventory of a project.
- An Auditor user cannot modify any data within the security inventory.

**Implementation notes.** (none)



## Item GL-H04

**Story GL-RP-004: OAuth2 for Gmail incoming email.** As a GitLab administrator, I want OAuth2 support for Gmail IMAP so that incoming email features keep working after Google ends basic authentication.

Acceptance criteria of the story:

- Incoming email can connect to Gmail IMAP using OAuth2.
- Service Desk and reply by email work with the Gmail OAuth2 connection.
- The setup works after Google requires OAuth2 for IMAP.
- The Gmail option is documented like the existing Microsoft Graph OAuth2 option.

Passages for this story: `sources/GL-RP-004.md`

**The requirement:**

**Title.** Protection of Gmail OAuth2 Credentials

**Description.** All credentials used for the Gmail OAuth2 connection, specifically the client secret, must be stored securely.

**Rationale.** The user story involves using OAuth2 credentials to replace basic authentication for sensitive email access.

**Acceptance criteria.**
- The client secret for the Gmail OAuth2 provider is not stored in plain text in accessible configuration files if possible, or is protected by filesystem permissions.
- The credentials are only accessible to the GitLab service process.

**Implementation notes.** (none)



## Item GL-H05

**Story GL-RP-003: Auditor access to security inventory.** As an Auditor user, I want to view a group or project security inventory so that I do not need manual workarounds for read-only access.

Acceptance criteria of the story:

- An Auditor user can open the security inventory of a group.
- An Auditor user can open the security inventory of a project.
- The access is read-only.
- Access works for all groups and projects without manual workarounds.

Passages for this story: `sources/GL-RP-003.md`

**The requirement:**

**Title.** Enforcement of read-only access for Auditor users

**Description.** The system MUST ensure that users assigned the Auditor role are restricted to read-only access across all groups and projects. Specifically, the Auditor role MUST NOT have access to the Admin area or any project/group settings. For security inventory access, the system MUST utilize the `with_readonly_access` scope within the `DeployKeysProject` and `DeployKey` models to ensure that any automated or manual access via deploy keys or auditor roles cannot perform state-changing operations.

**Rationale.** OWASP ASVS V4.1.1 — Principle of Least Privilege. Auditors require visibility into security posture but must be prevented from modifying configurations, which could be used to hide vulnerabilities or bypass security controls.

**Acceptance criteria.**
- An Auditor user attempting to access the Admin area receives an HTTP 403 Forbidden
- An Auditor user attempting to modify project settings receives an HTTP 403 Forbidden
- The `with_readonly_access` scope correctly filters out any non-read-only permissions when querying project associations

**Implementation notes.** Ensure that the `with_readonly_access` scope in `app/models/deploy_key.rb` is applied to all permission checks involving the Auditor role to prevent privilege escalation.



## Item GL-H06

**Story GL-RP-001: SAML SSO for merge request approval, instance level.** As a self-managed instance administrator, I want SAML SSO authentication for merge request approval at instance level so that approvals can be authenticated through the instance SAML provider.

Acceptance criteria of the story:

- Merge request approval can require SAML SSO authentication when SAML is enabled at instance level.
- The approval authentication setting can be configured per group.
- The existing group-level approval setting keeps working for instance-level approvals.
- Group-level SAML SSO and instance-level SAML are treated as different setups.

Passages for this story: `sources/GL-RP-001.md`

**The requirement:**

**Title.** Group-level Configuration for SAML Approval Settings

**Description.** The system must allow the SAML SSO approval authentication setting to be configured at the group level.

**Rationale.** The user story requires that the approval authentication setting can be configured per group.

**Acceptance criteria.**
- The SAML SSO approval authentication setting is configurable for specific groups.

**Implementation notes.** (none)



## Item GL-H07

**Story GL-RP-002: mTLS client certificates for API Fuzzing.** As a security tester, I want API Fuzzing to support mutual TLS authentication so that I can test services that require client certificates.

Acceptance criteria of the story:

- I can give API Fuzzing a client certificate file in PEM format.
- I can give API Fuzzing a client private key file in PEM format.
- I can give API Fuzzing a CA certificate file in PEM format.
- The scanner uses these credentials when it connects to the target API.

Passages for this story: `sources/GL-RP-002.md`

**The requirement:**

**Title.** Secure Storage of mTLS Credentials

**Description.** The client certificate, private key, and CA certificate files provided for API Fuzzing mTLS authentication must be stored securely and not exposed in logs, error messages, or API responses.

**Rationale.** Private keys and certificates are sensitive data. Exposing them could compromise the security of the target service or the GitLab instance itself.

**Acceptance criteria.**
- mTLS credentials are not logged in application logs
- mTLS credentials are not included in error messages
- mTLS credentials are not returned in API responses
- mTLS credentials are encrypted at rest

**Implementation notes.** Use GitLab's existing secret management mechanisms to store these files. Ensure that any temporary files created during the scanning process are securely deleted after use.



## Item GL-H08

**Story GL-RP-005: Audit event for model switching.** As a compliance auditor, I want an audit event when a model is selected so that I can see who made specific model selections.

Acceptance criteria of the story:

- Selecting or switching a model creates an audit event at namespace level.
- The audit event shows who made the model selection.
- The new event type is added to the published audit event types documentation.

Passages for this story: `sources/GL-RP-005.md`

**The requirement:**

**Title.** Audit event for model selection at namespace level

**Description.** The system shall generate an audit event at the namespace level whenever a model is selected or switched.

**Rationale.** The documentation states that administrators can configure the events that they'd like captured for their GitLab instance.

**Acceptance criteria.**
- An audit event is created when a model is selected.
- An audit event is created when a model is switched.
- The audit event is recorded at the namespace level.

**Implementation notes.** (none)



## Item GL-H09

**Story GL-RP-002: mTLS client certificates for API Fuzzing.** As a security tester, I want API Fuzzing to support mutual TLS authentication so that I can test services that require client certificates.

Acceptance criteria of the story:

- I can give API Fuzzing a client certificate file in PEM format.
- I can give API Fuzzing a client private key file in PEM format.
- I can give API Fuzzing a CA certificate file in PEM format.
- The scanner uses these credentials when it connects to the target API.

Passages for this story: `sources/GL-RP-002.md`

**The requirement:**

**Title.** Secure management of ErrorTracking::ClientKey for mTLS credentials

**Description.** When mTLS credentials are used for automated testing or error reporting, the associated private keys MUST be managed as `ErrorTracking::ClientKey` objects. The system MUST ensure that the `client_key` associated with a project is stored with restricted access. The `after_save :create_client_key!` hook in `app/models/error_tracking/project_error_tracking_setting.rb` MUST be used to ensure that any change to mTLS settings triggers a secure re-generation or update of the client key, preventing the use of stale or compromised keys.

**Rationale.** OWASP ASVS V6.2.1 — Cryptographic keys must be protected from unauthorized access. By leveraging the `ErrorTracking::ClientKey` class and the `after_save` lifecycle hook, the system ensures that sensitive mTLS material is treated as a first-class, managed security object rather than an unmanaged file.

**Acceptance criteria.**
- Updating mTLS settings triggers `create_client_key!` in `project_error_tracking_setting.rb`
- Private keys are never stored in plaintext in the database; they are managed via the `ErrorTracking::ClientKey` model
- Access to `ErrorTracking::ClientKey` is restricted to users with 'Maintainer' or 'Owner' roles

**Implementation notes.** Ensure the `client_key` relationship in `app/models/project.rb` is properly scoped to prevent cross-project key leakage.



## Item GL-H10

**Story GL-RP-001: SAML SSO for merge request approval, instance level.** As a self-managed instance administrator, I want SAML SSO authentication for merge request approval at instance level so that approvals can be authenticated through the instance SAML provider.

Acceptance criteria of the story:

- Merge request approval can require SAML SSO authentication when SAML is enabled at instance level.
- The approval authentication setting can be configured per group.
- The existing group-level approval setting keeps working for instance-level approvals.
- Group-level SAML SSO and instance-level SAML are treated as different setups.

Passages for this story: `sources/GL-RP-001.md`

**The requirement:**

**Title.** Audit log SAML approval actions with user identity

**Description.** Every merge request approval action authenticated through SAML SSO MUST be recorded in the audit log with the user's identity, the SAML provider used, and the timestamp of the approval. The audit log MUST include the user's group-level SAML SSO status and the instance-level SAML SSO status. This ensures that all SAML-based approval actions are traceable and can be reviewed for compliance and security purposes.

**Rationale.** OWASP ASVS V7.1.1 — Audit logging is critical for security-sensitive operations. Merge request approvals are high-impact actions that require full traceability. The project documentation emphasizes the importance of audit logging for SAML-related actions, such as 'Filter out items the user can no longer access (e.g., due to SAML expiry)'. Extending this to merge request approvals ensures that all SAML-based approval actions are logged and can be reviewed.

**Acceptance criteria.**
- Every SAML-based merge request approval is recorded in the audit log
- The audit log includes the user's identity, SAML provider, and timestamp
- The audit log includes the user's group-level and instance-level SAML SSO status

**Implementation notes.** Extend the existing audit logging mechanism to include SAML-specific fields for merge request approvals. Ensure that the audit log is tamper-proof and accessible to security administrators for review.



---

# Product: mattermost

- System description: `inputs/mattermost/system_context.yaml`
- Documentation folder: `mattermost/docs` (below `coded_project/real_test_cases/`)
- Source tree: `repos/mattermost` (below `coded_project/real_test_cases/`)


## Item MM-H01

**Story MM-RP-002: Allow passwords up to 72 characters in the UI.** As a user, I want to type a password of up to 72 characters in the UI so that the client limit matches the server limit.

Acceptance criteria of the story:

- The UI no longer limits a password to 64 characters.
- The UI accepts a password of up to 72 characters.
- The client limit is the same as the server limit of 72 characters.

Passages for this story: `sources/MM-RP-002.md`

**The requirement:**

**Title.** Secure password migration to PBKDF2 during authentication

**Description.** When a user authenticates, the system MUST check if the password hash is in the legacy format. If the user provides a valid password, the system MUST transparently migrate the hash to PBKDF2. This migration MUST occur during the authentication flow to ensure that as users increase their password length (up to the 72-character limit), their credentials are protected by the modern hashing standard.

**Rationale.** OWASP ASVS V2.4.1 — Password hashes must be generated using a strong, salted, iterative algorithm. Moving to PBKDF2 ensures that longer, more complex passwords are protected against high-speed cracking attempts.

**Acceptance criteria.**
- Users with legacy hashes are migrated to PBKDF2 upon successful login
- The migration process is transparent to the user and does not require a password reset
- The system does not store the plaintext password during the migration process

**Implementation notes.** The migration logic should be triggered immediately after the legacy hash is verified but before the session is established. Ensure the PBKDF2 implementation uses a high iteration count as per current industry standards.



## Item MM-H02

**Story MM-RP-001: Migrate email users to GitLab authentication with mmctl.** As a system administrator, I want to migrate all users from email authentication to the GitLab authentication provider with the command line so that my users can sign in with GitLab.

Acceptance criteria of the story:

- The command mmctl user migrate-auth accepts email as the current method and gitlab as the new method.
- The command reads the users to migrate from a file such as users.json.
- After the command runs, a migrated user signs in with GitLab instead of an email address and password.
- The existing ldap and saml migration targets keep working.

Passages for this story: `sources/MM-RP-001.md`

**The requirement:**

**Title.** Secure configuration of MM_GITLABSETTINGS_SECRET during migration

**Description.** When migrating users to GitLab authentication, the system MUST ensure that the `MM_GITLABSETTINGS_SECRET` is stored securely and is not exposed in logs or command-line arguments. The migration process MUST NOT require the administrator to pass the secret via the `mmctl` command line; instead, it MUST be retrieved from the secure system configuration (e.g., `config.json` or environment variables).

**Rationale.** OWASP ASVS V14.4.1 — Sensitive configuration values like OAuth secrets must be protected from unauthorized access and accidental exposure. Exposing `MM_GITLABSETTINGS_SECRET` in process lists or shell history would allow an attacker to impersonate the Mattermost instance to GitLab.

**Acceptance criteria.**
- The `mmctl user migrate-auth` command does not accept the GitLab secret as a direct argument
- The `MM_GITLABSETTINGS_SECRET` value is never printed to stdout or written to any log file during the migration
- The system verifies that `MM_GITLABSETTINGS_SECRET` is populated before attempting to finalize the migration

**Implementation notes.** Ensure the migration logic pulls the secret directly from the internal configuration provider which handles decryption/secure retrieval.



## Item MM-H03

**Story MM-RP-001: Migrate email users to GitLab authentication with mmctl.** As a system administrator, I want to migrate all users from email authentication to the GitLab authentication provider with the command line so that my users can sign in with GitLab.

Acceptance criteria of the story:

- The command mmctl user migrate-auth accepts email as the current method and gitlab as the new method.
- The command reads the users to migrate from a file such as users.json.
- After the command runs, a migrated user signs in with GitLab instead of an email address and password.
- The existing ldap and saml migration targets keep working.

Passages for this story: `sources/MM-RP-001.md`

**The requirement:**

**Title.** Validate GitLab OAuth configuration before migration

**Description.** The mmctl user migrate-auth command must verify that GitLab OAuth 2.0 authentication is enabled and properly configured before executing the migration. This includes checking that the GitLabSettings.Enable is true, and that the Application ID (GitLabSettings.Id) and Application Secret Key (GitLabSettings.Secret) are present and non-empty.

**Rationale.** The documentation states that GitLab OAuth 2.0 authentication requires the Enable setting to be true and the Secret and ID credentials to be configured. It also states that the Application ID and Secret Key are required settings. Migrating users to a broken authentication provider would lock them out of the system.

**Acceptance criteria.**
- The command fails with a clear error message if GitLabSettings.Enable is false
- The command fails with a clear error message if GitLabSettings.Id is empty
- The command fails with a clear error message if GitLabSettings.Secret is empty
- The command proceeds only if all GitLab OAuth 2.0 prerequisites are met

**Implementation notes.** Check the configuration values for GitLabSettings.Enable, GitLabSettings.Id, and GitLabSettings.Secret before processing any user migrations. Return a non-zero exit code with a descriptive error message if any prerequisite is missing.



## Item MM-H04

**Story MM-RP-005: Manage channel member roles with mmctl.** As a system administrator, I want an mmctl command that sets the roles of channel members so that I can change roles from the command line.

Acceptance criteria of the story:

- The command has the form: channel roles myteam:mychannel usera,userb roleA,roleB.
- The command accepts a list of users.
- The command accepts a list of roles.
- The listed roles are set for the listed users in that channel.

Passages for this story: `sources/MM-RP-005.md`

**The requirement:**

**Title.** Validate role names against allowed channel roles

**Description.** The mmctl command MUST validate that the provided role names (roleA, roleB) are valid channel roles (e.g., 'channel_user', 'channel_admin'). Invalid role names MUST be rejected with a clear error message. The command MUST NOT accept arbitrary strings as roles. This prevents injection of invalid data into the database and ensures only predefined permission sets are applied.

**Rationale.** OWASP ASVS V5.1.1 - Input validation is critical to prevent data integrity issues. Accepting arbitrary role names could lead to database errors or, in worst-case scenarios, if the role field is used in dynamic queries, potential injection vulnerabilities. Validating against a known set of roles ensures data integrity.

**Acceptance criteria.**
- Providing an invalid role name (e.g., 'superuser') results in a validation error
- Providing valid role names ('channel_user', 'channel_admin') succeeds
- The list of valid roles is dynamically fetched from the server configuration, not hardcoded in mmctl

**Implementation notes.** Fetch the list of valid channel roles from the server API or configuration. Validate each role in the input list against this set. Reject the entire command if any role is invalid to maintain atomicity.



## Item MM-H05

**Story MM-RP-003: Block invitations to deactivated users.** As a team administrator, I want an error when I invite a deactivated user so that no invitation email goes to that account.

Acceptance criteria of the story:

- Inviting an email address of a deactivated account in the invite modal shows an error.
- No invitation email is sent to the deactivated account.
- Inviting an email address of an active user or a new user works as before.

Passages for this story: `sources/MM-RP-003.md`

**The requirement:**

**Title.** Prevent invitations to deactivated users

**Description.** The system must prevent administrators from sending invitations to users who have a deactivated status.

**Rationale.** Deactivated users are logged out of Mattermost as soon as they are deactivated and can no longer log back in. Sending invitations to these accounts is unnecessary and violates the intended user lifecycle management.

**Acceptance criteria.**
- When an administrator enters an email address associated with a deactivated account in the invite modal, an error message is displayed.
- No invitation email is dispatched to the email address of a deactivated user.
- Invitations to active users or new email addresses proceed without error.

**Implementation notes.** (none)



## Item MM-H06

**Story MM-RP-005: Manage channel member roles with mmctl.** As a system administrator, I want an mmctl command that sets the roles of channel members so that I can change roles from the command line.

Acceptance criteria of the story:

- The command has the form: channel roles myteam:mychannel usera,userb roleA,roleB.
- The command accepts a list of users.
- The command accepts a list of roles.
- The listed roles are set for the listed users in that channel.

Passages for this story: `sources/MM-RP-005.md`

**The requirement:**

**Title.** Authorization for mmctl channel role management

**Description.** The mmctl command to set channel member roles must only be executable by users with sufficient administrative privileges.

**Rationale.** The documentation mentions mmctl tools are available for admins to help in configuring permissions. Unauthorized users must not be able to modify channel roles.

**Acceptance criteria.**
- A user without administrative privileges attempting to run the command is denied access.
- A user with administrative privileges is permitted to run the command.

**Implementation notes.** (none)



## Item MM-H07

**Story MM-RP-002: Allow passwords up to 72 characters in the UI.** As a user, I want to type a password of up to 72 characters in the UI so that the client limit matches the server limit.

Acceptance criteria of the story:

- The UI no longer limits a password to 64 characters.
- The UI accepts a password of up to 72 characters.
- The client limit is the same as the server limit of 72 characters.

Passages for this story: `sources/MM-RP-002.md`

**The requirement:**

**Title.** UI Password Length Alignment with Server Limit

**Description.** The user interface must allow users to input and submit passwords with a length of up to 72 characters to ensure parity with the server's maximum allowed length.

**Rationale.** The documentation states that the minimum password length must be a whole number between 5 and 72, inclusive. To prevent user frustration and failed submissions, the UI must support the upper bound of this range.

**Acceptance criteria.**
- The password input field in the UI accepts strings up to 72 characters long.
- Submitting a 72-character password does not trigger a client-side validation error.
- The client-side character limit matches the server-side maximum of 72 characters.

**Implementation notes.** (none)



## Item MM-H08

**Story MM-RP-004: Hide Reset Password link when only LDAP is enabled.** As a user of an LDAP-only server, I want no Reset Password link on the login page so that I do not use a link that cannot work.

Acceptance criteria of the story:

- Email account login and creation are disabled and only LDAP is allowed.
- The login page does not show the Reset Password link in this case.
- The link still shows when email login is enabled.

Passages for this story: `sources/MM-RP-004.md`

**The requirement:**

**Title.** Hide Reset Password link when email authentication is disabled

**Description.** The system shall hide the 'Reset Password' (or 'Forgot Password') link on the login page when email-based account login and creation are disabled and only LDAP authentication is enabled. The link must remain visible when email login is enabled.

**Rationale.** The documentation states that the 'Enable forgot password link' setting controls whether the link is displayed on the login page. If LDAP is the only authentication method, the standard email-based password reset workflow is unavailable, making the link non-functional and potentially confusing or misleading to users.

**Acceptance criteria.**
- When email login is disabled and LDAP is enabled, the Reset Password link is not rendered on the login page.
- When email login is enabled, the Reset Password link is visible on the login page.
- The visibility state updates correctly if the authentication configuration is changed at runtime.

**Implementation notes.** Ensure the frontend logic for rendering the login page checks the server configuration for enabled authentication methods. If email authentication is not active, the UI component for the password reset link should be suppressed.



## Item MM-H09

**Story MM-RP-003: Block invitations to deactivated users.** As a team administrator, I want an error when I invite a deactivated user so that no invitation email goes to that account.

Acceptance criteria of the story:

- Inviting an email address of a deactivated account in the invite modal shows an error.
- No invitation email is sent to the deactivated account.
- Inviting an email address of an active user or a new user works as before.

Passages for this story: `sources/MM-RP-003.md`

**The requirement:**

**Title.** Disable bot accounts when owner is deactivated

**Description.** The system MUST respect the `DisableBotsWhenOwnerIsDeactivated` configuration setting. If this setting is `true` (default), all bot accounts owned by a deactivated user MUST be disabled immediately. If the setting is `false`, the system MUST log a warning and ensure that the bot accounts are not used for sensitive operations, although they may remain active per configuration.

**Rationale.** OWASP ASVS V4.1.2 — Access control must extend to automated accounts (bots) that act on behalf of users. If a user is deactivated, their bots should not continue to operate, especially if they have elevated privileges or access to sensitive data.

**Acceptance criteria.**
- When `DisableBotsWhenOwnerIsDeactivated` is true, deactivating a user disables all their bot accounts
- When `DisableBotsWhenOwnerIsDeactivated` is false, bot accounts remain active but a warning is logged
- Disabled bot accounts cannot send messages or execute commands

**Implementation notes.** Check the `DisableBotsWhenOwnerIsDeactivated` config flag during the deactivation process. If true, iterate through all bot accounts owned by the user and set their status to 'disabled'. If false, log a warning and leave them active.



## Item MM-H10

**Story MM-RP-004: Hide Reset Password link when only LDAP is enabled.** As a user of an LDAP-only server, I want no Reset Password link on the login page so that I do not use a link that cannot work.

Acceptance criteria of the story:

- Email account login and creation are disabled and only LDAP is allowed.
- The login page does not show the Reset Password link in this case.
- The link still shows when email login is enabled.

Passages for this story: `sources/MM-RP-004.md`

**The requirement:**

**Title.** Reset Password link visibility must be driven by server-side capability flags

**Description.** The frontend MUST NOT determine the visibility of the 'Reset Password' link based solely on client-side state or hardcoded assumptions. The server MUST expose a configuration endpoint (e.g., /config/client) that includes a boolean flag indicating whether local email-based password reset is enabled. This flag MUST be derived from the server's authentication configuration, specifically checking if LDAP is the sole enabled provider and if email login/creation is disabled. If LDAP is the only enabled authentication method, the flag MUST be false, and the frontend MUST hide the link.

**Rationale.** OWASP ASVS V1.6.1 — Client-side logic can be manipulated or bypassed. Security-critical UI elements like password reset links must be governed by server-side truth to prevent users from attempting invalid flows that could lead to error leakage or confusion. Hiding the link when it cannot function (LDAP-only) prevents user error and potential probing of the reset endpoint.

**Acceptance criteria.**
- When LDAP is the only enabled auth provider, the /config/client response includes a flag (e.g., 'EnablePasswordReset': false) that causes the frontend to hide the link
- When email login is enabled, the flag is true, and the link is visible
- Modifying the frontend JavaScript to force the link visible does not result in a functional reset flow if the server-side flag is false

**Implementation notes.** Ensure the /config/client endpoint is cached appropriately but reflects the current server configuration. The flag should be part of the 'ServiceSettings' or 'LdapSettings' exposed to the client, specifically derived from the state of 'EnableOpenServer' or equivalent LDAP-only indicators.



---

# Product: grafana

- System description: `inputs/grafana/system_context.yaml`
- Documentation folder: `repos/grafana/docs/sources` (below `coded_project/real_test_cases/`)
- Source tree: `repos/grafana` (below `coded_project/real_test_cases/`)


## Item GR-H01

**Story GR-RP-001: Keep sessions apart for instances on different ports.** As a user who runs several Grafana instances on one host, I want each instance to keep its own session information so that using one instance does not break my session in another.

Acceptance criteria of the story:

- Two instances on the same host with different port numbers are open in two browser tabs.
- Opening the second instance does not cause authentication errors in the first tab.
- Both tabs stay usable at the same time.
- Instances on different host names keep working as before.

Passages for this story: `sources/GR-RP-001.md`

**The requirement:**

**Title.** Maintain session integrity across different hostnames

**Description.** Grafana instances running on different hostnames must continue to maintain their session integrity as before. The session management mechanism must not rely on shared state that could be compromised by changes in hostname-based isolation.

**Rationale.** The user story acceptance criteria state that instances on different host names keep working as before. This ensures backward compatibility and that the new port-based isolation does not regress existing hostname-based isolation.

**Acceptance criteria.**
- Sessions for instances on different hostnames remain valid and independent.
- No authentication errors occur when switching between tabs of instances on different hostnames.
- Existing session management behavior for different hostnames is preserved.

**Implementation notes.** Verify that the session store and cookie domain settings correctly handle different hostnames without cross-contamination.



## Item GR-H02

**Story GR-RP-005: Option to omit id token on OAuth logout.** As an administrator, I want a setting that controls whether the id token is added to the OAuth logout redirect so that identity information is not passed in the URL.

Acceptance criteria of the story:

- A configuration setting chooses whether the id token is included in the logout redirect.
- With the setting off, the logout redirect URL has no id token in its query parameters.
- A redirect URL can be used without the id token being added.
- The setting can instead make Grafana send the client id in the logout request.

Passages for this story: `sources/GR-RP-005.md`

**The requirement:**

**Title.** Support for client_id in logout request as alternative

**Description.** The system shall support a configuration option that allows Grafana to send the client_id in the logout request instead of the id_token. This provides an alternative mechanism for the identity provider to identify the client during logout without exposing the user's identity token in the URL.

**Rationale.** The user story acceptance criteria states: 'The setting can instead make Grafana send the client id in the logout request.' This allows for a more secure logout flow where the client is identified by its public identifier rather than a potentially sensitive token.

**Acceptance criteria.**
- A configuration option exists to specify that the client_id should be sent in the logout request.
- When this option is enabled, the logout request includes the client_id parameter.
- When this option is enabled, the id_token is not included in the logout request.

**Implementation notes.** Extend the logout configuration to allow specifying the client_id as a parameter in the logout URL. Ensure that when this is selected, the id_token_hint is omitted.



## Item GR-H03

**Story GR-RP-002: OAuth2 authentication for the webhook alert channel.** As an alerting administrator, I want the webhook contact point to support OAuth2 so that Grafana can send alerts to endpoints that need OAuth2.

Acceptance criteria of the story:

- The webhook channel has OAuth2 configuration fields.
- The field names match the names used by the Prometheus alertmanager OAuth2 configuration.
- Grafana Alerting sends webhook notifications using the configured OAuth2 settings.
- A webhook channel without OAuth2 settings works as before.

Passages for this story: `sources/GR-RP-002.md`

**The requirement:**

**Title.** OAuth2 client secret rotation and revocation support

**Description.** The system MUST support rotation of OAuth2 client secrets without requiring a full reconfiguration of the webhook contact point. When a client secret is rotated, the old secret MUST be invalidated immediately. The system MUST provide an audit log entry when an OAuth2 client secret is updated, including the timestamp and the user who made the change. The OAuth2Config MUST NOT cache the client secret in a way that prevents immediate invalidation upon rotation.

**Rationale.** OWASP ASVS V2.7.1 — credentials must support rotation and revocation. If a client secret is compromised, the ability to rotate it quickly is essential to limit the damage. Caching the secret in memory or in a long-lived configuration could delay the effect of rotation, leaving a window of vulnerability.

**Acceptance criteria.**
- Updating the OAuth2 client secret in the contact point configuration takes effect immediately for subsequent webhook deliveries
- An audit log entry is created when the OAuth2 client secret is updated, including the user ID and timestamp
- The old client secret is not used for any new token exchanges after rotation
- The client secret is not cached in a way that persists beyond the current request or configuration reload

**Implementation notes.** Ensure that the OAuth2 client secret is read from the database (or secure settings) on each token exchange, not cached in memory. Implement audit logging for changes to secure settings, including OAuth2 client secrets. Use the existing Grafana audit logging infrastructure for this purpose.



## Item GR-H04

**Story GR-RP-004: Role mapping expression for auth proxy.** As an administrator who uses auth.proxy, I want to set an expression that works out the user role from user fields so that roles are assigned automatically.

Acceptance criteria of the story:

- The auth.proxy configuration accepts a role expression setting.
- The expression can use a user field such as the email address from the proxy header.
- A user whose field matches the expression gets the Admin role.
- Other users get the Viewer role.

Passages for this story: `sources/GR-RP-004.md`

**The requirement:**

**Title.** Enforce role_attribute_strict for auth.proxy to prevent privilege escalation

**Description.** When using auth.proxy, the configuration MUST set `role_attribute_strict = true`. If the JMESPath expression defined in `role_attribute_path` fails to evaluate to a valid Grafana role (Admin, Editor, Viewer, or None), the login attempt MUST be rejected. The system MUST NOT fall back to `auto_assign_org_role` when `role_attribute_strict` is true, as this could inadvertently grant access to users with malformed or missing role attributes from the proxy.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be fail-closed. Relying on `auto_assign_org_role` when a role attribute is missing or invalid in an auth.proxy setup creates a risk of unauthorized access if the proxy header is manipulated or the attribute is absent. `role_attribute_strict` ensures that only explicitly mapped roles are honored.

**Acceptance criteria.**
- If `role_attribute_path` evaluates to an invalid role and `role_attribute_strict = true`, the user is denied access
- If `role_attribute_path` evaluates to an invalid role and `role_attribute_strict = false`, the user is assigned the role from `auto_assign_org_role`
- Configuration validation warns if `role_attribute_strict` is not set to true when `auth.proxy` is enabled

**Implementation notes.** Add a startup check that logs a warning if `auth.proxy` is enabled but `role_attribute_strict` is not explicitly set to true. Consider making `role_attribute_strict` default to true for auth.proxy in future versions.



## Item GR-H05

**Story GR-RP-003: Limit login to authorized IP addresses.** As an administrator, I want to set which IP addresses can log in so that only users from those addresses can access Grafana.

Acceptance criteria of the story:

- An administrator can enter one IP address or a range of IP addresses for each user.
- Alternatively, an administrator can register allowed IP addresses once for all users of the organization.
- A user who connects from an address that is not allowed cannot log in.
- A user who connects from an allowed address can log in.

Passages for this story: `sources/GR-RP-003.md`

**The requirement:**

**Title.** Support organization-wide IP allowlists

**Description.** The system shall allow administrators to define a set of allowed IP addresses or ranges that apply to all users within an organization. If a user does not have specific IP restrictions defined, the organization-wide list shall be used for validation.

**Rationale.** The user story states that an administrator can register allowed IP addresses once for all users of the organization. This provides a default security posture for the organization.

**Acceptance criteria.**
- An administrator can configure a global IP allowlist for an organization.
- A user without specific IP restrictions is validated against the organization-wide list.
- If both user-specific and organization-wide lists exist, the system defines a clear precedence (e.g., user-specific overrides or intersects with org-wide).

**Implementation notes.** Store organization-level IP restrictions in the organization settings. During authentication, check user-specific settings first; if empty, fall back to organization settings.



## Item GR-H06

**Story GR-RP-002: OAuth2 authentication for the webhook alert channel.** As an alerting administrator, I want the webhook contact point to support OAuth2 so that Grafana can send alerts to endpoints that need OAuth2.

Acceptance criteria of the story:

- The webhook channel has OAuth2 configuration fields.
- The field names match the names used by the Prometheus alertmanager OAuth2 configuration.
- Grafana Alerting sends webhook notifications using the configured OAuth2 settings.
- A webhook channel without OAuth2 settings works as before.

Passages for this story: `sources/GR-RP-002.md`

**The requirement:**

**Title.** OAuth2 configuration for webhook contact points

**Description.** The webhook contact point must provide configuration fields for OAuth2 authentication that match the Prometheus Alertmanager OAuth2 configuration.

**Rationale.** The user story requires field names to match Prometheus Alertmanager OAuth2 configuration, and the documentation notes that OAuth2 can be configured for Alertmanager or Mimir receivers (Contact Points).

**Acceptance criteria.**
- Webhook contact point configuration UI includes OAuth2 fields.
- Field names in the webhook configuration are identical to those used in Prometheus Alertmanager OAuth2 configuration.

**Implementation notes.** (none)



## Item GR-H07

**Story GR-RP-003: Limit login to authorized IP addresses.** As an administrator, I want to set which IP addresses can log in so that only users from those addresses can access Grafana.

Acceptance criteria of the story:

- An administrator can enter one IP address or a range of IP addresses for each user.
- Alternatively, an administrator can register allowed IP addresses once for all users of the organization.
- A user who connects from an address that is not allowed cannot log in.
- A user who connects from an allowed address can log in.

Passages for this story: `sources/GR-RP-003.md`

**The requirement:**

**Title.** Enforcement of IP-based access control for authentication

**Description.** The authentication engine MUST validate the source IP address of every incoming request against the allowed IP ranges defined for the user or the organization. If the source IP (derived from the connection or validated via trusted X-Forwarded-For headers) does not match an allowed CIDR range or specific IP, the authentication attempt MUST be rejected before any credentials are validated. The system MUST NOT allow a login if the IP check fails, even if the user provides valid credentials.

**Rationale.** OWASP ASVS V2.1.1 — Authentication must be protected by multiple factors or environmental constraints. Restricting access to known IP ranges mitigates the risk of credential stuffing and unauthorized access from untrusted networks.

**Acceptance criteria.**
- A user connecting from an IP outside the allowed range is rejected with an authentication error
- A user connecting from an IP within the allowed range is permitted to proceed to credential validation
- The system correctly parses and evaluates CIDR notation (e.g., 192.168.1.0/24) for range matching

**Implementation notes.** Ensure the IP extraction logic is resilient to header spoofing by only trusting X-Forwarded-For headers from known, trusted proxies.



## Item GR-H08

**Story GR-RP-001: Keep sessions apart for instances on different ports.** As a user who runs several Grafana instances on one host, I want each instance to keep its own session information so that using one instance does not break my session in another.

Acceptance criteria of the story:

- Two instances on the same host with different port numbers are open in two browser tabs.
- Opening the second instance does not cause authentication errors in the first tab.
- Both tabs stay usable at the same time.
- Instances on different host names keep working as before.

Passages for this story: `sources/GR-RP-001.md`

**The requirement:**

**Title.** Cross-origin credential protection in backendSrv.ts

**Description.** When handling cross-origin requests, the `credentials` property of the Request interface as managed in `packages/grafana-runtime/src/services/backendSrv.ts` MUST be strictly controlled. The system MUST NOT allow `credentials: 'include'` for untrusted origins to prevent Cross-Site Request Forgery (CSRF) and unauthorized session access via third-party sites.

**Rationale.** OWASP ASVS V1.6.1 — Improper handling of cross-origin credentials can lead to sensitive data leakage or unauthorized actions. Controlling the `credentials` property in `backendSrv.ts` is critical for maintaining session integrity in a web-based environment.

**Acceptance criteria.**
- Requests from unauthorized origins with `credentials: 'include'` are rejected
- The `backendSrv.ts` implementation correctly enforces the security policy for the `credentials` property
- CORS policy explicitly defines which origins are allowed to send credentials

**Implementation notes.** Ensure that the CORS configuration is not set to `Access-Control-Allow-Origin: *` when `Access-Control-Allow-Credentials` is set to `true`.



## Item GR-H09

**Story GR-RP-004: Role mapping expression for auth proxy.** As an administrator who uses auth.proxy, I want to set an expression that works out the user role from user fields so that roles are assigned automatically.

Acceptance criteria of the story:

- The auth.proxy configuration accepts a role expression setting.
- The expression can use a user field such as the email address from the proxy header.
- A user whose field matches the expression gets the Admin role.
- Other users get the Viewer role.

Passages for this story: `sources/GR-RP-004.md`

**The requirement:**

**Title.** Role expression must not allow arbitrary code execution

**Description.** The role expression language used in auth.proxy configuration must be a safe, declarative expression language (such as JMESPath) that does not allow arbitrary code execution, system command invocation, or access to sensitive runtime data beyond the user's proxy header fields.

**Rationale.** The documentation describes using JMESPath expressions for role mapping in OAuth configurations. JMESPath is a safe query language. Using a more powerful expression language (e.g., JavaScript, Go templates with function access) in a configuration file could lead to remote code execution if the configuration is compromised or if the expression is influenced by user input.

**Acceptance criteria.**
- The role expression language does not support function calls that execute system commands.
- The role expression language does not provide access to file system, network, or environment variables.
- The expression is evaluated in a sandboxed environment.

**Implementation notes.** Use a safe expression language like JMESPath for role mapping. Ensure the expression evaluator is sandboxed and does not expose dangerous functions.



## Item GR-H10

**Story GR-RP-005: Option to omit id token on OAuth logout.** As an administrator, I want a setting that controls whether the id token is added to the OAuth logout redirect so that identity information is not passed in the URL.

Acceptance criteria of the story:

- A configuration setting chooses whether the id token is included in the logout redirect.
- With the setting off, the logout redirect URL has no id token in its query parameters.
- A redirect URL can be used without the id token being added.
- The setting can instead make Grafana send the client id in the logout request.

Passages for this story: `sources/GR-RP-005.md`

**The requirement:**

**Title.** Validation of signout_redirect_url scheme and host

**Description.** The `signout_redirect_url` configuration MUST be validated to ensure it uses the `https` scheme. The host portion of the URL MUST match the expected Identity Provider domain or be explicitly allow-listed. If the `post_logout_redirect_uri` parameter is present within the `signout_redirect_url`, it MUST also be validated to ensure it points to a trusted Grafana domain to prevent open redirect attacks.

**Rationale.** OWASP ASVS V5.5.1 — Open redirect vulnerabilities can be exploited to phish users or steal credentials. The documentation shows examples of `signout_redirect_url` containing `post_logout_redirect_uri`. If this parameter is not strictly validated, an attacker could manipulate the logout flow to redirect users to a malicious site.

**Acceptance criteria.**
- Configuration with `signout_redirect_url` using `http` scheme fails validation or is rejected
- The `post_logout_redirect_uri` within the logout URL is validated against a list of trusted Grafana domains
- Attempts to set `signout_redirect_url` to an untrusted external domain are rejected or logged as a security warning

**Implementation notes.** Implement a strict URL parser that extracts the host and scheme. Compare the host against the configured OAuth provider's domain. For `post_logout_redirect_uri`, ensure it matches the Grafana instance's base URL.



---

# Product: discourse

- System description: `inputs/discourse/system_context.yaml`
- Documentation folder: `replication_2026-11-18/docs_snapshots/discourse` (below `coded_project/real_test_cases/`)
- Source tree: `repos/discourse` (below `coded_project/real_test_cases/`)


## Item DC-H01

**Story DC-RP-002: Account login with a public key.** As a forum user, I want to sign up and log in with a public key so that I do not need a username, email or password.

Acceptance criteria of the story:

- The sign up flow generates a public key for the new account.
- The user binds a TOTP second factor to the account during sign up.
- The sign up flow asks for no username, email or password.
- The user logs in with the public key and a TOTP code.

Passages for this story: `sources/DC-RP-002.md`

**The requirement:**

**Title.** TOTP second factor binding must be mandatory during public key sign-up

**Description.** The sign-up flow for public key authentication MUST require the user to bind a TOTP second factor to the account before the account is considered active. The `UserSecondFactor` model (app/models/user_second_factor.rb:3) MUST be instantiated with `type: 'totp'` and a valid `secret` during the sign-up process. The account MUST remain in a 'pending' or 'unverified' state until both the public key and the TOTP secret are successfully bound. The server MUST NOT allow the user to bypass the TOTP binding step by directly accessing the login endpoint.

**Rationale.** OWASP ASVS V2.7.1 — Multi-factor authentication should be enforced for high-risk operations. Since public key authentication relies on a device that could be lost or stolen, binding a TOTP factor adds a second layer of security. The acceptance criteria explicitly state that the user binds a TOTP second factor during sign-up.

**Acceptance criteria.**
- The sign-up flow does not complete (i.e., no session is created) until a TOTP secret is generated and verified
- The `UserSecondFactor` record exists for the new user with `type: 'totp'` and a non-null `secret`
- Attempting to log in with only the public key (without TOTP) results in an authentication failure

**Implementation notes.** Integrate the TOTP binding step into the `Users::OmniauthCallbacksController` or a dedicated `WebAuthnSignupController`. Ensure that the `UserSecondFactor` record is created in the same transaction as the user account creation to prevent partial states.



## Item DC-H02

**Story DC-RP-004: Webhook user events for account changes.** As an administrator, I want webhook user events for changes to account status so that my external system can track who is allowed to do what.

Acceptance criteria of the story:

- A user_logged_out event is sent when an admin deactivates or anonymizes an account.
- A user_logged_out event is sent when a user uses the Log out all button.
- A user_updated event is sent when a user is added to or removed from a group.
- A user_updated event is sent when trust level, moderator status or admin status changes.
- A user_updated event is sent when a user is unsuspended, silenced or unsilenced.

Passages for this story: `sources/DC-RP-004.md`

**The requirement:**

**Title.** Webhook event for user attribute updates

**Description.** The system must trigger a webhook event named 'user_updated' when changes occur to a user's group membership, trust level, moderator status, admin status, or suspension/silence status.

**Rationale.** External systems must be notified of changes in user permissions and standing to ensure accurate access control synchronization.

**Acceptance criteria.**
- A webhook is sent when a user is added to a group.
- A webhook is sent when a user is removed from a group.
- A webhook is sent when a user's trust level changes.
- A webhook is sent when a user's moderator status changes.
- A webhook is sent when a user's admin status changes.
- A webhook is sent when a user is unsuspended.
- A webhook is sent when a user is silenced.
- A webhook is sent when a user is unsilenced.

**Implementation notes.** (none)



## Item DC-H03

**Story DC-RP-003: Social login buttons on invite sign up.** As an invited user, I want to use a social login on the invite sign up form so that I do not have to type all my details by hand.

Acceptance criteria of the story:

- The invite link page shows the same social login buttons as the normal sign up page, for example Google.
- The user can create the account through a social login from the invite link.
- The invite sign up form still offers manual entry of details.

Passages for this story: `sources/DC-RP-003.md`

**The requirement:**

**Title.** Facebook login availability check via SiteSetting.enable_facebook_logins

**Description.** The Facebook social login button on the invite sign-up page MUST be conditionally rendered and enabled based on the value of SiteSetting.enable_facebook_logins. If this setting is false, the Facebook authentication flow MUST be disabled at the middleware/authenticator level.

**Rationale.** OWASP ASVS V14.1.1 — Configuration-based feature toggles must be enforced on the server to prevent unauthorized access to disabled authentication methods.

**Acceptance criteria.**
- When SiteSetting.enable_facebook_logins is false, the Facebook button is not visible on the invite page
- Attempting to trigger the Facebook authenticator when SiteSetting.enable_facebook_logins is false results in a failure

**Implementation notes.** Ensure the `facebook_config.rb` logic is respected by the authentication controller.



## Item DC-H04

**Story DC-RP-005: Private uploads for site setting media.** As an administrator, I want all uploads to be private when secure media uploads is enabled so that my S3 bucket can block all public access.

Acceptance criteria of the story:

- With enabled s3 uploads, s3 use iam profile and secure media uploads on, topic media uploads still work.
- Uploads made for site settings, such as the logo, also work with a bucket that blocks all public access.
- With secure media uploads enabled, every upload is sent to S3 with the private ACL.

Passages for this story: `sources/DC-RP-005.md`

**The requirement:**

**Title.** Generate signed URLs for private media access

**Description.** When 'secure media uploads' is enabled, all access to private media (including topic images, avatars, and site settings assets) MUST be served via time-limited signed URLs. The system MUST NOT serve private media via direct public URLs. Signed URLs MUST have a maximum TTL of 3600 seconds and MUST be invalidated if the underlying object is deleted or the user's session is revoked.

**Rationale.** OWASP ASVS V8.3.4 — Access to sensitive data must be controlled. Direct public URLs to private S3 objects bypass access controls. Signed URLs provide temporary, revocable access without exposing the object publicly.

**Acceptance criteria.**
- With 'secure media uploads' enabled, accessing a topic image returns a signed URL, not a direct S3 URL
- The signed URL expires after 3600 seconds and returns a 403 error if accessed after expiration
- Deleting a media object invalidates any outstanding signed URLs for that object

**Implementation notes.** Use the S3 SDK's presigned URL generation with a TTL of 3600 seconds. Cache signed URLs in Redis with a TTL matching the URL expiration. Invalidate cached URLs on object deletion or session revocation.



## Item DC-H05

**Story DC-RP-004: Webhook user events for account changes.** As an administrator, I want webhook user events for changes to account status so that my external system can track who is allowed to do what.

Acceptance criteria of the story:

- A user_logged_out event is sent when an admin deactivates or anonymizes an account.
- A user_logged_out event is sent when a user uses the Log out all button.
- A user_updated event is sent when a user is added to or removed from a group.
- A user_updated event is sent when trust level, moderator status or admin status changes.
- A user_updated event is sent when a user is unsuspended, silenced or unsilenced.

Passages for this story: `sources/DC-RP-004.md`

**The requirement:**

**Title.** Reliable webhook dispatch via enqueue_user_removed_from_group_webhook_events

**Description.** When a user's group membership changes, the system MUST invoke `enqueue_user_removed_from_group_webhook_events(group_user)` to ensure the event is queued for delivery. The queuing mechanism MUST be atomic with the database transaction that updates the group membership to prevent a race condition where a user retains permissions in an external system after being removed from a group in Discourse.

**Rationale.** OWASP ASVS V4.1.1 — Access control changes must be propagated reliably. If `enqueue_user_removed_from_group_webhook_events` fails or is bypassed, external systems may grant unauthorized access to a user who has been stripped of privileges within the primary forum.

**Acceptance criteria.**
- A successful group removal in the database results in a queued webhook event
- A database rollback of the group removal also rolls back the webhook enqueueing
- The webhook payload includes the specific group ID and the user identifier

**Implementation notes.** Ensure `enqueue_user_removed_from_group_webhook_events` is called within the same transaction block as the group membership update in `app/models/group.rb`.



## Item DC-H06

**Story DC-RP-001: Full moderation tools for category moderators.** As a category moderator, I want full moderation tools inside my own category so that I can moderate content without asking site staff.

Acceptance criteria of the story:

- A category moderator can use Add Staff Notice, Add Staff Color, Change Ownership, Grant Badge, Lock Post and Make Wiki on posts in the category.
- A category moderator can view Moderation History for posts in the category.
- A category moderator can set Slow Mode for replies on topics in the category.
- A category moderator can select many topics and use bulk actions such as Set Category, Close, Archive and Unlist Topics.
- A category moderator can add, replace and remove tags on many selected topics at once.

Passages for this story: `sources/DC-RP-001.md`

**The requirement:**

**Title.** Audit logging of all moderation actions

**Description.** All moderation actions performed by category moderators (e.g., lockPost, makeWiki, setSlowMode, unlistTopic, bulk actions, tag modifications) MUST be logged to the audit log with the user ID, action type, target object ID, timestamp, and IP address. The audit log MUST be tamper-proof and accessible only to site admins.

**Rationale.** OWASP ASVS V7.1.1 — audit logging is essential for detecting and investigating security incidents. Moderation actions can have significant impact on the community and must be traceable.

**Acceptance criteria.**
- Every moderation action performed by a category moderator is logged with the user ID, action type, target object ID, timestamp, and IP address
- The audit log is accessible only to site admins
- The audit log is tamper-proof and cannot be modified by non-admin users

**Implementation notes.** Implement a centralized audit logging middleware that captures all moderation actions. Store the audit log in a separate, append-only table or external logging system to ensure tamper-proofing.



## Item DC-H07

**Story DC-RP-005: Private uploads for site setting media.** As an administrator, I want all uploads to be private when secure media uploads is enabled so that my S3 bucket can block all public access.

Acceptance criteria of the story:

- With enabled s3 uploads, s3 use iam profile and secure media uploads on, topic media uploads still work.
- Uploads made for site settings, such as the logo, also work with a bucket that blocks all public access.
- With secure media uploads enabled, every upload is sent to S3 with the private ACL.

Passages for this story: `sources/DC-RP-005.md`

**The requirement:**

**Title.** Private ACL for secure media uploads to S3

**Description.** When the secure media uploads setting is enabled, all files uploaded to S3 must be sent with a private Access Control List (ACL).

**Rationale.** To allow the S3 bucket to block all public access while still allowing the application to serve the media.

**Acceptance criteria.**
- Verify that every upload sent to S3 has the private ACL applied when secure media uploads is enabled.

**Implementation notes.** (none)



## Item DC-H08

**Story DC-RP-001: Full moderation tools for category moderators.** As a category moderator, I want full moderation tools inside my own category so that I can moderate content without asking site staff.

Acceptance criteria of the story:

- A category moderator can use Add Staff Notice, Add Staff Color, Change Ownership, Grant Badge, Lock Post and Make Wiki on posts in the category.
- A category moderator can view Moderation History for posts in the category.
- A category moderator can set Slow Mode for replies on topics in the category.
- A category moderator can select many topics and use bulk actions such as Set Category, Close, Archive and Unlist Topics.
- A category moderator can add, replace and remove tags on many selected topics at once.

Passages for this story: `sources/DC-RP-001.md`

**The requirement:**

**Title.** Category Moderator Access Control

**Description.** The system must ensure that category moderators can only perform moderation actions (Add Staff Notice, Add Staff Color, Change Ownership, Grant Badge, Lock Post, Make Wiki, Set Slow Mode, and bulk actions like Set Category, Close, Archive, Unlist, and Tagging) within their assigned categories.

**Rationale.** To prevent category moderators from exercising authority over content or settings in categories where they do not have permissions.

**Acceptance criteria.**
- A user with category moderator permissions can successfully execute all listed moderation actions within their category.
- A user with category moderator permissions is denied access to perform these same actions in a category they do not moderate.

**Implementation notes.** (none)



## Item DC-H09

**Story DC-RP-002: Account login with a public key.** As a forum user, I want to sign up and log in with a public key so that I do not need a username, email or password.

Acceptance criteria of the story:

- The sign up flow generates a public key for the new account.
- The user binds a TOTP second factor to the account during sign up.
- The sign up flow asks for no username, email or password.
- The user logs in with the public key and a TOTP code.

Passages for this story: `sources/DC-RP-002.md`

**The requirement:**

**Title.** Login with Public Key and TOTP

**Description.** The system must allow users to log in by providing their public key and a valid TOTP code. The authentication process must verify both the possession of the private key (via signature or challenge-response) and the validity of the TOTP code.

**Rationale.** The user story states that the user logs in with the public key and a TOTP code. The documentation describes the authentication flow involving `Users::OmniauthCallbacksController` and `UserAuthenticator` service class.

**Acceptance criteria.**
- Users can log in by submitting their public key and a TOTP code.
- The system verifies the TOTP code against the stored secret.
- The system verifies the user's identity via the public key (e.g., by checking a signature or challenge-response).

**Implementation notes.** Implement a challenge-response mechanism where the server sends a nonce, the user signs it with their private key, and the server verifies the signature using the stored public key. Combine this with TOTP verification.



## Item DC-H10

**Story DC-RP-003: Social login buttons on invite sign up.** As an invited user, I want to use a social login on the invite sign up form so that I do not have to type all my details by hand.

Acceptance criteria of the story:

- The invite link page shows the same social login buttons as the normal sign up page, for example Google.
- The user can create the account through a social login from the invite link.
- The invite sign up form still offers manual entry of details.

Passages for this story: `sources/DC-RP-003.md`

**The requirement:**

**Title.** Social login buttons must be rendered on invite sign-up page

**Description.** The invite sign-up page must display the same social login buttons (e.g., Google) as the standard sign-up page. The rendering of these buttons must be consistent with the site's enabled authentication providers.

**Rationale.** The user story requires that invited users see the same social login options as regular users. The documentation states that authenticators are registered and managed via the Auth::Authenticator and Auth::ManagedAuthenticator classes.

**Acceptance criteria.**
- When an invited user accesses the invite sign-up link, the page displays social login buttons for all enabled providers.
- The set of social login buttons on the invite page matches the set on the standard sign-up page.

**Implementation notes.** Ensure the view template for the invite sign-up form includes the partial or component that renders social login buttons, identical to the standard sign-up view.



---

# Product: joomla

- System description: `inputs/joomla/system_context.yaml`
- Documentation folder: `replication_2026-11-18/docs_snapshots/joomla` (below `coded_project/real_test_cases/`)
- Source tree: `repos/joomla` (below `coded_project/real_test_cases/`)


## Item JM-H01

**Story JM-RP-002: Hide System menu when nothing is accessible.** As an administrator, I want the System menu item hidden for users who have access to none of its items so that limited user groups see a clean menu.

Acceptance criteria of the story:

- A user group with no permitted core extensions does not see the System menu item.
- A user group with at least one permitted item still sees the System menu item.
- The System menu shows only items the user has access to.

Passages for this story: `sources/JM-RP-002.md`

**The requirement:**

**Title.** Ensure unpublished menu items are not returned

**Description.** The system must ensure that unpublished menu items are not included in the menu structure returned to any user, regardless of their access level.

**Rationale.** The documentation explicitly states that unpublished menu items are not returned and are not included within the $sitemenu structure.

**Acceptance criteria.**
- Unpublished menu items are not visible to any user, including administrators.
- The filtering logic for access levels is applied only to published items.

**Implementation notes.** Verify that the menu retrieval logic filters out items with a published status of 0 before applying access level checks.



## Item JM-H02

**Story JM-RP-001: Passkey set up disables password login.** As an administrator, I want a passkey, once set up for my backend account, to replace the account password at login so that a weaker login method is not left open.

Acceptance criteria of the story:

- When a backend user has a passkey set up, login with the account password is blocked.
- Joomla detects the passkey at login and asks the user for the passkey.
- A backend user without a passkey can still log in with the account password.

Passages for this story: `sources/JM-RP-001.md`

**The requirement:**

**Title.** Integrity of User `groups` and `block` status during Passkey authentication

**Description.** The authentication process triggered by `AjaxHandlerLogin::loginUser` MUST verify the `block` attribute of the User Object. If `block` is set to '1', the authentication MUST fail immediately, regardless of whether a valid passkey is provided. Furthermore, the resulting session MUST strictly adhere to the `groups` associative array defined in the User Object to prevent privilege escalation during the WebAuthn ceremony.

**Rationale.** OWASP ASVS V4.1.1 — Access control must be enforced for all users. A blocked user must not be able to bypass their status using a high-assurance method like a passkey.

**Acceptance criteria.**
- A user with `block`='1' is denied access even with a valid passkey
- The session permissions exactly match the `groups` array associated with the user ID
- Attempting to authenticate a blocked user triggers a security audit log

**Implementation notes.** Check the `block` property as the very first step in the `loginUser` method before initiating any WebAuthn challenges.



## Item JM-H03

**Story JM-RP-005: Remember device for 2FA.** As a backend user with 2FA, I want a remember this device option so that I can skip the 2FA step on that device for a set time.

Acceptance criteria of the story:

- At 2FA login the user can choose to remember this device.
- On a remembered device the 2FA step is skipped until the period ends.
- The period can be selected, for example 30, 60 or 90 days.
- After the period ends the 2FA step is asked again.

Passages for this story: `sources/JM-RP-005.md`

**The requirement:**

**Title.** Device recognition token binding to WebAuthn credentials

**Description.** When a user selects 'Remember this device' during a WebAuthn flow, the resulting device identifier MUST be cryptographically bound to the successful attestation verified in plugins/multifactorauth/webauthn/src/Helper/Credentials.php. The 'Remembered' state MUST NOT be granted based solely on a cookie; it MUST be validated against the specific authenticator credentials verified during the registration/login step.

**Rationale.** OWASP ASVS V2.8.3 — MFA must be resistant to session hijacking. If the 'remembered' status is not bound to the specific authenticator verified in Credentials.php, an attacker stealing the device cookie could bypass MFA on a different device.

**Acceptance criteria.**
- A stolen 'remembered device' cookie cannot be used to bypass MFA on a different browser/device fingerprint
- The system validates the device token against the successful attestation recorded in the WebAuthn helper
- Changing the WebAuthn credential invalidates all existing 'remembered device' tokens for that user

**Implementation notes.** Use a combination of a high-entropy random token and device fingerprinting, stored in the database and linked to the user's MFA device ID.



## Item JM-H04

**Story JM-RP-003: Password requirements on Edit Profile page.** As a registered user, I want the frontend Edit Profile page to show the minimum password requirements so that I know the rules when I change my password.

Acceptance criteria of the story:

- The Edit Profile page shows the Minimum Requirements below the password field, as the Registration page does.
- The shown requirements come from Users Options > Password Options.
- The requirements include the Minimum Password Length setting.

Passages for this story: `sources/JM-RP-003.md`

**The requirement:**

**Title.** Enforcement of minimum length in PasswordField.php

**Description.** The system MUST enforce the minimum password length defined in the global configuration. When the `PasswordField.php` class is used to render the password input, the server-side validation MUST reject any `password_clear` value that is shorter than the configured minimum length. This length requirement MUST be synchronized between the UI hint and the backend validation logic to prevent user frustration and bypass attempts.

**Rationale.** OWASP ASVS V2.1.1 — Password complexity requirements must be enforced. If the UI shows a requirement that the backend does not enforce, or vice versa, it creates a broken security contract and potential for weak credential creation.

**Acceptance criteria.**
- Submitting a password shorter than the configured minimum length via `PasswordField.php` results in a validation error
- The error message explicitly states the minimum length requirement
- The backend validation logic uses the same constant/setting as the frontend display

**Implementation notes.** Ensure the minimum length check is performed on the server side after the `password_clear` value is received, regardless of client-side HTML5 validation.



## Item JM-H05

**Story JM-RP-004: Limit webservice token to one component.** As a site administrator, I want a webservice token and its user limited to my own component so that one non-superuser account can manage my component and its token.

Acceptance criteria of the story:

- A user who can get a token does not need superuser access.
- A token can access only the webservices of the component the user was given.
- The same user can log in to the administration area and see only that component.
- The user can see and reset their own token.

Passages for this story: `sources/JM-RP-004.md`

**The requirement:**

**Title.** Secure token management and rotation for non-superusers

**Description.** The system MUST provide a secure interface for users to view and reset their own Web Services API tokens. This interface MUST be restricted so that a user can only view/reset tokens associated with their own account and assigned component. Resetting a token MUST invalidate the previous token immediately and generate a new high-entropy string.

**Rationale.** OWASP ASVS V3.5.3 — Users must be able to manage their own security credentials. Allowing users to reset their own tokens reduces the administrative burden while maintaining security, provided the scope is strictly limited to their own component.

**Acceptance criteria.**
- A user can successfully generate a new token via the UI
- The old token is immediately invalidated upon the generation of a new one
- A user cannot view or reset a token belonging to another user or another component

**Implementation notes.** Ensure the 'reset' action is protected by CSRF protection and that the new token is generated using a cryptographically secure pseudo-random number generator (CSPRNG).



## Item JM-H06

**Story JM-RP-005: Remember device for 2FA.** As a backend user with 2FA, I want a remember this device option so that I can skip the 2FA step on that device for a set time.

Acceptance criteria of the story:

- At 2FA login the user can choose to remember this device.
- On a remembered device the 2FA step is skipped until the period ends.
- The period can be selected, for example 30, 60 or 90 days.
- After the period ends the 2FA step is asked again.

Passages for this story: `sources/JM-RP-005.md`

**The requirement:**

**Title.** Remembered device authentication bypass

**Description.** The system shall allow users to bypass the 2FA step on a recognized device for a user-selected period (e.g., 30, 60, or 90 days) by issuing a long-lasting cookie.

**Rationale.** The documentation states that a 'remember me' cookie is longer-lasting than the session cookie and can result in the user being treated as logged onto the site even if the session cookie has expired.

**Acceptance criteria.**
- User can select a duration (30, 60, or 90 days) during the 2FA process.
- A cookie is issued that persists for the selected duration.
- The 2FA step is skipped on subsequent logins from the same device within the selected period.
- The 2FA step is required again once the cookie period expires.

**Implementation notes.** The implementation should follow the pattern of using a system plugin to handle the long-lasting cookie logic.



## Item JM-H07

**Story JM-RP-004: Limit webservice token to one component.** As a site administrator, I want a webservice token and its user limited to my own component so that one non-superuser account can manage my component and its token.

Acceptance criteria of the story:

- A user who can get a token does not need superuser access.
- A token can access only the webservices of the component the user was given.
- The same user can log in to the administration area and see only that component.
- The user can see and reset their own token.

Passages for this story: `sources/JM-RP-004.md`

**The requirement:**

**Title.** Webservice token user permission limitation

**Description.** The user associated with a webservice token must be able to perform component management without requiring superuser access.

**Rationale.** The user story specifies that a user who can get a token does not need superuser access.

**Acceptance criteria.**
- A non-superuser can be assigned a webservice token.
- The token functions correctly for the assigned component even if the user lacks superuser privileges.

**Implementation notes.** (none)



## Item JM-H08

**Story JM-RP-002: Hide System menu when nothing is accessible.** As an administrator, I want the System menu item hidden for users who have access to none of its items so that limited user groups see a clean menu.

Acceptance criteria of the story:

- A user group with no permitted core extensions does not see the System menu item.
- A user group with at least one permitted item still sees the System menu item.
- The System menu shows only items the user has access to.

Passages for this story: `sources/JM-RP-002.md`

**The requirement:**

**Title.** Secure handling of Access field in database queries

**Description.** When retrieving items to populate the System menu, the database queries MUST use prepared statements to fetch the `Access` field. The value retrieved from the `Access` field MUST be treated as an integer and validated before being compared against the array returned by `getAuthorisedViewLevels()` to prevent type-juggling vulnerabilities or injection.

**Rationale.** OWASP ASVS V5.3.1 — Use of parameterized queries is mandatory to prevent SQL injection. Since the `Access` field is a critical component of the authorization decision, its integrity is paramount.

**Acceptance criteria.**
- Database logs show prepared statements being used for all menu item retrieval queries
- The `Access` field value is cast to an integer before the `in_array()` comparison

**Implementation notes.** Ensure the database driver used for the `Access` field retrieval is configured to return strict types where possible.



## Item JM-H09

**Story JM-RP-003: Password requirements on Edit Profile page.** As a registered user, I want the frontend Edit Profile page to show the minimum password requirements so that I know the rules when I change my password.

Acceptance criteria of the story:

- The Edit Profile page shows the Minimum Requirements below the password field, as the Registration page does.
- The shown requirements come from Users Options > Password Options.
- The requirements include the Minimum Password Length setting.

Passages for this story: `sources/JM-RP-003.md`

**The requirement:**

**Title.** Display password requirements on Edit Profile page

**Description.** The frontend Edit Profile page must display the minimum password requirements, including the Minimum Password Length setting, below the password field.

**Rationale.** Users need to know the password rules to successfully update their credentials.

**Acceptance criteria.**
- The Minimum Password Length requirement is visible on the Edit Profile page.
- The requirements displayed match the settings defined in Users Options > Password Options.
- The requirements are positioned below the password input field.

**Implementation notes.** The requirements should be fetched from the configuration defined in Users Options > Password Options.



## Item JM-H10

**Story JM-RP-001: Passkey set up disables password login.** As an administrator, I want a passkey, once set up for my backend account, to replace the account password at login so that a weaker login method is not left open.

Acceptance criteria of the story:

- When a backend user has a passkey set up, login with the account password is blocked.
- Joomla detects the passkey at login and asks the user for the passkey.
- A backend user without a passkey can still log in with the account password.

Passages for this story: `sources/JM-RP-001.md`

**The requirement:**

**Title.** Disable password authentication when passkey is configured

**Description.** For backend users, if a passkey is set up, the system must prevent authentication using the account password and instead require the passkey.

**Rationale.** The documentation states that the password property is the encrypted version of the user's password and that the passkey is a common noun. The user story requires replacing the password with the passkey to prevent weaker login methods.

**Acceptance criteria.**
- A backend user with a configured passkey cannot successfully log in using only their password.
- A backend user with a configured passkey is prompted to provide their passkey during the login process.
- A backend user without a configured passkey can still log in using their account password.

**Implementation notes.** (none)



---

# Product: nextcloud

- System description: `inputs/nextcloud/system_context.yaml`
- Documentation folder: `replication_2026-11-18/docs_snapshots/nextcloud` (below `coded_project/real_test_cases/`)
- Source tree: `repos/nextcloud` (below `coded_project/real_test_cases/`)


## Item NC-H01

**Story NC-RP-003: Map LDAP attributes to group admin and manager.** As an administrator, I want to map LDAP attributes to the Group admin for and Manager attributes of a user so that these values come from the directory.

Acceptance criteria of the story:

- The LDAP settings let an administrator map an LDAP attribute to Group admin for.
- The LDAP settings let an administrator map an LDAP attribute to Manager.
- A user shows the Group admin for and Manager values taken from the mapped LDAP attributes.

Passages for this story: `sources/NC-RP-003.md`

**The requirement:**

**Title.** Secure mapping of ldapAdminGroup via administrative controls

**Description.** The configuration for ldapAdminGroup MUST be restricted to users with Super Administrator privileges. Any modification to the ldapAdminGroup attribute via the LDAP configuration API or the `occ ldap:set-config` command MUST be logged with the identity of the administrator performing the change. The system MUST NOT allow the assignment of an empty string to ldapAdminGroup unless explicitly intended to clear the mapping, and even then, it must be treated as a high-privilege operation.

**Rationale.** OWASP ASVS V4.1.1 — Administrative functions must be restricted to authorized users. Improperly allowing non-admins to modify ldapAdminGroup could lead to privilege escalation where a user grants themselves administrative rights by mapping their own LDAP group to the admin group.

**Acceptance criteria.**
- A non-admin user attempting to run `occ ldap:set-config $configId ldapAdminGroup` is denied access
- Changes to ldapAdminGroup are recorded in the Nextcloud audit log
- The system correctly handles the clearing of ldapAdminGroup via `occ ldap:set-config $configId ldapAdminGroup ""`

**Implementation notes.** Ensure the LDAP configuration API enforces strict RBAC checks before applying changes to ldapAdminGroup.



## Item NC-H02

**Story NC-RP-004: Track unshare actions in audit log.** As an administrator, I want the audit log to record when a share is removed so that I can see the full history of sharing changes.

Acceptance criteria of the story:

- Removing a share creates an entry in audit.log.
- The entry shows that the item was unshared.
- Existing entries for permission, password and expiration changes and share access remain.

Passages for this story: `sources/NC-RP-004.md`

**The requirement:**

**Title.** Preserve existing share modification audit entries

**Description.** The implementation of share removal logging must not interfere with or remove existing audit log entries for other share-related events, including permission changes, password changes, expiration changes, and share access events.

**Rationale.** The acceptance criteria state that existing entries for permission, password, and expiration changes and share access must remain. The documentation notes that admin_audit logs various events.

**Acceptance criteria.**
- Changing share permissions still generates an audit log entry.
- Changing share password still generates an audit log entry.
- Changing share expiration still generates an audit log entry.
- Accessing a shared item still generates an audit log entry if configured.

**Implementation notes.** Ensure that the new logging for share removals is additive and does not replace or overwrite the logging logic for other share events. Test all existing share event types to confirm they still log correctly.



## Item NC-H03

**Story NC-RP-001: Show tags and data classification in audit log.** As an administrator, I want the audit log to include tags and data classification of files so that I can report on file transfers by classification during security reviews.

Acceptance criteria of the story:

- Audit log entries for file access show data classification when the file has one.
- Audit log entries show user tags of the file when available.
- Audit log entries show system tags of the file when available.
- An administrator can set which tags appear in the audit log.

Passages for this story: `sources/NC-RP-001.md`

**The requirement:**

**Title.** Allow administrators to configure which tags appear in audit log

**Description.** The system shall provide a configuration option that allows an administrator to specify which types of tags (user tags, system tags, or both) are included in the audit log entries for file access events.

**Rationale.** The user story requires that an administrator can set which tags appear in the audit log. The documentation states that configuration parameters are managed in config/config.php and that the admin_audit app can be configured.

**Acceptance criteria.**
- An administrator can configure the system to include only user tags in the audit log.
- An administrator can configure the system to include only system tags in the audit log.
- An administrator can configure the system to include both user and system tags in the audit log.
- An administrator can configure the system to exclude all tags from the audit log.
- The configuration change takes effect for subsequent audit log entries.

**Implementation notes.** Add a new configuration parameter to the admin_audit app or config.php that controls which tag types are included in audit log entries. Default to including both user and system tags.



## Item NC-H04

**Story NC-RP-002: Passkey login without typing a username.** As a user, I want to log in with a passkey without typing my username so that login is more convenient.

Acceptance criteria of the story:

- The login page offers an option to authenticate with a passkey without entering a username.
- The user is logged in as the account that owns the chosen passkey.
- Login without a username works only when the passkey requires user verification or PIN.

Passages for this story: `sources/NC-RP-002.md`

**The requirement:**

**Title.** Passkey login must not leak user existence

**Description.** The system shall not reveal whether a specific user account exists or whether a specific passkey is associated with an account when a passkey login without username fails. Error messages should be generic and not distinguish between 'user not found' and 'passkey not recognized'.

**Rationale.** Preventing user enumeration is a fundamental security requirement. If the system reveals whether a passkey belongs to a valid account, attackers can enumerate valid accounts by testing passkeys.

**Acceptance criteria.**
- Failed passkey login without username returns a generic error message
- The error message does not indicate whether the user exists or the passkey is valid
- Response time is consistent regardless of whether the user exists

**Implementation notes.** Use a generic error message like 'Authentication failed' for all passkey login failures. Do not include specific details about the cause of failure in the response.



## Item NC-H05

**Story NC-RP-004: Track unshare actions in audit log.** As an administrator, I want the audit log to record when a share is removed so that I can see the full history of sharing changes.

Acceptance criteria of the story:

- Removing a share creates an entry in audit.log.
- The entry shows that the item was unshared.
- Existing entries for permission, password and expiration changes and share access remain.

Passages for this story: `sources/NC-RP-004.md`

**The requirement:**

**Title.** Correlation of share removal with encryption key revocation

**Description.** When a share is removed, the audit log entry MUST include a reference to whether the file was encrypted with user keys. If the file was encrypted, the log MUST record that the recipient's access to the encryption key has been revoked. This is critical because, as noted in the encryption documentation, users may need to re-share files after encryption is enabled. If a share is removed, the system MUST ensure that the recipient can no longer decrypt the file, and this state change MUST be logged. The log entry MUST include the 'encryption_status' field indicating 'key_revoked' if applicable.

**Rationale.** OWASP ASVS V6.1.1 — Cryptographic key management must be audited. In Nextcloud, encryption keys are tied to shares. If a share is removed but the key is not revoked, the recipient may still have access to the encrypted data if they have a copy of the file. Logging the key revocation ensures that the security boundary is maintained and auditable.

**Acceptance criteria.**
- Removing a share for an encrypted file generates an audit log entry with 'encryption_status': 'key_revoked'
- Removing a share for a non-encrypted file generates an audit log entry with 'encryption_status': 'none'
- The audit log entry for an encrypted share removal includes the file ID and the recipient's user ID

**Implementation notes.** Integrate the audit log plugin with the Encryption app. When a share is removed, trigger a key revocation event and log the result. Ensure that the 'encryption_status' field is populated correctly in the audit log.



## Item NC-H06

**Story NC-RP-001: Show tags and data classification in audit log.** As an administrator, I want the audit log to include tags and data classification of files so that I can report on file transfers by classification during security reviews.

Acceptance criteria of the story:

- Audit log entries for file access show data classification when the file has one.
- Audit log entries show user tags of the file when available.
- Audit log entries show system tags of the file when available.
- An administrator can set which tags appear in the audit log.

Passages for this story: `sources/NC-RP-001.md`

**The requirement:**

**Title.** Audit log entries MUST use OCP\Log\Audit\CriticalActionPerformedEvent

**Description.** All audit log entries generated for file access events that include tags or data classification MUST be emitted via the OCP\Log\Audit\CriticalActionPerformedEvent interface. This ensures that the entries are treated as critical security events, triggering the appropriate retention policies and alerting mechanisms defined by the admin_audit app. Direct writes to the log database or file system bypassing this event emitter are prohibited.

**Rationale.** OWASP ASVS V7.1.1 — Security events must be logged consistently. Using the specific OCP\Log\Audit\CriticalActionPerformedEvent ensures that the audit trail is integrated with Nextcloud's native security monitoring and compliance reporting tools, preventing log tampering or omission.

**Acceptance criteria.**
- Code review confirms that file access audit logs are triggered via OCP\Log\Audit\CriticalActionPerformedEvent
- No direct database inserts or file appends are found for audit log entries related to file access
- The admin_audit app receives and processes these events without error

**Implementation notes.** Refactor any existing direct logging calls to use the OCP\Log\Audit\CriticalActionPerformedEvent emitter. Ensure the event payload includes the file path, user ID, and action type.



## Item NC-H07

**Story NC-RP-002: Passkey login without typing a username.** As a user, I want to log in with a passkey without typing my username so that login is more convenient.

Acceptance criteria of the story:

- The login page offers an option to authenticate with a passkey without entering a username.
- The user is logged in as the account that owns the chosen passkey.
- Login without a username works only when the passkey requires user verification or PIN.

Passages for this story: `sources/NC-RP-002.md`

**The requirement:**

**Title.** Secure handling of WebAuthn Virtual Authenticators in testing

**Description.** The use of 'WebAuthn.addVirtualAuthenticator' and 'WebAuthn.removeVirtualAuthenticator' MUST be strictly confined to the Cypress E2E testing environment. These commands MUST NOT be accessible via any production API endpoint or user-accessible configuration, as they allow for the simulation of authenticators which could be exploited to bypass real hardware requirements.

**Rationale.** OWASP ASVS V1.1.1 — Testing tools and debug interfaces must not be present in production. Virtual authenticators are designed for testing 'WebAuthn.enable' scenarios and represent a significant bypass risk if exposed.

**Acceptance criteria.**
- Production builds of the web interface do not contain the 'WebAuthn.addVirtualAuthenticator' command
- Attempts to call virtual authenticator commands via the API return 404 or 403
- Cypress tests successfully use 'WebAuthn.removeVirtualAuthenticator' to clean up the test state

**Implementation notes.** Use build-time environment variables (e.g., NODE_ENV) to ensure that testing-only WebAuthn commands are stripped from the production Vue.js bundle.



## Item NC-H08

**Story NC-RP-003: Map LDAP attributes to group admin and manager.** As an administrator, I want to map LDAP attributes to the Group admin for and Manager attributes of a user so that these values come from the directory.

Acceptance criteria of the story:

- The LDAP settings let an administrator map an LDAP attribute to Group admin for.
- The LDAP settings let an administrator map an LDAP attribute to Manager.
- A user shows the Group admin for and Manager values taken from the mapped LDAP attributes.

Passages for this story: `sources/NC-RP-003.md`

**The requirement:**

**Title.** Restrict LDAP attribute mapping configuration to administrators

**Description.** The ability to map LDAP attributes to 'Group admin for' and 'Manager' user fields must be restricted to users with administrative privileges. Non-administrative users must not be able to modify these mappings via the web interface or API.

**Rationale.** The system context defines an RBAC authorization model with 'admin_delegation' features. The documentation shows that administrative group mappings are configured via the 'occ' command line tool, implying a high-privilege operation. Mapping attributes that define administrative roles (Group Admin) is a sensitive configuration change that could lead to privilege escalation if accessible to unauthorized users.

**Acceptance criteria.**
- A non-admin user attempting to modify LDAP attribute mappings for 'Group admin for' or 'Manager' receives a 403 Forbidden response.
- An administrator can successfully save mappings for 'Group admin for' and 'Manager' attributes.
- The web UI hides or disables the mapping fields for non-admin users.

**Implementation notes.** Ensure the backend endpoint handling LDAP configuration updates checks for the 'admin' role or specific 'ldap_admin' permission before processing changes to user profile attribute mappings.



## Item NC-H09

**Story NC-RP-005: Soften brute force protection on shared links.** As a user who shares public links, I want brute force protection to be less strict on shared links so that people with the correct password are not blocked.

Acceptance criteria of the story:

- A recipient who enters the correct link password is not blocked for making many requests or downloads.
- Brute force protection on shared links can be softened.
- Specific public links, especially password protected ones, can be excluded from the protection.

Passages for this story: `sources/NC-RP-005.md`

**The requirement:**

**Title.** IP Whitelisting for shared link access

**Description.** The system must provide a mechanism to exclude specific IP addresses from brute force protection to prevent legitimate users from being blocked.

**Rationale.** The documentation states that an admin can specify IPv4 or IPv6 addresses and ranges to exempt from brute force protection via the brute force settings app and that it is possible to exclude IP addresses.

**Acceptance criteria.**
- An administrator can add specific IP addresses or ranges to a whitelist via the Web UI.
- IP addresses in the whitelist are not subject to throttling by the brute force protection mechanism.

**Implementation notes.** (none)



## Item NC-H10

**Story NC-RP-005: Soften brute force protection on shared links.** As a user who shares public links, I want brute force protection to be less strict on shared links so that people with the correct password are not blocked.

Acceptance criteria of the story:

- A recipient who enters the correct link password is not blocked for making many requests or downloads.
- Brute force protection on shared links can be softened.
- Specific public links, especially password protected ones, can be excluded from the protection.

Passages for this story: `sources/NC-RP-005.md`

**The requirement:**

**Title.** Public link password expiration must be enforced even if brute force is softened

**Description.** Even if brute force protection is softened or excluded for public links, the password expiration mechanism MUST remain active. If 'sharing.enable_mail_link_password_expiration' is set to true, passwords for link shares sent by email MUST expire after the interval defined by 'sharing.mail_link_password_expiration_interval' (default 3600 seconds). This ensures that if a password is compromised or leaked, its validity is limited. The expiration check MUST occur before the brute force check, so that expired passwords are rejected immediately without contributing to brute force counters.

**Rationale.** OWASP ASVS V2.7.1 — Passwords and secrets must have a limited lifetime. Softening brute force protection increases the risk of password guessing. Enforcing expiration limits the window of opportunity for an attacker to guess a password. The documentation explicitly mentions 'sharing.enable_mail_link_password_expiration' and 'sharing.mail_link_password_expiration_interval'.

**Acceptance criteria.**
- If 'sharing.enable_mail_link_password_expiration' is true, a password older than 'sharing.mail_link_password_expiration_interval' is rejected
- Expired passwords are rejected with a specific error message, not a generic 'invalid password'
- Expired password attempts do not increment the brute force counter

**Implementation notes.** Ensure the password expiration check is performed in the public link password verification flow. If the password is expired, return a 401 with a specific error code (e.g., 'password_expired') and do not increment the brute force counter. This prevents attackers from using expired passwords to trigger brute force throttling on legitimate users.



---

# Product: strapi

- System description: `inputs/strapi/system_context.yaml`
- Documentation folder: `replication_2026-11-18/docs_snapshots/strapi` (below `coded_project/real_test_cases/`)
- Source tree: `repos/strapi` (below `coded_project/real_test_cases/`)


## Item ST-H01

**Story ST-RP-003: Permissions apply to related entities.** As a company administrator, I want roles and permissions to apply to related entities so that content managers only see content they are allowed to manage.

Acceptance criteria of the story:

- A role has a custom condition that limits a content manager to content they created.
- When the manager links an article to tags, only the tags that the manager created are shown.
- The manager does not see tags created by a content manager of another company.
- The same limit applies in the other direction, from tags to articles.

Passages for this story: `sources/ST-RP-003.md`

**The requirement:**

**Title.** Enforcement of custom RBAC conditions on related entities

**Description.** The authorization engine MUST apply the logic defined in a custom condition (e.g., 'admin::is-creator') not only to the primary entity being queried but also to all related entities accessed via relations. When a user attempts to link an article to a tag, the system MUST verify that the tag satisfies the same custom condition applied to the user's role. If the relation involves an inverse relation, the system MUST use the `hasInverse(relation)` logic to ensure the security boundary is maintained in both directions.

**Rationale.** OWASP ASVS V4.1.1 — access control must be applied to all objects, including those accessed through relationships. Failure to apply conditions to related entities allows for 'Broken Object Level Authorization' (BOLA) where a user can indirectly access or link unauthorized data.

**Acceptance criteria.**
- A user with a role containing the 'admin::is-creator' condition cannot link an article to a tag they did not create
- Querying an entity that has an inverse relation to a restricted entity correctly filters the related collection based on the user's permissions
- The authorization check is performed at the database query level or via a post-fetch filter that cannot be bypassed by API manipulation

**Implementation notes.** Integrate the condition handler into the query builder/resolver logic. Ensure that when `hasInverse(relation)` is true, the filter is applied to the target of the relation.



## Item ST-H02

**Story ST-RP-004: Admin login through a central provider.** As an IT security administrator, I want admin panel users to log in through a provider so that I do not have to create new credentials for Strapi admins.

Acceptance criteria of the story:

- An admin user can log in to the admin panel through a custom provider.
- Users managed centrally in Active Directory do not get new Strapi credentials.
- The provider option works like the one that exists for standard users.
- Access can be restricted by a role or permission configured within Strapi.

Passages for this story: `sources/ST-RP-004.md`

**The requirement:**

**Title.** Admin session security via HTTP-only cookies

**Description.** All admin authentication data MUST be stored in secure, HTTP-only cookies. These cookies MUST be flagged with the 'Secure' attribute, ensuring they are only transmitted over HTTPS connections. The system MUST refuse to set these session cookies if the connection is not encrypted via TLS. This applies to both the short-lived access tokens and the longer-lived refresh tokens used in the admin panel session management.

**Rationale.** OWASP ASVS V3.4.1 — Sensitive session identifiers must be protected from client-side script access (XSS) and interception (Man-in-the-Middle). The Strapi documentation explicitly warns that attempting to access the admin panel via plain HTTP prevents session cookie setting.

**Acceptance criteria.**
- Admin session cookies are not accessible via document.cookie in the browser console
- Cookies are sent only when the protocol is https://
- Attempting to log in over http:// results in a failure to establish a session

**Implementation notes.** Configure the Koa/Node.js session middleware to enforce 'Secure', 'HttpOnly', and 'SameSite=Lax' (or 'Strict') attributes for all admin-related cookies.



## Item ST-H03

**Story ST-RP-001: Audit logs for all admin panel actions.** As an administrator, I want audit logs for all actions in the admin panel so that I can review every change made to sensitive settings.

Acceptance criteria of the story:

- Changes to API Tokens create an audit log entry.
- Changes in Releases, i18n, Media Library and Single Sign-On settings create audit log entries.
- Changes to Transfer Token and Webhook settings create audit log entries.
- Changes to Users-Permissions settings, providers, roles and users create audit log entries.
- Content API requests do not create audit log entries.

Passages for this story: `sources/ST-RP-001.md`

**The requirement:**

**Title.** Audit Log Event Capture for Admin Settings

**Description.** The system must capture audit log entries for specific administrative actions including changes to API Tokens, Transfer Tokens, Webhooks, Content Releases, Internationalization, Media Library, Single Sign-On, Users, Roles, and Permissions.

**Rationale.** The documentation states that Audit Logs capture activities performed by users and specifically lists events such as create, update, and delete for Content Type, Entry, Media, Login/Logout, Role/Permission, and User. It also details permissions for settings like Content Releases, Internationalization, Media Library, Single Sign-On, Webhooks, API Tokens, and Transfer Tokens.

**Acceptance criteria.**
- An audit log entry is created when an API token is created, updated, or deleted.
- An audit log entry is created when Transfer tokens are created, updated, or deleted.
- An audit log entry is created when Webhooks are created, updated, or deleted.
- An audit log entry is created when Content Releases settings are accessed/edited.
- An audit log entry is created when Internationalization (locales) are created, read, updated, or deleted.
- An audit log entry is created when Media Library settings are accessed.
- An audit log entry is created when Single Sign-On settings are accessed/updated.
- An audit log entry is created when Users or Roles are created, updated, or deleted.

**Implementation notes.** (none)



## Item ST-H04

**Story ST-RP-001: Audit logs for all admin panel actions.** As an administrator, I want audit logs for all actions in the admin panel so that I can review every change made to sensitive settings.

Acceptance criteria of the story:

- Changes to API Tokens create an audit log entry.
- Changes in Releases, i18n, Media Library and Single Sign-On settings create audit log entries.
- Changes to Transfer Token and Webhook settings create audit log entries.
- Changes to Users-Permissions settings, providers, roles and users create audit log entries.
- Content API requests do not create audit log entries.

Passages for this story: `sources/ST-RP-001.md`

**The requirement:**

**Title.** Audit log entries MUST be immutable and tamper-evident

**Description.** All audit log entries generated by the `AuditLogs` system (defined in `packages/core/types/src/core/config/admin.ts`) MUST be written to an append-only storage mechanism. The `auditLogs` configuration object MUST enforce that log entries cannot be modified or deleted by any user, including the 'Admin' role. Each entry MUST include a cryptographic hash chain or digital signature to ensure integrity. If the `auditLogs` feature is disabled via configuration, the system MUST log a CRITICAL warning and restrict access to sensitive settings pages.

**Rationale.** OWASP ASVS V7.2.1 — Audit logs must be protected from tampering. If an attacker with admin privileges can delete or modify audit logs, they can cover their tracks after a privilege escalation or data exfiltration event. The `AuditLogs` interface implies a structured logging system that must be secured against internal threats.

**Acceptance criteria.**
- Attempting to DELETE or UPDATE an audit log entry via the admin API returns 403 Forbidden
- Audit log entries contain a verifiable integrity hash that fails validation if the underlying record is altered in the database
- Disabling `auditLogs` in the admin configuration triggers a CRITICAL log entry and disables the 'Settings' menu items in the admin panel

**Implementation notes.** Use a write-once storage backend (e.g., append-only database table with triggers preventing UPDATE/DELETE, or external SIEM integration). Implement hash chaining where each log entry includes the hash of the previous entry.



## Item ST-H05

**Story ST-RP-002: Password change ends active sessions.** As an administrator, I want a password change to revoke the access of users who are logged in so that they cannot keep using the old session.

Acceptance criteria of the story:

- An administrator changes the password of a user.
- A user who was already logged in loses access after the change.
- The user must log in again with the new password.

Passages for this story: `sources/ST-RP-002.md`

**The requirement:**

**Title.** Require re-authentication after password change

**Description.** Following a password change by an administrator, the affected user must be required to log in again with the new password. The system must not allow the user to continue using their previous session or token without re-authentication.

**Rationale.** The acceptance criteria state that 'The user must log in again with the new password.' This ensures that the old credentials are no longer valid and that the user confirms the new password.

**Acceptance criteria.**
- A user cannot access protected resources using a token issued before the password change.
- The login endpoint accepts the new password and issues a new valid token.
- The login endpoint rejects the old password.

**Implementation notes.** Ensure that the authentication middleware checks the validity of the token against the current user state, including password change events. The login flow should issue a new JWT with a fresh expiration time.



## Item ST-H06

**Story ST-RP-004: Admin login through a central provider.** As an IT security administrator, I want admin panel users to log in through a provider so that I do not have to create new credentials for Strapi admins.

Acceptance criteria of the story:

- An admin user can log in to the admin panel through a custom provider.
- Users managed centrally in Active Directory do not get new Strapi credentials.
- The provider option works like the one that exists for standard users.
- Access can be restricted by a role or permission configured within Strapi.

Passages for this story: `sources/ST-RP-004.md`

**The requirement:**

**Title.** SSO Authentication for Admin Panel

**Description.** The admin panel must support authentication through Single Sign-On (SSO) providers.

**Rationale.** The documentation states that if the application is configured to allow authentication through SSO, users can access the admin panel using a specific provider.

**Acceptance criteria.**
- Users can select a provider on the login page to authenticate via SSO.
- Users are redirected to the provider's login page for authentication.

**Implementation notes.** (none)



## Item ST-H07

**Story ST-RP-005: Hide fields without view permission.** As an administrator, I want fields that a role may not view to be hidden so that users of that role do not know the fields exist.

Acceptance criteria of the story:

- A user role has no permission to view a field of a model.
- The field is completely hidden for that role in the admin panel.
- The message "No permissions to see this field" is not shown.
- The field label is not shown either.

Passages for this story: `sources/ST-RP-005.md`

**The requirement:**

**Title.** Prevent information disclosure via field existence

**Description.** The system must not reveal the existence of fields that a user's role cannot view. This includes preventing error messages, validation errors, or other responses that might indicate the presence of hidden fields. For example, if a user submits data for a hidden field, the system should not return an error that names the field.

**Rationale.** The user story explicitly states that the message 'No permissions to see this field' is not shown and that the field label is not shown. This implies that any indication of the field's existence is a violation of the requirement. The documentation describe the role permission configuration, which includes view permissions for fields. If the system reveals field names in error messages or validation responses, it defeats the purpose of hiding the fields.

**Acceptance criteria.**
- Submitting data for a hidden field does not produce an error message that names the field
- Validation errors do not reference field names that the user's role cannot view
- API error responses do not include field names that the user's role cannot view
- No part of the admin panel UI or API responses reveals the existence of hidden fields

**Implementation notes.** Ensure that error handling and validation logic does not leak field names for fields the user cannot view. When validating input, if a field is not permitted for the user's role, ignore the input silently or return a generic error that does not name the field. Audit all error messages and validation responses to ensure they do not reference hidden field names. This applies to both the admin panel UI and API responses.



## Item ST-H08

**Story ST-RP-002: Password change ends active sessions.** As an administrator, I want a password change to revoke the access of users who are logged in so that they cannot keep using the old session.

Acceptance criteria of the story:

- An administrator changes the password of a user.
- A user who was already logged in loses access after the change.
- The user must log in again with the new password.

Passages for this story: `sources/ST-RP-002.md`

**The requirement:**

**Title.** Immediate invalidation of refresh tokens upon password change

**Description.** When a user's password is changed, the system MUST invoke the `invalidateRefreshToken` function via the `strapi.sessionManager('admin')` service for all active sessions associated with that user. This must ensure that any existing refresh tokens used to obtain new access tokens are rendered immediately unusable.

**Rationale.** OWASP ASVS V3.5.3 — Upon password change, all existing sessions must be invalidated to prevent an attacker from maintaining access using a previously compromised session or refresh token.

**Acceptance criteria.**
- A successful password change triggers a call to `invalidateRefreshToken` for the target user
- An attempt to use an old refresh token after a password change results in an authentication failure
- The `strapi.sessionManager('admin')` service correctly identifies and targets the specific user's tokens

**Implementation notes.** Ensure the session manager is scoped to the 'admin' context as per the `strapi.sessionManager('admin')` implementation pattern.



## Item ST-H09

**Story ST-RP-005: Hide fields without view permission.** As an administrator, I want fields that a role may not view to be hidden so that users of that role do not know the fields exist.

Acceptance criteria of the story:

- A user role has no permission to view a field of a model.
- The field is completely hidden for that role in the admin panel.
- The message "No permissions to see this field" is not shown.
- The field label is not shown either.

Passages for this story: `sources/ST-RP-005.md`

**The requirement:**

**Title.** Prevent mass assignment of hidden fields via API

**Description.** The API MUST prevent mass assignment of fields that are hidden from a user's role. If a user attempts to create or update a content type entry and includes a field in the request body that they do not have 'create' or 'update' permission for (and which is hidden from their view), the server MUST ignore that field or reject the request. This prevents privilege escalation where a user might guess hidden field names and modify them.

**Rationale.** OWASP ASVS V4.1.10 — Mass assignment is a common vulnerability (e.g., CVE-2023-38507). If fields are hidden from the UI but not protected at the API level, attackers can manipulate them. The `private` flag and RBAC permissions must be enforced on write operations as well as read operations.

**Acceptance criteria.**
- A POST request to create a content type entry including a field that the user does not have 'create' permission for results in that field being ignored or the request being rejected.
- A PUT request to update a content type entry including a hidden field results in that field being ignored or the request being rejected.
- Audit logs record any attempts to modify fields that the user does not have permission for.

**Implementation notes.** Implement a whitelist of allowed fields for each role and action (create, update, find). Ensure that any field not in the whitelist is stripped from the request payload before processing.



## Item ST-H10

**Story ST-RP-003: Permissions apply to related entities.** As a company administrator, I want roles and permissions to apply to related entities so that content managers only see content they are allowed to manage.

Acceptance criteria of the story:

- A role has a custom condition that limits a content manager to content they created.
- When the manager links an article to tags, only the tags that the manager created are shown.
- The manager does not see tags created by a content manager of another company.
- The same limit applies in the other direction, from tags to articles.

Passages for this story: `sources/ST-RP-003.md`

**The requirement:**

**Title.** Enforce custom conditions on relational field queries

**Description.** The system must apply the custom conditions defined in a user's role permissions to all queries involving relational fields. When a user with a role containing a custom condition (e.g., limiting content to items they created) accesses a relational field, the system must filter the available related entities based on that condition, not just the primary entity.

**Rationale.** The user story requires that permissions apply to related entities. The documentation describes relational fields allowing relations between collection types. The documentation describes configuring permissions for roles. Without applying conditions to relational queries, a user could see related entities they are not authorized to view, violating the principle of least privilege.

**Acceptance criteria.**
- A user with a role containing a custom condition 'created_by = current_user' can only see related entities in a relational field where the 'created_by' field matches the current user.
- The filtering of related entities occurs server-side during the API request, not just in the frontend UI.
- If a related entity does not match the custom condition, it is excluded from the response payload for that relational field.

**Implementation notes.** Ensure that the permission engine evaluates custom conditions for both the primary resource and any associated resources fetched via relational fields. This likely requires modifying the query builder to inject the custom condition filters into the joins or sub-queries for relational fields.


