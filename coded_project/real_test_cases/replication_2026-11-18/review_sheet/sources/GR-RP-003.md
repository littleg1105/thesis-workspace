# Passages for story GR-RP-003

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: _index.md > Configure RBAC

Section: Configure RBAC

[Role-based access control (RBAC)](/docs/grafana/latest/administration/roles-and-permissions/access-control/plan-rbac-rollout-strategy/) for Grafana Enterprise and Grafana Cloud provides a standardized way of granting, changing, and revoking access, so that users can view and modify Grafana resources.

A user is any individual who can log in to Grafana. Each user has a role that includes permissions. Permissions determine the tasks a user can perform in the system.

Each permission contains one or more actions and a scope.

## Source 2: _index.md > Plan your IAM integration strategy > How to work with roles? > Role-based access control

Section: Plan your IAM integration strategy > How to work with roles? > Role-based access control

{{< admonition type="note" >}}
Available in [Grafana Enterprise](../../introduction/grafana-enterprise/) and [Grafana Cloud](/docs/grafana-cloud/).
{{< /admonition >}}

If you think that the basic organization and server administrator roles are too limiting, it might be beneficial to employ [role-based access control (RBAC)](../../administration/roles-and-permissions/access-control/).
RBAC is a flexible approach to managing user access to Grafana resources, including users, data sources, and reports. It enables easy granting, changing, and revoking of read and write access for users.

RBAC comes with pre-defined roles, such as data source writer, which allows updating, reading, or querying all data sources.
You can assign these roles to users, teams, and service accounts.

In addition, RBAC empowers you to generate personalized roles and modify permissions authorized by the standard Grafana roles.

## Source 3: _index.md > Role-based access control (RBAC) > About RBAC

Section: Role-based access control (RBAC) > About RBAC

Role-based access control (RBAC) provides a standardized way of granting, changing, and revoking access so that users can view and modify Grafana resources, such as users and reports.
RBAC extends Grafana basic roles that are included in Grafana OSS, and enables more granular control of users’ actions.

By using RBAC you can provide users with permissions that extend the permissions available with basic roles. For example, you can use RBAC to:

- Modify existing basic roles: for example, enable an editor to create reports
- Assign fixed roles to users and teams: for example, grant an engineering team the ability to create data sources
- Create custom roles: for example, a role that allows users to create and edit dashboards, but not delete them

RBAC roles contain multiple permissions, each of which has an action and a scope:

- **Role:** `fixed:datasources:reader`
  - **Permission:**
    - **Action:** `datasources:read`
    - **Scope:** `datasources:*`

For information on the RBAC API refer to [RBAC API](ref:api-rbac).

## Source 4: _index.md > Roles and permissions > Grafana Enterprise user permissions features > Role-based access control

Section: Roles and permissions > Grafana Enterprise user permissions features > Role-based access control

RBAC provides you a way of granting, changing, and revoking user read and write access to Grafana resources, such as users, reports, and authentication.

For more information about RBAC, refer to [Role-based access control](access-control/).

## Source 5: access_control.md > RBAC API

Section: RBAC API

> Role-based access control API is only available in Grafana Cloud or Grafana Enterprise. Read more about [Grafana Enterprise](/docs/grafana/latest/introduction/grafana-enterprise/).

The API can be used to create, update, delete, get, and list roles.

To check which basic or fixed roles have the required permissions, refer to [RBAC role definitions](/docs/grafana/latest/administration/roles-and-permissions/access-control/rbac-fixed-basic-role-definitions).

## Source 6: auth_token_slow_test.js:27 > auth_token_slow_test.js:27

### code search hit (pattern: '(login|auth|authenticate|session|access)')
File: devenv/docker/loadtest/auth_token_slow_test.js:27
```
group(`user auth token slow test (queries between 1 and ${slowQuery} seconds)`, () => {
```

## Source 7: code:playwright.storybook.config.ts:24 > code:playwright.storybook.config.ts:24

### code search hit (pattern: '(ip|IP|address|range|CIDR|subnet)')
File: playwright.storybook.config.ts:24
```
stderr: 'pipe',
```

## Source 8: data.js:106 > data.js:106

### code search hit (pattern: '(ip|IP|address|range|CIDR|subnet)')
File: devenv/docker/blocks/elastic/data/data.js:106
```
description: {
```

## Source 9: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise

Section: Configure Grafana Enterprise

This page describes Grafana Enterprise-specific configuration options that you can specify in a `.ini` configuration file or using environment variables. Refer to [Configuration](../) for more information about available configuration options.

## Source 10: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [analytics.summaries] > buffer_write_interval

Section: Configure Grafana Enterprise > [analytics.summaries] > buffer_write_interval

Interval for writing dashboard usage stats buffer to database.

## Source 11: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [analytics.summaries] > buffer_write_timeout

Section: Configure Grafana Enterprise > [analytics.summaries] > buffer_write_timeout

Timeout for writing dashboard usage stats buffer to database.

## Source 12: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [analytics.summaries] > rollup_interval

Section: Configure Grafana Enterprise > [analytics.summaries] > rollup_interval

Interval for trying to roll up per dashboard usage summary. Only rolled up at most once per day.

## Source 13: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [analytics.summaries] > rollup_timeout

Section: Configure Grafana Enterprise > [analytics.summaries] > rollup_timeout

Timeout for trying to rollup per dashboard usage summary.

## Source 14: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [analytics.views] > recent_users_age

Section: Configure Grafana Enterprise > [analytics.views] > recent_users_age

Age for recent active users.

## Source 15: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [auditing]

Section: Configure Grafana Enterprise > [auditing]

[Auditing](../../configure-security/audit-grafana/) allows you to track important changes to your Grafana instance. By default, audit logs are logged to file but the auditing feature also supports sending logs directly to Loki.

## Source 16: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [auth.saml] > allowed_organizations

Section: Configure Grafana Enterprise > [auth.saml] > allowed_organizations

List of comma- or space-separated organizations. Each user must be a member of at least one organization to log in.

## Source 17: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [enterprise] > auto_refresh_license

Section: Configure Grafana Enterprise > [enterprise] > auto_refresh_license

When enabled, Grafana will send the license and usage statistics to
the license issuer. If the license has been updated on the issuer's
side to be valid for a different number of users or a new duration,
your Grafana instance will be updated with the new terms
automatically. Defaults to `true`.

{{< admonition type="note" >}}
The license only automatically updates once per day. To immediately update the terms for a license, use the Grafana UI to renew your license token.
{{< /admonition >}}

## Source 18: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [enterprise] > license_path

Section: Configure Grafana Enterprise > [enterprise] > license_path

Local filesystem path to Grafana Enterprise's license file.
Defaults to `<paths.data>/license.jwt`.

## Source 19: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [enterprise] > license_text

Section: Configure Grafana Enterprise > [enterprise] > license_text

When set to the text representation (i.e. content of the license file)
of the license, Grafana will evaluate and apply the given license to
the instance.

## Source 20: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [enterprise] > license_validation_type

Section: Configure Grafana Enterprise > [enterprise] > license_validation_type

When set to `aws`, Grafana will validate its license status with Amazon Web Services (AWS) instead of with Grafana Labs. Only use this setting if you purchased an Enterprise license from AWS Marketplace. Defaults to empty, which means that by default Grafana Enterprise will validate using a license issued by Grafana Labs. For details about licenses issued by AWS, refer to [Activate a Grafana Enterprise license purchased through AWS Marketplace](../../../administration/enterprise-licensing/activate-aws-marketplace-license/).

## Source 21: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [reporting] > allowed_domains

Section: Configure Grafana Enterprise > [reporting] > allowed_domains

Allowed domains to receive reports. Use an asterisk (`*`) to allow all domains. Use a comma-separated list to allow multiple domains. Example: `allowed_domains = grafana.com`, example.org. Default is `*`.

## Source 22: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [reporting] > concurrent_render_limit

Section: Configure Grafana Enterprise > [reporting] > concurrent_render_limit

Maximum number of concurrent calls to the rendering service. Default is `4`.

## Source 23: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [reporting] > enabled

Section: Configure Grafana Enterprise > [reporting] > enabled

Enable or disable the reporting feature. When disabled, no reports are generated, and the UI is hidden. By default, reporting is enabled (`true`).

## Source 24: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [reporting] > font_bold

Section: Configure Grafana Enterprise > [reporting] > font_bold

Name of the TrueType font file with bold style.

## Source 25: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [reporting] > font_italic

Section: Configure Grafana Enterprise > [reporting] > font_italic

Name of the TrueType font file with italic style. Default is `DejaVuSansCondensed-Oblique.ttf`.

## Source 26: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [reporting] > font_min_text_size

Section: Configure Grafana Enterprise > [reporting] > font_min_text_size

The minimum pixel size that Grafana uses when rendering fonts. Default is `4`.

## Source 27: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [reporting] > font_regular

Section: Configure Grafana Enterprise > [reporting] > font_regular

Name of the TrueType font file with regular style. Default is `DejaVuSansCondensed.ttf`.

## Source 28: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [reporting] > fonts_path

Section: Configure Grafana Enterprise > [reporting] > fonts_path

Path to the directory containing font files.

## Source 29: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [reporting] > image_scale_factor

Section: Configure Grafana Enterprise > [reporting] > image_scale_factor

Scale factor for rendering images. Value `2` is enough for monitor resolutions, `4` would be better for printed material. Setting a higher value affects performance and memory. Default is `2`.

## Source 30: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [reporting] > max_attachment_size_mb

Section: Configure Grafana Enterprise > [reporting] > max_attachment_size_mb

Set the maximum file size in megabytes for the report email attachments. Default is `10`.

## Source 31: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [reporting] > max_retries_per_panel

Section: Configure Grafana Enterprise > [reporting] > max_retries_per_panel

Maximum number of times the following reporting rendering requests are retried before returning an error: generating PDFs, generating embedded dashboard images for report emails, and generating attached CSV files. To disable the retry feature, enter `0`. This is available in public preview and requires the `reportingRetries` feature toggle. Default is `3`.

## Source 32: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [reporting] > rendering_timeout

Section: Configure Grafana Enterprise > [reporting] > rendering_timeout

Timeout for the following reporting rendering requests: generating PDFs, generating embedded dashboard images for report emails, and generating attached CSV files. Default is 10 seconds (`10s`).

## Source 33: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [security.egress] > host_allow_list

Section: Configure Grafana Enterprise > [security.egress] > host_allow_list

A list of hostnames or IP addresses separated by spaces for which requests are allowed. All other requests are blocked.

## Source 34: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [security.egress] > host_deny_list

Section: Configure Grafana Enterprise > [security.egress] > host_deny_list

A list of hostnames or IP addresses separated by spaces for which requests are blocked.

## Source 35: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [usage_insights.export.storage.loki] > batch_size_bytes

Section: Configure Grafana Enterprise > [usage_insights.export.storage.loki] > batch_size_bytes

How many events (in bytes) to accumulate in a single batch before sending it to Loki. Defaults to 100 KiB.

Whatever happens first between `batch_wait_duration` and `batch_size_bytes` will trigger the batch to be sent to Loki.

If you wish to always wait for the `batch_wait_duration`, set this to a very high number.

## Source 36: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [usage_insights.export.storage.loki] > batch_wait_duration

Section: Configure Grafana Enterprise > [usage_insights.export.storage.loki] > batch_wait_duration

How long to wait before sending a request to Loki with the batch of events. Uses duration format: e.g. 5s, 1m. Defaults to 5s.

Whatever happens first between `batch_wait_duration` and `batch_size_bytes` will trigger the batch to be sent to Loki.

If the wait duration is very long and the `batch_size_bytes` is very high, events may take a long time to be sent.

## Source 37: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [usage_insights.export.storage.loki] > tenant_id

Section: Configure Grafana Enterprise > [usage_insights.export.storage.loki] > tenant_id

Set the tenant ID for Loki communication, which is disabled by default. The tenant ID is required to interact with Loki running in [multi-tenant mode](/docs/loki/latest/operations/multi-tenancy/).

## Source 38: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [usage_insights.export.storage.loki] > tls

Section: Configure Grafana Enterprise > [usage_insights.export.storage.loki] > tls

Decide whether or not to enable the TLS (Transport Layer Security) protocol when establishing the connection to Loki. Defaults to true.

## Source 39: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [usage_insights.export.storage.loki] > type

Section: Configure Grafana Enterprise > [usage_insights.export.storage.loki] > type

Set the communication protocol to use with Loki, which is either `grpc` or `http`. Defaults to `grpc`.

## Source 40: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [usage_insights.export.storage.loki] > url

Section: Configure Grafana Enterprise > [usage_insights.export.storage.loki] > url

Set the address for writing logs to Loki (format must be host:port).

## Source 41: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [usage_insights.export]

Section: Configure Grafana Enterprise > [usage_insights.export]

By [exporting usage logs](../../configure-security/export-logs/), you can directly query them and create dashboards of the information that matters to you most, such as dashboard errors, most active organizations, or your top-10 most-used queries.

## Source 42: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [usage_insights.export] > enabled

Section: Configure Grafana Enterprise > [usage_insights.export] > enabled

Enable the usage insights export feature.

## Source 43: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [usage_insights.export] > storage

Section: Configure Grafana Enterprise > [usage_insights.export] > storage

Specify a storage type. Defaults to `loki`.

## Source 44: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [white_labeling] > app_title

Section: Configure Grafana Enterprise > [white_labeling] > app_title

Set to your company name to override application title.

## Source 45: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [white_labeling] > apple_touch_icon

Section: Configure Grafana Enterprise > [white_labeling] > apple_touch_icon

Set to complete URL to override Apple/iOS icon.

## Source 46: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [white_labeling] > fav_icon

Section: Configure Grafana Enterprise > [white_labeling] > fav_icon

Set to complete URL to override fav icon (icon shown in browser tab).

## Source 47: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [white_labeling] > footer_links

Section: Configure Grafana Enterprise > [white_labeling] > footer_links

List the link IDs to use here. Grafana will look for matching link configurations, the link IDs should be space-separated and contain no whitespace.

## Source 48: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [white_labeling] > hide_edition

Section: Configure Grafana Enterprise > [white_labeling] > hide_edition

Set to `true` to remove the Grafana edition from appearing in the footer.

## Source 49: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [white_labeling] > login_background

Section: Configure Grafana Enterprise > [white_labeling] > login_background

Set to complete CSS background expression to override login background. Example:

```bash
[white_labeling]
login_background = url(http://www.bhmpics.com/wallpapers/starfield-1920x1080.jpg)
```

## Source 50: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [white_labeling] > login_logo

Section: Configure Grafana Enterprise > [white_labeling] > login_logo

Set to complete URL to override login logo.

## Source 51: setup-grafana/configure-grafana/enterprise-configuration/index.md > Configure Grafana Enterprise > [white_labeling] > menu_logo

Section: Configure Grafana Enterprise > [white_labeling] > menu_logo

Set to complete URL to override menu logo.

## Source 52: setup-grafana/configure-security/_index.md > Configure security

Section: Configure security

If you run non-Grafana web services on your Grafana server or within its local network, then they might be vulnerable to exploitation through the Grafana data source proxy or other methods.

To prevent this type of exploitation from happening, we recommend that you apply one or more of the precautions listed below.

## Source 53: setup-grafana/configure-security/_index.md > Configure security > Firewall rules

Section: Configure security > Firewall rules

Configure a firewall to restrict Grafana from making network requests to sensitive internal web services.

There are many firewall tools available. Refer to the documentation for your specific security tool. For example, Linux users can use [iptables](https://en.wikipedia.org/wiki/Iptables).

## Source 54: setup-grafana/configure-security/_index.md > Configure security > Implications of enabling anonymous access to dashboards

Section: Configure security > Implications of enabling anonymous access to dashboards

When you enable anonymous access in Grafana, any visitor or user can use Grafana as a Viewer without signing in. This section lists the security implications of enabling Anonymous access.

- Anyone with the URL of a dashboard accessible by the Viewer role can access that dashboard.
- New dashboards are publicly available unless the dashboard creator hides them from **all Viewers**.
- Anyone can edit or delete dashboards that have granted Edit or Admin abilities to Viewers.
- Anyone can make `view` calls to the API and list all folders, dashboards, and data sources.
- Anyone can make arbitrary queries to any data source that the Grafana instance is configured with.

## Source 55: setup-grafana/configure-security/_index.md > Configure security > Limit IP addresses/hostnames for data source URL

Section: Configure security > Limit IP addresses/hostnames for data source URL

You can configure Grafana to only allow certain IP addresses or hostnames to be used as data source URLs and proxied through the Grafana data source proxy. Refer to [data_source_proxy_whitelist](../configure-grafana/#data_source_proxy_whitelist) for usage instructions.

## Source 56: setup-grafana/configure-security/_index.md > Configure security > Limit Viewer query permissions

Section: Configure security > Limit Viewer query permissions

Users with the `Viewer role` can enter _any possible query_ in _any_ of the data sources available in the **organization**, not just the queries that are defined on the dashboards for which the user has Viewer permissions.

For example, in a Grafana instance with one data source, one dashboard, and one panel that has one query defined, you might assume that a Viewer can only see the result of the query defined in that panel. Actually, the Viewer has access to send any query to the data source. With a command-line tool like curl (there are many tools for this), the Viewer can make their own query to the data source and potentially access sensitive data.

To address this vulnerability, you can restrict data source query access in the following ways:

- Create multiple data sources with some restrictions added in data source configuration that restrict access (like database name or credentials). Then use the [Data Source Permissions](../../administration/data-source-management/#data-source-permissions) Enterprise feature to restrict user access to the data source in Grafana.
- Create a separate Grafana organization, and in that organization, create a separate data source. Make sure the data source has some option/user/credentials setting that limits access to a subset of the data. Not all data sources have an option to limit access.

## Source 57: setup-grafana/configure-security/_index.md > Configure security > Proxy server

Section: Configure security > Proxy server

You can require all network requests made by Grafana to go through a proxy server.

Self-hosted reverse proxy options include but are not limited to:

- [Pomerium](https://www.pomerium.com/docs), which has a [guide for securing Grafana](https://www.pomerium.com/docs/guides/grafana)
- [NGINX](https://docs.nginx.com/nginx/) using their [guide on restricting access with HTTP basic authentication](https://docs.nginx.com/nginx/admin-guide/security-controls/configuring-http-basic-authentication/)
- [OAuth2 proxy](https://github.com/oauth2-proxy/oauth2-proxy)

## Source 58: setup-grafana/configure-security/_index.md > Configure security > Proxy server > Configure CORS

Section: Configure security > Proxy server > Configure CORS

If you want to enable CORS for your Grafana instance, run Grafana behind a reverse proxy and configure the CORS headers in the reverse proxy.

For more information, refer to [Run Grafana behind a reverse proxy](https://grafana.com/tutorials/run-grafana-behind-a-proxy/).

{{< admonition type="note" >}}
Grafana doesn't recommend using wildcard values (`*`) as header values and recommends using a URL instead.
{{< /admonition >}}

## Source 59: setup-grafana/configure-security/_index.md > Configure security > Request security

Section: Configure security > Request security

The request security configuration option allows users to limit requests from the Grafana server. It targets requests that are generated by users. For more information, refer to [Request security](configure-request-security/).

{{< admonition type="note" >}}
Request security is available in Grafana Enterprise v7.4 and later versions.
{{< /admonition >}}

## Source 60: setup_grafana_alertmanager_integration_test_images.go:25 > setup_grafana_alertmanager_integration_test_images.go:25

### code search hit (pattern: '(ip|IP|address|range|CIDR|subnet)')
File: tools/setup_grafana_alertmanager_integration_test_images.go:25
```
for _, cmd := range [][]string{
```
