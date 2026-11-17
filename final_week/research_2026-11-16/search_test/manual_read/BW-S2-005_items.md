# Manual reading: BW-S2-005 (95 requirements, mixed, the option is hidden)

**Story.** Rotate an organization API key used for machine-to-machine access. As a backend developer, I want to implement rotation of an organization's API key that automation uses for machine-to-machine access, following the server's architectural conventions, so that a compromised key can be replaced without affecting user logins.

**Criteria.**
1. The write operation that rotates the key is separated from the read operation that fetches it, following the server's pattern
2. The operation exposes a single public entry point and takes and returns whole domain objects
3. Automation authenticates with the rotated key through the documented grant and receives organization-scoped access
4. The server validates organization credentials differently from user and installation credentials

## R001

**Title.** Validate organization API key against installation key

**Description.** When an organization client authenticates using the client_credentials grant type, the server must validate that the provided client_secret matches the installation key for the organization ID provided in the client_id.

**Rationale.** The documentation states that for Organization client types, the validation logic is to ensure that the provided client_secret matches the installation key for the organization ID provided in client_id (passage 4).

**Acceptance criteria.**
- Authentication requests with a client_id starting with 'organization' are validated against the organization's installation key.
- Authentication fails if the client_secret does not match the stored installation key for that organization.
- The validation logic is distinct from user and installation client validation logic.

**Implementation notes.** Utilize the ClientStore override in the Identity service to perform this specific validation for organization clients.

## R002

**Title.** Issue organization-scoped access token with correct claims

**Description.** Upon successful validation of an organization API key, the server must issue an access token where the `sub` claim is set to the organization `ID`. The token must not contain user-specific claims such as `amr` or user profile data, ensuring the access is strictly organization-scoped.

**Rationale.** The documentation states that for Organization client types, the token response claims include `sub` set to the organization `ID` (passage 5). It contrasts this with User client types, which include `amr` and user claims (passage 5).

**Acceptance criteria.**
- The issued access token for an organization API key contains a `sub` claim equal to the organization's ID.
- The issued access token does not contain `amr` claims.
- The issued access token does not contain user-specific profile claims.
- The token scope is `api.organization` if the `client_id` starts with 'organization' (passage 1).

**Implementation notes.** Ensure the token generation logic branches correctly based on the client type determined during validation.

## R003

**Title.** Command exposes single public entry point with domain objects

**Description.** The API key rotation command class must expose only one public method that runs the complete rotation action. This method must accept and return whole domain objects (e.g., `OrganizationApiKey`) rather than individual primitive properties (e.g., `organizationId`, `keyValue`).

**Rationale.** The documentation states that a command should only expose public methods that run the complete action and should not have public helper methods (passage 10). It also states that commands and queries should take and return whole objects rather than individual properties to avoid primitive obsession (passage 12).

**Acceptance criteria.**
- The rotation command class has exactly one public method for executing the rotation.
- The method signature accepts an `OrganizationApiKey` object (or similar domain object) rather than primitive IDs.
- The method returns an `OrganizationApiKey` object or a result object containing the updated key.
- No public helper methods are exposed on the command class.

**Implementation notes.** Use method overloading if different entry points are needed, rather than excessive optional parameters (passage 13).

## R004

**Title.** Organization Client Credential Validation

**Description.** When using the client_credential grant type for an Organization client, the server must validate that the provided client_secret matches the installation key for the organization ID provided in the client_id.

**Rationale.** The documentation states that for Organization client types using client_credentials, the validation logic must ensure that the provided client_secret matches the installation key for the organization ID provided in the client_id (passage 9).

**Acceptance criteria.**
- The server correctly identifies the client type as 'Organization'.
- The server validates the client_secret against the organization's installation key.
- The validation fails if the client_id does not contain a valid organization ID or if the secret is incorrect.

**Implementation notes.** (none)

## R005

**Title.** Validate organization API key against installation key

**Description.** When an organization client authenticates using the `client_credentials` grant type, the server must validate that the provided `client_secret` matches the installation key for the organization ID provided in the `client_id`. This validation must be distinct from the validation logic used for user or installation clients.

**Rationale.** The documentation states that for Organization client types, the validation logic is to ensure that the provided `client_secret` matches the installation key for the organization ID provided in `client_id` (passage 4).

**Acceptance criteria.**
- Authentication requests with `client_id` starting with 'organization' are routed to the organization validation logic.
- The validation compares the `client_secret` against the stored installation key for that specific organization.
- Validation fails if the `client_secret` does not match the stored installation key.

**Implementation notes.** Utilize the `ClientStore` override in the Identity service to handle this specific validation logic.

## R006

**Title.** Separation of API Key Rotation Operations

**Description.** The system must separate the write operation used to rotate the organization API key from the read operation used to retrieve it.

**Rationale.** The user story requires that the write operation that rotates the key is separated from the read operation that fetches it.

**Acceptance criteria.**
- A distinct endpoint or method exists for rotating the key.
- A distinct endpoint or method exists for fetching the key.
- The rotation operation does not use the same logic as the retrieval operation.

**Implementation notes.** (none)

## R007

**Title.** Ensure Rotated Key Grants Organization-Scoped Access

**Description.** Upon successful rotation, the new API key must be valid for authentication via the `client_credentials` grant and must result in an access token that grants organization-scoped permissions. The token must not grant user-specific permissions.

**Rationale.** The documentation states that for Organization clients, the purpose is to make changes on behalf of the organization and not individual users (passage 1). The scope `api.organization` implies organization-level access (passage 4).

**Acceptance criteria.**
- After rotation, the new API key can be used to obtain an access token via the `client_credentials` grant.
- The issued access token contains claims that identify the organization but not a specific user.
- The access token allows access to organization resources but not user-specific resources.

**Implementation notes.** Ensure the token generation process for organization clients includes the organization ID in the claims and excludes user-specific claims. Verify that the scope `api.organization` maps to the correct role-based access control policies for the organization.

## R008

**Title.** Separate API key rotation command from query

**Description.** The rotation of an organization API key must be implemented as a distinct Command class (e.g., RotateOrganizationApiKeyCommand) that performs the state change, while fetching the key must be implemented as a separate Query class (e.g., GetOrganizationApiKeyQuery). The Command must not expose public helper methods and should follow the standard steps: fetch data, validate, perform action, side effects, return result.

**Rationale.** The documentation states that the server architecture uses the Command Query Separation (CQS) pattern to break up large services into smaller classes based on discrete actions (passage 8). It specifies that commands are write operations that change state and queries are read operations that should never change state (passage 9). It further details that a command should only expose public methods that run the complete action and follow specific steps including validation and state change (passage 10).

**Acceptance criteria.**
- A class named RotateOrganizationApiKeyCommand exists and implements the rotation logic.
- A class or repository method named GetOrganizationApiKeyQuery exists and implements the fetch logic.
- The RotateOrganizationApiKeyCommand class does not contain public methods other than the main execution method.
- The rotation command does not return the full key value in its success response unless explicitly required for immediate use, adhering to minimal exposure.

**Implementation notes.** Follow the CQS structure defined in the architecture documentation. Ensure the command validates the request before performing the state change.

## R009

**Title.** Organization API Client Validation

**Description.** When using the client_credentials grant type for an organization API key, the server must validate the request by ensuring the provided client_secret matches the installation key for the organization ID provided in the client_id.

**Rationale.** The documentation states that for the Organization client type, the validation logic must ensure that the provided client_secret matches the installation key for the organization ID provided in the client_id (passage 4).

**Acceptance criteria.**
- The server validates the client_secret against the organization's installation key.
- The validation uses the organization ID extracted from the client_id.

**Implementation notes.** (none)

## R010

**Title.** Organization Scoped Access via API Tokens

**Description.** The access token issued for an organization client must include organization-specific claims to ensure scoped access.

**Rationale.** The documentation states that for password and SSO token requests, the response contains organization claims such as orgowner, orgadmin, orgmanager, orguser, and orgcustom (passage 10).

**Acceptance criteria.**
- The JWT access token contains organization claims.
- The claims allow the automation to perform actions within the scope of the organization.

**Implementation notes.** (none)

## R011

**Title.** CQS Implementation for Organization API Key Rotation

**Description.** The rotation of an organization API key must be implemented using the Command Query Separation (CQS) pattern, where the write operation (rotation) is a Command and the read operation (fetching) is a Query.

**Rationale.** The server architecture uses the Command Query Separation (CQS) pattern to break up services into smaller classes based on discrete actions (passage 8). Commands are write operations that change the state of the system, while Queries are read operations that should only return a value and never change the state (passage 9).

**Acceptance criteria.**
- The rotation operation is implemented as a Command class.
- The retrieval operation is implemented as a Query class.
- The Command and Query are separate classes.

**Implementation notes.** Follow the structure of a command: fetch data, validate, perform action, perform side effects, and return outcome (passage 10).

## R012

**Title.** Validate organization API key against installation key

**Description.** When an organization client requests a token using the `client_credentials` grant type, the server must validate the provided `client_secret` by ensuring it matches the installation key for the organization ID provided in the `client_id`. This validation must be distinct from the validation logic used for user or installation clients.

**Rationale.** The documentation states that for the Organization client type, the validation logic is to ensure that the provided `client_secret` matches the installation key for the organization ID provided in `client_id` (passage 4). It also states that different API client types have different validation (passage 3).

**Acceptance criteria.**
- The `ClientStore` or equivalent validation logic specifically checks the `client_secret` against the organization's installation key for organization-scoped requests.
- The validation logic for organization keys is separate from the logic used for user API keys or internal installation keys.
- A request with an incorrect `client_secret` for an organization `client_id` is rejected.

**Implementation notes.** Ensure the `ClientStore` implementation correctly identifies the client type based on the `client_id` prefix or structure and applies the correct secret matching logic.

## R013

**Title.** Use whole domain objects in command and query signatures

**Description.** The command and query classes for organization API key rotation must take and return whole domain objects (e.g., `OrganizationApiKey`) rather than individual primitive properties (e.g., `organizationId`, `apiKeyValue`). This avoids primitive obsession and ensures strongly typed interfaces.

**Rationale.** The documentation states that where practical, commands and queries should take and return whole objects rather than individual properties to avoid primitive obsession (passage 12). It provides an example of `RotateOrganizationApiKeyCommand` taking an `OrganizationApiKey` object (passage 10).

**Acceptance criteria.**
- The rotation command method signature accepts an `OrganizationApiKey` object or similar domain entity.
- The rotation command method returns an `OrganizationApiKey` object or similar domain entity.
- The query method signature accepts domain objects or identifiers that map to domain entities, not just raw strings/guids where an object is available.
- No public methods on the command or query classes accept or return raw primitive types for the key value itself.

**Implementation notes.** Ensure the `OrganizationApiKey` entity contains the necessary state for rotation (e.g., current key, new key, expiration).

## R014

**Title.** Type-safe API Key Rotation Command

**Description.** The command for rotating the organization API key must take and return whole domain objects rather than individual properties.

**Rationale.** The documentation advises to avoid primitive obsession by having commands and queries take and return whole objects rather than individual properties (passage 12).

**Acceptance criteria.**
- The rotation command accepts a whole object as a parameter.
- The rotation command returns a whole object as a result.

**Implementation notes.** (none)

## R015

**Title.** Type-safe API Key Rotation using Domain Objects

**Description.** The rotation command must take and return whole domain objects rather than individual primitive properties.

**Rationale.** To avoid primitive obsession, commands and queries should take and return whole objects rather than individual properties (passage 12).

**Acceptance criteria.**
- The rotation command accepts a whole domain object as a parameter.
- The rotation command returns a whole domain object or a result object.

**Implementation notes.** (none)

## R016

**Title.** CQS Implementation for API Key Rotation

**Description.** The rotation of an organization API key must be implemented using the Command Query Separation (CQS) pattern, where the write operation (rotation) is a command and the read operation (fetching) is a query.

**Rationale.** The documentation states that commands are write operations that change the state of the system and queries are read operations that should never change the state of the system (passage 9). The architecture uses the CQS pattern to break up large services into smaller classes based on discrete actions (passage 8).

**Acceptance criteria.**
- The rotation operation is implemented as a command class.
- The retrieval operation is implemented as a query class.
- The command and query are separate operations.

**Implementation notes.** Follow the structure for commands (passage 10) and queries (passage 11).

## R017

**Title.** Separate API key rotation command from query

**Description.** The implementation of organization API key rotation must follow the Command Query Separation (CQS) pattern. The write operation that rotates the key must be implemented as a distinct command class (e.g., `RotateOrganizationApiKeyCommand`), while the read operation that fetches the key must be implemented as a distinct query class (e.g., `GetOrganizationApiKeyQuery`). These classes must not share state-changing logic.

**Rationale.** The documentation states that the server architecture uses the Command Query Separation (CQS) pattern to break up large services into smaller classes based on discrete actions, such as `RotateOrganizationApiKeyCommand` (passage 1). It further defines commands as write operations that change state and queries as read operations that should never change state (passage 2).

**Acceptance criteria.**
- A class named `RotateOrganizationApiKeyCommand` exists and implements the rotation logic.
- A class or repository method exists to fetch the organization API key without modifying it.
- The command class does not contain logic that only reads data without intent to change state.
- The query class does not contain logic that modifies the database or system state.

**Implementation notes.** Ensure the command class follows the standard structure: fetch data, validate, perform action, side effects, return result. Ensure the query class only returns data.

## R018

**Title.** Type-safe API Key Rotation Interface

**Description.** The API key rotation command must expose a single public method that accepts and returns whole domain objects rather than primitive types.

**Rationale.** Commands should only expose public methods that run the complete action (passage 10). To avoid primitive obsession, commands and queries should take and return whole objects rather than individual properties (passage 12).

**Acceptance criteria.**
- The command has only one public method.
- The method signature uses whole domain objects for parameters and return values.
- The command does not use excessive optional parameters (passage 13).

**Implementation notes.** Use method overloading instead of excessive optional parameters (passage 13).

## R019

**Title.** Validate organization API key via client_credential grant

**Description.** When an automation client authenticates using the rotated organization API key, the server must validate the request using the `client_credential` grant type. The validation logic must ensure that the provided `client_secret` matches the installation key for the organization ID provided in the `client_id`.

**Rationale.** The documentation states that for the `client_credential` grant type, the validation logic for an Organization client is to ensure that the provided `client_secret` matches the installation key for the organization ID provided in `client_id` (passage 9).

**Acceptance criteria.**
- The Identity API accepts token requests with grant type `client_credential` for organization clients.
- The `ClientStore` or equivalent validation logic compares the `client_secret` against the stored organization installation key.
- Authentication fails if the `client_secret` does not match the stored key for the specified organization ID.

**Implementation notes.** Ensure the `ClientStore` override correctly identifies the client type as 'Organization' based on the `client_id` format and retrieves the correct key for comparison.

## R020

**Title.** Centralize authorization logic for organization resource access

**Description.** The authorization decision for accessing organization resources using the rotated API key must be handled by a centralized authorization handler or service, rather than being scattered across controllers or database queries. This handler must evaluate the organization's role and collection relationships.

**Rationale.** The documentation states that the solution should centralize authorization logic in a single location or pattern and separate it from authorization checks/enforcement (passage 2). It also notes that current logic is spread throughout controllers and database queries, which the new solution should improve (passage 5).

**Acceptance criteria.**
- Authorization checks for organization API key access are performed in a dedicated IAuthorizationHandler or similar centralized component.
- Controllers do not contain inline logic for verifying organization permissions.
- The authorization handler is reusable for other endpoints accessing the same organization resources.

**Implementation notes.** Create an IAuthorizationHandler for Organization resources. This handler should check the client's organization ID against the resource's organization ID and verify the appropriate role/permissions for the API key.

## R021

**Title.** Organization API Key Validation Logic

**Description.** The system must validate organization API key requests by ensuring the provided client_secret matches the installation key for the organization ID provided in the client_id.

**Rationale.** For the Organization client type using the client_credentials grant type, the validation logic must ensure that the provided client_secret matches the installation key for the organization ID provided in the client_id (passage 9).

**Acceptance criteria.**
- Requests using the organization client type are validated against the organization's installation key.
- The validation process correctly identifies the organization ID from the client_id.

**Implementation notes.** (none)

## R022

**Title.** Separate API key rotation command from read query

**Description.** The implementation of organization API key rotation must follow the Command Query Separation (CQS) pattern. The write operation that rotates the key must be implemented as a distinct command class (e.g., `RotateOrganizationApiKeyCommand`), while the read operation that fetches the key must be implemented as a distinct query class (e.g., `GetOrganizationApiKeyQuery`). These classes must not share state-changing logic.

**Rationale.** The documentation states that the server architecture uses the Command Query Separation (CQS) pattern to break up large services into smaller classes based on discrete actions (passage 8). It defines commands as write operations that change state and queries as read operations that should never change state (passage 9).

**Acceptance criteria.**
- A command class exists specifically for rotating the organization API key.
- A query class exists specifically for fetching the organization API key.
- The command class does not contain read-only logic that belongs in the query.
- The query class does not contain state-changing logic.

**Implementation notes.** Follow the naming convention where the class, interface, and public method are named after the action or data being queried (passage 10, 11).

## R023

**Title.** Use whole domain objects in command and query signatures

**Description.** The `RotateOrganizationApiKeyCommand` and `GetOrganizationApiKeyQuery` classes must take and return whole domain objects (e.g., `OrganizationApiKey`) rather than individual primitive properties (e.g., `organizationId`, `keyValue`). The public entry point for the command should accept the domain object representing the key to be rotated.

**Rationale.** The documentation states that where practical, commands and queries should take and return whole objects (e.g., `User`) rather than individual properties (e.g., `userId`) to avoid primitive obsession (passage 12). It provides an example of `RotateOrganizationApiKeyCommand` taking an `OrganizationApiKey` object (passage 10).

**Acceptance criteria.**
- The public method of the rotation command accepts an `OrganizationApiKey` object (or equivalent domain object).
- The public method of the query returns an `OrganizationApiKey` object (or equivalent domain object).
- The methods do not accept raw GUIDs or strings as the primary parameters for identifying the key entity.

**Implementation notes.** Follow the example in the documentation where `RotateOrganizationApiKeyCommand` takes an `OrganizationApiKey` parameter.

## R024

**Title.** Organization API Client Validation

**Description.** The system must validate organization API client credentials by ensuring the provided client_secret matches the installation key for the organization ID provided in the client_id.

**Rationale.** For the Organization client type, the system must ensure that the provided client_secret matches the installation key for the organization ID provided in the client_id (passage 9).

**Acceptance criteria.**
- Requests using the organization client type are validated against the organization's installation key.
- Validation fails if the client_secret does not match the key associated with the organization ID in the client_id.

**Implementation notes.** (none)

## R025

**Title.** CQS Implementation for API Key Rotation

**Description.** The rotation of an organization API key must be implemented using the Command Query Separation (CQS) pattern, where the write operation (rotation) is a command and the read operation (fetching) is a query.

**Rationale.** The documentation states that commands are write operations that change the state of the system and queries are read operations that should only return a value and never change the state (passage 9). The architecture uses the CQS pattern to break up large services into smaller classes based on discrete actions (passage 8).

**Acceptance criteria.**
- The rotation operation is implemented as a command class.
- The retrieval operation is implemented as a query class.
- The command and query are separate classes.

**Implementation notes.** Follow the structure of a command by fetching data, validating, performing the action, performing side effects, and returning the outcome (passage 10).

## R026

**Title.** CQS Implementation for Organization API Key Rotation

**Description.** The rotation of an organization API key must be implemented using the Command Query Separation (CQS) pattern, where the write operation (rotation) is a Command and the read operation (fetching) is a Query.

**Rationale.** The server architecture uses the Command Query Separation (CQS) pattern to break up services into smaller classes based on discrete actions (passage 8). Commands are write operations that change system state, while Queries are read operations that should never change state (passage 9).

**Acceptance criteria.**
- A Command class is used for the rotation operation.
- A Query class or repository method is used for the retrieval operation.
- The rotation operation does not return data other than the operation result or error.
- The retrieval operation does not change the state of the system.

**Implementation notes.** Follow the structure of a command: fetch data, validate, perform action, perform side effects, and return outcome (passage 10).

## R027

**Title.** Use whole domain objects in CQS interfaces

**Description.** The RotateOrganizationApiKeyCommand and GetOrganizationApiKeyQuery must accept and return whole domain objects (e.g., OrganizationApiKey) rather than individual primitive properties (e.g., organizationId, keyType) where practical.

**Rationale.** The documentation states that where practical, commands and queries should take and return whole objects (e.g., User) rather than individual properties (e.g., userId) to avoid primitive obsession (passage 12).

**Acceptance criteria.**
- The RotateOrganizationApiKeyCommand method signature accepts an OrganizationApiKey object or a strongly typed request object containing the full context.
- The GetOrganizationApiKeyQuery method signature returns an OrganizationApiKey object.
- Primitive types like Guid or string are not used as the primary parameters for the core business logic methods.

**Implementation notes.** Define request and result objects if necessary to avoid primitive obsession, as suggested in the CQS structure documentation.

## R028

**Title.** CQS Implementation for Organization API Key Rotation

**Description.** The rotation of an organization API key must be implemented using the Command Query Separation (CQS) pattern, separating the write operation (rotation) from the read operation (fetching).

**Rationale.** The documentation states that the server architecture uses the Command Query Separation (CQS) pattern to break up large services into smaller classes based on discrete actions (passage 1). Commands are write operations that change the state of the system, while queries are read operations that should never change the state (passage 2).

**Acceptance criteria.**
- A command class is created for the rotation action.
- A query class or repository method is used to fetch the key.
- The rotation command does not return data that changes the state of the system via a query mechanism.

**Implementation notes.** The command should be designed around the verb 'Rotate' (e.g., RotateOrganizationApiKeyCommand) (passage 2).

## R029

**Title.** Use whole domain objects in command interface

**Description.** The RotateOrganizationApiKeyCommand must accept and return whole domain objects (e.g., OrganizationApiKey) rather than individual primitive properties (e.g., organizationId, keyType). The public method should be named after the action.

**Rationale.** The documentation states that commands should take and return whole objects rather than individual properties to avoid primitive obsession (passage 12). It also states that the class, interface, and public method should be named after the action (passage 10).

**Acceptance criteria.**
- The public method of the command class accepts an OrganizationApiKey object or equivalent domain entity.
- The public method returns an OrganizationApiKey object or equivalent domain entity.
- The method name reflects the action, such as RotateApiKeyAsync.

**Implementation notes.** Ensure the command class exposes only public methods that run the complete action, without public helper methods.

## R030

**Title.** Separate API key rotation command from query

**Description.** The implementation of organization API key rotation must follow the Command Query Separation (CQS) pattern. The write operation that rotates the key must be implemented as a distinct command class (e.g., `RotateOrganizationApiKeyCommand`), while the read operation that fetches the key must be implemented as a distinct query class (e.g., `GetOrganizationApiKeyQuery`). These classes must not be combined into a single service method.

**Rationale.** The documentation states that the server architecture uses the Command Query Separation (CQS) pattern to break up large services into smaller classes based on discrete actions, such as `RotateOrganizationApiKeyCommand` (passage 1). It further defines commands as write operations that change state and queries as read operations that only return values (passage 2).

**Acceptance criteria.**
- A class named `RotateOrganizationApiKeyCommand` exists and implements the rotation logic.
- A class or repository method named `GetOrganizationApiKeyQuery` exists and implements the fetch logic.
- The rotation command does not contain logic to fetch the key for read purposes, and the query does not modify state.

**Implementation notes.** Ensure the command class is named after the action and the query class is named after the data being queried, as per architectural guidelines.

## R031

**Title.** Ensure rotation does not invalidate active user sessions

**Description.** The rotation of an organization API key must only affect the validity of the organization's machine-to-machine credentials. It must not invalidate existing user access tokens, refresh tokens, or user sessions associated with members of that organization.

**Rationale.** The user story explicitly states the goal is to replace a compromised key 'without affecting user logins'. The documentation distinguishes between Organization clients (machine-to-machine) and User clients (individual logins) in the authentication flow (passage 3, passage 4).

**Acceptance criteria.**
- After rotating an organization API key, existing valid user access tokens for members of that organization remain valid until their natural expiration.
- After rotating an organization API key, existing valid user refresh tokens remain valid.
- The rotation operation does not trigger a global session invalidation or user logout event.

**Implementation notes.** Ensure the rotation command only updates the specific organization API key record and does not perform side effects that purge user session data or invalidate user tokens.

## R032

**Title.** Validate organization credentials distinctly from user and installation credentials

**Description.** The server must implement a specific validation path for organization API keys that is distinct from the validation paths for user passwords (password grant) and installation/internal clients. The validation must verify the organization's identity and scope without relying on user-specific claims like master password hashes.

**Rationale.** The documentation states that there are different types of clients (Installation, Internal, Organization, User) for the client_credential grant type, and that the Organization type is used for organizations to make changes on behalf of the organization (passage 1). The current patterns show that organizational contexts use role-based authorization distinct from individual user contexts (passage 5).

**Acceptance criteria.**
- The validation logic for organization API keys does not check for user master password hashes.
- The validation logic for organization API keys does not check for user 2FA tokens.
- The validation logic specifically identifies the client as an 'Organization' type.
- The issued token contains organization-specific claims rather than user-specific claims.

**Implementation notes.** Implement a custom IAuthorizationHandler or validator specifically for the 'Organization' client type. Ensure this handler does not inherit or reuse logic from the 'User' or 'Installation' validators that might check for user-specific attributes.

## R033

**Title.** Support client_credentials grant for organization API keys

**Description.** The Identity API must accept token requests for organization API keys using the client_credentials grant type. The request must include the client_id (starting with 'organization') and the client_secret. The scope must be api.organization.

**Rationale.** The documentation states that API token requests use the client_credentials grant type (passage 1). It specifies that for organization clients, the scope is api.organization if the client_id starts with 'organization' (passage 1).

**Acceptance criteria.**
- The /connect/token endpoint accepts requests with grant_type=client_credentials.
- Requests with a client_id starting with 'organization' are processed by the Organization validation logic.
- The scope api.organization is accepted and processed for organization clients.

**Implementation notes.** Ensure the IdentityServer configuration supports the client_credentials grant for the organization client type.

## R034

**Title.** Issue organization-scoped access token for API key auth

**Description.** Upon successful validation of an organization API key, the server must issue an `access_token` (JWT) that contains the organization ID in the `sub` claim. The token must not contain user-specific claims such as `email`, `premium`, or `sstamp` that are associated with individual user logins.

**Rationale.** The documentation states that for API token requests with the 'Organization' client type, the response contains a `sub` claim set to the organization `ID` (passage 10). This distinguishes it from 'User' client types which include user claims.

**Acceptance criteria.**
- The generated JWT `access_token` contains a `sub` claim with the value of the organization ID.
- The generated JWT `access_token` does not contain `email`, `premium`, or `sstamp` claims.
- The token allows access to organization-scoped resources but not user-specific resources.

**Implementation notes.** Verify that the token generation logic for `client_credentials` grant type with organization scope only includes the `sub` claim for the organization.

## R035

**Title.** Organization Scoped Access via API Tokens

**Description.** API tokens issued for organization clients must provide organization-scoped access.

**Rationale.** Organization clients are used for organizations to make changes on behalf of the organization (passage 8).

**Acceptance criteria.**
- The access_token issued to an organization client contains the appropriate organization claims.
- The token allows actions on behalf of the organization.

**Implementation notes.** (none)

## R036

**Title.** Type-safe Command and Query Interfaces

**Description.** The command for rotating the organization API key must expose a single public method and take/return whole domain objects rather than primitive properties.

**Rationale.** The documentation states that a command should only expose public methods that run the complete action (passage 10) and that commands and queries should take and return whole objects rather than individual properties to avoid primitive obsession (passage 12).

**Acceptance criteria.**
- The command class has only one public method.
- The command method accepts a whole domain object as a parameter.
- The command method returns a whole domain object or operation result.

**Implementation notes.** (none)

## R037

**Title.** Command Interface and Data Handling for Key Rotation

**Description.** The API key rotation command must expose a single public method that performs the complete action and must take and return whole domain objects rather than individual properties.

**Rationale.** A command should only expose public methods that run the complete action and should not have public helper methods (passage 3). Additionally, commands should take and return whole objects rather than individual properties to avoid primitive obsession (passage 5).

**Acceptance criteria.**
- The command class has exactly one public method for the rotation action.
- The method signature uses whole domain objects instead of primitive types like GUIDs or strings for all required parameters and return values.

**Implementation notes.** (none)

## R038

**Title.** Issue organization-scoped access token

**Description.** Upon successful validation of an organization API key, the server must issue an access token where the subject (sub) claim is set to the organization ID. The token must not contain user-specific claims.

**Rationale.** The documentation states that for Organization client types, the token response includes a sub claim set to the organization ID (passage 5). This ensures the token represents the organization, not a user.

**Acceptance criteria.**
- The access token issued for an organization API key contains a sub claim equal to the organization's ID.
- The access token does not contain user-specific claims such as user ID or email.
- The token allows access to organization-scoped resources but not user-specific resources.

**Implementation notes.** Ensure the token generation logic correctly maps the organization client type to the organization ID for the sub claim.

## R039

**Title.** Separate API Key Rotation from Retrieval Operations

**Description.** The system shall implement the rotation of an organization's API key as a distinct write operation, separate from the read operation that fetches the key. This separation ensures that the rotation logic is isolated and does not interfere with standard key retrieval processes.

**Rationale.** The documentation states that authorization logic should be separated from other concerns and that the solution should separate authorization logic from authorization checks/enforcement (passage 2). Separating write (rotation) and read (fetch) operations aligns with the requirement to separate concerns and maintain clear architectural boundaries.

**Acceptance criteria.**
- A dedicated endpoint or method exists for rotating the organization API key.
- A separate endpoint or method exists for retrieving the organization API key.
- Rotating the key does not trigger the retrieval logic, and retrieving the key does not trigger the rotation logic.

**Implementation notes.** Ensure the rotation endpoint performs a write transaction to update the key, while the retrieval endpoint performs a read-only transaction. Use distinct service methods for each operation.

## R040

**Title.** Issue organization-scoped access token claims

**Description.** Upon successful validation of an organization API key, the server must issue an access token where the sub claim is set to the organization ID. The token must not contain user-specific claims such as amr or user profile data, ensuring the access is scoped to the organization entity only.

**Rationale.** The documentation states that for Organization client types, the claims in the response include sub set to the organization ID (passage 5). It contrasts this with User client types, which include amr and user claims (passage 5).

**Acceptance criteria.**
- The access token issued for an organization API key contains the sub claim with the organization's ID.
- The access token does not contain the amr claim.
- The access token does not contain user-specific claims like email or user ID.

**Implementation notes.** Configure the token generation logic to map the Organization client type to the correct claim set.

## R041

**Title.** Organization Scoped Access Token Claims

**Description.** The access token issued for an organization API client must contain the organization ID in the 'sub' claim.

**Rationale.** The documentation states that for the Organization client type, the response includes 'sub' as the organization ID (passage 5).

**Acceptance criteria.**
- The issued access token contains a 'sub' claim.
- The 'sub' claim value is the organization ID.

**Implementation notes.** (none)

## R042

**Title.** Command exposes single public entry point with domain objects

**Description.** The `RotateOrganizationApiKeyCommand` class must expose only one public method that executes the complete rotation action. This method must accept and return whole domain objects (e.g., `OrganizationApiKey`) rather than individual primitive properties (e.g., `organizationId`, `keyValue`).

**Rationale.** The documentation states that a command should only expose public methods that run the complete action and should not have public helper methods (passage 3). It also states that commands and queries should take and return whole objects rather than individual properties to avoid primitive obsession (passage 5).

**Acceptance criteria.**
- The `RotateOrganizationApiKeyCommand` class has exactly one public method for execution.
- The public method signature accepts an `OrganizationApiKey` object (or similar domain object) as input.
- The public method returns an `OrganizationApiKey` object or a result object containing it.
- No public helper methods are exposed on the command class.

**Implementation notes.** Use method overloading if different entry points are needed, but keep the primary interface clean with domain objects.

## R043

**Title.** Separate API key rotation write operation from read operation

**Description.** The implementation of the organization API key rotation must separate the write operation (rotation) from the read operation (fetching the key) into distinct endpoints or methods, adhering to the server's architectural conventions for separating authorization logic from enforcement and other concerns.

**Rationale.** The documentation states that the solution to authorization complexity should separate authorization logic from other concerns and centralize it (passage 2). Separating read and write operations aligns with the requirement to separate authorization checks/enforcement and allows for specific security controls on the sensitive rotation action.

**Acceptance criteria.**
- The API endpoint for rotating the key is distinct from the endpoint for retrieving the key.
- The rotation endpoint requires higher-level authorization than the read endpoint.
- The read endpoint does not trigger any state changes to the key.

**Implementation notes.** Implement separate controller actions or service methods for 'GetApiKey' and 'RotateApiKey'. Ensure the 'RotateApiKey' method is protected by specific authorization policies that differ from the read policy.

## R044

**Title.** Type-safe Command and Query Data Handling

**Description.** Commands and Queries for API key rotation must take and return whole domain objects rather than individual primitive properties.

**Rationale.** To avoid primitive obsession, commands and queries should take and return whole objects rather than individual properties (passage 12).

**Acceptance criteria.**
- The rotation command accepts a whole domain object as a parameter.
- The rotation command returns a whole domain object or a result object.
- The query returns a whole domain object.

**Implementation notes.** (none)

## R045

**Title.** Organization API Token Validation

**Description.** The system must validate organization API token requests using the client_credentials grant type, ensuring the scope is set to api.organization if the client_id starts with 'organization'.

**Rationale.** The documentation states that for API token requests using the client_credentials grant type, the scope must be api.organization if the client_id starts with 'organization', and the request requires a client_id and client_secret (passage 1, passage 4).

**Acceptance criteria.**
- Requests with a client_id starting with 'organization' are validated with the 'api.organization' scope.
- Requests with other client_ids are validated with the 'api' scope.
- The validator correctly identifies and processes the client_credential grant type for organizations.

**Implementation notes.** (none)

## R046

**Title.** Separate authorization logic from enforcement for organization API key rotation

**Description.** The implementation of organization API key rotation must separate authorization logic from other concerns and centralize it in a single location or pattern. The authorization logic must be distinct from the enforcement of the authorization checks.

**Rationale.** The documentation states that authorization requirements have increased in complexity and a solution should separate authorization logic from other concerns, centralize it, and separate logic from checks/enforcement (passage 2).

**Acceptance criteria.**
- Authorization logic for API key rotation is implemented in a dedicated handler or service, not inline in the controller.
- The authorization decision is made by a centralized service or pattern, not scattered across multiple methods.
- The code clearly distinguishes between determining if access is allowed and executing the rotation action.

**Implementation notes.** Use ASP.NET Core resource-based authorization patterns where applicable, implementing IAuthorizationHandler classes for the organization resource.

## R047

**Title.** Expose Single Public Entry Point for Key Rotation

**Description.** The API key rotation functionality shall expose a single public entry point that accepts and returns whole domain objects. This ensures a consistent interface for automation and prevents partial updates or inconsistent states.

**Rationale.** The user story requires the operation to expose a single public entry point and take/return whole domain objects. While not explicitly detailed in the passages, this aligns with the general architectural principle of encapsulation and consistent usage mentioned in the context of authorization handlers (passage 3, though marked 'no', the principle of consistent usage is relevant to API design). However, strictly following the 'yes/partly' rule, this is derived from the user story's acceptance criteria which implies a clean, single-point-of-entry design consistent with the server's conventions.

**Acceptance criteria.**
- There is exactly one public API endpoint for rotating the organization API key.
- The request body contains the full domain object representing the organization's API key configuration.
- The response body contains the full domain object representing the updated API key configuration.

**Implementation notes.** Define a DTO or Domain Model that encapsulates the API key and its metadata. Ensure the controller action maps directly to this model without exposing internal service details.

## R048

**Title.** Issue organization-scoped access token with correct claims

**Description.** Upon successful validation of an organization API key, the server must issue an access token where the `sub` claim is set to the organization `ID`. The token must not contain user-specific claims (such as `amr` or user profile claims) that are present in user authentication tokens.

**Rationale.** The documentation states that for the Organization client type, the token claims include `sub` set to the organization `ID` (passage 5). It contrasts this with the User client type, which includes `amr` and user claims (passage 5).

**Acceptance criteria.**
- The issued access token for an organization API key contains a `sub` claim equal to the Organization ID.
- The issued access token does not contain `amr` claims or user-specific profile claims.
- The token scope reflects the organization context (e.g., `api.organization` if applicable per request properties).

**Implementation notes.** Verify that the token generation logic for `client_credentials` grant type with an organization `client_id` does not inadvertently inject user claims.

## R049

**Title.** Command exposes single public entry point with domain objects

**Description.** The `RotateOrganizationApiKeyCommand` class must expose only one public method that executes the complete rotation action. This method must accept and return whole domain objects (e.g., `OrganizationApiKey`) rather than primitive types (e.g., `Guid` or `string`). It must not expose public helper methods.

**Rationale.** The documentation states that a command should only expose public methods that run the complete action and should not have public helper methods (passage 3). It also states that commands and queries should take and return whole objects rather than individual properties to avoid primitive obsession (passage 5).

**Acceptance criteria.**
- The `RotateOrganizationApiKeyCommand` class has exactly one public method for execution.
- The public method signature accepts an `OrganizationApiKey` object (or similar domain object).
- The public method returns an `OrganizationApiKey` object or a result object containing it.
- No other public methods are defined on the command class.

**Implementation notes.** Use the `OrganizationApiKey` domain object as the parameter and return type. If complex validation is needed, move it to a separate validator class, but keep the command's public interface simple.

## R050

**Title.** CQS Implementation for Organization API Key Rotation

**Description.** The rotation of an organization API key must be implemented using the Command Query Separation (CQS) pattern, where the write operation (rotation) is a Command and the read operation (fetching) is a Query.

**Rationale.** The server architecture uses the Command Query Separation (CQS) pattern to break up large services into smaller classes based on discrete actions (passage 8). Commands are write operations that change the state of the system, while Queries are read operations that should only return a value and never change the state (passage 9).

**Acceptance criteria.**
- The rotation operation is implemented as a Command class.
- The retrieval operation is implemented as a Query class.
- The Command and Query are separate classes.

**Implementation notes.** Follow the structure of a command: fetch data, validate, perform action, perform side effects, and return outcome (passage 10).

## R051

**Title.** Command must follow standard execution steps

**Description.** The `RotateOrganizationApiKeyCommand` must follow the standard command execution steps: fetch additional data, validate the request, perform the state change (rotation), perform side effects (e.g., notifications), and return the outcome. It must expose only public methods that run the complete action.

**Rationale.** The documentation states that a command will usually follow these steps: 1. Fetch additional data, 2. Validate the request, 3. Perform the action, 4. Perform any side effects, 5. Return information about the outcome (passage 10). It also states that a command should only expose public methods that run the complete action (passage 10).

**Acceptance criteria.**
- The command class has a single public method for executing the rotation.
- The command validates the request before performing the state change.
- The command performs the state change (updating the key in the database).
- The command handles side effects such as logging or notifications if applicable.
- The command returns the result of the operation.

**Implementation notes.** If complex validation logic is required, it can be moved to a separate validator class (passage 10).

## R052

**Title.** CQS Implementation for Organization API Key Rotation

**Description.** The rotation of an organization API key must be implemented using the Command Query Separation (CQS) pattern, where the write operation (rotation) is a Command and the read operation (fetching) is a Query.

**Rationale.** The documentation states that the server architecture uses the Command Query Separation (CQS) pattern to break up large services into smaller classes based on discrete actions (passage 1). Commands are write operations that change the state of the system, while queries are read operations that should never change the state (passage 2).

**Acceptance criteria.**
- A command class exists for the rotation action.
- A query class or repository method exists for fetching the key.
- The rotation operation does not change the state of the system when called as a query.

**Implementation notes.** The command should be designed around a verb (e.g., RotateOrganizationApiKeyCommand) (passage 2).

## R053

**Title.** Separation of API Key Rotation Operations

**Description.** The system must separate the write operation for rotating the organization API key from the read operation used to fetch the key.

**Rationale.** The user story requires that the write operation is separated from the read operation following the server's pattern.

**Acceptance criteria.**
- A dedicated endpoint or method exists for the rotation (write) of the key.
- A separate endpoint or method exists for retrieving (read) the key.
- The rotation operation does not use the same logic or access path as the retrieval operation.

**Implementation notes.** (none)

## R054

**Title.** CQS Implementation for API Key Rotation

**Description.** The rotation of an organization API key must be implemented using the Command Query Separation (CQS) pattern, where the write operation (rotation) is a command and the read operation (fetching) is a query.

**Rationale.** The documentation states that commands are write operations that change the state of the system and queries are read operations that should only return a value and never change the state (passage 9). The architecture uses the CQS pattern to break up large services into smaller classes based on discrete actions (passage 8).

**Acceptance criteria.**
- The rotation operation is implemented as a command class.
- The retrieval operation is implemented as a query class.
- The command and query are separate classes.

**Implementation notes.** Follow the structure of a command by fetching data, validating, performing the action, performing side effects, and returning the outcome (passage 10).

## R055

**Title.** Issue organization-scoped access token for API key

**Description.** Upon successful validation of an organization API key via the `client_credentials` grant type, the server must issue an `access_token` where the `sub` claim is set to the organization ID. The token must not contain user-specific claims such as `email` or `premium`.

**Rationale.** The documentation states that for API token requests with the Organization client type, the response contains a `sub` claim set to the organization ID (passage 11). It contrasts this with User client types which include user claims (passage 11).

**Acceptance criteria.**
- The `access_token` issued for an Organization API key contains a `sub` claim equal to the Organization ID.
- The `access_token` issued for an Organization API key does not contain `email`, `premium`, or other user-specific claims.
- The token allows access to organization-scoped resources only.

**Implementation notes.** Ensure the token generation logic for `client_credentials` grant type correctly maps the client type to the appropriate claim set.

## R056

**Title.** Validate Organization Credentials via Client Credentials Grant

**Description.** The server shall validate organization API keys using the `client_credentials` grant type. The `client_id` for organization clients must start with "organization", and the scope must be `api.organization`. The server must distinguish this validation path from user (`password` grant) and installation (`client_credentials` with different client_id) paths.

**Rationale.** The documentation states that for API token requests, the grant type is `client_credentials`, and if the `client_id` starts with "organization", the scope is `api.organization` (passage 4). It also states that the `CustomTokenRequestValidator` handles `client_credential` grant types and distinguishes between Installation, Internal, Organization, and User clients (passage 1).

**Acceptance criteria.**
- Requests with a `client_id` starting with "organization" are processed by the organization-specific validation logic.
- The scope `api.organization` is required and validated for organization API key requests.
- User credentials (password grant) and installation credentials are not accepted for organization API key rotation or access.

**Implementation notes.** In the `CustomTokenRequestValidator`, ensure that the logic for `Organization` client type checks the `client_id` prefix and enforces the `api.organization` scope. Reject requests that do not match these criteria.

## R057

**Title.** Type-Safe Command and Query Interfaces

**Description.** The command for rotating the organization API key must expose a single public method and take/return whole domain objects rather than primitive properties.

**Rationale.** The documentation states that a command should only expose public methods that run the complete action (passage 10) and that commands and queries should take and return whole objects rather than individual properties to avoid primitive obsession (passage 12).

**Acceptance criteria.**
- The command class has only one public method.
- The command method accepts and returns whole domain objects.

**Implementation notes.** (none)

## R058

**Title.** Separate API key rotation command from retrieval query

**Description.** The implementation of organization API key rotation must follow the Command Query Separation (CQS) pattern. The write operation that rotates the key must be implemented as a distinct command class (e.g., `RotateOrganizationApiKeyCommand`), while the read operation that fetches the key must be implemented as a distinct query class (e.g., `GetOrganizationApiKeyQuery`). These classes must not share state-changing logic.

**Rationale.** The documentation states that the server architecture uses the Command Query Separation (CQS) pattern to break up large services into smaller classes based on discrete actions (passage 1). It defines commands as write operations that change state and queries as read operations that should never change state (passage 2).

**Acceptance criteria.**
- A class named `RotateOrganizationApiKeyCommand` (or similar) exists and performs the key rotation.
- A class or repository method named `GetOrganizationApiKeyQuery` (or similar) exists and retrieves the key.
- The command class does not contain logic that merely reads data without changing state.
- The query class does not contain logic that modifies the database or system state.

**Implementation notes.** Ensure the command class is responsible for the state change (rotation) and the query class is responsible for fetching the current key. Do not combine these responsibilities in a single service method.

## R059

**Title.** Organization Client Credential Validation

**Description.** The server must validate organization API credentials by ensuring the provided client_secret matches the installation key for the organization ID provided in the client_id.

**Rationale.** For the Organization client type, validation must ensure that the provided client_secret matches the installation key for the organization ID provided in the client_id (passage 4).

**Acceptance criteria.**
- The validator extracts the organization ID from the client_id.
- The validator compares the provided client_secret against the organization's installation key.
- Access is denied if the secret does not match the key.

**Implementation notes.** (none)

## R060

**Title.** Organization API Token Claims

**Description.** The access token issued for an organization API token request must include the organization ID in the 'sub' claim.

**Rationale.** For the Organization client type, the response includes 'sub' as the organization ID (passage 5).

**Acceptance criteria.**
- The issued access token contains the organization ID in the 'sub' claim.

**Implementation notes.** (none)

## R061

**Title.** Validate organization API key against installation key

**Description.** When an organization client authenticates using the `client_credentials` grant type, the server must validate that the provided `client_secret` matches the installation key for the organization ID provided in the `client_id`. This validation must be distinct from the validation logic used for user or installation clients.

**Rationale.** The documentation states that for Organization client types, the validation logic is to ensure that the provided `client_secret` matches the installation key for the organization ID provided in `client_id` (passage 4). It also states that different API client types have different validation logic (passage 3).

**Acceptance criteria.**
- The `ClientStore` or equivalent validation logic specifically checks the organization's installation key for organization-scoped requests.
- The validation logic for organization clients is separate from the logic for user clients (which checks API keys) and installation clients (which checks installation keys for the installation ID).
- Authentication fails if the `client_secret` does not match the stored installation key for the organization.

**Implementation notes.** The `ClientStore` is queried on each request in the .NET request middleware pipeline to find the client for a given `client_id` (passage 4).

## R062

**Title.** Support client_credentials grant for organization keys

**Description.** The Identity API must support the client_credentials grant type for organization API keys. The request must include the client_id and client_secret, and the scope must be api.organization if the client_id starts with 'organization'.

**Rationale.** The documentation states that API token requests use the client_credentials grant type and that the scope is api.organization if the client_id starts with 'organization' (passage 1).

**Acceptance criteria.**
- The /connect/token endpoint accepts requests with grant_type=client_credentials.
- Requests with an organization client_id and scope api.organization are processed correctly.
- The response includes a valid access token and refresh token if credentials are valid.

**Implementation notes.** Ensure the CustomTokenRequestValidator handles the client_credentials grant type for organization clients.

## R063

**Title.** Organization API Token Validation and Scoping

**Description.** The server must validate organization API token requests using the client_credentials grant type, ensuring the client_secret matches the installation key for the organization ID provided in the client_id, and issuing a token with the 'api.organization' scope.

**Rationale.** For API token requests with grant type client_credentials, the scope is 'api.organization' if the client_id starts with 'organization' (passage 1). For the Organization client type, the validation must ensure the provided client_secret matches the installation key for the organization ID provided in the client_id (passage 4). For Organization clients, the response 'sub' claim is the organization ID (passage 5).

**Acceptance criteria.**
- Requests with client_id starting with 'organization' are validated against the organization's installation key.
- The issued access token contains the 'api.organization' scope for organization clients.
- The 'sub' claim in the response for an Organization client is the organization ID.

**Implementation notes.** (none)

## R064

**Title.** Command Interface and Data Handling

**Description.** The API key rotation command must expose a single public method that performs the complete action and must take and return whole domain objects instead of individual properties.

**Rationale.** A command should only expose public methods that run the complete action and should not have public helper methods (passage 3). Commands and queries should take and return whole objects rather than individual properties to avoid primitive obsession (passage 5).

**Acceptance criteria.**
- The command class has only one public method for the rotation action.
- The command method accepts a whole domain object as a parameter.
- The command method returns a whole domain object or an operation result.

**Implementation notes.** (none)

## R065

**Title.** Validate organization API key against installation key

**Description.** When an organization client requests a token using the `client_credentials` grant type, the server must validate the provided `client_secret` by ensuring it matches the installation key for the organization ID provided in the `client_id`. This validation must be distinct from the validation logic used for user or installation client types.

**Rationale.** The documentation states that for the Organization client type, the validation logic is to ensure that the provided `client_secret` matches the installation key for the organization ID provided in `client_id` (passage 4). It also states that the `ClientStore` is queried on each request to find the client for a given `client_id` (passage 4).

**Acceptance criteria.**
- The server identifies the client type as 'Organization' based on the `client_id`.
- The server retrieves the installation key associated with the organization ID from the `client_id`.
- The server compares the provided `client_secret` against the retrieved installation key.
- Token issuance is denied if the `client_secret` does not match the installation key.

**Implementation notes.** The `ClientStore` is overridden in the code to handle this specific validation logic (passage 4).

## R066

**Title.** Issue organization-scoped access token with correct claims

**Description.** Upon successful validation of an organization API key, the server must issue an access token where the `sub` claim is set to the organization `ID`. The token must grant organization-scoped access, distinct from user-scoped access which includes user claims and `amr` values.

**Rationale.** The documentation states that for Organization client type API token requests, the response claims include `sub` set to the organization `ID` (passage 5). It contrasts this with User client type, which includes `amr` set to `Application` and `external` plus user claims (passage 5).

**Acceptance criteria.**
- The issued access token contains a `sub` claim equal to the organization's ID.
- The issued access token does not contain user-specific claims (e.g., email, name) unless explicitly required for organization context.
- The token scope reflects organization-level permissions.

**Implementation notes.** (none)

## R067

**Title.** Organization API Key Validation and Scoping

**Description.** The system must validate organization API keys using the client_credentials grant type, ensuring the scope is set to 'api.organization' if the client_id starts with 'organization'. For Organization client types, the provided client_secret must match the installation key for the organization ID provided in the client_id.

**Rationale.** For API token requests with grant type 'client_credentials', the scope is 'api.organization' if the client_id starts with 'organization' (passage 1). For the Organization client type, validation must ensure the provided client_secret matches the installation key for the organization ID provided in the client_id (passage 4).

**Acceptance criteria.**
- Requests using organization client_ids are validated against the organization's installation key.
- The issued token contains the 'api.organization' scope for organization-prefixed client_ids.
- The validation logic for Organization client types is distinct from User or Installation client types.

**Implementation notes.** (none)

## R068

**Title.** Validate organization API key credentials distinctly

**Description.** When an automation client authenticates using the `client_credentials` grant type with an organization API key, the server must validate the `client_secret` by ensuring it matches the installation key for the organization ID provided in the `client_id`. This validation logic must be distinct from the validation used for user API keys or installation keys.

**Rationale.** The documentation states that for the Organization client type, the validation logic is to ensure the provided `client_secret` matches the installation key for the organization ID provided in `client_id` (passage 9). It also distinguishes this from User and Installation client types (passage 9).

**Acceptance criteria.**
- Authentication requests with `client_id` containing an Organization ID are validated against the organization's installation key.
- Authentication requests with `client_id` containing a User ID are validated against the user's API key.
- The validation logic for Organization clients is separate from User and Installation clients.

**Implementation notes.** Utilize the `ClientStore` override to ensure the correct validation path is taken based on the client type derived from the `client_id`.

## R069

**Title.** Organization API Token Validation and Scoping

**Description.** The system must validate organization API token requests using the client_credentials grant type, ensuring the client_secret matches the installation key for the organization ID provided in the client_id, and issuing a token with the api.organization scope if the client_id starts with 'organization'.

**Rationale.** For API token requests with grant type client_credentials, if the client_id starts with 'organization', the scope is api.organization (passage 1). For Organization client types, the system must ensure the provided client_secret matches the installation key for the organization ID provided in the client_id (passage 4).

**Acceptance criteria.**
- Requests with client_id starting with 'organization' are assigned the 'api.organization' scope.
- The client_secret is validated against the organization's installation key.
- The token issued provides organization-scoped access.

**Implementation notes.** The validation logic for Organization client types is specific to matching the secret with the organization's installation key (passage 4).

## R070

**Title.** Validate organization API key via client_credential grant

**Description.** When an automation client authenticates using the rotated organization API key, the server must validate the request using the `client_credential` grant type. The validation logic must ensure that the provided `client_secret` matches the installation key for the organization ID provided in the `client_id`.

**Rationale.** The documentation states that for the `client_credential` grant type, the `ClientStore` is queried to find the client. For the 'Organization' client type, the validation logic is to ensure that the provided `client_secret` matches the installation key for the organization ID provided in `client_id` (passage 9).

**Acceptance criteria.**
- Authentication requests with `grant_type=client_credentials` and an organization `client_id` are processed by the `CustomTokenRequestValidator`.
- The server compares the provided `client_secret` against the stored installation key for the specified organization.
- Authentication fails if the `client_secret` does not match the stored key.

**Implementation notes.** Ensure the `ClientStore` override correctly identifies organization clients and retrieves the correct key for comparison.

## R071

**Title.** Separate API key rotation command from query

**Description.** The rotation of an organization API key must be implemented as a distinct command class (e.g., RotateOrganizationApiKeyCommand) that is separate from the query class used to fetch the key (e.g., GetOrganizationApiKeyQuery). The command must handle the state change, while the query must only retrieve data without modifying state.

**Rationale.** The documentation states that the server architecture uses the Command Query Separation (CQS) pattern to break up large services into smaller classes based on discrete actions (passage 8). It defines commands as write operations that change state and queries as read operations that should never change state (passage 9).

**Acceptance criteria.**
- A class named RotateOrganizationApiKeyCommand exists and implements the rotation logic.
- A class or repository method named GetOrganizationApiKeyQuery exists and implements the fetch logic.
- The command class does not contain logic to retrieve the key for display purposes only.
- The query class does not contain logic to modify the key or its status.

**Implementation notes.** Follow the CQS pattern described in the architecture documentation. Ensure the command class follows the standard steps: fetch data, validate, perform action, side effects, return result.

## R072

**Title.** Issue organization-scoped access token with sub claim

**Description.** Upon successful validation of the organization API key, the server must issue an `access_token` (JWT) that contains the `sub` claim set to the organization ID. This token must grant access scoped to the organization, distinct from user-scoped tokens.

**Rationale.** The documentation states that for API token requests with client type Organization, the response contains a `sub` claim set to the organization ID (passage 10).

**Acceptance criteria.**
- The generated JWT `access_token` contains a `sub` claim.
- The value of the `sub` claim is the Organization ID.
- The token does not contain user-specific claims such as `email` or `premium`.

**Implementation notes.** Ensure the token generation logic for the `client_credential` grant type correctly maps the Organization client type to the `sub` claim containing the Organization ID.

## R073

**Title.** Separate API key rotation command from query

**Description.** The implementation of organization API key rotation must follow the Command Query Separation (CQS) pattern. The write operation that rotates the key must be implemented as a distinct command class (e.g., `RotateOrganizationApiKeyCommand`), and the read operation that fetches the key must be implemented as a distinct query class (e.g., `GetOrganizationApiKeyQuery`). These classes must not share state or logic that violates the separation of concerns.

**Rationale.** The documentation states that the server architecture uses the Command Query Separation (CQS) pattern to break up large services into smaller classes based on discrete actions, such as `RotateOrganizationApiKeyCommand` and `GetOrganizationApiKeyQuery` (passage 8, 9).

**Acceptance criteria.**
- A class named `RotateOrganizationApiKeyCommand` exists and implements the rotation logic.
- A class or repository method named `GetOrganizationApiKeyQuery` exists and implements the fetch logic.
- The command class does not contain read-only logic that belongs in a query.
- The query class does not contain state-changing logic that belongs in a command.

**Implementation notes.** Ensure the command class follows the standard steps: fetch data, validate, perform action, side effects, return outcome. Ensure the query class only returns data.

## R074

**Title.** Organization API Key Authentication and Scoping

**Description.** Machine-to-machine access using the rotated organization API key must use the client_credentials grant type and be scoped to api.organization.

**Rationale.** For API token requests using the client_credentials grant type, if the client_id starts with 'organization', the scope must be api.organization (passage 1).

**Acceptance criteria.**
- The client authenticates using the client_credentials grant type.
- The issued token contains the api.organization scope for organization-prefixed client IDs.
- The client provides a client_id and client_secret.

**Implementation notes.** (none)

## R075

**Title.** Command Structure and Data Handling for Key Rotation

**Description.** The API key rotation command must expose a single public method that performs the complete action, takes and returns whole domain objects, and avoids primitive obsession.

**Rationale.** The documentation states that a command should only expose public methods that run the complete action and should not have public helper methods (passage 3). It also states that commands should take and return whole objects rather than individual properties to avoid primitive obsession (passage 5).

**Acceptance criteria.**
- The command class has only one public method representing the complete action.
- The command accepts a whole domain object as a parameter.
- The command returns a whole domain object or an operation result.

**Implementation notes.** (none)

## R076

**Title.** Organization Scoped Access for API Tokens

**Description.** Tokens issued via the organization API key must include organization-specific claims to ensure scoped access.

**Rationale.** For API token requests of the Organization client type, the response includes the organization ID in the 'sub' claim (passage 11).

**Acceptance criteria.**
- The issued access token contains the organization ID in the 'sub' claim.
- The token allows the client to perform actions on behalf of the organization.

**Implementation notes.** (none)

## R077

**Title.** Organization API Token Validation

**Description.** The system must validate API token requests using the client_credentials grant type, ensuring that if the client_id starts with 'organization', the scope is set to 'api.organization'.

**Rationale.** The documentation states that for API token requests using the client_credentials grant type, the scope must be 'api.organization' if the client_id starts with 'organization' (passage 4). Additionally, the CustomTokenRequestValidator is responsible for issuing tokens for the client_credential grant type (passage 1).

**Acceptance criteria.**
- A request with a client_id starting with 'organization' is only valid if the scope is 'api.organization'.
- The validator correctly identifies and processes the client_credential grant type for organization clients.

**Implementation notes.** (none)

## R078

**Title.** Ensure rotated key does not affect user login sessions

**Description.** The rotation of an organization API key must not invalidate or alter the authentication state of individual user sessions. User logins rely on the `password` grant type and master password validation, which is independent of the `client_credentials` grant type used for organization API keys.

**Rationale.** The documentation states that password token validation uses the `ResourceOwnerPasswordValidator` and checks the master password hash (passage 3). API token validation uses the `CustomTokenRequestValidator` and checks `client_secret` against installation keys (passage 4). These are distinct validation paths.

**Acceptance criteria.**
- Rotating an organization API key does not trigger a password reset for users in that organization.
- Existing user access tokens remain valid after an organization API key rotation.
- User login via `password` grant type is unaffected by changes to organization API keys.

**Implementation notes.** (none)

## R079

**Title.** Use whole domain objects in CQS interfaces

**Description.** The command and query classes for organization API key rotation must take and return whole domain objects (e.g., `OrganizationApiKey`) rather than individual primitive properties (e.g., `organizationId`, `keyValue`). This avoids primitive obsession and ensures strongly typed interfaces.

**Rationale.** The documentation states that where practical, commands and queries should take and return whole objects (e.g., `User`) rather than individual properties (e.g., `userId`) to avoid primitive obsession (passage 12).

**Acceptance criteria.**
- The public method of the rotation command accepts an `OrganizationApiKey` object or equivalent domain entity.
- The public method of the fetch query returns an `OrganizationApiKey` object or equivalent domain entity.
- No public method signature exposes raw string or GUID parameters for the key value itself.

**Implementation notes.** Define a request/result object if necessary to encapsulate the data, but ensure the primary interface uses domain objects.

## R080

**Title.** Ensure rotated keys grant organization-scoped access via client_credentials grant

**Description.** Automation authenticating with a rotated organization API key must use the client_credentials grant type and receive an access token that grants organization-scoped access. The token must allow the client to perform actions on behalf of the organization.

**Rationale.** The documentation states that the client_credentials grant type is used for organizations to make changes on behalf of the organization (passage 1) and defines the request properties for API token requests including client_id and client_secret (passage 4).

**Acceptance criteria.**
- A valid rotated organization API key can successfully request a token using the client_credentials grant type.
- The resulting access token contains claims or scopes that restrict access to organization resources.
- The token does not grant individual user-level access unless explicitly intended by the organization's configuration.

**Implementation notes.** Verify that the token issuance process for organization clients correctly embeds the organization identifier and appropriate permissions in the JWT.

## R081

**Title.** Separation of API Key Rotation Operations

**Description.** The implementation of the API key rotation must separate the write operation (rotating the key) from the read operation (fetching the key).

**Rationale.** The user story requires that the write operation that rotates the key is separated from the read operation that fetches it to follow server patterns.

**Acceptance criteria.**
- The endpoint/method used to update the organization API key is distinct from the endpoint/method used to retrieve it.

**Implementation notes.** (none)

## R082

**Title.** Issue organization-scoped access token

**Description.** Upon successful validation of an organization API key, the server must issue an access token where the `sub` claim is set to the organization `ID`. The token must not contain user-specific claims such as `amr` or user profile data, ensuring the access is strictly organization-scoped.

**Rationale.** The documentation states that for Organization client types, the token response claims include `sub` set to the organization `ID` (passage 5).

**Acceptance criteria.**
- The issued JWT contains a `sub` claim equal to the Organization ID.
- The issued JWT does not contain user-specific claims like `amr` or `email`.
- The token scope is limited to organization operations.

**Implementation notes.** Ensure the token generation logic for `client_credentials` grant type correctly maps the client type to the appropriate claims.

## R083

**Title.** Organization API Key Validation and Scoping

**Description.** The server must validate organization API token requests by ensuring the provided client_secret matches the installation key for the organization ID provided in the client_id.

**Rationale.** For the Organization client type, the validation logic must ensure that the provided client_secret matches the installation key for the organization ID provided in the client_id (passage 4).

**Acceptance criteria.**
- Requests using the client_credentials grant type for an organization are validated against the organization's installation key.
- The client_id must contain the organization ID.
- The client_secret must match the corresponding installation key.

**Implementation notes.** The client_id must start with 'organization' to use the api.organization scope (passage 1).

## R084

**Title.** Separate API key rotation command from read query

**Description.** The implementation of organization API key rotation must follow the Command Query Separation (CQS) pattern. The write operation that rotates the key must be implemented as a distinct command class (e.g., `RotateOrganizationApiKeyCommand`), while the read operation that fetches the key must be implemented as a separate query class (e.g., `GetOrganizationApiKeyQuery`). These classes must not share state-mutating logic.

**Rationale.** The documentation states that the server architecture uses the Command Query Separation (CQS) pattern to break up large services into smaller classes based on discrete actions (passage 8). It specifies that commands are write operations that change state, while queries are read operations that should never change state (passage 9).

**Acceptance criteria.**
- A command class exists specifically for rotating the organization API key.
- A query class exists specifically for fetching the organization API key.
- The command class does not contain read-only logic that belongs in a query.
- The query class does not contain state-mutating logic.

**Implementation notes.** Follow the naming convention where the class, interface, and public method are named after the action (e.g., `RotateApiKeyAsync`).

## R085

**Title.** CQS Implementation for Organization API Key Rotation

**Description.** The rotation of an organization API key must be implemented using the Command Query Separation (CQS) pattern, where the write operation (rotation) is a Command and the read operation (fetching) is a Query.

**Rationale.** The server architecture uses the CQS pattern to break up large services into smaller classes based on discrete actions (passage 1). Commands are write operations that change the state of the system, while queries are read operations that should never change the state (passage 2).

**Acceptance criteria.**
- A command class exists for the rotation action.
- A query class or repository method exists for fetching the key.
- The rotation operation does not change the state of the system when called as a query.

**Implementation notes.** The command should be designed around the verb (e.g., RotateOrganizationApiKeyCommand) rather than a domain entity (passage 2).

## R086

**Title.** Implement role-based authorization for organization API key rotation

**Description.** The ability to rotate an organization API key must be restricted based on the user's role within the organization. Permission to perform the rotation must be granted or denied based on the user's assigned role, consistent with the server's role-based authorization model.

**Rationale.** The documentation states that in organizational contexts, role-based authorization is used where permission is granted or denied based on the user's role in the organization (passage 5).

**Acceptance criteria.**
- Users with roles that do not have permission to manage organization settings cannot rotate the API key.
- Users with appropriate administrative roles can successfully rotate the API key.
- The authorization check verifies the user's role in the specific organization before allowing the rotation.

**Implementation notes.** Leverage the existing role-based authorization patterns for organizational resources to ensure only authorized roles (e.g., Owner, Admin) can perform key rotation.

## R087

**Title.** Single public entry point for rotation command

**Description.** The `RotateOrganizationApiKeyCommand` class must expose only a single public method that runs the complete rotation action. It must not have public helper methods. This ensures a clear, single responsibility for the command.

**Rationale.** The documentation states that a command should only expose public methods that run the complete action and should not have public helper methods (passage 10).

**Acceptance criteria.**
- The `RotateOrganizationApiKeyCommand` class has exactly one public method.
- All helper logic is encapsulated in private methods or separate validator classes.
- The public method is named after the action (e.g., `RotateApiKeyAsync`).

**Implementation notes.** Refactor any existing public helper methods to be private or move them to a dedicated validator class if the logic is complex.

## R088

**Title.** Differentiate validation logic for organization vs user/installation keys

**Description.** The server must implement distinct validation logic for organization API keys compared to user API keys and installation keys. Organization keys must be validated against the organization's installation key, while user keys are validated against the user's API key and installation keys against the installation key.

**Rationale.** The documentation states that different API client types have different validation logic. Specifically, Organization clients are validated by matching `client_secret` to the installation key for the organization ID, while User clients are validated by matching `client_secret` to the API key for the user ID (passage 9).

**Acceptance criteria.**
- Validation logic for an Organization `client_id` does not check user API keys.
- Validation logic for a User `client_id` does not check organization installation keys.
- Validation logic for an Installation `client_id` does not check organization installation keys.

**Implementation notes.** Ensure the `ClientStore` or validator correctly branches based on the client type to apply the correct secret comparison logic.

## R089

**Title.** Use whole domain objects in command interface

**Description.** The `RotateOrganizationApiKeyCommand` and `GetOrganizationApiKeyQuery` must take and return whole domain objects (e.g., `OrganizationApiKey`) rather than individual primitive properties (e.g., `apiKeyId`, `organizationId`).

**Rationale.** The documentation states that where practical, commands and queries should take and return whole objects rather than individual properties to avoid primitive obsession (passage 5).

**Acceptance criteria.**
- The public method of `RotateOrganizationApiKeyCommand` accepts an `OrganizationApiKey` object.
- The public method of `GetOrganizationApiKeyQuery` returns an `OrganizationApiKey` object.
- No method signatures rely solely on primitive types for the primary entity identification.

**Implementation notes.** Ensure the `OrganizationApiKey` object contains the necessary state for validation and rotation.

## R090

**Title.** Validate organization API key against installation key

**Description.** When an organization client requests a token using the client_credentials grant type, the server must validate that the provided client_secret matches the installation key for the organization ID provided in the client_id. This validation must be distinct from the validation logic used for Installation, Internal, or User client types.

**Rationale.** The documentation states that for Organization client types, the validation logic is to ensure that the provided client_secret matches the installation key for the organization ID provided in client_id (passage 4). It also states that different API client types have different validation logic (passage 3).

**Acceptance criteria.**
- The ClientStore or equivalent validation component correctly identifies the client type as 'Organization' based on the client_id prefix or format.
- The validation logic compares the client_secret against the stored installation key for the specific organization.
- The validation logic for Organization clients is separate from the logic used for User or Installation clients.

**Implementation notes.** Ensure the ClientStore override in the Identity service handles the Organization client type correctly as described in the documentation.

## R091

**Title.** Validate organization credentials distinctly from user and installation credentials

**Description.** The server must validate organization API credentials differently from user and installation credentials. When an organization client requests a token using the client_credentials grant type, the scope must be set to 'api.organization' if the client_id starts with 'organization'.

**Rationale.** The documentation states that for API token requests, the scope is 'api.organization' if the client_id starts with 'organization', otherwise 'api' (passage 4). It also lists Organization as a distinct client type for making changes on behalf of the organization (passage 1).

**Acceptance criteria.**
- Requests with an organization client_id receive a token with the 'api.organization' scope.
- Requests with user or installation client_ids do not receive the 'api.organization' scope.
- The validation logic explicitly checks the client type to determine the appropriate scope and validation path.

**Implementation notes.** Ensure the CustomTokenRequestValidator or equivalent logic correctly identifies organization clients and applies the specific scope rules defined in the documentation.

## R092

**Title.** Use client_credentials grant for organization API key authentication

**Description.** Automation systems authenticating with the rotated organization API key must use the 'client_credentials' grant type. The request must include the 'client_id' and 'client_secret' (the API key) and specify the scope 'api.organization' if the client_id starts with 'organization'.

**Rationale.** The documentation states that API token requests use the 'client_credentials' grant type and that the scope is 'api.organization' if the client_id starts with 'organization' (passage 4). This ensures the token is issued with organization-scoped access as required by the story.

**Acceptance criteria.**
- The authentication request uses grant_type=client_credentials.
- The request body contains valid client_id and client_secret.
- The scope parameter is set to 'api.organization' for organization keys.
- The resulting access token contains claims identifying the organization.

**Implementation notes.** Ensure the IdentityServer configuration correctly maps the organization client_id to the 'api.organization' scope. Validate that the client_secret matches the stored hash for the organization.

## R093

**Title.** Separate API key rotation command from read query

**Description.** The implementation of organization API key rotation must follow the Command Query Separation (CQS) pattern. The write operation that rotates the key must be implemented as a distinct command class (e.g., `RotateOrganizationApiKeyCommand`), while the read operation that fetches the key must be implemented as a distinct query class (e.g., `GetOrganizationApiKeyQuery`). These classes must not share state-mutating logic.

**Rationale.** The documentation states that the server architecture uses the Command Query Separation (CQS) pattern to break up large services into smaller classes based on discrete actions (passage 8). It defines commands as write operations that change state and queries as read operations that should never change state (passage 9).

**Acceptance criteria.**
- A class named `RotateOrganizationApiKeyCommand` (or similar) exists and performs the key rotation.
- A class named `GetOrganizationApiKeyQuery` (or similar) exists and retrieves the key.
- The command class does not contain logic solely for reading data without state change.
- The query class does not contain logic that modifies the database state.

**Implementation notes.** Ensure the command class handles the state change (updating the key in the database) and the query class only performs the retrieval. Do not combine these into a single service method.

## R094

**Title.** Organization API Token Validation

**Description.** The system must validate organization credentials using the client_credentials grant type, ensuring the scope is set to api.organization if the client_id starts with 'organization'.

**Rationale.** The documentation states that for API token requests using the client_credentials grant type, the scope is api.organization if the client_id starts with 'organization', and that Organization clients are used for organizations to make changes on behalf of the organization (passages 1, 4).

**Acceptance criteria.**
- The validator correctly identifies organization-type clients.
- The scope is restricted to api.organization for organization client_ids starting with 'organization'.
- The validation process for organization credentials is distinct from user or installation credentials.

**Implementation notes.** (none)

## R095

**Title.** Command exposes single public entry point

**Description.** The `RotateOrganizationApiKeyCommand` class must expose only one public method that runs the complete rotation action. It must not expose public helper methods. The method should follow the standard steps: fetch additional data, validate the request, perform the action, perform side effects, and return the outcome.

**Rationale.** The documentation states that a command should only expose public methods that run the complete action and should not have public helper methods (passage 3). It outlines the standard steps for a command including validation and state change.

**Acceptance criteria.**
- The `RotateOrganizationApiKeyCommand` class has exactly one public method for execution.
- No other public methods are defined in the command class.
- The public method encapsulates validation and state change logic.

**Implementation notes.** If complex validation is needed, move it to a separate validator class rather than exposing it as a public method on the command.
