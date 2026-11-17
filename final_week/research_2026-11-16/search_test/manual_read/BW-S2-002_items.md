# Manual reading: BW-S2-002 (143 requirements, mixed, the option is hidden)

**Story.** Add server-side authorization checks for a new resource type. As a server developer, I want to add authorization checks for a new resource type following the server's established pattern, so that users can only create, read, update and delete the resources they are permitted to.

**Criteria.**
1. The permitted operations on the resource are defined explicitly
2. A dedicated handler decides each operation and is registered with the framework
3. Controllers check authorization before mutating or returning the resource
4. Updates are authorized against the stored object, not the incoming request
5. A failed check is indistinguishable from a missing resource

## R001

**Title.** Implement dedicated authorization handler for the new resource

**Description.** A dedicated authorization handler class must be implemented for the new resource type. This handler must inherit from AuthorizationHandler and implement the HandleRequirementAsync method to evaluate authorization for each defined operation. The handler must be registered with the dependency injection container.

**Rationale.** The documentation states that developers implement IAuthorizationHandler classes for the resource being accessed (passage 6) and provides a specific pattern for defining and registering handlers (passage 14). The decision outcome confirms the use of ASP.NET Core resource-based authorization (passage 9).

**Acceptance criteria.**
- A class inheriting from AuthorizationHandler<NewResourceOperationRequirement, NewResource> is created.
- The HandleRequirementAsync method is implemented to handle all defined operations.
- The handler calls context.Succeed(requirement) when authorization is granted.
- The handler is registered in a service extensions class using services.AddScoped<IAuthorizationHandler, NewResourceAuthorizationHandler>();

**Implementation notes.** Follow the pattern in passage 14. The handler should contain private methods for specific authorization logic (e.g., CanCreate, CanRead) to keep the switch statement clean.

## R002

**Title.** Authorization for bulk read operations

**Description.** When performing bulk reads where a resource represents a scope (like an organization), a separate handler must be defined for that specific resource and operation combination.

**Rationale.** The documentation states that for bulk reads where a resource like an organization is used, a separate handler would require a definition for that combination of resource and operation (passage 4).

**Acceptance criteria.**
- Bulk read operations involving scope-based resources use a dedicated handler for that resource/operation pair.

**Implementation notes.** (none)

## R003

**Title.** Authorize Create operations before persistence

**Description.** Controllers or command handlers must invoke the authorization service for the Create operation on the new resource before any data is persisted to the database.

**Rationale.** The documentation states that for Create operations, the object should be instantiated and passed to AuthorizationService before the repository Create method is called (passage 16).

**Acceptance criteria.**
- Authorization check for Create is performed before the repository Create call.
- The check uses the instantiated resource object.

**Implementation notes.** Use _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Create) before calling the repository create method (passage 16).

## R004

**Title.** Register authorization handler in service extensions

**Description.** The new authorization handler must be registered in the service extensions class using `services.AddScoped<IAuthorizationHandler, [Resource]AuthorizationHandler>()`.

**Rationale.** The documentation states that the handler must be registered in a service extensions class using `services.AddScoped<IAuthorizationHandler, ...>` (passage 1).

**Acceptance criteria.**
- The handler is registered in the DI container.
- The registration uses the `AddScoped` lifetime.

**Implementation notes.** Add the registration to the appropriate `ServiceCollection` extension method.

## R005

**Title.** Authorize Update operations against the stored object

**Description.** Controllers must check authorization for Update operations by reading the unedited object from the database and passing it to the AuthorizationService. The incoming request object must not be used for the authorization check.

**Rationale.** The documentation explicitly warns against using the request object as the authorization input for updates, stating it is not a trusted source. The unedited object from the database must be used (passage 18).

**Acceptance criteria.**
- The object passed to the authorization check is fetched from the database, not from the request.
- Authorization check is performed before any modifications to the object are applied.

**Implementation notes.** Fetch the resource by ID, authorize, then apply changes from the request to the fetched object.

## R006

**Title.** Implement dedicated authorization handler

**Description.** A dedicated authorization handler class must be implemented for the new resource. It must inherit from AuthorizationHandler and implement the HandleRequirementAsync method to evaluate permissions for each defined operation.

**Rationale.** The documentation states that developers implement IAuthorizationHandler classes for the resource being accessed (passage 6, 14). The handler must call context.Succeed if the user is authorized (passage 14).

**Acceptance criteria.**
- A class inheriting from AuthorizationHandler<NewResourceOperationRequirement, NewResource> is created.
- The HandleRequirementAsync method handles all defined operations.
- The method calls context.Succeed(requirement) when authorization is granted.

**Implementation notes.** Follow the example in passage 14. Ensure the handler logic correctly evaluates user permissions based on the resource and operation.

## R007

**Title.** Define explicit operations for the new resource

**Description.** The developer must define the permitted operations (Create, Read, Update, Delete) for the new resource type using the established pattern. These operations should be defined as static requirements inheriting from OperationAuthorizationRequirement.

**Rationale.** The documentation states that developers should define different operations a user can perform on a resource using CRUD verbs (passage 14, 22). This ensures consistent naming and structure for authorization logic.

**Acceptance criteria.**
- A class inheriting from OperationAuthorizationRequirement is defined for the new resource.
- Static instances for Create, Read, Update, and Delete operations are defined.
- Operation names match the CRUD verbs.

**Implementation notes.** Follow the example in passage 14: define a class like 'NewResourceOperationRequirement' and a static class 'NewResourceOperations' with static readonly instances for Create, Read, Update, Delete.

## R008

**Title.** Return 404 Not Found on authorization failure

**Description.** If an authorization check fails, the server must return a 404 Not Found error to the client. This ensures that a failed check is indistinguishable from a missing resource, preventing enumeration attacks where an attacker could determine which resources exist.

**Rationale.** The documentation states: 'If authorization fails, return a 404 Not Found error to the client. This avoids disclosing whether the resource exists to a user who is not permitted to access it, preventing enumeration. Do not use 401 Unauthorized' (passage 11).

**Acceptance criteria.**
- Authorization failures result in a 404 HTTP status code.
- Authorization failures do not result in a 401 HTTP status code.
- The response body does not disclose whether the resource exists.

**Implementation notes.** Use the AuthorizeOrThrowAsync extension method which throws a NotFoundException, resulting in a 404 response (passage 3).

## R009

**Title.** Separation of Authorization and Validation

**Description.** Authorization logic must be strictly separated from business logic validation.

**Rationale.** The documentation states that authorization determines if a user is permitted to carry out an action, whereas validation determines if the action is valid according to business logic, and instructs to put validation logic in the command, not in the authorization handler (passage 3, passage 24).

**Acceptance criteria.**
- Authorization handlers do not contain business rule validation.
- Validation logic is implemented within the command/request processing layer.

**Implementation notes.** (none)

## R010

**Title.** Authorize Read operations before returning data

**Description.** Controllers must perform an authorization check for the Read operation on the new resource before returning the resource data to the client. The check must use the object retrieved from the database.

**Rationale.** The documentation shows the pattern for Read operations: read the object from the database, call AuthorizeOrThrowAsync, and then return the response model (passage 17).

**Acceptance criteria.**
- Authorization check occurs after fetching from the database but before returning the response.
- The check uses the database-retrieved object as the resource parameter.
- The check uses the Read operation requirement.

**Implementation notes.** Use the pattern from passage 17: var resource = _repository.GetByIdAsync(id); await _authorizationService.AuthorizeOrThrowAsync(User, resource, Operations.Read); return new ResponseModel(resource);

## R011

**Title.** Keep validation logic separate from authorization handlers

**Description.** Authorization handlers must only determine whether the user is permitted to carry out the action. Validation logic (determining whether the action itself is valid according to business rules) must be placed in the command or query class, not in the authorization handler.

**Rationale.** The documentation states: 'Authorization determines whether the user is permitted to carry out the action, not whether the action itself is valid. Put validation logic in your command, not in the authorization handler' (passage 12). This separation of concerns ensures clear and maintainable code.

**Acceptance criteria.**
- Authorization handlers do not contain business logic validation.
- Validation logic is implemented in the command or query class.
- The handler only checks user permissions against the resource.

**Implementation notes.** Ensure the HandleRequirementAsync method only checks permissions, not business rules.

## R012

**Title.** Keep validation logic separate from authorization handlers

**Description.** Authorization handlers must only determine whether the user is permitted to carry out the action. Validation logic (determining whether the action itself is valid according to business rules) must be placed in the command or query class, not in the authorization handler.

**Rationale.** The documentation states: 'Authorization determines whether the user is permitted to carry out the action, not whether the action itself is valid. Put validation logic in your command, not in the authorization handler' (passage 12).

**Acceptance criteria.**
- The authorization handler does not contain business logic validation.
- Validation logic is present in the command or query class.

**Implementation notes.** Ensure the handler only checks permissions, not data validity.

## R013

**Title.** Explicit Operation Definition

**Description.** All permitted operations on the new resource must be explicitly defined, using CRUD verbs (create, read, update, delete) or domain-specific operations.

**Rationale.** The documentation suggests defining basic operations using CRUD verbs (passage 22) and provides an example of defining operations via requirement classes (passage 14).

**Acceptance criteria.**
- A set of operation requirements is defined for the resource.
- Operation names follow the CRUD pattern or domain requirements.

**Implementation notes.** (none)

## R014

**Title.** Authorization Failure Error Masking

**Description.** When an authorization check fails, the server must return a 404 Not Found error instead of a 401 Unauthorized error.

**Rationale.** The documentation states that if authorization fails, a 404 Not Found error should be returned to avoid disclosing resource existence and prevent enumeration, and specifically instructs not to use 401 Unauthorized (passage 23).

**Acceptance criteria.**
- A failed authorization check results in a 404 Not Found response.
- The response does not distinguish between a missing resource and an unauthorized resource.

**Implementation notes.** Use the provided extension method AuthorizeOrThrowAsync which encapsulates throwing a NotFoundException (passage 15).

## R015

**Title.** Explicit definition of resource operations

**Description.** All permitted operations on a new resource type must be defined explicitly.

**Rationale.** The documentation demonstrates defining operations by creating classes that inherit from OperationAuthorizationRequirement (passage 1).

**Acceptance criteria.**
- Each operation (e.g., Create, Read, Update, Delete) is explicitly defined as a requirement.

**Implementation notes.** (none)

## R016

**Title.** Resource-based authorization implementation

**Description.** The system must implement authorization using ASP.NET Core resource-based authorization, where decisions are based on the resource being accessed, the user, and the operations they wish to take.

**Rationale.** The documentation states that the chosen option is ASP.NET Core resource-based authorization, which makes decisions based on the resource, the user, and the operations (passage 23).

**Acceptance criteria.**
- Authorization logic is implemented using IAuthorizationHandler classes for the resource.
- The AuthorizationService is used to perform checks.

**Implementation notes.** Implement one or more IAuthorizationHandler classes for the resource being accessed (passage 23).

## R017

**Title.** Authorization Failure Information Disclosure Prevention

**Description.** If an authorization check fails, the system must return a 404 Not Found error instead of a 401 Unauthorized error.

**Rationale.** Returning a 404 error avoids disclosing whether the resource exists to a user who is not permitted to access it, preventing enumeration (passage 11).

**Acceptance criteria.**
- A failed authorization check results in a 404 Not Found response.
- The response is not a 401 Unauthorized.

**Implementation notes.** Use the AuthorizeOrThrowAsync extension method which encapsulates throwing a NotFoundException (passage 3).

## R018

**Title.** Authorization Failure Obfuscation

**Description.** If an authorization check fails, the server must return a 404 Not Found error instead of a 401 Unauthorized error.

**Rationale.** The documentation states that if authorization fails, a 404 Not Found error should be returned to avoid disclosing resource existence and prevent enumeration, and specifically instructs not to use 401 Unauthorized (passage 23).

**Acceptance criteria.**
- A failed authorization check results in a 404 Not Found response.
- The response does not distinguish between a missing resource and an unauthorized resource.

**Implementation notes.** Use the provided AuthorizeOrThrowAsync extension method which encapsulates throwing a NotFoundException (passage 15).

## R019

**Title.** Authorize Delete operations before removal

**Description.** Controllers must perform an authorization check for the Delete operation on the new resource before deleting it from the database. The check must use the object retrieved from the database.

**Rationale.** The documentation shows the pattern for Delete operations: read the object from the database, call AuthorizeOrThrowAsync, and then call the repository Delete method (passage 19).

**Acceptance criteria.**
- Authorization check occurs before the repository Delete call.
- The check uses the database-retrieved object as the resource parameter.
- The check uses the Delete operation requirement.

**Implementation notes.** Use the pattern from passage 19: var resource = _repository.GetByIdAsync(id); await _authorizationService.AuthorizeOrThrowAsync(User, resource, Operations.Delete); await _repository.DeleteAsync(resource);

## R020

**Title.** Secure update authorization

**Description.** Authorization checks for update operations must be performed against the unedited object retrieved from the database, not the request object provided by the user.

**Rationale.** The documentation warns not to use the request object as the authorization input because it is provided by the user and is not a trusted source (passage 6). It specifies reading the unedited object from the database before the check (passage 6).

**Acceptance criteria.**
- The authorization check for an update uses the existing database entity.
- The request model is only used to update the entity after authorization succeeds.

**Implementation notes.** Read the unedited object from the database, then pass it to AuthorizationService (passage 6).

## R021

**Title.** Authorization Failure Error Masking

**Description.** If an authorization check fails, the system must return a 404 Not Found error instead of an Unauthorized error to prevent resource enumeration.

**Rationale.** The documentation states that if authorization fails, a 404 Not Found error should be returned to avoid disclosing whether the resource exists, preventing enumeration, and specifically instructs not to use 401 Unauthorized (passage 23).

**Acceptance criteria.**
- A failed authorization check results in a 404 Not Found response.
- The response does not distinguish between a missing resource and an unauthorized resource.

**Implementation notes.** Use the provided AuthorizeOrThrowAsync extension method which throws a NotFoundException.

## R022

**Title.** Perform authorization checks in controllers before mutation or return

**Description.** Controllers must call the authorization service before executing any logic that mutates the resource or returns its data to the client.

**Rationale.** The user story acceptance criteria states that controllers check authorization before mutating or returning the resource. The documentation confirms that authorization logic decides whether a user is permitted to carry out an action (passage 3).

**Acceptance criteria.**
- Authorization check is called before any database write operation in Update/Delete endpoints.
- Authorization check is called before returning resource data in Read endpoints.
- No resource data is returned if the authorization check fails.

**Implementation notes.** Ensure the authorization check is the first step in the controller action after validation.

## R023

**Title.** Define explicit operations for the new resource type

**Description.** The developer must define a specific `OperationAuthorizationRequirement` class for the new resource type and a static class containing static readonly instances for each permitted operation (e.g., Create, Read, Update, Delete).

**Rationale.** The documentation states that developers must identify the resource and define the different operations a user can perform on it, using a specific pattern of `OperationAuthorizationRequirement` and static operation definitions (passage 1).

**Acceptance criteria.**
- A class inheriting from `OperationAuthorizationRequirement` exists for the new resource.
- A static class exists containing static readonly instances for Create, Read, Update, and Delete operations.
- Each operation instance has a `Name` property set to the operation name.

**Implementation notes.** Follow the pattern shown in passage 1: `public class [Resource]OperationRequirement : OperationAuthorizationRequirement { }` and `public static class [Resource]Operations { public static readonly [Resource]OperationRequirement Create = new() { Name = nameof(Create) }; ... }`.

## R024

**Title.** Implement dedicated authorization handler for the new resource

**Description.** A dedicated authorization handler class must be created that inherits from AuthorizationHandler<[Resource]OperationRequirement, [Resource]>. This handler must implement the HandleRequirementAsync method to evaluate permissions for each defined operation and call context.Succeed if authorized.

**Rationale.** The documentation states that developers implement IAuthorizationHandler classes for the resource being accessed (passage 6) and provides the specific implementation pattern for defining the handler and handling requirements (passage 14).

**Acceptance criteria.**
- A class inheriting from AuthorizationHandler<[Resource]OperationRequirement, [Resource]> exists.
- The HandleRequirementAsync method is implemented.
- The method handles all defined operations (Create, Read, Update, Delete).
- context.Succeed(requirement) is called when the user is authorized.

**Implementation notes.** Follow the code structure in passage 14. Ensure the handler logic correctly evaluates user permissions for each operation.

## R025

**Title.** Explicit Operation Definition

**Description.** All permitted operations on the new resource must be explicitly defined, using CRUD verbs (create, read, update, delete) or other domain-specific operations.

**Rationale.** The documentation suggests defining basic operations using CRUD verbs and allows for additional domain-specific operations (passage 21).

**Acceptance criteria.**
- Operations are defined as requirement classes (e.g., OperationAuthorizationRequirement).
- Operation names follow the CRUD pattern or domain requirements.

**Implementation notes.** (none)

## R026

**Title.** Implement and register a dedicated authorization handler

**Description.** A dedicated authorization handler class must be implemented for the new resource. It must inherit from AuthorizationHandler and implement HandleRequirementAsync to decide authorization for each operation. The handler must be registered in the service extensions.

**Rationale.** The documentation states that developers implement IAuthorizationHandler classes for the resource being accessed and register them in service extensions (passage 6, 14). This centralizes authorization logic and separates it from other concerns (passage 5).

**Acceptance criteria.**
- A class inheriting from AuthorizationHandler<NewResourceOperationRequirement, NewResource> is created.
- The HandleRequirementAsync method is implemented to handle all defined operations.
- The handler is registered in the DI container (e.g., services.AddScoped<IAuthorizationHandler, NewResourceAuthorizationHandler>()).

**Implementation notes.** Follow the example in passage 14. Ensure the handler logic checks user permissions against the resource. Do not include validation logic in the handler (passage 24).

## R027

**Title.** Authorize Create operations before persistence

**Description.** Before creating a new resource, the controller or service must instantiate the object and pass it to the AuthorizationService with the Create operation. The resource should only be persisted if authorization succeeds.

**Rationale.** The documentation states that for Create operations, the object is instantiated and passed to AuthorizationService before saving (passage 16). This ensures users can only create resources they are permitted to.

**Acceptance criteria.**
- The Create endpoint calls _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Create) before saving.
- The resource is not saved to the database if authorization fails.

**Implementation notes.** Use the pattern from passage 16: instantiate the object, authorize, then save.

## R028

**Title.** Authorization failure error handling

**Description.** When an authorization check fails, the system must return a 404 Not Found error instead of an Unauthorized error to prevent resource enumeration.

**Rationale.** The documentation states that if authorization fails, a 404 Not Found error should be returned to avoid disclosing whether the resource exists (passage 11). It explicitly states not to use 401 Unauthorized (passage 11).

**Acceptance criteria.**
- A failed authorization check results in a 404 Not Found response.
- The response is indistinguishable from a request for a non-existent resource.

**Implementation notes.** Use the AuthorizeOrThrowAsync extension method which encapsulates throwing a NotFoundException (passage 3).

## R029

**Title.** Secure Update Authorization

**Description.** Authorization checks for update operations must be performed against the existing, unedited object retrieved from the database, rather than the incoming request object.

**Rationale.** The documentation warns not to use the request object as the authorization input because it is provided by the user and is not a trusted source (passage 18).

**Acceptance criteria.**
- The unedited object is read from the database before the authorization check.
- The authorization check is performed on the database entity, not the request model.

**Implementation notes.** Read the object from the database, then pass it to AuthorizationService (passage 18).

## R030

**Title.** Implement dedicated authorization handler for the new resource

**Description.** A dedicated authorization handler class must be implemented for the new resource type. This handler must inherit from AuthorizationHandler and implement the HandleRequirementAsync method to evaluate permissions for each defined operation.

**Rationale.** The documentation states that developers implement IAuthorizationHandler classes for the resource being accessed (passage 6). It provides a specific code example for implementing the handler and the HandleRequirementAsync method (passage 14).

**Acceptance criteria.**
- A handler class exists for the new resource.
- The handler inherits from the appropriate AuthorizationHandler base class.
- The HandleRequirementAsync method is implemented to handle all defined operations.
- The handler calls context.Succeed(requirement) when authorization is granted.

**Implementation notes.** Follow the pattern in passage 14. The handler should switch on the requirement and call private methods for the actual logic checks, then call context.Succeed if authorized.

## R031

**Title.** Ensure handler logic is efficient for bulk operations

**Description.** If the new resource supports bulk read operations, the authorization logic must be designed to avoid excessive database calls within the authorization handler, or use scoped database queries that inherently filter by user permission.

**Rationale.** The documentation states that developers need to be mindful of database calls within authorization handlers as they may be called in a loop, and suggests that sometimes the database query itself is scoped to the user (passage 2, passage 4).

**Acceptance criteria.**
- If bulk reads are implemented, the authorization logic does not result in N+1 database queries per item.
- Alternatively, the database query for bulk reads is scoped to the user's permissions, and a comment notes that no additional authorization check is needed.
- Performance tests confirm that bulk operations do not degrade significantly due to authorization overhead.

**Implementation notes.** Consider using `ReadManyByUserId` style queries if the resource is user-scoped, or optimize the handler to batch checks if organization-scoped.

## R032

**Title.** Explicit operation definition

**Description.** All permitted operations on the resource must be defined explicitly, using CRUD verbs or domain-specific operations.

**Rationale.** The documentation suggests defining basic operations using CRUD verbs: create, read, update, delete, or additional domain operations (passage 10).

**Acceptance criteria.**
- Operations are defined as specific requirement types for the resource.

**Implementation notes.** (none)

## R033

**Title.** Register authorization handler with framework

**Description.** The new authorization handler must be registered with the ASP.NET Core dependency injection container so that the AuthorizationService can locate and invoke it.

**Rationale.** The documentation states that handlers must be registered in a service extensions class using services.AddScoped<IAuthorizationHandler, HandlerClass>() (passage 14).

**Acceptance criteria.**
- The handler is registered in the appropriate service extension class.
- The registration uses the AddScoped lifetime.

**Implementation notes.** Add the registration line to the relevant ServiceCollection configuration, as shown in passage 14.

## R034

**Title.** Authorize Create operations before persistence

**Description.** Controllers must check authorization for Create operations by passing the instantiated resource object to the AuthorizationService before saving it to the database.

**Rationale.** The documentation states that for Create operations, the object should be instantiated and passed to AuthorizationService before the repository Create call (passage 16).

**Acceptance criteria.**
- Authorization check is performed before the repository Create method is called.
- The resource object passed to the check is the one intended for persistence.

**Implementation notes.** Use _authorizationService.AuthorizeOrThrowAsync(User, resource, Operation.Create).

## R035

**Title.** Authorization for bulk read operations

**Description.** When performing bulk read operations where a resource represents a scope (e.g., an organization), a separate authorization handler must be defined for that specific resource and operation combination.

**Rationale.** The documentation states that for bulk reads where a resource like an organization is returned, a separate handler is required for that combination of resource and operation (passage 4).

**Acceptance criteria.**
- Bulk read operations involving a scope resource use a dedicated handler for that resource/operation pair.

**Implementation notes.** (none)

## R036

**Title.** Define explicit operations for the new resource type

**Description.** The developer must define the permitted operations (Create, Read, Update, Delete) for the new resource type using the established pattern. These operations should be defined as static requirements inheriting from OperationAuthorizationRequirement.

**Rationale.** The documentation states that developers should identify the resource and define the different operations a user can perform on it, using CRUD verbs as the basic operations (passage 2, passage 10).

**Acceptance criteria.**
- A class inheriting from OperationAuthorizationRequirement is defined for the new resource.
- Static instances for Create, Read, Update, and Delete operations are defined.
- Operation names match the CRUD verbs.

**Implementation notes.** Follow the pattern shown in passage 2: define a requirement class and a static class with operation instances.

## R037

**Title.** Define explicit CRUD operations for the new resource

**Description.** The developer must define the permitted operations on the new resource type using the standard CRUD verbs (Create, Read, Update, Delete). These operations must be defined as static instances of an OperationAuthorizationRequirement class specific to the resource.

**Rationale.** The documentation states that basic operations should be defined using CRUD verbs (passage 21). It also shows the pattern of defining static operation requirements for a resource like Cipher (passage 14).

**Acceptance criteria.**
- A class inheriting from OperationAuthorizationRequirement exists for the new resource.
- Static readonly instances for Create, Read, Update, and Delete are defined.
- The operation names match the standard CRUD verbs.

**Implementation notes.** Follow the pattern shown in passage 14: create a class like [Resource]OperationRequirement and a static class [Resource]Operations with the four CRUD instances.

## R038

**Title.** Authorize updates against the stored resource object

**Description.** When performing Update or Delete operations, the authorization check must be performed against the resource object retrieved from the database (the stored object), not the data provided in the incoming HTTP request.

**Rationale.** The user story acceptance criteria explicitly states that updates are authorized against the stored object, not the incoming request. This prevents authorization bypass by manipulating resource identifiers in the request body.

**Acceptance criteria.**
- The controller or service fetches the resource from the database before calling the authorization service.
- The `AuthorizeAsync` or `AuthorizeOrThrowAsync` call passes the fetched database entity as the resource parameter.
- The incoming request body is not used as the resource parameter for authorization checks on Update/Delete.

**Implementation notes.** Ensure the resource ID from the route or request is used to fetch the entity, and that entity is passed to the authorization service.

## R039

**Title.** Authorize Delete operations before removal

**Description.** Before deleting a resource, the controller or service must read the object from the database and pass it to the AuthorizationService with the Delete operation. The resource should only be deleted if authorization succeeds.

**Rationale.** The documentation states that for Delete operations, the object is read from the database and passed to AuthorizationService (passage 19). This prevents unauthorized deletion of resources.

**Acceptance criteria.**
- The Delete endpoint calls _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Delete) before deleting.
- The resource is not deleted if authorization fails.

**Implementation notes.** Use the pattern from passage 19: read from DB, authorize, then delete.

## R040

**Title.** Authorization check before resource mutation or return

**Description.** Authorization checks must be performed before a resource is updated, deleted, or returned to the user.

**Rationale.** The documentation provides patterns for checking authorization before creating, reading, updating, or deleting resources (passages 4, 5, 6, 7).

**Acceptance criteria.**
- The AuthorizeOrThrowAsync or AuthorizeAsync method is called before any data mutation.
- The AuthorizeOrThrowAsync or AuthorizeAsync method is called before returning a resource in a response.

**Implementation notes.** For updates, read the unedited object from the database first, then pass it to the authorization service (passage 6).

## R041

**Title.** Keep validation logic separate from authorization handlers

**Description.** Authorization handlers must only determine if the user is permitted to perform the action. Business logic validation (e.g., checking if a resource is in a valid state for the operation) must be placed in the command or service layer, not in the authorization handler.

**Rationale.** The documentation states that authorization determines permission, not validity, and validation logic should be in the command, not the handler (passage 24).

**Acceptance criteria.**
- The authorization handler does not contain logic that checks business rules unrelated to user permissions.
- Validation logic is present in the command or service layer.

**Implementation notes.** Review the handler code to ensure it only checks user identity and permissions against the resource.

## R042

**Title.** Define explicit CRUD operations for the new resource

**Description.** The developer must define explicit operation requirements for the new resource type using standard CRUD verbs (Create, Read, Update, Delete). These operations must be defined as static instances of an OperationAuthorizationRequirement subclass, similar to the CipherOperations pattern.

**Rationale.** The documentation states that developers should define basic operations using CRUD verbs and may add additional operations if required by the domain (passage 21). It also shows the pattern of defining static operation requirements for a resource like Cipher (passage 14).

**Acceptance criteria.**
- A class inheriting from OperationAuthorizationRequirement is defined for the new resource.
- Static readonly instances for Create, Read, Update, and Delete operations are defined.
- The operation names match the standard CRUD verbs.

**Implementation notes.** Follow the pattern shown in passage 14: create a class like 'NewResourceOperationRequirement' and a static class 'NewResourceOperations' with static readonly instances for each CRUD operation.

## R043

**Title.** Resource-Based Authorization Implementation

**Description.** The system must implement authorization using ASP.NET Core resource-based authorization, where decisions are based on the resource being accessed, the user, and the operations performed.

**Rationale.** The documentation states that the chosen option is ASP.NET Core resource-based authorization (passage 9) and that it makes decisions based on the resource, the user, and the operations (passage 6).

**Acceptance criteria.**
- Authorization logic is implemented using IAuthorizationHandler classes.
- Authorization checks are performed using IAuthorizationService.

**Implementation notes.** Handlers should inherit from AuthorizationHandler class (passage 14).

## R044

**Title.** Implement and register a dedicated authorization handler

**Description.** A dedicated authorization handler must be implemented for the new resource type. It must inherit from AuthorizationHandler and implement the HandleRequirementAsync method to decide each operation. The handler must be registered with the framework in a service extensions class.

**Rationale.** The documentation states that developers must define an authorization handler for the operation and resource, implement HandleRequirementAsync, and register the handler in a service extensions class (passage 2).

**Acceptance criteria.**
- A class inheriting from AuthorizationHandler is created for the new resource.
- The HandleRequirementAsync method is implemented to handle all defined operations.
- The handler is registered using services.AddScoped<IAuthorizationHandler, ...>.

**Implementation notes.** Follow the pattern shown in passage 2. Ensure the handler calls context.Succeed(requirement) when the user is authorized.

## R045

**Title.** Authorize Delete operations before removal

**Description.** Controllers must check authorization for Delete operations by reading the object from the database and passing it to the AuthorizationService before deleting it.

**Rationale.** The documentation states that for Delete operations, the object should be read from the database and passed to AuthorizationService before the delete call (passage 19).

**Acceptance criteria.**
- Authorization check is performed before the repository Delete method is called.
- The resource is not deleted if authorization fails.

**Implementation notes.** Use _authorizationService.AuthorizeOrThrowAsync(User, resource, Operation.Delete).

## R046

**Title.** Authorize Delete operations before removal

**Description.** Controllers must perform an authorization check for the Delete operation before removing the resource. The check must use the object retrieved from the database as the resource input.

**Rationale.** The documentation states that for Delete operations, the object should be read from the database and passed to the AuthorizationService before the repository Delete call (passage 19).

**Acceptance criteria.**
- The resource is retrieved from the database.
- AuthorizationService.AuthorizeOrThrowAsync is called with the retrieved resource.
- The Delete operation is specified in the check.
- The database Delete call occurs only after the authorization check passes.

**Implementation notes.** Follow the pattern in passage 19: retrieve by ID, call AuthorizeOrThrowAsync, then call repository.Delete.

## R047

**Title.** Register authorization handler in service extensions

**Description.** The new authorization handler must be registered in the service extensions class using `services.AddScoped<IAuthorizationHandler, [Resource]AuthorizationHandler>()`.

**Rationale.** The documentation states that the handler must be registered in a service extensions class using `services.AddScoped<IAuthorizationHandler, ...>` (passage 1).

**Acceptance criteria.**
- The handler is registered in the DI container.
- The registration uses the `Scoped` lifetime.

**Implementation notes.** Ensure the registration is in the correct service extension class for the module.

## R048

**Title.** Implement and register a dedicated authorization handler

**Description.** A dedicated authorization handler must be implemented for the new resource type. It must inherit from AuthorizationHandler and implement the HandleRequirementAsync method to decide authorization for each operation. The handler must be registered with the dependency injection container.

**Rationale.** The documentation states that developers must define an authorization handler for the operation and resource, inheriting from AuthorizationHandler, and register it in a service extensions class (passage 2). This centralizes authorization logic and separates it from other concerns (passage 22).

**Acceptance criteria.**
- A class inheriting from AuthorizationHandler<Requirement, Resource> is implemented.
- The HandleRequirementAsync method handles all defined operations.
- The handler is registered using services.AddScoped<IAuthorizationHandler, HandlerClass>().

**Implementation notes.** Follow the pattern in passage 2. Ensure the handler is registered in the appropriate service extensions class.

## R049

**Title.** Authorize Delete operations before removal

**Description.** Controllers or command handlers must invoke the authorization service for the Delete operation on the new resource before deleting it from the database.

**Rationale.** The documentation states that for Delete operations, the object should be read from the database and passed to AuthorizationService before the repository Delete method is called (passage 19).

**Acceptance criteria.**
- Authorization check for Delete is performed after fetching the resource from the database.
- The check is performed before the repository Delete call.

**Implementation notes.** Use _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Delete) before calling the repository delete method (passage 19).

## R050

**Title.** Authorize Read operations before returning data

**Description.** Controllers must perform an authorization check for the Read operation before returning the resource data. The check must use the object retrieved from the database as the resource input.

**Rationale.** The documentation states that for Read operations, the object should be read from the database and then passed to the AuthorizationService before returning the response model (passage 17).

**Acceptance criteria.**
- The resource is retrieved from the database.
- AuthorizationService.AuthorizeOrThrowAsync is called with the retrieved resource.
- The Read operation is specified in the check.
- The response is returned only after the authorization check passes.

**Implementation notes.** Follow the pattern in passage 17: retrieve by ID, call AuthorizeOrThrowAsync, then return the model.

## R051

**Title.** Secure Update Authorization

**Description.** Authorization checks for update operations must be performed against the existing, unedited object retrieved from the database, rather than the incoming request object.

**Rationale.** The documentation warns not to use the request object as the authorization input because it is provided by the user and is not a trusted source (passage 18).

**Acceptance criteria.**
- The unedited object is read from the repository before the authorization check.
- The authorization check is performed on the retrieved object.

**Implementation notes.** Read the object from the database, then pass it to AuthorizationService (passage 18).

## R052

**Title.** Secure Authorization Enforcement for Resource Mutations

**Description.** Authorization checks must be performed before any resource mutation (Create, Update, Delete) or retrieval (Read) occurs.

**Rationale.** The documentation provides specific patterns for performing authorization checks for Create (passage 4), Read (passage 5), Update (passage 6), and Delete (passage 7) operations.

**Acceptance criteria.**
- Authorization is checked before a new resource is created.
- Authorization is checked before a resource is returned to the user.
- Authorization is checked before a resource is updated.
- Authorization is checked before a resource is deleted.

**Implementation notes.** Use the AuthorizeOrThrowAsync extension method (passage 3).

## R053

**Title.** Authorization against trusted resource state

**Description.** When performing update operations, authorization must be checked against the existing, unedited object retrieved from the database, not the request object provided by the user.

**Rationale.** The documentation warns not to use the request object as the authorization input because it is provided by the user and is not a trusted source (passage 6).

**Acceptance criteria.**
- The object passed to the authorization service during an update is the one retrieved from the repository, not the request model.

**Implementation notes.** Read the unedited object from the database, then pass it to AuthorizationService (passage 6).

## R054

**Title.** Return 404 Not Found for failed authorization checks

**Description.** If an authorization check fails, the server must return a 404 Not Found error to the client. It must not return a 401 Unauthorized error.

**Rationale.** The documentation states that if authorization fails, a 404 Not Found error should be returned to avoid disclosing whether the resource exists to a user who is not permitted to access it, preventing enumeration (passage 23).

**Acceptance criteria.**
- When authorization fails for a Read, Update, or Delete operation, the API returns HTTP 404.
- The API does not return HTTP 401 for authorization failures on existing resources.

**Implementation notes.** Use the AuthorizeOrThrowAsync extension method which throws a NotFoundException (passage 15, 23).

## R055

**Title.** Authorize against stored object for updates

**Description.** For Update and Delete operations, the authorization check must be performed against the resource object retrieved from the database (the stored object), not the data provided in the incoming HTTP request.

**Rationale.** The user story acceptance criteria explicitly states that updates are authorized against the stored object, not the incoming request. This prevents authorization bypass by manipulating resource identifiers in the request body.

**Acceptance criteria.**
- The controller or service fetches the resource from the database before calling the authorization service.
- The `AuthorizeOrThrowAsync` or equivalent call passes the database entity, not the request model.
- The authorization handler logic relies on the properties of the database entity.

**Implementation notes.** Ensure the resource is loaded from the repository before the authorization check. If the resource does not exist, the check should fail or return a 404.

## R056

**Title.** Perform authorization checks before mutating or returning resources

**Description.** Controllers or command/query classes must perform authorization checks before creating, reading, updating, or deleting the new resource. For Create, the new object is passed to the authorization service. For Read, Update, and Delete, the object is read from the database first, then passed to the authorization service.

**Rationale.** The documentation states that authorization checks should be performed before mutating or returning the resource, with specific patterns for each CRUD operation (passage 3, passage 4, passage 5, passage 6, passage 7). This ensures that users can only access resources they are permitted to.

**Acceptance criteria.**
- Authorization check is performed before Create operation using the new object.
- Authorization check is performed before Read operation using the stored object.
- Authorization check is performed before Update operation using the stored object.
- Authorization check is performed before Delete operation using the stored object.

**Implementation notes.** Use the AuthorizeOrThrowAsync extension method as shown in passages 4-7. Ensure the correct object (new vs. stored) is passed for each operation.

## R057

**Title.** Implementation of resource-based authorization logic

**Description.** The system must use ASP.NET Core resource-based authorization for server-side authorization logic. This involves identifying the resource, defining operations, and implementing an AuthorizationHandler that inherits from the AuthorizationHandler class.

**Rationale.** The documentation states that the system uses ASP.NET Core resource-based authorization for server-side authorization logic (passage 3) and that developers implement IAuthorizationHandler classes for the resource being accessed (passage 2).

**Acceptance criteria.**
- A dedicated AuthorizationHandler is implemented for the new resource type.
- The handler inherits from the AuthorizationHandler class.
- The handler implements the HandleRequirementAsync method to call context.Succeed if authorized.

**Implementation notes.** The handler should be registered in a service extensions class using services.AddScoped<IAuthorizationHandler, [HandlerName]>().

## R058

**Title.** Secure Update Authorization

**Description.** Authorization checks for update operations must be performed against the unedited object retrieved from the database, rather than the incoming request object.

**Rationale.** The documentation specifies that for updates, the unedited object from the database should be read and passed to the authorization service (passage 18), and explicitly warns not to use the request object as the authorization input because it is not a trusted source (passage 18).

**Acceptance criteria.**
- The system retrieves the existing resource from the database before performing the authorization check for an update.
- The authorization check uses the database entity, not the user-provided request model.

**Implementation notes.** Read the object from the repository first, then call the authorization service (passage 18).

## R059

**Title.** Register authorization handler in dependency injection

**Description.** The new authorization handler must be registered in the service extensions class using `services.AddScoped<IAuthorizationHandler, [Resource]AuthorizationHandler>()`.

**Rationale.** The documentation states that the handler must be registered in a service extensions class to be discovered by the `IAuthorizationService` (passage 1).

**Acceptance criteria.**
- The handler is registered in the DI container.
- The registration uses the `IAuthorizationHandler` interface and the concrete handler class.

**Implementation notes.** Ensure the registration is in the correct service extensions class for the module.

## R060

**Title.** Implementation of resource-based authorization

**Description.** The system must use ASP.NET Core resource-based authorization for server-side authorization logic.

**Rationale.** The documentation states that the system uses ASP.NET Core resource-based authorization for server-side authorization logic (passage 3).

**Acceptance criteria.**
- Authorization decisions are based on the resource being accessed, the user, and the operations.
- The implementation uses IAuthorizationHandler classes for the resource being accessed.

**Implementation notes.** Authorization checks are handled by the default implementation of IAuthorizationService, which calls each authorization handler for the resource to find at least 1 that will authorize the action (passage 2).

## R061

**Title.** Controller checks authorization before mutation or return

**Description.** Controllers must call the authorization service (e.g., `AuthorizeOrThrowAsync`) before performing any mutating operations (Create, Update, Delete) or returning the resource data to the client.

**Rationale.** The user story acceptance criteria states that controllers check authorization before mutating or returning the resource. The documentation confirms that authorization checks are handled by the `IAuthorizationService` (passage 2).

**Acceptance criteria.**
- No controller action that modifies or returns a resource executes without a prior authorization check.
- The authorization check uses the specific operation defined for the action (e.g., `Update` for PUT/PATCH).
- If authorization fails, the action is aborted and an appropriate error is returned.

**Implementation notes.** Use `AuthorizeOrThrowAsync` to ensure the request is stopped immediately if authorization fails.

## R062

**Title.** Authorize Update operations against stored object

**Description.** Controllers must perform an authorization check for the Update operation using the unedited object retrieved from the database, not the incoming request object. The resource must only be updated after the authorization check passes.

**Rationale.** The documentation explicitly warns against using the request object as authorization input because it is untrusted. It states that the unedited object from the database must be used for the check, and updates should only occur after the check passes (passage 18).

**Acceptance criteria.**
- The resource is retrieved from the database before the check.
- AuthorizationService.AuthorizeOrThrowAsync is called with the retrieved (unedited) resource.
- The Update operation is specified in the check.
- The database Update call occurs only after the authorization check passes.
- The request object is not used as the resource input for the authorization check.

**Implementation notes.** Follow the pattern in passage 18. Ensure the code does not pass the request model to AuthorizeOrThrowAsync.

## R063

**Title.** Authorization error indistinguishability

**Description.** A failed authorization check must be indistinguishable from a request for a non-existent resource.

**Rationale.** This is a requirement from the user story to prevent information leakage regarding resource existence.

**Acceptance criteria.**
- The API returns the same error response (e.g., 404 Not Found) whether the resource is missing or the user is unauthorized.

**Implementation notes.** (none)

## R064

**Title.** Define explicit operations for the new resource type

**Description.** The developer must define the permitted operations (Create, Read, Update, Delete) for the new resource type using the established pattern. These operations should be defined as static requirements inheriting from OperationAuthorizationRequirement.

**Rationale.** The documentation states that developers should define different operations a user can perform on a resource using CRUD verbs (passage 14, 22). This ensures explicit and consistent permission definitions.

**Acceptance criteria.**
- A class inheriting from OperationAuthorizationRequirement is defined for the new resource.
- Static instances for Create, Read, Update, and Delete operations are defined.
- Operation names match the CRUD verbs.

**Implementation notes.** Follow the pattern shown in passage 14: define a requirement class and a static class with operation instances.

## R065

**Title.** Authorize updates against the stored object, not the request

**Description.** When performing an Update operation, the authorization check must be performed against the unedited object read from the database, not the incoming request object. The request object is user-provided and not a trusted source of authorization.

**Rationale.** The documentation explicitly warns: 'Do not use the request object as the authorization input. It has been provided by the user and is not a trusted source of authorization' (passage 6). This prevents authorization bypass attacks where a user manipulates the request to gain access.

**Acceptance criteria.**
- The Update operation reads the object from the database before authorization.
- The stored object is passed to the authorization service, not the request model.
- The object is only modified after the authorization check has passed.

**Implementation notes.** Follow the pattern in passage 6: read the cipher from the repository, authorize, then update.

## R066

**Title.** Authorize Update operations against the stored object

**Description.** Before updating a resource, the controller must read the unedited object from the database and pass it to the `AuthorizationService` along with the `Update` operation. The authorization check must use the stored object, not the incoming request object. The resource must only be updated if the authorization check succeeds.

**Rationale.** The documentation explicitly states that for Update operations, the unedited object from the database must be used for authorization, and warns against using the request object as it is not a trusted source (passage 6).

**Acceptance criteria.**
- The controller reads the existing resource from the database by ID.
- The controller calls `AuthorizeOrThrowAsync` with the retrieved (unedited) resource and `Update` operation.
- The request object is NOT used as the resource parameter for the authorization check.
- The repository `Update` method is only called after successful authorization.

**Implementation notes.** Use the pattern: `var resource = _repository.GetByIdAsync(id); await _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Update); resource.Name = request.Name; await _repository.UpdateAsync(resource);`

## R067

**Title.** Explicit Operation Definition

**Description.** All permitted operations on the new resource must be explicitly defined, using CRUD verbs (create, read, update, delete) or domain-specific operations.

**Rationale.** The documentation suggests defining basic operations using CRUD verbs and allows for additional domain-specific operations (passage 21).

**Acceptance criteria.**
- Operations are defined as requirement classes (e.g., OperationAuthorizationRequirement).
- Operation names follow the CRUD pattern or domain requirements.

**Implementation notes.** (none)

## R068

**Title.** Authorization failure error masking

**Description.** If an authorization check fails, the system must return a 404 Not Found error instead of a 401 Unauthorized error to prevent resource enumeration.

**Rationale.** The documentation states that if authorization fails, a 404 Not Found error should be returned to avoid disclosing whether the resource exists (passage 11).

**Acceptance criteria.**
- Failed authorization checks result in a 404 Not Found response.
- The system does not return a 401 Unauthorized response for failed resource authorization.

**Implementation notes.** Use the AuthorizeOrThrowAsync extension method which encapsulates throwing a NotFoundException (passage 3).

## R069

**Title.** Implement dedicated authorization handler for the resource

**Description.** A dedicated class inheriting from `AuthorizationHandler<[Resource]OperationRequirement, [Resource]>` must be implemented. It must override `HandleRequirementAsync` to evaluate the specific requirement and call `context.Succeed(requirement)` only if the user is authorized.

**Rationale.** The documentation states that developers must define an authorization handler for the operation and resource, inheriting from `AuthorizationHandler`, and implement `HandleRequirementAsync` to handle requirements and call `context.Succeed` if authorized (passage 1).

**Acceptance criteria.**
- A class exists inheriting from `AuthorizationHandler<[Resource]OperationRequirement, [Resource]>`.
- The `HandleRequirementAsync` method is implemented.
- The method uses a switch or if-else structure to handle specific operations.
- `context.Succeed(requirement)` is called only when the authorization check passes.

**Implementation notes.** The handler should contain private methods for specific checks (e.g., `CanCreate`) to keep logic encapsulated, as shown in passage 1.

## R070

**Title.** Uniform error handling for failed authorization and missing resources

**Description.** The system must ensure that a failed authorization check is indistinguishable from a request for a non-existent resource.

**Rationale.** This prevents information leakage regarding the existence of resources to unauthorized users.

**Acceptance criteria.**
- An unauthorized request returns the same error response/status as a request for a resource that does not exist.

**Implementation notes.** (none)

## R071

**Title.** Authorize Delete operations before removal

**Description.** Controllers must perform an authorization check for the Delete operation before removing the resource from the database. The check must use the object retrieved from the database as the resource input to the AuthorizationService.

**Rationale.** The documentation states that for Delete operations, the object should be read from the database and then passed to AuthorizationService before the repository Delete method is called (passage 19).

**Acceptance criteria.**
- The controller retrieves the resource from the database by ID.
- The controller calls _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Delete) before deleting.
- The resource is only deleted if the authorization check succeeds.

**Implementation notes.** Use the pattern from passage 19: 'var resource = _repository.GetByIdAsync(id); await _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Delete); await _repository.DeleteAsync(resource);'

## R072

**Title.** Return 404 Not Found for failed authorization checks

**Description.** If an authorization check fails, the server must return a 404 Not Found error to the client. A 401 Unauthorized error must not be used.

**Rationale.** The documentation states that returning 404 avoids disclosing whether the resource exists to a user who is not permitted to access it, preventing enumeration (passage 23).

**Acceptance criteria.**
- Failed authorization checks result in a 404 HTTP status code.
- Failed authorization checks do not result in a 401 HTTP status code.

**Implementation notes.** Use the AuthorizeOrThrowAsync extension method which throws a NotFoundException (passage 15, 23).

## R073

**Title.** Implementation of Resource-Based Authorization Pattern

**Description.** The system must implement authorization for the new resource type using ASP.NET Core resource-based authorization, where decisions are based on the resource, the user, and the requested operations.

**Rationale.** The documentation states that ASP.NET Core resource-based authorization makes decisions based on the resource being accessed, the user accessing the resource, and the operations they wish to take on the resource (passage 23).

**Acceptance criteria.**
- A dedicated AuthorizationHandler is implemented for the resource.
- The handler is registered in the service extensions.
- Operations are defined explicitly (e.g., Create, Read, Update, Delete).

**Implementation notes.** Inherit from AuthorizationHandler class and implement HandleRequirementAsync (passage 2).

## R074

**Title.** Return 404 Not Found on authorization failure

**Description.** If an authorization check fails, the server must return a 404 Not Found error to the client. This prevents disclosing whether the resource exists to a user who is not permitted to access it, thereby preventing enumeration attacks.

**Rationale.** The documentation states: 'If authorization fails, return a 404 Not Found error to the client. This avoids disclosing whether the resource exists to a user who is not permitted to access it, preventing enumeration. Do not use 401 Unauthorized' (passage 11).

**Acceptance criteria.**
- A failed authorization check results in a 404 HTTP response.
- A 401 Unauthorized response is not returned for authorization failures.

**Implementation notes.** Use the AuthorizeOrThrowAsync extension method which throws a NotFoundException, resulting in a 404 response (passage 3).

## R075

**Title.** Secure Update Authorization

**Description.** When performing an update, the authorization check must be performed against the existing, unedited object retrieved from the database, not the incoming request object.

**Rationale.** The documentation states that for updates, the unedited object from the database should be read and passed to the authorization service, and explicitly warns not to use the request object as the authorization input because it is not a trusted source (passage 18).

**Acceptance criteria.**
- The authorization check for an update operation uses the current database state of the resource.
- The incoming request model is not used as the input for the authorization decision.

**Implementation notes.** (none)

## R076

**Title.** Authorize Create operations before persistence

**Description.** Controllers must perform an authorization check for the Create operation before saving the new resource to the database. The check must use the instantiated object to be saved as the resource input.

**Rationale.** The documentation states that for Create operations, the object to be saved should be instantiated and passed to the AuthorizationService before the repository Create call (passage 16).

**Acceptance criteria.**
- AuthorizationService.AuthorizeOrThrowAsync is called with the new resource instance.
- The Create operation is specified in the check.
- The database Create call occurs only after the authorization check passes.

**Implementation notes.** Follow the pattern in passage 16: instantiate the resource, call AuthorizeOrThrowAsync, then call repository.Create.

## R077

**Title.** Resource-based authorization implementation

**Description.** The system must implement authorization decisions based on the resource being accessed, the user accessing the resource, and the operations they wish to take on the resource using ASP.NET Core resource-based authorization.

**Rationale.** The documentation states that resource-based authorization makes decisions based on the resource, the user, and the operations (passage 23).

**Acceptance criteria.**
- Authorization logic is implemented using IAuthorizationHandler classes for the resource.
- The AuthorizationService is used to perform checks.

**Implementation notes.** Implement one or more IAuthorizationHandler classes for the resource being accessed (passage 23).

## R078

**Title.** Secure Update Authorization

**Description.** When performing an update operation, authorization must be checked against the unedited object retrieved from the database, not the incoming request object.

**Rationale.** The documentation states that for updates, the unedited object should be read from the database and passed to the authorization service, and warns not to use the request object as the authorization input because it is provided by the user and is not a trusted source (passage 18).

**Acceptance criteria.**
- The authorization check is performed on the existing database entity.
- The request model/object is not used as the input for the authorization decision.

**Implementation notes.** Retrieve the entity from the repository first, then call AuthorizeAsync/AuthorizeOrThrowAsync.

## R079

**Title.** Resource-Based Authorization Implementation

**Description.** The server must implement authorization using ASP.NET Core resource-based authorization, where decisions are based on the resource being accessed, the user, and the operations performed.

**Rationale.** The documentation states that the server uses ASP.NET Core resource-based authorization for server-side authorization logic (passage 13) and that this method makes decisions based on the resource, the user, and the operations (passage 6).

**Acceptance criteria.**
- Authorization logic is implemented via IAuthorizationHandler classes.
- Authorization checks are performed using IAuthorizationService.
- The implementation is centralized and reusable for the resource type.

**Implementation notes.** Inherit from AuthorizationHandler<TRequirement, TResource> and implement HandleRequirementAsync.

## R080

**Title.** Ensure authorization handlers are performant

**Description.** Authorization handlers may be called in a loop for multiple resources of the same type. Therefore, handlers should be cheap to call. Avoid reading from the database each time a handler is called. Use user claims, caching services, or composite objects to minimize database access.

**Rationale.** The documentation states: 'Handlers may be called in a loop for multiple resources of the same type. Therefore, handlers should be cheap to call. In particular, avoid reading from the database each time a handler is called' (passage 16). This prevents performance degradation in bulk operations.

**Acceptance criteria.**
- The handler does not perform database reads on every invocation.
- The handler uses user claims, caching, or composite objects to obtain necessary data.
- Bulk operations do not cause excessive database load due to authorization checks.

**Implementation notes.** Consider using IApplicationCacheService or constructing a composite DTO as the resource if additional data is needed (passage 16).

## R081

**Title.** Resource-based Authorization Implementation

**Description.** The server must implement authorization using ASP.NET Core resource-based authorization, where decisions are based on the resource being accessed, the user, and the operations intended.

**Rationale.** The documentation states that the server uses ASP.NET Core resource-based authorization for server-side authorization logic (passage 13) and that this method makes decisions based on the resource, the user, and the operations (passage 6).

**Acceptance criteria.**
- Authorization logic is implemented using IAuthorizationHandler classes.
- Authorization checks are performed using IAuthorizationService.
- The implementation separates authorization logic from authorization enforcement.

**Implementation notes.** Handlers should inherit from AuthorizationHandler<TRequirement, TResource>.

## R082

**Title.** Optimize handler performance for bulk operations

**Description.** Authorization handlers must be optimized to avoid excessive database calls, especially when called in loops for bulk operations. Use JWT claims, caching services, or composite objects to minimize database access.

**Rationale.** The documentation states: 'Handlers may be called in a loop for multiple resources of the same type. Therefore, handlers should be cheap to call. In particular, avoid reading from the database each time a handler is called' (passage 28).

**Acceptance criteria.**
- The handler does not perform a database query for every invocation if avoidable.
- Caching or JWT claims are used for permission data where appropriate.

**Implementation notes.** Consider using IApplicationCacheService or constructing a composite DTO resource if the handler needs additional data (passage 28).

## R083

**Title.** Authorize Update operations against the stored object

**Description.** Controllers must perform an authorization check for the Update operation using the unedited object retrieved from the database, not the incoming request object. The update must only occur after the authorization check passes.

**Rationale.** The documentation explicitly warns: 'Do not use the request object as the authorization input. It has been provided by the user and is not a trusted source of authorization.' It shows reading the unedited object, authorizing, and then updating (passage 18).

**Acceptance criteria.**
- The authorization check uses the object fetched from the database, not the request model.
- The database update occurs only after the authorization check succeeds.
- The check uses the Update operation requirement.

**Implementation notes.** Use the pattern from passage 18. Fetch the existing resource, authorize against it, then apply changes from the request to the fetched object and save.

## R084

**Title.** Authorize against stored resource for mutations

**Description.** For Update and Delete operations, the authorization check must be performed against the resource object retrieved from the database (the stored object), not the data provided in the incoming HTTP request.

**Rationale.** The user story acceptance criteria explicitly state that updates are authorized against the stored object. The documentation implies resource-based authorization works on the resource entity (passage 2), which in a secure implementation must be the persisted state to prevent IDOR or privilege escalation via manipulated request bodies.

**Acceptance criteria.**
- Controller actions for Update/Delete fetch the resource from the repository first.
- The `IAuthorizationService.AuthorizeAsync` call passes the fetched resource instance, not the request model.
- The authorization check occurs before any modification to the database.

**Implementation notes.** Ensure the resource is loaded from the database using the ID from the route, and that the loaded resource is passed to the authorization service.

## R085

**Title.** Uniform Error Handling for Authorization Failures

**Description.** When an authorization check fails, the system must throw a NotFoundException (or equivalent) so that a failed check is indistinguishable from a missing resource.

**Rationale.** The documentation provides a pattern of using an extension method, AuthorizeOrThrowAsync, which throws a NotFoundError if the check fails (passage 15).

**Acceptance criteria.**
- A failed authorization check results in a NotFoundException.
- The client cannot distinguish between a resource that does not exist and a resource they are not authorized to access.

**Implementation notes.** Use the AuthorizeOrThrowAsync extension method (passage 15).

## R086

**Title.** Explicit Operation Definition

**Description.** All permitted operations for the new resource type must be explicitly defined, using CRUD verbs (create, read, update, delete) or domain-specific operations.

**Rationale.** The documentation states that developers should define different operations a user can perform on a resource (passage 14) and suggests using CRUD verbs (passage 22).

**Acceptance criteria.**
- Operations are defined as specific requirement classes.
- The operations include at least Create, Read, Update, and Delete if applicable to the domain.

**Implementation notes.** Use OperationAuthorizationRequirement for defining operations.

## R087

**Title.** Return 404 for unauthorized access to prevent enumeration

**Description.** If the authorization check fails for a specific resource (Read, Update, Delete), the API must return a 404 Not Found response, indistinguishable from a request for a non-existent resource.

**Rationale.** The user story acceptance criteria state that a failed check is indistinguishable from a missing resource. This is a standard security practice to prevent user enumeration and resource existence disclosure.

**Acceptance criteria.**
- When `IAuthorizationService.AuthorizeAsync` returns false for a specific resource ID, the API returns HTTP 404.
- The response body does not reveal whether the resource exists but is forbidden, or does not exist.
- Logging does not distinguish between 'Forbidden' and 'Not Found' in a way that is exposed to the client.

**Implementation notes.** Use `AuthorizeOrThrowAsync` or check the result and return `NotFound()` if authorization fails for specific resource lookups.

## R088

**Title.** Implement and register a dedicated authorization handler

**Description.** A dedicated authorization handler class must be created that inherits from `AuthorizationHandler<NewResourceOperationRequirement, NewResource>`. This handler must implement the `HandleRequirementAsync` method to evaluate permissions for each defined operation. The handler must be registered in the service extensions class using `services.AddScoped<IAuthorizationHandler, NewResourceAuthorizationHandler>()`.

**Rationale.** The documentation states that developers must define an authorization handler for the operation and resource, implement `HandleRequirementAsync`, and register the handler in a service extensions class (passage 2).

**Acceptance criteria.**
- A class inheriting from `AuthorizationHandler<NewResourceOperationRequirement, NewResource>` exists.
- The `HandleRequirementAsync` method is implemented and handles all defined operations.
- The handler is registered in the DI container as a scoped service.
- The handler calls `context.Succeed(requirement)` when the user is authorized.

**Implementation notes.** The handler should use a switch statement on the requirement to determine the specific check to perform, as shown in passage 2. Ensure the handler is registered in the appropriate service extension class.

## R089

**Title.** Return indistinguishable error for unauthorized or missing resources

**Description.** If an authorization check fails or the resource does not exist, the API must return the same HTTP status code and response body (e.g., 404 Not Found) to prevent information disclosure about the existence of the resource.

**Rationale.** The user story acceptance criteria states that a failed check is indistinguishable from a missing resource. This is a standard security practice to prevent enumeration attacks.

**Acceptance criteria.**
- A request for a non-existent resource ID returns 404.
- A request for an existing resource ID that the user is not authorized to access returns 404.
- The response body for both cases is identical.

**Implementation notes.** Use `AuthorizeOrThrowAsync` which typically throws a 404 exception on failure, or manually handle the exception to return 404.

## R090

**Title.** Separate authorization logic from validation logic

**Description.** Authorization handlers must only determine if the user is permitted to perform the action. Validation logic (business rules) must be placed in the command or controller, not in the authorization handler.

**Rationale.** The documentation states that authorization determines permission, not validity, and validation logic should be in the command, not the handler (passage 24).

**Acceptance criteria.**
- Authorization handlers do not contain business logic validation checks.
- Validation logic is present in the command or controller layer.

**Implementation notes.** Review handler code to ensure it only checks permissions/roles/relationships.

## R091

**Title.** Explicit operation definition

**Description.** All permitted operations on the new resource must be defined explicitly, using CRUD verbs (create, read, update, delete) or other domain-specific operations.

**Rationale.** The documentation suggests defining basic operations using CRUD verbs and adding additional operations if required by the domain (passage 10).

**Acceptance criteria.**
- Operations are defined as specific requirement types.
- Operations include at least Create, Read, Update, and Delete.

**Implementation notes.** Use OperationAuthorizationRequirement for defining operations (passage 2).

## R092

**Title.** Return 404 Not Found for failed authorization checks

**Description.** When an authorization check fails, the system must return a 404 Not Found error to the client. This ensures that the response is indistinguishable from a request for a non-existent resource, preventing enumeration attacks.

**Rationale.** The documentation states that if authorization fails, a 404 Not Found error should be returned to avoid disclosing whether the resource exists, and explicitly warns against using 401 Unauthorized (passage 11).

**Acceptance criteria.**
- Failed authorization checks result in a 404 HTTP status code.
- The error response does not indicate that the resource exists but access is denied.
- 401 Unauthorized is not returned for authorization failures on existing resources.

**Implementation notes.** Use the `AuthorizeOrThrowAsync` extension method which encapsulates the pattern of throwing a `NotFoundError` if the check fails (passage 3).

## R093

**Title.** Resource-based authorization implementation

**Description.** Authorization for the new resource must be implemented using ASP.NET Core resource-based authorization, where decisions are based on the resource, the user, and the operations.

**Rationale.** The documentation states that the system uses ASP.NET Core resource-based authorization for server-side authorization logic (passage 13) and that this method makes decisions based on the resource, the user, and the operations (passage 6).

**Acceptance criteria.**
- The implementation uses IAuthorizationHandler for the resource.
- The implementation uses IAuthorizationService to perform checks.

**Implementation notes.** Implement an AuthorizationHandler class for the resource and register it in a service extensions class using services.AddScoped<IAuthorizationHandler, ...>().

## R094

**Title.** Authorize Read operations before returning data

**Description.** Controllers must perform an authorization check for the Read operation before returning the resource data to the client. The check must use the object retrieved from the database as the resource input to the AuthorizationService.

**Rationale.** The documentation states that for Read operations, the object should be read from the database and then passed to AuthorizationService before returning the response (passage 17).

**Acceptance criteria.**
- The controller retrieves the resource from the database by ID.
- The controller calls _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Read) before returning the response.
- The resource data is only returned if the authorization check succeeds.

**Implementation notes.** Use the pattern from passage 17: 'var resource = _repository.GetByIdAsync(id); await _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Read); return new ResponseModel(resource);'

## R095

**Title.** Secure authorization check for updates

**Description.** When performing an update operation, the authorization check must be performed against the unedited object retrieved from the database, not the incoming request object.

**Rationale.** The documentation warns not to use the request object as the authorization input because it is provided by the user and is not a trusted source (passage 18).

**Acceptance criteria.**
- The authorization check is performed on the object retrieved from the repository.
- The request model is not used as the input for the authorization service.

**Implementation notes.** Read the unedited object from the database first, then pass it to the authorization service before applying changes from the request.

## R096

**Title.** Return 404 for failed authorization checks

**Description.** When an authorization check fails, the system must return a 404 Not Found error. This ensures that a failed authorization check is indistinguishable from a missing resource, preventing information leakage about the existence of resources the user cannot access.

**Rationale.** The documentation states that the extension method 'AuthorizeOrThrowAsync' encapsulates the pattern of throwing a 'NotFoundError' if the check fails (passage 15). The user story acceptance criteria explicitly requires that a failed check is indistinguishable from a missing resource.

**Acceptance criteria.**
- The controller uses the 'AuthorizeOrThrowAsync' extension method or equivalent logic.
- If the authorization result is not successful, a 404 Not Found HTTP status code is returned.
- No error message reveals that the resource exists but access was denied.

**Implementation notes.** Use the 'AuthorizeOrThrowAsync' extension method provided by the framework as shown in passage 15. This method throws a NotFoundException which maps to a 404 response.

## R097

**Title.** Authorize Read operations before returning data

**Description.** Controllers or query handlers must invoke the authorization service for the Read operation on the new resource before returning the resource data to the client.

**Rationale.** The documentation states that for Read operations, the object should be read from the database and passed to AuthorizationService before returning the response model (passage 17).

**Acceptance criteria.**
- Authorization check for Read is performed after fetching the resource from the database.
- The check is performed before returning the response.

**Implementation notes.** Use _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Read) after fetching the resource (passage 17).

## R098

**Title.** Resource-based authorization implementation pattern

**Description.** The system must implement server-side authorization using ASP.NET Core resource-based authorization, where decisions are based on the resource being accessed, the user, and the requested operations.

**Rationale.** The documentation states that the system uses ASP.NET Core resource-based authorization for server-side authorization logic (passage 3) and that this method makes decisions based on the resource, the user, and the operations (passage 2).

**Acceptance criteria.**
- Authorization logic is implemented via IAuthorizationHandler classes for the resource.
- The IAuthorizationService is used to perform authorization checks.
- Authorization decisions consider the specific resource, the user, and the operation.

**Implementation notes.** Developers should implement one or more IAuthorizationHandler classes for the resource being accessed (passage 2).

## R099

**Title.** Implement and register a dedicated authorization handler

**Description.** A dedicated authorization handler must be implemented for the new resource type. It must inherit from AuthorizationHandler and implement HandleRequirementAsync to decide authorization for each operation. The handler must be registered in the service extensions.

**Rationale.** The documentation states that developers implement IAuthorizationHandler classes for the resource being accessed and register them in service extensions (passage 6, 14). This centralizes authorization logic.

**Acceptance criteria.**
- A handler class inheriting from AuthorizationHandler is created for the new resource.
- HandleRequirementAsync is implemented to handle all defined operations.
- The handler is registered via services.AddScoped<IAuthorizationHandler, ...>.

**Implementation notes.** Ensure the handler calls context.Succeed(requirement) only when the user is authorized. Avoid database calls in the handler if possible (passage 28).

## R100

**Title.** Authorize Create operations before persistence

**Description.** Controllers must perform an authorization check for the Create operation on the new resource before any data is persisted to the database. The check must use the instantiated object representing the new resource.

**Rationale.** The documentation shows the pattern for Create operations: instantiate the object, call AuthorizeOrThrowAsync, and only then call the repository Create method (passage 16).

**Acceptance criteria.**
- Authorization check occurs before the repository Create call.
- The check uses the new resource object as the resource parameter.
- The check uses the Create operation requirement.

**Implementation notes.** Use the pattern from passage 16: var resource = request.ToResource(); await _authorizationService.AuthorizeOrThrowAsync(User, resource, Operations.Create); await _repository.Create(resource);

## R101

**Title.** Separate authorization logic from enforcement

**Description.** The authorization logic (deciding if a user is permitted) must be separated from the enforcement mechanism (checking the result and throwing errors). The logic should be centralized in the authorization handler, while the enforcement is handled by the AuthorizationService and controller.

**Rationale.** The documentation states that a solution should separate authorization logic from authorization checks/enforcement and centralize authorization logic (passage 5). It also defines authorization as determining who can access a resource, distinct from validation (passage 3).

**Acceptance criteria.**
- Authorization decision logic is contained within the IAuthorizationHandler implementation.
- Controllers do not contain inline authorization logic (e.g., if statements checking user roles directly).
- Controllers use the AuthorizationService to enforce the decision.

**Implementation notes.** Ensure that the handler contains the business logic for permissions, and the controller only calls the service and handles the result.

## R102

**Title.** Register the authorization handler with the framework

**Description.** The new authorization handler must be registered with the dependency injection container so that the ASP.NET Core authorization service can discover and use it.

**Rationale.** The documentation explicitly states to register the handler in a service extensions class using services.AddScoped<IAuthorizationHandler, HandlerClass>() (passage 14).

**Acceptance criteria.**
- The handler is registered in the service collection.
- The registration uses the IAuthorizationHandler interface.

**Implementation notes.** Add the registration line in the appropriate ServiceCollection extension method, as shown in passage 14.

## R103

**Title.** Authorize Read operations before returning data

**Description.** Controllers must check authorization for Read operations by reading the object from the database and passing it to the AuthorizationService before returning it to the client.

**Rationale.** The documentation states that for Read operations, the object should be read from the database and passed to AuthorizationService before returning the response (passage 17).

**Acceptance criteria.**
- Authorization check is performed after fetching the resource from the database.
- The resource is not returned to the client if authorization fails.

**Implementation notes.** Use _authorizationService.AuthorizeOrThrowAsync(User, resource, Operation.Read).

## R104

**Title.** Implement dedicated authorization handler for the resource

**Description.** A dedicated class must be created that inherits from `AuthorizationHandler<[Resource]OperationRequirement, [Resource]>`. This handler must implement `HandleRequirementAsync` to evaluate the specific requirement against the user and resource, calling `context.Succeed(requirement)` only if authorized.

**Rationale.** The documentation states that developers must define an authorization handler for the operation and resource, inheriting from `AuthorizationHandler`, and implement `HandleRequirementAsync` to handle requirements and call `context.Succeed` if authorized (passage 1).

**Acceptance criteria.**
- A class exists inheriting from `AuthorizationHandler<[Resource]OperationRequirement, [Resource]>`.
- The `HandleRequirementAsync` method is implemented.
- The method uses a switch or if-else structure to handle specific operations.
- `context.Succeed(requirement)` is called only when the authorization check passes.

**Implementation notes.** Ensure the handler logic is encapsulated and separate from other concerns as per the advantages of resource-based authorization (passage 2).

## R105

**Title.** Perform authorization checks before mutating or returning resources

**Description.** Controllers must check authorization before performing any action on the new resource. For Create, the instantiated object is passed to the authorization service. For Read, Update, and Delete, the object is read from the database and passed to the authorization service before the action is performed.

**Rationale.** The documentation states that authorization checks should be performed in the controller or query/command class, and provides specific patterns for Create, Read, Update, and Delete operations (passage 3, passage 4, passage 5, passage 6, passage 7, passage 9).

**Acceptance criteria.**
- Authorization is checked before creating a new resource.
- Authorization is checked before reading a resource.
- Authorization is checked before updating a resource.
- Authorization is checked before deleting a resource.

**Implementation notes.** Use the AuthorizeOrThrowAsync extension method as shown in passages 4-7.

## R106

**Title.** Authorization against stored resource state for updates

**Description.** When performing update operations, authorization checks must be performed against the existing stored object in the database rather than the incoming request data.

**Rationale.** The user story requires that updates are authorized against the stored object to ensure security integrity.

**Acceptance criteria.**
- The authorization handler receives the current state of the resource from the database to make a decision.

**Implementation notes.** (none)

## R107

**Title.** Define explicit CRUD operations for the new resource

**Description.** The developer must define explicit operation requirements for the new resource type using standard CRUD verbs (Create, Read, Update, Delete). These operations must be defined as static instances of a requirement class inheriting from OperationAuthorizationRequirement.

**Rationale.** The documentation states that basic operations should be defined using CRUD verbs (passage 21). It also shows the pattern of defining operations as static readonly instances of a requirement class (passage 14).

**Acceptance criteria.**
- A requirement class exists for the new resource operations.
- Static instances for Create, Read, Update, and Delete are defined.
- The operations are explicitly named and distinct.

**Implementation notes.** Follow the pattern shown in passage 14: create a class like 'NewResourceOperationRequirement' and a static class 'NewResourceOperations' with static readonly instances for each CRUD verb.

## R108

**Title.** Authorize Delete operations before removal

**Description.** Before deleting a resource, the controller must read the object from the database and pass it to the `AuthorizationService` along with the `Delete` operation. The resource must only be deleted if the authorization check succeeds.

**Rationale.** The documentation states that for Delete operations, the object should be read from the database and passed to `AuthorizationService` before calling the repository delete method (passage 7).

**Acceptance criteria.**
- The controller reads the resource from the database by ID.
- The controller calls `AuthorizeOrThrowAsync` with the retrieved resource and `Delete` operation.
- The repository `Delete` method is only called after successful authorization.

**Implementation notes.** Use the pattern: `var resource = _repository.GetByIdAsync(id); await _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Delete); await _repository.DeleteAsync(resource);`

## R109

**Title.** Define explicit operations for the new resource type

**Description.** The developer must define a specific `OperationAuthorizationRequirement` class for the new resource type and a static class containing static readonly instances for each permitted operation (e.g., Create, Read, Update, Delete).

**Rationale.** The documentation states that developers must identify the resource and define the different operations a user can perform on it, using a specific pattern of `OperationAuthorizationRequirement` and a static class for operations (passage 1).

**Acceptance criteria.**
- A class inheriting from `OperationAuthorizationRequirement` exists for the new resource.
- A static class exists containing static readonly instances for Create, Read, Update, and Delete operations.
- Each operation instance has a `Name` property set to the operation name.

**Implementation notes.** Follow the pattern shown in passage 1: `public class [Resource]OperationRequirement : OperationAuthorizationRequirement { }` and `public static class [Resource]Operations { ... }`.

## R110

**Title.** Resource-Based Authorization Implementation

**Description.** The server must implement authorization using ASP.NET Core resource-based authorization, where decisions are based on the resource being accessed, the user, and the operations requested.

**Rationale.** The documentation states that Bitwarden uses ASP.NET Core resource-based authorization for server-side authorization logic (passage 13) and that this method makes decisions based on the resource, the user, and the operations (passage 6).

**Acceptance criteria.**
- Authorization logic is implemented via IAuthorizationHandler classes.
- Authorization checks are performed using IAuthorizationService.

**Implementation notes.** Handlers should inherit from AuthorizationHandler class (passage 14).

## R111

**Title.** Resource-based Authorization Implementation

**Description.** The server must implement authorization using ASP.NET Core resource-based authorization, where decisions are based on the resource being accessed, the user, and the operations performed.

**Rationale.** The documentation states that the chosen option is ASP.NET Core resource-based authorization (passage 9) and that it makes decisions based on the resource, the user, and the operations (passage 6).

**Acceptance criteria.**
- Authorization logic is implemented using IAuthorizationHandler classes.
- Authorization checks are performed using IAuthorizationService.
- The implementation is centralized and reusable between endpoints accessing the same resource.

**Implementation notes.** Handlers should inherit from AuthorizationHandler class and implement HandleRequirementAsync (passage 14).

## R112

**Title.** Uniform Error Handling for Failed Authorization

**Description.** When an authorization check fails, the system must return a NotFound error to ensure the failure is indistinguishable from a missing resource.

**Rationale.** The documentation demonstrates using an extension method, AuthorizeOrThrowAsync, which throws a NotFoundException if the check fails (passage 15).

**Acceptance criteria.**
- A failed authorization check results in a NotFoundException or equivalent error.
- The client receives a response indicating the resource was not found.

**Implementation notes.** Use the AuthorizeOrThrowAsync extension method (passage 15).

## R113

**Title.** Define explicit operations for the new resource type

**Description.** The developer must define the specific operations (Create, Read, Update, Delete) that users can perform on the new resource type using the established pattern. These operations should be defined as static readonly properties of a specific OperationRequirement class.

**Rationale.** The documentation states that developers should identify the resource and define the different operations a user can perform on it, using CRUD verbs as the basic operations (passage 2, passage 10).

**Acceptance criteria.**
- A class inheriting from OperationAuthorizationRequirement is created for the new resource.
- Static readonly properties for Create, Read, Update, and Delete are defined.
- The operation names match the standard CRUD verbs.

**Implementation notes.** Follow the pattern shown in passage 2: create a class like `NewResourceOperationRequirement : OperationAuthorizationRequirement` and a static class `NewResourceOperations` with the four standard operations.

## R114

**Title.** Explicit operation definition

**Description.** The permitted operations for the new resource must be explicitly defined, using CRUD verbs (create, read, update, delete) as a baseline.

**Rationale.** The documentation suggests defining basic operations using CRUD verbs (passage 21) and provides an example of defining operations via an OperationAuthorizationRequirement (passage 14).

**Acceptance criteria.**
- Operations for the resource are defined as explicit requirement types.
- Operations include create, read, update, and delete.

**Implementation notes.** Use OperationAuthorizationRequirement to define the operations.

## R115

**Title.** Authorize Update operations against the stored object

**Description.** Before updating a resource, the controller or service must read the unedited object from the database and pass it to the AuthorizationService with the Update operation. The update must not use the incoming request object as the authorization input.

**Rationale.** The documentation explicitly warns not to use the request object as the authorization input for updates because it is not a trusted source (passage 18). It states to read the unedited object from the database first.

**Acceptance criteria.**
- The Update endpoint reads the existing resource from the database before authorization.
- The AuthorizationService is called with the stored resource object, not the request model.
- The resource is not updated if authorization fails.

**Implementation notes.** Use the pattern from passage 18: read from DB, authorize with stored object, then apply changes and save.

## R116

**Title.** Return 404 for failed authorization checks

**Description.** When an authorization check fails, the system must throw a NotFoundException (or equivalent 404 response) to ensure that the failure is indistinguishable from a missing resource.

**Rationale.** The documentation states that the AuthorizeOrThrowAsync extension method encapsulates the pattern of throwing a NotFoundError if the check fails (passage 15). This prevents information leakage about resource existence.

**Acceptance criteria.**
- Failed authorization checks result in a 404 Not Found HTTP response.
- The error response does not reveal that the resource exists but is inaccessible.
- The AuthorizeOrThrowAsync method (or equivalent logic) is used to handle the failure.

**Implementation notes.** Use the provided AuthorizeOrThrowAsync extension method as shown in passage 15 to ensure consistent error handling.

## R117

**Title.** Define explicit operations for the new resource type

**Description.** The developer must define the permitted operations (Create, Read, Update, Delete) for the new resource type using the established pattern. These operations should be defined as static readonly instances of an OperationAuthorizationRequirement class, following the naming convention of CRUD verbs.

**Rationale.** The documentation states that developers should identify the resource and define the different operations a user can perform on it, using CRUD verbs for basic operations (passage 2, passage 10). This ensures consistent and explicit definition of permissions.

**Acceptance criteria.**
- A class inheriting from OperationAuthorizationRequirement is defined for the new resource.
- Static readonly instances for Create, Read, Update, and Delete operations are defined.
- Operation names follow the CRUD verb convention.

**Implementation notes.** Follow the pattern shown in passage 2: define a requirement class and a static class with operation instances.

## R118

**Title.** Trusted Resource Input for Update Authorization

**Description.** When performing authorization for an Update operation, the authorization check must be performed against the unedited object retrieved from the database, not the request object provided by the user.

**Rationale.** The documentation warns that the request object is provided by the user and is not a trusted source of authorization (passage 6).

**Acceptance criteria.**
- The object used for the authorization check is the one read from the repository.
- The request model is only used to apply changes after the authorization check has passed.

**Implementation notes.** Read the unedited object from the database, then pass it to AuthorizationService (passage 6).

## R119

**Title.** Uniform error handling for failed authorization

**Description.** A failed authorization check must result in a response that is indistinguishable from a missing resource.

**Rationale.** The documentation provides a pattern where if an authorization check fails, a NotFoundException is thrown (passage 15).

**Acceptance criteria.**
- Failed authorization checks result in a NotFoundException or equivalent error that mimics a missing resource.

**Implementation notes.** Use the provided extension method AuthorizeOrThrowAsync to encapsulate the pattern of throwing a NotFoundError if the check fails.

## R120

**Title.** Authorize Update operations against stored object

**Description.** Controllers must perform an authorization check for the Update operation using the unedited object retrieved from the database, not the incoming request object. The resource must only be updated after the authorization check has passed.

**Rationale.** The documentation explicitly warns: 'Do not use the request object as the authorization input. It has been provided by the user and is not a trusted source of authorization.' It states to read the unedited object from the database and pass it to AuthorizationService (passage 18).

**Acceptance criteria.**
- The controller retrieves the existing resource from the database by ID.
- The controller calls _authorizationService.AuthorizeOrThrowAsync(User, storedResource, NewResourceOperations.Update) using the database object.
- The resource properties are updated and saved only after the authorization check succeeds.
- The incoming request object is not used as the resource parameter in the authorization check.

**Implementation notes.** Use the pattern from passage 18: 'var resource = _repository.GetByIdAsync(id); await _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Update); resource.Name = request.Name; await _repository.UpdateAsync(resource);'

## R121

**Title.** Separation of Authorization and Validation

**Description.** Authorization handlers must only determine if a user is permitted to perform an action and must not contain business logic validation.

**Rationale.** The documentation states that authorization determines permission, while validation determines if a request is valid according to business logic (passage 3), and explicitly instructs not to put validation logic in handlers (passage 24).

**Acceptance criteria.**
- Authorization handlers do not perform business logic validation.
- Validation logic is implemented within the command/request processing layer.

**Implementation notes.** (none)

## R122

**Title.** Authorize updates against the stored object, not the request

**Description.** When performing an Update operation, the authorization check must be performed against the unedited object read from the database, not the incoming request object. The request object is not a trusted source of authorization.

**Rationale.** The documentation explicitly warns: 'Do not use the request object as the authorization input. It has been provided by the user and is not a trusted source of authorization' (passage 6).

**Acceptance criteria.**
- The Update authorization check uses the object retrieved from the database.
- The incoming request object is not used as the resource for the authorization check.

**Implementation notes.** Read the object from the repository first, then pass it to the authorization service, as shown in passage 6.

## R123

**Title.** Return 404 for failed authorization checks

**Description.** When an authorization check fails, the system must return a response that is indistinguishable from a missing resource (e.g., a 404 Not Found error). This prevents information leakage about the existence of resources the user cannot access.

**Rationale.** The documentation states that the extension method AuthorizeOrThrowAsync encapsulates the pattern of throwing a NotFoundError if the check fails (passage 15). The user story acceptance criteria explicitly requires that a failed check is indistinguishable from a missing resource.

**Acceptance criteria.**
- Failed authorization checks result in a 404 HTTP status code.
- The error response does not reveal that the resource exists but is inaccessible.
- The AuthorizeOrThrowAsync extension method is used or equivalent logic is implemented.

**Implementation notes.** Use the _authorizationService.AuthorizeOrThrowAsync method as shown in passages 15-19, which throws a NotFoundException on failure.

## R124

**Title.** Authorize Update operations against stored object

**Description.** Controllers or command handlers must invoke the authorization service for the Update operation using the unedited object retrieved from the database, not the incoming request object.

**Rationale.** The documentation explicitly warns: 'Do not use the request object as the authorization input. It has been provided by the user and is not a trusted source of authorization' (passage 18). The unedited object must be read from the database first.

**Acceptance criteria.**
- The resource is read from the database before the authorization check.
- The authorization check uses the database-retrieved object, not the request model.
- Updates are applied only after the authorization check passes.

**Implementation notes.** Read the resource by ID, call AuthorizeOrThrowAsync with the retrieved object, then apply changes and save (passage 18).

## R125

**Title.** Define explicit operations for the new resource

**Description.** The developer must define the permitted operations (Create, Read, Update, Delete) for the new resource type using the established pattern. These operations should be defined as static requirements inheriting from OperationAuthorizationRequirement.

**Rationale.** The documentation states that developers should define different operations a user can perform on a resource using CRUD verbs (passage 14, 22). This ensures consistent naming and structure across the application.

**Acceptance criteria.**
- A class inheriting from OperationAuthorizationRequirement is defined for the new resource.
- Static instances for Create, Read, Update, and Delete operations are defined.
- Operation names match the standard CRUD verbs.

**Implementation notes.** Follow the example in passage 14: define a class like 'NewResourceOperationRequirement' and a static class 'NewResourceOperations' with static readonly instances for each CRUD operation.

## R126

**Title.** Indistinguishable failure for missing or unauthorized resources

**Description.** If a user attempts to access a resource they do not have permission to view, or if the resource does not exist, the server must return an identical response (e.g., 404 Not Found) to prevent enumeration of valid resource IDs.

**Rationale.** The user story acceptance criteria states that a failed check is indistinguishable from a missing resource. This is a standard security practice to prevent attackers from determining which resource IDs are valid.

**Acceptance criteria.**
- Accessing a non-existent resource ID returns a 404 status code.
- Accessing an existing resource ID without permission returns a 404 status code.
- The response body for both cases is identical or empty.

**Implementation notes.** Ensure the authorization handler or the controller logic does not leak information about the existence of the resource when authorization fails.

## R127

**Title.** Authorization logic definition for new resources

**Description.** For any new resource type, developers must explicitly define the different operations (e.g., Create, Read, Update, Delete) and implement a dedicated authorization handler that inherits from AuthorizationHandler.

**Rationale.** The documentation provides a pattern for defining operations using OperationAuthorizationRequirement and implementing HandleRequirementAsync within an AuthorizationHandler (passage 1).

**Acceptance criteria.**
- Operations for the resource are defined as OperationAuthorizationRequirement.
- A dedicated handler inheriting from AuthorizationHandler is implemented.
- The HandleRequirementAsync method is implemented to call context.Succeed if authorized.

**Implementation notes.** The handler must be registered in a service extensions class using services.AddScoped<IAuthorizationHandler, ...>() (passage 1).

## R128

**Title.** Implement dedicated authorization handler for the resource

**Description.** A dedicated class must be created that inherits from `AuthorizationHandler<[Resource]OperationRequirement, [Resource]>`. This handler must implement `HandleRequirementAsync` to evaluate the specific operation requirement against the resource and user context.

**Rationale.** The documentation states that developers must define an authorization handler for the operation and resource, inheriting from `AuthorizationHandler`, and implement `HandleRequirementAsync` to call `context.Succeed` if authorized (passage 1).

**Acceptance criteria.**
- A class exists inheriting from `AuthorizationHandler<[Resource]OperationRequirement, [Resource]>`.
- The `HandleRequirementAsync` method is implemented.
- The method uses a switch or if-else structure to handle specific operation requirements.
- The method calls `context.Succeed(requirement)` only when the authorization check passes.

**Implementation notes.** Ensure the handler logic is encapsulated and separate from other concerns as per the advantages of resource-based authorization (passage 2).

## R129

**Title.** Explicit Operation Definition

**Description.** All permitted operations on the new resource must be explicitly defined, using CRUD verbs (create, read, update, delete) or domain-specific operations.

**Rationale.** The documentation states that developers should define different operations a user can perform on a resource (passage 14) and suggests using CRUD verbs or additional domain operations (passage 22).

**Acceptance criteria.**
- A set of operation requirements is defined for the resource.
- Operation names follow the CRUD pattern or domain requirements.

**Implementation notes.** (none)

## R130

**Title.** Authorize Read operations before returning data

**Description.** Before returning a resource to the client, the controller must read the object from the database and pass it to the `AuthorizationService` along with the `Read` operation. The resource data must only be returned if the authorization check succeeds.

**Rationale.** The documentation states that for Read operations, the object should be read from the database and passed to `AuthorizationService` before returning the response model (passage 5).

**Acceptance criteria.**
- The controller reads the resource from the database by ID.
- The controller calls `AuthorizeOrThrowAsync` with the retrieved resource and `Read` operation.
- The response model is only created and returned after successful authorization.

**Implementation notes.** Use the pattern: `var resource = _repository.GetByIdAsync(id); await _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Read); return new ResourceResponseModel(resource);`

## R131

**Title.** Separation of Authorization and Validation

**Description.** Authorization handlers must only determine if a user is permitted to perform an action and must not contain business logic validation.

**Rationale.** The documentation states that authorization determines permission, not whether the action is valid, and that validation logic should be placed in the command, not the authorization handler (passage 24).

**Acceptance criteria.**
- Authorization handlers do not perform business logic validation.
- Validation logic is implemented within the command/request processing layer.

**Implementation notes.** (none)

## R132

**Title.** Keep authorization handlers performant

**Description.** Authorization handlers for the new resource type must be designed to be cheap to call, as they may be invoked in a loop for multiple resources. Handlers should avoid making database calls on every invocation. If additional data is needed, use user claims, caching services, or composite objects.

**Rationale.** The documentation states that handlers may be called in a loop for multiple resources and should be cheap to call, specifically warning against reading from the database each time (passage 16).

**Acceptance criteria.**
- The handler does not make direct database calls for every authorization check.
- If additional data is needed, it is obtained from claims, cache, or a composite object.
- The handler performs well when called multiple times in a loop.

**Implementation notes.** Consider using `IApplicationCacheService` or constructing a DTO with pre-fetched data if the handler needs information not available in the resource object or user claims.

## R133

**Title.** Ensure authorization handlers are performant

**Description.** Authorization handlers may be called in a loop for multiple resources. Handlers should be cheap to call and avoid reading from the database each time they are invoked. Use user claims, caching services, or composite objects to minimize database access.

**Rationale.** The documentation states: 'Handlers may be called in a loop for multiple resources of the same type. Therefore, handlers should be cheap to call. In particular, avoid reading from the database each time a handler is called' (passage 16).

**Acceptance criteria.**
- The handler does not perform a database read on every invocation if avoidable.
- The handler uses claims, caching, or composite objects to reduce database load.

**Implementation notes.** Consider using IApplicationCacheService or constructing a composite DTO as the resource if additional data is needed (passage 16).

## R134

**Title.** Authorize Create operations before persistence

**Description.** Before creating a new resource, the controller must instantiate the object from the request model and pass it to the `AuthorizationService` along with the `Create` operation. The resource must only be persisted to the database if the authorization check succeeds.

**Rationale.** The documentation states that for Create operations, the object should be instantiated and passed to `AuthorizationService` before calling the repository create method (passage 4).

**Acceptance criteria.**
- The controller calls `AuthorizeOrThrowAsync` with the new resource object and `Create` operation before saving.
- The repository `Create` method is only called after successful authorization.
- The authorization check uses the instantiated object, not just the request data.

**Implementation notes.** Use the pattern: `var resource = requestModel.ToResource(); await _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Create); await _repository.Create(resource);`

## R135

**Title.** Dedicated authorization handler registration

**Description.** A dedicated authorization handler must be implemented for the resource and registered within the service collection.

**Rationale.** The documentation shows that an authorization handler must inherit from AuthorizationHandler and be registered in a service extensions class (passage 1).

**Acceptance criteria.**
- A class inheriting from AuthorizationHandler is created for the resource.
- The handler is registered using services.AddScoped<IAuthorizationHandler, ...>().

**Implementation notes.** (none)

## R136

**Title.** Explicit definition of resource operations

**Description.** All permitted operations (e.g., Create, Read, Update, Delete) for the new resource must be explicitly defined as requirements.

**Rationale.** The documentation provides an example of defining operations using OperationAuthorizationRequirement (passage 1).

**Acceptance criteria.**
- Each permitted action on the resource is represented by a unique requirement.
- Operations are defined as static readonly members of an operations class.

**Implementation notes.** (none)

## R137

**Title.** Return 404 for failed authorization checks

**Description.** When an authorization check fails, the system must return a 404 Not Found error to the client. It must not return a 401 Unauthorized error.

**Rationale.** The documentation states: 'If authorization fails, return a 404 Not Found error to the client. This avoids disclosing whether the resource exists to a user who is not permitted to access it, preventing enumeration. Do not use 401 Unauthorized' (passage 23).

**Acceptance criteria.**
- Failed authorization checks result in a 404 HTTP status code.
- Failed authorization checks do not result in a 401 HTTP status code.
- The error response does not reveal whether the resource exists.

**Implementation notes.** Use the AuthorizeOrThrowAsync extension method which encapsulates throwing a NotFoundError (passage 15, 23).

## R138

**Title.** Register authorization handler with the framework

**Description.** The new authorization handler must be registered with the dependency injection container as a scoped service implementing IAuthorizationHandler.

**Rationale.** The documentation explicitly states that the handler must be registered in a service extensions class using services.AddScoped<IAuthorizationHandler, [Resource]AuthorizationHandler>() (passage 14).

**Acceptance criteria.**
- The handler is registered in the service configuration.
- The registration uses the Scoped lifetime.

**Implementation notes.** Add the registration line to the appropriate service extension class as shown in passage 14.

## R139

**Title.** Authorize Read operations before returning data

**Description.** Before returning a specific resource, the controller or service must read the object from the database and pass it to the AuthorizationService with the Read operation. The resource should only be returned if authorization succeeds.

**Rationale.** The documentation states that for Read operations, the object is read from the database and passed to AuthorizationService (passage 17). This prevents unauthorized access to resource details.

**Acceptance criteria.**
- The Read endpoint calls _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Read) before returning the resource.
- The resource is not returned if authorization fails.

**Implementation notes.** Use the pattern from passage 17: read from DB, authorize, then return.

## R140

**Title.** Separate authorization from validation logic

**Description.** Authorization handlers must only determine if the user is permitted to perform the action. Business logic validation (e.g., checking if a resource is in a valid state for the operation) must be placed in the command or query classes, not in the authorization handler.

**Rationale.** The documentation states: 'Authorization determines whether the user is permitted to carry out the action, not whether the action itself is valid. Put validation logic in your command, not in the authorization handler' (passage 24).

**Acceptance criteria.**
- The authorization handler does not contain business rule validation logic.
- Business rule validation is performed in the command/query layer.

**Implementation notes.** Ensure the handler only checks permissions (role, ownership, etc.) and not state conditions (e.g., 'is deleted') (passage 24).

## R141

**Title.** Authorize Create operations before persistence

**Description.** Controllers must perform an authorization check for the Create operation before persisting the new resource to the database. The check must use the instantiated object (converted from the request model) as the resource input to the AuthorizationService.

**Rationale.** The documentation states that for Create operations, the object should be instantiated and passed to AuthorizationService before the repository Create method is called (passage 16).

**Acceptance criteria.**
- The controller instantiates the resource object from the request model.
- The controller calls _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Create) before saving.
- The resource is only saved to the database if the authorization check succeeds.

**Implementation notes.** Use the pattern from passage 16: 'var resource = requestModel.ToResource(); await _authorizationService.AuthorizeOrThrowAsync(User, resource, NewResourceOperations.Create); await _repository.Create(resource);'

## R142

**Title.** Secure error handling for failed authorization

**Description.** The system must ensure that a failed authorization check is indistinguishable from a request for a non-existent resource.

**Rationale.** This is a requirement from the user story to prevent information leakage regarding resource existence.

**Acceptance criteria.**
- A user receives the same error response (e.g., 404 Not Found) whether the resource does not exist or they are unauthorized to access it.

**Implementation notes.** (none)

## R143

**Title.** Define explicit operations for the new resource type

**Description.** The developer must define a specific `OperationAuthorizationRequirement` class for the new resource and a static class containing static readonly instances for each permitted operation (e.g., Create, Read, Update, Delete).

**Rationale.** The documentation states that developers must identify the resource and define the different operations a user can perform on it, using a specific pattern with `OperationAuthorizationRequirement` and static operation definitions (passage 1).

**Acceptance criteria.**
- A class inheriting from `OperationAuthorizationRequirement` exists for the new resource.
- A static class exists containing static readonly instances for Create, Read, Update, and Delete operations.
- Each operation instance has a unique `Name` property corresponding to the operation.

**Implementation notes.** Follow the pattern shown in passage 1: `public class [Resource]OperationRequirement : OperationAuthorizationRequirement { }` and `public static class [Resource]Operations { ... }`.
