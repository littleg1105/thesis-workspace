# Passages for story GL-RP-003

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: auth_oidc.md > Configure users based on OIDC group membership > Auditor groups

Section: Configure users based on OIDC group membership > Auditor groups

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab Self-Managed

{{< /details >}}

Your IdP must pass group information to GitLab in the OIDC response. To use this
response to assign users as auditors based on group membership, configure GitLab to identify:

- Where to look for the groups in the OIDC response, using the `groups_attribute` setting.
- Which group memberships grant the user auditor access, using the `auditor_groups`
  setting.

{{< tabs >}}

{{< tab title="Linux package (Omnibus)" >}}

1. Edit `/etc/gitlab/gitlab.rb`:

```ruby
   gitlab_rails['omniauth_providers'] = [
     {
       name: "openid_connect",
       label: "Provider name",
       args: {
         name: "openid_connect",
         scope: ["openid","profile","email","groups"],
         response_type: "code",
         issuer: "<your_oidc_url>",
         discovery: true,
         client_auth_method: "query",
         uid_field: "<uid_field>",
         client_options: {
           identifier: "<your_oidc_client_id>",
           secret: "<your_oidc_client_secret>",
           redirect_uri: "<your_gitlab_url>/users/auth/openid_connect/callback",
           gitlab: {
             groups_attribute: "groups",
             auditor_groups: ["Auditor"]
           }
         }
       }
     }
   ]
   ```

1. Save the file and [reconfigure GitLab](../restart_gitlab.md#reconfigure-a-linux-package-installation)
   for the changes to take effect.

{{< /tab >}}

{{< tab title="Self-compiled (source)" >}}

1. Edit `/home/git/gitlab/config/gitlab.yml`:

## Source 2: deploy_key.rb:15 > deploy_key.rb:15

### code search hit (pattern: '(security|group|project).*(inventory|read_only|readonly)')
File: app/models/deploy_key.rb:15
```
has_many :deploy_keys_projects_with_readonly_access, -> { with_readonly_access }, class_name: "DeployKeysProject", inverse_of: :deploy_key
```

## Source 3: deploy_key.rb:17 > deploy_key.rb:17

### code search hit (pattern: '(security|group|project).*(inventory|read_only|readonly)')
File: app/models/deploy_key.rb:17
```
has_many :projects_with_readonly_access, -> { includes(:route) }, class_name: 'Project', through: :deploy_keys_projects_with_readonly_access, source: :project
```

## Source 4: deploy_key.rb:23 > deploy_key.rb:23

### code search hit (pattern: '(security|group|project).*(inventory|read_only|readonly)')
File: app/models/deploy_key.rb:23
```
scope :with_readonly_access, -> { joins(:deploy_keys_projects).merge(DeployKeysProject.with_readonly_access) }
```

## Source 5: integration_oauth_provider.md > Create an instance-wide application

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

## Source 6: integration_oauth_provider.md > View all authorized applications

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

## Source 7: integration_oauth_provider.md > View all authorized applications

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

## Source 8: project.rb:556 > project.rb:556

### code search hit (pattern: '(authorize|permission|access).*(auditor|inventory|security)')
File: app/models/project.rb:556
```
delegate :merge_requests_access_level, :forking_access_level, :issues_access_level, :wiki_access_level, :snippets_access_level, :builds_access_level, :repository_access_level, :package_registry_access_level, :pages_access_level, :metrics_dashboard_access_level, :analytics_access_level, :operations_access_level, :security_and_compliance_access_level, :container_registry_access_level, :environments_access_level, :feature_flags_access_level, :monitor_access_level, :releases_access_level, :infrastructure_access_level, :model_experiments_access_level, :model_registry_access_level, to: :project_feat
```

## Source 9: security_dedicated_for_government_secure_config_guide.md > Architecture

Section: Architecture

[GitLab Dedicated for Government](../subscriptions/gitlab_dedicated_for_government/_index.md)
is a single-tenant SaaS solution purpose-built for government agencies. It holds a
[FedRAMP Moderate Authority to Operate (ATO)](https://marketplace.fedramp.gov/products/FR2411959145),
runs on AWS GovCloud, and provides full infrastructure-level isolation. Each customer
environment lives in a dedicated AWS account, separated from other tenants.

The architecture has two distinct administrative layers:

Infrastructure management layer
: Managed by GitLab.

Application administration layer
: Controlled by customer administrators.

Before reviewing the configuration settings in this guide, review the
[shared responsibility model](dedicated_for_government_shared_responsibility_model.md) for GitLab Dedicated for Government.
The shared responsibility model is the foundation for understanding what hardening must be
applied by federal agency administrators.

## Source 10: security_dedicated_for_government_secure_config_guide.md > General

{{< details >}}

- Tier: Ultimate
- Offering: GitLab Dedicated for Government

{{< /details >}}

FedRAMP requires Cloud Service Providers to create, maintain, and publish a
[secure configuration guide](https://www.fedramp.gov/docs/rev5/balance/secure-configuration-guide/).
The mandate includes both required and recommended criteria. Use this page to harden your
Dedicated for Government instance and align with the latest FedRAMP guidance.

Required criteria:

- Instructions on how to securely access, configure, operate, and decommission top-level
  administrator accounts that control enterprise access to the entire cloud service offering.
- Explanations of security-related settings that can be operated only by top-level
  administrator accounts and their security implications.

Recommended criteria:

- Explanations of security-related settings that can be operated only by privileged accounts
  and their security implications.
- Secure defaults for top-level administrator accounts and privileged accounts when initially
  provisioned.

GitLab has an expansive set of configuration guidance available for US federal agencies and
organizations serving the public sector.
With [transparency as a core value](https://handbook.gitlab.com/handbook/values/#transparency),
the [GitLab documentation](https://docs.gitlab.com) already addresses the required elements
of the secure configuration guide in detail.

## Source 11: security_dedicated_for_government_secure_config_guide.md > Recommendation 1

Section: Recommendation 1

FedRAMP recommendation: Provide explanations of security-related settings that can be operated only by privileged accounts and their security implications.

## Source 12: security_dedicated_for_government_secure_config_guide.md > Recommendation 1: Security settings for privileged accounts > Access management

Section: Recommendation 1: Security settings for privileged accounts > Access management

The following roles have privileged functions beyond standard user access:

- Maintainer
- Owner

These roles have [extensive permissions documentation](../user/permissions.md) that requires
careful review when provisioning users to projects and groups.

#### Access management in the Admin area

In the Admin area, administrators can
[export permissions](../administration/admin_area.md#user-permission-export),
[review user identities](../administration/admin_area.md#user-identities),
[administer groups](../administration/admin_area.md#administering-groups), and more.
Functions useful for meeting FedRAMP and NIST 800-53 requirements include:

- [Reset user password](reset_user_password.md) when suspected of compromise.

- [Unlock users](unlock_user.md).

By default, GitLab locks users after 10 failed sign-in
  attempts.

Users remain locked for 10 minutes or until an administrator unlocks them.

Per guidance in AC-7, FedRAMP defers to NIST 800-63B for defining parameters for account
  lockouts, which the default setting satisfies.

- Review [abuse reports](../administration/review_abuse_reports.md) or
  [spam logs](../administration/review_spam_logs.md).

FedRAMP requires organizations to
  monitor accounts for atypical use (AC-2(12)).

Users can flag abuse in abuse reports, where
  administrators can remove access pending investigation.

Spam logs are consolidated in the
  **Spam logs** section of the Admin area.

Administrators can remove, block, or trust users
  flagged in that area.

- [Credentials inventory](../administration/credentials_inventory.md): Review all secrets
  used in a GitLab instance in one place.

A consolidated view of credentials, tokens, and
  keys can help satisfy requirements such as reviewing passwords or rotating credentials.

- [Default session durations](../administration/settings/account_and_limit_settings.md#customize-the-default-session-duration):
  FedRAMP requires that inactive users are logged out after a set time period.

FedRAMP does
  not specify the time period, but clarifies that privileged users should be logged out at
  the end of the standard work period.

- [Provision new users](../user/profile/account/create_accounts.md): Create users through
  the Admin area UI.

In compliance with IA-5, GitLab requires new users to change their
  passwords on first login.

## Source 13: security_dedicated_for_government_secure_config_guide.md > Recommendation 1: Security settings for privileged accounts > Audit logging and incident management

Section: Recommendation 1: Security settings for privileged accounts > Audit logging and incident management

You are responsible for consuming your application logs. Contact the GitLab Support team to
access specific logs in your tenant's S3 buckets. Underlying infrastructure logs are managed
by Dedicated for Government engineers and monitored by GitLab Security.

## Source 14: security_dedicated_for_government_secure_config_guide.md > Requirement 1: Top-level administrator account lifecycle

Section: Requirement 1: Top-level administrator account lifecycle

This section covers the full lifecycle of top-level administrator accounts, from secure
setup and day-to-day operation to safe decommission.

FedRAMP requirement: Explain how to securely access, configure, operate, and
decommission top-level administrative accounts that control enterprise access to the entire
cloud service offering.

## Source 15: security_dedicated_for_government_secure_config_guide.md > Requirement 1: Top-level administrator account lifecycle > Access lifecycle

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

## Source 16: security_dedicated_for_government_secure_config_guide.md > Requirement 1: Top-level administrator account lifecycle > Access lifecycle

Section: Requirement 1: Top-level administrator account lifecycle > Access lifecycle

can be assigned to specific users through the following roles at the project level: - Minimal Access
- Guest
- Planner
- Reporter
- Developer
- Maintainer
- Owner GitLab also supports the following user types for unique use cases:

- [Auditor users](../administration/auditor_users.md): Provides read-only access to all
  groups, projects, and other resources except the Admin area and project or group settings.
  Use the auditor role when engaging with third-party auditors that require access to certain
  projects to validate processes.
- [External users](../administration/external_users.md): Provides limited access for users
  outside your organization, such as contractors or other third parties. Controls such as
  IA-4(4) require non-organizational users to be identified and managed in accordance with
  company policy. Setting external users reduces risk by limiting access to projects by
  default and helping administrators identify users not employed by the organization.
- [Service accounts](../user/profile/service_accounts.md): Accommodates automated tasks.
  Service accounts do not use a seat under the license.

GitLab supports [custom roles](../user/custom_roles/_index.md) for unique permission
requirements. For more information, see
[project permissions](../user/permissions.md#project-permissions) and
[group permissions](../user/permissions.md#group-permissions).

Once sufficient user structure is established with administrators provisioned in your identity
platform, treat the top-level administrator account as a break-glass account, with all other
administrative activities occurring through your standard identity provider.

## Source 17: security_dedicated_for_government_secure_config_guide.md > Requirement 2

Section: Requirement 2

FedRAMP requirement: Provide explanations of security-related settings that can be operated only by top-level administrative accounts and their security implications.

This section enumerates configuration settings specifically available to Dedicated for Government and point customers to the broad documentation already available for [administering GitLab](../administration/_index.md).

## Source 18: security_dedicated_for_government_secure_config_guide.md > Requirement 2: Security settings for top-level administrator accounts

Section: Requirement 2: Security settings for top-level administrator accounts

Security settings available only to top-level administrators have direct implications for
the security posture of your entire instance.

FedRAMP requirement: Provide explanations of security-related settings that
can be operated only by top-level administrative accounts and their security implications.

## Source 19: security_hardening_nist_800_53.md > Configuration by control family > Access Control (AC) and Identification and Authentication (IA)

Section: Configuration by control family > Access Control (AC) and Identification and Authentication (IA)

The auditor role provides read-only access to all groups, projects and other resources except for the **Admin** area and project/group settings. You can use the auditor role when engaging with third-party auditors that require access to certain projects to validate processes.

- [External Users](../administration/external_users.md) -
  External users can be set to provide limited access for users that
  may not be part of the organization. Typically, this can be used to
  satisfy managing access for contractors or other third parties.
  Controls such as IA-4(4) require non-organizational users to be
  identified and managed in accordance with company policy. Setting
  external users can reduce risk to an organization by limiting access
  to projects by default and assisting administrators in identifying
  which users are not employed by the organization.

- [Service Accounts](../user/profile/service_accounts.md) -
  Service accounts may be added to accommodate automated tasks.
  Service accounts do not use a seat under the license.

**Admin** area - In the **Admin** area, administrators can [export permissions](../administration/admin_area.md#user-permission-export),
[review user identities](../administration/admin_area.md#user-identities), [administer groups](../administration/admin_area.md#administering-groups),
and much more. Functions that can be used to meet FedRAMP / NIST 800-53
requirements:

- [Reset user password](reset_user_password.md) when suspected of compromise.

- [Unlock users](unlock_user.md).
  By default, GitLab locks users after 10 failed sign-in attempts.
  Users remain locked for 10 minutes or until an administrator unlocks
  the user. In GitLab 16.5 and later, administrators can [use the API](../api/settings.md#available-settings)
  to configure max login attempts and time period for remaining locked
  out. Per guidance in AC-7, FedRAMP defers to NIST 800-63B for
  defining parameters for account lockouts, which the default setting
  satisfies.

## Source 20: security_hardening_nist_800_53.md > Configuration by control family > Risk Assessment and System and Information Integrity (RA)

Section: Configuration by control family > Risk Assessment and System and Information Integrity (RA)

#### Scanning

NIST 800-53 requires continuous monitoring for vulnerabilities and flaw
remediation. In addition to infrastructure scanning, compliance
frameworks like FedRAMP have scoped in containers and DAST scans into
monthly reporting requirements. GitLab provides security
[tooling that can support container scanning](../user/application_security/container_scanning/_index.md),
including [Trivy](https://github.com/aquasecurity/trivy)
and [Grype](https://github.com/anchore/grype) scanners.
Additionally, GitLab provides [dependency scanning functionality](../user/application_security/dependency_scanning/_index.md).
DAST in GitLab can be used to
satisfy web application scanning requirements. [GitLab DAST](../user/application_security/dast/_index.md)
can be configured to run in a pipeline and produce vulnerability reports
for running web applications.

Additional security features that may be used to secure and manage
application code include:

- [Static application security testing (SAST)](../user/application_security/sast/_index.md)

- [Secret detection](../user/application_security/secret_detection/_index.md)

- [API security](../user/application_security/api_security/_index.md)

#### Patch Management

GitLab documents its [Release and Maintenance Policy](../policy/maintenance.md)
in the documentation. Prior to upgrading a GitLab instance, review the
available guidance, which can assist with [planning an upgrade](../update/plan_your_upgrade.md),
[upgrading without downtime](../update/zero_downtime.md),
and other [upgrade paths](../update/upgrade_paths.md).

[Security dashboards](../user/application_security/security_dashboard/_index.md)
can be configured to track vulnerability data over time, which you can use to identify
trends in vulnerability management programs.
