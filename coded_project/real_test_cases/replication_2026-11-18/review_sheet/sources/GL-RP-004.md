# Passages for story GL-RP-004

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: auth_oidc.md > Example configurations

Section: Example configurations

The following configurations illustrate how to set up OpenID with
different providers when using the Linux package installation.

## Source 2: auth_oidc.md > Example configurations > Configure Microsoft Azure

Section: Example configurations > Configure Microsoft Azure

The OpenID Connect (OIDC) protocol for Microsoft Azure uses the [Microsoft identity platform (v2) endpoints](https://learn.microsoft.com/en-us/previous-versions/azure/active-directory/azuread-dev/azure-ad-endpoint-comparison).
To get started, sign in to the [Azure Portal](https://portal.azure.com). For your app,
you need the following information:

- A tenant ID. You may already have one. For more information, see the
  [Microsoft Azure Tenant](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-create-new-tenant) documentation.
- A client ID and a client secret. Follow the instructions in the
  [Microsoft Quickstart Register an Application](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-register-app) documentation
  to obtain the tenant ID, client ID, and client secret for your app.

When you register a Microsoft Azure application, you must grant API permissions to allow GitLab to
retrieve required details. You must provide at least the `openid`, `profile`, and `email` permissions.
For more information, see the [Microsoft documentation for configuring app permissions for a web API](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-configure-app-access-web-apis#add-permissions-to-access-microsoft-graph).

> [!note]
> All accounts provisioned by Azure must have an email address defined. If an email address is not defined, Azure assigns a randomly generated address. If you've configured [domain restrictions for new users](../settings/sign_up_restrictions.md#allow-or-deny-account-creation-by-using-specific-email-domains), this random address might prevent the account from being created.

Example configuration block for Linux package installations:

## Source 3: base_controller.rb:19 > base_controller.rb:19

### code search hit (pattern: 'google_oauth')
File: app/controllers/projects/google_cloud/base_controller.rb:19
```
def google_oauth2_enabled!
```

## Source 4: base_controller.rb:8 > base_controller.rb:8

### code search hit (pattern: 'google_oauth')
File: app/controllers/projects/google_cloud/base_controller.rb:8
```
before_action :google_oauth2_enabled!
```

## Source 5: bitbucket_controller.rb:11 > bitbucket_controller.rb:11

### code search hit (pattern: 'OAuth2')
File: app/controllers/import/bitbucket_controller.rb:11
```
rescue_from OAuth2::Error, with: :bitbucket_unauthorized
```

## Source 6: integration_azure.md > Add API permissions (scopes)

Section: Add API permissions (scopes)

After you create the application, [configure it to expose a web API](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-configure-app-expose-web-apis).
Add the following delegated permissions under the Microsoft Graph API:

- `email`
- `openid`
- `profile`

Alternatively, add the `User.Read.All` application permission.

## Source 7: integration_oauth2_generic.md > Configure the OAuth 2.0 provider

Section: Configure the OAuth 2.0 provider

Save the file and apply the new values: ```shell
      helm upgrade -f gitlab_values.yaml gitlab gitlab/gitlab
      ``` {{< /tab >}} {{< tab title="Self-compiled (source)" >}}

1. Configure the [common settings](omniauth.md#configure-common-settings)
      to add `oauth2_generic` as a single sign-on provider. This enables Just-In-Time
      account provisioning for users who do not have an existing GitLab account.
   1. Edit `/home/git/gitlab/config/gitlab.yml`:

```yaml
      production: &base
        omniauth:
          providers:
            - { name: "oauth2_generic",
                label: "Provider name", # optional label for login button, defaults to "Oauth2 Generic"
                app_id: "<your_app_client_id>",
                app_secret: "<your_app_client_secret>",
                args: {
                  client_options: {
                    site: "<your_auth_server_url>",
                    user_info_url: "/oauth2/v1/userinfo",
                    authorize_url: "/oauth2/v1/authorize",
                    token_url: "/oauth2/v1/token"
                  },
                  user_response_structure: {
                    root_path: [],
                    id_path: ["sub"],
                    attributes: {
                      email: "email",
                      name: "name"
                    }
                  },
                  authorize_params: {
                    scope: "openid profile email"
                  },
                  strategy_class: "OmniAuth::Strategies::OAuth2Generic"
                }
              }
      ```

1. Save the file and restart GitLab:

```shell
      # For systems running systemd
      sudo systemctl restart gitlab.target

# For systems running SysV init
      sudo service gitlab restart
      ```

{{< /tab >}}

{{< /tabs >}}

On the sign-in page there should now be a new icon below the regular sign-in
form. Select that icon to begin your provider's authentication process. This
directs the browser to your OAuth 2.0 provider's authentication page. If
everything goes well, you are returned to your GitLab instance and
signed in.

## Source 8: integration_oauth2_generic.md > Configure the OAuth 2.0 provider

Section: Configure the OAuth 2.0 provider

To configure the provider:

1. Register your application in the OAuth 2.0 provider you want to authenticate with.

The redirect URI you provide when registering the application should be:

```plaintext
   http://your-gitlab.host.com/users/auth/oauth2_generic/callback
   ```

You should now be able to get a client ID and client secret. Where these
   appear is different for each provider. This may also be called application ID
   and application secret.
1. On your GitLab server, complete the following steps.

{{< tabs >}}

{{< tab title="Linux package (Omnibus)" >}}

1. Configure the [common settings](omniauth.md#configure-common-settings)
      to add `oauth2_generic` as a single sign-on provider. This enables Just-In-Time
      account provisioning for users who do not have an existing GitLab account.
   1. Edit `/etc/gitlab/gitlab.rb` to add the configuration for your provider. For example:

```ruby
      gitlab_rails['omniauth_providers'] = [
        {
          name: "oauth2_generic",
          label: "Provider name", # optional label for login button, defaults to "Oauth2 Generic"
          app_id: "<your_app_client_id>",
          app_secret: "<your_app_client_secret>",
          args: {
            client_options: {
              site: "<your_auth_server_url>",
              user_info_url: "/oauth2/v1/userinfo",
              authorize_url: "/oauth2/v1/authorize",
              token_url: "/oauth2/v1/token"
            },
            user_response_structure: {
              root_path: [],
              id_path: ["sub"],
              attributes: {
                email: "email",
                name: "name"
              }
            },
            authorize_params: {
              scope: "openid profile email"
            },
            strategy_class: "OmniAuth::Strategies::OAuth2Generic"
          }
        }
      ]
      ```

1. Save the file and reconfigure GitLab:

```shell
      sudo gitlab-ctl reconfigure
      ```

{{< /tab >}}

{{< tab title="Helm chart (Kubernetes)" >}}

## Source 9: integration_omniauth.md > Bypass two-factor authentication

Section: Bypass two-factor authentication

With certain OmniAuth providers, users can sign in without using two-factor authentication (2FA).

To bypass 2FA, you can either:

- Define the allowed providers using an array (for example, `['saml', 'google_oauth2']`).
- Specify `true` to allow all providers, or `false` to allow none.

This option should be configured only for providers that already have 2FA. The default is `false`.

This configuration doesn't apply to SAML.

{{< tabs >}}

{{< tab title="Linux package (Omnibus)" >}}

```ruby
gitlab_rails['omniauth_allow_bypass_two_factor'] = ['saml', 'google_oauth2']
```

{{< /tab >}}

{{< tab title="Self-compiled (source)" >}}

```yaml
omniauth:
  allow_bypass_two_factor: ['saml', 'google_oauth2']
```

{{< /tab >}}

{{< /tabs >}}

## Source 10: integration_omniauth.md > Configure common settings > Configure initial settings

Section: Configure common settings > Configure initial settings

= ['saml', 'google_oauth2'] gitlab_rails['omniauth_auto_link_ldap_user'] = true gitlab_rails['omniauth_block_auto_created_users'] = true ``` 1. Save the file and restart GitLab:

```shell
   docker compose up -d
   ```

{{< /tab >}}

{{< tab title="Self-compiled (source)" >}}

1. Edit `/home/git/gitlab/config/gitlab.yml`:

```yaml
   ## OmniAuth settings
   omniauth:
     # Allow sign-in by using Google, GitLab, etc. using OmniAuth providers
     # Versions prior to 11.4 require this to be set to true
     # enabled: true

# CAUTION!
     # This allows users to sign in without having a user account first. Define the allowed providers
     # using an array, for example, ["saml", "google_oauth2"], or as true/false to allow all providers or none.
     # User accounts will be created automatically when authentication was successful.
     allow_single_sign_on: ["saml", "google_oauth2"]

auto_link_ldap_user: true

# Locks down those users until they have been cleared by the admin (default: true).
     block_auto_created_users: true
   ```

1. Save the file and restart GitLab:

```shell
   # For systems running systemd
   sudo systemctl restart gitlab.target

# For systems running SysV init
   sudo service gitlab restart
   ```

{{< /tab >}}

{{< /tabs >}}

After configuring these settings, you can configure
your chosen [provider](#supported-providers).

## Source 11: integration_omniauth.md > Configure common settings > Passwords for users created via OmniAuth

Section: Configure common settings > Passwords for users created via OmniAuth

The [Generated passwords for users created through integrated authentication](../user/profile/user_passwords.md)
guide provides an overview about how GitLab generates and sets passwords for
users created with OmniAuth.

## Source 12: integration_omniauth.md > General

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab Self-Managed

{{< /details >}}

Users can sign in to GitLab by using their credentials from Google, GitHub, and other popular services.
[OmniAuth](https://rubygems.org/gems/omniauth/) is the Rack framework that GitLab uses to provide this authentication.

When configured, additional sign-in options are displayed on the sign-in page.

## Source 13: integration_omniauth.md > Keep OmniAuth user profiles up to date

Section: Keep OmniAuth user profiles up to date

= ['saml', 'google_oauth2'] gitlab_rails['omniauth_sync_profile_attributes'] = ['name', 'email', 'job_title', 'location', 'organization'] ```

1. Save the file and restart GitLab:

```shell
   docker compose up -d
   ```

{{< /tab >}}

{{< tab title="Self-compiled (source)" >}}

1. Edit `/home/git/gitlab/config/gitlab.yml`:

```yaml
   production: &base
     omniauth:
       sync_profile_from_provider: ['saml', 'google_oauth2']
       sync_profile_attributes: ['name', 'email', 'job_title', 'location', 'organization']
   ```

1. Save the file and restart GitLab:

```shell
   # For systems running systemd
   sudo systemctl restart gitlab.target

# For systems running SysV init
   sudo service gitlab restart
   ```

{{< /tab >}}

{{< /tabs >}}

## Source 14: integration_omniauth.md > Keep OmniAuth user profiles up to date

Section: Keep OmniAuth user profiles up to date

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/505575) `job_title` and `organization` attributes in GitLab 17.9.

{{< /history >}}

> [!note]
> Some providers require additional configuration to synchronize these attributes. For example, SAML providers require [mapping profile attributes](saml.md#map-profile-attributes).

You can enable profile syncing from selected OmniAuth providers.
You can sync any combination of the following user attributes:

- `name`
- `email`
- `job_title`
- `location`
- `organization`

When authenticating using LDAP, the user's name and email are always synced.

{{< tabs >}}

{{< tab title="Linux package (Omnibus)" >}}

1. Edit `/etc/gitlab/gitlab.rb`:

```ruby
   gitlab_rails['omniauth_sync_profile_from_provider'] = ['saml', 'google_oauth2']
   gitlab_rails['omniauth_sync_profile_attributes'] = ['name', 'email', 'job_title', 'location', 'organization']
   ```

1. Save the file and reconfigure GitLab:

```shell
   sudo gitlab-ctl reconfigure
   ```

{{< /tab >}}

{{< tab title="Helm chart (Kubernetes)" >}}

1. Export the Helm values:

```shell
   helm get values gitlab > values.yaml
   ```

1. Edit `values.yaml`:

```yaml
   global:
     appConfig:
       omniauth:
         syncProfileFromProvider: ['saml', 'google_oauth2']
         syncProfileAttributes: ['name', 'email', 'job_title', 'location', 'organization']
   ```

1. Save the file and apply the new values:

```shell
   helm upgrade -f values.yaml gitlab gitlab/gitlab
   ```

{{< /tab >}}

{{< tab title="Docker" >}}

1. Edit `docker-compose.yml`:

```yaml
   version: "3.6"
   services:
     gitlab:
       environment:
         GITLAB_OMNIBUS_CONFIG: |
           gitlab_rails['omniauth_sync_profile_from_provider'] = ['saml', 'google_oauth2']
           gitlab_rails['omniauth_sync_profile_attributes'] = ['name', 'email', 'job_title', 'location', 'organization']
   ```

## Source 15: integration_omniauth.md > Link existing users to OmniAuth users

Section: Link existing users to OmniAuth users

You can automatically link OmniAuth users with existing GitLab users if their email addresses match.

The following example enables automatic linking
for the OpenID Connect provider and the Google OAuth provider.

{{< tabs >}}

{{< tab title="Linux package (Omnibus)" >}}

```ruby
gitlab_rails['omniauth_auto_link_user'] = ["openid_connect", "google_oauth2"]
```

{{< /tab >}}

{{< tab title="Self-compiled (source)" >}}

```yaml
omniauth:
  auto_link_user: ["openid_connect", "google_oauth2"]
```

{{< /tab >}}

{{< /tabs >}}

This method of enabling automatic linking works for all providers
[except SAML](https://gitlab.com/gitlab-org/gitlab/-/issues/338293).
To enable automatic linking for SAML, see the [SAML setup instructions](saml.md#configure-saml-support-in-gitlab).

## Source 16: integration_omniauth.md > Supported providers

Section: Supported providers

GitLab supports the following OmniAuth providers.

| Provider documentation                                              | OmniAuth provider name     |
|---------------------------------------------------------------------|----------------------------|
| [AliCloud](alicloud.md)                                             | `alicloud`                 |
| [Atlassian](../administration/auth/atlassian.md)                    | `atlassian_oauth2`         |
| [Auth0](auth0.md)                                                   | `auth0`                    |
| [AWS Cognito](../administration/auth/cognito.md)                    | `cognito`                  |
| [Azure v2](azure.md)                                                | `azure_activedirectory_v2` |
| [Bitbucket Cloud](bitbucket.md)                                     | `bitbucket`                |
| [Generic OAuth 2.0](oauth2_generic.md)                              | `oauth2_generic`           |
| [GitHub](github.md)                                                 | `github`                   |
| [GitLab.com](gitlab.md)                                             | `gitlab`                   |
| [Google](google.md)                                                 | `google_oauth2`            |
| [JWT](../administration/auth/jwt.md)                                | `jwt`                      |
| [Kerberos](kerberos.md)                                             | `kerberos`                 |
| [OpenID Connect](../administration/auth/oidc.md)                    | `openid_connect`           |
| [Salesforce](salesforce.md)                                         | `salesforce`               |
| [SAML](saml.md)                                                     | `saml`                     |
| [Shibboleth](shibboleth.md)                                         | `shibboleth`               |

## Source 17: integration_saml.md > Set up identity providers > Set up Google Workspace

Section: Set up identity providers > Set up Google Workspace

Prerequisites:

- Make sure you have access to a
  [Google Workspace Super Admin account](https://support.google.com/a/answer/2405986#super_admin).

To set up a Google Workspace:

1. Use the following information, and follow the instructions in
   [Set up your own custom SAML application in Google Workspace](https://support.google.com/a/answer/6087519?hl=en).

|                  | Typical value                                      | Description                                                                                   |
   |:-----------------|:---------------------------------------------------|:----------------------------------------------------------------------------------------------|
   | Name of SAML App | GitLab                                             | Other names OK.                                                                               |
   | ACS URL          | `https://<GITLAB_DOMAIN>/users/auth/saml/callback` | Assertion Consumer Service URL.                                                               |
   | `GITLAB_DOMAIN`  | `gitlab.example.com`                               | Your GitLab instance domain.                                                                  |
   | Entity ID        | `https://gitlab.example.com`                       | A value unique to your SAML application. Set it to the `issuer` in your GitLab configuration. |
   | Name ID format   | `EMAIL`                                            | Required value. Also known as `name_identifier_format`.                                       |
   | Name ID          | Primary email address                              | Your email address. Make sure someone receives content sent to that address.                  |
   | First name       | `first_name`                                       | First name. Required value to communicate with GitLab.                                        |
   | Last name        | `last_name`                                        | Last name. Required value to communicate with GitLab.                                         |

1. Set up the following SAML attribute mappings:

| Google Directory attributes       | App attributes |
   |-----------------------------------|----------------|
   | Basic information > Email         | `email`        |
   | Basic Information > First name    | `first_name`   |
   | Basic Information > Last name     | `last_name`    |

You might use some of this information when you
   [configure SAML support in GitLab](#configure-saml-support-in-gitlab).

When configuring the Google Workspace SAML application, record the following information:

## Source 18: notify_preview.rb:566 > notify_preview.rb:566

### code search hit (pattern: 'oauth2|imap|gmail')
File: app/mailers/previews/notify_preview.rb:566
```
smtp_address: 'smtp.gmail.com', # Use gmail, because Gitlab::HTTP_V2::UrlBlocker resolves DNS
```

## Source 19: notify_preview.rb:568 > notify_preview.rb:568

### code search hit (pattern: 'oauth2|imap|gmail')
File: app/mailers/previews/notify_preview.rb:568
```
smtp_username: 'user@gmail.com',
```

## Source 20: notify_preview.rb:576 > notify_preview.rb:576

### code search hit (pattern: 'oauth2|imap|gmail')
File: app/mailers/previews/notify_preview.rb:576
```
custom_email: 'user@gmail.com'
```

## Source 21: revoke_oauth_controller.rb:11 > revoke_oauth_controller.rb:11

### code search hit (pattern: 'OAuth2')
File: app/controllers/projects/google_cloud/revoke_oauth_controller.rb:11
```
redirect_message = { notice: s_('GoogleCloud|Google OAuth2 token revocation requested') }
```

## Source 22: revoke_oauth_controller.rb:14 > revoke_oauth_controller.rb:14

### code search hit (pattern: 'OAuth2')
File: app/controllers/projects/google_cloud/revoke_oauth_controller.rb:14
```
redirect_message = { alert: s_('GoogleCloud|Google OAuth2 token revocation request failed') }
```

## Source 23: security_hardening_configuration_recommendations.md > Git Protocols

Section: Git Protocols

To ensure that only authorized users are using SSH for Git access, add the following
to your `/etc/ssh/sshd_config` file:

```shell

## Source 24: service_desk.rb:13 > service_desk.rb:13

### code search hit (pattern: 'service_desk|reply_by_email')
File: app/mailers/emails/service_desk.rb:13
```
service_desk_thank_you_email: 'service_desk',
```

## Source 25: service_desk.rb:14 > service_desk.rb:14

### code search hit (pattern: 'service_desk|reply_by_email')
File: app/mailers/emails/service_desk.rb:14
```
service_desk_new_note_email: 'service_desk',
```
