Source file: architecture/0022-server-authorization.md
Section: 0022 - Authorization > Considered options > Third-party solution

Section: 0022 - Authorization > Considered options > Third-party solution

Including but not limited to:

- [OpenFGA](https://openfga.dev), an open-source implementation of Google's
  [Zanzibar authorization system](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/)
  (used in Google Docs).
- [Casbin](https://casbin.org/), an open-source authorization library supporting a variety of
  different models.

Each has its own domain-specific language (DSL) used to define authorization rules as well as a
storage layer to store access information about the users and objects in the application. The
storage is generally a separate database to the Bitwarden database and must be kept up-to-date with
users' roles and relationships in Bitwarden.

#### Advantages

- The DSLs appear to be a flexible and robust way to define an authorization model.
- Support for complex permission structures.
- Reduces load on the Bitwarden database, designed for high performance.
- Single source of truth, strongly separated from our application logic.

#### Disadvantages

- Vendor lock-in for a core part of our architecture.
- New concepts and a DSL unfamiliar to most developers - would probably require a single team to
  become experts in this and maintain it for all teams, which does not work well with our team
  structure.
- Very costly to implement in terms of engineering resources, particularly for developers, BRE and
  SRE.
- Risk of the authorization data store becoming out of step with the main Bitwarden database.
- May be over-engineered for our current requirements and scale.
