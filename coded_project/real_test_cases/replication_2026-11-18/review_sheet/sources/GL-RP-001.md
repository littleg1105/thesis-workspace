# Passages for story GL-RP-001

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: 100_patch_omniauth_saml_spec.rb:46 > 100_patch_omniauth_saml_spec.rb:46

### code search hit (pattern: 'saml.*approval')
File: spec/initializers/100_patch_omniauth_saml_spec.rb:46
```
.and_return('?redirect_to=/twitter/Typeahead.Js/-/merge_requests/2/saml_approval')
```

## Source 2: 100_patch_omniauth_saml_spec.rb:59 > 100_patch_omniauth_saml_spec.rb:59

### code search hit (pattern: 'saml.*approval')
File: spec/initializers/100_patch_omniauth_saml_spec.rb:59
```
.and_return('?redirect_to=/twitter/Typeahead.Js/-/merge_requests/2/saml_approval')
```

## Source 3: approval_metrics.rb:20 > approval_metrics.rb:20

### code search hit (pattern: 'merge_request_approval|mr_approval|approval_policy')
File: app/models/merge_request/approval_metrics.rb:20
```
last_approved_at = GREATEST(excluded.last_approved_at, merge_request_approval_metrics.last_approved_at)
```

## Source 4: auth_index.md > Core concepts

Section: Core concepts

{{< cards >}}

- [LDAP](ldap/_index.md)
- [OmniAuth](../../integration/omniauth.md)
- [SAML](../../integration/saml.md)
- [SAML Group Sync](../../user/group/saml_sso/group_sync.md)
- [SCIM](../settings/scim_setup.md)

{{< /cards >}}

## Source 5: auth_index.md > General

GitLab integrates with a number of third party tools and protocols to better support authentication and authorization.

Connect GitLab to your organization's existing identity infrastructure to centralize user
management and enforce security policies. You can integrate with LDAP, SAML, OAuth, or SCIM
identity providers and directory services for authentication and authorization.

On GitLab Self-Managed and GitLab Dedicated, administrators can integrate with identity providers
like Active Directory, Google Workspace, or Azure AD to automatically provision users, sync group
memberships, and enable single sign-on. GitLab.com groups can also integrate with SAML identity
providers for centralized authentication and user provisioning.

Choose from multiple integration methods based on your organization's needs:

- LDAP for directory synchronization
- SAML for single sign-on
- OAuth for third-party authentication
- SCIM for automated user provisioning and deprovisioning

## Source 6: auth_index.md > GitLab.com compared to GitLab Self-Managed

Section: GitLab.com compared to GitLab Self-Managed

The external authentication and authorization providers may support the following capabilities.
For more information, see the links shown on this page for each external provider.

| Capability                                      | GitLab.com                              | GitLab Self-Managed                       |
|-------------------------------------------------|-----------------------------------------|------------------------------------|
| **User Provisioning**                           | SCIM<br>SAML <sup>1</sup> | LDAP <sup>1</sup><br>SAML <sup>1</sup><br>[OmniAuth Providers](../../integration/omniauth.md#supported-providers) <sup>1</sup><br>SCIM  |
| **User Detail Updating** (not group management) | Not Available                           | LDAP Sync                          |
| **Authentication**                              | SAML at top-level group (1 provider)    | LDAP (multiple providers)<br>Generic OAuth 2.0<br>SAML (only 1 permitted per unique provider)<br>Kerberos<br>JWT<br>Smart card<br>[OmniAuth Providers](../../integration/omniauth.md#supported-providers) (only 1 permitted per unique provider) |
| **Provider-to-GitLab Role Sync**                | SAML Group Sync                         | LDAP Group Sync<br>SAML Group Sync ([GitLab 15.1](https://gitlab.com/gitlab-org/gitlab/-/issues/285150) and later) |
| **User Removal**                                | SCIM (remove user from top-level group) | LDAP (remove user from groups and block from the instance)<br>SCIM |

**Footnotes**:

1. Using Just-In-Time (JIT) provisioning, user accounts are created when the user first signs in.

## Source 7: identity_provider_policy.rb:4 > identity_provider_policy.rb:4

### code search hit (pattern: 'SAML|saml_auth|saml_provider')
File: app/policies/identity_provider_policy.rb:4
Source code, not documentation. Lines 1 to 7 of the file. The search found line 4.
```
1: # frozen_string_literal: true
2: 
3: class IdentityProviderPolicy < BasePolicy
4:   desc "Provider is SAML"
5:   condition(:protected_provider, scope: :subject, score: 0) { @subject.to_s == 'saml' }
6: 
7:   rule { anonymous }.prevent_all
```

## Source 8: identity_provider_policy.rb:4 > identity_provider_policy.rb:4

### code search hit (pattern: 'SAML|saml_auth|saml_provider')
File: app/policies/identity_provider_policy.rb:4
```
desc "Provider is SAML"
```

## Source 9: integration_oauth_provider.md > Create a group-owned application

Section: Create a group-owned application

To create a new application for a group:

1. Go to the desired group.
1. In the left sidebar, select **Settings** > **Applications**.
1. Enter a **Name** and **Redirect URI**.
1. Select OAuth 2 scopes as defined in [Authorized Applications](#view-all-authorized-applications).
1. In the **Redirect URI**, enter the URL where users are sent after they authorize with GitLab.
1. Select **Save application**. GitLab provides:

   - The OAuth 2 Client ID in the **Application ID** field.
   - The OAuth 2 Client Secret, accessible by selecting **Copy** in the **Secret** field.
   - The **Renew secret** function. Use this function to generate and copy a new secret for this application. Renewing a secret prevents the existing application from functioning until the credentials are updated.

## Source 10: integration_oauth_provider.md > Create a user-owned application

Section: Create a user-owned application

To create a new application for your user:

1. In the upper-right corner, select your avatar.
1. Select **Edit profile**.
1. In the left sidebar, select **Access** > **Applications**.
1. Select **Add new application**.
1. Enter a **Name** and **Redirect URI**.
1. Select OAuth 2 **Scopes** as defined in [Authorized Applications](#view-all-authorized-applications).
1. In the **Redirect URI**, enter the URL where users are sent after they authorize with GitLab.
1. Select **Save application**. GitLab provides:

   - The OAuth 2 Client ID in the **Application ID** field.
   - The OAuth 2 Client Secret, accessible by selecting **Copy** in the **Secret** field.
   - The **Renew secret** function. Use this function to generate and copy a new secret for this application. Renewing a secret prevents the existing application from functioning until the credentials are updated.

## Source 11: integration_oauth_provider.md > Create an instance-wide application

Section: Create an instance-wide application

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab Self-Managed

{{< /details >}}

Prerequisites:

- Administrator access.

To create an application for your GitLab instance:

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **Applications**.
1. Select **New application**.

When creating application in the **Admin** area, mark it as **trusted**.
The user authorization step is automatically skipped for this application.

## Source 12: integration_oauth_provider.md > General

{{< history >}}

- Group SAML SSO support for OAuth applications [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/461212) in GitLab 18.2 [with a flag](../administration/feature_flags/_index.md) named `ff_oauth_redirect_to_sso_login`. Disabled by default.
- Group SAML SSO support for OAuth applications [enabled on GitLab.com, GitLab Self-Managed and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/200682) in GitLab 18.3.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/561778) in GitLab 18.5. Feature flag `ff_oauth_redirect_to_sso_login` removed.

{{< /history >}}

[OAuth 2.0](https://oauth.net/2/) provides secure delegated server resource
access to client applications on behalf of a resource owner. OAuth 2 allows
authorization servers to issue access tokens to third-party clients with the approval
of the resource owner or the end-user.

You can use GitLab as an OAuth 2 authentication identity provider by adding the
following types of OAuth 2 application to an instance:

- [User owned applications](#create-a-user-owned-application).
- [Group owned applications](#create-a-group-owned-application).
- [Instance-wide applications](#create-an-instance-wide-application).

These methods only differ by [permission level](../user/permissions.md). The
default callback URL is the SSL URL `https://your-gitlab.example.com/users/auth/gitlab/callback`.
You can use a non-SSL URL instead, but you should use an SSL URL.

After adding an OAuth 2 application to an instance, you can use OAuth 2 to:

- Enable users to sign in to your application with their GitLab.com account.
- Enable users to sign in to your application using [SAML SSO](../user/group/saml_sso/_index.md)
  when SAML is configured for the associated group.
- Set up GitLab.com for authentication to your GitLab instance. For more information,
  see [integrating your server with GitLab.com](gitlab.md).
- After an application is created, external services can manage access tokens using the
  [OAuth 2 API](../api/oauth2.md).

## Source 13: integration_oauth_provider.md > Hashed OAuth application secrets

Section: Hashed OAuth application secrets

By default, GitLab stores OAuth application secrets in the database in hashed format. These secrets are only available to users immediately after creating OAuth applications. In
earlier versions of GitLab, application secrets are stored as plain text in the database.

## Source 14: integration_oauth_provider.md > View all authorized applications

Section: View all authorized applications

{{< history >}}

- `k8s_proxy` [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/422408) in GitLab 16.4 [with a flag](../administration/feature_flags/_index.md) named `k8s_proxy_pat`. Enabled by default.
- Feature flag `k8s_proxy_pat` [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/131518) in GitLab 16.5.

{{< /history >}}

To see all the application you've authorized with your GitLab credentials:

1. In the upper-right corner, select your avatar.
1. Select **Edit profile**.
1. In the left sidebar, select **Access** > **Applications**.
1. See the **Authorized applications** section.

The GitLab OAuth 2 applications support scopes, which allow application to perform
different actions. See the following table for all available scopes.

| Scope                    | Description |
|--------------------------|-------------|
| `api`                    | Grants complete read/write access to the API, including all groups and projects, the container registry, the dependency proxy, and the package registry.

|
| `read_api`               | Grants read access to the API, including all groups and projects, the container registry, and the package registry.

|
| `read_user`              | Grants read-only access to the authenticated user's profile through the `/user` API endpoint, which includes username, public email, and full name.

Also grants access to read-only API endpoints under `/users`.

|
| `create_runner`          | Grants create access to the runners.

|
| `manage_runner`          | Grants access to manage the runners.

|
| `k8s_proxy`              | Grants permission to perform Kubernetes API calls using the agent for Kubernetes.

|
| `read_repository`        | Grants read-only access to repositories on private projects using Git-over-HTTP or the Repository Files API.

|
| `write_repository`       | Grants read-write access to repositories on private projects using Git-over-HTTP (not using the API).

|
| `read_registry`          | Grants read-only access to container registry images on private projects.

|
| `write_registry`         | Grants write access to container registry images on private projects.

You need both read and write access to push images.

## Source 15: integration_oauth_provider.md > View all authorized applications

Section: View all authorized applications

|
| `read_registry`          | Grants read-only access to container registry images on private projects. |
| `write_registry`         | Grants write access to container registry images on private projects. You need both read and write access to push images.

|
| `read_virtual_registry`  | Grants read-only access to container images through the dependency proxy in private projects and virtual registries.

|
| `write_virtual_registry` | Grants read, write, and delete access to container images through the dependency proxy in private projects.

|
| `read_observability`     | Grants read-only access to GitLab Observability.

|
| `write_observability`    | Grants write access to GitLab Observability.

|
| `ai_features`            | Grants access to GitLab Duo related API endpoints.

|
| `sudo`                   | Grants permission to perform API actions as any user in the system, when authenticated as an administrator user.

|
| `admin_mode`             | Grants permission to perform API actions as an administrator, when Admin Mode is enabled.

|
| `read_service_ping`      | Grants access to download Service Ping payloads through the API when authenticated as an administrator user.

|
| `openid`                 | Grants permission to authenticate with GitLab using [OpenID Connect](openid_connect_provider.md).

Also gives read-only access to the user's profile and group memberships.

|
| `profile`                | Grants read-only access to the user's profile data using [OpenID Connect](openid_connect_provider.md).

|
| `email`                  | Grants read-only access to the user's primary email address using [OpenID Connect](openid_connect_provider.md).

|

At any time you can revoke any access by selecting **Revoke**.

## Source 16: integration_saml.md > Assertion encryption (optional)

Section: Assertion encryption (optional)

Encrypting the SAML assertion is optional but recommended. This adds an additional layer of protection
to prevent unencrypted data being logged or intercepted by malicious actors.

> [!note]
> This integration uses the `certificate` and `private_key` settings for both
> assertion encryption and request signing.

To encrypt your SAML assertions, define the private key and the public certificate in the GitLab
SAML settings. Your IdP encrypts the assertion with the public certificate and
GitLab decrypts the assertion with the private key.

When you define the key and certificate, replace all line feeds in the key file with `\n`.
This makes the key file one long string with no line feeds.

{{< tabs >}}

{{< tab title="Linux package (Omnibus)" >}}

1. Edit `/etc/gitlab/gitlab.rb`:

```ruby
   gitlab_rails['omniauth_providers'] = [
     { name: 'saml',
       label: 'Our SAML Provider',
       groups_attribute: 'Groups',
       required_groups: ['Developers', 'Freelancers', 'Admins', 'Auditors'],
       args: {
               assertion_consumer_service_url: 'https://gitlab.example.com/users/auth/saml/callback',
               idp_cert_fingerprint: '2f:cb:19:57:68:c3:9e:9a:94:ce:c2:c2:e3:2c:59:c0:aa:d7:a3:36:5c:10:89:2e:81:16:b5:d8:3d:40:96:b6',
               idp_sso_target_url: 'https://login.example.com/idp',
               issuer: 'https://gitlab.example.com',
               name_identifier_format: 'urn:oasis:names:tc:SAML:2.0:nameid-format:persistent',
               certificate:|
               -----BEGIN CERTIFICATE-----
               <redacted>
               -----END CERTIFICATE-----,
               private_key:|
               -----BEGIN PRIVATE KEY-----
               <redacted>
               -----END PRIVATE KEY-----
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

## Source 17: integration_saml.md > Sign SAML authentication requests (optional)

Section: Sign SAML authentication requests (optional)

```shell
      # For systems running systemd
      sudo systemctl restart gitlab.target # For systems running SysV init
      sudo service gitlab restart
      ``` {{< /tab >}} {{< /tabs >}} GitLab then:

- Signs the request with the provided private key.
- Includes the configured public x500 certificate in the metadata for your IdP
  to validate the signature of the received request with.

For more information on this option, see the
[Ruby SAML gem documentation](https://github.com/SAML-Toolkits/ruby-saml/tree/v1.7.0).

The Ruby SAML gem is used by the
[OmniAuth SAML gem](https://github.com/omniauth/omniauth-saml) to implement the
client side of the SAML authentication.

> [!note]
> The SAML redirect binding is different to the SAML POST binding. In the POST binding,
> signing is required to prevent intermediaries from tampering with the requests.

## Source 18: login_spec.rb:558 > login_spec.rb:558

### code search hit (pattern: 'instance.*saml')
File: spec/features/users/login_spec.rb:558
```
allow(instance).to receive(:user_saml_omniauth_authorize_path)
```

## Source 19: qa.rb:74 > qa.rb:74

### code search hit (pattern: 'instance.*saml')
File: qa/qa.rb:74
```
"instance_saml" => "InstanceSAML",
```

## Source 20: recently_viewed_items_resolver.rb:21 > recently_viewed_items_resolver.rb:21

### code search hit (pattern: 'SAML|saml_auth|saml_provider')
File: app/graphql/resolvers/users/recently_viewed_items_resolver.rb:21
Source code, not documentation. Lines 18 to 24 of the file. The search found line 21.
Line 14 starts the enclosing block: def resolve
```
18:           recent_items_service = klass.new(user: current_user)
19: 
20:           recent_items_service.latest_with_timestamps.each do |item, timestamp|
21:             # Filter out items the user can no longer access (e.g., due to SAML expiry)
22:             next unless authorized_to_read_item?(item)
23: 
24:             all_items << RecentlyViewedItem.new(item, timestamp)
```

## Source 21: recently_viewed_items_resolver.rb:21 > recently_viewed_items_resolver.rb:21

### code search hit (pattern: 'SAML|saml_auth|saml_provider')
File: app/graphql/resolvers/users/recently_viewed_items_resolver.rb:21
```
# Filter out items the user can no longer access (e.g., due to SAML expiry)
```

## Source 22: security_dedicated_for_government_secure_config_guide.md > Requirement 1: Top-level administrator account lifecycle > Access lifecycle

Section: Requirement 1: Top-level administrator account lifecycle > Access lifecycle

When you purchase a GitLab Dedicated for Government instance, the GitLab Dedicated team
provisions your initial top-level administrator account. Dedicated engineers then assist
you with configuring an integration with an identity management solution. Once configured,
you have full control over administering access to your instance.

GitLab Dedicated for Government supports
[SAML and OpenID Connect (OIDC)](../subscriptions/gitlab_dedicated_for_government/_index.md#authentication-and-authorization)
for single sign-on, so you can route administrative authentication through your existing
government identity infrastructure. You are responsible for integrating an identity provider
to meet all relevant PIV/CAC requirements for FedRAMP.

For the full access lifecycle, see:

- [Add users](../user/profile/account/create_accounts.md#create-a-user-with-an-authentication-integration)
- [Remove or delete users](../user/profile/account/delete_account.md#delete-users-and-user-contributions)

Administrators can add and remove other administrators as required. GitLab recommends either
creating dedicated administrator accounts or turning on
[Admin mode](../administration/settings/sign_in_restrictions.md#admin-mode), a built-in
security control that requires administrators to explicitly elevate their session before
accessing the Admin area. Either approach ensures that privileged accounts are used only for
their corresponding privileged functions.

Once your identity platform is integrated, the top-level administrator can provision users to
build out the initial user base. Apply the principle of least privilege for all user accounts.
Once projects are established, access can be assigned to specific users through the following
roles at the project level:

- Minimal Access
- Guest
- Planner
- Reporter
- Developer
- Maintainer
- Owner

GitLab also supports the following user types for unique use cases:

## Source 23: security_hardening_nist_800_53.md > Compliance features

Section: Compliance features

GitLab offers several [compliance features](../administration/compliance/compliance_features.md) you can use to automate critical controls and workflows in GitLab. Before you make configurations aligned with NIST 800-53, you should enable these foundational features.

## Source 24: security_hardening_nist_800_53.md > Configuration by control family > Configuration Management (CM)

Section: Configuration by control family > Configuration Management (CM)

**Change Control**

GitLab, at its core, can satisfy configuration management requirements
related to change control. Issues and merge requests are the primary
methods for supporting changes.

Issues are a flexible platform for capturing metadata and approvals
prior to implementing changes. Consider reviewing GitLab documentation
on [planning and tracking work](../topics/plan_and_track.md)
to gain a full understanding of how GitLab features can be used to
satisfy configuration management controls.

Merge requests offer a method for standardizing changes from a source
branch to a target branch. In the context of NIST 800-53, it is
important to consider how approvals should be collected prior to merging
code and who has the ability to merge code inside the organization.
GitLab provides guidance on the [various settings available for approvals in merge requests](../user/project/merge_requests/approvals/_index.md).
Consider assigning approval and merge privileges only to appropriate
roles after the necessary reviews have been completed. Additional merge
settings to consider:

- Remove all approvals when a commit is added - Ensures that approvals
  are not carried over when new commits are made to a merge request.

- Restrict individuals who can dismiss code change reviews.

- Assign [code owners](../user/project/codeowners/_index.md#codeowners-file)
  to be notified when sensitive code or configurations are changed through
  merge requests.

- [Ensure all open comments are resolved before allowing code change merging](../user/project/merge_requests/_index.md#prevent-merge-unless-all-threads-are-resolved).

- [Configure push rules](../user/project/repository/push_rules.md) -
  Push rules can be configured to meet requirements such as reviewing
  signed code, verifying users, and more.

**Testing and Validation of Changes**

## Source 25: user.rb:576 > user.rb:576

### code search hit (pattern: 'SAML|saml_auth|saml_provider')
File: app/models/user.rb:576
Source code, not documentation. Lines 573 to 579 of the file. The search found line 576.
```
573:     end
574: 
575:     # aliasing system_block to set ldap_blocked statuses
576:     # ldap_blocked is used for LDAP, SAML, and SCIM blocked users
577:     # Issue for improving this naming:
578:     # https://gitlab.com/gitlab-org/gitlab/-/issues/388487
579:     event :system_block do
```

## Source 26: user.rb:576 > user.rb:576

### code search hit (pattern: 'SAML|saml_auth|saml_provider')
File: app/models/user.rb:576
```
# ldap_blocked is used for LDAP, SAML, and SCIM blocked users
```
