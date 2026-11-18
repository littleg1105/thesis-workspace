# Passages for story MM-RP-001

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: configure_authentication_configuration_settings.md > Authentication configuration settings > OAuth 2.0 > Select OAuth 2.0 service provider

Section: Authentication configuration settings > OAuth 2.0 > Select OAuth 2.0 service provider

</table> > [!NOTE]
> GitLab provides the [Application Secret Key](#gitlab-oauth-2-0-application-secret-key) along with the the ID. ##### GitLab OAuth 2.0 Application secret key

<table>
<colgroup>
<col style="width: 75%" />
<col style="width: 24%" />
</colgroup>
<tbody>
<tr>
<td><p>This setting holds the OAuth Application Secret Key from GitLab. The key is generated at the same time as the <strong>Application ID</strong> (see <a href="#gitlab-oauth-2-0-application-id">GitLab OAuth 2.0 Application ID</a>).</p>
<p>Enter the key provided by GitLab in the Mattermost System Console field, <code>config.json</code> setting, or Environment variable.</p>
<p>String input.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; OAuth 2.0 (or GitLab)</strong></li>
<li><code>config.json</code> setting: <code>GitLabSettings</code> &gt; <code>Secret</code></li>
<li>Environment variable: <code>MM_GITLABSETTINGS_SECRET</code></li>
</ul></td>
</tr>
</tbody>
</table>

##### GitLab OAuth 2.0 site URL

<table>
<colgroup>
<col style="width: 69%" />
<col style="width: 30%" />
</colgroup>
<tbody>
<tr>
<td>This setting holds the URL of your GitLab instance, e.g. <code>https://example.com:3000</code>. Use <code>http://</code> if SSL is not enabled on your GitLab instance.</td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; OAuth 2.0 (or GitLab)</strong></li>
<li><code>config.json</code> setting: N/A</li>
<li>Environment variable: N/A</li>
</ul></td>
</tr>
</tbody>
</table>

##### GitLab OAuth 2.0 User API endpoint

## Source 2: configure_authentication_configuration_settings.md > Authentication configuration settings > OAuth 2.0 > Select OAuth 2.0 service provider

Section: Authentication configuration settings > OAuth 2.0 > Select OAuth 2.0 service provider

</tbody> </table> #### GitLab OAuth 2.0 settings > [!NOTE]
> For Enterprise subscriptions, GitLab settings can be found under **OAuth 2.0** ##### Enable OAuth 2.0 authentication with GitLab

<table>
<colgroup>
<col style="width: 64%" />
<col style="width: 35%" />
</colgroup>
<tbody>
<tr>
<td><ul>
<li><strong>true</strong>: Allows team and account creation using GitLab OAuth authentication. Input the <strong>Secret</strong> and <strong>ID</strong> credentials to configure.</li>
<li><strong>false</strong>: <strong>(Default)</strong> Disables GitLab OAuth authentication.</li>
</ul></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; OAuth 2.0 (or GitLab)</strong></li>
<li><code>config.json</code> setting: <code>GitLabSettings</code> &gt; <code>Enable</code> &gt; <code>false</code></li>
<li>Environment variable: <code>MM_GITLABSETTINGS_ENABLE</code></li>
</ul></td>
</tr>
</tbody>
</table>

##### GitLab OAuth 2.0 Application ID

## Source 3: configure_authentication_configuration_settings.md > Authentication configuration settings > OAuth 2.0 > Select OAuth 2.0 service provider

Section: Authentication configuration settings > OAuth 2.0 > Select OAuth 2.0 service provider

<li>Environment variable: <code>MM_GITLABSETTINGS_AUTHENDPOINT</code></li> </ul></td> </tr> </tbody> </table> ##### GitLab OAuth 2.0 Token endpoint

<table>
<colgroup>
<col style="width: 72%" />
<col style="width: 27%" />
</colgroup>
<tbody>
<tr>
<td><p>This setting holds the URL of your GitLab OAuth Token endpoint, e.g. <code>https://&lt;your-gitlab-url&gt;/oauth/token</code>. Use <code>http://</code> if SSL is not enabled on your GitLab instance.</p>
<p>Enter the URL in the Mattermost System Console field, <code>config.json</code> setting, or Environment variable.</p>
<p>String input.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; OAuth 2.0 (or GitLab)</strong></li>
<li><code>config.json</code> setting: <code>GitLabSettings</code> &gt; <code>TokenEndpoint</code></li>
<li>Environment variable: <code>MM_GITLABSETTINGS_TOKENENDPOINT</code></li>
</ul></td>
</tr>
</tbody>
</table>

#### Google OAuth 2.0 settings

##### Enable OAuth 2.0 authentication with Google

## Source 4: configure_authentication_configuration_settings.md > Authentication configuration settings > OAuth 2.0 > Select OAuth 2.0 service provider

Section: Authentication configuration settings > OAuth 2.0 > Select OAuth 2.0 service provider

<li>Environment variable: <code>MM_GITLABSETTINGS_ENABLE</code></li> </ul></td> </tr> </tbody> </table> ##### GitLab OAuth 2.0 Application ID

<table>
<colgroup>
<col style="width: 69%" />
<col style="width: 30%" />
</colgroup>
<tbody>
<tr>
<td><p>This setting holds the OAuth Application ID from GitLab. Generate the ID by these steps:</p>
<ol type="1">
<li>Login to your GitLab account.</li>
<li>Go to <strong>Profile Settings &gt; Applications &gt; New Application</strong> and enter a name.</li>
<li>Enter the Redirect URLs: <code>https://&lt;your-mattermost-url&gt;/login/gitlab/complete</code> and <code>https://&lt;your-mattermost-url&gt;/signup/gitlab/complete</code>.</li>
<li>Take the Application ID provided by GitLab and enter it in the Mattermost System Console field, <code>config.json</code> setting, or Environment variable.</li>
</ol>
<p>String input.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; OAuth 2.0 (or GitLab)</strong></li>
<li><code>config.json</code> setting: <code>GitLabSettings</code> &gt; <code>Id</code></li>
<li>Environment variable: <code>MM_GITLABSETTINGS_ID</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> GitLab provides the [Application Secret Key](#gitlab-oauth-2-0-application-secret-key) along with the the ID.

##### GitLab OAuth 2.0 Application secret key

## Source 5: configure_authentication_configuration_settings.md > Authentication configuration settings > OAuth 2.0 > Select OAuth 2.0 service provider

Section: Authentication configuration settings > OAuth 2.0 > Select OAuth 2.0 service provider

setting: N/A</li> <li>Environment variable: N/A</li> </ul></td> </tr> </tbody> </table> ##### GitLab OAuth 2.0 User API endpoint

<table>
<colgroup>
<col style="width: 70%" />
<col style="width: 29%" />
</colgroup>
<tbody>
<tr>
<td><p>This setting holds the URL of your GitLab User API endpoint, e.g. <code>https://&lt;your-gitlab-url&gt;/api/v3/user</code>. Use <code>http://</code> if SSL is not enabled on your GitLab instance.</p>
<p>Enter the URL in the Mattermost System Console field, <code>config.json</code> setting, or Environment variable.</p>
<p>String input.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; OAuth 2.0 (or GitLab)</strong></li>
<li><code>config.json</code> setting: <code>GitLabSettings</code> &gt; <code>UserAPIEndpoint</code></li>
<li>Environment variable: <code>MM_GITLABSETTINGS_USERAPIENDPOINT</code></li>
</ul></td>
</tr>
</tbody>
</table>

##### GitLab OAuth 2.0 Auth endpoint

## Source 6: configure_authentication_configuration_settings.md > Authentication configuration settings > OpenID Connect > Select OpenID Connect service provider

Section: Authentication configuration settings > OpenID Connect > Select OpenID Connect service provider

&gt; <code>false</code></li> <li>Environment variable: <code>MM_GITLABSETTINGS_ENABLE</code></li> </ul></td> </tr> </tbody> </table>

> [!NOTE]
> See the `GitLab Single Sign-On </administration-guide/onboard/sso-gitlab>` documentation for details.

##### GitLab OpenID site URL

<table>
<colgroup>
<col style="width: 60%" />
<col style="width: 40%" />
</colgroup>
<tbody>
<tr>
<td><p>This setting stores the URL of your GitLab instance, e.g. <strong>https://example.com:3000</strong>.</p>
<p>String input.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; OpenID Connect</strong></li>
<li><code>config.json</code> setting: N/A</li>
<li>Environment variable: N/A</li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> See **Step 2** of the `GitLab Single Sign-On </administration-guide/onboard/sso-gitlab>` documentation for details.

##### GitLab OpenID Discovery endpoint

<table>
<colgroup>
<col style="width: 54%" />
<col style="width: 45%" />
</colgroup>
<tbody>
<tr>
<td><p>This setting is prepopulated with the Discovery Endpoint for GitLab OpenID Connect.</p>
<p>String input. Default is <code>https://gitlab.com/.well-known/openid-configuration</code></p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; OpenID Connect</strong></li>
<li><code>config.json</code> setting: <code>GitLabSettings</code> &gt; <code>DiscoveryEndpoint</code></li>
<li>Environment variable: <code>MM_GITLABSETTINGS_DISCOVERYENDPOINT</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> See **Step 2** of the `GitLab Single Sign-On </administration-guide/onboard/sso-gitlab>` documentation for details.

##### GitLab OpenID Client ID

## Source 7: configure_authentication_configuration_settings.md > Authentication configuration settings > OpenID Connect > Select OpenID Connect service provider

Section: Authentication configuration settings > OpenID Connect > Select OpenID Connect service provider

</tbody> </table> > [!NOTE]
> See **Step 2** of the `GitLab Single Sign-On </administration-guide/onboard/sso-gitlab>` documentation for details. ##### GitLab OpenID use preferred username

<table>
<colgroup>
<col style="width: 56%" />
<col style="width: 43%" />
</colgroup>
<tbody>
<tr>
<td colspan="2"><ul>
<li><strong>true</strong>: Mattermost uses the <code>preferred_username</code> claim from the GitLab OpenID token as the Mattermost | - System Config path: <strong>Authentication &gt; OpenID Connect</strong> |
username. | - <code>config.json</code> setting: <code>GitLabSettings</code> &gt; <code>UsePreferredUsername</code> &gt; <code>false</code></li>
<li><strong>false</strong>: <strong>(Default)</strong> Mattermost does not use the <code>preferred_username</code> claim for username assignment. | - Environment variable: <code>MM_GITLABSETTINGS_USEPREFERREDUSERNAME</code></li>
</ul></td>
</tr>
</tbody>
</table>

#### Google OpenID settings

##### Enable OpenID Connect authentication with Google

> - **true**: Allow team creation and account signup using Google OpenID Connect.
> - **false**: **(Default)** Google OpenID Connect cannot be used for team creation or account signup.

## Source 8: configure_authentication_configuration_settings.md > Authentication configuration settings > OpenID Connect > Select OpenID Connect service provider

Section: Authentication configuration settings > OpenID Connect > Select OpenID Connect service provider

</tr> </tbody> </table> > [!NOTE]
> See **Step 2** of the `GitLab Single Sign-On </administration-guide/onboard/sso-gitlab>` documentation for details. ##### GitLab OpenID Client ID

<table>
<colgroup>
<col style="width: 46%" />
<col style="width: 53%" />
</colgroup>
<tbody>
<tr>
<td><p>This setting stores the <strong>Application ID</strong> generated by GitLab.</p>
<p>String input.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; OpenID Connect</strong></li>
<li><code>config.json</code> setting: <code>GitLabSettings</code> &gt; <code>Id</code></li>
<li>Environment variable: <code>MM_GITLABSETTINGS_ID</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> See **Step 2** of the `GitLab Single Sign-On </administration-guide/onboard/sso-gitlab>` documentation for details.

##### GitLab OpenID Client secret

<table>
<colgroup>
<col style="width: 52%" />
<col style="width: 47%" />
</colgroup>
<tbody>
<tr>
<td><p>This setting stores the <strong>Application Secret Key</strong> generated by GitLab.</p>
<p>String input.</p></td>
<td><ul>
<li>System Config path: <strong>Authentication &gt; OpenID Connect</strong></li>
<li><code>config.json</code> setting: <code>GitLabSettings</code> &gt; <code>Secret</code></li>
<li>Environment variable: <code>MM_GITLABSETTINGS_SECRET</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> See **Step 2** of the `GitLab Single Sign-On </administration-guide/onboard/sso-gitlab>` documentation for details.

##### GitLab OpenID use preferred username

## Source 9: configure_authentication_configuration_settings.md > Authentication configuration settings > Signup

Section: Authentication configuration settings > Signup

Access the following configuration settings in the System Console by going to **Authentication \> Signup**.

## Source 10: configure_environment_configuration_settings.md > Environment configuration settings > Session lengths > Session length for SSO

Section: Environment configuration settings > Session lengths > Session length for SSO

<table>
<colgroup>
<col style="width: 41%" />
<col style="width: 58%" />
</colgroup>
<tbody>
<tr>
<td><p>Set the number of hours from the last time a user entered
their SSO credentials to the expiry of the user’s session.
This setting defines the session length for SSO
authentication, such as SAML, GitLab, and OAuth 2.0.</p>
<p>Numerical input in hours. Default is <strong>720</strong> hours.
Numbers as decimals are also valid values for this
configuration setting.</p></td>
<td><ul>
<li>System Config path: <strong>Environment &gt; Session Lengths</strong></li>
<li><code>config.json</code> setting: <code>ServiceSettings</code> &gt; <code>SessionLengthSSOInHours</code> &gt; <code>720</code></li>
<li>Environment variable: <code>MM_SERVICESETTINGS_SESSIONLENGTHSSOINHOURS</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> - After changing this setting, the new session length takes effect after the next time the user enters their credentials.
> - If the authentication method is SAML, GitLab, or OAuth 2.0, users may automatically be logged back in to Mattermost if they are already logged in to SAML, GitLab, or with OAuth 2.0.

## Source 11: configure_environment_configuration_settings.md > Environment configuration settings > Web server > Site URL

Section: Environment configuration settings > Web server > Site URL

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<td><p>The URL that users use to access Mattermost.
The port number is required if it’s not a standard port,
such as 80 or 443. This field is required.</p>
<p>Select the <strong>Test Live URL</strong> button in the System Console
to validate the Site URL.</p></td>
<td><ul>
<li>System Config path: <strong>Environment &gt; Web Server</strong></li>
<li><code>config.json</code> setting: <code>ServiceSettings</code> &gt; <code>SiteURL</code></li>
<li>Environment variable: <code>MM_SERVICESETTINGS_SITEURL</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> - The URL may contain a subpath, such as `https://example.com/company/mattermost`.
> - If you change the Site URL value, log out of the Desktop App, and sign back in using the new domain.
> - If Site URL is not set:
>   - Email notifications will contain broken links, and email batching will not work.
>   - Authentication via OAuth 2.0, including GitLab, Google, and Entra ID, will fail.
>   - Plugins may not work as expected.

## Source 12: configure_environment_configuration_settings.md > Environment configuration settings > config.json-only settings > Enable dedicated export filestore target

Section: Environment configuration settings > config.json-only settings > Enable dedicated export filestore target

<li><strong>False</strong>: (<strong>Default</strong>) Standard <code class="interpreted-text" role="ref">file storage &lt;administration-guide/configure/environment-configuration-settings:file storage&gt;</code> is used.

Standard file storage will also be used when the configuration setting
or value is omitted.</li>
</ul></td>
<td><ul>
<li>System Config path: <strong>N/A</strong></li>
<li><code>config.json</code> setting: <code>FileSettings</code> &gt; <code>DedicatedExportStore</code></li>
<li>Environment variable: <code>MM_FILESETTINGS_DEDICATEDEXPORTSTORE</code></li>
</ul></td>
</tr>
</tbody>
</table>

> [!NOTE]
> - When an alternate filestore target is configured, Mattermost Cloud admins can generate an S3 presigned URL for exports using the `/exportlink [job-id|zip file|latest]` slash command. See the `Mattermost data migration <administration-guide/manage/cloud-data-export:create the export>` documentation for details. Alternatively, Cloud and self-hosted admins can use the `mmctl export generate-presigned-url <administration-guide/manage/mmctl-command-line-tool:mmctl export generate-presigned-url>` command to generate a presigned URL directly from mmctl.
> - Generating an S3 presigned URL requires the feature flag `EnableExportDirectDownload` to be set to `true`, the storage must be compatible with generating an S3 link, and this experimental configuration setting must be set to `true`. Presigned URLs for exports aren't supported for systems with shared storage.

## Source 13: constants.tsx:1601 > constants.tsx:1601

### code search hit (pattern: 'gitlab')
File: webapp/channels/src/utils/constants.tsx:1601
```
GITLAB_SERVICE: 'gitlab',
```

## Source 14: user.go:268 > user.go:268

### code search hit (pattern: 'migrate-auth')
File: server/cmd/mmctl/commands/user.go:268
Source code, not documentation. Lines 265 to 271 of the file. The search found line 268.
```
265: `
266: 
267: var MigrateAuthCmd = &cobra.Command{
268: 	Use:     "migrate-auth [from_auth] [to_auth] [migration-options]",
269: 	Aliases: []string{"migrate_auth"},
270: 	Short:   "Mass migrate user accounts authentication type",
271: 	Long:    migrateAuthCmdDoc,
```

## Source 15: user.go:268 > user.go:268

### code search hit (pattern: 'migrate-auth')
File: server/cmd/mmctl/commands/user.go:268
```
Use:     "migrate-auth [from_auth] [to_auth] [migration-options]",
```

## Source 16: user.go:272 > user.go:272

### code search hit (pattern: 'migrate-auth')
File: server/cmd/mmctl/commands/user.go:272
Source code, not documentation. Lines 269 to 275 of the file. The search found line 272.
```
269: 	Aliases: []string{"migrate_auth"},
270: 	Short:   "Mass migrate user accounts authentication type",
271: 	Long:    migrateAuthCmdDoc,
272: 	Example: "user migrate-auth email saml users.json",
273: 	Args: func(command *cobra.Command, args []string) error {
274: 		if len(args) < 2 {
275: 			return errors.New("auth migration requires at least 2 arguments")
```

## Source 17: user.go:272 > user.go:272

### code search hit (pattern: 'migrate-auth')
File: server/cmd/mmctl/commands/user.go:272
```
Example: "user migrate-auth email saml users.json",
```

## Source 18: user.go:390 > user.go:390

### code search hit (pattern: 'migrate-auth')
File: server/cmd/mmctl/commands/user.go:390
Source code, not documentation. Lines 387 to 393 of the file. The search found line 390.
Line 345 starts the enclosing block: func init() {
```
387: 	MigrateAuthCmd.Flags().Bool("auto", false, "Automatically migrate all users. Assumes the usernames and emails are identical between Mattermost and SAML services. (saml only)")
388: 	MigrateAuthCmd.Flags().Bool("confirm", false, "Confirm you really want to proceed with auto migration. (saml only)")
389: 	MigrateAuthCmd.SetHelpTemplate(`Usage:
390:   mmctl user migrate-auth [from_auth] [to_auth] [migration-options] [flags]
391: 
392: Examples:
393:   mmctl {{.Example}}
```

## Source 19: user.go:390 > user.go:390

### code search hit (pattern: 'migrate-auth')
File: server/cmd/mmctl/commands/user.go:390
```
mmctl user migrate-auth [from_auth] [to_auth] [migration-options] [flags]
```
