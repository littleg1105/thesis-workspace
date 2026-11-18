# Passages for story KC-RP-004

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: AbstractAdvancedBrokerTest.java:179 > AbstractAdvancedBrokerTest.java:179

### code search hit (pattern: 'TokenStorage')
File: testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/broker/AbstractAdvancedBrokerTest.java:179
```
* Refers to in old test suite: org.keycloak.testsuite.broker.AbstractKeycloakIdentityProviderTest#testTokenStorageAndRetrievalByApplication
```

## Source 2: AbstractAuthOptionsCmd.java:15 > AbstractAuthOptionsCmd.java:15

### code search hit (pattern: 'external.*token|idp.*token|federated.*token')
File: integration/client-cli/admin-cli/src/main/java/org/keycloak/client/registration/cli/commands/AbstractAuthOptionsCmd.java:15
```
this.externalToken = token;
```

## Source 3: AbstractIdentityProvider.java:177 > AbstractIdentityProvider.java:177

### code search hit (pattern: 'external.*token|idp.*token|federated.*token')
File: server-spi-private/src/main/java/org/keycloak/broker/provider/AbstractIdentityProvider.java:177
```
// Could be the case during external-internal token exchange
```

## Source 4: EventOptions.java:36 > EventOptions.java:36

### code search hit (pattern: 'token.*expiry|token.*ttl|token.*cleanup|token.*purge|token.*delete')
File: quarkus/config-api/src/main/java/org/keycloak/config/EventOptions.java:36
```
"execute_actions", "execute_action_token", "client_info", "client_register", "client_update", "client_delete", "client_initiated_account_linking", "token_exchange",
```

## Source 5: KcOidcFirstBrokerLoginTest.java:154 > KcOidcFirstBrokerLoginTest.java:154

### code search hit (pattern: 'ExternalIdpToken')
File: testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/broker/KcOidcFirstBrokerLoginTest.java:154
```
public void testRefreshTokenFetchExternalIdpTokenSuccess() {
```

## Source 6: KcOidcFirstBrokerLoginTest.java:174 > KcOidcFirstBrokerLoginTest.java:174

### code search hit (pattern: 'ExternalIdpToken')
File: testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/broker/KcOidcFirstBrokerLoginTest.java:174
```
org.keycloak.testsuite.util.oauth.AccessTokenResponse externalTokens = oauth.doFetchExternalIdpToken(bc.getIDPAlias(), internalTokens.getAccessToken());
```

## Source 7: KcOidcFirstBrokerLoginTest.java:191 > KcOidcFirstBrokerLoginTest.java:191

### code search hit (pattern: 'ExternalIdpToken')
File: testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/broker/KcOidcFirstBrokerLoginTest.java:191
```
org.keycloak.testsuite.util.oauth.AccessTokenResponse externalTokens2 = oauth.doFetchExternalIdpToken(bc.getIDPAlias(), internalTokens.getAccessToken());
```

## Source 8: linked-accounts.spec.ts:61 > linked-accounts.spec.ts:61

### code search hit (pattern: 'external.*token|idp.*token|federated.*token')
File: js/apps/account-ui/test/account-security/linked-accounts.spec.ts:61
```
tokenUrl: `${SERVER_URL}/realms/${externalTestBed.realm}/protocol/openid-connect/token`,
```

## Source 9: mod-auth-mellon.md > Configuring mod_auth_mellon with Keycloak

Section: Configuring mod_auth_mellon with Keycloak

There are two hosts involved:

- The host on which Keycloak is running, which will be referred to
  as \$idp_host because Keycloak is a SAML identity provider
  (IdP).

<!-- -->

- The host on which the web application is running, which will be
  referred to as \$sp_host. In SAML an application using an IdP is
  called a service provider (SP).

All of the following steps need to performed on \$sp_host with root
privileges.

## Source 10: mod-auth-mellon.md > Configuring mod_auth_mellon with Keycloak > Installing the packages

Section: Configuring mod_auth_mellon with Keycloak > Installing the packages

To install the necessary packages, you will need:

- Apache Web Server (httpd)

- Mellon SAML SP add-on module for Apache

- Tools to create X509 certificates

To install the necessary packages, run this command:

    yum install httpd mod_auth_mellon mod_ssl openssl

## Source 11: partials-sp_element.md > SP element

Section: SP element

Here is the explanation of the SP element attributes:

``` xml

<SP entityID="sp"
    sslPolicy="ssl"
    nameIDPolicyFormat="format"
    forceAuthentication="true"
    isPassive="false"
    keepDOMAssertion="true"
    autodetectBearerOnly="false">
...
</SP>
```

entityID  
This is the identifier for this client. The IdP needs this value to
determine who the client is that is communicating with it. This setting
is *REQUIRED*.

sslPolicy  
This is the SSL policy the adapter will enforce. Valid values are:
`ALL`, `EXTERNAL`, and `NONE`. For `ALL`, all requests must come in via
HTTPS. For `EXTERNAL`, only non-private IP addresses must come over the
wire via HTTPS. For `NONE`, no requests are required to come over via
HTTPS. This setting is *OPTIONAL*. Default value is `EXTERNAL`.

nameIDPolicyFormat  
SAML clients can request a specific NameID Subject format. Fill in this
value if you want a specific format. It must be a standard SAML format
identifier: `urn:oasis:names:tc:SAML:2.0:nameid-format:transient`. This
setting is *OPTIONAL*. By default, no special format is requested.

forceAuthentication  
SAML clients can request that a user is re-authenticated even if they
are already logged in at the IdP. Set this to `true` to enable. This
setting is *OPTIONAL*. Default value is `false`.

isPassive  
SAML clients can request that a user is never asked to authenticate even
if they are not logged in at the IdP. Set this to `true` if you want
this. Do not use together with `forceAuthentication` as they are
opposite. This setting is *OPTIONAL*. Default value is `false`.

turnOffChangeSessionIdOnLogin  
The session ID is changed by default on a successful login on some
platforms to plug a security attack vector. Change this to `true` to
disable this. It is recommended you do not turn it off. Default value is
`false`.

## Source 12: partials-sp_element.md > SP element

Section: SP element

The session ID is changed by default on a successful login on some platforms to plug a security attack vector. Change this to `true` to disable this. It is recommended you do not turn it off. Default value is `false`.

autodetectBearerOnly  
This should be set to *true* if your application serves both a web
application and web services (for example SOAP or REST). It allows you
to redirect unauthenticated users of the web application to the
Keycloak login page, but send an HTTP `401` status code to
unauthenticated SOAP or REST clients instead as they would not
understand a redirect to the login page. Keycloak auto-detects
SOAP or REST clients based on typical headers like `X-Requested-With`,
`SOAPAction` or `Accept`. The default value is *false*.

logoutPage  
This sets the page to display after logout. If the page is a full URL,
such as
[`http://web.example.com/logout.html`](http://web.example.com/logout.html),
the user is redirected after logout to that page using the HTTP `302`
status code. If a link without scheme part is specified, such as
`/logout.jsp`, the page is displayed after logout, *regardless of
whether it lies in a protected area according to `security-constraint`
declarations in web.xml*, and the page is resolved relative to the
deployment context root.

keepDOMAssertion  
This attribute should be set to *true* to make the adapter store the DOM
representation of the assertion in its original form inside the
`SamlPrincipal` associated to the request. The assertion document can be
retrieved using the method `getAssertionDocument` inside the principal.
This is specially useful when re-playing a signed assertion. The
returned document is the one that was generated parsing the SAML
response received by the Keycloak server. This setting is
*OPTIONAL* and its default value is *false* (the document is not saved
inside the principal).

## Source 13: saml-galleon-layers-detailed-config.md > General

This {section} contains the detailed list of elements for the
`keycloak-saml.xml` configuration file used by the Keycloak SAML
Galleon feature pack.

## Source 14: saml-galleon-layers-detailed-config.md > IDP AllowedClockSkew sub element

Section: IDP AllowedClockSkew sub element

The `AllowedClockSkew` optional sub element defines the allowed clock
skew between IDP and SP. The default value is 0.

``` xml
<AllowedClockSkew unit="MILLISECONDS">3500</AllowedClockSkew>
```

unit  
It is possible to define the time unit attached to the value for this
element. Allowed values are MICROSECONDS, MILLISECONDS, MINUTES,
NANOSECONDS and SECONDS. This is *OPTIONAL*. The default value is
`SECONDS`.

## Source 15: saml-galleon-layers-detailed-config.md > IDP Element

Section: IDP Element

Everything in the IDP element describes the settings for the identity
provider (authentication server) the SP is communicating with.

``` xml
<IDP entityID="idp"
     signaturesRequired="true"
     signatureAlgorithm="RSA_SHA1"
     signatureCanonicalizationMethod="http://www.w3.org/2001/10/xml-exc-c14n#">
...
</IDP>
```

Here are the attribute config options you can specify within the `IDP`
element declaration.

entityID  
This is the issuer ID of the IDP. This setting is *REQUIRED*.

signaturesRequired  
If set to `true`, the client adapter will sign every document it sends
to the IDP. Also, the client will expect that the IDP will be signing
any documents sent to it. This switch sets the default for all request
and response types, but you will see later that you have some fine grain
control over this. This setting is *OPTIONAL* and will default to
`false`.

signatureAlgorithm  
This is the signature algorithm that the IDP expects signed documents to
use. Allowed values are: `RSA_SHA1`, `RSA_SHA256`, `RSA_SHA512`, and
`DSA_SHA1`. This setting is *OPTIONAL* and defaults to `RSA_SHA256`.
Note that `SHA1` based algorithms are deprecated and can be removed in
the future. We recommend the use of some more secure algorithm instead
of `*_SHA1`. Also, with `*_SHA1` algorithms, verifying signatures do not
work if the SAML server (usually Keycloak) runs on Java 17 or
higher.

signatureCanonicalizationMethod  
This is the signature canonicalization method that the IDP expects
signed documents to use. This setting is *OPTIONAL*. The default value
is `http://www.w3.org/2001/10/xml-exc-c14n#` and should be good for most
IDPs.

metadataUrl  
The URL used to retrieve the IDP metadata, currently this is only used
to pick up signing and encryption keys periodically which allow cycling
of these keys on the IDP without manual changes on the SP side.

## Source 16: saml-galleon-layers-detailed-config.md > IDP Keys sub element

Section: IDP Keys sub element

The Keys sub element of IDP is only used to define the certificate or
public key to use to verify documents signed by the IDP. It is defined
in the same way as the
<a href="#_saml-sp-keys" class="cross-reference">SP’s Keys element</a>.
But again, you only have to define one certificate or public key
reference. Note that, if both IDP and SP are realized by Keycloak
server and adapter, respectively, there is no need to specify the keys
for signature validation, see below.

<div id="_sp-idp-keys-automatic" wrapper="1">

It is possible to configure SP to obtain public keys for IDP signature
validation from published certificates automatically, provided both SP
and IDP are implemented by Keycloak. This is done by removing all
declarations of signature validation keys in Keys sub element. If the
Keys sub element would then remain empty, it can be omitted completely.
The keys are then automatically obtained by SP from SAML descriptor,
location of which is derived from SAML endpoint URL specified in the
<a href="#_sp-idp-singlesignonservice" class="cross-reference">IDP
SingleSignOnService sub element</a>. Settings of the HTTP client that is
used for SAML descriptor retrieval usually needs no additional
configuration, however it can be configured in the
<a href="#_sp-idp-httpclient" class="cross-reference">IDP HttpClient sub
element</a>.

</div>

It is also possible to specify multiple keys for signature verification.
This is done by declaring multiple Key elements within Keys sub element
that have `signing` attribute set to `true`. This is useful for example
in situation when the IDP signing keys are rotated: There is usually a
transition period when new SAML protocol messages and assertions are
signed with the new key but those signed by previous key should still be
accepted.

It is not possible to configure Keycloak to both obtain the keys
for signature verification automatically and define additional static
signature verification keys.

``` xml
       <IDP entityID="idp">
            ...
            <Keys>
                <Key signing="true">
                    <KeyStore resource="/WEB-INF/keystore.jks" password="store123">
                        <Certificate alias="demo"/>
                    </KeyStore>
                </Key>
            </Keys>
        </IDP>
```

## Source 17: saml-galleon-layers-detailed-config.md > IDP SingleSignOnService sub element

Section: IDP SingleSignOnService sub element

The `SingleSignOnService` sub element defines the login SAML endpoint of
the IDP. The client adapter will send requests to the IDP formatted via
the settings within this element when it wants to log in.

``` xml

<SingleSignOnService signRequest="true"
                     validateResponseSignature="true"
                     requestBinding="post"
                     bindingUrl="url"/>
```

Here are the config attributes you can define on this element:

signRequest  
Should the client sign authn requests? This setting is *OPTIONAL*.
Defaults to whatever the IDP `signaturesRequired` element value is.

validateResponseSignature  
Should the client expect the IDP to sign the assertion response document
sent back from an authn request? This setting *OPTIONAL*. Defaults to
whatever the IDP `signaturesRequired` element value is.

requestBinding  
This is the SAML binding type used for communicating with the IDP. This
setting is *OPTIONAL*. The default value is `POST`, but you can set it
to `REDIRECT` as well.

responseBinding  
SAML allows the client to request what binding type it wants authn
responses to use. The values of this can be `POST` or `REDIRECT`. This
setting is *OPTIONAL*. The default is that the client will not request a
specific binding type for responses.

assertionConsumerServiceUrl  
URL of the assertion consumer service (ACS) where the IDP login service
should send responses to. This setting is *OPTIONAL*. By default it is
unset, relying on the configuration in the IdP. When set, it must end in
`/saml`, for example `http://sp.domain.com/my/endpoint/for/saml`. The
value of this property is sent in `AssertionConsumerServiceURL`
attribute of SAML `AuthnRequest` message. This property is typically
accompanied by the `responseBinding` attribute.

bindingUrl  
This is the URL for the IDP login service that the client will send
requests to. This setting is *REQUIRED*.

## Source 18: saml-galleon-layers-detailed-config.md > Service Provider keys and key elements

Section: Service Provider keys and key elements

If the IdP requires that the client application (or SP) sign all of its
requests and/or if the IdP will encrypt assertions, you must define the
keys used to do this. For client-signed documents you must define both
the private and public key or certificate that is used to sign
documents. For encryption, you only have to define the private key that
is used to decrypt it.

There are two ways to describe your keys. They can be stored within a
Java KeyStore or you can copy/paste the keys directly within
`keycloak-saml.xml` in the PEM format.

``` xml

        <Keys>
            <Key signing="true" >
               ...
            </Key>
        </Keys>
```

The `Key` element has two optional attributes `signing` and
`encryption`. When set to true these tell the adapter what the key will
be used for. If both attributes are set to true, then the key will be
used for both signing documents and decrypting encrypted assertions. You
must set at least one of these attributes to true.

## Source 19: server-caching.md > Configuring caches > Cache types and defaults

Section: Configuring caches > Cache types and defaults

10000 entries per node which reduces the overall memory usage of {project_name} for larger installations. The internal caches will run with only a single owner for each cache entry. <div> <div class="title"> Offline user sessions </div>

As an OpenID Connect Provider, the server is capable of authenticating
users and issuing offline tokens. When issuing an offline token after
successful authentication, the server creates an offline user session
and offline client session.

</div>

The following caches are used to store offline sessions:

- offlineSessions

- offlineClientSessions

Like the user and client sessions caches, the offline user and client
session caches are limited to 10000 entries per node by default. Items
which are evicted from the memory will be loaded on-demand from the
database when needed.

<div>

<div class="title">

Password brute force detection

</div>

The `loginFailures` distributed cache is used to track data about failed
login attempts. This cache is needed for the Brute Force Protection
feature to work in a multi-node {project_name} setup.

</div>

<div>

<div class="title">

Action tokens

</div>

Action tokens are used for scenarios when a user needs to confirm an
action asynchronously, for example in the emails sent by the forgot
password flow. The `actionTokens` distributed cache is used to track
metadata about action tokens.

</div>

> [!TIP]
> You can see the applied Infinispan configuration in the logs by
> configuring
> `--log-level=info,org.keycloak.connections.infinispan.DefaultInfinispanConnectionProviderFactory:debug`.

## Source 20: server-caching.md > Configuring caches > Cache types and defaults

Section: Configuring caches > Cache types and defaults

to authenticate. They are automatically destroyed once the authentication process completes or due to reaching their expiration time. </div> The `authenticationSessions` distributed cache is used to store
authentication sessions and any other data associated with it during the
authentication process.

By relying on a distributable cache, authentication sessions are
available to any node in the cluster so that users can be redirected to
any node without losing their authentication state. However,
production-ready deployments should always consider session affinity and
favor redirecting users to the node where their sessions were initially
created. By doing that, you are going to avoid unnecessary state
transfer between nodes and improve CPU, memory, and network utilization.

<div>

<div class="title">

User sessions

</div>

Once the user is authenticated, a user session is created. The user
session tracks your active users and their state so that they can
seamlessly authenticate to any application without being asked for their
credentials again. For each application, the user authenticates with a
client session, so that the server can track the applications the user
is authenticated with and their state on a per-application basis.

</div>

User and client sessions are automatically destroyed whenever the user
performs a logout, the client performs a token revocation, or due to
reaching their expiration time.

The session data are stored in the database by default and loaded
on-demand to the following caches:

- `sessions`

- `clientSessions`

By relying on a distributable cache, cached user and client sessions are
available to any node in the cluster so that users can be redirected to
any node without the need to load session data from the database.
However, production-ready deployments should always consider session
affinity and favor redirecting users to the node where their sessions
were initially created. By doing that, you are going to avoid
unnecessary state transfer between nodes and improve CPU, memory, and
network utilization.

These in-memory caches for user sessions and client sessions are limited
to, by default, 10000 entries per node which reduces the overall memory
usage of {project_name} for larger installations. The internal caches
will run with only a single owner for each cache entry.

<div>

<div class="title">

Offline user sessions

</div>

## Source 21: token-exchange.md > Legacy token exchange > External token to internal token exchange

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

## Source 22: token-exchange.md > Standard token exchange > Token exchange - Additional details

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
