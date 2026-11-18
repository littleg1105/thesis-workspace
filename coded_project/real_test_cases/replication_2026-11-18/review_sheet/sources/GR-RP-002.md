# Passages for story GR-RP-002

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: _index.md > Configure the Prometheus data source > Azure authentication settings

Section: Configure the Prometheus data source > Azure authentication settings

The Prometheus data source works with Azure authentication. To configure Azure authentication refer to [Configure Azure Active Directory (AD) authentication](ref:azure-active-directory).

In Grafana Enterprise, you need to update the .ini configuration file. Refer to [Configuration file location](ref:configure-grafana-configuration-file-location) to locate your .ini file.

Add the following setting in the **[auth]** section of the .ini configuration file:

```bash
[auth]
azure_auth_enabled = true
```

{{< admonition type="note" >}}
If you are using Azure authentication, don't enable `Forward OAuth identity`. Both methods use the same HTTP authorization headers, and the OAuth token will override your Azure credentials.
{{< /admonition >}}

## Source 2: cloud-alertmanager-notifier-types.ts:37 > cloud-alertmanager-notifier-types.ts:37

### code search hit (pattern: 'oauth2')
File: public/app/features/alerting/unified/utils/cloud-alertmanager-notifier-types.ts:37
```
const oauth2ConfigOption: NotificationChannelOption = option('oauth2', 'OAuth2', 'Configures the OAuth2 settings.', {
```

## Source 3: cloudMonitoringInstanceSettings.ts:23 > cloudMonitoringInstanceSettings.ts:23

### code search hit (pattern: 'oauth2')
File: public/app/plugins/datasource/cloud-monitoring/mocks/cloudMonitoringInstanceSettings.ts:23
```
tokenUri: 'https://oauth2.googleapis.com/token',
```

## Source 4: contact_points.go:354 > contact_points.go:354

### code search hit (pattern: 'OAuth2Config')
File: pkg/services/ngalert/api/tooling/definitions/contact_points.go:354
```
OAuth2Config *OAuth2Config `json:"oauth2,omitempty" yaml:"oauth2,omitempty" hcl:"oauth2,block"`
```

## Source 5: contact_points.go:368 > contact_points.go:368

### code search hit (pattern: 'OAuth2Config')
File: pkg/services/ngalert/api/tooling/definitions/contact_points.go:368
```
type OAuth2Config struct {
```

## Source 6: index.md > available in the database. > Alerting > Supported settings

Section: available in the database. > Alerting > Supported settings

The following sections detail the supported settings and secure settings for each alert notification type.
In the provisioning YAML use `settings` for settings and `secure_settings` for secure settings.
Grafana encrypts secure settings in the database.

#### Alert notification `pushover`

| Name         | Secure setting |
| ------------ | -------------- |
| `apiToken`   | yes            |
| `userKey`    | yes            |
| `device`     |                |
| `priority`   |                |
| `okPriority` |                |
| `retry`      |                |
| `expire`     |                |
| `sound`      |                |
| `okSound`    |                |

#### Alert notification `discord`

| Name                   | Secure setting |
| ---------------------- | -------------- |
| `url`                  | yes            |
| `avatar_url`           |                |
| `content`              |                |
| `use_discord_username` |                |

#### Alert notification `slack`

| Name             | Secure setting |
| ---------------- | -------------- |
| `url`            | yes            |
| `recipient`      |                |
| `username`       |                |
| `icon_emoji`     |                |
| `icon_url`       |                |
| `uploadImage`    |                |
| `mentionUsers`   |                |
| `mentionGroups`  |                |
| `mentionChannel` |                |
| `token`          | yes            |
| `color`          |                |

#### Alert notification `victorops`

| Name          |
| ------------- |
| `url`         |
| `autoResolve` |

#### Alert notification `kafka`

| Name             |
| ---------------- |
| `kafkaRestProxy` |
| `kafkaTopic`     |

#### Alert notification `LINE`

| Name    | Secure setting |
| ------- | -------------- |
| `token` | yes            |

#### Alert notification `MQTT`

| Name            | Secure setting |
| --------------- | -------------- |
| `brokerUrl`     |                |
| `clientId`      |                |
| `topic`         |                |
| `messageFormat` |                |
| `username`      |                |
| `password`      | yes            |
| `retain`        |                |
| `qos`           |                |
| `tlsConfig`     |                |

## Source 7: mockGrafanaNotifiers.ts:2006 > mockGrafanaNotifiers.ts:2006

### code search hit (pattern: 'oauth2')
File: public/app/features/alerting/unified/mockGrafanaNotifiers.ts:2006
```
propertyName: 'oauth2',
```

## Source 8: secret-scan.md > Configure Grafana secret scanning and notifications

Section: Configure Grafana secret scanning and notifications

With Grafana, you can use the GitHub Secret Scanning service to determine if your [service account tokens](../../../administration/service-accounts/) have been leaked on GitHub.

When GitHub Secret Scanning detects a Grafana secret, its hash is stored in Grafana Labs' secret scanning service.

Grafana instances, whether on-premises or on the cloud, can use this service to verify if a token generated by the instance has been made public. This verification is done by comparing the token's hash with the exposed token's hash.

If the service detects a leaked token, it immediately revokes it, making it useless, and logs the event.

{{< admonition type="note" >}}
If the `revoke` option is disabled, the service only sends a notification to the configured webhook URL and logs the event. The token is not automatically revoked.
{{< /admonition >}}

You can also configure the service to send an outgoing webhook notification to a webhook URL.

The notification includes a JSON payload that contains the following data:

```json
{
  "alert_uid": "c9ce50a1-d66b-45e4-9b5d-175766cfc026",
  "link_to_upstream_details": <URL to token leak>,
  "message": "Token of type grafana_service_account_token with name
sa-the-toucans has been publicly exposed in <URL to token leak>.
Grafana has revoked this token",
  "state": "alerting",
  "title": "SecretScan Alert: Grafana Token leaked"
}
```

{{< admonition type="note" >}}
Secret scanning is disabled by default. Outgoing connections are made once you enable it.
{{< /admonition >}}

## Source 9: secret-scan.md > Whether to revoke the token if a leak is detected or just send a notification > Configure outgoing webhook notifications

Section: Whether to revoke the token if a leak is detected or just send a notification > Configure outgoing webhook notifications

1. Create an oncall integration of the type **Webhook** and set up alerts.
   To learn how to create a Grafana OnCall integration, refer to [Inbound Webhook integrations for Grafana OnCall](/docs/oncall/latest/integrations/webhook/).

1. Copy the webhook URL of the new integration.

1. Open the Grafana configuration file.

1. In the `[secretscan]` section, update the following parameters,
   replacing the URL with the webhook URL you copied in step 2.

```ini
[secretscan]

## Source 10: setup-grafana/configure-access/configure-authentication/generic-oauth/index.md > Configure Generic OAuth authentication > Configure generic OAuth authentication client using the Grafana configuration file > Steps

Section: Configure Generic OAuth authentication > Configure generic OAuth authentication client using the Grafana configuration file > Steps

1. Optional: [Configure team synchronization](https://grafana.com/docs/grafana/<GRAFANA_VERSION>/setup-grafana/configure-access/configure-team-sync/). 1. Restart Grafana.

You should now see a Generic OAuth login button on the login page and be able to log in or sign up with your OAuth2 provider.

## Source 11: setup-grafana/configure-access/configure-authentication/generic-oauth/index.md > Configure Generic OAuth authentication > Configure generic OAuth authentication client using the Grafana configuration file > Steps

Section: Configure Generic OAuth authentication > Configure generic OAuth authentication client using the Grafana configuration file > Steps

To integrate your OAuth2 provider with Grafana using our Generic OAuth authentication, follow these steps:

1. Create an OAuth2 application in your chosen OAuth2 provider.
1. Set the callback URL for your OAuth2 app to `http://<my_grafana_server_name_or_ip>:<grafana_server_port>/login/generic_oauth`.

Ensure that the callback URL is the complete HTTP address that you use to access Grafana via your browser, but with the appended path of `/login/generic_oauth`.

For the callback URL to be correct, it might be necessary to set the `root_url` option in the `[server]`section of the Grafana configuration file. For example, if you are serving Grafana behind a proxy.

1. Refer to the following table to update field values located in the `[auth.generic_oauth]` section of the Grafana configuration file:

| Field                        | Description                                                                                                                                                                                       |
   | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
   | `client_id`, `client_secret` | These values must match the client ID and client secret from your OAuth2 app.                                                                                                                     |
   | `auth_url`                   | The authorization endpoint of your OAuth2 provider.                                                                                                                                               |
   | `api_url`                    | The user information endpoint of your OAuth2 provider. Information returned by this endpoint must be compatible with [OpenID UserInfo](https://connect2id.com/products/server/docs/api/userinfo). |
   | `enabled`                    | Enables Generic OAuth authentication. Set this value to `true`.                                                                                                                                   |

Review the list of other Generic OAuth [configuration options](#configuration-options) and complete them, as necessary.

1. Optional: [Configure a refresh token](#configure-a-refresh-token):

a. Extend the `scopes` field of `[auth.generic_oauth]` section in Grafana configuration file with refresh token scope used by your OAuth2 provider.

b. Set `use_refresh_token` to `true` in `[auth.generic_oauth]` section in Grafana configuration file.

c. Enable the refresh token on the provider if required.

1. [Configure role mapping](#configure-role-mapping).
1. Optional: [Configure team synchronization](https://grafana.com/docs/grafana/<GRAFANA_VERSION>/setup-grafana/configure-access/configure-team-sync/).
1. Restart Grafana.

## Source 12: setup-grafana/configure-access/configure-authentication/generic-oauth/index.md > email_attribute_path = user.email

Section: email_attribute_path = user.email

```

## Source 13: setup-grafana/configure-access/configure-authentication/generic-oauth/index.md > email_attribute_path = user.email > Configure email address

Section: email_attribute_path = user.email > Configure email address

Grafana can resolve the user's email address from the OAuth2 ID token, the user information retrieved from the OAuth2 UserInfo endpoint, the OAuth2 access token, or the OAuth2 `/emails` endpoint.
Grafana looks at these sources in the order listed until an email address is found.
If no email is found, then the email address of the user is set to an empty string.

Refer to the following table for information on what to configure based on how the Oauth2 provider returns a user's email address:

| Source of email address                                                                                                                                                 | Required configuration                                                                                             |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| `email` field of the OAuth2 ID token.                                                                                                                                   | N/A                                                                                                                |
| `attributes` map of the OAuth2 ID token.                                                                                                                                | Set `email_attribute_name` configuration option. By default, Grafana searches for email under `email:primary` key. |
| `upn` field of the OAuth2 ID token.                                                                                                                                     | N/A                                                                                                                |
| `email` field of the user information from the UserInfo endpoint.                                                                                                       | N/A                                                                                                                |
| Another field of the user information from the UserInfo endpoint.                                                                                                       | Set `email_attribute_path` configuration option.                                                                   |
| `email` field of the OAuth2 access token.                                                                                                                               | N/A                                                                                                                |
| `attributes` map of the OAuth2 access token.                                                                                                                            | Set `email_attribute_name` configuration option. By default, Grafana searches for email under `email:primary` key. |
| `upn` field of the OAuth2 access token.                                                                                                                                 | N/A                                                                                                                |
| Another field of the OAuth2 access token.                                                                                                                               | Set `email_attribute_path` configuration option.                                                                   |
| Email address marked as primary from the `/emails` endpoint of <br /> the OAuth2 provider (obtained by appending `/emails` to the URL <br /> configured with `api_url`) | N/A                                                                                                                |

## Source 14: setup_grafana_alertmanager_integration_test_images.go:29 > setup_grafana_alertmanager_integration_test_images.go:29

### code search hit (pattern: 'webhook')
File: tools/setup_grafana_alertmanager_integration_test_images.go:29
```
{"build", "-t", "webhook-receiver", "devenv/docker/blocks/stateful_webhook"},
```

## Source 15: whats-new-in-v11-1.md > What’s new in Grafana v11.1 > Alerting > Add OAuth2 to HTTP settings for vanilla Alertmanager / Mimir

Section: What’s new in Grafana v11.1 > Alerting > Add OAuth2 to HTTP settings for vanilla Alertmanager / Mimir

<!-- Gilles -->

_Generally available in all editions of Grafana_

Configure OAuth2 authentication for any Alertmanager or Mimir receiver (called Contact Points in Grafana) through the user interface. Learn more about alerting contact points in [supported contact point integrations](https://grafana.com/docs/grafana-cloud/alerting-and-irm/alerting/configure-notifications/manage-contact-points/#list-of-supported-integrations) and find the reference for Oauth2 fields in the [Prometheus Alertmanager docs for Oauth2](https://prometheus.io/docs/alerting/latest/configuration/#oauth2).

Note that OAuth2 is not yet implemented for the Grafana built-in Alertmanager.

## Source 16: whatsnew/whats-new-in-v11-1.md > General

<!-- vale GoogleWe = NO -->
<!-- vale We = NO -->

## Source 17: whatsnew/whats-new-in-v11-1.md > What’s new in Grafana v11.1

Section: What’s new in Grafana v11.1

Welcome to Grafana 11.1! This release contains some minor improvements following on the big announcements in Grafana 11.0. We've adding cell text wrapping to table visualizations, a much-requested feature. We've also redesigned the Alerting settings page and made it possible to manage access to Silences using role-based access control (RBAC). A number of accessibility improvements are included in this release, making Grafana easier to use for everyone. And lastly, the XY chart is now generally available.

{{< youtube id="gjQX9-7Hsfs" >}}

For even more detail about all the changes in this release, refer to the [changelog](https://github.com/grafana/grafana/blob/main/CHANGELOG.md). For the specific steps we recommend when you upgrade to v11.1, check out our [Upgrade Guide](https://grafana.com/docs/grafana/<GRAFANA_VERSION>/upgrade-guide/upgrade-v11.1/).

## Source 18: whatsnew/whats-new-in-v11-1.md > What’s new in Grafana v11.1 > Alerting > Add OAuth2 to HTTP settings for vanilla Alertmanager / Mimir

Section: What’s new in Grafana v11.1 > Alerting > Add OAuth2 to HTTP settings for vanilla Alertmanager / Mimir

<!-- Gilles -->

_Generally available in all editions of Grafana_

Configure OAuth2 authentication for any Alertmanager or Mimir receiver (called Contact Points in Grafana) through the user interface. Learn more about alerting contact points in [supported contact point integrations](https://grafana.com/docs/grafana-cloud/alerting-and-irm/alerting/configure-notifications/manage-contact-points/#list-of-supported-integrations) and find the reference for Oauth2 fields in the [Prometheus Alertmanager docs for Oauth2](https://prometheus.io/docs/alerting/latest/configuration/#oauth2).

Note that OAuth2 is not yet implemented for the Grafana built-in Alertmanager.

## Source 19: whatsnew/whats-new-in-v11-1.md > What’s new in Grafana v11.1 > Alerting > Alerting template selector

Section: What’s new in Grafana v11.1 > Alerting > Alerting template selector

<!-- Sonia Aguilar -->

_Generally available in all editions of Grafana_

Enables you to easily choose which templates you want to use in your alert notification messages by adding a template selector in the Contact Points form.

Select from existing templates or enter a custom one for your specific needs. You can switch between the two tabs to access the list of available templates and copy them across to the customized version.

Learn more in the [documentation](https://grafana.com/docs/grafana/<GRAFANA_VERSION>/alerting/configure-notifications/manage-contact-points/).

## Source 20: whatsnew/whats-new-in-v11-1.md > What’s new in Grafana v11.1 > Alerting > Improved paused alert visibility

Section: What’s new in Grafana v11.1 > Alerting > Improved paused alert visibility

<!-- Tom Ratcliffe -->

_Generally available in all editions of Grafana_

Pause and resume alert rule evaluation directly from the Alert rules list and details view. This helps Improve visibility of when alert rules have been paused by displaying “Paused” as the alert rule state.

Learn more in the [alert rules documentation](https://grafana.com/docs/grafana/<GRAFANA_VERSION>/alerting/manage-notifications/view-alert-rules/).

## Source 21: whatsnew/whats-new-in-v11-1.md > What’s new in Grafana v11.1 > Alerting > Re-designed settings page for Alerting

Section: What’s new in Grafana v11.1 > Alerting > Re-designed settings page for Alerting

<!-- Gilles -->

_Generally available in all editions of Grafana_

The new settings page provides you with a holistic view of where Grafana-managed alert instances are forwarded.

- Manage which Alertmanagers receive alert instances from Grafana-managed rules without navigating and editing data sources.
- Manage version snapshots for the built-in Alertmanager, which allows administrators to roll back unintentional changes or mistakes in the Alertmanager configuration.
- There is also a visual diff that compares the historical snapshot with the latest configuration to see which changes were made.

{{< figure src="/media/docs/alerting/alert-settings.png" alt="Alert settings page" >}}

Learn more in the [Alertmanager configuration documentation](https://grafana.com/docs/grafana/<GRAFANA_VERSION>/alerting/set-up/configure-alertmanager/).

## Source 22: whatsnew/whats-new-in-v11-1.md > What’s new in Grafana v11.1 > Alerting > Removes requirement of datasources:query permission for reading rules

Section: What’s new in Grafana v11.1 > Alerting > Removes requirement of datasources:query permission for reading rules

<!-- William Wernert -->

_Generally available in Grafana Enterprise and Cloud_

Fetching a rule group no longer requires the **datasources:query** permission for every data source used by the rules within that group. Now, the only requirements are **alert.rules:read** and **folders:read** for the folder the group is contained in.

Note: **datasources:query** is still required to preview an alert rule, regardless of alert rules and folders permissions.

Learn more in the [RBAC configuration documentation](https://grafana.com/docs/grafana-cloud/alerting-and-irm/alerting/set-up/configure-rbac/).

## Source 23: whatsnew/whats-new-in-v11-1.md > What’s new in Grafana v11.1 > Alerting > Rule-specific silences with permissions

Section: What’s new in Grafana v11.1 > Alerting > Rule-specific silences with permissions

<!-- Tom Ratcliffe -->

_Generally available in all editions of Grafana_

More easily create silences directly from the Alert rule list view or detail page.

These rule-specific silences are guaranteed to only apply to a single rule and permissions to read, create, update or delete are tied to a user’s permissions for that rule.

## Source 24: whatsnew/whats-new-in-v11-1.md > What’s new in Grafana v11.1 > Alerting > Support for AWS SNS integration in Grafana-managed alerts

Section: What’s new in Grafana v11.1 > Alerting > Support for AWS SNS integration in Grafana-managed alerts

<!-- Yuri Tseretyan -->

_Generally available in all editions of Grafana_

Send alerts notifications to AWS simple notifications service.

## Source 25: whatsnew/whats-new-in-v11-1.md > What’s new in Grafana v11.1 > Dashboards and visualizations > Visualization ease of use improvements

Section: What’s new in Grafana v11.1 > Dashboards and visualizations > Visualization ease of use improvements

<!-- Drew Slobodnjak, Kyle Cunningham -->

We’ve made a number of small improvements to the data visualization experience in Grafana.

#### Table cell text wrapping

_Available in public preview in all editions of Grafana_

A longstanding feature request for the table visualization is to allow wrapping of text within cells. In Grafana 11.1 we've added this capability! By default, the column with the longest text is selected for wrapping. You can also configure wrapping manually using field overrides.

Learn more about the table panel in our [table panel documentation](https://grafana.com/docs/grafana/<GRAFANA_VERSION>/panels-visualizations/visualizations/table/).

{{< youtube id="wBLxYp2BLAU" >}}

{{< admonition type="note" >}}
Text wrapping is in [public preview](https://grafana.com/docs/release-life-cycle/#public-preview), however, it’s available to use by default. We’d love hear from you about how this new feature is working. To provide feedback, you can open an issue in the [Grafana GitHub repository](https://github.com/grafana/grafana).
{{< /admonition >}}

#### Stat visualization percent change color mode options

_Generally available in all editions of Grafana_

Sometimes less is more! The **Standard** behavior for percent change in the [stat visualization](https://grafana.com/docs/grafana/<GRAFANA_VERSION>/panels-visualizations/visualizations/stat/#show-percent-change) is to color positive percent changes green and negative percent changes red. Depending on your use case however, you may want to customize how percent change color is set. We've added the options to have percent change color mode **Inverted** (with positive red and negative green) or match the **Same as value**.

{{< youtube id="LrkR6_hcqPc" >}}

## Source 26: whatsnew/whats-new-in-v11-1.md > What’s new in Grafana v11.1 > Dashboards and visualizations > XY chart is GA

Section: What’s new in Grafana v11.1 > Dashboards and visualizations > XY chart is GA

<!-- Leon Sorokin -->

_Generally available in all editions of Grafana_

We’re promoting XY chart out of public preview and into general availability.

XY charts provide a way to visualize arbitrary x and y values in a graph so that you can easily show the relationship between two variables. XY charts are typically used to create scatter plots. You can also use them to create bubble charts where field values determine the size of each bubble:

![An xy chart showing height weight distribution](/media/docs/grafana/panels-visualizations/screenshot-xy-charts-v11.0.png)

Over the past several months we’ve introduced multiple enhancements to the visualizations like auto mode, which now handles most scenarios that previously required manual configuration. Additionally, we've added better control over point styling and further improved performance. We’re excited to include XY chart as a first class citizen in the core Grafana visualization library. To learn more about the panel, refer to [the documentation](https://grafana.com/docs/grafana/<GRAFANA_VERSION>/panels-visualizations/visualizations/xy-chart/).

To use the new XY chart visualization, you must first enable the `autoMigrateXYChartPanel` [feature toggle](https://grafana.com/docs/grafana/<GRAFANA_VERSION>/setup-grafana/configure-grafana/feature-toggles/).

{{< youtube id="3d3Lx-Jz_kM" >}}

## Source 27: whatsnew/whats-new-in-v11-1.md > What’s new in Grafana v11.1 > Recent accessibility improvements

Section: What’s new in Grafana v11.1 > Recent accessibility improvements

<!-- #grafana-frontend-platform,Tobias Skarhed -->

_Generally available in all editions of Grafana_

## Source 28: whatsnew/whats-new-in-v11-1.md > What’s new in Grafana v11.1 > Recent accessibility improvements > GeoMap keyboard support

Section: What’s new in Grafana v11.1 > Recent accessibility improvements > GeoMap keyboard support

The GeoMap panel can now be used with a keyboard! Focus the map area, move around with the arrows keys and zoom in and out using + and -.
