# Passages for story MM-RP-004

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: admin.ts:59 > admin.ts:59

### code search hit (pattern: 'ldap')
File: webapp/platform/types/src/admin.ts:59
```
ldapGroups: Record<string, MixedUnlinkedGroupRedux>;
```

## Source 2: configure_authentication_configuration_settings.md > Authentication configuration settings > AD/LDAP > Connection settings

Section: Authentication configuration settings > AD/LDAP > Connection settings

&gt; <code>PrivateKeyFile</code></li> <li>Environment variable: <code>MM_LDAPSETTINGS_PRIVATEKEYFILE</code></li> </ul></td> </tr> </tbody> </table> #### Public certificate

<table>
<colgroup>
<col style="width: 69%" />
<col style="width: 30%" />
</colgroup>
<tbody>
<tr>
<td><p>Use this setting to upload the public TLS certificate from your LDAP authentication provider, if TLS client certificates are the primary authentication mechanism.</p>
<p>String input.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; AD/LDAP</strong></li>
<li><code>config.json</code> setting: <code>LdapSettings</code> &gt; <code>PublicCertificateFile</code></li>
<li>Environment variable: <code>MM_LDAPSETTINGS_PUBLICCERTIFICATEFILE</code></li>
</ul></td>
</tr>
</tbody>
</table>

#### Maximum login attempts

<table>
<colgroup>
<col style="width: 65%" />
<col style="width: 34%" />
</colgroup>
<tbody>
<tr>
<td><p>This setting determines the number of failed sign-in attempts a user can make before being locked out and required to go through a password reset by email.</p>
<p>You can unlock the account in System Console on the users page. Setting this value lower than your LDAP maximum login attempts ensures that the users
won't be locked out of your LDAP server because of failed login attempts in Mattermost.</p>
<p>Numerical input. Default is <strong>10</strong>.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; AD/LDAP</strong></li>
<li><code>config.json</code> setting: <code>LdapSettings</code> &gt; <code>MaximumLoginAttempts</code> &gt; <code>10</code></li>
<li>Environment variable: <code>MM_LDAPSETTINGS_MAXIMUMLOGINATTEMPTS</code></li>
</ul></td>
</tr>
</tbody>
</table>

## Source 3: configure_authentication_configuration_settings.md > Authentication configuration settings > Email

Section: Authentication configuration settings > Email

Access the following configuration settings in the System Console by going to **Authentication \> Email**.

## Source 4: configure_authentication_configuration_settings.md > Authentication configuration settings > Password > Enable forgot password link

Section: Authentication configuration settings > Password > Enable forgot password link

<table>
<colgroup>
<col style="width: 49%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<td><ul>
<li><strong>true</strong>: <strong>(Default)</strong> Displays the <strong>Forget Password</strong> link on the
Mattermost login page.</li>
<li><strong>false</strong>: Hides the <strong>Forgot Password</strong> link from the Mattermost login page.</li>
</ul></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; Enable forgot password link</strong></li>
<li><code>config.json</code> setting: <code>LdapSettings</code> &gt; <code>ForgotPasswordLink</code> &gt; <code>true</code></li>
<li>Environment variable: <code>MM_LDAPSETTINGS_FORGOTPASSWORDLINK</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> You can customize the **Forgot Password** link URL by going to **Site Configuration \> Customization \> Forgot Password Custom Link**.
> See the `configuration <administration-guide/configure/site-configuration-settings:forgot password custom link>` documentation for details.

------------------------------------------------------------------------

## Source 5: configure_authentication_configuration_settings.md > Authentication configuration settings > Password > Maximum login attempts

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

## Source 7: configure_authentication_configuration_settings.md > Authentication configuration settings > Signup

Section: Authentication configuration settings > Signup

Access the following configuration settings in the System Console by going to **Authentication \> Signup**.

## Source 8: configure_site_configuration_settings.md > Site configuration settings > Customization > About link

Section: Site configuration settings > Customization > About link

<table>
<colgroup>
<col style="width: 77%" />
<col style="width: 22%" />
</colgroup>
<tbody>
<tr>
<td><p>This field sets the URL for a page containing general information about a self-hosted site. A link to the About page appears at the bottom of the sign-up and login pages. If this field is empty the link does not appear.</p>
<p>String input. Default is <code>https://about.mattermost.com/default-about/</code>.</p></td>
<td><ul>
<li>System Config path: <strong>Site Configuration &gt; Customization</strong></li>
<li><code>config.json</code> setting: <code>SupportSettings</code> &gt; <code>AboutLink</code></li>
<li>Environment variable: <code>MM_SUPPORTSETTINGS_ABOUTLINK</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> This setting is applicable to self-hosted deployments only.

## Source 9: configure_site_configuration_settings.md > Site configuration settings > Customization > Forgot Password custom link

Section: Site configuration settings > Customization > Forgot Password custom link

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<td><p>When the <strong>Forgot Password</strong> link is enabled on the Mattermost login page,
users are taken to a custom URL to recover or change their password.</p>
<p>Leave this field blank to use Mattermost's Password Reset workflow.</p></td>
<td><ul>
<li>System Config path: <strong>Site Configuration &gt; Forgot password custom link</strong></li>
<li><code>config.json</code> setting: <code>SupportSettings</code> &gt; <code>ForgetPasswordLink</code></li>
<li>Environment variable: <code>MM_SUPPORTSETTINGS_FORGETPASSWORDLINK</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> This configuration setting applies to all Mattermost clients, including web, desktop app, and mobile app. You can control whether the **Forgot Password** link is visible or hidden in clients by going to **Authentication \> Password \> Enable Forgot Password Link**. See the `configuration <administration-guide/configure/authentication-configuration-settings:enable forgot password link>` documentation for details.

## Source 10: configure_site_configuration_settings.md > Site configuration settings > Customization > Help link

Section: Site configuration settings > Customization > Help link

<table>
<colgroup>
<col style="width: 70%" />
<col style="width: 29%" />
</colgroup>
<tbody>
<tr>
<td><p>This field sets the URL for the Help link on the login and sign up pages, as well as the <strong>Help Resources</strong> link under the <strong>Help</strong> menu in the channel header.</p>
<p>String input. Default is <code>https://about.mattermost.com/default-help/</code>.</p></td>
<td><ul>
<li>System Config path: <strong>Site Configuration &gt; Customization</strong></li>
<li><code>config.json</code> setting: <code>SupportSettings</code> &gt; <code>HelpLink</code></li>
<li>Environment variable: <code>MM_SUPPORTSETTINGS_HELPLINK</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> If this value is empty, the Help link is hidden on the login and sign up pages. However, the **Help Resources** link remains available under the **Help** menu.

## Source 11: configure_site_configuration_settings.md > Site configuration settings > Customization > Mattermost apps download page link

Section: Site configuration settings > Customization > Mattermost apps download page link

<table>
<colgroup>
<col style="width: 63%" />
<col style="width: 36%" />
</colgroup>
<tbody>
<tr>
<td><p>This field sets the URL for the Download Apps link in the <strong>Product</strong> menu. If this field is empty, the link does not appear.</p>
<p>If you have an Enterprise App Store, set the link to the appropriate download page for your Mattermost apps.</p>
<p>String input. Default is <code>https://mattermost.com/pl/download-apps</code>.</p></td>
<td><ul>
<li>System Config path: <strong>Site Configuration &gt; Customization</strong></li>
<li><code>config.json</code> setting: <code>NativeAppSettings</code> &gt; <code>AppDownloadLink</code></li>
<li>Environment variable: <code>MM_NATIVEAPPSETTINGS_APPDOWNLOADLINK</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> This setting is applicable to self-hosted deployments only.

## Source 12: configure_site_configuration_settings.md > Site configuration settings > Customization > Privacy Policy link

Section: Site configuration settings > Customization > Privacy Policy link

<table>
<colgroup>
<col style="width: 72%" />
<col style="width: 27%" />
</colgroup>
<tbody>
<tr>
<td><p>This field sets the URL for the Privacy Policy of a self-hosted site. A link to the policy appears at the bottom of the sign-up and login pages. If this field is empty, the link does not appear.</p>
<p>String input. Default is <code>https://about.mattermost.com/default-privacy-policy/</code>.</p></td>
<td><ul>
<li>System Config path: <strong>Site Configuration &gt; Customization</strong></li>
<li><code>config.json</code> setting: <code>SupportSettings</code> &gt; <code>PrivacyPolicyLink</code></li>
<li>Environment variable: <code>MM_SUPPORTSETTINGS_PRIVACYPOLICYLINK</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> \- This setting is applicable to self-hosted deployments only and doesn't change the **Privacy Policy** link in the **About Mattermost** window.

## Source 13: configure_site_configuration_settings.md > Site configuration settings > Customization > Report a Problem

Section: Site configuration settings > Customization > Report a Problem

With self-hosted deployments, you can specify how the **Report a Problem** option behaves in the Mattermost app via the **Help** menu:

- **Default link**: Uses the default Mattermost URL to report a problem. Customers with a Mattermost subscription are directed to the [Mattermost Support Portal](https://support.mattermost.com/hc/en-us/requests/new). Community deployments are directed to [create a new issue on the Mattermost GitHub repository](https://github.com/mattermost/mattermost/issues/new).
- **Email address**: Enables you to `enter an email address <administration-guide/configure/site-configuration-settings:report a problem email address>` that users will be prompted to send a message to when they choose **Report a Problem** in Mattermost.
- **Custom link**: Enables you to `enter a URL <administration-guide/configure/site-configuration-settings:report a problem link>` that users will be directed to when they choose **Report a Problem** in Mattermost.
- **Hide link**: Removes the **Report a Problem** option from Mattermost.

## Source 14: configure_site_configuration_settings.md > Site configuration settings > Customization > Terms of Use link

Section: Site configuration settings > Customization > Terms of Use link

<table>
<colgroup>
<col style="width: 85%" />
<col style="width: 14%" />
</colgroup>
<tbody>
<tr>
<td><p>This field sets the URL for the Terms of Use of a self-hosted site. A link to the terms appears at the bottom of the sign-up and login pages.</p>
<p>The default URL links to a <a href="https://mattermost.com/terms-of-use/">Terms of Use</a> page hosted on <code>mattermost.com</code>. This includes the Mattermost Acceptable Use Policy explaining the terms under which Mattermost software is provided to end users. If you change the default link to add your own terms, the new terms <strong>must include a link</strong> to the default terms so end users are aware of the Mattermost Acceptable Use Policy.</p>
<p>String input. Default is <code>https://about.mattermost.com/default-terms/</code>.</p></td>
<td><ul>
<li>System Config path: <strong>Site Configuration &gt; Customization</strong></li>
<li><code>config.json</code> setting: <code>SupportSettings</code> &gt; <code>TermsOfServiceLink</code></li>
<li>Environment variable: <code>MM_SUPPORTSETTINGS_TERMSOFSERVICELINK</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> \- Customers with a Mattermost subscription may replace or override the Acceptable Use Policy with their own acceptable use or conduct policies, based on contractual terms with Mattermost, so long as your own terms either incorporate the Acceptable Use Policy or include equivalent terms. If you change the default link to add your own terms for using the service you provide, your new terms must include a [link to the default terms](https://mattermost.com/terms-of-use/#acceptable-use-policy) so end users are aware of the Mattermost Acceptable Use Policy for Mattermost software.
> - This setting is applicable to self-hosted deployments only and doesn't change the **Terms of Use** link in the **About Mattermost** window.

## Source 15: constants.tsx:460 > constants.tsx:460

### code search hit (pattern: 'reset.?password')
File: webapp/channels/src/utils/constants.tsx:460
```
RESET_PASSWORD_MODAL: 'reset_password_modal',
```

## Source 16: constants.tsx:460 > constants.tsx:460

### code search hit (pattern: 'reset_password')
File: webapp/channels/src/utils/constants.tsx:460
```
RESET_PASSWORD_MODAL: 'reset_password_modal',
```

## Source 17: holders.ts:133 > holders.ts:133

### code search hit (pattern: 'reset.?password')
File: webapp/channels/src/components/audit_table/holders.ts:133
```
defaultMessage: 'Attempted to reset password',
```

## Source 18: root.test.tsx:377 > root.test.tsx:377

### code search hit (pattern: 'reset_password')
File: webapp/channels/src/components/root/root.test.tsx:377
```
expect(doesRouteBelongToTeamControllerRoutes('/reset_password_complete')).toBe(false);
```

## Source 19: security_guide_security_guide_index.md > Security Guide > Authentication and Access Control > User Password Requirements

Section: Security Guide > Authentication and Access Control > User Password Requirements

System administrators can configure user password settings to help safeguard the platform against a range of common attack vectors while maintaining usability and compliance with enterprise security policies:

- Enforcing longer passwords ensures a baseline level of strength for every user's credentials. Learn more about configuring a `minimum password length <administration-guide/configure/authentication-configuration-settings:minimum password length>`.
- Enforcing character complexity protects against attackers exploiting weak or overly simple passwords by enforcing passwords that resist dictionary attacks and common password vulnerabilities. Learn more about configuring `password requirements <administration-guide/configure/authentication-configuration-settings:password requirements>`.
- Limiting the number of failed authentication attempts before locking the account temporarily or permanently mitigates brute-force, where attackers attempt to guess passwords by repeatedly entering potential combinations. Learn more about configuring the `maximum number of login attempts <administration-guide/configure/authentication-configuration-settings:maximum login attempts>`.
- Enabling the forgot password flow adds a layer of convenience by ensuring users can reset their password when needed while preventing users from being locked out due to legitimate loss of credentials. Learn more about `enabling a password reset workflow <administration-guide/configure/authentication-configuration-settings:enable forgot password link>`.

## Source 20: user_row.tsx:159 > user_row.tsx:159

### code search hit (pattern: 'password_reset')
File: webapp/channels/src/components/audit_table/user_row/user_row.tsx:159
```
case '/users/send_password_reset':
```

## Source 21: user_row.tsx:170 > user_row.tsx:170

### code search hit (pattern: 'reset.?password')
File: webapp/channels/src/components/audit_table/user_row/user_row.tsx:170
```
case '/users/reset_password':
```

## Source 22: user_row.tsx:170 > user_row.tsx:170

### code search hit (pattern: 'reset_password')
File: webapp/channels/src/components/audit_table/user_row/user_row.tsx:170
```
case '/users/reset_password':
```
