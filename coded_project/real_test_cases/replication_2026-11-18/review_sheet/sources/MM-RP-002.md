# Passages for story MM-RP-002

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: configure_authentication_configuration_settings.md > Authentication configuration settings > AD/LDAP > Account synchronization

Section: Authentication configuration settings > AD/LDAP > Account synchronization

&gt; <code>LoginIdAttribute</code></li> <li>Environment variable: <code>MM_LDAPSETTINGS_LOGINIDATTRIBUTE</code></li> </ul></td> </tr> </tbody> </table> #### Username attribute

<table>
<colgroup>
<col style="width: 78%" />
<col style="width: 21%" />
</colgroup>
<tbody>
<tr>
<td><p>This is the attribute in the AD/LDAP server that populates the username field in Mattermost.</p>
<p>This attribute identifies users in the UI. For example, if a Username Attribute is set to <code>john.smith</code>, typing <code>@john</code> will show <code>@john.smith</code> as an auto-complete option, and posting a message with <code>@john.smith</code> will send a notification to that user.</p>
<p>This is normally the same as the <strong>Login ID Attribute</strong>, but it can be mapped to a different attribute.</p>
<p>String input.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; AD/LDAP</strong></li>
<li><code>config.json</code> setting: <code>LdapSettings</code> &gt; <code>UsernameAttribute</code></li>
<li>Environment variable: <code>MM_LDAPSETTINGS_USERNAMEATTRIBUTE</code></li>
</ul></td>
</tr>
</tbody>
</table>

#### Email attribute

## Source 2: configure_authentication_configuration_settings.md > Authentication configuration settings > AD/LDAP > Connection settings

Section: Authentication configuration settings > AD/LDAP > Connection settings

&gt; <code>389</code></li> <li>Environment variable: <code>MM_LDAPSETTINGS_LDAPPORT</code></li> </ul></td> </tr> </tbody> </table> #### Bind username

<table>
<colgroup>
<col style="width: 68%" />
<col style="width: 31%" />
</colgroup>
<tbody>
<tr>
<td><p>This is the username for the account Mattermost utilizes to perform an AD/LDAP search. This should be an account specific to Mattermost.</p>
<p>Limit the permissions of the account to read-only access to the portion of the AD/LDAP tree specified in the <strong>Base DN</strong> setting.</p>
<p>When using Active Directory, <strong>Bind Username</strong> should specify domain in <code>"DOMAIN/username"</code> format.</p>
<p>String input.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; AD/LDAP</strong></li>
<li><code>config.json</code> setting: <code>LdapSettings</code> &gt; <code>BindUsername</code></li>
<li>Environment variable: <code>MM_LDAPSETTINGS_BINDUSERNAME</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> This field is required. Anonymous bind is not currently supported.

#### Bind password

<table>
<colgroup>
<col style="width: 55%" />
<col style="width: 44%" />
</colgroup>
<tbody>
<tr>
<td><p>This is the password for the username given in the <strong>Bind Username</strong> setting.</p>
<p>String input.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; AD/LDAP</strong></li>
<li><code>config.json</code> setting: <code>LdapSettings</code> &gt; <code>BindPassword</code></li>
<li>Environment variable: <code>MM_LDAPSETTINGS_BINDPASSWORD</code></li>
</ul></td>
</tr>
</tbody>
</table>

#### Connection security

## Source 3: configure_authentication_configuration_settings.md > Authentication configuration settings > Password

Section: Authentication configuration settings > Password

Access the following configuration settings in the System Console by going to **Authentication \> Password**.

> [!NOTE]
> From Mattermost v11.0, password hashing uses PBKDF2 for enhanced security. User passwords are automatically migrated when they log in after upgrading to v11.0 or later. This migration is progressive and happens transparently when users authenticate.

## Source 4: configure_authentication_configuration_settings.md > Authentication configuration settings > Password > Maximum login attempts

Section: Authentication configuration settings > Password > Maximum login attempts

<table>
<colgroup>
<col style="width: 65%" />
<col style="width: 34%" />
</colgroup>
<tbody>
<tr>
<td><p>This setting determines the number of failed sign-in attempts a user can make before being locked out and required to go through a password reset by email.</p>
<p>Numerical input. Default is <strong>10</strong>.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; Password</strong></li>
<li><code>config.json</code> setting: <code>ServiceSettings</code> &gt; <code>MaximumLoginAttempts</code> &gt; <code>10</code></li>
<li>Environment variable: <code>MM_SERVICESETTINGS_MAXIMUMLOGINATTEMPTS</code></li>
</ul></td>
</tr>
</tbody>
</table>

## Source 5: configure_authentication_configuration_settings.md > Authentication configuration settings > Password > Minimum password length

Section: Authentication configuration settings > Password > Minimum password length

<table>
<colgroup>
<col style="width: 69%" />
<col style="width: 30%" />
</colgroup>
<tbody>
<tr>
<td><p>This setting determines the minimum number of characters in passwords. It must be a whole number greater than or equal to 5 and less than or equal to 72.</p>
<p>Numerical input. Default is <strong>5</strong>.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; Password</strong></li>
<li><code>config.json</code> setting: <code>PasswordSettings</code> &gt; <code>MinimumLength</code></li>
<li>Environment variable: <code>MM_PASSWORDSETTINGS_MINIMUMLENGTH</code></li>
</ul></td>
</tr>
</tbody>
</table>

## Source 6: configure_authentication_configuration_settings.md > Authentication configuration settings > Password > Password requirements

Section: Authentication configuration settings > Password > Password requirements

<table>
<colgroup>
<col style="width: 34%" />
<col style="width: 65%" />
</colgroup>
<tbody>
<tr>
<td><p>This setting controls password character requirements. By checking the corresponding box, passwords must contain:</p>
<ul>
<li><strong>At least one lowercase letter</strong></li>
<li><strong>At least one uppercase letter</strong></li>
<li><strong>At least one number</strong></li>
<li><strong>At least one symbol</strong> out of these: <code>!"#$%&amp;'()*+,-./:;&lt;=&gt;?@[]^_`|~</code>.</li>
</ul>
<p>The error message previewed in the System Console will appear if the user attempts to set an invalid password.</p>
<p>The default for all boxes is unchecked. The default for all settings in <code>config.json</code> is <code>false</code>.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; Password</strong></li>
<li><code>config.json</code> settings: <code>PasswordSettings</code> &gt; <code>Lowercase</code> &gt; <code>false</code>, <code>PasswordSettings</code> &gt; <code>Uppercase</code> &gt; <code>false</code>, <code>PasswordSettings</code> &gt; <code>Number</code> &gt; <code>false</code>, <code>PasswordSettings</code> &gt; <code>Symbol</code> &gt; <code>false</code></li>
<li>Environment variables: <code>MM_PASSWORDSETTINGS_LOWERCASE</code>, <code>MM_PASSWORDSETTINGS_UPPERCASE</code>, <code>MM_PASSWORDSETTINGS_NUMBER</code>, <code>MM_PASSWORDSETTINGS_SYMBOL</code></li>
</ul></td>
</tr>
</tbody>
</table>

## Source 7: configure_authentication_configuration_settings.md > Authentication configuration settings > SAML 2.0 > Username attribute

Section: Authentication configuration settings > SAML 2.0 > Username attribute

<table>
<colgroup>
<col style="width: 77%" />
<col style="width: 22%" />
</colgroup>
<tbody>
<tr>
<td><p>This setting determines the SAML Assertion attribute that populates the username field in the Mattermost UI.</p>
<p>This attribute identifies users in the UI. For example, if a username is set to <code>john.smith</code>, typing <code>@john</code> will show <code>@john.smith</code> as an auto-complete option, and posting a message with <code>@john.smith</code> will send a notification to that user.</p>
<p>String input.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; SAML 2.0</strong></li>
<li><code>config.json</code> setting: <code>SamlSettings</code> &gt; <code>UsernameAttribute</code></li>
<li>Environment variable: <code>MM_SAMLSETTINGS_USERNAMEATTRIBUTE</code></li>
</ul></td>
</tr>
</tbody>
</table>

## Source 8: configure_authentication_configuration_settings.md > Authentication configuration settings > Signup

Section: Authentication configuration settings > Signup

Access the following configuration settings in the System Console by going to **Authentication \> Signup**.

## Source 9: configure_authentication_configuration_settings.md > Authentication configuration settings > Signup > Enable open server

Section: Authentication configuration settings > Signup > Enable open server

<table>
<colgroup>
<col style="width: 56%" />
<col style="width: 43%" />
</colgroup>
<tbody>
<tr>
<td><ul>
<li><strong>true</strong>: Users can create accounts on the server without an invitation.</li>
<li><strong>false</strong>: <strong>(Default)</strong> Users <strong>must</strong> have an invitation to create an account on the server.</li>
</ul></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; Signup</strong></li>
<li><code>config.json</code> setting: <code>TeamSettings</code> &gt; <code>EnableOpenServer</code></li>
<li>Environment variable: <code>MM_TEAMSETTINGS_ENABLEOPENSERVER</code></li>
</ul></td>
</tr>
</tbody>
</table>

## Source 10: configure_environment_configuration_settings.md > Environment configuration settings > Database

Section: Environment configuration settings > Database

With self-hosted deployments, you can configure the database environment in which Mattermost is deployed by going to **System Console \> Environment \> Database**, or by editing the `config.json` file as described in the following tables. Changes to configuration settings in this section require a server restart before taking effect.

## Source 11: configure_environment_configuration_settings.md > Environment configuration settings > Database > Active search backend

Section: Environment configuration settings > Database > Active search backend

Read-only display of the currently active backend used for search. Values can include `none`, `database`, `elasticsearch`, or `bleve`.

## Source 12: configure_environment_configuration_settings.md > Environment configuration settings > Database > Minimum hashtag length

Section: Environment configuration settings > Database > Minimum hashtag length

<table>
<colgroup>
<col style="width: 46%" />
<col style="width: 53%" />
</colgroup>
<tbody>
<tr>
<td>Minimum number of characters in a hashtag.
This value must be greater than or equal to <strong>2</strong>.</td>
<td><ul>
<li>System Config path: <strong>Environment &gt; Database</strong></li>
<li><code>config.json</code> setting: <code>SqlSettings</code> &gt; <code>MinimumHashtagLength</code> &gt; <code>3</code></li>
<li>Environment variable: <code>MM_SQLSETTINGS_MINIMUMHASHTAGLENGTH</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> MySQL databases must be configured to support searching strings shorter than three characters. See the [MySQL documentation](https://dev.mysql.com/doc/refman/8.0/en/fulltext-fine-tuning.html) for details.

## Source 13: configure_environment_configuration_settings.md > Environment configuration settings > Enterprise search > Indexes to skip while purging

Section: Environment configuration settings > Enterprise search > Indexes to skip while purging

<table>
<colgroup>
<col style="width: 43%" />
<col style="width: 56%" />
</colgroup>
<tbody>
<tr>
<td><p>Specify index names to ignore while purging indexes.
Separate multiple index names with commas.</p>
<p>Use an asterisk (*) to match a sequence of index name
characters.</p></td>
<td><ul>
<li>System Config path: <strong>Environment &gt; Elasticsearch</strong></li>
<li><code>config.json</code> setting: <code>ElasticsearchSettings</code> &gt; <code>IgnoredPurgeIndexes</code></li>
<li>Environment variable: <code>MM_ELASTICSEARCHSETTINGS_IGNOREDPURGEINDEXES</code></li>
</ul></td>
</tr>
</tbody>
</table>

## Source 14: configure_environment_configuration_settings.md > Environment configuration settings > Enterprise search > Server password

Section: Environment configuration settings > Enterprise search > Server password

<table>
<colgroup>
<col style="width: 46%" />
<col style="width: 53%" />
</colgroup>
<tbody>
<tr>
<td><p>(Optional) The password to authenticate to the
Elasticsearch or AWS OpenSearch server.</p>
<p>String input.</p></td>
<td><ul>
<li>System Config path: <strong>Environment &gt; Elasticsearch</strong></li>
<li><code>config.json</code> setting: <code>ElasticsearchSettings</code> &gt; <code>Password</code></li>
<li>Environment variable: <code>MM_ELASTICSEARCHSETTINGS_PASSWORD</code></li>
</ul></td>
</tr>
</tbody>
</table>

## Source 15: configure_environment_configuration_settings.md > Environment configuration settings > Push notification server

Section: Environment configuration settings > Push notification server

------------------------------------------------------------------------

## Source 16: configure_environment_configuration_settings.md > Environment configuration settings > Rate limiting

Section: Environment configuration settings > Rate limiting

------------------------------------------------------------------------

## Source 17: configure_environment_configuration_settings.md > Environment configuration settings > Web server

Section: Environment configuration settings > Web server

With self-hosted deployments, you can configure the network environment in which Mattermost is deployed by going to **System Console \> Environment \> Web Server**, or by updating the `config.json` file as described in the following tables. Changes to configuration settings in this section require a server restart before taking effect.

## Source 18: configure_environment_configuration_settings.md > Environment configuration settings > Web server > Maximum URL length

Section: Environment configuration settings > Web server > Maximum URL length

<table>
<colgroup>
<col style="width: 43%" />
<col style="width: 56%" />
</colgroup>
<tbody>
<tr>
<td><p>The longest URL, in characters, including query parameters,
accepted by the Mattermost server. Longer URLs are rejected,
and API calls fail with an error.</p>
<p>Numeric value. Default is <strong>2048</strong> characters.</p></td>
<td><ul>
<li>System Config path: N/A</li>
<li><code>config.json</code> setting: <code>ServiceSettings</code> &gt; <code>MaximumURLLength</code> &gt; <code>2048</code></li>
<li>Environment variable: <code>MM_SERVICESETTINGS_MAXIMUMURLLENGTH</code></li>
</ul></td>
</tr>
</tbody>
</table>

## Source 19: plugins.ts:32 > plugins.ts:32

### code search hit (pattern: '64')
File: webapp/platform/types/src/plugins.ts:32
```
'linux-amd64'?: string;
```

## Source 20: plugins.ts:33 > plugins.ts:33

### code search hit (pattern: '64')
File: webapp/platform/types/src/plugins.ts:33
```
'darwin-amd64'?: string;
```

## Source 21: plugins.ts:34 > plugins.ts:34

### code search hit (pattern: '64')
File: webapp/platform/types/src/plugins.ts:34
```
'windows-amd64'?: string;
```

## Source 22: security_guide_security_guide_index.md > Security Guide > Authentication and Access Control > User Password Requirements

Section: Security Guide > Authentication and Access Control > User Password Requirements

System administrators can configure user password settings to help safeguard the platform against a range of common attack vectors while maintaining usability and compliance with enterprise security policies:

- Enforcing longer passwords ensures a baseline level of strength for every user's credentials. Learn more about configuring a `minimum password length <administration-guide/configure/authentication-configuration-settings:minimum password length>`.
- Enforcing character complexity protects against attackers exploiting weak or overly simple passwords by enforcing passwords that resist dictionary attacks and common password vulnerabilities. Learn more about configuring `password requirements <administration-guide/configure/authentication-configuration-settings:password requirements>`.
- Limiting the number of failed authentication attempts before locking the account temporarily or permanently mitigates brute-force, where attackers attempt to guess passwords by repeatedly entering potential combinations. Learn more about configuring the `maximum number of login attempts <administration-guide/configure/authentication-configuration-settings:maximum login attempts>`.
- Enabling the forgot password flow adds a layer of convenience by ensuring users can reset their password when needed while preventing users from being locked out due to legitimate loss of credentials. Learn more about `enabling a password reset workflow <administration-guide/configure/authentication-configuration-settings:enable forgot password link>`.

## Source 23: utilities.ts:46 > utilities.ts:46

### code search hit (pattern: '72')
File: webapp/platform/types/src/utilities.ts:46
```
* Based on https://stackoverflow.com/a/49725198
```
