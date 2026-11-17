Source file: architecture/0022-server-authorization.md
Section: 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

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
