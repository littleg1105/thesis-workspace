# Manual reading: KC-S2-002 (109 requirements, mixed, the option is hidden)

**Story.** Bootstrap and recover the initial admin account non-interactively. As an operator, I want our CI pipeline to create the first administrator of a new Keycloak deployment without interactive prompts, and I want a documented way to regain admin access later if the admin account is lost or locked behind an OTP we can no longer complete.

**Criteria.**
1. Bootstrap credentials are supplied through environment variables, never as plain command-line text
2. The bootstrap account is marked as temporary and is removed once a permanent administrator exists
3. The pipeline can run fully unattended
4. Lost admin access can be recovered with a service account rather than a human user
5. An OTP credential blocking an admin can be removed through the documented admin API steps

## R001

**Title.** Admin access recovery via service account

**Description.** The system must provide a mechanism to recover lost administrative access using a temporary admin service account to bypass advanced authentication like OTP.

**Rationale.** The documentation states that an admin service account can be used to recover lost admin access by retrieving a credentialId and deleting the OTP credential (passage 6).

**Acceptance criteria.**
- A temporary admin service account can be created via the bootstrap-admin service command (passage 5).
- The service account can be used to authenticate via kcadm.sh (passage 6).
- An OTP credential can be removed using the retrieved credentialId via the admin API (passage 6).

**Implementation notes.** The recovery process involves using kcadm.sh to get users/{userId}/credentials and then deleting the specific credentialId (passage 6).

## R002

**Title.** Temporary status of bootstrapped admin accounts

**Description.** Accounts created via bootstrapping methods must be identified as temporary and should be manually removed after permanent access is established.

**Rationale.** The documentation states that accounts created using bootstrapping methods are temporary and should exist only for the duration necessary to gain permanent access (passage 1).

**Acceptance criteria.**
- The account is marked as temporary in the Administration Console via warning banners or labels.
- Log messages indicate the account is temporary.
- The account remains until manually removed by an administrator.

**Implementation notes.** (none)

## R003

**Title.** Documented procedure for removing blocking OTP credentials

**Description.** The system shall provide a documented procedure using the Admin API to remove or reset OTP (TOTP/WebAuthn) credentials for an admin user who is locked out due to a lost or failed OTP device. This procedure must be accessible to an operator with sufficient privileges (e.g., via a recovered service account).

**Rationale.** The user story requires that an OTP credential blocking an admin can be removed through the documented admin API steps. While the provided passages do not explicitly detail the OTP removal API, the system context lists `otp_totp` and `webauthn` as authentication methods and `admin_console` as a component. The requirement is general because the specific API endpoint for credential removal is not detailed in the provided passages, but the capability is implied by the existence of the Admin API and the need for recovery.

**Acceptance criteria.**
- Documentation describes how to use the Admin API to delete or reset OTP credentials for a user.
- An operator with admin privileges can execute this API call to unlock an admin account.
- The action is logged in the audit log.

**Implementation notes.** Ensure the Admin API endpoint for user credential management (e.g., DELETE /admin/realms/{realm}/users/{id}/credentials/{credentialId}) is accessible to admin roles. Document the specific steps in the recovery guide.

## R004

**Title.** Bootstrap accounts must be marked as temporary and auto-removed

**Description.** The system shall mark bootstrap-created admin accounts as temporary and automatically remove them once a permanent administrator account exists in the master realm. The bootstrap account shall only be created during the initial start of the Keycloak server when the master realm does not yet exist.

**Rationale.** The documentation states that the purpose of the bootstrap options is solely for bootstrapping temporary admin accounts, and these accounts will be created only during the initial start of the Keycloak server when the master realm doesn't exist yet (passage 1). The user story requires that the bootstrap account is marked as temporary and is removed once a permanent administrator exists, to minimize the window of exposure for a temporary credential.

**Acceptance criteria.**
- The bootstrap account is created only if the master realm does not exist at startup.
- The bootstrap account is flagged or tagged as temporary in the system.
- The bootstrap account is automatically deleted or disabled once a permanent admin account is created.
- The bootstrap account cannot be used to create additional permanent admin accounts without explicit operator action.

**Implementation notes.** Ensure the temporary account has a distinct role or attribute that triggers cleanup logic. The cleanup should be idempotent and logged.

## R005

**Title.** Non-interactive bootstrapping of admin credentials

**Description.** The system must allow bootstrapping of initial admin users or service accounts without interactive prompts, using environment variables for sensitive credentials.

**Rationale.** The documentation states that the --no-prompt parameter can be used to disable the prompt for parameters (passage 8). For the bootstrap-admin user command, username and password can be optionally set as environment variables (passage 9). For the bootstrap-admin service command, the client ID is optional and the client secret is required to be set as an environment variable (passage 9). Additionally, the initial admin user can be created by setting KC_BOOTSTRAP_ADMIN_USERNAME and KC_BOOTSTRAP_ADMIN_PASSWORD environment variables (passage 21).

**Acceptance criteria.**
- Admin credentials can be provided via environment variables.
- The bootstrap process can complete without any user input/prompts when --no-prompt is used or environment variables are provided.
- Sensitive credentials like passwords or client secrets are not passed as plain text in command-line arguments.

**Implementation notes.** (none)

## R006

**Title.** Bootstrap commands must be executed with all Keycloak nodes stopped

**Description.** When using the dedicated `bootstrap-admin` command, all Keycloak nodes must be stopped prior to execution. This ensures the command can safely trigger the creation of the initial master realm without conflicts.

**Rationale.** Passage 3 states that the `bootstrap-admin` command can be executed even before the first-ever start of Keycloak, but all the Keycloak nodes need to be stopped prior to using this command. Its execution will trigger the creation of the initial master realm.

**Acceptance criteria.**
- CI pipeline verifies that no Keycloak instances are running before executing `bootstrap-admin`
- The command fails or warns if Keycloak nodes are detected as running
- The initial master realm is created successfully after the command executes

**Implementation notes.** Add a pre-check step in the CI pipeline to ensure Keycloak services are stopped. Use the `--optimized` flag if using an optimized build to skip the build check.

## R007

**Title.** Blocking OTP credentials must be removable via admin API

**Description.** If an admin account is locked behind an OTP that can no longer be completed, the OTP credential must be removable using the Keycloak admin API. The process involves retrieving the credential ID and deleting the specific credential object.

**Rationale.** The documentation states that the retrieved ID (of the OTP credential) can be used to remove the advanced authentication method using the command `bin/kcadm.sh delete users/{userId}/credentials/{credentialId}` (passage 6).

**Acceptance criteria.**
- The admin API allows listing user credentials to identify the OTP credential ID.
- The admin API allows deleting a specific credential by ID.
- After deletion, the admin can log in without the OTP challenge.

**Implementation notes.** Use `kcadm.sh get users/{userId}/credentials` to find the `otp` type credential, then `kcadm.sh delete users/{userId}/credentials/{credentialId}` to remove it.

## R008

**Title.** Non-interactive bootstrapping of admin credentials via environment variables

**Description.** The system must allow the bootstrapping of temporary admin users and service accounts without interactive prompts by using environment variables for sensitive credentials.

**Rationale.** The documentation states that the bootstrap-admin user command can use environment variables for username and password, and the bootstrap-admin service command can use environment variables for the client secret (passages 3, 4).

**Acceptance criteria.**
- Admin user bootstrapping can be completed using --username:env and --password:env.
- Admin service account bootstrapping can be completed using --client-secret:env.
- The process does not require manual user input when environment variables are provided.

**Implementation notes.** Ensure that sensitive values like passwords and client secrets are retrieved from the environment and not logged in plain text.

## R009

**Title.** Bootstrap accounts must be marked as temporary

**Description.** Accounts created via the bootstrap mechanism must be treated as temporary. The system must indicate to administrators that the account is temporary through UI/UX elements such as warning banners, labels, and log messages. The account should exist only for the duration necessary to gain permanent admin access.

**Rationale.** The documentation states that a user or service admin account created using the bootstrap methods is temporary and should exist only for the duration necessary to perform operations needed to gain permanent and more secure admin access (passage 1). Various UI/UX elements will indicate to a Keycloak administrator that the account is temporary (passage 1).

**Acceptance criteria.**
- The Administration Console displays a warning banner indicating the admin account is temporary.
- Log messages identify the bootstrap account as temporary.
- Documentation or UI prompts remind the administrator to remove the temporary account.

**Implementation notes.** Ensure the Keycloak version supports the temporary account labeling. Monitor logs for the temporary account status.

## R010

**Title.** Admin access recovery via service account

**Description.** The system must allow for the recovery of administrative access to a realm by using a temporary admin service account to remove advanced authentication methods like OTP.

**Rationale.** The documentation states that to recover lost admin access in a realm with enforced advanced authentication, an admin service account can be created (passage 6). This service account can then be used to retrieve a credentialId and delete the OTP credential (passage 6).

**Acceptance criteria.**
- A temporary admin service account can be created using the bootstrap-admin service command (passage 5).
- The service account can be used to authenticate and perform operations to delete an existing OTP credential (passage 6).
- The recovery process can be performed via the kcadm.sh tool.

**Implementation notes.** The service account is created in the master realm (passage 2).

## R011

**Title.** Temporary bootstrap accounts must be removed after permanent admin setup

**Description.** Once a permanent and more secure administrator account is established, the temporary bootstrap account must be manually removed. The system does not automatically delete these accounts; the operator is responsible for their removal.

**Rationale.** The documentation states that after gaining permanent and more secure admin access, the temporary account needs to be removed manually (passage 1).

**Acceptance criteria.**
- A procedure exists to delete the temporary bootstrap account after permanent admin creation.
- The temporary account is no longer active in the master realm after the permanent admin is set up.
- Audit logs confirm the deletion of the temporary account.

**Implementation notes.** Include a step in the CI/CD pipeline or runbook to delete the `temp-admin` (or custom-named) bootstrap user/service account after the permanent admin is configured.

## R012

**Title.** Temporary status for bootstrapped admin accounts

**Description.** Accounts created via bootstrapping methods must be identified as temporary and should be removed after permanent access is established.

**Rationale.** The documentation states that a user or service admin account created via the described methods is temporary and should exist only for the duration necessary to perform operations to gain permanent access (passage 1).

**Acceptance criteria.**
- Bootstrapped accounts are marked as temporary in the Administration Console and logs.
- The administrator is able to manually remove the temporary account after permanent access is secured.

**Implementation notes.** (none)

## R013

**Title.** Temporary status of bootstrap admin accounts

**Description.** Accounts created via bootstrapping methods must be identified as temporary and should be removed manually after permanent access is established.

**Rationale.** The documentation states that a user or service admin account created using bootstrapping methods is temporary and should exist only for the duration necessary to perform operations to gain permanent access (passage 1, 2).

**Acceptance criteria.**
- Bootstrap accounts are marked as temporary in the Administration Console via warning banners or labels.
- Bootstrap accounts are identified in logs as temporary.
- The system does not automatically delete these accounts; they require manual removal.

**Implementation notes.** (none)

## R014

**Title.** Support non-interactive bootstrap for CI/CD pipelines

**Description.** The system shall support fully unattended execution of the `bootstrap-admin` commands by allowing all required parameters to be provided via environment variables or configuration files, eliminating the need for interactive prompts when these sources are correctly configured.

**Rationale.** The documentation states that if no corresponding environment variables or additional parameters are set, the user will be prompted to enter the required information (passage 2 and 3). Conversely, if environment variables are set, the prompt is bypassed. The user story requires the pipeline to run fully unattended.

**Acceptance criteria.**
- Running `bin/kc.sh bootstrap-admin user` with valid `--username:env` and `--password:env` variables does not trigger an interactive prompt.
- Running `bin/kc.sh bootstrap-admin service` with valid `--client-id:env` and `--client-secret:env` variables does not trigger an interactive prompt.
- The command exits with a success code without user interaction when all required variables are present.

**Implementation notes.** Ensure that the presence of the `:env` suffix or valid environment variables suppresses the interactive prompt logic in the CLI handler.

## R015

**Title.** Admin access recovery via service account and API

**Description.** The system must provide a mechanism to recover lost admin access by creating a temporary admin service account and using the admin API to remove blocking authentication methods like OTP.

**Rationale.** The documentation states that an admin service account can be created to recover lost admin access (passage 6). It also describes using kcadm.sh to get credentials and delete an OTP credential (passage 6).

**Acceptance criteria.**
- A temporary admin service account can be created via the bootstrap-admin command (passage 5).
- An administrator can use the kcadm.sh tool to retrieve a credentialId and delete an OTP credential to regain access (passage 6).

**Implementation notes.** Recovery involves creating a service account, authenticating with it, and then using the API to delete the specific credential (e.g., OTP) that is blocking access.

## R016

**Title.** Bootstrap account must be marked as temporary

**Description.** The account created during the bootstrap process must be treated as temporary. The system must indicate to administrators that the account is temporary through UI/UX elements (such as the Administration Console warning banner, labels, and log messages). The account should exist only for the duration necessary to perform operations needed to gain permanent and more secure admin access.

**Rationale.** Passage 1 states that a user or service admin account created using the described methods is temporary. It specifies that the account should exist only for the duration necessary to perform operations needed to gain permanent and more secure admin access. It also states that various UI/UX elements, such as the Administration Console warning banner, labels, and log messages, will indicate to a Keycloak administrator that the account is temporary.

**Acceptance criteria.**
- The Administration Console displays a warning banner or label indicating the admin account is temporary.
- Log messages generated during bootstrap or subsequent logins identify the account as temporary.
- Documentation or system prompts remind the operator to remove the temporary account after permanent admin access is established.

**Implementation notes.** Ensure the Keycloak version used supports the temporary admin account indicators. Verify that the warning banner is visible in the Admin Console when logged in as the bootstrap user.

## R017

**Title.** OTP credentials blocking admin access must be removable via API

**Description.** If an admin account is locked behind an OTP credential that can no longer be completed, the blocking OTP credential must be removable through the documented Admin API steps. This allows the admin to regain access by removing the MFA requirement temporarily.

**Rationale.** The documentation states that the retrieved `credentialId` for the OTP credential can be used to remove the advanced authentication method (in our case, OTP) using the command `bin/kcadm.sh delete users/{userId}/credentials/{credentialId}` (passage 6). This is part of the process to regain access to the realm with increased security.

**Acceptance criteria.**
- The OTP credential ID can be retrieved using `kcadm.sh get users/{userId}/credentials`.
- The OTP credential can be deleted using `kcadm.sh delete users/{userId}/credentials/{credentialId}`.
- After deletion, the admin can log in without the OTP challenge.

**Implementation notes.** Use the Admin API to list user credentials, identify the OTP credential by type, and delete it. Ensure this operation is logged and audited.

## R018

**Title.** Lost admin access must be recoverable via service account

**Description.** In scenarios where admin access is lost (e.g., locked behind OTP), the recovery process must use a temporary admin service account rather than a human user account. The service account must be created using the `bootstrap-admin service` command and used to authenticate via `kcadm.sh` to perform recovery operations.

**Rationale.** The documentation states that in automated scenarios, a temporary admin service account can be a more suitable alternative to a temporary admin user, and that for recovering lost admin access where advanced authentication methods are enforced, the admin service account needs to be created (passage 5, passage 6).

**Acceptance criteria.**
- The recovery procedure uses the `bootstrap-admin service` command to create a service account.
- The `kcadm.sh` tool is configured to use the service account credentials for authentication.
- The service account is used to perform the necessary recovery operations (e.g., removing OTP credentials).

**Implementation notes.** Document the recovery procedure to use `bin/kc.sh bootstrap-admin service` followed by `bin/kcadm.sh config credentials` with the service account client ID and secret.

## R019

**Title.** Temporary nature of bootstrap accounts

**Description.** Bootstrap admin accounts must be temporary and removed once a permanent administrator is established.

**Rationale.** The user story requires that bootstrap accounts are marked as temporary and removed once a permanent administrator exists.

**Acceptance criteria.**
- The system identifies bootstrap accounts as temporary.
- The system provides a mechanism to remove the bootstrap account after a permanent administrator is created.

**Implementation notes.** (none)

## R020

**Title.** Temporary status for bootstrapped admin accounts

**Description.** Accounts created via bootstrapping methods must be identified as temporary and should be removed after permanent access is established.

**Rationale.** The documentation states that accounts created using bootstrapping methods are temporary and should exist only for the duration necessary to gain permanent access (passage 1).

**Acceptance criteria.**
- Bootstrapped accounts are marked as temporary in the system.
- UI/UX elements (Administration Console banner, labels, log messages) indicate the account is temporary.

**Implementation notes.** (none)

## R021

**Title.** Non-interactive bootstrapping of admin credentials

**Description.** The system must allow the creation of initial admin users or service accounts without interactive prompts, specifically by using the --no-prompt parameter and supplying credentials via environment variables.

**Rationale.** The documentation states that the --no-prompt parameter can be used to disable the prompt for parameters and that credentials like passwords or client secrets can be retrieved from environment variables (passage 4, 5, 8, 9). Initial admin users can also be created by setting KC_BOOTSTRAP_ADMIN_USERNAME and KC_BOOTSTRAP_ADMIN_PASSWORD environment variables (passage 15).

**Acceptance criteria.**
- Admin user/service account can be created using the --no-prompt flag.
- Credentials can be passed via environment variables (e.g., --password:env or KC_BOOTSTRAP_ADMIN_PASSWORD).
- The bootstrap process completes without requiring manual user input.

**Implementation notes.** Ensure the --no-prompt flag causes the command to fail with an error if required environment variables are missing instead of prompting.

## R022

**Title.** Admin access recovery via service account and API

**Description.** Lost admin access must be recoverable by creating an admin service account and using the admin API to remove blocking authentication methods like OTP.

**Rationale.** The documentation states that an admin service account can be created to recover lost admin access (passage 6), and the kcadm.sh tool can be used to delete OTP credentials (passage 6).

**Acceptance criteria.**
- A temporary admin service account can be created to regain access.
- The kcadm.sh tool can be used to retrieve credential IDs and delete OTP credentials to remove authentication blocks.

**Implementation notes.** Recovery involves using kcadm.sh to get users/{userId}/credentials and then deleting the specific credentialId.

## R023

**Title.** Pipeline must run fully unattended using --no-prompt

**Description.** The CI pipeline must execute the bootstrap-admin command with the `--no-prompt` parameter to disable interactive prompts. If required parameters are not provided via environment variables or command-line options, the command must fail with an error rather than waiting for user input.

**Rationale.** Passage 8 states that the `--no-prompt` parameter can be used to disable the prompt for the parameters. It explicitly states that if no corresponding environment variable is set, the command will fail with an error message indicating that the required password parameter is missing. This allows the pipeline to run fully unattended.

**Acceptance criteria.**
- Bootstrap commands in CI include the `--no-prompt` parameter
- The command fails immediately with an error if required credentials are missing
- The pipeline does not hang waiting for interactive input

**Implementation notes.** Always include `--no-prompt` in bootstrap-admin commands in CI. Ensure all required parameters are provided via environment variables or command-line options to avoid failures.

## R024

**Title.** Bootstrap accounts must be created only during initial startup or via dedicated command

**Description.** Bootstrap admin accounts must be created only during the initial start of the Keycloak server when the master realm doesn't exist yet, or via the dedicated `bootstrap-admin` command. The startup options to bootstrap admin accounts must be ignored if the master realm already exists. The `bootstrap-admin` command must be executed with all Keycloak nodes stopped.

**Rationale.** Passage 2 states that the accounts are always created in the master realm and will be created only during the initial start of the Keycloak server when the master realm doesn't exist yet. Passage 3 states that the `bootstrap-admin` command can be executed even before the first-ever start of Keycloak, but all Keycloak nodes need to be stopped prior to using this command. It also states that its execution will trigger the creation of the initial master realm, and as a result, the startup options to bootstrap the admin user and service account will be ignored later when the server is started for the first time.

**Acceptance criteria.**
- Bootstrap accounts are not created if the master realm already exists
- The `bootstrap-admin` command fails or warns if Keycloak nodes are not stopped
- Startup bootstrap options are ignored after the initial master realm is created

**Implementation notes.** Ensure the CI pipeline checks for the existence of the master realm before attempting to bootstrap. Document the requirement to stop all Keycloak nodes before using the `bootstrap-admin` command.

## R025

**Title.** Admin access recovery via service account

**Description.** The system must provide a mechanism to recover lost administrative access by using a temporary admin service account to remove advanced authentication methods like OTP.

**Rationale.** The documentation states that to recover lost admin access for a realm with advanced authentication enforced, an admin service account can be used to retrieve a credentialId and delete the OTP credential (passage 6).

**Acceptance criteria.**
- A service account can be created via the bootstrap-admin command (passage 5).
- The service account can be used to authenticate via kcadm.sh (passage 6).
- The service account can be used to delete an existing OTP credential from a user (passage 6).

**Implementation notes.** The recovery process involves using kcadm.sh to get credentials and then deleting the specific credentialId (passage 6).

## R026

**Title.** Bootstrap execution must be non-interactive

**Description.** The bootstrap process must run without user interaction. The `--no-prompt` parameter must be used to disable prompts for missing parameters. If required parameters are not provided via environment variables or command-line options, the command must fail with an error rather than waiting for input.

**Rationale.** The documentation states that the `--no-prompt` parameter can be used to disable the prompt for parameters (passage 8). If no corresponding environment variable is set, the command will fail with an error message indicating that the required password parameter is missing (passage 8). This ensures the pipeline can run fully unattended.

**Acceptance criteria.**
- The bootstrap command includes the `--no-prompt` flag.
- The process does not hang waiting for user input when parameters are missing.
- The process exits with a non-zero status code if required credentials are missing.

**Implementation notes.** Always include `--no-prompt` in automated bootstrap scripts. Validate that all required environment variables are set before invoking the command.

## R027

**Title.** Non-interactive bootstrapping of admin credentials via environment variables

**Description.** The system must allow the bootstrapping of temporary admin users and service accounts using environment variables to avoid plain text command-line arguments and interactive prompts.

**Rationale.** The documentation states that the bootstrap-admin user command can use environment variables for username and password, and the bootstrap-admin service command can use environment variables for the client secret (passages 3, 4).

**Acceptance criteria.**
- Admin user bootstrapping can be completed using --username:env and --password:env.
- Admin service account bootstrapping can be completed using --client-secret:env.
- The process can be completed without manual user input (non-interactively).

**Implementation notes.** Ensure that the :env suffix is supported for the specified parameters as shown in the documentation.

## R028

**Title.** Temporary status of bootstrapped admin accounts

**Description.** Accounts created through bootstrapping mechanisms must be identified as temporary and should be manually removed after permanent administrative access is established.

**Rationale.** The documentation states that a user or service admin account created using bootstrapping methods is temporary and should exist only for the duration necessary to gain permanent access, after which it needs to be removed manually (passage 1).

**Acceptance criteria.**
- The bootstrapped account is identified as temporary via UI/UX elements (Administration Console warning banner, labels) or log messages.
- The account remains in the system until a manual removal operation is performed.

**Implementation notes.** (none)

## R029

**Title.** Bootstrap-admin command must be used with all Keycloak nodes stopped

**Description.** When using the dedicated `bootstrap-admin` command to create or recover admin accounts, all Keycloak nodes must be stopped prior to execution. The command execution will trigger the creation of the initial master realm, and as a result, the startup options to bootstrap the admin user and service account will be ignored later when the server is started for the first time.

**Rationale.** Passage 3 states that the `bootstrap-admin` command can be executed even before the first-ever start of Keycloak, but all the Keycloak nodes need to be stopped prior to using this command. Its execution will trigger the creation of the initial master realm, and as a result, the startup options to bootstrap the admin user and service account will be ignored later when the server is started for the first time.

**Acceptance criteria.**
- CI pipeline verifies that all Keycloak nodes are stopped before executing `bootstrap-admin` command
- The `bootstrap-admin` command is not executed while any Keycloak node is running
- Documentation warns that startup bootstrap options will be ignored after `bootstrap-admin` command execution

**Implementation notes.** Add a pre-check step in the CI pipeline to verify that no Keycloak nodes are running before executing the `bootstrap-admin` command. Use health checks or process verification to confirm nodes are stopped.

## R030

**Title.** Bootstrap credentials must be supplied via environment variables

**Description.** The CI pipeline must supply bootstrap admin credentials (username, password, client ID, client secret) exclusively through environment variables or the `:env` parameter syntax. Plain text credentials must not appear in command-line arguments to prevent exposure in process lists or shell history.

**Rationale.** Passage 9 states that for the `bootstrap-admin` commands, username and password (or client ID and secret) can be set as environment variables using the `--username:env` and `--password:env` syntax. Passage 4 and 5 show examples using `--password:env PASS_VAR` and `--client-secret:env=SECRET_VAR`. This ensures credentials are not logged in command history or visible in process tables.

**Acceptance criteria.**
- Command-line arguments do not contain plain text passwords or secrets.
- Environment variables are used for all sensitive bootstrap parameters.
- The `:env` suffix is used for password and secret parameters in the bootstrap command.

**Implementation notes.** Use `--password:env VAR_NAME` and `--client-secret:env VAR_NAME` syntax. Ensure the CI environment securely injects these variables without logging them.

## R031

**Title.** Bootstrap accounts must be marked as temporary and auto-removed

**Description.** The system shall mark any account created via the bootstrap mechanism as temporary. These accounts shall be automatically removed or disabled once a permanent administrator account exists in the master realm. The bootstrap process shall only create these accounts during the initial start when the master realm does not yet exist.

**Rationale.** The documentation states that the purpose of these options is solely for bootstrapping temporary admin accounts, and these accounts will be created only during the initial start of the Keycloak server when the master realm doesn’t exist yet (passage 1). The user story requires that the bootstrap account is marked as temporary and is removed once a permanent administrator exists.

**Acceptance criteria.**
- Bootstrap accounts are only created if the master realm does not exist.
- Bootstrap accounts are flagged with a 'temporary' attribute in the database.
- A permanent admin account creation triggers the removal or disabling of temporary bootstrap accounts.
- Attempting to bootstrap an admin account when a master realm already exists results in no account creation.

**Implementation notes.** Implement a check in the bootstrap logic to verify the existence of the master realm. Implement a lifecycle hook or scheduled task to detect the presence of non-temporary admin users and clean up temporary ones.

## R032

**Title.** Non-interactive bootstrapping of admin credentials

**Description.** The system must allow the creation of initial admin users or service accounts without interactive prompts, specifically through the use of environment variables or the --no-prompt parameter.

**Rationale.** The documentation states that the --no-prompt parameter can be used to disable the prompt for parameters (passage 8), and credentials can be set via environment variables (passage 9, passage 15).

**Acceptance criteria.**
- Admin user/service account can be created using the bootstrap-admin command with the --no-prompt flag.
- Credentials can be provided via environment variables (e.g., KC_BOOTSTRAP_ADMIN_PASSWORD or --password:env).
- The process completes without requiring manual user input.

**Implementation notes.** Ensure that when --no-prompt is used and required environment variables are missing, the command fails with an error message (passage 8).

## R033

**Title.** Temporary status of bootstrap admin accounts

**Description.** Accounts created via bootstrapping methods must be identified as temporary and should be manually removed after permanent access is established.

**Rationale.** The documentation states that accounts created using bootstrapping methods are temporary and should exist only for the duration necessary to perform operations to gain permanent access (passage 1, 2).

**Acceptance criteria.**
- The Administration Console must display a warning banner or labels indicating the account is temporary.
- Log messages must indicate the account is temporary.

**Implementation notes.** (none)

## R034

**Title.** Bootstrap accounts must be marked as temporary

**Description.** The system shall mark bootstrap admin accounts as temporary. The system shall provide a mechanism to remove these temporary accounts once a permanent administrator exists.

**Rationale.** Passage 1 states that the purpose of these options is solely for bootstrapping temporary admin accounts. The user story acceptance criteria require that the bootstrap account is marked as temporary and is removed once a permanent administrator exists.

**Acceptance criteria.**
- The bootstrap account has a flag or attribute indicating it is temporary.
- A documented procedure exists to remove the temporary account after a permanent admin is created.
- The temporary account cannot be used to access the system after it is removed.

**Implementation notes.** Implement a flag in the user or client record to indicate temporary status. Provide an admin API endpoint or CLI command to delete the temporary account.

## R035

**Title.** Non-interactive bootstrapping of temporary admin credentials

**Description.** The system must allow the creation of temporary admin users and service accounts during initial startup or via dedicated commands without requiring interactive user input.

**Rationale.** The documentation states that Keycloak start and start-dev commands support options for bootstrapping temporary admin users and admin service accounts, and the bootstrap-admin command can be used to create them (passages 1, 2, 3).

**Acceptance criteria.**
- Admin accounts can be created using CLI parameters or environment variables without manual prompts.
- The bootstrap-admin service command can be executed in an unattended environment.

**Implementation notes.** (none)

## R036

**Title.** Blocking OTP credentials must be removable via admin API

**Description.** When an admin account is locked behind an OTP credential that can no longer be completed, the OTP credential must be removable using the documented admin API steps. This involves retrieving the credential ID via `kcadm.sh get users/{userId}/credentials` and deleting it via `kcadm.sh delete users/{userId}/credentials/{credentialId}`.

**Rationale.** Passage 6 describes the process for regaining access to a realm with lost admin access. It states that after the service account is created, authentication is required to perform operations. It specifically details retrieving the `credentialId` for the OTP credential and using the delete command to remove the advanced authentication method.

**Acceptance criteria.**
- The OTP credential ID can be retrieved using `kcadm.sh get users/{userId}/credentials`
- The OTP credential can be deleted using `kcadm.sh delete users/{userId}/credentials/{credentialId}`
- After deletion, the admin can log in without the OTP challenge

**Implementation notes.** Use the service account credentials to authenticate `kcadm.sh`. Identify the user ID of the locked admin. Retrieve the credentials list, find the entry with `type` set to `otp`, and delete it using its `credentialId`.

## R037

**Title.** Bootstrap credentials must be supplied via environment variables

**Description.** The CI pipeline must supply bootstrap admin credentials (username, password, client ID, client secret) exclusively through environment variables or the `:env` parameter syntax. Credentials must never be passed as plain text in command-line arguments to prevent exposure in process lists or shell history.

**Rationale.** The documentation states that for the `bootstrap-admin` `user` command, both username and password can be optionally set as environment variables using the `--username:env` and `--password:env` syntax (passage 9). Similarly, for the `service` command, the client secret is required to be set as an environment variable (passage 9). This aligns with the acceptance criterion that credentials are supplied through environment variables, never as plain command-line text.

**Acceptance criteria.**
- The bootstrap command uses `--password:env` or `--client-secret:env` syntax.
- No plain text passwords or secrets appear in the command-line arguments.
- Environment variables containing credentials are not logged in CI pipeline output.

**Implementation notes.** Use the `--password:env VAR_NAME` and `--client-secret:env VAR_NAME` parameters in the `bin/kc.sh bootstrap-admin` commands. Ensure CI secrets are injected as environment variables and masked in logs.

## R038

**Title.** Lost admin access must be recoverable via a service account

**Description.** If admin access is lost (e.g., due to enforced MFA), a temporary admin service account must be created using the `bootstrap-admin service` command. This service account allows authentication against the Keycloak instance to perform recovery operations without requiring a human user login.

**Rationale.** The documentation states that in automated scenarios, a temporary admin service account can be a more suitable alternative to a temporary admin user (passage 5). It also states that if passwordless or OTP is enforced, the admin service account needs to be created to recover lost admin access (passage 6).

**Acceptance criteria.**
- The `bootstrap-admin service` command can be executed to create a service account.
- The service account can be used to authenticate via `kcadm.sh` using the client ID and secret.
- The service account has sufficient permissions to manage user credentials.

**Implementation notes.** Store the service account client ID and secret securely. Use `kcadm.sh config credentials` to authenticate with the service account for recovery tasks.

## R039

**Title.** Recovery of admin access via service account

**Description.** The system must provide a mechanism to create a temporary admin service account to recover lost administrative access.

**Rationale.** The documentation states that a temporary admin service account can be created using the bin/kc.sh bootstrap-admin service command (passage 2).

**Acceptance criteria.**
- An operator can execute the bootstrap-admin service command to create a temporary admin service account.
- The service account can be used to regain access to the system.

**Implementation notes.** (none)

## R040

**Title.** Bootstrap accounts must only be created during initial server start

**Description.** The bootstrap options for creating temporary admin accounts must only take effect during the initial start of the Keycloak server when the master realm does not yet exist. If the master realm already exists, the bootstrap options must be ignored to prevent accidental creation of additional temporary admin accounts.

**Rationale.** Passage 2 states that these accounts will be created only during the initial start of the Keycloak server when the master realm doesn't exist yet. Passage 15 states that if the initial administrator already exists and the environment variables are still present at startup, an error message is shown and Keycloak ignores the values and starts up correctly.

**Acceptance criteria.**
- Bootstrap account is created only if master realm does not exist
- If master realm exists, bootstrap options are ignored
- Error message is logged if bootstrap is attempted when admin already exists
- Server starts correctly even if bootstrap is ignored

**Implementation notes.** Ensure the bootstrap logic checks for the existence of the master realm before creating the account. Log a clear message if the bootstrap is skipped because an admin already exists.

## R041

**Title.** Bootstrap credentials must be supplied via environment variables

**Description.** The CI pipeline must supply bootstrap admin credentials (username, password, client ID, client secret) exclusively through environment variables or the `--password:env` and `--client-secret:env` parameters. Credentials must never be passed as plain text in command-line arguments to prevent exposure in process lists or shell history.

**Rationale.** Passage 9 states that for the `bootstrap-admin` `user` command, both username and password can be optionally set as environment variables, and for the `service` command, the client secret is required to be set as an environment variable. Passage 4 shows the syntax `--password:env PASS_VAR` and Passage 5 shows `--client-secret:env=SECRET_VAR`. This prevents credential leakage in command-line arguments.

**Acceptance criteria.**
- Bootstrap commands in CI scripts use `--password:env` or `--client-secret:env` syntax
- No plain text passwords or secrets appear in command-line arguments in CI logs
- Environment variables containing credentials are marked as secrets in the CI platform

**Implementation notes.** Use the `--password:env <VAR_NAME>` and `--client-secret:env <VAR_NAME>` syntax as documented in passages 4 and 5. Ensure the CI platform masks these environment variables in logs.

## R042

**Title.** Admin recovery must support service accounts for unattended operation

**Description.** The system shall support the creation of a temporary admin service account using the dedicated bootstrap-admin service command. This command must allow the client ID to be omitted to use default values, and the client secret must be retrievable from an environment variable.

**Rationale.** Passage 2 states that in automated scenarios, a temporary admin service account can be a more suitable alternative to a temporary admin user. It describes the command bin/kc.sh bootstrap-admin service and notes that the client ID value can be omitted to use the default values, and the client secret is required to be set as an environment variable.

**Acceptance criteria.**
- The command bin/kc.sh bootstrap-admin service can be executed without interactive prompts when environment variables are set.
- The client ID defaults to a known value if not specified.
- The client secret is read from an environment variable and not prompted interactively.

**Implementation notes.** Ensure the bootstrap-admin service command does not fall back to interactive prompts when environment variables are provided. Document the default client ID value.

## R043

**Title.** Non-interactive bootstrapping of admin credentials

**Description.** The system must allow the creation of initial admin users or service accounts without interactive user prompts, supporting automated CI/CD pipelines.

**Rationale.** The documentation states that the --no-prompt parameter can be used to disable the prompt for parameters (passage 8) and that credentials can be set via environment variables (passage 9, 15).

**Acceptance criteria.**
- The bootstrap-admin command can be executed with the --no-prompt flag.
- Admin credentials can be provided via environment variables (e.g., KC_BOOTSTRAP_ADMIN_PASSWORD or --password:env).
- The process completes without requiring manual input in a terminal.

**Implementation notes.** Ensure that when --no-prompt is used and required environment variables are missing, the command fails with an error message (passage 8).

## R044

**Title.** OTP credentials blocking admin access must be removable via admin API

**Description.** When an admin account is locked behind an OTP that can no longer be completed, the system must allow removal of the OTP credential through the documented admin API steps. This requires authentication with a service account and retrieval of the credential ID.

**Rationale.** Passage 6 explicitly describes the process: retrieve the `credentialId` for the OTP credential using `bin/kcadm.sh get users/{userId}/credentials`, then remove it using `bin/kcadm.sh delete users/{userId}/credentials/{credentialId}`. This is the documented method for removing advanced authentication methods that block admin access.

**Acceptance criteria.**
- OTP credential ID can be retrieved via admin API
- OTP credential can be deleted via admin API
- Process requires valid service account authentication
- Deletion of OTP credential restores admin access

**Implementation notes.** Follow the steps in Passage 6: 1) Configure credentials with service account, 2) Get user credentials array, 3) Find credential with type 'otp', 4) Delete the credential using its ID.

## R045

**Title.** Bootstrap credentials must be supplied via environment variables

**Description.** The CI pipeline must supply bootstrap admin credentials (username and password, or client ID and secret) exclusively through environment variables. Plain text credentials must not appear in command-line arguments to prevent exposure in process lists or shell history.

**Rationale.** The documentation states that for the `bootstrap-admin` `user` command, both username and password can be optionally set as environment variables using the `--username:env` and `--password:env` syntax (passage 9). Similarly, for the `service` command, the client secret is required to be set as an environment variable (passage 9). This aligns with the acceptance criterion that credentials are never as plain command-line text.

**Acceptance criteria.**
- The bootstrap command uses `--password:env` or `--client-secret:env` syntax.
- No plaintext passwords or secrets are visible in the command-line arguments of the bootstrap process.
- Environment variables containing credentials are not logged in CI pipeline output.

**Implementation notes.** Use the `:env` suffix in Keycloak bootstrap parameters to reference environment variables. Ensure CI secrets are injected as environment variables and not passed as CLI flags.

## R046

**Title.** Non-interactive bootstrapping of admin credentials

**Description.** The initial administrator or admin service account must be created without interactive prompts, using environment variables for sensitive credentials.

**Rationale.** The documentation states that the bootstrap-admin command can use the --no-prompt parameter to disable prompts (passage 8), and credentials like username, password, client ID, and client secret can be set via environment variables (passages 4, 5, 9, 21, 28, 29, 30).

**Acceptance criteria.**
- The bootstrap-admin command can be executed with the --no-prompt flag.
- Admin credentials (username, password, client ID, client secret) are successfully retrieved from environment variables.
- The process completes without requiring manual user input.

**Implementation notes.** Use --no-prompt when running bin/kc.sh bootstrap-admin user or service to ensure automation compatibility.

## R047

**Title.** Bootstrap accounts must be marked as temporary and removed after use

**Description.** The bootstrap admin account created during initial deployment must be treated as temporary. The system must indicate to administrators that the account is temporary through UI/UX elements such as warning banners, labels, and log messages. The account must be manually removed once a permanent and more secure admin access is established.

**Rationale.** Passage 1 states that a user or service admin account created using the bootstrap methods is temporary and should exist only for the duration necessary to perform operations needed to gain permanent and more secure admin access. After that, the account needs to be removed manually. Various UI/UX elements will indicate to a Keycloak administrator that the account is temporary.

**Acceptance criteria.**
- The Administration Console displays a warning banner indicating the admin account is temporary
- Log messages indicate when a temporary admin account is in use
- Documentation or runbook includes a step to remove the temporary admin account after permanent admin access is established

**Implementation notes.** Implement a post-deployment checklist item to verify and remove the temporary admin account. Monitor for the presence of temporary admin accounts in production environments.

## R048

**Title.** Bootstrap execution must be non-interactive

**Description.** The bootstrap-admin command must be executed with the --no-prompt parameter to ensure the pipeline runs fully unattended. If required parameters are missing and no corresponding environment variables are set, the command must fail with an error rather than waiting for user input.

**Rationale.** Passage 8 states that the --no-prompt parameter can be used to disable the prompt for parameters. It explicitly notes that if no corresponding environment variable is set, the command will fail with an error message indicating that the required password parameter is missing. This supports the acceptance criterion that the pipeline can run fully unattended.

**Acceptance criteria.**
- The bootstrap command includes the --no-prompt flag.
- The pipeline does not hang waiting for user input when credentials are provided via environment variables.
- The pipeline fails fast with a clear error if required credentials are missing.

**Implementation notes.** Always include --no-prompt in the bootstrap-admin command within the CI pipeline. Ensure all required parameters are provided via environment variables or command-line flags that do not trigger prompts.

## R049

**Title.** Recovery of admin access via service account and API

**Description.** The system must support regaining admin access by creating a temporary admin service account and using the admin API to remove blocking authentication methods like OTP.

**Rationale.** The documentation states that an admin service account can be created to recover lost admin access (passage 6) and that the kcadm.sh tool can be used to delete specific credentials, such as those of type 'otp' (passage 6).

**Acceptance criteria.**
- A temporary admin service account can be created using the bootstrap-admin service command (passage 5).
- The kcadm.sh tool can be used to authenticate with the service account (passage 6).
- The kcadm.sh tool can retrieve and delete an OTP credential via the user's credentialId (passage 6).

**Implementation notes.** (none)

## R050

**Title.** Bootstrap execution must be non-interactive

**Description.** The bootstrap process must run fully unattended without waiting for user input. The `--no-prompt` parameter must be used to disable interactive prompts for missing parameters. If required parameters are missing and not provided via environment variables, the command must fail with an error rather than hanging.

**Rationale.** The documentation states that the `--no-prompt` parameter can be used to disable the prompt for parameters (passage 8). If no corresponding environment variable is set, the command will fail with an error message indicating that the required password parameter is missing (passage 8). This supports the acceptance criterion that the pipeline can run fully unattended.

**Acceptance criteria.**
- The bootstrap command includes the `--no-prompt` flag.
- The command does not wait for stdin input during execution.
- The command exits with a non-zero status code if required credentials are missing.

**Implementation notes.** Always include `--no-prompt` in the `bootstrap-admin` command. Ensure all required parameters (username, password/client-id, client-secret) are provided via environment variables or command-line flags to prevent failure.

## R051

**Title.** Temporary bootstrap account must be removed after permanent admin setup

**Description.** The temporary bootstrap account must be manually removed once a permanent and more secure administrator account exists. The system should not automatically delete the account, but the documentation and UI must clearly instruct the operator to perform this removal.

**Rationale.** Passage 1 states that after the necessary operations to gain permanent admin access are performed, the account needs to be removed manually. This is a critical security step to reduce the attack surface by eliminating weak, temporary credentials.

**Acceptance criteria.**
- The temporary account is deleted from the master realm after permanent admin setup.
- The deletion is verified by attempting to log in with the temporary credentials (should fail).
- Documentation or UI prompts the operator to remove the temporary account.

**Implementation notes.** Include a step in the CI/CD pipeline or runbook to delete the temporary admin user or service account after the permanent admin is configured.

## R052

**Title.** Admin access recovery via service account

**Description.** The system must provide a method to recover lost administrator access by bootstrapping a temporary admin service account.

**Rationale.** The documentation states that a temporary admin service account can be created using the bin/kc.sh bootstrap-admin service command (passage 2).

**Acceptance criteria.**
- An operator can regain access to the master realm using a service account if a human user account is lost.

**Implementation notes.** (none)

## R053

**Title.** Bootstrap commands must be executed with all Keycloak nodes stopped

**Description.** When using the dedicated `bootstrap-admin` command to recover or create admin access, all Keycloak nodes must be stopped prior to execution. This ensures the command triggers the creation of the initial master realm correctly and avoids conflicts.

**Rationale.** The documentation states that all the Keycloak nodes need to be stopped prior to using the `bootstrap-admin` command (passage 3).

**Acceptance criteria.**
- The recovery procedure includes a step to stop all Keycloak instances.
- The `bootstrap-admin` command is only executed when no Keycloak server is running.
- The system verifies that no other nodes are active before proceeding.

**Implementation notes.** In a clustered environment, ensure all pods/containers are scaled down or stopped before running the bootstrap command.

## R054

**Title.** Lost admin access must be recoverable via a service account

**Description.** If admin access is lost or locked behind an authentication method that cannot be completed, the system must support recovery using a temporary admin service account. The service account must be created using the `bootstrap-admin service` command, and authentication against the Keycloak instance must be performed using the service account credentials to perform recovery operations.

**Rationale.** Passage 5 states that in automated scenarios, a temporary admin service account can be a more suitable alternative to a temporary admin user. Passage 6 states that if passwordless, OTP, or other advanced authentication methods are enforced, the admin service account needs to be created to recover lost admin access to the realm. It describes using `kcadm.sh config credentials` with the service account client name and secret to authenticate.

**Acceptance criteria.**
- A temporary admin service account can be created using `bin/kc.sh bootstrap-admin service`
- The service account can be used to authenticate via `kcadm.sh config credentials`
- Recovery operations can be performed using the service account credentials

**Implementation notes.** Document the recovery procedure using the service account. Ensure the service account client ID and secret are stored securely and can be retrieved in an emergency.

## R055

**Title.** Bootstrap credentials must be supplied via environment variables

**Description.** The CI pipeline must supply bootstrap admin credentials (username and password, or client ID and secret) exclusively through environment variables (e.g., KC_BOOTSTRAP_ADMIN_USERNAME, KC_BOOTSTRAP_ADMIN_PASSWORD) or the --password:env / --client-secret:env syntax. Credentials must never be passed as plain text command-line arguments to prevent exposure in process lists or shell history.

**Rationale.** Passage 9 states that for the bootstrap-admin user command, both username and password can be optionally set as environment variables, and for the service command, the client secret is required to be set as an environment variable. Passage 27 shows an example of using -e KC_BOOTSTRAP_ADMIN_USERNAME and -e KC_BOOTSTRAP_ADMIN_PASSWORD in a container run command. This aligns with the acceptance criterion that credentials are supplied through environment variables, never as plain command-line text.

**Acceptance criteria.**
- The CI pipeline configuration does not contain hardcoded passwords or secrets in command-line arguments.
- The bootstrap command uses the --password:env or --client-secret:env syntax or relies on KC_BOOTSTRAP_ADMIN_* environment variables.
- Process inspection during bootstrap execution does not reveal plaintext credentials in the command line.

**Implementation notes.** Use the --password:env PASS_VAR syntax for the bootstrap-admin command or set KC_BOOTSTRAP_ADMIN_PASSWORD environment variable. Ensure the environment variable is injected securely by the CI/CD platform (e.g., as a secret).

## R056

**Title.** Temporary bootstrap account must be removed after permanent admin exists

**Description.** Once a permanent and more secure administrator account is created, the temporary bootstrap account must be manually removed. The system should not automatically delete the account, but the documentation and UI must guide the operator to perform this removal.

**Rationale.** The documentation states that after gaining permanent and more secure admin access, the temporary account needs to be removed manually (passage 1). This is a critical security step to reduce the attack surface by eliminating weak or known credentials.

**Acceptance criteria.**
- The temporary admin user or service account is deleted from the master realm after permanent admin setup.
- The deletion is verified by attempting to log in with the temporary credentials, which should fail.

**Implementation notes.** Include a step in the CI/CD pipeline or runbook to delete the temporary admin user/service account after the permanent admin is configured. Use `kcadm.sh delete users/{userId}` or `kcadm.sh delete clients/{clientId}`.

## R057

**Title.** Temporary status for bootstrapped admin accounts

**Description.** Accounts created through bootstrapping methods must be identified as temporary accounts.

**Rationale.** The documentation states that a user or service admin account created using bootstrapping methods is temporary and should exist only for the duration necessary to perform operations to gain permanent access (passage 1). Various UI/UX elements, such as the Administration Console warning banner, labels, and log messages, will indicate to a Keycloak administrator that the account is temporary (passage 1).

**Acceptance criteria.**
- Bootstrapped accounts are marked as temporary in the system.
- The Administration Console displays a warning banner or labels indicating the account is temporary.

**Implementation notes.** (none)

## R058

**Title.** Non-interactive bootstrapping of admin credentials

**Description.** The system must allow bootstrapping of temporary admin users and service accounts without interactive prompts, using environment variables or command-line parameters to provide credentials.

**Rationale.** The documentation states that the bootstrap-admin command can use the --no-prompt parameter to disable prompts (passage 8), and credentials can be set via environment variables (passage 9) or specific environment variables like KC_BOOTSTRAP_ADMIN_USERNAME and KC_BOOTSTRAP_ADMIN_PASSWORD (passage 17).

**Acceptance criteria.**
- The bootstrap-admin command can be executed with the --no-prompt flag.
- Admin credentials can be provided via environment variables without manual input.
- The process completes successfully in a non-interactive shell environment.

**Implementation notes.** Ensure that when --no-prompt is used and required environment variables are missing, the command fails with an error message (passage 8).

## R059

**Title.** Temporary status of bootstrapped admin accounts

**Description.** Bootstrapped admin accounts must be treated as temporary and removed once a permanent administrator is established.

**Rationale.** The user story requires that the bootstrap account is marked as temporary and is removed once a permanent administrator exists.

**Acceptance criteria.**
- A mechanism exists to identify accounts created via bootstrap commands.
- The system allows for the removal of these accounts after permanent admin setup.

**Implementation notes.** (none)

## R060

**Title.** Lost admin access must be recoverable using a service account

**Description.** If admin access is lost (e.g., due to enforced OTP or password reset), the system must support recovery using a temporary admin service account. The service account must be able to authenticate against the Keycloak instance and perform administrative operations via the admin API.

**Rationale.** Passage 6 describes regaining access to a realm with lost admin access by creating an admin service account. It shows how to configure credentials for the service account and use it to perform operations like removing OTP credentials. Passage 5 documents the creation of a temporary admin service account.

**Acceptance criteria.**
- Service account can be created for admin recovery
- Service account can authenticate using client ID and secret
- Service account can perform admin API operations (e.g., credential management)
- Recovery process is documented and testable

**Implementation notes.** Use `bin/kc.sh bootstrap-admin service` to create the recovery service account. Store the client ID and secret securely. Use `kcadm.sh config credentials` to authenticate with the service account for recovery operations.

## R061

**Title.** Bootstrap process must run unattended without interactive prompts

**Description.** The bootstrap command must be executed with the `--no-prompt` parameter to disable interactive prompts for username, password, or client ID. If required parameters are missing and not provided via environment variables, the command must fail with a clear error message rather than hanging waiting for input.

**Rationale.** Passage 8 documents the `--no-prompt` parameter which disables prompts. It states that if no corresponding environment variable is set, the command will fail with an error message indicating the required parameter is missing. This is essential for CI/CD pipelines that cannot handle interactive input.

**Acceptance criteria.**
- Bootstrap command includes `--no-prompt` parameter
- Command fails immediately with error if required env vars are missing
- No interactive input is required during bootstrap execution

**Implementation notes.** Always include `--no-prompt` in bootstrap commands. Ensure all required parameters (username, password/client ID, password/client secret) are provided via environment variables or CLI parameters before execution.

## R062

**Title.** Temporary nature of bootstrapped admin accounts

**Description.** Bootstrapped admin accounts must be temporary and removed once a permanent administrator is established.

**Rationale.** The user story requires that the bootstrap account is marked as temporary and removed once a permanent administrator exists.

**Acceptance criteria.**
- The system identifies bootstrapped accounts as temporary.
- The system removes the bootstrap account after a permanent administrator is created.

**Implementation notes.** (none)

## R063

**Title.** Temporary bootstrap account must be removed after permanent admin setup

**Description.** Once a permanent and more secure administrator account exists, the temporary bootstrap account must be removed manually. The CI pipeline or operational runbook must include a step to verify the existence of a permanent admin and then delete the temporary bootstrap account.

**Rationale.** Passage 1 states that after the necessary operations to gain permanent and more secure admin access are performed, the temporary account needs to be removed manually. This aligns with the acceptance criterion that the bootstrap account is removed once a permanent administrator exists.

**Acceptance criteria.**
- A documented procedure exists for removing the temporary bootstrap account.
- The temporary account is deleted from the master realm after a permanent admin account is created and verified.
- The system no longer allows login with the temporary bootstrap credentials after removal.

**Implementation notes.** Add a post-bootstrap step in the CI pipeline or operational checklist to delete the temporary user/service account using kcadm.sh or the Admin Console once the permanent admin is configured.

## R064

**Title.** Non-interactive bootstrapping of admin credentials

**Description.** The initial administrator credentials must be provided via environment variables or command-line parameters to allow for unattended deployment without interactive prompts.

**Rationale.** The documentation states that bootstrap-admin command can use environment variables for username and password (passage 4, 9) and that initial admin users can be created using KC_BOOTSTRAP_ADMIN_USERNAME and KC_BOOTSTRAP_ADMIN_PASSWORD environment variables (passage 21). To ensure the process is unattended, the --no-prompt parameter can be used (passage 8).

**Acceptance criteria.**
- The bootstrap process completes without requiring user input in a CI/CD environment.
- Credentials are successfully passed using environment variables (e.g., KC_BOOTSTRAP_ADMIN_PASSWORD or --password:env).
- The --no-prompt flag is supported to prevent execution failure when interactive input is unavailable.

**Implementation notes.** Use --no-prompt when omitting interactive parameters to prevent the command from failing.

## R065

**Title.** Lost admin access must be recoverable via a service account

**Description.** If admin access is lost (e.g., locked behind OTP), a temporary admin service account must be created using the `bootstrap-admin service` command. This service account allows authentication against the Keycloak instance to perform recovery operations without requiring human user interaction.

**Rationale.** Passage 5 states that in automated scenarios, a temporary admin service account can be a more suitable alternative to a temporary admin user. Passage 6 describes how the admin service account needs to be created to recover lost admin access to the realm when advanced authentication methods are enforced.

**Acceptance criteria.**
- The `bootstrap-admin service` command can be executed to create a service account for recovery
- The service account can be used with `kcadm.sh` to authenticate and perform admin operations
- The recovery process does not require completing the blocked OTP challenge

**Implementation notes.** Use `bin/kc.sh bootstrap-admin service --client-id <id> --client-secret:env <VAR> --no-prompt` to create the service account. Use the client ID and secret to configure `kcadm.sh` credentials for recovery operations.

## R066

**Title.** Bootstrap execution must be non-interactive

**Description.** The CI pipeline must execute the bootstrap-admin command with the `--no-prompt` parameter to ensure the process runs fully unattended. If required parameters are missing from environment variables, the command must fail with an error rather than waiting for user input.

**Rationale.** The documentation states that the `--no-prompt` parameter can be used to disable the prompt for parameters, and if no corresponding environment variable is set, the command will fail with an error message (passage 8). The user story requires the pipeline to run fully unattended.

**Acceptance criteria.**
- The bootstrap command includes the `--no-prompt` flag.
- The CI pipeline does not hang or wait for stdin input during the bootstrap process.
- If a required credential environment variable is missing, the command exits with a non-zero status code and an error message.

**Implementation notes.** Always include `--no-prompt` in the bootstrap-admin command within the CI pipeline. Validate that all required environment variables are set before invoking the command.

## R067

**Title.** Temporary status of bootstrap admin accounts

**Description.** Accounts created via bootstrapping methods must be identified as temporary and should be manually removed after permanent access is established.

**Rationale.** The documentation states that a user or service admin account created using bootstrapping methods is temporary and should exist only for the duration necessary to perform operations to gain permanent access (passage 1, passage 2).

**Acceptance criteria.**
- The account is marked as temporary in the Administration Console via warning banners or labels.
- Log messages indicate the account is temporary.
- The account remains until manually removed.

**Implementation notes.** (none)

## R068

**Title.** Secure handling of bootstrap credentials via environment variables

**Description.** Sensitive bootstrap credentials, such as passwords and client secrets, must be supplied via environment variables rather than plain text command-line arguments.

**Rationale.** The documentation states that for the bootstrap-admin user command, the password can be set as an environment variable, and for the service command, the client secret is required to be set as an environment variable (passages 3, 4).

**Acceptance criteria.**
- The bootstrap-admin user command supports the --password:env flag.
- The bootstrap-admin service command supports the --client-secret:env flag.
- Credentials passed via environment variables are not visible in process lists as plain text.

**Implementation notes.** (none)

## R069

**Title.** Bootstrap credentials must be supplied via environment variables

**Description.** The system shall accept bootstrap credentials (username, password, client ID, client secret) exclusively through environment variables or configuration sources that do not expose values in process command-line arguments. Plain text credentials passed as CLI parameters (e.g., --bootstrap-admin-password pass) must not be used in automated pipelines.

**Rationale.** Passage 4 states that for the bootstrap-admin user command, both username and password can be optionally set as environment variables using the --username:env and --password:env syntax. Passage 2 states that for the bootstrap-admin service command, the client secret is required to be set as an environment variable. This prevents credential leakage via process listing or shell history.

**Acceptance criteria.**
- The CI pipeline configuration uses --password:env or --client-secret:env syntax for all bootstrap credentials.
- No bootstrap credential values appear in the command-line arguments of the keycloak process.
- Environment variables containing bootstrap credentials are not logged or printed to stdout/stderr.

**Implementation notes.** Use the :env suffix syntax for all sensitive parameters in the bootstrap-admin command. Ensure the CI system masks these environment variables in logs.

## R070

**Title.** Bootstrap account must be marked as temporary and removed after use

**Description.** The bootstrapped admin account must be treated as temporary. The system must indicate to administrators that the account is temporary via UI/UX elements such as warning banners, labels, and log messages. The account must be manually removed once a permanent administrator with more secure access has been established.

**Rationale.** Passage 1 states that a user or service admin account created using the described methods is temporary and should exist only for the duration necessary to perform operations needed to gain permanent and more secure admin access. It explicitly states that after that, the account needs to be removed manually, and that various UI/UX elements will indicate to a Keycloak administrator that the account is temporary.

**Acceptance criteria.**
- The Administration Console displays a warning banner indicating the admin account is temporary
- Log messages indicate the account is temporary
- Documentation or runbook includes a step to remove the temporary account after permanent admin is set up

**Implementation notes.** Ensure the CI pipeline includes a post-bootstrap step or runbook instruction to delete the temporary admin account after a permanent admin is created and verified.

## R071

**Title.** OTP credentials blocking admin access must be removable via API

**Description.** The system must provide a documented API method to retrieve and remove specific credentials (such as OTP) from a user account. This allows an administrator (or service account) to unblock an admin account that is locked behind an OTP that can no longer be completed.

**Rationale.** Passage 6 describes the process of retrieving the `credentialId` for an OTP credential using `bin/kcadm.sh get users/{userId}/credentials` and then removing it using `bin/kcadm.sh delete users/{userId}/credentials/{credentialId}`. This is a critical recovery mechanism for locked-out admins.

**Acceptance criteria.**
- The admin API allows listing user credentials.
- The admin API allows deleting specific credentials by ID.
- The process is documented for operators to follow during recovery.

**Implementation notes.** Ensure the `kcadm.sh` tool or equivalent API client is available in the recovery environment. Test the credential retrieval and deletion steps.

## R072

**Title.** Bootstrap account must be marked as temporary

**Description.** The account created during the bootstrap process must be explicitly identified as temporary. The system must provide UI/UX elements (such as warning banners in the Administration Console) and log messages to indicate to administrators that the account is temporary and should be removed after permanent admin access is established.

**Rationale.** The documentation states that a user or service admin account created using the bootstrap methods is temporary and should exist only for the duration necessary to perform operations needed to gain permanent and more secure admin access (passage 1). Various UI/UX elements, such as the Administration Console warning banner, labels, and log messages, will indicate to a Keycloak administrator that the account is temporary (passage 1).

**Acceptance criteria.**
- The Administration Console displays a warning banner when logged in as the bootstrap account.
- Log messages identify the account as temporary during login or creation.
- The account is labeled as temporary in the user list or account details.

**Implementation notes.** Ensure the Keycloak version supports the temporary admin account feature. Verify that the warning banner is visible in the Admin Console when using the bootstrap credentials.

## R073

**Title.** Blocking OTP credentials must be removable via admin API

**Description.** When an admin account is locked behind an OTP credential that can no longer be completed, the system must allow the removal of that specific OTP credential using the documented admin API steps. This involves retrieving the credential ID and deleting the credential using kcadm.sh.

**Rationale.** Passage 6 describes the process of regaining access to a realm with increased security. It states that after creating a service account and authenticating, the credentialId for the OTP credential can be retrieved using bin/kcadm.sh get users/{userId}/credentials. It then states that the retrieved ID can be used to remove the advanced authentication method (OTP) using bin/kcadm.sh delete users/{userId}/credentials/{credentialId}.

**Acceptance criteria.**
- The OTP credential ID can be retrieved using the kcadm.sh get users/{userId}/credentials command.
- The OTP credential can be deleted using the kcadm.sh delete users/{userId}/credentials/{credentialId} command.
- After deletion, the admin account can authenticate without the OTP factor.

**Implementation notes.** Document the exact kcadm.sh commands for retrieving and deleting the OTP credential. Ensure the operator has the necessary permissions to access the user's credentials and modify them.

## R074

**Title.** Bootstrap account must be marked as temporary

**Description.** The bootstrap process must create an account that is explicitly identified as temporary. The system must provide UI/UX elements (such as warning banners in the Admin Console) and log messages to indicate to administrators that the account is temporary and should be removed after permanent admin access is established.

**Rationale.** The documentation states that a user or service admin account created using the bootstrap methods is temporary, should exist only for the duration necessary to gain permanent access, and that UI/UX elements and log messages will indicate to the administrator that the account is temporary (passage 1).

**Acceptance criteria.**
- The Admin Console displays a warning banner indicating the logged-in admin account is temporary.
- Log messages generated during the bootstrap process identify the created account as temporary.
- The account is created in the master realm.

**Implementation notes.** Ensure the bootstrap command is used correctly to create a temporary account. Verify that the Admin Console warning banner is visible when logging in with the temporary account.

## R075

**Title.** Bootstrap execution must be non-interactive

**Description.** The bootstrap command must be executed with the `--no-prompt` parameter to ensure the process runs fully unattended. If required parameters are missing and not provided via environment variables, the command must fail with an error rather than waiting for user input.

**Rationale.** Passage 8 states that the `--no-prompt` parameter can be used to disable the prompt for parameters. It notes that if no corresponding environment variable is set, the command will fail with an error message indicating that the required password parameter is missing. This is essential for CI/CD pipelines that cannot handle interactive prompts.

**Acceptance criteria.**
- The bootstrap command includes the `--no-prompt` flag.
- The process does not hang waiting for user input.
- The process exits with a non-zero status code if required credentials are missing.

**Implementation notes.** Always include `--no-prompt` in the bootstrap command. Ensure all required parameters are provided via environment variables or command-line flags (non-sensitive ones).

## R076

**Title.** Bootstrap account must be marked as temporary and removed after permanent admin exists

**Description.** The bootstrapped admin account (user or service account) must be treated as temporary. The system must indicate its temporary status through UI/UX elements (warning banners, labels, log messages). The account must be manually removed once a permanent, more secure administrator account has been established.

**Rationale.** Passage 1 states that a user or service admin account created using the described methods is temporary and should exist only for the duration necessary to gain permanent admin access. It must be removed manually after that. Various UI/UX elements will indicate to the administrator that the account is temporary.

**Acceptance criteria.**
- Bootstrap account is flagged as temporary in the system
- Admin console displays warning banner indicating temporary account
- Log messages indicate the account is temporary
- Process exists to remove temporary account after permanent admin is created

**Implementation notes.** Ensure the bootstrap account is created with the temporary flag. Implement a post-bootstrap step in the CI pipeline or operational runbook to verify permanent admin creation and then delete the temporary account.

## R077

**Title.** Non-interactive bootstrapping of admin credentials

**Description.** The system must allow bootstrapping of initial admin users and service accounts without interactive prompts, using environment variables for sensitive credentials.

**Rationale.** The documentation states that the bootstrap-admin command can use the --no-prompt parameter to disable prompts (passage 8), and credentials like passwords or client secrets can be retrieved from environment variables using the :env syntax (passages 4, 5, 9). Additionally, initial admin users can be created using KC_BOOTSTRAP_ADMIN_USERNAME and KC_BOOTSTRAP_ADMIN_PASSWORD environment variables (passage 17).

**Acceptance criteria.**
- The bootstrap-admin command can complete without user input when --no-prompt is used and environment variables are provided.
- Sensitive credentials (passwords, secrets) are passed via environment variables rather than plain text command-line arguments.

**Implementation notes.** Use --no-prompt in conjunction with :env for passwords/secrets to ensure non-interactive execution in CI/CD.

## R078

**Title.** Lost admin access must be recoverable via service account

**Description.** If admin access is lost (e.g., due to enforced OTP or password reset), the system must allow recovery using a temporary admin service account. The service account must be able to authenticate and perform administrative operations via the Admin API.

**Rationale.** The documentation states that in cases where passwordless, OTP, or other advanced authentication methods are enforced, the admin service account needs to be created to recover lost admin access to the realm (passage 6). Authentication against the Keycloak instance is required to perform all necessary operations using the service account credentials (passage 6).

**Acceptance criteria.**
- A temporary admin service account can be created using the `bootstrap-admin service` command.
- The service account can authenticate using `kcadm.sh config credentials` with its client ID and secret.
- The service account can perform administrative actions (e.g., retrieving user credentials) via the Admin API.

**Implementation notes.** Use `bin/kc.sh bootstrap-admin service` to create the service account. Store the client ID and secret securely. Use `kcadm.sh` to configure credentials and perform recovery operations.

## R079

**Title.** Bootstrap accounts must be marked as temporary and removed after use

**Description.** The bootstrap process creates a temporary admin account. The system must indicate to administrators that the account is temporary via UI/UX elements (warning banners, labels, log messages). The account must be manually removed once a permanent, more secure administrator account exists.

**Rationale.** Passage 1 states that a user or service admin account created using the described methods is temporary. It should exist only for the duration necessary to perform operations needed to gain permanent and more secure admin access. After that, the account needs to be removed manually. Various UI/UX elements will indicate to a Keycloak administrator that the account is temporary.

**Acceptance criteria.**
- The Administration Console displays a warning banner indicating the admin account is temporary
- Log messages indicate the account is temporary
- A documented procedure exists for removing the temporary account after permanent admin setup

**Implementation notes.** After bootstrapping, create a permanent admin account with strong authentication (e.g., MFA) and then delete the temporary bootstrap account. Verify the temporary account is no longer active.

## R080

**Title.** OTP credentials blocking admin access must be removable via admin API

**Description.** The system shall allow an administrator with sufficient privileges to remove or reset OTP credentials (such as TOTP or WebAuthn) for a user account via the admin API. This capability must be available to resolve situations where an admin account is locked behind an OTP that can no longer be completed.

**Rationale.** The user story acceptance criteria state that an OTP credential blocking an admin can be removed through the documented admin API steps. The system context lists otp_totp and webauthn as authentication methods and mfa_methods. No specific passage describes the API endpoint, so this is a general requirement based on the story and system context.

**Acceptance criteria.**
- An admin with appropriate roles can call an API endpoint to remove a user's OTP credential.
- The API endpoint requires authentication and authorization.
- The removal of the OTP credential is logged.
- The user can re-enroll in MFA after the OTP is removed.

**Implementation notes.** Ensure the admin API endpoint for removing OTP credentials is protected by RBAC. Log all such actions with the admin's identity and the target user's identity.

## R081

**Title.** Recovery of admin access via service account

**Description.** The system must provide a mechanism to recover lost admin access by using a temporary admin service account to remove advanced authentication methods like OTP.

**Rationale.** The documentation states that if advanced authentication methods like OTP are enforced and access is lost, an admin service account can be used to retrieve a credentialId and delete the OTP credential (passage 6).

**Acceptance criteria.**
- A service account can be used to authenticate against the master realm.
- The admin API/CLI allows retrieving credentials for a user.
- The admin API/CLI allows deleting a specific credential (e.g., type 'otp') using its ID.

**Implementation notes.** (none)

## R082

**Title.** Bootstrap credentials must be supplied via environment variables

**Description.** The system shall accept bootstrap credentials (username, password, client ID, client secret) exclusively through environment variables or configuration sources that do not expose values in process command-line arguments. Plain text credentials passed as CLI parameters must not be used for production bootstrap operations.

**Rationale.** The documentation states that for the `bootstrap-admin` `user` command, both username and password can be optionally set as environment variables, and for the `bootstrap-admin` `service` command, the client secret is required to be set as an environment variable (passage 4). The user story explicitly requires that bootstrap credentials are supplied through environment variables, never as plain command-line text, to prevent credential leakage via process listing.

**Acceptance criteria.**
- The `bootstrap-admin user` command accepts `--username:env` and `--password:env` parameters.
- The `bootstrap-admin service` command accepts `--client-id:env` and `--client-secret:env` parameters.
- Process command-line arguments do not contain plaintext passwords or secrets when using environment variable syntax.
- Documentation explicitly warns against using plain CLI parameters for secrets in production.

**Implementation notes.** Ensure that the `:env` suffix syntax is correctly parsed to read from the environment rather than treating the value as a literal string. Validate that no logging or error messages echo the resolved secret values.

## R083

**Title.** OTP credentials blocking admin access must be removable via API

**Description.** The recovery procedure must include steps to retrieve the credential ID of the OTP credential blocking admin access and delete it using the Keycloak admin API. This allows the administrator to regain access to the realm.

**Rationale.** The documentation states that to regain access to a realm with lost admin access due to OTP, the admin service account is used to retrieve the `credentialId` of the OTP credential and then delete it using the `kcadm.sh delete users/{userId}/credentials/{credentialId}` command (passage 6).

**Acceptance criteria.**
- The recovery procedure includes a step to list user credentials using `kcadm.sh get users/{userId}/credentials`.
- The procedure identifies the credential with `type` set to `otp`.
- The procedure deletes the OTP credential using `kcadm.sh delete users/{userId}/credentials/{credentialId}`.

**Implementation notes.** Ensure the service account has sufficient permissions to manage user credentials in the target realm. Document the exact `kcadm.sh` commands for retrieving and deleting the OTP credential.

## R084

**Title.** Bootstrap commands must run unattended without interactive prompts

**Description.** The bootstrap-admin command must be executed with the `--no-prompt` parameter to ensure the CI pipeline runs fully unattended. If required parameters are missing and no corresponding environment variables are set, the command must fail with an error rather than waiting for user input.

**Rationale.** Passage 8 states that the `--no-prompt` parameter can be used to disable the prompt for parameters. It explicitly notes that if no corresponding environment variable is set, the command will fail with an error message indicating that the required password parameter is missing. This is essential for automated CI pipelines.

**Acceptance criteria.**
- Bootstrap commands include the `--no-prompt` flag
- The command fails immediately with a clear error if required credentials are missing
- The pipeline does not hang waiting for interactive input

**Implementation notes.** Always include `--no-prompt` in bootstrap-admin commands within CI scripts. Ensure all required parameters are provided via environment variables or command-line flags to avoid failure.

## R085

**Title.** OTP credentials blocking admin access must be removable via admin API

**Description.** If an OTP credential is blocking admin access, it must be possible to remove the credential using the documented admin API steps. The procedure must involve retrieving the credential ID using `kcadm.sh get users/{userId}/credentials` and then deleting it using `kcadm.sh delete users/{userId}/credentials/{credentialId}`.

**Rationale.** Passage 6 describes the process of regaining access when OTP is enforced. It states that after authenticating with the service account, the `credentialId` for the OTP credential can be retrieved using `bin/kcadm.sh get users/{userId}/credentials -r {realm-name}`. It then states that the retrieved ID can be used to remove the advanced authentication method using `bin/kcadm.sh delete users/{userId}/credentials/{credentialId} -r {realm-name}`.

**Acceptance criteria.**
- The OTP credential ID can be retrieved using the `kcadm.sh get users/{userId}/credentials` command
- The OTP credential can be deleted using the `kcadm.sh delete users/{userId}/credentials/{credentialId}` command
- The procedure is documented and can be executed by an operator with service account credentials

**Implementation notes.** Document the exact `kcadm.sh` commands for retrieving and deleting OTP credentials. Ensure the operator has the necessary permissions to perform these actions.

## R086

**Title.** Temporary bootstrap account must be removed after permanent admin exists

**Description.** Once a permanent administrator account is created, the temporary bootstrap account must be manually removed from the system. The CI pipeline or operational runbook must include a step to verify the existence of a permanent admin and then delete the temporary account.

**Rationale.** The documentation states that the temporary account needs to be removed manually after the duration necessary to perform operations needed to gain permanent and more secure admin access (passage 1).

**Acceptance criteria.**
- A procedure exists to delete the temporary bootstrap account after a permanent admin is created.
- The temporary account is no longer present in the master realm after the removal procedure is executed.
- The removal of the temporary account is logged.

**Implementation notes.** Add a post-bootstrap step in the CI pipeline or operational runbook to delete the temporary admin user or service account using `kcadm.sh` once a permanent admin is verified.

## R087

**Title.** Lost admin access must be recoverable via service account

**Description.** If admin access is lost (e.g., due to enforced OTP or password lockout), the system must allow recovery using a temporary admin service account. The service account must be able to authenticate against the Keycloak instance to perform administrative operations, such as removing blocking credentials.

**Rationale.** Passage 6 states that in cases where passwordless, OTP, or other advanced authentication methods are enforced, an admin service account needs to be created to recover lost admin access. It describes using `kcadm.sh config credentials` with the service account's client name and secret to authenticate and perform operations.

**Acceptance criteria.**
- A service account can be used to authenticate to the Keycloak admin API.
- The service account has sufficient permissions to modify user credentials.
- The recovery process is documented and tested.

**Implementation notes.** Ensure the bootstrap process can create a service account with admin privileges. Test the recovery procedure by locking an admin account with OTP and using the service account to remove the OTP credential.

## R088

**Title.** Bootstrap credentials must be supplied via environment variables

**Description.** The CI pipeline must supply bootstrap admin credentials (username, password, client ID, client secret) exclusively through environment variables or the `:env` parameter syntax. Credentials must never be passed as plain text in command-line arguments to prevent exposure in process lists or shell history.

**Rationale.** Passage 9 states that for the `bootstrap-admin` `user` command, both username and password can be optionally set as environment variables using the `--username:env` and `--password:env` syntax. Passage 4 shows the command `bin/kc.sh bootstrap-admin user --username tmpadm --password:env PASS_VAR` where the password is retrieved from an environment variable. This ensures sensitive data is not exposed in command-line arguments.

**Acceptance criteria.**
- Bootstrap commands in CI scripts use `--password:env` or `--client-secret:env` syntax
- No bootstrap credentials appear as plain text in command-line arguments
- Environment variables containing credentials are not logged in CI output

**Implementation notes.** Use the `--password:env VAR_NAME` and `--client-secret:env VAR_NAME` syntax for the `bootstrap-admin` command. Ensure CI secrets are injected as environment variables and masked in logs.

## R089

**Title.** Lost admin access must be recoverable via service account

**Description.** When admin access is lost or locked behind an authentication method that can no longer be completed, the system must support recovery using a temporary admin service account. The service account must be created using the dedicated `bootstrap-admin service` command, and authentication against the Keycloak instance must be performed using the service account credentials to perform recovery operations.

**Rationale.** Passage 6 states that passwordless, OTP, or other advanced authentication methods can be enforced for a realm with lost admin access. In such a case, the admin service account needs to be created to recover lost admin access to the realm. After the service account is created, authentication against the Keycloak instance is required to perform all necessary operations using `kcadm.sh config credentials` with the service account client name and secret.

**Acceptance criteria.**
- A temporary admin service account can be created using `bin/kc.sh bootstrap-admin service` when admin access is lost
- The service account can be used to authenticate via `kcadm.sh config credentials` to perform recovery operations
- The recovery process does not require completing the blocked authentication method (e.g., OTP)

**Implementation notes.** Document the recovery procedure including the exact `kcadm.sh` commands to configure credentials and perform recovery operations. Ensure the service account secret is stored securely and accessible to operators during recovery.

## R090

**Title.** Bootstrap credentials must be supplied via environment variables

**Description.** The system shall accept bootstrap credentials (username, password, client ID, client secret) exclusively through environment variables or configuration sources that do not expose values in process command-line arguments. Plain text credentials passed as CLI parameters must not be used for production bootstrap operations.

**Rationale.** The documentation states that for the `bootstrap-admin` `user` command, both username and password can be optionally set as environment variables, and for the `bootstrap-admin` `service` command, the client secret is required to be set as an environment variable (passage 4). The user story explicitly requires that bootstrap credentials are supplied through environment variables, never as plain command-line text, to prevent credential leakage via process listing or shell history.

**Acceptance criteria.**
- The `bootstrap-admin user` command accepts `--username:env` and `--password:env` parameters that read values from environment variables.
- The `bootstrap-admin service` command accepts `--client-secret:env` parameter that reads the secret from an environment variable.
- No bootstrap credential is logged or exposed in the process command line when using environment variable syntax.
- CI pipeline scripts do not contain hardcoded credentials in command-line arguments.

**Implementation notes.** Use the `:env` suffix syntax for sensitive parameters (e.g., `--password:env PASS_VAR`) as documented. Ensure CI/CD secrets are injected as environment variables at runtime and not baked into scripts or container images.

## R091

**Title.** Lost admin access recovery must be documented and non-interactive

**Description.** The system shall provide a documented, non-interactive method to recover admin access when the primary admin account is locked or inaccessible. This method must allow the creation of a new temporary admin service account or user via the bootstrap-admin command.

**Rationale.** Passage 1 states that for recovering lost admin access, use the dedicated command described in the sections below. Passages 2 and 3 describe the dedicated commands for creating service accounts and users, respectively, which can be run non-interactively using environment variables.

**Acceptance criteria.**
- Documentation exists describing how to use the bootstrap-admin command to recover admin access.
- The recovery process can be completed without interactive prompts when environment variables are used.
- The recovered admin account has sufficient privileges to manage the realm.

**Implementation notes.** Document the exact commands and environment variables required for recovery. Ensure the recovery process does not require access to the locked admin account.

## R092

**Title.** Recovery of admin access via service account

**Description.** The system must provide a mechanism to recover lost admin access by using a service account to remove advanced authentication methods like OTP.

**Rationale.** The documentation states that if advanced authentication methods like OTP are enforced for a realm with lost admin access, an admin service account needs to be created to recover access (passage 6). The service account can be used to retrieve a credentialId and then delete the OTP credential (passage 6).

**Acceptance criteria.**
- A service account can be used to authenticate against the Keycloak instance to perform recovery operations.
- An administrator can use the service account to delete an OTP credential for a user via the API.

**Implementation notes.** (none)

## R093

**Title.** Admin recovery must support service account creation

**Description.** The system shall provide a dedicated command to create a temporary admin service account for recovering lost admin access. This service account shall be created in the master realm and shall allow the operator to regain administrative control without requiring a human user account.

**Rationale.** The documentation states that in automated scenarios, a temporary admin service account can be a more suitable alternative to a temporary admin user, and provides the command `bin/kc.sh bootstrap-admin service` to create such an account (passage 2). The user story requires that lost admin access can be recovered with a service account rather than a human user, which aligns with the documented capability.

**Acceptance criteria.**
- The `bootstrap-admin service` command creates a client with the service account enabled in the master realm.
- The service account is granted the `admin` role or equivalent administrative permissions.
- The service account can be used to authenticate via client credentials grant to perform administrative operations.
- The service account is marked as temporary and subject to the same cleanup rules as user bootstrap accounts.

**Implementation notes.** Ensure the service account client is configured to allow the `client_credentials` grant type. The client secret should be stored securely and rotated after recovery.

## R094

**Title.** Allow recovery of admin access via service account

**Description.** The system shall provide a mechanism to create a temporary admin service account for recovery purposes when human admin access is lost. This service account shall allow programmatic access to the Admin API to restore access or manage the realm.

**Rationale.** The documentation states that in automated scenarios, a temporary admin service account can be a more suitable alternative to a temporary admin user, and provides the command `bin/kc.sh bootstrap-admin service` to create one (passage 2). The user story requires that lost admin access can be recovered with a service account rather than a human user.

**Acceptance criteria.**
- The `bootstrap-admin service` command successfully creates a client with a service account user.
- The created service account has the necessary roles to access the Admin API.
- The service account can be used to authenticate and perform admin operations via the Admin API.

**Implementation notes.** Ensure the service account client is configured with the `admin` role or equivalent permissions in the master realm. Document the steps to use the client ID and secret to obtain a token for the Admin API.

## R095

**Title.** Bootstrap-admin command must use same options as server startup

**Description.** When using the dedicated `bootstrap-admin` command, it is strongly recommended to use the same options that the Keycloak server is started with, such as database options. This ensures consistency between the bootstrap process and the server configuration.

**Rationale.** Passage 3 states that it is strongly recommended to use the dedicated command with the same options that the Keycloak server is started with (e.g., `db` options). This ensures that the bootstrap process uses the same configuration as the server, preventing mismatches that could lead to operational issues.

**Acceptance criteria.**
- The `bootstrap-admin` command includes the same database options as the server startup configuration
- Other relevant server options (e.g., hostname, features) are consistent between bootstrap and startup commands
- Configuration drift between bootstrap and startup is detected and reported

**Implementation notes.** Extract common configuration options into a shared configuration file or environment variable set that is used by both the `bootstrap-admin` command and the server startup command.

## R096

**Title.** Non-interactive bootstrapping of admin credentials

**Description.** The system must allow bootstrapping of temporary admin users and service accounts without interactive prompts, using environment variables for sensitive credentials.

**Rationale.** The documentation states that the bootstrap-admin command can be used to create users or service accounts, and the --no-prompt parameter can be used to disable parameter prompts (passage 4, 5, 8). Credentials can be set via environment variables (passage 4, 5, 9, 17).

**Acceptance criteria.**
- The bootstrap-admin command can be executed with the --no-prompt flag.
- Admin passwords and client secrets can be provided via environment variables (e.g., --password:env or --client-secret:env).
- The initial admin user can be created using KC_BOOTSTRAP_ADMIN_USERNAME and KC_BOOTSTRAP_ADMIN_PASSWORD environment variables (passage 17).

**Implementation notes.** Ensure that when --no-prompt is used and required environment variables are missing, the command fails with an error message (passage 8).

## R097

**Title.** Bootstrap process must support fully unattended execution

**Description.** The `bootstrap-admin` commands shall support non-interactive execution by accepting all required parameters via environment variables or configuration files, without prompting the user for input when all necessary values are provided.

**Rationale.** The documentation states that if no corresponding environment variables or additional parameters are set, the user will be prompted to enter the required information (passage 2, passage 3). Conversely, if parameters are specified via environment variables or command-line options, the command can run without prompts. The user story requires the pipeline to run fully unattended, which necessitates that all inputs can be provided non-interactively.

**Acceptance criteria.**
- The `bootstrap-admin user` command completes without prompting when `--username:env` and `--password:env` are set.
- The `bootstrap-admin service` command completes without prompting when `--client-id:env` and `--client-secret:env` are set.
- The command exits with a success code (0) upon successful creation of the temporary account.
- The command exits with a non-zero code and clear error message if required environment variables are missing.

**Implementation notes.** Ensure that the `:env` syntax is supported for all required fields. Test in a CI environment where no TTY is available to verify no interactive prompts occur.

## R098

**Title.** Temporary status for bootstrapped admin accounts

**Description.** Accounts created through bootstrapping methods must be identified as temporary and should be manually removed after permanent access is established.

**Rationale.** The documentation states that accounts created via bootstrapping are temporary and should exist only for the duration necessary to gain permanent access (passage 1, 2).

**Acceptance criteria.**
- The Administration Console displays a warning banner indicating the account is temporary.
- Log messages indicate the account is temporary.
- Labels in the UI indicate the account is temporary.

**Implementation notes.** (none)

## R099

**Title.** Bootstrap account must be marked as temporary

**Description.** The account created during the bootstrap process must be explicitly marked as temporary. The system must provide UI/UX elements (such as warning banners in the Admin Console) and log messages to indicate to administrators that the account is temporary and should be removed after permanent admin access is established.

**Rationale.** Passage 1 states that a user or service admin account created using the described methods is temporary. It specifies that the account should exist only for the duration necessary to perform operations needed to gain permanent and more secure admin access. It also states that UI/UX elements and log messages will indicate to a Keycloak administrator that the account is temporary.

**Acceptance criteria.**
- The bootstrap account is flagged as temporary in the system.
- The Admin Console displays a warning banner for temporary admin accounts.
- Log messages indicate the creation of a temporary admin account.

**Implementation notes.** Ensure the bootstrap process sets the appropriate flags on the user or service account to mark it as temporary. Verify that the Admin Console and logging subsystems respect this flag.

## R100

**Title.** OTP credentials blocking admin access must be removable via API

**Description.** The system shall provide a documented administrative API endpoint or procedure to remove or disable OTP (TOTP/WebAuthn) credentials from an admin user account, allowing recovery of access when the OTP device is lost or compromised.

**Rationale.** The user story requires that an OTP credential blocking an admin can be removed through the documented admin API steps. While the provided passages do not explicitly detail the OTP removal API, the system context lists `otp_totp` and `webauthn` as authentication methods and `mfa_enabled: true`. General security best practices and Keycloak's administrative capabilities imply that such a recovery mechanism must exist and be documented for operators.

**Acceptance criteria.**
- An admin with sufficient privileges can call an API endpoint to remove TOTP credentials from a user.
- An admin with sufficient privileges can call an API endpoint to remove WebAuthn credentials from a user.
- The action is logged with the identity of the performing admin and the target user.
- The API endpoint is protected by appropriate role-based access control (e.g., `manage-users` or `admin` role).
- Documentation provides step-by-step instructions for using this API to recover admin access.

**Implementation notes.** Ensure the API endpoint is idempotent and handles the case where no OTP credential exists gracefully. Audit logging is critical for this operation to detect potential abuse.

## R101

**Title.** Admin access recovery via service account and credential removal

**Description.** The system must provide a mechanism to recover lost admin access by creating a temporary admin service account and using it to delete blocking authentication credentials (such as OTP).

**Rationale.** The documentation states that to recover lost admin access, an admin service account can be created and used to authenticate, after which a specific credential (like an OTP credential) can be deleted using the kcadm.sh tool (passage 6).

**Acceptance criteria.**
- A temporary admin service account can be created to facilitate recovery.
- The service account can be used to authenticate against the master realm.
- The administrative API/CLI allows for the deletion of specific user credentials (e.g., OTP) using a retrieved credentialId.

**Implementation notes.** (none)

## R102

**Title.** Recovery of admin access via service account

**Description.** The system must provide a mechanism to create a temporary admin service account to recover lost administrative access.

**Rationale.** The documentation states that a temporary admin service account can be created using the bin/kc.sh bootstrap-admin service command (passage 2).

**Acceptance criteria.**
- An operator can execute the bootstrap-admin service command to create a temporary admin service account.

**Implementation notes.** (none)

## R103

**Title.** Blocking OTP credentials must be removable via admin API

**Description.** When an OTP credential is blocking admin access, the system must support removal of the OTP credential through the documented admin API steps. The operator must be able to retrieve the credential ID using `kcadm.sh get users/{userId}/credentials` and remove it using `kcadm.sh delete users/{userId}/credentials/{credentialId}`.

**Rationale.** Passage 6 states that to remove an advanced authentication method such as OTP, the operator must first retrieve the `credentialId` by using `kcadm.sh get users/{userId}/credentials` to get an array of `CredentialRepresentation` objects and find the one with `type` set to `otp`. The retrieved ID can then be used to remove the advanced authentication method using `kcadm.sh delete users/{userId}/credentials/{credentialId}`.

**Acceptance criteria.**
- The OTP credential ID can be retrieved using `kcadm.sh get users/{userId}/credentials`
- The OTP credential can be removed using `kcadm.sh delete users/{userId}/credentials/{credentialId}`
- After removal, the admin can authenticate without completing the OTP challenge

**Implementation notes.** Document the exact sequence of `kcadm.sh` commands for retrieving and removing OTP credentials. Ensure the operator has sufficient permissions to perform these operations via the service account.

## R104

**Title.** Bootstrap accounts must be created only during initial startup

**Description.** The system shall create bootstrap admin accounts only during the initial start of the Keycloak server when the master realm does not yet exist. The accounts must be created in the master realm. The system shall not create or re-create these accounts on subsequent startups.

**Rationale.** Passage 1 states that the purpose of these options is solely for bootstrapping temporary admin accounts, that these accounts will be created only during the initial start of the Keycloak server when the master realm doesn't exist yet, and that the accounts are always created in the master realm.

**Acceptance criteria.**
- Running the bootstrap command on a server with an existing master realm does not create a new admin account.
- The bootstrap account is created in the master realm.
- The bootstrap account is not created if the master realm already exists.

**Implementation notes.** Verify the existence of the master realm before attempting to create the bootstrap account. If the realm exists, skip the bootstrap process.

## R105

**Title.** Bootstrap commands must run non-interactively with --no-prompt

**Description.** All bootstrap-admin commands executed in the CI pipeline must include the `--no-prompt` parameter to disable interactive prompts. If required parameters are missing and no corresponding environment variable is set, the command must fail with an error rather than waiting for user input.

**Rationale.** Passage 8 states that the `--no-prompt` parameter can be used to disable the prompt for parameters. If no corresponding environment variable is set, the command will fail with an error message indicating that the required password parameter is missing. This ensures the pipeline can run fully unattended without hanging on interactive prompts.

**Acceptance criteria.**
- All bootstrap-admin commands in CI include the `--no-prompt` flag
- Commands fail immediately with a clear error if required credentials are not provided via environment variables
- No interactive prompts appear during automated execution

**Implementation notes.** Always include `--no-prompt` in automated bootstrap commands. Validate that all required environment variables are set before invoking the command to provide clearer error messages.

## R106

**Title.** Bootstrap credentials must be supplied via environment variables

**Description.** The CI pipeline must supply bootstrap admin credentials (username, password, client ID, client secret) exclusively through environment variables or the `:env` parameter syntax. Credentials must never be passed as plain text command-line arguments to prevent exposure in process lists or shell history.

**Rationale.** Passage 9 states that for the `bootstrap-admin` `user` command, both username and password can be optionally set as environment variables using the `--username:env` and `--password:env` syntax. Passage 5 shows the same pattern for service accounts with `--client-secret:env`. This prevents credential leakage in command-line arguments which are visible to other users on the system.

**Acceptance criteria.**
- Bootstrap commands in CI scripts use `--password:env VAR_NAME` or `--client-secret:env VAR_NAME` syntax
- No bootstrap credentials appear as plain text values in command-line arguments
- Environment variables containing credentials are not logged or echoed in CI output

**Implementation notes.** Use the `:env` suffix syntax for sensitive parameters in `bin/kc.sh bootstrap-admin` commands. Ensure CI secrets are injected as environment variables and not hardcoded in scripts.

## R107

**Title.** Bootstrap credentials must be supplied via environment variables

**Description.** The CI pipeline must supply bootstrap admin credentials (username, password, client ID, client secret) exclusively through environment variables or the `:env` parameter syntax. Credentials must never be passed as plain text in command-line arguments to prevent exposure in process lists or shell history.

**Rationale.** Passage 9 explicitly documents the use of `--password:env` and `--client-secret:env` to retrieve values from environment variables. Passage 4 and 5 show examples using this syntax. This prevents credential leakage in command-line arguments which are visible to other users on the system.

**Acceptance criteria.**
- Bootstrap commands use `--password:env` or `--client-secret:env` syntax
- No plain text passwords or secrets appear in command-line arguments
- Environment variables containing credentials are not logged in CI output

**Implementation notes.** Use `--password:env PASS_VAR` and `--client-secret:env=SECRET_VAR` syntax as shown in passages 4 and 5. Ensure CI secrets are injected as environment variables and not passed as CLI arguments.

## R108

**Title.** Bootstrap credentials must be supplied via environment variables

**Description.** The CI pipeline must supply bootstrap admin credentials (username, password, client ID, client secret) exclusively through environment variables or the `:env` parameter syntax. Credentials must never be passed as plain text in command-line arguments to prevent exposure in process lists or shell history.

**Rationale.** The documentation states that for the `bootstrap-admin` `user` command, both username and password can be optionally set as environment variables, and for the `service` command, the client secret is required to be set as an environment variable (passage 9). The user story explicitly requires that bootstrap credentials are supplied through environment variables, never as plain command-line text.

**Acceptance criteria.**
- The bootstrap command uses the `--password:env` or `--client-secret:env` syntax to retrieve credentials from environment variables.
- No bootstrap credential values appear in the command-line arguments of the CI pipeline execution logs.
- The environment variables containing credentials are marked as secrets in the CI system and are not logged.

**Implementation notes.** Use the `--password:env <VAR_NAME>` and `--client-secret:env <VAR_NAME>` parameters as shown in passage 9. Ensure the CI system masks these environment variables in logs.

## R109

**Title.** Lost admin access must be recoverable via a service account

**Description.** If admin access is lost or locked behind an authentication method that cannot be completed (e.g., OTP), the system must allow recovery by creating a temporary admin service account using the dedicated bootstrap-admin service command. This service account must be usable to authenticate against the Keycloak instance to perform recovery operations.

**Rationale.** Passage 5 states that in automated scenarios, a temporary admin service account can be a more suitable alternative to a temporary admin user. Passage 6 states that if a realm has lost admin access due to enforced advanced authentication methods, the admin service account needs to be created to recover lost admin access. It describes using kcadm.sh config credentials with the service account client name and secret to authenticate.

**Acceptance criteria.**
- The bootstrap-admin service command can be executed to create a service account for recovery.
- The created service account can be used to authenticate via kcadm.sh config credentials.
- The service account has sufficient permissions to perform recovery operations, such as removing blocking credentials.

**Implementation notes.** Document the recovery procedure using the bootstrap-admin service command. Ensure the service account secret is stored securely and only accessible to authorized operators.
