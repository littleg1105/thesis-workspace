# Passages for story NC-RP-002

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: Version30000Date20240815080800.php:20 > Version30000Date20240815080800.php:20

### code search hit (pattern: 'user_verification|require_user_verification')
File: core/Migrations/Version30000Date20240815080800.php:20
```
#[AddColumn(table: 'webauthn', name: 'user_verification', type: ColumnType::BOOLEAN)]
```

## Source 2: _available_events_ocp.md > `OCP\Authentication\Events\LoginFailedEvent`

Section: `OCP\Authentication\Events\LoginFailedEvent`

<div class="versionadded">

19

</div>

Emitted when the authentication fails, but only if the login name can be associated with an existing user.

## Source 3: admin_manual/configuration_server/bruteforce_configuration.md > Brute force protection > Usage > `occ` commands

Section: Brute force protection > Usage > `occ` commands

There are several brute force related `occ` commands under `occ security`.

## Source 4: admin_manual/configuration_user/user_auth_ldap.md > User authentication with LDAP

Section: User authentication with LDAP

Nextcloud ships with an LDAP application to allow LDAP users (including Active Directory) to appear in your Nextcloud user listings. These users will authenticate to Nextcloud with their LDAP credentials, so you don't have to create separate Nextcloud user accounts for them. You will manage their Nextcloud group memberships, quotas, and sharing permissions just like any other Nextcloud user.

> [!NOTE]
> The PHP LDAP module is required; this is supplied by `php-ldap` on most distributions.

The LDAP application supports:

- LDAP group support
- File sharing with Nextcloud users and groups
- Access via WebDAV and Nextcloud Desktop Client
- Versioning, external Storage and all other Nextcloud features
- Seamless connectivity to Active Directory, with no extra configuration required
- Support for primary groups in Active Directory
- Auto-detection of LDAP attributes such as base DN, email, and the LDAP server port number
- Only read access to your LDAP (edit or delete of users on your LDAP is not supported)
- Optional: Allow users to change their LDAP password from Nextcloud

> [!NOTE]
> A non-blocking or correctly configured SELinux setup is needed for the LDAP backend to work. Please refer to the `selinux-config-label`.

## Source 5: admin_manual/configuration_user/user_auth_ldap.md > User authentication with LDAP > Advanced settings

Section: User authentication with LDAP > Advanced settings

The LDAP Advanced Setting section contains options that are not needed for a working connection. This provides controls to disable the current configuration, configure replica hosts, and various performance-enhancing options.

The Advanced Settings are structured into four parts:

- Connection Settings
- Directory Settings
- Special Attributes
- User Profile Attributes

## Source 6: admin_manual/configuration_user/user_auth_ldap.md > User authentication with LDAP > Configuration

Section: User authentication with LDAP > Configuration

First enable the `LDAP user and group backend` app on the Apps page in Nextcloud. Then go to your Admin page to configure it.

The LDAP configuration panel has four tabs. A correctly completed first tab ("Server") is mandatory to access the other tabs. A green indicator lights when the configuration is correct. Hover your cursor over the fields to see some pop-up tooltips.

## Source 7: admin_manual/configuration_user/user_auth_ldap.md > User authentication with LDAP > Configuration > Login attributes tab

Section: User authentication with LDAP > Configuration > Login attributes tab

The settings in the Login Attributes tab determine which LDAP users can log in to your Nextcloud system and which attribute or attributes the provided login name is matched against (e.g. LDAP/AD username, email address). You may select multiple user details. (You may bypass the form fields and enter a raw LDAP filter if you prefer.)

You may override your User Filter settings on the Users tab by using a raw LDAP filter.

<figure>
<img src="../images/ldap-wizard-3-login.png" alt="Login filter" />
</figure>

LDAP Username:  
If this value is checked, the login value will be compared to the username in the LDAP directory. The corresponding attribute, usually *uid* or *samaccountname* will be detected automatically by Nextcloud.

LDAP Email Address:  
If this value is checked, the login value will be compared to an email address in the LDAP directory; specifically, the *mailPrimaryAddress* and *mail* attributes.

Other Attributes:  
This multi-select box allows you to select other attributes for the comparison. The list is generated automatically from the user object attributes in your LDAP server.

Edit LDAP Query:  
Clicking on this text toggles the filter mode and you can enter the raw LDAP filter directly.

The **%uid** placeholder is replaced with the login name entered by the user upon login.

Examples:

- only username:

      (&(objectClass=inetOrgPerson)(memberOf=cn=nextcloudusers,ou=groups,
      dc=example,dc=com)(uid=%uid)

- username or email address:

      ((&(objectClass=inetOrgPerson)(memberOf=cn=nextcloudusers,ou=groups,
      dc=example,dc=com)(|(uid=%uid)(mail=%uid)))

## Source 8: admin_manual/configuration_user/user_auth_ldap.md > User authentication with LDAP > Configuration > Server tab

Section: User authentication with LDAP > Configuration > Server tab

Start with the Server tab. You may configure multiple servers if you have them.

> [!NOTE]
> Do not configure any failover LDAP hosts here. See `advanced_settings_label` for instructions instead.

At a minimum you must supply the LDAP server's hostname. If your server requires authentication, enter your credentials on this tab. Nextcloud will then attempt to auto-detect the server's port and base DN. The base DN and port are mandatory, so if Nextcloud cannot detect them you must enter them manually.

<figure>
<img src="../images/ldap-wizard-1-server.png" alt="LDAP wizard, server tab" />
</figure>

Server configuration:  
Configure one or more LDAP servers. Click the **Delete Configuration** button to remove the active configuration.

Host:  
The host name or IP address of the LDAP server. It can also be a **ldaps://** URI. If you enter the port number, it speeds up server detection.

Examples:

- *directory.my-company.com*
- *ldaps://directory.my-company.com*
- *directory.my-company.com:9876*

Port:  
The port on which to connect to the LDAP server. The field is disabled in the beginning of a new configuration. If the LDAP server is running on a standard port, the port will be detected automatically. If you are using a non-standard port, Nextcloud will attempt to detect it. If this fails you must enter the port number manually.

Example:

- *389*

User DN:  
The name as DN of a user who has permissions to do searches in the LDAP directory. Leave it empty for anonymous access. We recommend that you have a special LDAP system user for this.

Example:

- *uid=nextcloudsystemuser,cn=sysusers,dc=my-company,dc=com*

Password:  
The password for the user given above. Empty for anonymous access.

Base DN:  
The base DN of LDAP, from where all users and groups can be reached. You may enter multiple base DNs, one per line. (Base DNs for users and groups can be set in the Advanced tab.) This field is mandatory. Nextcloud attempts to determine the Base DN according to the provided User DN or the provided Host, and you must enter it manually if Nextcloud does not detect it.

Example:

- *dc=my-company,dc=com*

## Source 9: admin_manual/configuration_user/user_auth_ldap.md > User authentication with LDAP > Configuration > Users tab

Section: User authentication with LDAP > Configuration > Users tab

Use this to control which LDAP users are listed as Nextcloud users on your Nextcloud server. In order to control which LDAP users can login to your Nextcloud server use the **Login Attributes** tab. Those LDAP users who have access but are not listed as users (if there are any) will be hidden users. You may bypass the form fields and enter a raw LDAP filter if you prefer.

<figure>
<img src="../images/ldap-wizard-2-user.png" alt="User filter" />
</figure>

Only those object classes:  
Nextcloud will determine the object classes that are typically available for user objects in your LDAP. Nextcloud will automatically select the object class that returns the highest amount of users. You may select multiple object classes.

Only from those groups:  
If your LDAP server supports the `member-of-overlay` in LDAP filters, you can define that only users from one or more certain groups are allowed to appear in user listings in Nextcloud. By default, no value will be selected. You may select multiple groups.

If your LDAP server does not support the `member-of-overlay` in LDAP filters, the input field is disabled. Please contact your LDAP administrator.

Edit LDAP Query:  
Clicking on this text toggles the filter mode and you can enter the raw LDAP filter directly. Example:

    (&(objectClass=inetOrgPerson)(memberOf=cn=nextcloudusers,ou=groups,
    dc=example,dc=com))

x users found:  
This is an indicator that tells you approximately how many users will be listed in Nextcloud. The number updates automatically after any changes.

## Source 10: admin_manual/configuration_user/user_auth_ldap.md > User authentication with LDAP > Expert settings

Section: User authentication with LDAP > Expert settings

UUID was cached, which will result in a new user. Because of this, the setting should be applied before putting Nextcloud in production use and clearing the bindings (see the `User and Group Mapping` section below). - Example: *cn*

Username-LDAP User Mapping  
Nextcloud uses usernames as keys to store and assign data. In order to precisely identify and recognize users, each LDAP user will have a internal username in Nextcloud. This requires a mapping from Nextcloud username to LDAP user. The created username is mapped to the UUID of the LDAP user. Additionally the DN is cached as well to reduce LDAP interaction, but it is not used for identification. If the DN changes, the change will be detected by Nextcloud by checking the UUID value.

The same is valid for groups.

The internal Nextcloud name is used all over in Nextcloud. Clearing the Mappings will have leftovers everywhere. Never clear the mappings in a production environment, but only in a testing or experimental server.

> [!WARNING]
> Clearing the Mappings is not configuration sensitive, it affects all LDAP configurations!

## Source 11: admin_manual/configuration_user/user_auth_ldap.md > User authentication with LDAP > Nextcloud LDAP internals

Section: User authentication with LDAP > Nextcloud LDAP internals

Some parts of how the LDAP backend works are described here.

## Source 12: admin_manual/configuration_user/user_auth_ldap.md > User authentication with LDAP > Testing the configuration

Section: User authentication with LDAP > Testing the configuration

The **Test Configuration** button checks the values as currently given in the input fields. You do not need to save before testing. By clicking on the button, Nextcloud will try to bind to the Nextcloud server using the settings currently given in the input fields. If the binding fails you'll see a yellow banner with the error message "The configuration is invalid. Please have a look at the logs for further details."

When the configuration test reports success, save your settings and check if the users and groups are fetched correctly on the Users page.

## Source 13: config_sample_php_parameters.md > Configuration Parameters > All other configuration options > login_form_autocomplete

Section: Configuration Parameters > All other configuration options > login_form_autocomplete

'login_form_autocomplete' => true,

Enable or disable autocompletion for the login form. Disabling this prevents browsers from remembering login credentials, which may be required for compliance with certain security policies.

Defaults to `true`

## Source 14: config_sample_php_parameters.md > Configuration Parameters > User session > hide_login_form

Section: Configuration Parameters > User session > hide_login_form

'hide_login_form' => false,

By default, the login form is always available. There are cases (SSO) where an admin wants to avoid users entering their credentials to the system if the SSO app is unavailable.

This will show an error. But the direct login still works with adding `?direct=1`

## Source 15: developer_manual/client_apis/LoginFlow/index.md > Login Flow > Converting to app passwords

Section: Login Flow > Converting to app passwords

Old configurations of clients might still be using username and passwords. The login flow ensures that each device has an unique app password. In order to facilitate transparent migration to app passwords there is an endpoint that can be called by client.

If the client is authenticated with an app password a 403 will be returned. If the client is authenticating with a real password an app password will be generated and returned.

The user agent header will be used to name the app password.

``` bash
curl -u username:password -H 'OCS-APIRequest: true' https://cloud.example.com/ocs/v2.php/core/getapppassword
```

The response would look (in XML) something like:

``` xml
<?xml version="1.0"?>
<ocs>
        <meta>
                <status>ok</status>
                <statuscode>200</statuscode>
                <message>OK</message>
        </meta>
        <data>
                <apppassword>M1DqHwuZWwjEC3ku7gJsspR7bZXopwf01kj0XGppYVzEkGtbZBRaXlOUxFZdbgJ6Zk9OwG9x</apppassword>
        </data>
</ocs>
```

## Source 16: developer_manual/client_apis/LoginFlow/index.md > Login Flow > Deleting an app password

Section: Login Flow > Deleting an app password

When an account on a client is removed for housekeeping it is desired to destroy the apptoken in use. This can be done by a simple call:

``` bash
curl -u username:app-password -X DELETE -H 'OCS-APIREQUEST: true'  http://localhost/ocs/v2.php/core/apppassword
```

The response should be a plain OCS response with a status 200

``` xml
<?xml version="1.0"?>
<ocs>
        <meta>
                <status>ok</status>
                <statuscode>200</statuscode>
                <message>OK</message>
        </meta>
        <data/>
</ocs>
```

If a non 200 status code is returned the client should still proceed with removing the account.

## Source 17: developer_manual/client_apis/LoginFlow/index.md > Login Flow > Login flow v2

Section: Login Flow > Login flow v2

```

The token will be valid for 20 minutes. This will return a 404 until authentication is done. Once a 200 is returned it is another json object.

``` json
{
    "server":"https:\/\/cloud.example.com",
    "loginName":"username",
    "appPassword":"yKTVA4zgxjfivy52WqD8kW3M2pKGQr6srmUXMipRdunxjPFripJn0GMfmtNOqOolYSuJ6sCN"
}
```

Use the server and the provided credentials to connect. Note that the 200 will only be returned once.

## Source 18: developer_manual/client_apis/LoginFlow/index.md > Login Flow > Login in the user

Section: Login Flow > Login in the user

The user will now see a webpage telling them they will grant access to `USER_AGENT`. When they follow the steps they will be asked to login. If they have two factor authentication enabled they will require this to login. But since this is all in the webview itself the client does not need to care about this.

## Source 19: developer_manual/client_apis/LoginFlow/index.md > Login Flow > Obtaining the login credentials

Section: Login Flow > Obtaining the login credentials

On the final login the server will do a redirect to a url of the following format:

    nc://login/server:<server>&user:<loginname>&password:<password>

- `server`: The address of the server to connect to. The server may specify a protocol (http or https). If no protocol is specified the client will assume https.
- `loginname`: The username that the client must use to login. **Note:** Keep in mind that this is the loginname and could be different from the username. For example the email address could be used to login but not for generating the webdav URL. You could fetch the actual username from the OCS API endpoint `<server>/ocs/v1.php/cloud/user`.
- `password`: The password that the client must use to login and store securely

> [!NOTE]
> `loginname` and `password` are encoded by PHP's [urlencode](https://www.php.net/manual/en/function.urlencode.php), which differs from [RFC 3986](http://www.faqs.org/rfcs/rfc3986.html). You may need to replace plus signs `'+'` with spaces `' '` before decoding.

This information will be used by the client to create a new account. After this the webview is destroyed including all the state the webview holds.

## Source 20: index.md > Login Flow > Troubleshooting > Login name vs. email login

Section: Login Flow > Troubleshooting > Login name vs. email login

Nextcloud allows authentication with user's *login name*, which can be their UID, an email address and similar. The identifier used for the session in which the user generates the app password will be stored into the database record of the generated app password. Therefore the identifier used in the web session that authorizes a client must match the identifier used in the connecting client.

## Source 21: settings-vue-settings-personal-webauthn.js:1 > settings-vue-settings-personal-webauthn.js:1

### code search hit (pattern: 'userVerification|requireUserVerification|userVerificationRequired')
File: dist/settings-vue-settings-personal-webauthn.js:1
```
(()=>{var e,r,n,i={2523(t){t.exports=function(t,e,r,n){for(var i=t.length,a=r+(n?1:-1);n?a--:++a<i;)if(e(t[a],a,t))return a;return-1}},2874(t){t.exports={}},3209(t,e,r){var n=r(91596),i=r(53320),a=r(36306),o="__lodash_placeholder__",s=Math.min;t.exports=function(t,e){var r=t[1],c=e[1],u=r|c,l=u<131,p=128==c&&8==r||128==c&&256==r&&t[7].length<=e[8]||384==c&&e[7].length<=e[8]&&8==r;if(!l&&!p)return t;1&c&&(t[2]=e[2],u|=1&r?0:4);var d=e[3];if(d){var f=t[3];t[3]=f?n(f,d,e[4]):d,t[4]=f?a(t[3],o):e[4]}return(d=e[5])&&(f=t[5],t[5]=f?i(f,d,e[6]):d,t[6]=f?a(t[5],o):e[6]),(d=e[7])&&(t[7]=d),128&c&&(t[8]
```

## Source 22: webauth.cy.ts:17 > webauth.cy.ts:17

### code search hit (pattern: 'passkey|WebAuthn|navigator\\.credentials')
File: cypress/e2e/login/webauth.cy.ts:17
```
command: 'WebAuthn.enable',
```

## Source 23: webauth.cy.ts:20 > webauth.cy.ts:20

### code search hit (pattern: 'passkey|WebAuthn|navigator\\.credentials')
File: cypress/e2e/login/webauth.cy.ts:20
```
command: 'WebAuthn.addVirtualAuthenticator',
```

## Source 24: webauth.cy.ts:42 > webauth.cy.ts:42

### code search hit (pattern: 'passkey|WebAuthn|navigator\\.credentials')
File: cypress/e2e/login/webauth.cy.ts:42
```
command: 'WebAuthn.removeVirtualAuthenticator',
```

## Source 25: webauth.cy.ts:72 > webauth.cy.ts:72

### code search hit (pattern: 'passkey|webauthn|fido2')
File: cypress/e2e/login/webauth.cy.ts:72
```
cy.intercept('**/settings/api/personal/webauthn/registration').as('webauthn')
```

## Source 26: webauth.cy.ts:81 > webauth.cy.ts:81

### code search hit (pattern: 'passkey|webauthn|fido2')
File: cypress/e2e/login/webauth.cy.ts:81
```
cy.wait('@webauthn')
```

## Source 27: webauth.cy.ts:87 > webauth.cy.ts:87

### code search hit (pattern: 'passkey|webauthn|fido2')
File: cypress/e2e/login/webauth.cy.ts:87
```
cy.wait('@webauthn')
```
