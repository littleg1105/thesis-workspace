\<#import "/templates/guide.adoc" as tmpl\> \<#import
"/templates/links.adoc" as links\>

\<@tmpl.guide title="Securing applications and services with OpenID
Connect" priority=20 summary="Use OpenID Connect with {project_name} to
secure applications and services."\>

\<#include "partials/oidc/available-endpoints.adoc" /\>

<div class="included"
path="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/extracted_docs/keycloak/securing-apps/partials/oidc/supported-grant-types.adoc">

# Supported Grant Types

This section describes the different grant types available to relaying
parties.

## Authorization code

The Authorization Code flow redirects the user agent to {project_name}.
Once the user has successfully authenticated with {project_name}, an
Authorization Code is created and the user agent is redirected back to
the application. The application then uses the authorization code along
with its credentials to obtain an Access Token, Refresh Token and ID
Token from {project_name}.

The flow is targeted towards web applications, but is also recommended
for native applications, including mobile applications, where it is
possible to embed a user agent.

For more details refer to the [Authorization Code
Flow](https://openid.net/specs/openid-connect-core-1_0.html#CodeFlowAuth)
in the OpenID Connect specification.

## Implicit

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

## Resource Owner Password Credentials

Resource Owner Password Credentials, referred to as Direct Grant in
{project_name}, allows exchanging user credentials for tokens. Per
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

- Involving more than {project_name} in handling of credentials

- Increased vulnerable surface area where credential leaks can happen

- Creating an ecosystem where users trust another application for
  entering their credentials and not {project_name}

For a client to be permitted to use the Resource Owner Password
Credentials grant, the client has to have the `Direct` `Access` `Grants`
`Enabled` option enabled.

This flow is not included in OpenID Connect, but is a part of the OAuth
2.0 specification. It is removed from the future [OAuth 2.1
specification](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-13).

For more details, see the [Resource Owner Password Credentials
Grant](https://datatracker.ietf.org/doc/html/rfc6749#section-4.3)
chapter in the OAuth 2.0 specification.

### Example using CURL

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

## Client credentials

Client Credentials are used when clients (applications and services)
want to obtain access on behalf of themselves rather than on behalf of a
user. For example, these credentials can be useful for background
services that apply changes to the system in general rather than for a
specific user.

{project_name} provides support for clients to authenticate either with
a secret or with public/private keys.

This flow is not included in OpenID Connect, but is a part of the OAuth
2.0 specification.

For more details, see the [Client Credentials
Grant](https://datatracker.ietf.org/doc/html/rfc6749#section-4.4)
chapter in the OAuth 2.0 specification.

## Device Authorization Grant

Device Authorization Grant is used by clients running on
internet-connected devices that have limited input capabilities or lack
a suitable browser.

1.  The application requests that {project_name} provide a device code
    and a user code.

2.  {project_name} creates a device code and a user code.

3.  {project_name} returns a response including the device code and the
    user code to the application.

4.  The application provides the user with the user code and the
    verification URI. The user accesses a verification URI to be
    authenticated by using another browser.

5.  The application repeatedly polls {project_name} until {project_name}
    completes the user authorization.

6.  If user authentication is complete, the application obtains the
    device code.

7.  The application uses the device code along with its credentials to
    obtain an Access Token, Refresh Token and ID Token from
    {project_name}.

For more details, see the [OAuth 2.0 Device Authorization Grant
specification](https://datatracker.ietf.org/doc/html/rfc8628).

## Client Initiated Backchannel Authentication Grant

Client Initiated Backchannel Authentication Grant is used by clients who
want to initiate the authentication flow by communicating with the
OpenID Provider directly without redirect through the user’s browser
like OAuth 2.0’s authorization code grant.

The client requests from {project_name} an auth_req_id that identifies
the authentication request made by the client. {project_name} creates
the auth_req_id.

After receiving this auth_req_id, this client repeatedly needs to poll
{project_name} to obtain an Access Token, Refresh Token, and ID Token
from {project_name} in return for the auth_req_id until the user is
authenticated.

In case that client uses `ping` mode, it does not need to repeatedly
poll the token endpoint, but it can wait for the notification sent by
{project_name} to the specified Client Notification Endpoint. The Client
Notification Endpoint can be configured in the {project_name} Admin
Console. The details of the contract for Client Notification Endpoint
are described in the CIBA specification.

For more details, see [OpenID Connect Client Initiated Backchannel
Authentication Flow
specification](https://openid.net/specs/openid-client-initiated-backchannel-authentication-core-1_0.html).

Also refer to other places of {project_name} documentation such as
<a href="#_backchannel_authentication_endpoint"
class="cross-reference">Backchannel Authentication Endpoint of this
guide</a> and [Client Initiated Backchannel Authentication Grant
section]({adminguide_link}#_client_initiated_backchannel_authentication_grant)
of {adminguide_name}. For the details about FAPI CIBA compliance, see
the
<a href="#_fapi-support" class="cross-reference">FAPI section of this
guide</a>.

</div>

<div class="included"
path="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/extracted_docs/keycloak/securing-apps/partials/oidc/oidc-errors.adoc">

# {project_name} specific errors

{project_name} server can send errors to the client application in the
OIDC authentication response with parameters
`error=temporarily_unavailable` and
`error_description=authentication_expired`. {project_name} sends this
error when a user is authenticated and has an SSO session, but the
authentication session expired in the current browser tab and hence the
{project_name} server cannot automatically do SSO re-authentication of
the user and redirect back to client with a successful response. When a
client application receives this type of error, it is ideal to retry
authentication immediately and send a new OIDC authentication request to
the {project_name} server, which should typically always authenticate
the user due to the SSO session and redirect back. For more details, see
the [{adminguide_name}]({adminguide_link}#_authentication-sessions).

</div>

<div class="included"
path="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/extracted_docs/keycloak/securing-apps/partials/oidc/fapi-support.adoc">

# Financial-grade API (FAPI) Support

{project_name} makes it easier for administrators to make sure that
their clients are compliant with these specifications:

- [Financial-grade API Security Profile 1.0 - Part 1:
  Baseline](https://openid.net/specs/openid-financial-api-part-1-1_0.html)

- [Financial-grade API Security Profile 1.0 - Part 2:
  Advanced](https://openid.net/specs/openid-financial-api-part-2-1_0.html)

- [Financial-grade API: Client Initiated Backchannel Authentication
  Profile](https://openid.net/specs/openid-financial-api-ciba-ID1.html)
  (FAPI CIBA)

- [FAPI 2.0 Security Profile
  (Final)](https://openid.net/specs/fapi-security-profile-2_0-final.html)

- [FAPI 2.0 Message Signing
  (Final)](https://openid.net/specs/fapi-message-signing-2_0-final.html)

This compliance means that the {project_name} server will verify the
requirements for the authorization server, which are mentioned in the
specifications. {project_name} adapters do not have any specific support
for the FAPI, hence the required validations on the client (application)
side may need to be still done manually or through some other
third-party solutions.

## FAPI client profiles

To make sure that your clients are FAPI compliant, you can configure
Client Policies in your realm as described in the
[{adminguide_name}]({adminguide_link}#_client_policies) and link them to
the global client profiles for FAPI support, which are automatically
available in each realm. You can use either `fapi-1-baseline` or
`fapi-1-advanced` profile based on which FAPI profile you need your
clients to conform with. You can use also profiles
`fapi-2-security-profile`, `fapi-2-dpop-security-profile`,
`fapi-2-message-signing` and `fapi-2-dpop-message-signing` for the
compliance with FAPI 2.0 specifications.

In case you want to use [Pushed Authorization Request
(PAR)]({adminguide_link}#_oidc_clients), it is recommended that your
client use both the `fapi-1-baseline` profile and `fapi-1-advanced` for
PAR requests. Specifically, the `fapi-1-baseline` profile contains
`pkce-enforcer` executor, which makes sure that client use PKCE with
secured S256 algorithm. This is not required for FAPI Advanced clients
unless they use PAR requests.

In case you want to use <a href="#_backchannel_authentication_endpoint"
class="cross-reference">CIBA</a> in a FAPI compliant way, make sure that
your clients use both `fapi-1-advanced` and `fapi-ciba` client profiles.
There is a need to use the `fapi-1-advanced` profile, or other client
profile containing the requested executors, as the `fapi-ciba` profile
contains just CIBA-specific executors. When enforcing the requirements
of the FAPI CIBA specification, there is a need for more requirements,
such as enforcement of confidential clients or certificate-bound access
tokens.

## Open Finance Brasil Financial-grade API Security Profile

{project_name} is compliant with the [Open Finance Brasil
Financial-grade API Security Profile 1.0 Implementers Draft
3](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/245760001/EN+Open+Finance+Brasil+Financial-grade+API+Security+Profile+1.0+Implementers+Draft+3).
This one is stricter in some requirements than the
<a href="#_fapi-support" class="cross-reference">FAPI 1 Advanced</a>
specification and hence it may be needed to configure [Client
Policies]({adminguide_link}#_client_policies) in the more strict way to
enforce some of the requirements. Especially:

- If your client does not use PAR, make sure that it uses encrypted OIDC
  request objects. This can be achieved by using a client profile with
  the `secure-request-object` executor configured with `Encryption`
  `Required` enabled.

- Make sure that for JWS, the client uses the `PS256` algorithm. For
  JWE, the client should use the `RSA-OAEP` with `A256GCM`. This may
  need to be set in all the [Client
  Settings]({adminguide_link}#_oidc_clients) where these algorithms are
  applicable.

## Australia Consumer Data Right (CDR) Security Profile

{project_name} is compliant with the [Australia Consumer Data Right
Security
Profile](https://consumerdatastandardsaustralia.github.io/standards/#security-profile).

If you want to apply the Australia CDR security profile, you need to use
`fapi-1-advanced` profile because the Australia CDR security profile is
based on FAPI 1.0 Advanced security profile. If your client also applies
PAR, make sure that client applies RFC 7637 Proof Key for Code Exchange
(PKCE) because the Australia CDR security profile requires that you
apply PKCE when applying PAR. This can be achieved by using a client
profile with the `pkce-enforcer` executor.

## TLS considerations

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

<div class="included"
path="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/extracted_docs/keycloak/securing-apps/partials/oidc/oauth21-support.adoc">

# OAuth 2.1 Support

{project_name} makes it easier for administrators to make sure that
their clients are compliant with these specifications:

- [The OAuth 2.1 Authorization Framework - draft
  specification](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-13)

This compliance means that the {project_name} server will verify the
requirements for the authorization server, which are mentioned in the
specifications. {project_name} adapters do not have any specific support
for the OAuth 2.1, hence the required validations on the client
(application) side may need to be still done manually or through some
other third-party solutions.

## OAuth 2.1 client profiles

To make sure that your clients are OAuth 2.1 compliant, you can
configure Client Policies in your realm as described in the
[{adminguide_name}]({adminguide_link}#_client_policies) and link them to
the global client profiles for OAuth 2.1 support, which are
automatically available in each realm. You can use either
`oauth-2-1-for-confidential-client` profile for confidential clients or
`oauth-2-1-for-public-client` profile for public clients.

> [!NOTE]
> OAuth 2.1 specification is still a draft and it may change in the
> future. Hence the {project_name} built-in OAuth 2.1 client profiles
> can change as well.

> [!NOTE]
> When using OAuth 2.1 profile for public clients, it is recommended to
> use DPoP preview feature as described in the
> [{adminguide_name}]({adminguide_link}#_dpop-bound-tokens) because DPoP
> binds an access token and a refresh token together with the public
> part of a client’s key pair. This binding prevents an attacker from
> using stolen tokens.

</div>

<div class="included"
path="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/extracted_docs/keycloak/securing-apps/partials/oidc/recommendations.adoc">

# Recommendations

This section describes some recommendations when securing your
applications with {project_name}.

## Validating access tokens

If you need to manually validate access tokens issued by {project_name},
you can invoke the <a href="#_token_introspection_endpoint"
class="cross-reference">Introspection Endpoint</a>. The downside to this
approach is that you have to make a network invocation to the
{project_name} server. This can be slow and possibly overload the server
if you have too many validation requests going on at the same time.
{project_name} issued access tokens are [JSON Web Tokens
(JWT)](https://datatracker.ietf.org/doc/html/rfc7519) digitally signed
and encoded using [JSON Web Signature
(JWS)](https://datatracker.ietf.org/doc/html/rfc7515). Because they are
encoded in this way, you can locally validate access tokens using the
public key of the issuing realm. You can either hard code the realm’s
public key in your validation code, or lookup and cache the public key
using the
<a href="#_certificate_endpoint" class="cross-reference">certificate
endpoint</a> with the Key ID (KID) embedded within the JWS. Depending on
what language you code in, many third party libraries exist and they can
help you with JWS validation.

## Redirect URIs

When using the redirect based flows, be sure to use valid redirect uris
for your clients. The redirect uris should be as specific as possible.
This especially applies to client-side (public clients) applications.
Failing to do so could result in:

- Open redirects - this can allow attackers to create spoof links that
  looks like they are coming from your domain

- Unauthorized entry - when users are already authenticated with
  {project_name}, an attacker can use a public client where redirect
  uris have not be configured correctly to gain access by redirecting
  the user without the users knowledge

In production for web applications always use `https` for all redirect
URIs. Do not allow redirects to http.

A few special redirect URIs also exist:

<div id="_installed_applications_url" wrapper="1">

`$$`[`http://127.0.0.1$$`](http://127.0.0.1$$)  

</div>

    This redirect URI is useful for native applications and allows the native application to create a web server on a random port that can be used to obtain the
    authorization code. This redirect uri allows any port. Note that per https://datatracker.ietf.org/doc/html/rfc8252#section-8.3[OAuth 2.0 for Native Apps], the use of
    `localhost` is *not* recommended and the IP literal `127.0.0.1` should be used instead.

<div id="_installed_applications_urn" wrapper="1">

`urn:ietf:wg:oauth:2.0:oob`  

</div>

    If you cannot start a web server in the client (or a browser is not available), you can use the special `urn:ietf:wg:oauth:2.0:oob` redirect uri.
    When this redirect uri is used, {project_name} displays a page with the code in the title and in a box on the page.
    The application can either detect that the browser title has changed, or the user can copy and paste the code manually to the application.
    With this redirect uri, a user can use a different device to obtain a code to paste back to the application.

</div>

\</@tmpl.guide\>
