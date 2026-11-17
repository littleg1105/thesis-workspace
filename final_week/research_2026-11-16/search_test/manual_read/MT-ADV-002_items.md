# Manual reading: MT-ADV-002 (111 requirements, mixed, the option is hidden)

**Story.** Limited federation mode for closed instance. As an admin running a closed Mastodon instance for one organisation, I want to enable LIMITED_FEDERATION_MODE so the instance only federates with a manually approved allow-list of remote domains and does not expose public pages or REST APIs.

**Criteria.**
1. Limited federation mode is enabled via the documented env var
2. Only allow-listed remote domains can interact
3. Public-facing endpoints documented to be disabled in this mode are not reachable
4. Existing federated relationships with non-allowed domains are handled per the documented behaviour

## R001

**Title.** Disable Public Pages and REST APIs in Limited Mode

**Description.** When limited federation mode is enabled, the system must disable all public pages and specific REST API endpoints that are normally accessible without authentication.

**Rationale.** The documentation states that when limited federation mode is enabled, it disables all public pages and some REST APIs (passage 2). This prevents unauthorized access to content from external entities.

**Acceptance criteria.**
- Public timeline endpoints return an error or redirect when mode is active
- Unauthenticated REST API calls to public resources are rejected
- Logged-in local users can still access their content

**Implementation notes.** Verify that the web app's public views and the API layer check the LIMITED_FEDERATION_MODE flag before serving public data.

## R002

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system must support enabling LIMITED_FEDERATION_MODE via an environment variable.

**Rationale.** The documentation states that LIMITED_FEDERATION_MODE is used to restrict federation to manually approved servers (passage 2).

**Acceptance criteria.**
- Setting the LIMITED_FEDERATION_MODE environment variable to true activates the mode.

**Implementation notes.** Note that LIMITED_FEDERATION_MODE replaced WHITELIST_MODE (passage 12).

## R003

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system must support enabling LIMITED_FEDERATION_MODE via an environment variable.

**Rationale.** The documentation states that LIMITED_FEDERATION_MODE restricts federation to manually approved servers and disables public pages and some REST APIs (passage 2).

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE to true activates the mode.
- The system recognizes LIMITED_FEDERATION_MODE as the replacement for WHITELIST_MODE (passage 12).

**Implementation notes.** (none)

## R004

**Title.** Deprecate Legacy Whitelist Mode Configuration

**Description.** The system must detect the use of the legacy `WHITELIST_MODE` environment variable and issue a warning that it has been replaced by `LIMITED_FEDERATION_MODE`, ensuring administrators are aware of the configuration change.

**Rationale.** The source code in `config/initializers/deprecations.rb` shows that if `WHITELIST_MODE` is set, a warning is issued stating it has been replaced with `LIMITED_FEDERATION_MODE` (passage 19).

**Acceptance criteria.**
- Setting `WHITELIST_MODE` triggers a warning message in the logs.
- The warning message explicitly mentions `LIMITED_FEDERATION_MODE` as the replacement.
- The system does not crash or fail to start when the deprecated variable is present.

**Implementation notes.** Ensure the deprecation initializer runs early in the boot process to catch configuration errors.

## R005

**Title.** Disable Public Pages and REST APIs in Limited Federation Mode

**Description.** When limited federation mode is enabled, the system must disable all public pages and some REST APIs to prevent unauthorized access to content.

**Rationale.** The documentation states that limited federation mode disables all public pages and some REST APIs (passage 4).

**Acceptance criteria.**
- Public timeline endpoints return an error or redirect when accessed without authentication.
- Public profile pages are not accessible to unauthenticated users.
- REST API endpoints designated as public are inaccessible without valid authentication.

**Implementation notes.** Apply middleware or route guards that check the LIMITED_FEDERATION_MODE flag and reject unauthenticated requests to public endpoints.

## R006

**Title.** Restrict Federation to Approved Domains

**Description.** When LIMITED_FEDERATION_MODE is true, the system must restrict federation to manually approved servers only and reject all other requests.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is true, Mastodon will restrict federation to servers you have manually approved only (passage 2) and a server in limited federation mode will only federate with servers its admin has explicitly allowed, and reject all other requests (passage 10).

**Acceptance criteria.**
- Federation requests from non-approved domains are rejected.
- Federation requests from manually approved domains are accepted.

**Implementation notes.** (none)

## R007

**Title.** Warn against deprecated WHITELIST_MODE configuration

**Description.** The system must detect if the deprecated environment variable WHITELIST_MODE is set and issue a warning to the administrator to update the configuration to LIMITED_FEDERATION_MODE.

**Rationale.** The source code shows that if ENV.key?('WHITELIST_MODE') is true, a warning is issued stating that WHITELIST_MODE has been replaced with LIMITED_FEDERATION_MODE (passage 2).

**Acceptance criteria.**
- A warning message is logged or displayed when WHITELIST_MODE is present in the environment
- The warning message explicitly states that WHITELIST_MODE is replaced by LIMITED_FEDERATION_MODE
- The system does not rely on WHITELIST_MODE for functionality

**Implementation notes.** Ensure the deprecation check in config/initializers/deprecations.rb is active and logs the warning appropriately.

## R008

**Title.** Enable limited federation mode via environment variable

**Description.** The system must support enabling limited federation mode by setting the environment variable LIMITED_FEDERATION_MODE to true. When enabled, the instance must restrict federation to manually approved servers only.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will restrict federation to servers you have manually approved only (passage 1).

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE=true in the environment enables the mode
- The mode is disabled by default or when set to false
- The system logs a confirmation when the mode is activated

**Implementation notes.** Use the environment variable LIMITED_FEDERATION_MODE. Do not use the deprecated WHITELIST_MODE variable.

## R009

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system must support enabling limited federation mode by setting the environment variable LIMITED_FEDERATION_MODE to true. When enabled, the instance must restrict federation to manually approved remote domains only.

**Rationale.** The documentation states that LIMITED_FEDERATION_MODE, when set to true, restricts federation to servers manually approved and disables public pages and some REST APIs (passage 4). It is based on secure mode (passage 4).

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE=true in the environment configuration enables the mode.
- The system logs or confirms the activation of limited federation mode.
- Federation requests from non-allow-listed domains are rejected.

**Implementation notes.** Ensure the environment variable is read at startup and that the mode is applied to the federation layer before processing incoming requests.

## R010

**Title.** Require Secure Mode Foundation for Limited Federation

**Description.** Limited federation mode must rely on the secure mode (`AUTHORIZED_FETCH`) mechanism. Cross-server HTTP requests must be signed, allowing the server to reject requests from blocked or non-allowed servers and prevent leaking public information.

**Rationale.** The documentation states that limited federation mode is based on secure mode (`AUTHORIZED_FETCH`) (passage 4). Secure mode requires all cross-server HTTP requests to be signed, enabling the server to reject requests from blocked servers (passage 11).

**Acceptance criteria.**
- HTTP requests from non-allowed domains are rejected if they lack valid signatures or if the domain is not in the allow-list.
- The system enforces signature verification for incoming federated requests when limited federation mode is active.
- Public information is not leaked to non-allowed domains via unsigned or unauthenticated requests.

**Implementation notes.** Ensure that the signature verification logic is integrated with the domain allow-list check.

## R011

**Title.** Require HTTP signatures for cross-server requests

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must require HTTP signature authentication for all cross-server HTTP requests, including GET requests to public resources, to verify the identity of the requesting server.

**Rationale.** The documentation states that limited federation mode is based on secure mode (AUTHORIZED_FETCH), which requires HTTP signature authentication on ActivityPub representations (passage 2, passage 14). This prevents spoofing and ensures only signed requests from known servers are processed.

**Acceptance criteria.**
- Unsigned HTTP requests to ActivityPub endpoints are rejected with a 401 or 403 status.
- Signed requests from allowlisted domains are accepted.
- Signed requests from non-allowlisted domains are rejected.

**Implementation notes.** Ensure the signature verification middleware is active and configured to reject unsigned requests when LIMITED_FEDERATION_MODE is true.

## R012

**Title.** Handle Existing Federated Relationships on Mode Switch

**Description.** When switching an existing instance to limited federation mode, the system must provide a mechanism to remove data associated with non-allowed domains to ensure compliance with the new isolation policy.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command `tootctl domain purge --limited-federation-mode` should be used to remove any already existent data on non-allowed domains (passage 2).

**Acceptance criteria.**
- The `tootctl domain purge --limited-federation-mode` command is available and functional.
- Running the command removes statuses, follows, and other data from domains not in the allow-list.
- Data from allowed domains remains intact after the purge.

**Implementation notes.** Ensure the CLI command iterates through federated data and deletes records where the remote domain is not in the current allow-list.

## R013

**Title.** Handle Existing Federated Data on Non-Allowed Domains

**Description.** When switching to limited federation mode, the system must provide a mechanism to remove existing data on non-allowed domains.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove existing data on non-allowed domains (passage 2).

**Acceptance criteria.**
- The command 'tootctl domain purge --limited-federation-mode' is available and functions to remove data from non-allowed domains.

**Implementation notes.** (none)

## R014

**Title.** Disable Public Pages and REST APIs in Limited Federation Mode

**Description.** When LIMITED_FEDERATION_MODE is true, the system must disable all public pages and certain REST APIs.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will disable all public pages and some REST APIs (passage 2).

**Acceptance criteria.**
- Public pages are not accessible when LIMITED_FEDERATION_MODE is true.
- Specified REST APIs are not accessible when LIMITED_FEDERATION_MODE is true.

**Implementation notes.** (none)

## R015

**Title.** Disable public pages and REST APIs in limited mode

**Description.** When limited federation mode is enabled, the system must disable all public pages and some REST APIs to prevent unauthorized access to instance content.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will disable all public pages and some REST APIs (passage 1).

**Acceptance criteria.**
- Public web pages return 403 or 404 when LIMITED_FEDERATION_MODE is true
- Public REST API endpoints are inaccessible when LIMITED_FEDERATION_MODE is true

**Implementation notes.** Implement middleware or route guards that check the LIMITED_FEDERATION_MODE flag and block unauthenticated public access.

## R016

**Title.** Disable Public Pages and REST APIs in Limited Federation Mode

**Description.** When limited federation mode is enabled, the system must disable all public pages and certain REST APIs.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will disable all public pages and some REST APIs (passage 4).

**Acceptance criteria.**
- Publicly accessible web pages are not reachable when the mode is active.
- Restricted REST APIs are not reachable when the mode is active.

**Implementation notes.** (none)

## R017

**Title.** Enable Limited Federation Mode via environment variable

**Description.** The system shall support enabling LIMITED_FEDERATION_MODE via an environment variable.

**Rationale.** The documentation states that LIMITED_FEDERATION_MODE is a setting that restricts federation to manually approved servers (passage 1).

**Acceptance criteria.**
- The system recognizes the LIMITED_FEDERATION_MODE environment variable.
- Enabling the variable activates the restricted federation state.

**Implementation notes.** Note that WHITELIST_MODE has been replaced by LIMITED_FEDERATION_MODE (passage 2).

## R018

**Title.** Restrict Federation to Approved Domains

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must restrict federation to manually approved servers only.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is true, Mastodon will restrict federation to servers you have manually approved only (passage 2).

**Acceptance criteria.**
- Remote servers not on the allow-list are unable to federate with the instance.
- Domain allows are enabled when limited federation mode is enabled (passage 2).

**Implementation notes.** (none)

## R019

**Title.** Disable Public Pages and REST APIs in Limited Federation Mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must disable all public pages and certain REST APIs.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will restrict federation to servers you have manually approved only, as well as disable all public pages and some REST APIs (passage 2).

**Acceptance criteria.**
- Publicly accessible web pages are not reachable when the mode is active.
- Restricted REST APIs return errors or are inaccessible to unapproved entities.

**Implementation notes.** (none)

## R020

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system must support enabling limited federation mode by setting the LIMITED_FEDERATION_MODE environment variable to true.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon restricts federation to manually approved servers and disables public pages and some REST APIs (passage 4).

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE to true activates the restricted mode.
- The mode is activated specifically via the environment variable.

**Implementation notes.** (none)

## R021

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system must support enabling limited federation mode using the LIMITED_FEDERATION_MODE environment variable.

**Rationale.** The documentation states that LIMITED_FEDERATION_MODE is the replacement for WHITELIST_MODE (passage 12) and that when set to true, it restricts federation to manually approved servers (passage 4).

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE to true activates limited federation mode.
- The system recognizes LIMITED_FEDERATION_MODE as the valid configuration key.

**Implementation notes.** Note that this setting was previously known as WHITELIST_MODE (passage 4).

## R022

**Title.** Restrict Federation to Approved Domains

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must only federate with manually approved servers and reject all other requests.

**Rationale.** The documentation states that in limited federation mode, Mastodon will restrict federation to servers you have manually approved only (passage 4) and will reject all other requests (passage 11).

**Acceptance criteria.**
- Federation requests from non-approved domains are rejected.
- Federation requests from manually approved domains are accepted.

**Implementation notes.** When limited federation mode is enabled, domain blocks are ignored and domain allows are enabled (passage 4).

## R023

**Title.** Restrict federation to allow-listed domains only

**Description.** When limited federation mode is enabled, the system must ignore domain blocks and enforce domain allows. Only remote domains explicitly added to the allow-list may interact with the instance.

**Rationale.** The documentation states that when limited federation mode is enabled, domain blocks are ignored and domain allows are enabled (passage 1).

**Acceptance criteria.**
- Requests from non-allow-listed domains are rejected
- Requests from allow-listed domains are processed normally
- Domain block settings have no effect while the mode is active

**Implementation notes.** Ensure the domain allow-list is checked before processing any federated activity. Bypass standard domain block checks when this mode is active.

## R024

**Title.** Enforce domain allowlist in limited federation mode

**Description.** When limited federation mode is enabled, the system must ignore domain blocks and enforce domain allows, ensuring only explicitly allowed domains can interact with the instance.

**Rationale.** The documentation states that when limited federation mode is enabled, domain blocks are ignored and domain allows are enabled (passage 1).

**Acceptance criteria.**
- Federation requests from domains not in the allowlist are rejected
- Domain blocklist entries do not prevent interaction with allowed domains

**Implementation notes.** Modify federation logic to prioritize domain allowlist over blocklist when LIMITED_FEDERATION_MODE is true.

## R025

**Title.** Handle Existing Non-Allowed Domain Data

**Description.** When switching to limited federation mode, the system must provide a mechanism to remove existing data on non-allowed domains.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 2).

**Acceptance criteria.**
- The system supports the removal of data associated with domains not in the approved allow-list.

**Implementation notes.** The documentation suggests using the 'tootctl domain purge --limited-federation-mode' command.

## R026

**Title.** Require HTTP Signatures for Cross-Server Requests in Secure Mode

**Description.** Since limited federation mode is based on secure mode, the system must require HTTP signature authentication on all cross-server HTTP requests, including GET requests to public resources.

**Rationale.** The documentation states that secure mode requires HTTP signature authentication on ActivityPub representations of public posts and profiles (passage 1) and that limited federation mode is based on secure mode (passage 10). This prevents unauthenticated access and allows rejection of blocked servers.

**Acceptance criteria.**
- Incoming HTTP requests without valid signatures are rejected
- Outgoing HTTP requests are signed with the instance's private key
- Public resources are not accessible without a valid signature

**Implementation notes.** Ensure the signature verification middleware is active for all ActivityPub endpoints when limited federation mode is enabled.

## R027

**Title.** Enforce Domain Allowlist in Limited Federation Mode

**Description.** When limited federation mode is enabled, the system must ignore domain blocks and enforce domain allows. Only remote domains explicitly added to the allowlist may interact with the instance.

**Rationale.** The documentation states that when limited federation mode is enabled, domain blocks are ignored and domain allows are enabled (passage 4).

**Acceptance criteria.**
- Requests from domains not in the allowlist are rejected.
- Requests from domains in the allowlist are processed normally.
- Domain block settings do not override the allowlist in this mode.

**Implementation notes.** Implement a check in the federation request handler that validates the remote domain against the allowlist when LIMITED_FEDERATION_MODE is true.

## R028

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system must support enabling LIMITED_FEDERATION_MODE via an environment variable.

**Rationale.** The documentation states that LIMITED_FEDERATION_MODE is used to restrict federation to manually approved servers (passage 2).

**Acceptance criteria.**
- Setting the LIMITED_FEDERATION_MODE environment variable to true activates the mode.

**Implementation notes.** Note that LIMITED_FEDERATION_MODE replaced WHITELIST_MODE (passage 12).

## R029

**Title.** Deprecate WHITELIST_MODE in Favor of LIMITED_FEDERATION_MODE

**Description.** The system must warn administrators if the deprecated `WHITELIST_MODE` environment variable is used, directing them to use `LIMITED_FEDERATION_MODE` instead.

**Rationale.** The source code in `config/initializers/deprecations.rb` shows a warning message when `WHITELIST_MODE` is set, indicating it has been replaced by `LIMITED_FEDERATION_MODE` (passage 12). This ensures administrators are aware of the correct configuration variable.

**Acceptance criteria.**
- Setting `WHITELIST_MODE` triggers a warning message in the logs.
- The warning message explicitly states that `WHITELIST_MODE` has been replaced by `LIMITED_FEDERATION_MODE`.
- The system does not function correctly if only `WHITELIST_MODE` is set without `LIMITED_FEDERATION_MODE`.

**Implementation notes.** Ensure the deprecation warning is logged at startup. Consider adding a check to prevent the system from starting if only the deprecated variable is set, or automatically map it to the new variable with a warning.

## R030

**Title.** Handle existing federated relationships with non-allowed domains

**Description.** When switching an existing instance to limited federation mode, the system shall provide a mechanism to remove existing data and relationships with domains not in the allow-list, as per the documented procedure.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove already existent data on non-allowed domains (passage 4).

**Acceptance criteria.**
- The purge command is available and functional
- Running the purge command removes data associated with non-allow-listed domains
- Federation with non-allow-listed domains ceases after the purge

**Implementation notes.** Document the purge command in the admin guide and ensure it is idempotent.

## R031

**Title.** Disable public pages and REST APIs in limited mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must disable all public web pages and specific REST API endpoints that are normally accessible without authentication, preventing unauthenticated external access to instance content.

**Rationale.** The documentation states that limited federation mode will disable all public pages and some REST APIs (passage 2). This prevents data leakage to unauthorized external parties.

**Acceptance criteria.**
- Public timeline endpoints return an error or redirect when accessed by unauthenticated users.
- Public profile pages are not accessible via HTTP GET without authentication.
- REST API endpoints requiring authentication remain functional for authorized users.

**Implementation notes.** Ensure middleware or route guards check the LIMITED_FEDERATION_MODE flag to deny unauthenticated access to public-facing routes.

## R032

**Title.** Handle Existing Federated Data when Enabling Limited Federation Mode

**Description.** When switching an existing instance to limited federation mode, the system must provide a mechanism to remove existing data on non-allowed domains.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 2).

**Acceptance criteria.**
- Data from non-allowed domains can be purged using the specified command.

**Implementation notes.** The command is 'tootctl domain purge --limited-federation-mode'.

## R033

**Title.** Restrict Federation to Approved Domains

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must only allow federation with manually approved servers and reject all other requests.

**Rationale.** The documentation states that in limited federation mode, Mastodon restricts federation to servers you have manually approved only (passage 2). A server in limited federation mode will only federate with servers its admin has explicitly allowed, and reject all other requests (passage 14).

**Acceptance criteria.**
- Federation requests from domains not in the allow-list are rejected.
- Federation requests from manually approved domains are accepted.

**Implementation notes.** (none)

## R034

**Title.** Handle deprecation of WHITELIST_MODE variable

**Description.** The system must detect the use of the deprecated environment variable WHITELIST_MODE and issue a warning to the administrator, directing them to use LIMITED_FEDERATION_MODE instead.

**Rationale.** The source code shows that if ENV.key?('WHITELIST_MODE') is true, a warning is issued stating that WHITELIST_MODE has been replaced with LIMITED_FEDERATION_MODE (passage 2).

**Acceptance criteria.**
- Setting WHITELIST_MODE triggers a warning in the application logs
- The warning message explicitly mentions LIMITED_FEDERATION_MODE
- The system does not crash or fail to start due to the deprecated variable

**Implementation notes.** Ensure the deprecation check runs during the application initialization phase.

## R035

**Title.** Enforce Domain Allow-List Over Block-List in Limited Mode

**Description.** In limited federation mode, the system must ignore domain blocklists and enforce domain allowlists. Only domains explicitly allowed can interact with the instance. When switching to this mode, existing data on non-allowed domains should be purged using the documented command.

**Rationale.** The documentation states that when limited federation mode is enabled, domain blocks are ignored and domain allows are enabled. It also specifies using `tootctl domain purge --limited-federation-mode` to remove data on non-allowed domains (passage 4).

**Acceptance criteria.**
- Domain blocklists have no effect on federation decisions when limited federation mode is active.
- Only domains in the allow-list can send or receive federated activities.
- Running the purge command removes existing federated data for domains not in the allow-list.

**Implementation notes.** Ensure the domain filtering logic prioritizes the allow-list exclusively when `LIMITED_FEDERATION_MODE` is true.

## R036

**Title.** Handle Existing Federated Data on Mode Activation

**Description.** When switching an existing instance to limited federation mode, the administrator must be able to purge existing data associated with non-allowed domains to prevent leakage of content to unauthorized servers.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 2). This prevents residual data from being accessible or federated to unauthorized parties.

**Acceptance criteria.**
- The 'tootctl domain purge --limited-federation-mode' command is available and functional
- Running the command removes data associated with domains not in the allowlist
- After purging, no content from non-allowlisted domains is visible or federated

**Implementation notes.** Ensure the purge command correctly identifies and deletes or isolates data linked to domains not present in the current allowlist.

## R037

**Title.** Data purging for non-allowed domains during mode transition

**Description.** When switching an existing instance to limited federation mode, the system must provide a mechanism to remove existing data on non-allowed domains.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove existing data on non-allowed domains (passage 1).

**Acceptance criteria.**
- The system supports the removal of data associated with non-allowed domains when transitioning to limited federation mode.

**Implementation notes.** The documentation mentions the use of the command 'tootctl domain purge --limited-federation-mode' (passage 1).

## R038

**Title.** Disable public pages and REST APIs in limited federation mode

**Description.** When limited federation mode is enabled, the system must disable all public pages and some REST APIs to prevent unauthorized access to instance content.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will disable all public pages and some REST APIs (passage 1).

**Acceptance criteria.**
- Public web pages are not accessible when LIMITED_FEDERATION_MODE is true
- Documented public REST API endpoints return access denied or are unavailable
- Authenticated users with appropriate permissions can still access their data

**Implementation notes.** Ensure that public-facing routes and API endpoints are conditionally disabled based on the LIMITED_FEDERATION_MODE setting.

## R039

**Title.** Enforce domain allow-list for federation interactions

**Description.** When limited federation mode is enabled, the system shall only accept and send federation requests to and from domains explicitly present in the domain allow-list. All other domains shall be rejected.

**Rationale.** The documentation states that when limited federation mode is enabled, domain blocks are ignored and domain allows are enabled, and the server will only federate with servers its admin has explicitly allowed (passage 4, passage 11).

**Acceptance criteria.**
- Federation requests from non-allow-listed domains are rejected
- Federation requests to non-allow-listed domains are not sent
- Federation requests from allow-listed domains are processed normally

**Implementation notes.** Verify that the allow-list is checked against the domain of the remote actor or server in the ActivityPub request.

## R040

**Title.** Purge data from non-allowed domains upon mode activation

**Description.** When switching an existing instance to limited federation mode, the administrator must be able to purge existing data associated with non-allowed domains using the provided command-line tool.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 1).

**Acceptance criteria.**
- The command 'tootctl domain purge --limited-federation-mode' executes successfully
- Data from non-allow-listed domains is removed from the database
- Data from allow-listed domains remains intact

**Implementation notes.** Ensure the purge command is idempotent and logs the number of records removed.

## R041

**Title.** Handle existing federated data on non-allowed domains

**Description.** When switching an existing instance to limited federation mode, the system must provide a mechanism to remove existing data associated with non-allowed domains.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 1).

**Acceptance criteria.**
- The 'tootctl domain purge --limited-federation-mode' command successfully removes data from non-allowed domains
- No federated content from non-allowed domains remains accessible after the purge command is executed

**Implementation notes.** Ensure the purge command iterates through all federated entities and deletes those associated with domains not in the allowlist.

## R042

**Title.** Disable Public Pages and REST APIs in Limited Federation Mode

**Description.** When limited federation mode is enabled, the system must disable all public pages and certain REST APIs.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will disable all public pages and some REST APIs (passage 4).

**Acceptance criteria.**
- Public pages are inaccessible when the mode is enabled.
- Restricted REST APIs return errors or are unavailable when the mode is enabled.

**Implementation notes.** (none)

## R043

**Title.** Handle existing federated data for non-allowed domains

**Description.** When switching an existing instance to limited federation mode, the system must provide a mechanism to remove data associated with non-allowed domains. The administrator should be able to purge existing federated relationships and content from domains not in the allowlist.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 2). This ensures the instance does not retain data from unapproved sources.

**Acceptance criteria.**
- The 'tootctl domain purge --limited-federation-mode' command successfully removes data from non-allowed domains.
- After purging, no federated content from non-allowed domains is visible or accessible.
- Follow relationships with non-allowed domains are severed.

**Implementation notes.** Ensure the purge command correctly identifies and removes statuses, follows, and other federated data associated with domains not in the allowlist. This should be a destructive operation that requires confirmation.

## R044

**Title.** Disable Public Pages and REST APIs in Limited Federation Mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must disable all public pages and certain REST APIs.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is true, Mastodon will disable all public pages and some REST APIs (passage 1).

**Acceptance criteria.**
- Public pages are not accessible when LIMITED_FEDERATION_MODE is enabled.
- The specified REST APIs are not reachable when LIMITED_FEDERATION_MODE is enabled.

**Implementation notes.** (none)

## R045

**Title.** Handle Existing Federated Relationships with Non-Allowed Domains

**Description.** When switching an existing instance to limited federation mode, the system must provide a mechanism to remove data associated with non-allowed domains, as per the documented behavior.

**Rationale.** The documentation states that when switching to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove already existent data on non-allowed domains (passage 2). This ensures clean state transition.

**Acceptance criteria.**
- The 'tootctl domain purge --limited-federation-mode' command is available and functional
- Running the command removes data (e.g., statuses, follows) from non-allowlisted domains
- The system does not automatically purge data without explicit admin action

**Implementation notes.** Ensure the purge command is idempotent and logs the number of records removed for audit purposes.

## R046

**Title.** Restrict Federation to Approved Domains

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must only federate with manually approved servers and reject all other requests.

**Rationale.** The documentation states that in limited federation mode, Mastodon restricts federation to manually approved servers and rejects all other requests (passage 2, passage 10).

**Acceptance criteria.**
- Requests from non-approved remote domains are rejected.
- Federation is only permitted with domains explicitly allowed by the admin.

**Implementation notes.** (none)

## R047

**Title.** Disable Public Pages and REST APIs in Limited Federation Mode

**Description.** When LIMITED_FEDERATION_MODE is true, the system must disable all public pages and certain REST APIs.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will disable all public pages and some REST APIs (passage 2).

**Acceptance criteria.**
- Public pages are not accessible when mode is enabled.
- Specified REST APIs are not reachable when mode is enabled.

**Implementation notes.** (none)

## R048

**Title.** Enforce domain allowlist in limited federation mode

**Description.** When limited federation mode is enabled, the system must ignore domain blocks and enforce domain allows. Only remote domains explicitly added to the allowlist may interact with the instance.

**Rationale.** The documentation states that when limited federation mode is enabled, domain blocks are ignored and domain allows are enabled (passage 1).

**Acceptance criteria.**
- Federation requests from non-allowlisted domains are rejected
- Domain blocklist entries do not prevent interaction with allowlisted domains
- Only domains in the allowlist can send or receive federated activities

**Implementation notes.** Implement logic to check the domain allowlist before processing any federated activity. Ignore domain blocklist checks when LIMITED_FEDERATION_MODE is true.

## R049

**Title.** Disable public pages and specific REST APIs

**Description.** When limited federation mode is enabled, the system must disable all public pages and specific REST APIs to prevent unauthorized access to instance content.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will disable all public pages and some REST APIs (passage 1).

**Acceptance criteria.**
- Public timeline endpoints return 403 or 404 for unauthenticated users
- Public profile pages are inaccessible
- Authorized users can still access their own data via API

**Implementation notes.** Apply middleware or route guards to restrict access to public-facing endpoints when the mode is active.

## R050

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system must support enabling limited federation mode by setting the environment variable `LIMITED_FEDERATION_MODE` to `true`. When enabled, the instance must restrict federation to manually approved remote domains only.

**Rationale.** The documentation states that `LIMITED_FEDERATION_MODE` when set to `true`, Mastodon will restrict federation to servers you have manually approved only (passage 4). The system uses environment variables for configuration (passage 1).

**Acceptance criteria.**
- Setting `LIMITED_FEDERATION_MODE=true` in the environment activates limited federation mode.
- The system rejects federation requests from domains not in the allow-list.
- The system accepts federation requests only from domains explicitly added to the allow-list.

**Implementation notes.** Ensure the environment variable is read at startup and that the mode switch triggers the necessary internal state changes for domain filtering.

## R051

**Title.** Restrict Federation to Approved Domains

**Description.** When LIMITED_FEDERATION_MODE is true, the system must restrict federation to manually approved servers only and reject all other requests.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is true, Mastodon will restrict federation to servers you have manually approved only (passage 2) and that a server in limited federation mode will only federate with servers its admin has explicitly allowed (passage 10).

**Acceptance criteria.**
- Federation requests from non-approved domains are rejected.
- Federation requests from manually approved domains are accepted.

**Implementation notes.** (none)

## R052

**Title.** Enable limited federation mode via documented environment variable

**Description.** The system must support enabling limited federation mode by setting the environment variable LIMITED_FEDERATION_MODE to true. When enabled, the instance must restrict federation to manually approved servers only.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will restrict federation to servers you have manually approved only (passage 1).

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE=true in the environment enables the mode
- The mode restricts federation to manually approved domains only
- The mode is disabled by default or when the variable is not set to true

**Implementation notes.** Use the environment variable LIMITED_FEDERATION_MODE. Do not use the deprecated WHITELIST_MODE variable.

## R053

**Title.** Disable Public Pages and REST APIs in Limited Federation Mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must disable all public pages and certain REST APIs.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will disable all public pages and some REST APIs (passage 2).

**Acceptance criteria.**
- Public pages are inaccessible when LIMITED_FEDERATION_MODE is true.
- Specified REST APIs are inaccessible when LIMITED_FEDERATION_MODE is true.

**Implementation notes.** (none)

## R054

**Title.** Enforce Domain Allow-List in Limited Federation Mode

**Description.** When limited federation mode is enabled, the system must ignore domain blocklists and strictly enforce the domain allow-list. Only remote domains explicitly added to the allow-list may interact with the instance.

**Rationale.** The documentation states that when limited federation mode is enabled, domain blocks are ignored and domain allows are enabled (passage 2).

**Acceptance criteria.**
- Requests from domains in the allow-list are processed normally.
- Requests from domains not in the allow-list are rejected.
- Domain blocklist entries have no effect while limited federation mode is active.

**Implementation notes.** Modify the federation request handler to check the allow-list first when `LIMITED_FEDERATION_MODE` is true, bypassing the block-list check.

## R055

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system must support enabling LIMITED_FEDERATION_MODE via an environment variable.

**Rationale.** The documentation states that LIMITED_FEDERATION_MODE is used to restrict federation to manually approved servers (passage 2).

**Acceptance criteria.**
- Setting the LIMITED_FEDERATION_MODE environment variable to true activates the mode.

**Implementation notes.** Note that WHITELIST_MODE has been replaced by LIMITED_FEDERATION_MODE (passage 19).

## R056

**Title.** Enforce domain allowlist in limited federation mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must restrict federation to only those remote domains explicitly added to the allowlist. All other domains must be treated as blocked, and domain blocklists must be ignored in favor of the allowlist.

**Rationale.** The documentation states that when limited federation mode is enabled, domain blocks are ignored and domain allows are enabled (passage 2). This ensures that only approved instances can interact with the closed instance.

**Acceptance criteria.**
- Federation requests from domains not in the allowlist are rejected.
- Federation requests from domains in the allowlist are processed normally.
- Domain blocklist entries do not override the allowlist in this mode.

**Implementation notes.** Ensure the federation logic checks the allowlist first when LIMITED_FEDERATION_MODE is true. Verify that the 'domain allows' configuration is the sole source of truth for permitted peers.

## R057

**Title.** Disable Public Pages and REST APIs

**Description.** When LIMITED_FEDERATION_MODE is true, the system shall disable all public pages and certain REST APIs.

**Rationale.** The documentation states that LIMITED_FEDERATION_MODE disables all public pages and some REST APIs (passage 1).

**Acceptance criteria.**
- Publicly accessible web pages are not reachable when mode is enabled.
- Restricted REST APIs return appropriate error responses when accessed in this mode.

**Implementation notes.** (none)

## R058

**Title.** Restrict Federation to Approved Domains

**Description.** When limited federation mode is enabled, the system must only allow federation with servers that the administrator has manually approved and must reject all other requests.

**Rationale.** The documentation states that in limited federation mode, Mastodon will restrict federation to servers you have manually approved only (passage 4) and will reject all other requests (passage 11).

**Acceptance criteria.**
- Requests from non-approved remote domains are rejected.
- Only manually approved domains can interact with the instance via federation.

**Implementation notes.** (none)

## R059

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system shall support enabling LIMITED_FEDERATION_MODE via an environment variable.

**Rationale.** The documentation states that LIMITED_FEDERATION_MODE is a setting that restricts federation to manually approved servers and disables public pages and some REST APIs (passage 1).

**Acceptance criteria.**
- The system recognizes the LIMITED_FEDERATION_MODE environment variable.
- Enabling the variable activates the restricted federation behavior.

**Implementation notes.** Note that WHITELIST_MODE has been replaced with LIMITED_FEDERATION_MODE (passage 2).

## R060

**Title.** Handle existing federated data from non-allowed domains

**Description.** When switching an existing instance to limited federation mode, the system must provide a mechanism to remove existing data from non-allowed domains to ensure data silo integrity.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 1).

**Acceptance criteria.**
- The command 'tootctl domain purge --limited-federation-mode' successfully removes data from non-allowed domains
- After purging, no federated content from non-allowlisted domains remains accessible
- The purge operation is logged for audit purposes

**Implementation notes.** Ensure the tootctl command is available and functional. Document the procedure for admins to run this command during mode transition.

## R061

**Title.** Disable Public Pages and REST APIs in Limited Federation Mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must disable all public pages and certain REST APIs.

**Rationale.** The documentation states that limited federation mode disables all public pages and some REST APIs (passage 2).

**Acceptance criteria.**
- Public-facing web pages are not accessible.
- Restricted REST APIs are not reachable.

**Implementation notes.** (none)

## R062

**Title.** Data Purging for Non-Allowed Domains

**Description.** The system must provide a mechanism to remove existing data on non-allowed domains when switching to limited federation mode.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 1).

**Acceptance criteria.**
- The command 'tootctl domain purge --limited-federation-mode' successfully removes data associated with domains not in the allow-list.

**Implementation notes.** (none)

## R063

**Title.** Restrict federation to approved domains in Limited Federation Mode

**Description.** When LIMITED_FEDERATION_MODE is true, the system must restrict federation to manually approved servers and enable domain allows while ignoring domain blocks.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is true, Mastodon restricts federation to manually approved servers, ignores domain blocks, and enables domain allows (passage 1).

**Acceptance criteria.**
- Only remote domains on the manual allow-list can interact with the instance.
- Domain blocks are ignored when LIMITED_FEDERATION_MODE is true.
- Domain allows are enabled when LIMITED_FEDERATION_MODE is true.

**Implementation notes.** (none)

## R064

**Title.** Data Purging for Non-Allowed Domains

**Description.** When switching an existing instance to limited federation mode, the system must provide a mechanism to remove existing data on non-allowed domains.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 4).

**Acceptance criteria.**
- The command 'tootctl domain purge --limited-federation-mode' successfully removes data associated with non-allowed domains.

**Implementation notes.** (none)

## R065

**Title.** Handle Existing Federated Data in Limited Federation Mode

**Description.** When switching to limited federation mode, the system must provide a mechanism to remove existing data on non-allowed domains.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 2).

**Acceptance criteria.**
- The command 'tootctl domain purge --limited-federation-mode' successfully removes data from non-allowed domains.

**Implementation notes.** (none)

## R066

**Title.** Handle Existing Federated Data on Non-Allowed Domains

**Description.** When switching to limited federation mode, the system must provide a mechanism to remove existing data on non-allowed domains.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 2).

**Acceptance criteria.**
- Data from non-allowed domains can be purged using the specified command.

**Implementation notes.** Use the tootctl command-line tool as specified (passage 2).

## R067

**Title.** Use correct environment variable for limited federation mode

**Description.** The system must use the LIMITED_FEDERATION_MODE environment variable to enable limited federation mode. The deprecated WHITELIST_MODE variable must not be used, and if present, the system should log a warning indicating the replacement.

**Rationale.** The documentation states that the setting was known as WHITELIST_MODE prior to 3.1.5 (passage 2) and that the environment variable WHITELIST_MODE has been replaced with LIMITED_FEDERATION_MODE (passage 19). Using the correct variable ensures compatibility and avoids confusion.

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE=true enables limited federation mode.
- Setting WHITELIST_MODE=true does not enable limited federation mode.
- If WHITELIST_MODE is set, a warning is logged indicating it has been replaced by LIMITED_FEDERATION_MODE.

**Implementation notes.** Ensure the configuration loader checks for LIMITED_FEDERATION_MODE. If WHITELIST_MODE is detected, log a deprecation warning as shown in the source code (passage 19).

## R068

**Title.** Restrict Federation to Approved Domains

**Description.** When limited federation mode is enabled, the system must restrict federation to manually approved servers only and reject all other requests.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will restrict federation to servers you have manually approved only (passage 4) and will reject all other requests (passage 11).

**Acceptance criteria.**
- Federation requests from non-approved domains are rejected.
- Federation requests from manually approved domains are allowed.

**Implementation notes.** (none)

## R069

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system must support enabling limited federation mode using the LIMITED_FEDERATION_MODE environment variable.

**Rationale.** The documentation states that LIMITED_FEDERATION_MODE is the replacement for WHITELIST_MODE (passage 12) and is used to restrict federation to manually approved servers (passage 4).

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE to true enables the mode.
- The system recognizes LIMITED_FEDERATION_MODE as the current configuration key.

**Implementation notes.** Note that this setting was previously known as WHITELIST_MODE (passage 4).

## R070

**Title.** Disable public pages and REST APIs in Limited Federation Mode

**Description.** When LIMITED_FEDERATION_MODE is true, the system must disable all public pages and certain REST APIs.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is true, the system disables all public pages and some REST APIs (passage 1).

**Acceptance criteria.**
- Public pages are not accessible when LIMITED_FEDERATION_MODE is true.
- Specified REST APIs are not reachable when LIMITED_FEDERATION_MODE is true.

**Implementation notes.** (none)

## R071

**Title.** Disable Public Pages and REST APIs in Limited Federation Mode

**Description.** When limited federation mode is enabled, the system must disable all public pages and some REST APIs to prevent unauthorized access to content.

**Rationale.** The documentation states that when limited federation mode is enabled, it disables all public pages and some REST APIs (passage 2). This prevents external users from accessing content without authentication or federation approval.

**Acceptance criteria.**
- Public timeline endpoints return an error or empty response for unauthenticated users.
- Public profile pages are inaccessible to unauthenticated users.
- REST API endpoints that are normally public return authentication errors or are disabled.

**Implementation notes.** Identify all public-facing routes and API endpoints. Apply middleware or route guards to block access when `LIMITED_FEDERATION_MODE` is true and the user is not authenticated or not from an allowed domain.

## R072

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system shall support enabling LIMITED_FEDERATION_MODE via an environment variable to restrict federation to manually approved servers.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon restricts federation to manually approved servers and disables all public pages and some REST APIs (passage 2). It also notes that WHITELIST_MODE has been replaced with LIMITED_FEDERATION_MODE (passage 19).

**Acceptance criteria.**
- Setting the LIMITED_FEDERATION_MODE environment variable to true activates the mode.
- The system does not use the deprecated WHITELIST_MODE variable for this functionality.

**Implementation notes.** (none)

## R073

**Title.** Require HTTP Signature Authentication in Limited Federation Mode

**Description.** When limited federation mode is enabled, the system must require HTTP signature authentication for all cross-server HTTP requests, including GET requests to public resources.

**Rationale.** The documentation states that limited federation mode is based on secure mode, which requires HTTP signature authentication on ActivityPub representations (passage 3, passage 11).

**Acceptance criteria.**
- Unsigned HTTP requests from remote servers are rejected.
- Signed HTTP requests from allow-listed domains are accepted.
- The system verifies the signature against the remote server's public key.

**Implementation notes.** Leverage the existing secure mode implementation to enforce signature verification when LIMITED_FEDERATION_MODE is true.

## R074

**Title.** Enable limited federation mode via environment variable

**Description.** The system must support enabling limited federation mode by setting the environment variable LIMITED_FEDERATION_MODE to true. When enabled, the instance must restrict federation to manually approved servers only.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will restrict federation to servers you have manually approved only (passage 1).

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE=true in the environment enables the mode
- The system rejects federation attempts from non-approved domains when the mode is active

**Implementation notes.** Check ENV['LIMITED_FEDERATION_MODE'] during application initialization to determine federation scope.

## R075

**Title.** Reject Federation Requests from Non-Allowlisted Servers

**Description.** The system must reject all cross-server HTTP requests from servers that are not in the manually approved allowlist when limited federation mode is enabled.

**Rationale.** The documentation states that a Mastodon server in limited federation mode will only federate with servers its admin has explicitly allowed, and reject all other requests (passage 10). This is the core security control for the closed instance.

**Acceptance criteria.**
- Inbox requests from non-allowlisted domains are rejected with an appropriate error
- Outbox requests to non-allowlisted domains are not sent
- No data is exchanged with non-allowlisted domains

**Implementation notes.** Implement a strict check in the federation layer that validates the source domain against the allowlist before processing any ActivityPub message.

## R076

**Title.** Restrict Federation to Approved Domains

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must restrict federation to manually approved servers only and enable domain allows while ignoring domain blocks.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is true, Mastodon will restrict federation to servers you have manually approved only, domain blocks are ignored, and domain allows are enabled (passage 1).

**Acceptance criteria.**
- Only remote domains on the manual allow-list can interact with the instance.
- Domain blocks are ignored when LIMITED_FEDERATION_MODE is enabled.
- Domain allows are enabled when LIMITED_FEDERATION_MODE is enabled.

**Implementation notes.** (none)

## R077

**Title.** Enforce Domain Allowlist in Limited Federation Mode

**Description.** When limited federation mode is enabled, the system must ignore domain blocks and enforce domain allows. Only remote domains explicitly added to the allowlist may interact with the instance.

**Rationale.** The documentation states that when limited federation mode is enabled, domain blocks are ignored and domain allows are enabled (passage 2). This ensures only approved instances can federate.

**Acceptance criteria.**
- Requests from domains not in the allowlist are rejected
- Requests from domains in the allowlist are processed normally
- Domain blocklist entries do not override the allowlist in this mode

**Implementation notes.** Verify that the federation layer checks the allowlist before processing any incoming ActivityPub requests or outgoing deliveries.

## R078

**Title.** Disable Public Pages and REST APIs in Limited Federation Mode

**Description.** When limited federation mode is enabled, the system must disable all public pages and some REST APIs to prevent unauthenticated access to content.

**Rationale.** The documentation states that limited federation mode disables all public pages and some REST APIs (passage 2). This prevents external scraping or unauthorized access to public content.

**Acceptance criteria.**
- Public web pages (e.g., /, /users/:id) return errors or redirects for unauthenticated users
- Public REST API endpoints that are normally accessible without authentication return 401/403
- Authenticated users can still access their own content

**Implementation notes.** Ensure that the web app and API middleware check the limited federation mode flag and enforce authentication for previously public endpoints.

## R079

**Title.** Disable public pages and unauthenticated REST APIs

**Description.** When limited federation mode is enabled, the system shall disable public-facing web pages and unauthenticated REST API endpoints to prevent exposure of content to unauthorized viewers.

**Rationale.** The documentation states that limited federation mode disables all public pages and some REST APIs (passage 4). It is based on secure mode, which requires HTTP signature authentication on ActivityPub representations (passage 3, passage 11).

**Acceptance criteria.**
- Public timeline pages return an error or redirect when accessed without authentication
- Unauthenticated REST API requests for public content are rejected
- Authenticated users with appropriate permissions can still access content

**Implementation notes.** Ensure that the web app and API middleware check the limited federation mode flag before serving public content.

## R080

**Title.** Data Purging for Non-Allowed Domains

**Description.** When switching an existing instance to limited federation mode, the system must provide a mechanism to remove existing data on non-allowed domains.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 4).

**Acceptance criteria.**
- The system allows for the removal of data associated with domains not on the allow-list when entering limited federation mode.

**Implementation notes.** The documentation suggests using the 'tootctl domain purge --limited-federation-mode' command.

## R081

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system must support enabling limited federation mode by setting the environment variable `LIMITED_FEDERATION_MODE` to `true`. When enabled, the instance must restrict federation to only manually approved remote domains.

**Rationale.** The documentation states that when `LIMITED_FEDERATION_MODE` is set to `true`, Mastodon will restrict federation to servers you have manually approved only (passage 2). This is the primary mechanism for creating a closed instance.

**Acceptance criteria.**
- Setting `LIMITED_FEDERATION_MODE=true` in the environment configuration successfully enables the mode.
- The system logs or confirms that limited federation mode is active.
- Federation attempts from non-allowlisted domains are rejected.

**Implementation notes.** Ensure the environment variable is read during application initialization. Validate that the mode is correctly toggled in the application state.

## R082

**Title.** Data Purging for Non-Allowed Domains

**Description.** The system shall provide a mechanism to remove existing data on non-allowed domains when switching to limited federation mode.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 1).

**Acceptance criteria.**
- The system supports the removal of data associated with domains not on the allow-list.

**Implementation notes.** The documentation mentions the command 'tootctl domain purge --limited-federation-mode' (passage 1).

## R083

**Title.** Enable limited federation mode via environment variable

**Description.** The system shall support enabling limited federation mode by setting the environment variable LIMITED_FEDERATION_MODE to true. When enabled, the instance shall restrict federation to manually approved domains only.

**Rationale.** The documentation states that LIMITED_FEDERATION_MODE, when set to true, restricts federation to servers manually approved and disables public pages and some REST APIs (passage 4). It also states that Mastodon uses environment variables for configuration (passage 1).

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE=true in the environment activates the mode
- The mode is not active when the variable is unset or set to false
- The system logs or indicates the active federation mode status

**Implementation notes.** Ensure the environment variable is read at startup and that the mode change requires a service restart or is applied dynamically if supported.

## R084

**Title.** Handle Deprecation of WHITELIST_MODE

**Description.** The system must recognize the deprecated `WHITELIST_MODE` environment variable and issue a warning that it has been replaced by `LIMITED_FEDERATION_MODE`. The system should not rely on the deprecated variable for functionality.

**Rationale.** The source code shows that if `WHITELIST_MODE` is set, a warning is issued stating it has been replaced with `LIMITED_FEDERATION_MODE` (passage 12). The documentation notes that `LIMITED_FEDERATION_MODE` was known as `WHITELIST_MODE` prior to 3.1.5 (passage 4).

**Acceptance criteria.**
- Setting `WHITELIST_MODE` triggers a warning message in the logs.
- The system does not enable limited federation mode solely based on `WHITELIST_MODE` without `LIMITED_FEDERATION_MODE` being set (or handles it as a deprecated alias if supported, but the warning must appear).
- Administrators are informed to update their configuration to use `LIMITED_FEDERATION_MODE`.

**Implementation notes.** Ensure the deprecation warning is logged clearly and does not break the application startup.

## R085

**Title.** Require HTTP signatures for cross-server requests in secure mode

**Description.** Since limited federation mode is based on secure mode, the system must require HTTP signature authentication for all cross-server HTTP requests, including GET requests to public resources. Requests without valid signatures must be rejected.

**Rationale.** The documentation states that limited federation mode is based on secure mode (passage 2) and that in secure mode, all cross-server HTTP requests to it must be signed (passage 14). This allows the server to reject requests from blocked or unapproved servers.

**Acceptance criteria.**
- Unsigned HTTP requests from remote servers are rejected.
- Signed HTTP requests from allowlisted domains are accepted.
- Signed HTTP requests from non-allowlisted domains are rejected.

**Implementation notes.** Ensure the HTTP signature verification middleware is active when LIMITED_FEDERATION_MODE is true. The system actor should be used to sign outgoing requests, and incoming requests must be verified against the sender's public key.

## R086

**Title.** Disable Public Endpoints in Limited Federation Mode

**Description.** When limited federation mode is enabled, public-facing web pages and unauthenticated REST API endpoints must be disabled or return errors to prevent unauthorized access to content.

**Rationale.** The documentation states that limited federation mode disables all public pages and some REST APIs (passage 2). It is based on secure mode, which requires authentication for public content (passage 14).

**Acceptance criteria.**
- GET requests to public profile pages return an error or redirect to login when the mode is active.
- Unauthenticated API requests to public statuses are rejected.
- Authenticated users on the instance can still access their own content.

**Implementation notes.** Apply middleware to block unauthenticated access to public routes when `LIMITED_FEDERATION_MODE` is true.

## R087

**Title.** Purge data from non-allowed domains upon mode activation

**Description.** When switching an existing instance to LIMITED_FEDERATION_MODE, the administrator must be able to purge existing federated data associated with domains not in the allowlist to prevent residual exposure.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove already existent data on non-allowed domains (passage 2).

**Acceptance criteria.**
- The 'tootctl domain purge --limited-federation-mode' command successfully removes data from non-allowlisted domains.
- After purging, no content from non-allowlisted domains is visible in local timelines or search results.

**Implementation notes.** Ensure the purge command correctly identifies and deletes statuses, follows, and other federated objects linked to domains not in the allowlist.

## R088

**Title.** Require HTTP signatures for cross-server requests in limited mode

**Description.** When limited federation mode is enabled, the system shall require HTTP signature authentication for all cross-server HTTP requests, including GET requests to public resources, to verify the identity of the remote server.

**Rationale.** The documentation states that limited federation mode is based on secure mode, and in secure mode, all cross-server HTTP requests must be signed, allowing the server to reject requests from blocked servers (passage 11, passage 3).

**Acceptance criteria.**
- Unsigned HTTP requests from remote servers are rejected
- Signed HTTP requests from allow-listed servers are accepted
- Signed HTTP requests from non-allow-listed servers are rejected

**Implementation notes.** Ensure the signature verification logic is active when LIMITED_FEDERATION_MODE is true, leveraging the existing secure mode implementation.

## R089

**Title.** Deprecate WHITELIST_MODE Environment Variable

**Description.** The system must not accept the deprecated WHITELIST_MODE environment variable as a functional setting. If present, it should log a warning indicating it has been replaced by LIMITED_FEDERATION_MODE.

**Rationale.** The source code in config/initializers/deprecations.rb shows that if WHITELIST_MODE is set, a warning is issued stating it has been replaced by LIMITED_FEDERATION_MODE (passage 12). This prevents confusion and ensures admins use the correct variable.

**Acceptance criteria.**
- Setting WHITELIST_MODE=true does not enable limited federation mode
- A warning message is logged when WHITELIST_MODE is detected
- The warning message explicitly mentions LIMITED_FEDERATION_MODE as the replacement

**Implementation notes.** Ensure the deprecation check runs early in the boot process before any federation logic is initialized.

## R090

**Title.** Disable public pages and specific REST APIs in limited mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must disable all public pages and specific REST API endpoints that are documented to be unavailable in this mode. These endpoints must return appropriate error responses or redirects to prevent unauthorized access.

**Rationale.** The documentation states that limited federation mode will disable all public pages and some REST APIs (passage 2). This prevents external users from accessing content without authentication or federation context.

**Acceptance criteria.**
- Public timeline endpoints return an error or redirect when limited mode is active.
- Public profile pages are inaccessible to unauthenticated users.
- REST API endpoints documented as disabled in this mode return 403 or 404 errors.

**Implementation notes.** Identify the specific REST API endpoints that are disabled in limited federation mode and ensure they are guarded by the mode check. Public web pages should be redirected to login or return a 403.

## R091

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system must support enabling limited federation mode by setting the environment variable LIMITED_FEDERATION_MODE to true. When enabled, the instance must restrict federation to only manually approved remote domains.

**Rationale.** The documentation states that LIMITED_FEDERATION_MODE, when set to true, restricts federation to servers manually approved only (passage 2). This is the primary mechanism for creating a closed instance.

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE=true in the environment activates the mode
- The system logs or confirms the mode is active
- Federation attempts from non-allowlisted domains are rejected

**Implementation notes.** Ensure the environment variable is read at startup and that the mode state is persisted or checked consistently across all federation-related code paths.

## R092

**Title.** Warn on deprecated WHITELIST_MODE environment variable

**Description.** If the deprecated environment variable WHITELIST_MODE is set, the system must log a warning indicating that it has been replaced by LIMITED_FEDERATION_MODE.

**Rationale.** The source code shows that if ENV.key?('WHITELIST_MODE') is true, a warning is logged stating that WHITELIST_MODE has been replaced with LIMITED_FEDERATION_MODE (passage 2).

**Acceptance criteria.**
- Setting WHITELIST_MODE=true triggers a warning log message
- The warning message explicitly mentions LIMITED_FEDERATION_MODE as the replacement

**Implementation notes.** Retain the deprecation check in config/initializers/deprecations.rb to maintain backward compatibility awareness.

## R093

**Title.** Enforce domain allowlist in limited federation mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must restrict federation interactions exclusively to remote domains explicitly present in the domain allowlist. All other remote domains must be treated as blocked, and domain blocklists must be ignored.

**Rationale.** The documentation states that when limited federation mode is enabled, domain blocks are ignored and domain allows are enabled (passage 2). This ensures the closed instance only communicates with approved peers.

**Acceptance criteria.**
- Federation requests from domains not in the allowlist are rejected.
- Federation requests from domains in the allowlist are processed normally.
- Domain blocklist entries do not prevent interaction with allowlisted domains.

**Implementation notes.** Verify that the federation logic checks the domain allowlist first when LIMITED_FEDERATION_MODE is true, bypassing the standard blocklist check.

## R094

**Title.** Data Purging for Non-Allowed Domains

**Description.** When switching an existing instance to limited federation mode, the system must provide a mechanism to remove existing data on non-allowed domains.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 4).

**Acceptance criteria.**
- The command 'tootctl domain purge --limited-federation-mode' successfully removes data associated with non-allowed domains.

**Implementation notes.** (none)

## R095

**Title.** Require HTTP Signature Authentication in Limited Federation Mode

**Description.** When limited federation mode is enabled, the system must require HTTP signature authentication on ActivityPub representations of public posts and profiles, as it is based on secure mode.

**Rationale.** The documentation states that limited federation mode is based on secure mode (`AUTHORIZED_FETCH`) (passage 2). Secure mode requires HTTP signature authentication on ActivityPub representations of public posts and profiles (passage 1). This ensures that only signed requests from approved instances are processed.

**Acceptance criteria.**
- ActivityPub requests without valid HTTP signatures are rejected.
- ActivityPub requests with valid HTTP signatures from allowed domains are processed.
- Profiles return only barebones technical information when no authentication is supplied.

**Implementation notes.** Ensure that the secure mode logic is fully activated when `LIMITED_FEDERATION_MODE` is true. Verify that HTTP signature validation is applied to all relevant ActivityPub endpoints.

## R096

**Title.** Enforce Domain Allowlist Over Blocklist in Limited Mode

**Description.** When limited federation mode is active, the system must ignore domain blocklists and enforce domain allowlists. Only domains explicitly added to the allowlist may interact with the instance.

**Rationale.** The documentation states that when limited federation mode is enabled, domain blocks are ignored and domain allows are enabled (passage 2). This ensures that the 'closed' nature of the instance is strictly maintained by positive authorization.

**Acceptance criteria.**
- Requests from domains in the blocklist but not in the allowlist are rejected
- Requests from domains in the allowlist are accepted
- Requests from domains in neither list are rejected

**Implementation notes.** The federation logic must check the allowlist first when LIMITED_FEDERATION_MODE is true, bypassing the standard blocklist check.

## R097

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system shall support enabling LIMITED_FEDERATION_MODE via an environment variable.

**Rationale.** The documentation states that LIMITED_FEDERATION_MODE is a setting used to restrict federation (passage 1) and that WHITELIST_MODE has been replaced by LIMITED_FEDERATION_MODE (passage 2).

**Acceptance criteria.**
- Setting the LIMITED_FEDERATION_MODE environment variable to true activates the mode.
- The system recognizes LIMITED_FEDERATION_MODE as the current configuration variable.

**Implementation notes.** (none)

## R098

**Title.** Validate environment variable configuration

**Description.** The system must correctly interpret the LIMITED_FEDERATION_MODE environment variable to enable the closed instance behavior, and must warn administrators if the deprecated WHITELIST_MODE variable is used.

**Rationale.** The documentation states that LIMITED_FEDERATION_MODE is the setting for this feature (passage 2) and that WHITELIST_MODE has been replaced with LIMITED_FEDERATION_MODE, triggering a warning (passage 19).

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE=true activates the restricted federation behavior.
- Setting WHITELIST_MODE=true triggers a deprecation warning in the logs.
- The system does not crash or behave unpredictably if both variables are set.

**Implementation notes.** Ensure the configuration initializer checks for LIMITED_FEDERATION_MODE and logs a warning if WHITELIST_MODE is present.

## R099

**Title.** Disable Public Pages and REST APIs in Limited Federation Mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must disable all public pages and certain REST APIs.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will disable all public pages and some REST APIs (passage 4).

**Acceptance criteria.**
- Public pages are inaccessible when limited federation mode is active.
- Restricted REST APIs return errors or are unavailable when limited federation mode is active.

**Implementation notes.** (none)

## R100

**Title.** Enforce Domain Allowlist in Limited Federation Mode

**Description.** When limited federation mode is enabled, the system must ignore domain blocks and enforce domain allows. Only remote domains explicitly added to the allowlist may interact with the instance.

**Rationale.** The documentation states that when limited federation mode is enabled, domain blocks are ignored and domain allows are enabled (passage 2). This ensures that only trusted, approved instances can federate.

**Acceptance criteria.**
- Requests from domains not in the allowlist are rejected.
- Requests from domains in the allowlist are processed normally.
- Domain blocklists are not applied when limited federation mode is active.

**Implementation notes.** Implement logic to bypass domain block checks when `LIMITED_FEDERATION_MODE` is true. Ensure the domain allowlist is strictly enforced for all incoming federation requests.

## R101

**Title.** Require HTTP Signature Authentication for Public Content

**Description.** In limited federation mode, the system must require HTTP signature authentication for ActivityPub representations of public posts and profiles, as this mode is based on secure mode (AUTHORIZED_FETCH).

**Rationale.** The documentation states that limited federation mode is based on secure mode (AUTHORIZED_FETCH) (passage 2), and secure mode requires HTTP signature authentication on ActivityPub representations of public posts and profiles (passage 1). This prevents unauthenticated scraping of public content.

**Acceptance criteria.**
- GET requests to public ActivityPub objects without a valid HTTP signature are rejected
- GET requests with a valid HTTP signature from an allowlisted domain are accepted
- Profiles return only barebones technical information if no authentication is supplied

**Implementation notes.** Ensure the signature verification logic is active for all public-facing ActivityPub endpoints when LIMITED_FEDERATION_MODE is true.

## R102

**Title.** Handle Existing Federated Relationships with Non-Allowed Domains

**Description.** When switching an existing instance to limited federation mode, the system must provide a mechanism to remove existing data on non-allowed domains to prevent accidental exposure.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove already existent data on non-allowed domains (passage 4).

**Acceptance criteria.**
- The 'tootctl domain purge --limited-federation-mode' command is available and functional.
- Running the command removes federated data associated with domains not in the allowlist.
- The system prevents new federation with non-allowed domains after the purge.

**Implementation notes.** Ensure the purge command is documented and tested for use during the transition to limited federation mode.

## R103

**Title.** Restrict Federation to Approved Domains

**Description.** When LIMITED_FEDERATION_MODE is true, the system shall restrict federation to manually approved servers only and enable domain allows while ignoring domain blocks.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is true, Mastodon will restrict federation to servers you have manually approved only, domain blocks are ignored, and domain allows are enabled (passage 1).

**Acceptance criteria.**
- Only remote domains on the manual allow-list can interact with the instance.
- Domain blocks are ignored when mode is enabled.
- Domain allows are enforced when mode is enabled.

**Implementation notes.** (none)

## R104

**Title.** Handle Existing Federated Data on Non-Allowed Domains

**Description.** When switching to limited federation mode, the system must provide a mechanism to remove existing data on non-allowed domains.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command 'tootctl domain purge --limited-federation-mode' should be used to remove any already existent data on non-allowed domains (passage 2).

**Acceptance criteria.**
- The command 'tootctl domain purge --limited-federation-mode' successfully removes data associated with non-allowed domains.

**Implementation notes.** (none)

## R105

**Title.** Enable Limited Federation Mode

**Description.** The system shall support enabling LIMITED_FEDERATION_MODE to restrict federation to manually approved servers only.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will restrict federation to servers you have manually approved only (passage 2).

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE to true restricts federation to approved servers.
- The setting can be configured via the environment variable.

**Implementation notes.** Note that LIMITED_FEDERATION_MODE replaced WHITELIST_MODE (passage 19).

## R106

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system must support enabling limited federation mode by setting the environment variable `LIMITED_FEDERATION_MODE` to `true`. When enabled, the instance must restrict federation to only manually approved remote domains and disable public pages and certain REST APIs.

**Rationale.** The documentation states that when `LIMITED_FEDERATION_MODE` is set to `true`, Mastodon will restrict federation to servers you have manually approved only, as well as disable all public pages and some REST APIs (passage 2).

**Acceptance criteria.**
- Setting `LIMITED_FEDERATION_MODE=true` in the environment activates the mode.
- The system rejects federation requests from domains not in the allow-list.
- Public pages return an error or are inaccessible when the mode is active.

**Implementation notes.** Ensure the configuration loader reads `LIMITED_FEDERATION_MODE` and applies the restrictions to the federation layer and web router.

## R107

**Title.** Warn Against Use of Deprecated WHITELIST_MODE Variable

**Description.** The system must warn administrators if the deprecated WHITELIST_MODE environment variable is used, directing them to use LIMITED_FEDERATION_MODE instead.

**Rationale.** The source code shows a warning message when WHITELIST_MODE is detected, stating it has been replaced with LIMITED_FEDERATION_MODE (passage 12).

**Acceptance criteria.**
- A warning is logged or displayed if WHITELIST_MODE is set in the environment.
- The warning message explicitly mentions LIMITED_FEDERATION_MODE as the replacement.
- The system does not function correctly if only WHITELIST_MODE is set without LIMITED_FEDERATION_MODE.

**Implementation notes.** Ensure the deprecation check runs early in the application startup process.

## R108

**Title.** Handle Existing Federated Relationships with Non-Allowed Domains

**Description.** When switching an existing instance to limited federation mode, the system must provide a mechanism to remove data associated with non-allowed domains to ensure compliance with the new restrictions.

**Rationale.** The documentation states that when switching an existing instance to limited federation mode, the command `tootctl domain purge --limited-federation-mode` should be used to remove any already existent data on non-allowed domains (passage 2). This prevents residual data from non-approved instances from remaining in the system.

**Acceptance criteria.**
- The `tootctl domain purge --limited-federation-mode` command is available and functional.
- Running the command removes data associated with domains not in the allowlist.
- After purging, no federated content from non-allowed domains is accessible.

**Implementation notes.** Ensure the `tootctl` command correctly identifies and purges data related to non-allowed domains. Test the command in a staging environment before production use.

## R109

**Title.** Disable Public Pages and REST APIs in Limited Federation Mode

**Description.** When LIMITED_FEDERATION_MODE is enabled, the system must disable all public pages and certain REST APIs.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will disable all public pages and some REST APIs (passage 2).

**Acceptance criteria.**
- Public pages are not accessible to unauthenticated users.
- Specified REST APIs are disabled/unreachable.

**Implementation notes.** (none)

## R110

**Title.** Enable Limited Federation Mode via Environment Variable

**Description.** The system must support enabling limited federation mode by setting the environment variable LIMITED_FEDERATION_MODE to true. When enabled, the instance must restrict federation to only manually approved remote domains.

**Rationale.** The documentation states that when LIMITED_FEDERATION_MODE is set to true, Mastodon will restrict federation to servers you have manually approved only (passage 2). This is the primary mechanism for creating a closed instance.

**Acceptance criteria.**
- Setting LIMITED_FEDERATION_MODE=true in the environment activates the mode
- The mode is reflected in the server's operational state
- Federation attempts from non-allowlisted domains are rejected

**Implementation notes.** Ensure the environment variable is read at startup and that the configuration change requires a restart or is hot-reloaded if supported.

## R111

**Title.** Disable Public Pages and REST APIs in Limited Mode

**Description.** When limited federation mode is enabled, the system must disable all public pages and specific REST APIs that are documented to be unavailable in this mode. Public-facing endpoints must not be reachable by unauthenticated or unauthorized external clients.

**Rationale.** The documentation states that when limited federation mode is enabled, it disables all public pages and some REST APIs (passage 4).

**Acceptance criteria.**
- Public timeline endpoints return an error or are inaccessible when limited federation mode is active.
- Public profile pages are not accessible without authentication or via allowed federation channels.
- REST API endpoints documented as disabled in this mode return appropriate access denied responses.

**Implementation notes.** Verify that the web app and API layers check the limited federation mode flag before serving public content.
