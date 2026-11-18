# Passages for story KC-RP-005

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: EventBuilder.java:129 > EventBuilder.java:129

### code search hit (pattern: 'user.*event|event.*user')
File: server-spi-private/src/main/java/org/keycloak/events/EventBuilder.java:129
```
event.setUserId(user == null ? null : user.getId());
```

## Source 2: UserProfileProvider.java:66 > UserProfileProvider.java:66

### code search hit (pattern: 'user.*event|event.*user')
File: server-spi-private/src/main/java/org/keycloak/userprofile/UserProfileProvider.java:66
```
* @param user the user to eventually update with the given {@code attributes}
```

## Source 3: ldap-mapper.spec.ts:124 > ldap-mapper.spec.ts:124

### code search hit (pattern: 'ldap.*sync|sync.*ldap')
File: js/apps/admin-ui/test/user-federation/ldap-mapper.spec.ts:124
```
test("Create hardcoded ldap group mapper", async ({ page }) => {
```

## Source 4: partials-available-endpoints.md > Available Endpoints > Endpoints > Dynamic Client Registration endpoint

Section: Available Endpoints > Endpoints > Dynamic Client Registration endpoint

/realms/{realm-name}/clients-registrations/openid-connect

The dynamic client registration endpoint is used to dynamically register
clients.

For more details, see the \<@links.securingapps id="client-registration"
/\> {section} and the [OpenID Connect Dynamic Client Registration
specification](https://openid.net/specs/openid-connect-registration-1_0.html).

## Source 5: realms.spec.ts:404 > realms.spec.ts:404

### code search hit (pattern: 'ldap.*sync|sync.*ldap')
File: js/libs/keycloak-admin-client/test/realms.spec.ts:404
```
it("should fail with invalid ldap settings", async () => {
```

## Source 6: realms.spec.ts:446 > realms.spec.ts:446

### code search hit (pattern: 'ldap.*sync|sync.*ldap')
File: js/libs/keycloak-admin-client/test/realms.spec.ts:446
```
it("should fail with invalid ldap server capabilities", async () => {
```

## Source 7: server-configuration-provider.md > References

Section: References

- Configuring Keycloak

- [Server Developer
  Documentation](https://www.keycloak.org/docs/latest/server_development/#_providers)

## Source 8: server-vault.md > Available integrations

Section: Available integrations

Secrets stored in the vaults can be used at the following places of the
Administration Console:

- Obtain the SMTP Mail server Password

- Obtain the LDAP Bind Credential when using LDAP-based User Federation

- Obtain the OIDC identity providers Client Secret when integrating
  external identity providers

## Source 9: server-vault.md > Configuring the Java KeyStore-based vault

Section: Configuring the Java KeyStore-based vault

In order to use the Java KeyStore-based vault, you need to create a
KeyStore file first. You can use the following command for doing so:

``` bash
keytool -importpass -alias <realm-name>_<alias> -keystore keystore.p12 -storepass keystorepassword
```

and then enter a value you want to store in the vault. Note that the
format of the `-alias` parameter depends on the key resolver used. The
default key resolver is `REALM_UNDERSCORE_KEY`.

This by default results to storing the value in a form of generic PBEKey
(password based encryption) within SecretKeyEntry.

You can then start Keycloak using the following runtime options:

bin/kc.sh start --vault-file=/path/to/keystore.p12 --vault-pass=<value> --vault-type=<value>

Note that the `--vault-type` parameter is optional and defaults to
`PKCS12`.

Secrets stored in the vault can then be accessed in a realm via the
following placeholder (assuming using the `REALM_UNDERSCORE_KEY` key
resolver): `${vault.realm-name_alias}`.

## Source 10: server-vault.md > Configuring the file-based vault > Realm-specific secret files

Section: Configuring the file-based vault > Realm-specific secret files

Kubernetes/OpenShift Secrets are used on a per-realm basis in
Keycloak, which requires a naming convention for the file in
place:

``` bash
${vault.<realmname>_<secretname>}
```

## Source 11: server-vault.md > Configuring the file-based vault > Setting the base directory to lookup secrets

Section: Configuring the file-based vault > Setting the base directory to lookup secrets

Kubernetes/OpenShift secrets are basically mounted files. To configure a
directory where these files should be mounted, enter this command:

bin/kc.sh start --vault-dir=/my/path

## Source 12: server-vault.md > Enabling a vault

Section: Enabling a vault

For enabling the file-based vault you need to build Keycloak first
using the following build option:

bin/kc.sh build --vault=file

Analogically, for the Java KeyStore-based you need to specify the
following build option:

bin/kc.sh build --vault=keystore

## Source 13: server-vault.md > Example: Use an LDAP bind credential secret in the Admin Console

Section: Example: Use an LDAP bind credential secret in the Admin Console

<div>

<div class="title">

Example setup

</div>

- A realm named `secrettest`

- A desired Name `ldapBc` for the bind Credential

- Resulting file name: `secrettest_ldapBc`

</div>

<div>

<div class="title">

Usage in Admin Console

</div>

You can then use this secret from the Admin Console by using
`${vault.ldapBc}` as the value for the `Bind` `Credential` when
configuring your LDAP User federation.

</div>

## Source 14: server-vault.md > General

Keycloak provides two out-of-the-box implementations of the Vault
SPI: a plain-text file-based vault and Java KeyStore-based vault.

The file-based vault implementation is especially useful for
Kubernetes/OpenShift secrets. You can mount Kubernetes secrets into the
Keycloak Container, and the data fields will be available in the
mounted folder with a flat-file structure.

The Java KeyStore-based vault implementation is useful for storing
secrets in bare metal installations. You can use the KeyStore vault,
which is encrypted using a password.

## Source 15: server-vault.md > Using underscores in the secret names

Section: Using underscores in the secret names

To process the secret correctly, you double all underscores in the
<secretname>. When `REALM_UNDERSCORE_KEY` key resolver is used,
underscores in <realmname> are also doubled and <secretname> and
<realmname> is separated by a single underscore.

<div>

<div class="title">

Example

</div>

- Realm Name: `sso_realm`

- Desired Name: `ldap_credential`

- Resulting file name:

  ``` bash
  sso__realm_ldap__credential
  ```

  Note the doubled underscores between *sso* and *realm* and also
  between *ldap* and *credential*.

</div>

To learn more about key resolvers, see [Key resolvers section in the
Server Administration guide]({adminguide_link}#_vault-key-resolvers).

## Source 16: token-exchange.md > General

Token exchange is the process that allows a client application to
exchange one token for another token. In Keycloak, two features
implement token exchange:

- <a href="#_standard-token-exchange" class="cross-reference">Standard
  token exchange: version 2 (V2)</a> - This feature is the fully
  supported token exchange implementation that is enabled by default
  once the Keycloak server is started.

- <a href="#_legacy-token-exchange" class="cross-reference">Legacy token
  exchange: version 1 (V1)</a> - This preview feature is not enabled by
  default once Keycloak server is started.

The capabilities of Keycloak for token exchange are as follows:

1.  A client can exchange an existing Keycloak token created for a
    specific client for a new token targeted to a different client in
    the same realm.

2.  A client can exchange an existing Keycloak token for an
    external token, such as a linked Facebook account.

3.  A client can exchange an external token for a Keycloak token.

4.  A client can impersonate a user.

The standard token exchange supports only use-case (1). The legacy token
exchange supports the four use-cases, but it is a preview feature.
Therefore, the standard token exchange V2 is recommended since it is
supported and will be maintained for the future. The legacy token
exchange is useful for last three use cases, but it may not be backwards
compatible with future Keycloak versions. You can also enable both
token exchange features and use them together. For example, you could
use both internal-internal exchange provided by V2 together with other
use cases that are supported by V1. For more details, see this
<a href="#_standard-token-exchange-comparison"
class="cross-reference">token exchange comparison</a>.

## Source 17: token-exchange.md > General

both internal-internal exchange provided by V2 together with other use cases that are supported by V1. For more details, see this <a href="#_standard-token-exchange-comparison" class="cross-reference">token exchange comparison</a>.

> [!NOTE]
> If you still need legacy token exchange feature, you also need
> [Fine-grained admin permissions version
> 1]({adminguide_link}#fine-grained-admin-permissions-v1) (FGAP:v1)
> enabled because [version 2
> (FGAP:v2)]({adminguide_link}#_fine_grained_permissions) does not have
> support for token exchange permissions. This is on purpose because
> token-exchange is conceptually not really an "admin" permission and
> hence there is no plan to add token exchange permissions to FGAP:v2.

## Source 18: token-exchange.md > Legacy token exchange > Direct Naked Impersonation

Section: Legacy token exchange > Direct Naked Impersonation

You can make an internal token exchange request without providing a
`subject_token`. This is called a direct naked impersonation because it
places a lot of trust in a client as that client can impersonate any
user in the realm. You might need this to bridge for applications where
it is impossible to obtain a subject token to exchange. For example, you
may be integrating a legacy application that performs login directly
with LDAP. In that case, the legacy app is able to authenticate users
itself, but not able to obtain a token.

> [!WARNING]
> It is very risky to enable direct naked impersonation for a client. If
> the client’s credentials are ever stolen, that client can impersonate
> any user in the system.

## Source 19: token-exchange.md > Legacy token exchange > Direct Naked Impersonation > Granting permission for the exchange

Section: Legacy token exchange > Direct Naked Impersonation > Granting permission for the exchange

If the `audience` parameter is provided, then the calling client must
have permission to exchange to the client. How to set this up is
discussed earlier in this chapter.

Additionally, the calling client must be granted permission to
impersonate users.

<div>

<div class="title">

Procedure

</div>

1.  Click **Users** in the menu.

</div>

1.  Click the **Permissions** tab.

    <figure>
    <img src="exchange-users-permission-unset.png" alt="User Permissions" />
    <figcaption aria-hidden="true">User Permissions</figcaption>
    </figure>

<!-- -->

1.  Toggle **Permissions Enabled** to **On**.

    <figure>
    <img src="exchange-users-permission-set.png"
    alt="Users Impersonation Permission Set" />
    <figcaption>Identity Provider Permission</figcaption>
    </figure>

  
The page displays an **impersonate** link. . Click that link to start
defining the permission.  
This setup page displays.  
.Users Impersonation Permission Setup ![Users Impersonation Permission
Setup](:exchange-users-permission-setup.png)

1.  Click **Client details** in the breadcrumbs at the top of the
    screen.

2.  Define a policy for this permission.

3.  Go to the **Policies** tab and create a client policy.

    <figure>
    <img src="exchange-users-client-policy.png"
    alt="Client Policy Creation" />
    <figcaption aria-hidden="true">Client Policy Creation</figcaption>
    </figure>

<!-- -->

1.  Enter the starting client that is the authenticated client that is
    requesting a token exchange.

<!-- -->

1.  Return to the users’ **impersonation** permission and add the client
    policy you just defined.

    <figure>
    <img src="exchange-users-apply-policy.png" alt="Apply Client Policy" />
    <figcaption aria-hidden="true">Apply Client Policy</figcaption>
    </figure>

Your client now has permission to impersonate users. If you do not do
this correctly, you will get a 403 Forbidden response if you try to make
this type of exchange.

> [!NOTE]
> Public clients are not allowed to do direct naked impersonations.

## Source 20: token-exchange.md > Legacy token exchange > How token exchange works > Form parameters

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

## Source 21: token-exchange.md > Legacy token exchange > Impersonation > Granting permission for the exchange

Section: Legacy token exchange > Impersonation > Granting permission for the exchange

The user that the subject token represents must have permission to
impersonate other users. See the [{adminguide_name}]({adminguide_link})
on how to enable this permission. It can be done through a role or
through fine grain admin permissions.

## Source 22: token-exchange.md > Standard token exchange

Section: Standard token exchange

Standard token exchange in Keycloak implements the [Token exchange
specification](https://datatracker.ietf.org/doc/html/rfc8693). It allows
client application to exchange an existing Keycloak token created
for a specific client for a new token issued to the client that
triggered the token exchange request. Both clients must be in the same
realm.

## Source 23: token-exchange.md > Standard token exchange > Comparison of standard token exchange and legacy token exchange

Section: Standard token exchange > Comparison of standard token exchange and legacy token exchange

While the preceding sections fully detail standard and legacy token
exchange, the following is an overall summary that compares the two
token exchange methods.

## Source 24: token-exchange.md > Standard token exchange > How to enable token exchange

Section: Standard token exchange > How to enable token exchange

For standard token exchange, `token-exchange-standard:v2` is enabled by
default. However, you also need to enable the **Standard token
exchange** switch for the client that is supposed to send token exchange
requests, such as the `requester-client` from the
<a href="#_standard-token-exchange-flow"
class="cross-reference">previous example</a>. Note that
`requester-client` must be a confidential client. Also, as is the case
for other grant requests, the token exchange requests must be
authenticated by the appropriate [client authentication
method]({adminguide_link}#_client-credentials) that is configured for
the client.

<figure>
<img src="token-exchange-switch.png" alt="Enabling Token Exchange" />
<figcaption aria-hidden="true">Enabling Token Exchange</figcaption>
</figure>
