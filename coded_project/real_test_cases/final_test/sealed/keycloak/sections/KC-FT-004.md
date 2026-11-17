Source file: mcp-authz-server.md
Section: Setup > For MCP 2025-06-18 and 2025-11-25 > Token Audience Binding and Validation

Section: Setup > For MCP 2025-06-18 and 2025-11-25 > Token Audience Binding and Validation

To gain security benefit, the MCP specification requires an access token
to be bound with its audience. In order to do so, the MCP specification
requires the following:

- An MCP client MUST include the `resource` parameter defined in
  [Resource Indicators for OAuth 2.0 (RFC
  8707)](https://datatracker.ietf.org/doc/html/rfc8707) in an
  authorization request and token request. The parameter’s value MUST
  identify an MCP server that the MCP client intends to use the token
  with.

<!-- -->

- An MCP server MUST validate that tokens presented to them were
  specifically issued for their use.

The MCP specification does not describe how to do this binding. One
method for the binding is to set a value of `resource` parameter to an
`aud` claim in an access token. However, {project_name} cannot recognize
`resource` parameter.

The Keycloak community is planning to support Resource Indicators for
OAuth 2.0 (RFC 8707) to {project_name} to make {project_name} recognize
and process the `resource` parameter as the MCP specification expects.
Until this support is completed, you can use OAuth 2.0’s `scope`
parameter instead of the `resource` parameter. To show the binding,
please consider the following situation:

- An MCP server’s URL is `https://example.com/mcp`

- The MCP supports the following three scopes: `mcp:tools`,
  `mcp:prompts` and `mcp:resources`.

- To get an access token for accessing the MCP server, an MCP client
  sends to {project_name} an authorization request whose `resource`
  parameter value is `https://example.com/mcp` and `scope` parameter
  includes any combination of the three scopes.

- We want {project_name} to issue an access token whose `aud` claim’s
  value is MCP server’s URL, namely `https://example.com/mcp`.

To make {project_name} issue such the access token, we could configure
{project_name} as follows:

- Add a client scope `mcp:tools` whose type is `Optional`.

Section: Setup > For MCP 2025-06-18 and 2025-11-25 > Token Audience Binding and Validation

namely `https://example.com/mcp`. To make {project_name} issue such the access token, we could configure
{project_name} as follows: - Add a client scope `mcp:tools` whose type is `Optional`.

- Add to the client scope a new `Audience` mapper whose `Included`
  `Custom` `Audience` field is `https://example.com/mcp`.

- Add a client scope `mcp:prompts` whose type is `Optional`.

- Add to the client scope a new `Audience` mapper whose `Included`
  `Custom` `Audience` field is `https://example.com/mcp`.

- Add a client scope `mcp:resources` whose type is `Optional`.

- Add to the client scope a new `Audience` mapper whose `Included`
  `Custom` `Audience` field is `https://example.com/mcp`.

Please not that the client scope’s `Included` `Custom` `Audience` field
needs to be the same as the authorization request’s `resource` parameter
value and the MCP server’s URL.

With the configuration, if the MCP client send to {project_name} an
authorization request whose `resource` parameter value is
`https://example.com/mcp` and `scope` parameter includes
`mcp:resources`, `mcp:tools` and `mcp:prompts`, {project_name} can issue
the following access token:

``` json
{
  ...
  "aud": "https://example.com/mcp",
  "scope": "mcp:resources mcp:tools mcp:prompts"
  ...
}
```
