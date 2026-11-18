# Passages for story KC-RP-002

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: AlternativeLookupProvider.java:12 > AlternativeLookupProvider.java:12

### code search hit (pattern: 'issuer')
File: server-spi-private/src/main/java/org/keycloak/cache/AlternativeLookupProvider.java:12
```
IdentityProviderModel lookupIdentityProviderFromIssuer(KeycloakSession session, String issuerUrl);
```

## Source 2: ExchangeExternalToken.java:32 > ExchangeExternalToken.java:32

### code search hit (pattern: 'issuer')
File: server-spi-private/src/main/java/org/keycloak/broker/provider/ExchangeExternalToken.java:32
```
boolean isIssuer(String issuer, MultivaluedMap<String, String> params);
```

## Source 3: SdJwtVerificationContext.java:119 > SdJwtVerificationContext.java:119

### code search hit (pattern: 'validateIssuer')
File: core/src/main/java/org/keycloak/sdjwt/SdJwtVerificationContext.java:119
```
validateIssuerSignedJwt(issuerVerifyingKeys);
```

## Source 4: TracingAttributes.java:40 > TracingAttributes.java:40

### code search hit (pattern: 'issuer')
File: server-spi-private/src/main/java/org/keycloak/tracing/TracingAttributes.java:40
```
AttributeKey<String> TOKEN_ISSUER = AttributeKey.stringKey(KC_TOKEN_PREFIX + "issuer");
```

## Source 5: client-registration.md > Authentication

Section: Authentication

To invoke the Client Registration Services you usually need a token. The
token can be a bearer token, an initial access token or a registration
access token. There is an alternative to register new client without any
token as well, but then you need to configure Client Registration
Policies (see below).

## Source 6: jwt-authorization-grant.md > Configuration

Section: Configuration

Identity Provider configuration for JWT Authorization Grant</figcaption> </figure> Besides the previous specific options, both identity provider types need
some basic configuration related to assertion and signature validation. - **Issuer**: Issuer for the assertion. Required.

- **Use JWKS URL**: Whether a JWKS endpoint URL is used to obtain the
  keys that will validate the assertion signature. If disabled, the keys
  should be provider manually by the administrator. The recommended
  value is On.

- **JWKS URL**: The URL for downloading the signing keys. Required if
  **Use JWKS URL** is enabled.

- **Validating public key id**: Fixed `kid` for validating assertion
  signatures. This option can be left empty to just validate the
  signature with the configured public key. This option can only be
  specified if **Use JWKS URL** is disabled and the validating key is
  defined as a fixed key in PEM format.

- **Validating public key**: The public key in PEM or JWKS format that
  must be used to verify external IdP signatures. Required if **Use JWKS
  URL** is disabled.

> [!WARNING]
> When JWT Authorization Grant is configured with the OIDC Identity
> provider, the signatures on the JWT tokens sent to the token endpoint
> are always validated. The OIDC identity provider option **Validate
> Signatures** is ignored for the JWT Authorization Grant as it is used
> just for validation of the signatures on the tokens retrieved from the
> OIDC identity provider during authentication of the users with this
> OIDC identity provider.

## Source 7: jwt-authorization-grant.md > General

way there is a link between the external and the internal user ID. The exact processing that Keycloak performs over the assertion is
the following (check the mentioned RFCs for more details about what
requirements are needed in the assertion JWT):

1.  The requester client should be configured to allow JWT authorization
    grants.

2.  The claim `iss` (issuer) should identify the the Identity Provider
    (**issuer** configuration option).

3.  The Identity Provider should be configured to allow JWT
    authorization grants and the client should be configured to allow
    exchanging grants with this IdP.

4.  The claim `sub` (subject) should identify the user in
    Keycloak. As commented, the `sub` claim needs to be the ID of
    the user in the external provider. The user in Keycloak should
    be linked to the Identity Provider. The linking information will
    finally locate the user in Keycloak.

5.  The claim `aud` (audience) should identify the Keycloak server
    (issuer or token endpoint URL).

6.  The claim `exp` (expiration) should be present and validated.

7.  Other claims like `nbf` (not before), `iat` (issued at) and `jti`
    (JWT ID) can be present and should be validated in that case.

8.  The JWT should be signed and its signature should be verified with
    the keys associated to the identity provider in Keycloak.

## Source 8: jwt-authorization-grant.md > How to get a valid token for JWT Authorization Grant

Section: How to get a valid token for JWT Authorization Grant

(issuer of `domainb`). ``` bash
POST /realms/domaina/protocol/openid-connect/token
Content-Type: application/x-www-form-urlencoded
Accept: application/json

client_id=clienta&
client_secret=XXXXX&
grant_type=urn:ietf:params:oauth:grant-type:token-exchange&
subject_token_type=urn:ietf:params:oauth:token-type:access_token&
requested_token_type=urn:ietf:params:oauth:token-type:access_token&
scope=access-domainb&
audience=http://localhost:8080/realms/domainb&
subject_token=$SUBJECT_TOKEN
```

The resulting token will be a valid token for JWT Authorization Grant in
`domainb`. So another client defined for `domainb` can send a JWT
Authorization Grant with that assertion.

``` bash
POST /realms/domainb/protocol/openid-connect/token
Content-Type: application/x-www-form-urlencoded
Accept: application/json

client_id=clientb&
client_secret=YYYYYY&
grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer&
scope=scope1 scope2
assertion=$ASSERTION_TOKEN
```

## Source 9: mcp-authz-server.md > Setup > For MCP 2025-06-18 and 2025-11-25 > Token Audience Binding and Validation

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

## Source 10: oidc-layers.md > Financial-grade API (FAPI) Support > TLS considerations

Section: Financial-grade API (FAPI) Support > TLS considerations

As confidential information is being exchanged, all interactions shall
be encrypted with TLS (HTTPS). Moreover, there are some requirements in
the FAPI specification for the cipher suites and TLS protocol versions
used. To match these requirements, you can consider configure allowed
ciphers. This configuration can be done by setting the `https-protocols`
and `https-cipher-suites` options. {project_name} uses `TLSv1.3` by
default and hence it is possibly not needed to change the default
settings. However it may be needed to adjust ciphers if you need to fall
back to lower TLS version for some reason. For more details, see
[Configuring TLS](https://www.keycloak.org/server/enabletls) {section}.

</div>

## Source 11: token-exchange.md > Legacy token exchange > External token to internal token exchange > Making the request

Section: Legacy token exchange > External token to internal token exchange > Making the request

The `subject_token_type` must either be
`urn:ietf:params:oauth:token-type:access_token` or
`urn:ietf:params:oauth:token-type:jwt`. If the type is
`urn:ietf:params:oauth:token-type:access_token` you specify the
`subject_issuer` parameter and it must be the alias of the configured
identity provider. If the type is
`urn:ietf:params:oauth:token-type:jwt`, the provider will be matched via
the `iss` (issuer) claim within the JWT which must be the alias of the
provider, or a registered issuer within the provider’s configuration.

For validation, if the token is an access token, the provider’s user
info service will be invoked to validate the token. A successful call
will mean that the access token is valid. If the subject token is a JWT
and if the provider has signature validation enabled, that will be
attempted, otherwise, it will default to also invoking on the user info
service to validate the token.

By default, the internal token minted will use the calling client to
determine what’s in the token using the protocol mappers defined for the
calling client. Alternatively, you can specify a different target client
using the `audience` parameter.

``` bash
curl -X POST \
    -d "client_id=starting-client" \
    -d "client_secret=the client secret" \
    --data-urlencode "grant_type=urn:ietf:params:oauth:grant-type:token-exchange" \
    -d "subject_token=...." \
    -d "subject_issuer=myOidcProvider" \
    --data-urlencode "subject_token_type=urn:ietf:params:oauth:token-type:access_token" \
    -d "audience=target-client" \
    http://localhost:8080{kc_realms_path}/myrealm/protocol/openid-connect/token
```

If your `requested_token_type` parameter is a refresh token type, then
the response will contain both an access token, refresh token, and
expiration. Here’s an example JSON response you get back from this call.

``` json
{
   "access_token" : "....",
   "refresh_token" : "....",
   "expires_in" : 3600
}
```

## Source 12: token-exchange.md > Legacy token exchange > How token exchange works > Form parameters

Section: Legacy token exchange > How token exchange works > Form parameters

and `urn:ietf:params:oauth:token-type:id_token` audience  
*OPTIONAL.* This parameter specifies the target client you want the new
token minted for.

requested_issuer  
*OPTIONAL.* This parameter specifies that the client wants a token
minted by an external provider. It must be the alias of an `Identity`
`Provider` configured within the realm.

requested_subject  
*OPTIONAL.* This specifies a username or user id if your client wants to
impersonate a different user.

scope  
*OPTIONAL.* This parameter represents the target set of OAuth and OpenID
Connect scopes the client is requesting. Returned scope is the Cartesian
product of scope parameter and access token scope.

> [!NOTE]
> We currently only support OpenID Connect and OAuth exchanges. Support
> for SAML based clients and identity providers may be added in the
> future depending on user demand.

## Source 13: token-exchange.md > Legacy token exchange > How token exchange works > Form parameters

Section: Legacy token exchange > How token exchange works > Form parameters

client_id  
*REQUIRED MAYBE.* This parameter is required for clients using form
parameters for authentication. If you are using Basic Auth, a client JWT
token, or client cert authentication, then do not specify this
parameter.

client_secret  
*REQUIRED MAYBE*. This parameter is required for clients using form
parameters for authentication and using a client secret as a credential.
Do not specify this parameter if client invocations in your realm are
authenticated by a different means.

grant_type  
*REQUIRED.* The value of the parameter must be
`urn:ietf:params:oauth:grant-type:token-exchange`.

subject_token  
*OPTIONAL.* A security token that represents the identity of the party
on behalf of whom the request is being made. It is required if you are
exchanging an existing token for a new one.

subject_issuer  
*OPTIONAL.* Identifies the issuer of the `subject_token`. It can be left
blank if the token comes from the current realm or if the issuer can be
determined from the `subject_token_type`. Otherwise it is required to be
specified. Valid values are the alias of an `Identity` `Provider`
configured for your realm. Or an issuer claim identifier configured by a
specific `Identity` `Provider`.

subject_token_type  
*OPTIONAL.* This parameter is the type of the token passed with the
`subject_token` parameter. This defaults to
`urn:ietf:params:oauth:token-type:access_token` if the `subject_token`
comes from the realm and is an access token. If it is an external token,
this parameter may or may not have to be specified depending on the
requirements of the `subject_issuer`.

requested_token_type  
*OPTIONAL.* This parameter represents the type of token the client wants
to exchange for. Currently only oauth and OpenID Connect token types are
supported. The default value for this depends on whether it is
`urn:ietf:params:oauth:token-type:refresh_token` in which case you will
be returned both an access token and refresh token within the response.
Other appropriate values are
`urn:ietf:params:oauth:token-type:access_token` and
`urn:ietf:params:oauth:token-type:id_token`

audience  
*OPTIONAL.* This parameter specifies the target client you want the new
token minted for.

## Source 14: token-exchange.md > Legacy token exchange > How token exchange works > Responses from a token exchange request

Section: Legacy token exchange > How token exchange works > Responses from a token exchange request

A successful response from an exchange invocation will return the HTTP
200 response code with a content type that depends on the
`requested-token-type` and `requested_issuer` the client asks for. OAuth
requested token types will return a JSON document as described in the
[OAuth Token
Exchange](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-token-exchange-16)
specification.

``` json
{
   "access_token" : ".....",
   "refresh_token" : ".....",
   "expires_in" : "...."
 }
```

Clients requesting a refresh token will get back both an access and
refresh token in the response. Clients requesting only access token type
will only get an access token in the response. Expiration information
may or may not be included for clients requesting an external issuer
through the `requested_issuer` parameter.

Error responses generally fall under the 400 HTTP response code
category, but other error status codes may be returned depending on the
severity of the error. Error responses may include content depending on
the `requested_issuer`. OAuth based exchanges may return a JSON document
as follows:

``` json
{
   "error" : "...."
   "error_description" : "...."
}
```

Additional error claims may be returned depending on the exchange type.
For example, OAuth Identity Providers may include an additional
`account-link-url` claim if the user does not have a link to an identity
provider. This link can be used for a client initiated link request.

> [!NOTE]
> Token exchange setup requires knowledge of fine grain admin
> permissions (See the [{adminguide_name}]({adminguide_link}) for more
> information). You will need to grant clients permission to exchange.
> This is discussed more later in this chapter.

The rest of this chapter discusses the setup requirements and provides
examples for different exchange scenarios. For simplicity’s sake, let’s
call a token minted by the current realm as an *internal* token and a
token minted by an external realm or identity provider as an *external*
token.

## Source 15: token-exchange.md > Legacy token exchange > Internal token to external token exchange > Making the request

Section: Legacy token exchange > Internal token to external token exchange > Making the request

When your client is exchanging an existing internal token to an external
one, you provide the `requested_issuer` parameter. The parameter must be
the alias of a configured identity provider.

``` bash
curl -X POST \
    -d "client_id=starting-client" \
    -d "client_secret=the client secret" \
    --data-urlencode "grant_type=urn:ietf:params:oauth:grant-type:token-exchange" \
    -d "subject_token=...." \
    --data-urlencode "requested_token_type=urn:ietf:params:oauth:token-type:access_token" \
    -d "requested_issuer=google" \
    http://localhost:8080{kc_realms_path}/myrealm/protocol/openid-connect/token
```

The `subject_token` parameter must be an access token for the target
realm. The `requested_token_type` parameter must be
`urn:ietf:params:oauth:token-type:access_token` or left blank. No other
requested token type is supported at this time. Here’s an example of a
successful JSON response you get back from this call.

``` json
{
   "access_token" : "....",
   "expires_in" : 3600
   "account-link-url" : "https://...."
}
```

If the external identity provider is not linked for whatever reason, you
will get an HTTP 400 response code with this JSON document:

``` json
{
   "error" : "....",
   "error_description" : "..."
   "account-link-url" : "https://...."
}
```

The `error` claim will be either `token_expired` or `not_linked`. The
`account-link-url` claim is provided so that the client can perform
[Client Initiated Account Linking]({developerguide_link}). Most, if not
all, providers require linking through browser OAuth protocol. With the
`account-link-url` just add a `redirect_uri` query parameter to it and
you can forward browsers to perform the link.

## Source 16: token-exchange.md > Standard token exchange

Section: Standard token exchange

Standard token exchange in Keycloak implements the [Token exchange
specification](https://datatracker.ietf.org/doc/html/rfc8693). It allows
client application to exchange an existing Keycloak token created
for a specific client for a new token issued to the client that
triggered the token exchange request. Both clients must be in the same
realm.
