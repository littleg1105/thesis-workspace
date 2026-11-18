# Passages for story GL-RP-002

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: auth_smartcard.md > Authentication methods > Authentication against an Active Directory LDAP server

Section: Authentication methods > Authentication against an Active Directory LDAP server

The reverse issuer formats sort the issuer string from the smallest unit to the largest. Some
Active Directory servers store certificates in this format.

> [!note]
> If no `smartcard_ad_cert_format` is specified, but an LDAP server is configured with `active_directory: true` and smart cards enabled, GitLab defaults to the behavior of 16.8 and earlier, and uses `certificateExactMatch` on the `userCertificate` attribute.

## Source 2: auth_smartcard.md > Configure GitLab for smart card authentication

Section: Configure GitLab for smart card authentication

For Linux package installations:

1. Edit `/etc/gitlab/gitlab.rb`:

```ruby
   # Allow smart card authentication
   gitlab_rails['smartcard_enabled'] = true

# Path to a file containing a CA certificate
   gitlab_rails['smartcard_ca_file'] = "/etc/ssl/certs/CA.pem"

# Host and port where the client side certificate is requested by the
   # webserver (NGINX/Apache)
   gitlab_rails['smartcard_client_certificate_required_host'] = "smartcard.example.com"
   gitlab_rails['smartcard_client_certificate_required_port'] = 3444
   ```

> [!note]
   > Assign a value to at least one of the following variables:
   > `gitlab_rails['smartcard_client_certificate_required_host']` or
   > `gitlab_rails['smartcard_client_certificate_required_port']`.

1. Save the file and [reconfigure](../restart_gitlab.md#reconfigure-a-linux-package-installation)
   GitLab for the changes to take effect.

For self-compiled installations:

1. Configure NGINX to request a client side certificate

In NGINX configuration, an **additional** server context must be defined with
   the same configuration except:

- The additional NGINX server context must be configured to run on a different
     port:

```plaintext
     listen *:3444 ssl;
     ```

- It can also be configured to run on a different hostname:

```plaintext
     listen smartcard.example.com:443 ssl;
     ```

- The additional NGINX server context must be configured to require the client
     side certificate:

```plaintext
     ssl_verify_depth 2;
     ssl_client_certificate /etc/ssl/certs/CA.pem;
     ssl_verify_client on;
     ```

- The additional NGINX server context must be configured to forward the client
     side certificate:

```plaintext
     proxy_set_header    X-SSL-Client-Certificate    $ssl_client_escaped_cert;
     ```

For example, the following is an example server context in an NGINX
   configuration file (such as in `/etc/nginx/sites-available/gitlab-ssl`):

```plaintext
   server {
       listen smartcard.example.com:3443 ssl;

# certificate for configuring SSL
       ssl_certificate /path/to/example.com.crt;
       ssl_certificate_key /path/to/example.com.key;

## Source 3: auth_smartcard.md > Configure GitLab for smart card authentication

Section: Configure GitLab for smart card authentication

```plaintext
   server {
       listen smartcard.example.com:3443 ssl; # certificate for configuring SSL
       ssl_certificate /path/to/example.com.crt;
       ssl_certificate_key /path/to/example.com.key;

ssl_verify_depth 2;
       # CA certificate for client side certificate verification
       ssl_client_certificate /etc/ssl/certs/CA.pem;
       ssl_verify_client on;

location / {
           proxy_set_header    Host                        $http_host;
           proxy_set_header    X-Real-IP                   $remote_addr;
           proxy_set_header    X-Forwarded-For             $proxy_add_x_forwarded_for;
           proxy_set_header    X-Forwarded-Proto           $scheme;
           proxy_set_header    Upgrade                     $http_upgrade;
           proxy_set_header    Connection                  $connection_upgrade;

proxy_set_header    X-SSL-Client-Certificate    $ssl_client_escaped_cert;

proxy_read_timeout 300;

proxy_pass http://gitlab-workhorse;
       }
   }
   ```

1. Edit `config/gitlab.yml`:

```yaml
   ## Smart card authentication settings
   smartcard:
     # Allow smart card authentication
     enabled: true

# Path to a file containing a CA certificate
     ca_file: '/etc/ssl/certs/CA.pem'

# Host and port where the client side certificate is requested by the
     # webserver (NGINX/Apache)
     client_certificate_required_host: smartcard.example.com
     client_certificate_required_port: 3443
   ```

> [!note]
   > Assign a value to at least one of the following variables:
   > `client_certificate_required_host` or `client_certificate_required_port`.

1. Save the file and [restart](../restart_gitlab.md#self-compiled-installations)
   GitLab for the changes to take effect.

## Source 4: kubernetes.rb:251 > kubernetes.rb:251

### code search hit (pattern: 'ssl_context|tls_config|client_auth|mtls_enabled|verify_peer')
File: app/models/clusters/platforms/kubernetes.rb:251
```
auth_options: kubeclient_auth_options,
```

## Source 5: kubernetes.rb:277 > kubernetes.rb:277

### code search hit (pattern: 'ssl_context|tls_config|client_auth|mtls_enabled|verify_peer')
File: app/models/clusters/platforms/kubernetes.rb:277
```
def kubeclient_auth_options
```

## Source 6: none > none

No documentation was found for this story.

## Source 7: project.rb:521 > project.rb:521

### code search hit (pattern: '(client_cert|client_key|ca_cert|mtls|mutual_tls)')
File: app/models/project.rb:521
```
has_many :error_tracking_client_keys, inverse_of: :project, class_name: 'ErrorTracking::ClientKey'
```

## Source 8: project.rb:521 > project.rb:521

### code search hit (pattern: '(client_cert|client_key|ca_cert|ssl_cert|tls_cert|pem_file|certificate_path)')
File: app/models/project.rb:521
```
has_many :error_tracking_client_keys, inverse_of: :project, class_name: 'ErrorTracking::ClientKey'
```

## Source 9: project_error_tracking_setting.rb:56 > project_error_tracking_setting.rb:56

### code search hit (pattern: '(client_cert|client_key|ca_cert|mtls|mutual_tls)')
File: app/models/error_tracking/project_error_tracking_setting.rb:56
```
after_save :create_client_key!
```

## Source 10: project_error_tracking_setting.rb:56 > project_error_tracking_setting.rb:56

### code search hit (pattern: '(client_cert|client_key|ca_cert|ssl_cert|tls_cert|pem_file|certificate_path)')
File: app/models/error_tracking/project_error_tracking_setting.rb:56
```
after_save :create_client_key!
```

## Source 11: project_error_tracking_setting.rb:72 > project_error_tracking_setting.rb:72

### code search hit (pattern: '(client_cert|client_key|ca_cert|mtls|mutual_tls)')
File: app/models/error_tracking/project_error_tracking_setting.rb:72
```
client_key&.sentry_dsn
```

## Source 12: project_error_tracking_setting.rb:72 > project_error_tracking_setting.rb:72

### code search hit (pattern: '(client_cert|client_key|ca_cert|ssl_cert|tls_cert|pem_file|certificate_path)')
File: app/models/error_tracking/project_error_tracking_setting.rb:72
```
client_key&.sentry_dsn
```

## Source 13: security_dedicated_for_government_secure_config_guide.md > Architecture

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

## Source 14: security_dedicated_for_government_secure_config_guide.md > General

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

## Source 15: security_dedicated_for_government_secure_config_guide.md > Recommendation 1

Section: Recommendation 1

FedRAMP recommendation: Provide explanations of security-related settings that can be operated only by privileged accounts and their security implications.

## Source 16: security_dedicated_for_government_secure_config_guide.md > Recommendation 1: Security settings for privileged accounts > Risk assessment and system and information integrity

Section: Recommendation 1: Security settings for privileged accounts > Risk assessment and system and information integrity

You are responsible for establishing tools to secure your code. GitLab includes a suite of
[detection tools](../user/application_security/detect/_index.md) that you can incorporate
into the development of your applications, including:

- [Security configuration](../user/application_security/detect/security_configuration.md)
- [Container scanning](../user/application_security/container_scanning/_index.md)
- [Dependency scanning](../user/application_security/dependency_scanning/_index.md)
- [Static application security testing (SAST)](../user/application_security/sast/_index.md)
- [Infrastructure as Code (IaC) scanning](../user/application_security/iac_scanning/_index.md)
- [Secret detection](../user/application_security/secret_detection/_index.md)
- [Dynamic application security testing (DAST)](../user/application_security/dast/_index.md)
- [API fuzzing](../user/application_security/api_fuzzing/_index.md)
- [Coverage-guided fuzz testing](../user/application_security/coverage_fuzzing/_index.md)

You can enforce specific CI jobs to ensure all code is assessed for vulnerabilities before
being merged.

## Source 17: security_dedicated_for_government_secure_config_guide.md > Recommendation 1: Security settings for privileged accounts > SSH keys

Section: Recommendation 1: Security settings for privileged accounts > SSH keys

GitLab [provides instructions](../user/ssh.md) on how to configure SSH keys to authenticate
and communicate with Git. [Commits can be signed](../user/project/repository/signed_commits/ssh.md),
providing additional verification for anyone with a public key. Administrators can
[establish minimum key technologies and key lengths](ssh_keys_restrictions.md).

You are responsible for ensuring that SSH keys are generated with FIPS-validated
cryptographic modules.

## Source 18: security_dedicated_for_government_secure_config_guide.md > Requirement 1: Top-level administrator account lifecycle

Section: Requirement 1: Top-level administrator account lifecycle

This section covers the full lifecycle of top-level administrator accounts, from secure
setup and day-to-day operation to safe decommission.

FedRAMP requirement: Explain how to securely access, configure, operate, and
decommission top-level administrative accounts that control enterprise access to the entire
cloud service offering.

## Source 19: security_dedicated_for_government_secure_config_guide.md > Requirement 1: Top-level administrator account lifecycle > Access lifecycle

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

## Source 20: security_dedicated_for_government_secure_config_guide.md > Requirement 1: Top-level administrator account lifecycle > Access lifecycle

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

## Source 21: security_dedicated_for_government_secure_config_guide.md > Requirement 2

Section: Requirement 2

FedRAMP requirement: Provide explanations of security-related settings that can be operated only by top-level administrative accounts and their security implications.

This section enumerates configuration settings specifically available to Dedicated for Government and point customers to the broad documentation already available for [administering GitLab](../administration/_index.md).

## Source 22: security_dedicated_for_government_secure_config_guide.md > Requirement 2 > Infrastructure configurations by top-Level administrators

Section: Requirement 2 > Infrastructure configurations by top-Level administrators

GitLab Dedicated for Government allows for specific infrastructure-level security and architecture configurations to be requested by top-level customer administrators, triggered through requests to the GitLab Support team.

These configurations include:

- Establishing network connectivity with resources outside of the tenant, i.e. via PrivateLink.
- Bringing customer-supplied keys (Bring-Your-Own-Key) - Customers can request that the GitLab tenant uses customer-supplied keys.
- Setting Custom Domains - Customers can request that the GitLab tenant uses a customer-supplied domain, rather than the standard Dedicated for Government domain. It is the customer's responsibility to ensure that the supplied domain meets all relevant mandates for DNSSEC.
- Selecting a reference architecture
- Selecting a total repository capacity
- Selecting a tenant name
- Selecting availability zones
- Receiving license keys
- Setting root user passwords
- Selecting a release rollout/maintenance schedule
- Setting inbound and outbound IP/domain allowlists

## Source 23: security_dedicated_for_government_secure_config_guide.md > Requirement 2: Security settings for top-level administrator accounts

Section: Requirement 2: Security settings for top-level administrator accounts

Security settings available only to top-level administrators have direct implications for
the security posture of your entire instance.

FedRAMP requirement: Provide explanations of security-related settings that
can be operated only by top-level administrative accounts and their security implications.

## Source 24: x509_certificate_credentials_validator.rb:34 > x509_certificate_credentials_validator.rb:34

### code search hit (pattern: '(load_pem|parse_pem|read_certificate|load_certificate)')
File: app/validators/x509_certificate_credentials_validator.rb:34
```
unless certificate = read_certificate(record)
```

## Source 25: x509_certificate_credentials_validator.rb:59 > x509_certificate_credentials_validator.rb:59

### code search hit (pattern: '(load_pem|parse_pem|read_certificate|load_certificate)')
File: app/validators/x509_certificate_credentials_validator.rb:59
```
def read_certificate(record)
```
