# Passages for story GR-RP-004

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: _index.md > default section > Configuration options > `[auth.proxy]`

Section: default section > Configuration options > `[auth.proxy]`

Refer to [Auth proxy authentication](../configure-access/configure-authentication/auth-proxy/) for detailed instructions.

<hr />

## Source 2: admin_test.go:31 > admin_test.go:31

### code search hit (pattern: 'auth\\.proxy')
File: pkg/api/admin_test.go:31
```
expectedBody: `{"auth.proxy":{"enable_login_token":"false","enabled":"false"},"auth.saml":{"allow_idp_initiated":"false","enabled":"true"}}`,
```

## Source 3: admin_test.go:51 > admin_test.go:51

### code search hit (pattern: 'auth\\.proxy')
File: pkg/api/admin_test.go:51
```
desc:         "should only partial properties from auth.saml and auth.proxy settings",
```

## Source 4: admin_test.go:53 > admin_test.go:53

### code search hit (pattern: 'auth\\.proxy')
File: pkg/api/admin_test.go:53
```
expectedBody: `{"auth.proxy":{"enable_login_token":"false"},"auth.saml":{"enabled":"true"}}`,
```

## Source 5: catalogPlugin.mock.ts:400 > catalogPlugin.mock.ts:400

### code search hit (pattern: 'role.*expression')
File: public/app/features/plugins/admin/mocks/catalogPlugin.mock.ts:400
```
'<h2>Grafana 10 breaking change: update Redshift datasource plugin to &gt;=1.8.3</h2>\n<p>Grafana 10.0.0 was shipped with the new React 18 upgrade. Changes in batching of state updates in React 18 cause a bug in the query editor in Redshift versions &lt;=1.8.2 If you’re using Grafana@&gt;=10.0.0, please update your plugin to version 1.8.3 or higher in your Grafana instance management console.</p>\n<h1>Redshift data source for Grafana</h1>\n<p>The Redshift data source plugin allows you to query and visualize Redshift data metrics from within Grafana.</p>\n<p>This topic explains options, variabl
```

## Source 6: index.md > Configure GitHub OAuth authentication > Configure GitHub authentication client using the Grafana configuration file > Configure role mapping

Section: Configure GitHub OAuth authentication > Configure GitHub authentication client using the Grafana configuration file > Configure role mapping

Unless the `skip_org_role_sync` option is enabled, the user's role will be set to the role retrieved from GitHub upon user login.

The user's role is retrieved using a [JMESPath](http://jmespath.org/examples.html) expression from the `role_attribute_path` configuration option.
To map the server administrator role, use the `allow_assign_grafana_admin` configuration option.
Refer to [configuration options](#configuration-options) for more information.

If no valid role is found, the user is assigned the role specified by [the `auto_assign_org_role` option](../../../configure-grafana/#auto_assign_org_role).
You can disable this default role assignment by setting `role_attribute_strict = true`. This setting denies user access if no role or an invalid role is returned after evaluating the `role_attribute_path` and the `org_mapping` expressions.

You can use the `org_mapping` configuration options to assign the user to organizations and specify their role based on their GitHub team membership. For more information, refer to [Org roles mapping example](#org-roles-mapping-example). If both org role mapping (`org_mapping`) and the regular role mapping (`role_attribute_path`) are specified, then the user will get the highest of the two mapped roles.

To ease configuration of a proper JMESPath expression, go to [JMESPath](http://jmespath.org/) to test and evaluate expressions with custom payloads.

#### Role mapping examples

This section includes examples of JMESPath expressions used for role mapping.

##### Org roles mapping example

The GitHub integration uses the external users' teams in the `org_mapping` configuration to map organizations and roles based on their GitHub team membership.

In this example, the user has been granted the role of a `Viewer` in the `org_foo` organization, and the role of an `Editor` in the `org_bar` and `org_baz` orgs.

The external user is part of the following GitHub teams: `@my-github-organization/my-github-team-1` and `@my-github-organization/my-github-team-2`.

Config:

```ini
org_mapping = @my-github-organization/my-github-team-1:org_foo:Viewer @my-github-organization/my-github-team-2:org_bar:Editor *:org_baz:Editor
```

## Source 7: index.md > Configure Okta OIDC authentication > Configure Okta authentication client using the Grafana configuration file > Configure role mapping

Section: Configure Okta OIDC authentication > Configure Okta authentication client using the Grafana configuration file > Configure role mapping

{{< admonition type="note" >}}
Unless `skip_org_role_sync` option is enabled, the user's role will be set to the role retrieved from the auth provider upon user login.
{{< /admonition >}}

The user's role is retrieved using a [JMESPath](http://jmespath.org/examples.html) expression from the `role_attribute_path` configuration option against the `api_url` (`/userinfo` OIDC endpoint) endpoint payload.

If no valid role is found, the user is assigned the role specified by [the `auto_assign_org_role` option](../../../configure-grafana/#auto_assign_org_role).
You can disable this default role assignment by setting `role_attribute_strict = true`. This setting denies user access if no role or an invalid role is returned after evaluating the `role_attribute_path` and the `org_mapping` expressions.

You can use the `org_attribute_path` and `org_mapping` configuration options to assign the user to organizations and specify their role. For more information, refer to [Org roles mapping example](#org-roles-mapping-example). If both org role mapping (`org_mapping`) and the regular role mapping (`role_attribute_path`) are specified, then the user will get the highest of the two mapped roles.

To allow mapping Grafana server administrator role, use the `allow_assign_grafana_admin` configuration option.
Refer to [configuration options](../generic-oauth/#configuration-options) for more information.

In [Create an Okta app](#create-an-okta-app), you created a custom attribute in Okta to store the role. You can use this attribute to map the role to a Grafana role by setting the `role_attribute_path` configuration option to the custom attribute name: `role_attribute_path = grafana_role`.

If you want to map the role based on the user's group, you can use the `groups` attribute from the user info endpoint. An example of this is `role_attribute_path = contains(groups[*], 'Example::DevOps') && 'Admin' || 'None'`. You can find more examples of JMESPath expressions on the Generic OAuth page for [JMESPath examples](../generic-oauth/#role-mapping-examples).

## Source 8: index.md > Configure auth proxy authentication

Section: Configure auth proxy authentication

You can configure Grafana to let a HTTP reverse proxy handle authentication. Popular web servers have a very
extensive list of pluggable authentication modules, and any of them can be used with the AuthProxy feature.
Below we detail the configuration options for auth proxy.

```bash
[auth.proxy]

## Source 9: index.md > email_attribute_path = user.email > Configure role mapping

Section: email_attribute_path = user.email > Configure role mapping

Unless `skip_org_role_sync` option is enabled, the user's role will be set to the role retrieved from the auth provider upon user login.

The user's role is retrieved using a [JMESPath](http://jmespath.org/examples.html) expression from the `role_attribute_path` configuration option.
Grafana will first evaluate the expression using the OAuth2 ID token. If no role is found, the expression will be evaluated using the user information obtained from the UserInfo endpoint. If still no role is found, the expression will be evaluated using the OAuth2 access token.
To map the server administrator role, use the `allow_assign_grafana_admin` configuration option.
Refer to [configuration options](#configuration-options) for more information.

If no valid role is found, the user is assigned the role specified by [the `auto_assign_org_role` option](../../../configure-grafana/#auto_assign_org_role).
You can disable this default role assignment by setting `role_attribute_strict = true`. This setting denies user access if no role or an invalid role is returned after evaluating the `role_attribute_path` and the `org_mapping` expressions.

You can use the `org_attribute_path` and `org_mapping` configuration options to assign the user to organizations and specify their role. For more information, refer to [Org roles mapping example](#org-roles-mapping-example). If both org role mapping (`org_mapping`) and the regular role mapping (`role_attribute_path`) are specified, then the user will get the highest of the two mapped roles.

To ease configuration of a proper JMESPath expression, go to [JMESPath](http://jmespath.org/) to test and evaluate expressions with custom payloads.

{{< admonition type="note" >}}
When using `org_attribute_path`, the value returned by the JMESPath expression must be an array, not a string.
{{< /admonition >}}

#### Role mapping examples

This section includes examples of JMESPath expressions used for role mapping.

##### Map user organization role

In this example, the user has been granted the role of an `Editor`. The role assigned is based on the value of the property `role`, which must be a valid Grafana role such as `Admin`, `Editor`, `Viewer` or `None`.

Payload:

```json
{
    ...
    "role": "Editor",
    ...
}
```

Config:

## Source 10: setup-grafana/configure-access/configure-authentication/generic-oauth/index.md > email_attribute_path = user.email

Section: email_attribute_path = user.email

```

## Source 11: setup-grafana/configure-access/configure-authentication/generic-oauth/index.md > email_attribute_path = user.email > Configuration options

Section: email_attribute_path = user.email > Configuration options

expression to use for Grafana org to role lookup. Grafana will first evaluate the expression using the OAuth2 ID token. If no value is returned, the expression will be evaluated using the user information obtained from the UserInfo endpoint.

If still no value is returned, the expression will be evaluated using the OAuth2 access token.

The result of the evaluation will be mapped to org roles based on `org_mapping`.

For more information on org to role mapping, refer to [Org roles mapping example](#org-roles-mapping-example).

|                 |
| `org_mapping`                | No       | No                 | List of comma- or space-separated `<ExternalOrgName>:<OrgIdOrName>:<Role>` mappings.

Value can be `*` meaning "All users".

Role is optional and can have the following values: `None`, `Viewer`, `Editor` or `Admin`.

For more information on external organization to role mapping, refer to [Org roles mapping example](#org-roles-mapping-example).

|                 |
| `allow_assign_grafana_admin` | No       | No                 | Set to `true` to enable automatic sync of the Grafana server administrator role.

If this option is set to `true` and the result of evaluating `role_attribute_path` for a user is `GrafanaAdmin`, Grafana grants the user the server administrator privileges and organization administrator role.

If this option is set to `false` and the result of evaluating `role_attribute_path` for a user is `GrafanaAdmin`, Grafana grants the user only organization administrator role.

For more information on user role mapping, refer to [Configure role mapping](#configure-role-mapping).

| `false`         |
| `groups_attribute_path`      | No       | Yes                | [JMESPath](http://jmespath.org/examples.html) expression to use for user group lookup.

Grafana will first evaluate the expression using the OAuth2 ID token.

If no groups are found, the expression will be evaluated using the user information obtained from the UserInfo endpoint.

If still no groups are found, the expression will be evaluated using the OAuth2 access token.

The result of the evaluation should be a string array of groups.

|                 |
| `allowed_groups`             | No       | Yes                | List of comma- or space-separated groups.

The user should be a member of at least one group to log in.

## Source 12: setup-grafana/configure-access/configure-authentication/generic-oauth/index.md > email_attribute_path = user.email > Configuration options

Section: email_attribute_path = user.email > Configuration options

name](#configure-display-name). |                 |
| `email_attribute_path`       | No       | Yes                | [JMESPath](http://jmespath.org/examples.html) expression to use for user email lookup from the user information.

For more information on how user email is retrieved, refer to [Configure email address](#configure-email-address).

|                 |
| `email_attribute_name`       | No       | Yes                | Name of the key to use for user email lookup within the `attributes` map of OAuth2 ID token.

For more information on how user email is retrieved, refer to [Configure email address](#configure-email-address).

| `email:primary` |
| `role_attribute_path`        | No       | Yes                | [JMESPath](http://jmespath.org/examples.html) expression to use for Grafana role lookup.

Grafana will first evaluate the expression using the OAuth2 ID token.

If no role is found, the expression will be evaluated using the user information obtained from the UserInfo endpoint.

If still no role is found, the expression will be evaluated using the OAuth2 access token.

The result of the evaluation should be a valid Grafana role (`None`, `Viewer`, `Editor`, `Admin` or `GrafanaAdmin`).

For more information on user role mapping, refer to [Configure role mapping](#configure-role-mapping).

|                 |
| `role_attribute_strict`      | No       | Yes                | Set to `true` to deny user login if the Grafana org role cannot be extracted using `role_attribute_path` or `org_mapping`.

For more information on user role mapping, refer to [Configure role mapping](#configure-role-mapping).

| `false`         |
| `skip_org_role_sync`         | No       | Yes                | Set to `true` to stop automatically syncing user roles.

This will allow you to set organization roles for your users from within Grafana manually.

| `false`         |
| `org_attribute_path`         | No       | No                 | [JMESPath](http://jmespath.org/examples.html) expression to use for Grafana org to role lookup.

Grafana will first evaluate the expression using the OAuth2 ID token.

If no value is returned, the expression will be evaluated using the user information obtained from the UserInfo endpoint.

## Source 13: setup-grafana/configure-access/configure-authentication/generic-oauth/index.md > email_attribute_path = user.email > Configure role mapping

Section: email_attribute_path = user.email > Configure role mapping

Unless `skip_org_role_sync` option is enabled, the user's role will be set to the role retrieved from the auth provider upon user login.

The user's role is retrieved using a [JMESPath](http://jmespath.org/examples.html) expression from the `role_attribute_path` configuration option.
Grafana will first evaluate the expression using the OAuth2 ID token. If no role is found, the expression will be evaluated using the user information obtained from the UserInfo endpoint. If still no role is found, the expression will be evaluated using the OAuth2 access token.
To map the server administrator role, use the `allow_assign_grafana_admin` configuration option.
Refer to [configuration options](#configuration-options) for more information.

If no valid role is found, the user is assigned the role specified by [the `auto_assign_org_role` option](../../../configure-grafana/#auto_assign_org_role).
You can disable this default role assignment by setting `role_attribute_strict = true`. This setting denies user access if no role or an invalid role is returned after evaluating the `role_attribute_path` and the `org_mapping` expressions.

You can use the `org_attribute_path` and `org_mapping` configuration options to assign the user to organizations and specify their role. For more information, refer to [Org roles mapping example](#org-roles-mapping-example). If both org role mapping (`org_mapping`) and the regular role mapping (`role_attribute_path`) are specified, then the user will get the highest of the two mapped roles.

To ease configuration of a proper JMESPath expression, go to [JMESPath](http://jmespath.org/) to test and evaluate expressions with custom payloads.

{{< admonition type="note" >}}
When using `org_attribute_path`, the value returned by the JMESPath expression must be an array, not a string.
{{< /admonition >}}

#### Role mapping examples

This section includes examples of JMESPath expressions used for role mapping.

##### Map user organization role

In this example, the user has been granted the role of an `Editor`. The role assigned is based on the value of the property `role`, which must be a valid Grafana role such as `Admin`, `Editor`, `Viewer` or `None`.

Payload:

```json
{
    ...
    "role": "Editor",
    ...
}
```

Config:

## Source 14: setup-grafana/configure-access/configure-authentication/generic-oauth/index.md > email_attribute_path = user.email > Configure role mapping

Section: email_attribute_path = user.email > Configure role mapping

of the property `role`, which must be a valid Grafana role such as `Admin`, `Editor`, `Viewer` or `None`. Payload: ```json
{
    ...
    "role": "Editor",
    ...
}
``` Config:

```bash
role_attribute_path = role
```

In the following more complex example, the user has been granted the `Admin` role. This is because they are a member of the `admin` group of their OAuth2 provider.
If the user was a member of the `editor` group, they would be granted the `Editor` role, otherwise `Viewer`.

Payload:

```json
{
    ...
    "groups": [
        "engineer",
        "admin",
    ],
    ...
}
```

Config:

```bash
role_attribute_path = contains(groups[*], 'admin') && 'Admin' || contains(groups[*], 'editor') && 'Editor' || 'Viewer'
```

##### Map server administrator role

In the following example, the user is granted the Grafana server administrator role.

Payload:

```json
{
    ...
    "roles": [
        "admin",
    ],
    ...
}
```

Config:

```ini
role_attribute_path = contains(roles[*], 'admin') && 'GrafanaAdmin' || contains(roles[*], 'editor') && 'Editor' || 'Viewer'
allow_assign_grafana_admin = true
```

##### Map one role to all users

In this example, all users will be assigned `Viewer` role regardless of the user information received from the identity provider.

Config:

```ini
role_attribute_path = "'Viewer'"
skip_org_role_sync = false
```

#### Org roles mapping example

In this example, the user has been granted the role of a `Viewer` in the `org_foo` org, and the role of an `Editor` in the `org_bar` and `org_baz` orgs.

If the user was a member of the `admin` group, they would be granted the Grafana server administrator role.

Payload:

```json
{
  "roles": ["org_foo", "org_bar", "another_org"]
}
```

Config:

## Source 15: setup-grafana/configure-access/configure-authentication/okta/index.md > Configure Okta OIDC authentication > Configuration options

Section: Configure Okta OIDC authentication > Configuration options

log in with Okta OIDC if set to `false`. | `true`                        |
| `auto_login`            | No       | Yes                | Set to `true` to enable users to bypass the login screen and automatically log in.

This setting is ignored if you configure multiple auth providers to use auto-login.

| `false`                       |
| `role_attribute_path`   | No       | Yes                | [JMESPath](http://jmespath.org/examples.html) expression to use for Grafana role lookup.

Grafana will first evaluate the expression using the Okta OIDC ID token.

If no role is found, the expression will be evaluated using the user information obtained from the UserInfo endpoint.

The result of the evaluation should be a valid Grafana role (`None`, `Viewer`, `Editor`, `Admin` or `GrafanaAdmin`).

For more information on user role mapping, refer to [Configure role mapping](#configure-role-mapping).

|                               |
| `role_attribute_strict` | No       | Yes                | Set to `true` to deny user login if the Grafana org role cannot be extracted using `role_attribute_path` or `org_mapping`.

For more information on user role mapping, refer to [Configure role mapping](#configure-role-mapping).

| `false`                       |
| `org_attribute_path`    | No       | No                 | [JMESPath](http://jmespath.org/examples.html) expression to use for Grafana org to role lookup.

The result of the evaluation will be mapped to org roles based on `org_mapping`.

For more information on org to role mapping, refer to [Org roles mapping example](#org-roles-mapping-example).

|                               |
| `org_mapping`           | No       | No                 | List of comma- or space-separated `<ExternalOrgName>:<OrgIdOrName>:<Role>` mappings.

Value can be `*` meaning "All users".

Role is optional and can have the following values: `None`, `Viewer`, `Editor` or `Admin`.

For more information on external organization to role mapping, refer to [Org roles mapping example](#org-roles-mapping-example).

|                               |
| `skip_org_role_sync`    | No       | Yes                | Set to `true` to stop automatically syncing user roles.

This will allow you to set organization roles for your users from within Grafana manually.

## Source 16: setup-grafana/configure-access/configure-authentication/okta/index.md > Configure Okta OIDC authentication > Configure Okta authentication client using the Grafana configuration file > Configure role mapping

Section: Configure Okta OIDC authentication > Configure Okta authentication client using the Grafana configuration file > Configure role mapping

{{< admonition type="note" >}}
Unless `skip_org_role_sync` option is enabled, the user's role will be set to the role retrieved from the auth provider upon user login.
{{< /admonition >}}

The user's role is retrieved using a [JMESPath](http://jmespath.org/examples.html) expression from the `role_attribute_path` configuration option against the `api_url` (`/userinfo` OIDC endpoint) endpoint payload.

If no valid role is found, the user is assigned the role specified by [the `auto_assign_org_role` option](../../../configure-grafana/#auto_assign_org_role).
You can disable this default role assignment by setting `role_attribute_strict = true`. This setting denies user access if no role or an invalid role is returned after evaluating the `role_attribute_path` and the `org_mapping` expressions.

You can use the `org_attribute_path` and `org_mapping` configuration options to assign the user to organizations and specify their role. For more information, refer to [Org roles mapping example](#org-roles-mapping-example). If both org role mapping (`org_mapping`) and the regular role mapping (`role_attribute_path`) are specified, then the user will get the highest of the two mapped roles.

To allow mapping Grafana server administrator role, use the `allow_assign_grafana_admin` configuration option.
Refer to [configuration options](../generic-oauth/#configuration-options) for more information.

In [Create an Okta app](#create-an-okta-app), you created a custom attribute in Okta to store the role. You can use this attribute to map the role to a Grafana role by setting the `role_attribute_path` configuration option to the custom attribute name: `role_attribute_path = grafana_role`.

If you want to map the role based on the user's group, you can use the `groups` attribute from the user info endpoint. An example of this is `role_attribute_path = contains(groups[*], 'Example::DevOps') && 'Admin' || 'None'`. You can find more examples of JMESPath expressions on the Generic OAuth page for [JMESPath examples](../generic-oauth/#role-mapping-examples).
