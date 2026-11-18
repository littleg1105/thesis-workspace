# Passages for story KC-RP-001

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: AbstractIdentityProvider.java:143 > AbstractIdentityProvider.java:143

### code search hit (pattern: 'tokenExchange|exchangeToken|token_exchange')
File: server-spi-private/src/main/java/org/keycloak/broker/provider/AbstractIdentityProvider.java:143
```
public Response exchangeTokenExpired(UriInfo uriInfo, ClientModel authorizedClient, UserSessionModel tokenUserSession, UserModel tokenSubject) {
```

## Source 2: Constants.java:193 > Constants.java:193

### code search hit (pattern: 'azp|azpClaim|assertedParty')
File: server-spi-private/src/main/java/org/keycloak/models/Constants.java:193
```
// attribute name used in apps to mark that it is an admin console and its azp is allowed
```

## Source 3: Constants.java:216 > Constants.java:216

### code search hit (pattern: 'tokenExchange|exchangeToken|token_exchange')
File: server-spi-private/src/main/java/org/keycloak/models/Constants.java:216
```
public static final String TOKEN_EXCHANGE_SUBJECT_CLIENT = "token_exchange_subject_client";
```

## Source 4: Constants.java:216 > Constants.java:216

### code search hit (pattern: 'token_exchange')
File: server-spi-private/src/main/java/org/keycloak/models/Constants.java:216
```
public static final String TOKEN_EXCHANGE_SUBJECT_CLIENT = "token_exchange_subject_client";
```

## Source 5: Details.java:71 > Details.java:71

### code search hit (pattern: 'token_exchange')
File: server-spi-private/src/main/java/org/keycloak/events/Details.java:71
```
String TOKEN_EXCHANGE_REVOKED_CLIENTS = "token_exchange_revoked_clients";
```

## Source 6: EventOptions.java:36 > EventOptions.java:36

### code search hit (pattern: 'token_exchange')
File: quarkus/config-api/src/main/java/org/keycloak/config/EventOptions.java:36
```
"execute_actions", "execute_action_token", "client_info", "client_register", "client_update", "client_delete", "client_initiated_account_linking", "token_exchange",
```

## Source 7: ExchangeExternalToken.java:33 > ExchangeExternalToken.java:33

### code search hit (pattern: 'tokenExchange|exchangeToken|token_exchange')
File: server-spi-private/src/main/java/org/keycloak/broker/provider/ExchangeExternalToken.java:33
```
BrokeredIdentityContext exchangeExternal(TokenExchangeProvider tokenExchangeProvider, TokenExchangeContext tokenExchangeContext);
```

## Source 8: client-registration.md > Example using Java Client Registration API

Section: Example using Java Client Registration API

The Client Registration Java API makes it easy to use the Client
Registration Service using Java. To use include the dependency
`org.keycloak:keycloak-client-registration-api:>VERSION<` from Maven.

For full instructions on using the Client Registration refer to the
JavaDocs. Below is an example of creating a client. You need to replace
`eyJhbGciOiJSUz…` with a proper initial access token or bearer token.

``` java
String token = "eyJhbGciOiJSUz...";

ClientRepresentation client = new ClientRepresentation();
client.setClientId(CLIENT_ID);

ClientRegistration reg = ClientRegistration.create()
    .url("http://localhost:8080", "myrealm")
    .build();

reg.auth(Auth.token(token));

client = reg.create(client);

String registrationAccessToken = client.getRegistrationAccessToken();
```

## Source 9: jwt-authorization-grant.md > How to get a valid token for JWT Authorization Grant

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

## Source 10: jwt-authorization-grant.md > How to get a valid token for JWT Authorization Grant

Section: How to get a valid token for JWT Authorization Grant

The JWT Authorization Grant feature needs a previous JWT assertion in
order to be exchanged for an access token. We can call the external
OpenID Connect Provider (OP) `domaina`, the one that is represented in
Keycloak via the Identity Provider. And we can call the
Keycloak server that receives the JWT authorization grant
`domainb`. The `domaina` should somehow issue a JWT that is a valid
assertion for `domainb`.

If `domaina` is a server different to Keycloak, we don’t know how
that initial JWT is obtained. But note that the specification enforces
some processing of the assertion to be valid and return the access
token. The way the client gets or generates such a JWT assertion in
`domaina` depends completely on `domaina` server and client.

In case the external identity provider is another Keycloak server
or realm, Standard Token Exchange can be used to obtain such a token
(see <@links.securingapps id="token-exchange"
anchor="_standard-token-exchange" /> for more information). When both
sides are Keycloak realms, the idea can be summarized in two basic
points:

1.  For `domaina`, `domainb` is an audience that can be restricted via
    token exchange.

2.  For `domainb`, `domaina` is an Identity Provider that is used to
    validate the assertion. The user in `domainb` is also a valid user
    previously linked to `domaina` via the identity provider.

For example, if `domaina` is a Keycloak realm, the following
configuration is available to use Token Exchange to obtain the JWT
assertion:

1.  Create a client that represents `domainb`. This client can be the
    same client configured in `domainb` for the identity provider
    access.

- **Client ID**: <http://localhost:8080/realms/domainb> (issuer for
      `domainb`).

- **Name**: domainb

<figure>
      <img src="jwt-authorization-grant-oidc-client-domaina.png"
      alt="Client that represents domainb in domaina" />
      <figcaption aria-hidden="true">Client that represents domainb in
      domaina</figcaption>
      </figure>

<!-- -->

## Source 11: partials-available-endpoints.md > Available Endpoints

Section: Available Endpoints

As a fully-compliant OpenID Connect Provider implementation,
Keycloak exposes a set of endpoints that applications and services
can use to authenticate and authorize their users.

This section describes some of the key endpoints that your application
and service should use when interacting with Keycloak.

## Source 12: token-exchange.md > Legacy token exchange > External token to internal token exchange

Section: Legacy token exchange > External token to internal token exchange

You can trust and exchange external tokens minted by external identity
providers for internal tokens. This can be used to bridge between realms
or just to trust tokens from your social provider. It works similarly to
an identity provider browser login in that a new user is imported into
your realm if it doesn’t exist.

> [!NOTE]
> The current limitation on external token exchanges is that if the
> external token maps to an existing user an exchange will not be
> allowed unless the existing user already has an account link to the
> external identity provider.

When the exchange is complete, a user session will be created within the
realm, and you will receive an access and or refresh token depending on
the `requested_token_type` parameter value. You should note that this
new user session will remain active until it times out or until you call
the logout endpoint of the realm passing this new access token.

These types of changes required a configured identity provider in the
Admin Console.

> [!NOTE]
> SAML identity providers are not supported at this time. Twitter tokens
> cannot be exchanged either.

> [!WARNING]
> External to internal Token Exchange will be replaced by
> <a href="#_standard-token-exchange" class="cross-reference">Standard
> Token Exchange V2</a> and \<@links.securingapps
> id="jwt-authorization-grant" /\>. Following the idea presented in the
> current draft specification [OAuth Identity and Authorization Chaining
> Across
> Domains](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-identity-chaining-06),
> the final access token will be obtained performing two requests: a
> standard token exchange in the external identity server to get a valid
> JWT assertion; a JWT Authorization Grant to finally request an access
> token in the internal {project_name} realm. The JWT Authorization
> grant can be eventually used directly to exchange your external tokens
> as long as they are JWT tokens, which conforms to all the requirements
> specified for the JWT Authorization Grant.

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

## Source 14: token-exchange.md > Legacy token exchange > Impersonation > Making the request

Section: Legacy token exchange > Impersonation > Making the request

Make the request as described in other chapters except additionally
specify the `requested_subject` parameter. The value of this parameter
must be a username or user id.

``` bash
curl -X POST \
    -d "client_id=starting-client" \
    -d "client_secret=the client secret" \
    --data-urlencode "grant_type=urn:ietf:params:oauth:grant-type:token-exchange" \
    -d "subject_token=...." \
    --data-urlencode "requested_token_type=urn:ietf:params:oauth:token-type:access_token" \
    -d "audience=target-client" \
    -d "requested_subject=wburke" \
    http://localhost:8080{kc_realms_path}/myrealm/protocol/openid-connect/token
```

## Source 15: token-exchange.md > Legacy token exchange > Internal token to internal token exchange > Making the request

Section: Legacy token exchange > Internal token to internal token exchange > Making the request

When your client is exchanging an existing token for a token targeting
another client, you use the `audience` parameter. This parameter must be
the client identifier for the target client that you configured in the
Admin Console.

``` bash
curl -X POST \
    -d "client_id=starting-client" \
    -d "client_secret=the client secret" \
    --data-urlencode "grant_type=urn:ietf:params:oauth:grant-type:token-exchange" \
    -d "subject_token=...." \
    --data-urlencode "requested_token_type=urn:ietf:params:oauth:token-type:refresh_token" \
    -d "audience=target-client" \
    http://localhost:8080{kc_realms_path}/myrealm/protocol/openid-connect/token
```

The `subject_token` parameter must be an access token for the target
realm. If your `requested_token_type` parameter is a refresh token type,
then the response will contain both an access token, refresh token, and
expiration. Here’s an example JSON response you get back from this call.

When the `audience` parameter is not set, the value of the parameter
defaults to the client making the token exchange request.

Unlike with confidential clients, public clients are not allowed to
perform token exchanges using tokens from other clients. If you are
passing a `subject_token`, the (confidential) client that was issued the
token should either match the client making the request or, if issued to
a different client, the client making the request should be among the
audiences set to the token.

If you are explicitly setting a target `audience` (with a client
different from the client making the request), you should also make sure
that the `token-exchange` scope permission is configured for the client
set to the `audience` parameter to allow the client making the request
to successfully complete the exchange.

``` json
{
   "access_token" : "....",
   "refresh_token" : "....",
   "expires_in" : 3600
}
```

## Source 16: token-exchange.md > Standard token exchange > Comparison of standard token exchange and legacy token exchange

Section: Standard token exchange > Comparison of standard token exchange and legacy token exchange

While the preceding sections fully detail standard and legacy token
exchange, the following is an overall summary that compares the two
token exchange methods.

| Capability | Standard token exchange V2 | Legacy token exchange V1 |
|----|----|----|
| **Internal-internal token exchange** | Supported. Implemented as per RFC 8693 | Preview support. Loose implementation of RFC 8693. It is recommended to use V2 instead |
| **Allowed `subject_token_type`** | Access token type only | Access token type only for internal-internal, JWT for external-internal scenarios |
| **Allowed `requested_token_type`** | Access token (default), Refresh token, ID token | Access token, Refresh token (default), SAML 2.0 assertion |
| **Behavior of `scope` parameter** | Aligned with other grants. Scope parameter means requesting optional scopes of the client, which sent the token exchange request | Scope parameter based on the scopes of the "target" client specified by audience parameter. Downscoping support only |
| **Behavior of `audience` parameter** | Support for more values as per the specification. It can be used to narrow down the available audiences and keep only the requested audiences. Effectively downscoping the token per the required target audience | Support for single audience value. Token effectively issued to the client requested by the audience parameter and using the scopes of that client |
| **Public clients** | Not available. Downscoping implemented by V1 can be replaced by refresh token grant | Available only to exchange token of the client itself. Effectively downscoping support only |
| **Consents** | Allowed for clients with `Consent` `required` as long as the user is already granted consent | Not allowed for clients with **Consent required** |
| **Authorization** | Verification that the requester client must be in the audience of the `subject_token`. Integration with client policies. No Fine-grained admin permissions | Based on fine-grained admin permissions version 1 |
| **Revocation chain** | Not available for access tokens. Available for refresh tokens | Not available for access nor refresh tokens |
| **Delegation per RFC 8693** | Not supported yet | Not supported |
| **Resource parameter per RFC 8693** | Not supported yet | Not supported |
| **Federated token exchange** | Not implemented yet | Implemented as a preview |
| **Subject impersonation (including direct naked impersonation)** | Not implemented yet | Implemented as a preview |

## Source 17: token-exchange.md > Standard token exchange > Request and response parameters

Section: Standard token exchange > Request and response parameters

class="cross-reference">scopes and audiences</a>. Omitting this parameter means that only the [Default client scopes]({adminguide_link}#_client_scopes) are effectively used.

audience  
*OPTIONAL.* Audience specifies `client_id` of the client, which is
supposed to be used as the token audience. In
<a href="#_standard-token-exchange-flow" class="cross-reference">the
example above</a>, it could be `target-client`. Multiple values of this
parameter are allowed, which means that you want the token to contain
multiple audiences to be used by `requester-client` in multiple
different services. For example
`audience=target-client1&audience=target-client2` can be used in the
request. More details in
<a href="#_standard-token-exchange-scope" class="cross-reference">the
section about scopes and audiences</a>.

A successful response is returned in the JSON format. It contains
similar parameters such as the response from other grants. The following
are some token exchange specifics of the more notable parameters:

access_token  
The requested access token. Note that if request specified
`requested_token_type=urn:ietf:params:oauth:token-type:id_token`, this
parameter may actually contain the ID token instead of access token.
This behavior is per [the token exchange
specification](https://datatracker.ietf.org/doc/html/rfc8693#section-2.2.1).

refresh_token  
The refresh token. It is included just if
`requested_token_type=urn:ietf:params:oauth:token-type:refresh_token` is
used and the client has enabled issuing refresh tokens from the token
exchange

issued_token_type  
The issued requested token type. Same value as `requested_token_type`
used in the request.

token_type  
Usually `Bearer` if issued token type was access token or refresh token.
In case of ID token requested, the value is `N_A`

## Source 18: token-exchange.md > Standard token exchange > Token exchange - Additional details

Section: Standard token exchange > Token exchange - Additional details

sends the request with `scope=some-confidential-scope`. In this example, it can be useful to create a client policy condition with combined conditions for `client-scope`, `grant-type` and `client-roles`. <!-- -->

- Requesting a refresh token is allowed only if the client has the
  switch **Allow refresh token in Standard Token Exchange** set to a
  value other than `No` (the default value). The switch is available in
  the Admin Console in the **Advanced** tab of the OIDC client in the
  **OpenID Connect Compatibility Modes** section. The other available
  value of the switch is **Same session**, which means that the refresh
  token is allowed only if the refresh token can use the same user
  session as the subject token. If that subject token is coming from a
  [Transient session]({adminguide_link}#_transient-session) or from an
  [Offline session]({adminguide_link}#_offline-access), the requesting
  refresh token will not be allowed. Similarly it will not be allowed to
  request an offline token (using `scope=offline_access`).

<figure>
<img src="token-exchange-switch-refresh.png"
alt="Enabling refresh token in Token Exchange" />
<figcaption aria-hidden="true">Enabling refresh token in Token
Exchange</figcaption>
</figure>

- Token exchange never creates a new [user
  session]({adminguide_link}#managing-user-sessions). In case that
  `requested_token_type` is a refresh token, it may eventually create a
  new client session in the user session for the requester client (if
  the client session was not yet created).

<!-- -->

- {project_name} Token exchange does not yet have support for the
  `resource` parameter.

<!-- -->

- The token exchange specification mentions the concepts of
  [impersonation and
  delegation](https://datatracker.ietf.org/doc/html/rfc8693#name-delegation-vs-impersonation).
  {project_name} has support for the impersonation use case, but not yet
  for the delegation use case.

## Source 19: token-exchange.md > Standard token exchange > Token exchange - Additional details > Revocation

Section: Standard token exchange > Token exchange - Additional details > Revocation

Assuming that there is a subject token `access-token1` issued to the
client `initial-client`, here are some considerations related to token
revocation:

- For the case when the `access-token1` was exchanged to the
  `access-token2` of the client `requester-client`, the revocation of
  the `access-token1` will not revoke `access-token2`. Supporting of a
  "revocation chain" for access tokens would mean quite an overhead. So
  considering this, the administrator must ensure that access tokens are
  short-lived and are revoked automatically after some time.

<!-- -->

- For the case when `access-token1` was exchanged to `refresh-token2` of
  client `requester-client`, we try to support revocation chain. This
  means that:

  - Revocation of `access-token1` will revoke also `refresh-token2`.
    Moreover this will remove the client session of the client
    `requester-client` from the user session and hence all refresh
    tokens of `requester-client` in this user session will be
    effectively revoked

  - In case that `refresh-token2` and it’s related access token was used
    for the further token exchange to different client, then revocation
    of `access-token1` will revoke those subsequent token exchanges as
    well. In other words, the whole "chain" of exchanged tokens is going
    to be revoked.

  - Note that the access token should be valid when the revocation
    endpoint is invoked. If you do not have a valid access token when
    the original `access-token1` has expired, you can potentially use
    another access token issued to same client in the same user session.
    The exchanged tokens such as `refresh-token2` and others from the
    "chain" should be revoked.

## Source 20: token-exchange.md > Standard token exchange > Token exchange flow

Section: Standard token exchange > Token exchange flow

Consider this typical token exchange flow:

1.  The user authenticates with the use of the {project_name} SSO to the
    client application `initial-client`. The token is issued to the
    `initial-client`.

2.  The client `initial-client` may need to use the REST service
    `requester-client`, which requires authentication. So the
    `initial-client` sends the access token from step 1 to the
    `requester-client` with the use of the token

3.  To serve the request, the `requester-client` may need to call
    another service `target-client`. However it may be unable to use the
    token sent to it from `initial-client`. For example:

    <div>

    - The token has insufficient permissions or scopes.

    - The `target-client` is not specified as the token audience; the
      token was intended to be used to invoke `requester-client`.

    - The token has too many permissions; therefore, the
      `requester-client` may not want to share it with the
      `target-client`.

    </div>

    Any of these situations could be the reason to invoke the token
    exchange. The `requester-client` may need to send the token exchange
    request to the {project_name} server and use the original token from
    step 1 as the *subject token* and exchange it for another token
    *requested token*.

4.  The *requested token* is returned to `requester-client`. This token
    can now be sent to the `target-client`.

5.  The `target-client` can fulfill the request and return the response
    to the `requester-client`. The `requester-client` can then follow
    and return the response to the request from step 2.

<figure>
<img src="token-exchange-example-flow.dio.svg"
alt="Token Exchange Example Flow" />
<figcaption aria-hidden="true">Token Exchange Example Flow</figcaption>
</figure>

Many other use-cases exist for token exchange, but the preceding example
is the most typical.
