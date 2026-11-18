# Passages for story KC-RP-003

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: Details.java:54 > Details.java:54

### code search hit (pattern: 'remember_me')
File: server-spi-private/src/main/java/org/keycloak/events/Details.java:54
Source code, not documentation. Lines 51 to 57 of the file. The search found line 54.
Line 23 starts the enclosing block: public interface Details {
```
51:     String UPDATED_FIRST_NAME = PREF_UPDATED + "first_name";
52:     String PREVIOUS_LAST_NAME = PREF_PREVIOUS + "last_name";
53:     String UPDATED_LAST_NAME = PREF_UPDATED + "last_name";
54:     String REMEMBER_ME = "remember_me";
55:     String TOKEN_ID = "token_id";
56:     String TOKEN_TYPE = "token_type";
57:     String TOKEN_ISSUED_FOR = "token_issued_for";
```

## Source 2: Details.java:54 > Details.java:54

### code search hit (pattern: 'remember_me')
File: server-spi-private/src/main/java/org/keycloak/events/Details.java:54
```
String REMEMBER_ME = "remember_me";
```

## Source 3: EventOptions.java:33 > EventOptions.java:33

### code search hit (pattern: 'reset_password')
File: quarkus/config-api/src/main/java/org/keycloak/config/EventOptions.java:33
```
"verify_email", "verify_profile", "grant_consent", "update_consent", "revoke_grant", "send_verify_email", "send_reset_password", "send_identity_provider_link",
```

## Source 4: IdentityBrokerStateTestHelpers.java:638 > IdentityBrokerStateTestHelpers.java:638

### code search hit (pattern: 'rememberMe')
File: server-spi-private/src/test/java/org/keycloak/broker/provider/util/IdentityBrokerStateTestHelpers.java:638
```
public void setRememberMe(boolean rememberMe) {
```

## Source 5: RealmExpiration.java:44 > RealmExpiration.java:44

### code search hit (pattern: 'remember_me')
File: server-spi-private/src/main/java/org/keycloak/models/utils/RealmExpiration.java:44
Source code, not documentation. Lines 41 to 47 of the file. The search found line 44.
Line 34 starts the enclosing block: public record RealmExpiration(int lifespan,
```
41:     /**
42:      * Returns the lifespan for a regular session.
43:      *
44:      * @param rememberMe If the session has remember_me enabled.
45:      * @return The computed lifespan for a regular session, in seconds.
46:      */
47:     public int getLifespan(boolean rememberMe) {
```

## Source 6: RealmExpiration.java:44 > RealmExpiration.java:44

### code search hit (pattern: 'remember_me')
File: server-spi-private/src/main/java/org/keycloak/models/utils/RealmExpiration.java:44
```
* @param rememberMe If the session has remember_me enabled.
```

## Source 7: RealmExpiration.java:54 > RealmExpiration.java:54

### code search hit (pattern: 'remember_me')
File: server-spi-private/src/main/java/org/keycloak/models/utils/RealmExpiration.java:54
Source code, not documentation. Lines 51 to 57 of the file. The search found line 54.
Line 34 starts the enclosing block: public record RealmExpiration(int lifespan,
```
51:     /**
52:      * Returns the max-idle for a regular session.
53:      *
54:      * @param rememberMe If the session has remember_me enabled.
55:      * @return The computed max-idle for a regular session, in seconds.
56:      */
57:     public int getMaxIdle(boolean rememberMe) {
```

## Source 8: RealmExpiration.java:54 > RealmExpiration.java:54

### code search hit (pattern: 'remember_me')
File: server-spi-private/src/main/java/org/keycloak/models/utils/RealmExpiration.java:54
```
* @param rememberMe If the session has remember_me enabled.
```

## Source 9: client-registration.md > Authentication > Initial Access Token

Section: Authentication > Initial Access Token

The recommended approach to registering new clients is by using initial
access tokens. An initial access token can only be used to create
clients and has a configurable expiration as well as a configurable
limit on how many clients can be created.

An initial access token can be created through the admin console. To
create a new initial access token first select the realm in the admin
console, then click on `Client` in the menu on the left, followed by
`Initial` `access` `token` in the tabs displayed in the page.

You will now be able to see any existing initial access tokens. If you
have access you can delete tokens that are no longer required. You can
only retrieve the value of the token when you are creating it. To create
a new token click on `Create`. You can now optionally add how long the
token should be valid, also how many clients can be created using the
token. After you click on `Save` the token value is displayed.

It is important that you copy/paste this token now as you won’t be able
to retrieve it later. If you forget to copy/paste it, then delete the
token and create another one.

The token value is used as a standard bearer token when invoking the
Client Registration Services, by adding it to the Authorization header
in the request. For example:

    Authorization: bearer eyJhbGciOiJSUz...

## Source 10: jwt-authorization-grant.md > Examples

Section: Examples

to validate the signature. ``` json
{"alg":"ES256", "kid":"2AOACLJmd5dQ8HPrDxwpkS-83yBhrzaLWSny9wmnYcY"}
```

{project_name} will validate the request and assertion. If everything is
correct, the response will contain an access token ready to be used.

``` json
{
  "access_token":"eyJhbG[...redacted...].eyJleH[...redacted...].RFnNEv[...redacted...]",
  "expires_in":300,
  "refresh_expires_in":0,
  "token_type":"Bearer",
  "not-before-policy":0,
  "scope":"email profile"
}
```

> [!NOTE]
> Following the spec recommendation, the JWT Authorization Grant never
> issues a refresh token and a [transient
> session]({adminguide_link}#_transient-session) is always created. The
> access token can be used normally in {project_name} through the
> introspection, user-info or any other endpoint. It will be valid until
> expired or explicitly revoked by the revocation endpoint.

## Source 11: oidc-layers.md > Recommendations

Section: Recommendations

This section describes some recommendations when securing your
applications with Keycloak.

## Source 12: oidc-layers.md > Supported Grant Types

Section: Supported Grant Types

This section describes the different grant types available to relaying
parties.

## Source 13: oidc-layers.md > Supported Grant Types > Authorization code

Section: Supported Grant Types > Authorization code

The Authorization Code flow redirects the user agent to Keycloak.
Once the user has successfully authenticated with Keycloak, an
Authorization Code is created and the user agent is redirected back to
the application. The application then uses the authorization code along
with its credentials to obtain an Access Token, Refresh Token and ID
Token from Keycloak.

The flow is targeted towards web applications, but is also recommended
for native applications, including mobile applications, where it is
possible to embed a user agent.

For more details refer to the [Authorization Code
Flow](https://openid.net/specs/openid-connect-core-1_0.html#CodeFlowAuth)
in the OpenID Connect specification.

## Source 14: oidc-layers.md > Supported Grant Types > Implicit

Section: Supported Grant Types > Implicit

The Implicit flow works similarly to the Authorization Code flow, but
instead of returning an Authorization Code, the Access Token and ID
Token is returned. This approach reduces the need for the extra
invocation to exchange the Authorization Code for an Access Token.
However, it does not include a Refresh Token. This results in the need
to permit Access Tokens with a long expiration; however, that approach
is not practical because it is very hard to invalidate these tokens.
Alternatively, you can require a new redirect to obtain a new Access
Token once the initial Access Token has expired. The Implicit flow is
useful if the application only wants to authenticate the user and deals
with logout itself.

You can instead use a Hybrid flow where both the Access Token and an
Authorization Code are returned.

One thing to note is that both the Implicit flow and Hybrid flow have
potential security risks as the Access Token may be leaked through web
server logs and browser history. You can somewhat mitigate this problem
by using short expiration for Access Tokens.

For more details, see the [Implicit
Flow](https://openid.net/specs/openid-connect-core-1_0.html#ImplicitFlowAuth)
in the OpenID Connect specification.

Per current [Best Current Practice for OAuth 2.0 Security (RFC
9700)](https://datatracker.ietf.org/doc/html/rfc9700#name-implicit-grant),
this flow SHOULD NOT be used. This flow is removed from the future
[OAuth 2.1
specification](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-13).

## Source 15: oidc-layers.md > Supported Grant Types > Resource Owner Password Credentials

Section: Supported Grant Types > Resource Owner Password Credentials

Resource Owner Password Credentials, referred to as Direct Grant in
Keycloak, allows exchanging user credentials for tokens. Per
current [Best Current Practice for OAuth 2.0 Security (RFC
9700)](https://datatracker.ietf.org/doc/html/rfc9700#name-resource-owner-password-cre),
this flow MUST NOT be used, preferring alternative methods such as
<a href="#Device Authorization Grant" class="cross-reference">Device
Authorization Grant</a> or
<a href="#Authorization code" class="cross-reference">Authorization
code</a>.

The limitations of using this flow include:

- User credentials are exposed to the application

- Applications need login pages

- Application needs to be aware of the authentication scheme

- Changes to authentication flow requires changes to application

- No support for identity brokering or social login

- Flows are not supported (user self-registration, required actions, and
  so on.)

Security concerns with this flow include:

- Involving more than Keycloak in handling of credentials

- Increased vulnerable surface area where credential leaks can happen

- Creating an ecosystem where users trust another application for
  entering their credentials and not Keycloak

For a client to be permitted to use the Resource Owner Password
Credentials grant, the client has to have the `Direct` `Access` `Grants`
`Enabled` option enabled.

This flow is not included in OpenID Connect, but is a part of the OAuth
2.0 specification. It is removed from the future [OAuth 2.1
specification](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-13).

For more details, see the [Resource Owner Password Credentials
Grant](https://datatracker.ietf.org/doc/html/rfc6749#section-4.3)
chapter in the OAuth 2.0 specification.

## Source 16: oidc-layers.md > Supported Grant Types > Resource Owner Password Credentials > Example using CURL

Section: Supported Grant Types > Resource Owner Password Credentials > Example using CURL

The following example shows how to obtain an access token for a user in
the realm `master` with username `user` and password `password`. The
example is using the confidential client `myclient`:

``` bash
curl \
  -d "client_id=myclient" \
  -d "client_secret=40cc097b-2a57-4c17-b36a-8fdf3fc2d578" \
  -d "username=user" \
  -d "password=password" \
  -d "grant_type=password" \
  "http://localhost:8080{kc_realms_path}/master/protocol/openid-connect/token"
```

## Source 17: server-hostname.md > Background - server endpoints

Section: Background - server endpoints

Keycloak exposes several endpoints, each with a different purpose.
They are typically used for communication among applications or for
managing the server. We recognize 3 main endpoint groups:

- Frontend

- Backend

- Administration

If you want to work with either of these endpoints, you need to set the
base URL. The base URL consists of a several parts:

- a scheme (e.g. https protocol)

- a hostname (e.g. example.keycloak.org)

- a port (e.g. 8443)

- a path (e.g. /auth)

The base URL for each group has an important impact on how tokens are
issued and validated, on how links are created for actions that require
the user to be redirected to Keycloak (for example, when resetting
password through email links), and, most importantly, how applications
will discover these endpoints when fetching the OpenID Connect Discovery
Document from `realms/{realm-name}/.well-known/openid-configuration`.

## Source 18: server-hostname.md > Background - server endpoints > Backend

Section: Background - server endpoints > Backend

The backend endpoints are those accessible through a public domain or
through a private network. They’re related to direct backend
communication between Keycloak and a client (an application
secured by Keycloak). Such communication might be over a local
network, avoiding a reverse proxy. Examples of the endpoints that belong
to this group are the authorization endpoint, token and token
introspection endpoint, userinfo endpoint, JWKS URI endpoint, etc.

The default value of `hostname-backchannel-dynamic` option is `false`,
which means that the backchannel URLs are same as the frontchannel URLs.
Dynamic resolution of backchannel URLs from incoming request headers can
be enabled by setting the following options:

bin/kc.sh start --hostname https://my.keycloak.org --hostname-backchannel-dynamic true

Note that `hostname` option must be set to a URL. For more information,
refer to the
<a href="#Validations" class="cross-reference">Validations</a> section
below.

## Source 19: server-hostname.md > Background - server endpoints > Frontend

Section: Background - server endpoints > Frontend

Users and applications use the frontend URL to access Keycloak
through a front channel. The front channel is a publicly accessible
communication channel. For example browser-based flows (accessing the
login page, clicking on the link to reset a password or binding the
tokens) can be considered as frontchannel requests.

In order to make Keycloak accessible via the frontend URL, you
need to set the `hostname` option:

bin/kc.sh start --hostname my.keycloak.org

## Source 20: server-hostname.md > Defining specific parts of the hostname option

Section: Defining specific parts of the hostname option

As demonstrated in the previous example, the scheme and port are not
explicitly required. In such cases, Keycloak automatically handles
these aspects. For instance, the server would be accessible at
[`https://my.keycloak.org:8443`](https://my.keycloak.org:8443) in the
given example. However, a reverse proxy will typically expose
Keycloak at the default ports, e.g. `443`. In that case it’s
desirable to specify the full URL in the `hostname` option rather than
keeping the parts of the URL dynamic. The server can then be started
with:

bin/kc.sh start --hostname https://my.keycloak.org

Similarly, your reverse proxy might expose Keycloak at a different
context path. It is possible to configure Keycloak to reflect that
via the `hostname` and `hostname-admin` options. See the following
example:

bin/kc.sh start --hostname https://my.keycloak.org:123/auth

## Source 21: server-hostname.md > The importance of setting the hostname option

Section: The importance of setting the hostname option

By default, Keycloak mandates the configuration of the `hostname`
option and does not dynamically resolve URLs. This is a security
measure.

Keycloak freely discloses its own URLs, for instance through the
OIDC Discovery endpoint, or as part of the password reset link in an
email. If the hostname was dynamically interpreted from a hostname
header, it could provide a potential attacker with an opportunity to
manipulate a URL in the email, redirect a user to the attacker’s fake
domain, and steal sensitive data such as action tokens, passwords, etc.

By explicitly setting the `hostname` option, we avoid a situation where
tokens could be issued by a fraudulent issuer. The server can be started
with an explicit hostname using the following command:

bin/kc.sh start --hostname my.keycloak.org

> [!NOTE]
> The examples start the Keycloak instance in production mode,
> which requires a public certificate and private key in order to secure
> communications. For more information, refer to the <@links.server
> id="configuration-production"/>.

## Source 22: server-hostname.md > Using a reverse proxy

Section: Using a reverse proxy

When a proxy is forwarding http or reencrypted TLS requests, the
`proxy-headers` option should be set. Depending on the hostname
settings, some or all of the URL, may be dynamically determined.

> [!WARNING]
> If either `forwarded` or `xforwarded` is selected, make sure your
> reverse proxy properly sets and overwrites the `Forwarded` or
> `X-Forwarded-*` headers respectively. To set these headers, consult
> the documentation for your reverse proxy. Misconfiguration will leave
> Keycloak exposed to security vulnerabilities.

## Source 23: server-hostname.md > Using a reverse proxy > Fixed URLs

Section: Using a reverse proxy > Fixed URLs

The `proxy-headers` is still relevant even when the `hostname` is set to
a full URL as the headers are used to determine the origin of the
request. For example:

bin/kc.sh start --hostname https://my.keycloak.org --proxy-headers xforwarded

In this case, while nothing is dynamically resolved from the
X-Forwarded-* headers, the X-Forwarded-* headers are used to determine
the correct origin of the request.

## Source 24: server-hostname.md > Using a reverse proxy > Fully dynamic URLs.

Section: Using a reverse proxy > Fully dynamic URLs.

For example if your reverse proxy correctly sets the Forwarded header,
and you don’t want to hardcode the hostname, Keycloak can
accommodate this. You simply need to initiate the server as follows:

bin/kc.sh start --hostname-strict false --proxy-headers forwarded

With this configuration, the server respects the value set by the
Forwarded header. This also implies that all endpoints are dynamically
resolved.

## Source 25: server-hostname.md > Using a reverse proxy > Partially dynamic URLs

Section: Using a reverse proxy > Partially dynamic URLs

The `proxy-headers` option can be also used to resolve the URL partially
dynamically when the `hostname` option is not specified as a full URL.
For example:

bin/kc.sh start --hostname my.keycloak.org --proxy-headers xforwarded

In this case, scheme, and port are resolved dynamically from
X-Forwarded-* headers, while hostname is statically defined as
`my.keycloak.org`.

## Source 26: server-hostname.md > Using edge TLS termination

Section: Using edge TLS termination

As you can observe, the HTTPS protocol is the default choice, adhering
to Keycloak’s commitment to security best practices. However,
Keycloak also provides the flexibility for users to opt for HTTP
if necessary. This can be achieved simply by specifying the HTTP
listener, consult the Configuring TLS for details.
With an edge TLS-termination proxy you can start the server as follows:

bin/kc.sh start --hostname https://my.keycloak.org --http-enabled true

The result of this configuration is that you can continue to access
Keycloak at [`https://my.keycloak.org`](https://my.keycloak.org)
via HTTPS, while the proxy interacts with the instance using HTTP and
port `8080`.

## Source 27: server-hostname.md > Utilizing an internal URL for communication among clients

Section: Utilizing an internal URL for communication among clients

Keycloak has the capability to offer a separate URL for
backchannel requests, enabling internal communication while maintaining
the use of a public URL for frontchannel requests. Moreover, the
backchannel is dynamically resolved based on incoming headers. Consider
the following example:

bin/kc.sh start --hostname https://my.keycloak.org --hostname-backchannel-dynamic true

In this manner, your applications, referred to as clients, can connect
with Keycloak through your local network, while the server remains
publicly accessible at
[`https://my.keycloak.org`](https://my.keycloak.org).

## Source 28: specifications.md > OAuth

Section: OAuth

| Specification | Statu | **Conformity** | Comments |
|----|----|----|----|
| [The OAuth 2.0 Authorization Framework (RFC 6749)](https://datatracker.ietf.org/doc/html/rfc6749) | Supporte |  |  |
| [The OAuth 2.1 Authorization Framework](https://www.ietf.org/archive/id/draft-ietf-oauth-v2-1-13.html) (Draft) | Supporte |  |  |
| [The OAuth 2.0 Authorization Framework: Bearer Token Usage (RFC 6750)](https://tools.ietf.org/html/rfc6750) | Supporte |  |  |
| [OAuth 2.0 Token Introspection (RFC 7662)](https://tools.ietf.org/html/rfc7662) | Supporte |  |  |
| [OAuth 2.0 Token Revocation (RFC 7009)](https://tools.ietf.org/html/rfc7009) | Supporte |  |  |
| [Proof Key for Code Exchange by OAuth Public Clients (RFC 7636)](https://datatracker.ietf.org/doc/html/rfc7636) | Supporte |  |  |
| [OAuth 2.0 Dynamic Client Registration Protocol (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591) | Supporte |  |  |
| [OAuth 2.0 Dynamic Client Registration Management Protocol (RFC 7592)](https://datatracker.ietf.org/doc/html/rfc7592) | Supporte |  |  |
| [OAuth 2.0 Mutual-TLS Client Authentication and Certificate-Bound Access Tokens (RFC 8705)](https://datatracker.ietf.org/doc/html/rfc8705) | Supporte |  |  |
| [OAuth 2.0 Pushed Authorization Requests (RFC 9126)](https://datatracker.ietf.org/doc/html/rfc9126) | Supporte |  |  |
| [Assertion Framework for OAuth 2.0 Client Authentication and Authorization Grants (RFC 7521)](https://datatracker.ietf.org/doc/html/rfc7521) | Supporte |  |  |
| [JSON Web Token (JWT) Profile for OAuth 2.0 Client Authentication and Authorization Grants (RFC 7523)](https://datatracker.ietf.org/doc/html/rfc7523) | Supporte |  |  |
| [OAuth 2.0 Authorization Server Metadata (RFC 8414)](https://datatracker.ietf.org/doc/html/rfc8414) | Supporte |  |  |
| [OAuth 2.0 Device Authorization Grant (RFC 8628)](https://datatracker.ietf.org/doc/html/rfc8628) | Supporte |  |  |
| [OAuth 2.0 Token Exchange (RFC 8693)](https://datatracker.ietf.org/doc/html/rfc8693) | Supported (see comments) |  | Token exchange V2 only supports the internal to internal use-case, so the specification is only partially supported now.

## Source 29: token-exchange.md > Legacy token exchange > How token exchange works > Form parameters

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
