# Passages for story BW-RP-004

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: 0022-server-authorization.md > 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

Section: 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

#### Summary

[Resource-based authorization](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-8.0)
makes authorization decisions based on the **resource** being accessed, the **user** accessing the
resource, and the **operations** (actions) they wish to take on the resource.

To define authorization logic, developers implement one or more `IAuthorizationHandler` classes for
the resource being accessed.

Authorization checks are handled by the default implementation of `IAuthorizationService`, which
calls each authorization handler for the resource to find at least 1 that will authorize the action.

#### Advantages

- Included in ASP.NET - standard C# code, no additional dependencies.
- Already used by Secrets Manager and for some collection operations in Password Manager.
- Handlers provide good encapsulation of authorization logic, separate to other concerns and the
  `AuthorizationService` implementation itself.
- The fixed `AuthorizationService` interface enforces a consistent usage across our teams.
- Teams can write and have code ownership over their own authorization handlers.
- Flexibly supports additional sources of authorization (e.g. scoped user API keys) by defining
  additional handlers.

#### Disadvantages

- The interface works well for specific resources, but less well for bulk read operations (e.g.
  reading all items the user has access to). Bulk read operations are likely to duplicate some of
  the authorization logic in another class or database query.
- Server-side solution only - client code needs to maintain its own logic to enable/disable UI flows
  (although given the offline requirements of our clients, this is difficult to avoid).
- We need to be mindful of database calls within authorization handlers, as they may be called in a
  loop for each resource being authorized.

## Source 2: 0022-server-authorization.md > 0022 - Authorization > Context and problem statement > Current patterns

Section: 0022 - Authorization > Context and problem statement > Current patterns

To date, we have broadly used the following authorization patterns:

- In the individual user context, we match the user ID in the JWT to the resource being accessed.
  This is usually a one-to-one match (e.g. the JWT user ID should match the cipher user ID) without
  additional requirements.
- In organizational contexts, we use role-based authorization, where the user is assigned a role in
  an organization and permission is granted or denied based on that role. This closely tracks
  [how access control is presented to the user](https://bitwarden.com/help/user-types-access-control/).
  However, the expansion of collections has complicated this simple model, and it now looks more
  like
  [attribute-based access control](https://en.wikipedia.org/wiki/Attribute-based_access_control).

This logic is spread throughout controllers in the API layer, JWT claims accessed via
`CurrentContext`, the core service layer, and database queries.

## Source 3: 0022-server-authorization.md > 0022 - Authorization > Context and problem statement > Requirements

Section: 0022 - Authorization > Context and problem statement > Requirements

Our authorization requirements have increased in complexity, particularly with the release of
collection management enhancements. Today, the outcome of an authorization decision relevant to an
organization resource could depend on the user's role, their collection relationships, organization
settings, provider relationships, and other factors.

A solution to this problem should:

- Separate authorization logic from other concerns.
- Centralize authorization logic in a single location or pattern as much as possible.
- Separate authorization logic from authorization checks/enforcement.
- Be reusable between endpoints that access the same resource.
- Support a range of authorization logic (e.g. based on role, resource, relationships, etc.).

## Source 4: 0022-server-authorization.md > 0022 - Authorization > Decision outcome

Section: 0022 - Authorization > Decision outcome

Chosen option: **ASP.NET Core resource-based authorization**.

## Source 5: PatchGroupCommandTests.cs:322 > PatchGroupCommandTests.cs:322

### code search hit (pattern: '(user|member).*(permission|access|role|group)')
File: bitwarden_license/test/Scim.Test/Groups/PatchGroupCommandTests.cs:322
```
// A user is already in the group, but some still need to be added
```

## Source 6: SecretAccessPoliciesUpdatesAuthorizationHandler.cs:123 > SecretAccessPoliciesUpdatesAuthorizationHandler.cs:123

### code search hit (pattern: '(group|role|permission|access).*(assign|grant|update|modify|set)')
File: bitwarden_license/src/Commercial.Core/SecretsManager/AuthorizationHandlers/AccessPolicies/SecretAccessPoliciesUpdatesAuthorizationHandler.cs:123
```
var groupIds = resource.GroupAccessPolicyUpdates.Select(update =>
```

## Source 7: ServiceAccountGrantedPolicyUpdatesQuery.cs:23 > ServiceAccountGrantedPolicyUpdatesQuery.cs:23

### code search hit (pattern: '(group|role|permission|access).*(assign|grant|update|modify|set)')
File: bitwarden_license/src/Commercial.Core/SecretsManager/Queries/AccessPolicies/ServiceAccountGrantedPolicyUpdatesQuery.cs:23
```
await _accessPolicyRepository.GetServiceAccountGrantedPoliciesAsync(grantedPolicies.ServiceAccountId);
```

## Source 8: UpdateServiceAccountGrantedPoliciesCommand.cs:24 > UpdateServiceAccountGrantedPoliciesCommand.cs:24

### code search hit (pattern: '(group|role|permission|access).*(assign|grant|update|modify|set)')
File: bitwarden_license/src/Commercial.Core/SecretsManager/Commands/AccessPolicies/UpdateServiceAccountGrantedPoliciesCommand.cs:24
```
await _accessPolicyRepository.UpdateServiceAccountGrantedPoliciesAsync(grantedPoliciesUpdates);
```

## Source 9: architecture/0022-server-authorization.md > 0022 - Authorization

Section: 0022 - Authorization

<AdrTable frontMatter={frontMatter}></AdrTable>

## Source 10: architecture/0022-server-authorization.md > 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

Section: 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

#### Summary

[Resource-based authorization](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-8.0)
makes authorization decisions based on the **resource** being accessed, the **user** accessing the
resource, and the **operations** (actions) they wish to take on the resource.

To define authorization logic, developers implement one or more `IAuthorizationHandler` classes for
the resource being accessed.

Authorization checks are handled by the default implementation of `IAuthorizationService`, which
calls each authorization handler for the resource to find at least 1 that will authorize the action.

#### Advantages

- Included in ASP.NET - standard C# code, no additional dependencies.
- Already used by Secrets Manager and for some collection operations in Password Manager.
- Handlers provide good encapsulation of authorization logic, separate to other concerns and the
  `AuthorizationService` implementation itself.
- The fixed `AuthorizationService` interface enforces a consistent usage across our teams.
- Teams can write and have code ownership over their own authorization handlers.
- Flexibly supports additional sources of authorization (e.g. scoped user API keys) by defining
  additional handlers.

#### Disadvantages

- The interface works well for specific resources, but less well for bulk read operations (e.g.
  reading all items the user has access to). Bulk read operations are likely to duplicate some of
  the authorization logic in another class or database query.
- Server-side solution only - client code needs to maintain its own logic to enable/disable UI flows
  (although given the offline requirements of our clients, this is difficult to avoid).
- We need to be mindful of database calls within authorization handlers, as they may be called in a
  loop for each resource being authorized.

## Source 11: architecture/0022-server-authorization.md > 0022 - Authorization > Considered options > Custom solution

Section: 0022 - Authorization > Considered options > Custom solution

We could develop our own custom solution from scratch, however we have not identified any clear
advantage over choosing an existing solution above.

## Source 12: architecture/0022-server-authorization.md > 0022 - Authorization > Context and problem statement

Section: 0022 - Authorization > Context and problem statement

Authorization logic decides whether a user is permitted to carry out an action. Our current
authorization logic is dispersed throughout different layers of our server codebase and follows
different patterns, some of which are no longer suitable for our changing permissions structures.

We should decide on a single, consistent solution to how we manage authorization in our
applications. This is primarily concerned with the main Bitwarden server and client code (including
Password Manager, Admin Console and Provider Portal) but could be extended to other products.

## Source 13: architecture/0022-server-authorization.md > 0022 - Authorization > Context and problem statement > Current patterns

Section: 0022 - Authorization > Context and problem statement > Current patterns

To date, we have broadly used the following authorization patterns:

- In the individual user context, we match the user ID in the JWT to the resource being accessed.
  This is usually a one-to-one match (e.g. the JWT user ID should match the cipher user ID) without
  additional requirements.
- In organizational contexts, we use role-based authorization, where the user is assigned a role in
  an organization and permission is granted or denied based on that role. This closely tracks
  [how access control is presented to the user](https://bitwarden.com/help/user-types-access-control/).
  However, the expansion of collections has complicated this simple model, and it now looks more
  like
  [attribute-based access control](https://en.wikipedia.org/wiki/Attribute-based_access_control).

This logic is spread throughout controllers in the API layer, JWT claims accessed via
`CurrentContext`, the core service layer, and database queries.

## Source 14: architecture/0022-server-authorization.md > 0022 - Authorization > Context and problem statement > Requirements

Section: 0022 - Authorization > Context and problem statement > Requirements

Our authorization requirements have increased in complexity, particularly with the release of
collection management enhancements. Today, the outcome of an authorization decision relevant to an
organization resource could depend on the user's role, their collection relationships, organization
settings, provider relationships, and other factors.

A solution to this problem should:

- Separate authorization logic from other concerns.
- Centralize authorization logic in a single location or pattern as much as possible.
- Separate authorization logic from authorization checks/enforcement.
- Be reusable between endpoints that access the same resource.
- Support a range of authorization logic (e.g. based on role, resource, relationships, etc.).

## Source 15: architecture/0022-server-authorization.md > 0022 - Authorization > Context and problem statement > Terminology

Section: 0022 - Authorization > Context and problem statement > Terminology

- **Authentication** is the process of verifying a user's identity. ("Who are you?") It tells you
  who they are, but not what they can do.
- **Authorization** is the process of determining who can access or modify a resource. ("Are you
  allowed to do this?") It may or may not require authentication.
- **Validation** is the process of determining whether a request is valid according to business
  logic. ("Can this be done?") Unlike authorization, it usually does not depend on the user's
  identity (authentication) or permissions (authorization). For example, a vault item cannot be
  restored unless it has first been (soft) deleted.
- **Resources** are data on the server that a user may try to access or modify - such as a vault
  item, organization, collection, or group.
- **User verification** is a Bitwarden-specific UI flow aimed at re-establishing a user's identity
  before they perform a sensitive action. e.g. entering your password again before viewing an api
  key. This is an aspect of authentication, because it relates to verifying the user's identity.

## Source 16: architecture/0022-server-authorization.md > 0022 - Authorization > Decision outcome

Section: 0022 - Authorization > Decision outcome

Chosen option: **ASP.NET Core resource-based authorization**.

## Source 17: authorization.md > Authorization

Section: Authorization

Authorization logic decides whether a user is permitted to carry out an action.

We use [ASP.NET Core resource-based authorization][resource-based-auth] for our server-side
authorization logic.

## Source 18: deep-dives/authorization.md > Authorization

Section: Authorization

Authorization logic decides whether a user is permitted to carry out an action.

We use [ASP.NET Core resource-based authorization][resource-based-auth] for our server-side
authorization logic.

## Source 19: deep-dives/authorization.md > Authorization > Defining authorization logic

Section: Authorization > Defining authorization logic

1. Identify the resource you are working with. This is generally a database entity. Here we are
   using `Cipher` as an example resource.

2. Define the different operations a user can perform on this resource:

   ```cs
   public class CipherOperationRequirement : OperationAuthorizationRequirement { }

   public static class CipherOperations
   {
       public static readonly CipherOperationRequirement Create = new() { Name = nameof(Create) };
       public static readonly CipherOperationRequirement Read = new() { Name = nameof(Read) };
       public static readonly CipherOperationRequirement Update = new() { Name = nameof(Update) };
       public static readonly CipherOperationRequirement Delete = new() { Name = nameof(Delete) };
   }

   ```

3. Define an an authorization handler for the operation and resource. It must inherit from the
   `AuthorizationHandler` class:

   ```cs
   public class CipherAuthorizationHandler : AuthorizationHandler<CipherOperationRequirement, Cipher>
   {
   }
   ```

4. Implement the `HandleRequirementAsync` method. It should handle all possible requirements, and
   call `context.Succeed` if the user is authorized:

   ```cs
   protected override async Task HandleRequirementAsync(AuthorizationHandlerContext context,
       CipherOperationRequirement requirement, Cipher cipher)
   {
       var authorized = false;

       switch (requirement)
       {
           case not null when requirement == CipherOperations.Create:
               authorized = await CanCreate(context.User, cipher);  // this is a private method that contains the authorization check
               break;

           // handle other CipherOperations here
       }

       if (authorized)
       {
           context.Succeed(requirement);
       }
   }
   ```

5. Register your handler in a service extensions class:

```cs
services.AddScoped<IAuthorizationHandler, CipherAuthorizationHandler>();
```

## Source 20: deep-dives/authorization.md > Authorization > Guidelines > Composite objects

Section: Authorization > Guidelines > Composite objects

Read queries do not always return atomic database entities. If you are returning a view that
combines several different database tables, it should be treated as its own resource with its own
handler.

## Source 21: deep-dives/authorization.md > Authorization > Guidelines > Do not put validation logic in handlers

Section: Authorization > Guidelines > Do not put validation logic in handlers

Authorization determines whether the user is permitted to carry out the action, not whether the
action itself is valid.

Put validation logic in your command, not in the authorization handler.

## Source 22: deep-dives/authorization.md > Authorization > Guidelines > Multiple handlers for a resource

Section: Authorization > Guidelines > Multiple handlers for a resource

If you define multiple handlers for a single resource, they will all be called each time an
authorization check is performed on that resource type.

For the check to pass, at least 1 handler must return a success result, and no handler may return a
fail result.

Multiple handlers are useful when there are multiple sources of user permissions. For example, a
user may be authorized to edit a collection because they are an organization member, a provider
member, or authenticated via the Public API. All could be checked in a single handler, but splitting
logic into separate handlers keeps each one short, simple and easier to test.

## Source 23: deep-dives/authorization.md > Authorization > Guidelines > Operation names

Section: Authorization > Guidelines > Operation names

Define your basic operations using the CRUD verbs - create, read, update, delete. You may add
additional operations if required by your domain.

## Source 24: deep-dives/authorization.md > Authorization > Guidelines > Performance

Section: Authorization > Guidelines > Performance

Handlers may be called in a loop for multiple resources of the same type. Therefore, handlers should
be cheap to call.

In particular, avoid reading from the database each time a handler is called. If you find yourself
needing to do this, consider:

- using the user's claims (i.e. the JWT)
- using the `IApplicationCacheService` (which caches some organization properties)
- caching the results of the first database read in the handler for subsequent use - note that
  handlers are scoped to the lifetime of the HTTP request
- constructing a composite object (a DTO) as the resource that is passed into the handler, which
  includes the additional data you need

## Source 25: deep-dives/authorization.md > Authorization > Guidelines > Relational resources

Section: Authorization > Guidelines > Relational resources

Some operations change the relationship between resources. In this case, the entity that represents
the relational database row is treated as its own resource.

For example, an organization user's group assignment is recorded in the `GroupUser` database table
and is represented as a `GroupUser` object in C#.

```cs
// Adding a user to a group
var groupUser = new GroupUser
{
  GroupId = '123',
  OrganizationUserId = '456'
};

await _authorizationService.AuthorizeOrThrowAsync(User, groupUser, GroupUserOperations.Create);
```

## Source 26: deep-dives/authorization.md > Authorization > Guidelines > Use 404 errors

Section: Authorization > Guidelines > Use 404 errors

If authorization fails, return a 404 Not Found error to the client. This avoids disclosing whether
the resource exists to a user who is not permitted to access it, preventing enumeration.

Do not use 401 Unauthorized.

## Source 27: deep-dives/authorization.md > Authorization > Guidelines > Where to check authorization

Section: Authorization > Guidelines > Where to check authorization

You can check authorization in the controller endpoint or in the query/command class itself. There
are arguments for both and this remains an open topic. However, aim to be clear and consistent in
your approach. The most important thing is that you have authorized all actions being undertaken by
the user.

## Source 28: deep-dives/authorization.md > Authorization > Performing authorization checks

Section: Authorization > Performing authorization checks

To check whether the user has permissions to perform an action:

```cs
var authorizationResult = await _authorizationService.AuthorizeAsync(User, resource, operation);
if (!authorizationResult.Succeeded)
{
  throw new NotFoundException();
}
```

We provide an extension method, `AuthorizeOrThrowAsync`, which encapsulates this pattern of throwing
a `NotFoundError` if the check fails.

## Source 29: deep-dives/authorization.md > Authorization > Performing authorization checks > Bulk reads

Section: Authorization > Performing authorization checks > Bulk reads

Some queries return all resources of a type within a particular scope. For example, rather than
returning a specific cipher, return all ciphers for an organization.

In this example, the `CurrentContextOrganization` object (representing the organization) becomes the
resource, and the operation describes the scope of the read. This would require a separate handler
to be defined for this combination of resource and operation.

```cs
var organization = _currentContext.GetOrganization(orgId);
await _authorizationService.AuthorizeOrThrowAsync(User, organization, CipherOperations.ReadAllForOrganization);

var result = await _cipherRepository.ReadManyByOrganizationId(orgId);
```

Sometimes the database query itself is scoped to the user, such that no additional authorization
check is required or even possible. If this is not obvious from the context, note this in a comment:

```cs
// Note: this database call only returns the user's ciphers - no authorization check needed
var result = await _cipherRepository.ReadManyByUserId(userId);
```

## Source 30: deep-dives/authorization.md > Authorization > Performing authorization checks > Create

Section: Authorization > Performing authorization checks > Create

Instantiate the object you want to save, then pass it to `AuthorizationService`.

```cs
var cipher = cipherRequestModel.ToCipher();
await _authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Create);

await _cipherRepository.Create(cipher);
```

## Source 31: deep-dives/authorization.md > Authorization > Performing authorization checks > Delete

Section: Authorization > Performing authorization checks > Delete

Read the object from the database, then pass it to `AuthorizationService`.

```cs
var cipher = _cipherRepository.GetByIdAsync(id);
await _authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Delete);

await _cipherRepository.DeleteAsync(cipher);
```

## Source 32: deep-dives/authorization.md > Authorization > Performing authorization checks > Read

Section: Authorization > Performing authorization checks > Read

Read the object from the database, then pass it to `AuthorizationService`.

```cs
var cipher = _cipherRepository.GetByIdAsync(id);
await _authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Read);

return new CipherResponseModel(cipher);
```

## Source 33: deep-dives/authorization.md > Authorization > Performing authorization checks > Update

Section: Authorization > Performing authorization checks > Update

Read the **unedited** object from the database, then pass it to `AuthorizationService`.

```cs
var cipher = _cipherRepository.GetByIdAsync(id);
await _authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Update);

// Only update the cipher after the authorization check has passed
cipher.Name = cipherRequest.Name;
await _cipherRepository.UpdateAsync(cipher);
```

:::danger

Do **not** use the request object as the authorization input. It has been provided by the user and
is not a trusted source of authorization.

:::

## Source 34: deep-dives/authorization.md > Authorization > See also

Section: Authorization > See also

- [Authorization ADR][adr]

[adr]: ../adr/0022-server-authorization.md
[resource-based-auth]:
  https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-8.0
