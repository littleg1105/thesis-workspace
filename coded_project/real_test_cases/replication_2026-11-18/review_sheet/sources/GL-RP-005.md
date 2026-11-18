# Passages for story GL-RP-005

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: background_migrations_controller.rb:63 > background_migrations_controller.rb:63

### code search hit (pattern: 'model.*select|switch.*model')
File: app/controllers/admin/background_migrations_controller.rb:63
```
Gitlab::Database.database_base_models[@selected_database]
```

## Source 2: batched_background_migration_modification_checks_helper.rb:152 > batched_background_migration_modification_checks_helper.rb:152

### code search hit (pattern: 'audit.*event')
File: tooling/danger/batched_background_migration_modification_checks_helper.rb:152
```
#   [{:background_migration_class_name=>"lib/gitlab/background_migration/alter_webhook_deleted_audit_event.rb",
```

## Source 3: batched_background_migration_modification_checks_helper.rb:84 > batched_background_migration_modification_checks_helper.rb:84

### code search hit (pattern: 'audit.*event')
File: tooling/danger/batched_background_migration_modification_checks_helper.rb:84
```
# alter_webhook_deleted_audit_event.rb",
```

## Source 4: batched_jobs_controller.rb:27 > batched_jobs_controller.rb:27

### code search hit (pattern: 'model.*select|switch.*model')
File: app/controllers/admin/batched_jobs_controller.rb:27
```
Gitlab::Database.database_base_models[@selected_database]
```

## Source 5: project_audit_event.rb:5 > project_audit_event.rb:5

### code search hit (pattern: 'audit.*event')
File: app/models/audit_events/project_audit_event.rb:5
```
self.table_name = "project_audit_events"
```

## Source 6: security_hardening_nist_800_53.md > Compliance features

Section: Compliance features

GitLab offers several [compliance features](../administration/compliance/compliance_features.md) you can use to automate critical controls and workflows in GitLab. Before you make configurations aligned with NIST 800-53, you should enable these foundational features.

## Source 7: security_hardening_nist_800_53.md > Configuration by control family > Audit and Accountability (AU)

Section: Configuration by control family > Audit and Accountability (AU)

NIST 800-53 requires organizations to monitor for security relevant
events, analyze those events, generate alerts, and investigate alerts in
accordance with the criticality of the alerts. GitLab provides a wide
array of security events for monitoring that can be routed to a Security
Information and Event Management (SIEM) solution.

#### Event Types

GitLab outlines the [configurable audit event log types](../administration/compliance/audit_event_streaming.md),
which can be streamed and/or saved to a database. Administrators are
able to configure the events that they'd like captured for their GitLab
instance.

**Log System**

GitLab includes an advanced log system where everything can be logged.
GitLab offers [guidance on log system](../administration/logs/_index.md#importerlog)
log types, which include a wide range of outputs. Review the linked
guidance for further details.

Streaming Events

GitLab administrators can stream audit events to a SIEM or other storage
location using the [event streaming functionality](../user/compliance/audit_event_streaming.md).
Administrators can configure multiple destinations and set event
headers. GitLab [provides examples](../user/compliance/audit_event_schema.md)
for event streaming which outline headers, payloads for HTTP and HTTPS
events, and much more.

It is important for administrators to review the FedRAMP or NIST 800-53
AU-2 requirements and implement audit events that map to the required
audit event type. AU-2 identifies the following event buckets:

- Successful and unsuccessful account logon events

- Account management events

- Object access

- Policy change

- Privilege functions

- Process tracking

- System events

- For Web applications:

- All administrator activity

- Authentication checks

- Authorization checks

- Data deletions

- Data access

- Data changes

- Permission changes

Administrators should consider both the required event types and any
additional organizational requirements when enabling events in GitLab.

**Metrics**

Outside of security events, administrators may also want visibility into
the performance of their application to support uptime. GitLab provides
a [robust set of documentation around metrics](../administration/monitoring/_index.md)
that are supported in a GitLab instance.

**Storage**

## Source 8: security_hardening_nist_800_53.md > Configuration by control family > Audit and Accountability (AU)

Section: Configuration by control family > Audit and Accountability (AU)

administrators may also want visibility into the performance of their application to support uptime. GitLab provides a [robust set of documentation around metrics](../administration/monitoring/_index.md) that are supported in a GitLab instance. **Storage**

Customers are responsible for ensuring that logs are stored in a
long-term storage solution that meets compliance requirements. FedRAMP,
for example, requires logs to be stored for 1 year. Customer
organizations may also need to meet National Archives and Records
Administration requirements, depending on the impact of the collected
data. It is important to review the impact of records collected and
understand the applicable compliance requirements.

## Source 9: security_hardening_nist_800_53.md > Configuration by control family > Incident Response (IR)

Section: Configuration by control family > Incident Response (IR)

Once audit events have been configured, those events must be monitored.
GitLab provides a centralized management interface for compiling system
alerts from a SIEM or other security tooling, triaging alerts and
incidents, and informing stakeholders. The [incident management documentation](../operations/incident_management/_index.md)
outlines how GitLab can be used to run the aforementioned activities
in a security incident response organization.

**Incident Response Lifecycle**

GitLab can manage the entirety of the incident response lifecycle for an
organization. Review the following resources, which may help meet
incident response requirements:

- [Alerts](../operations/incident_management/alerts.md)

- [Incidents](../operations/incident_management/incidents.md)

- [On-call Schedules](../operations/incident_management/oncall_schedules.md)

- [Status page](../operations/incident_management/status_page.md)

## Source 10: security_hardening_nist_800_53.md > Configuration by control family > Planning (PL)

Section: Configuration by control family > Planning (PL)

The planning control family includes maintenance of policies, procedures
and other controlled documents. Consider leveraging GitLab to manage the
lifecycle of controlled documents. For example, controlled documents can
be stored in
[Markdown](../user/markdown.md)
as a version-controlled state. Any changes to documents must be made
through merge requests, which enforce an organization's approval rules.
Merge requests provide a clear history of changes made to a controlled
document, which you can use during an audit to demonstrate annual
reviews and approvals by appropriate personnel, such as document owners.

## Source 11: security_responding_to_security_incidents.md > Common security incident scenarios > CI/CD-related security incidents

Section: Common security incident scenarios > CI/CD-related security incidents

after determining the production impact of revocation. - Review [audit logs](../administration/compliance/audit_event_reports.md) available to you for any suspicious modifications to user and project settings. ##### Secrets exposed through misconfigured GitLab CI/CD

When secrets stored as CI variables are not [masked](../ci/variables/_index.md#mask-a-cicd-variable), they might be exposed in the job logs. For example, echoing environment variables or encountering a verbose error message. Depending on the project visibility, the job logs might be accessible within your company or over the Internet if your project is public. To mitigate this type of security incident, you should:

- Revoke exposed secrets by following the [exposed secrets guide](#credential-exposure-to-public-internet).
- Consider masking the variables. This will prevent them from being directly reflected within the job logs. However, masking is not full-proof. For example, a masked variable may still be written to an artifact file or sent to a remote system.
- Consider protecting the variables. This ensures they are available only in protected branches.
- Consider disabling public pipelines to prevent public access to job logs and artifacts.
- Review artifact retention and expiration policies.
- Follow the CI/CD [jobs token security guide](../ci/jobs/ci_job_token.md#gitlab-cicd-job-token-security) for more information around best practices.
- Review audit logs for the exposed secrets systems such as CloudTrail logs for AWS or CloudAudit Logs for GCP to determine if any suspicious changes were made at the time of exposure.
- Review audit logs available to you for any suspicious modifications to user and project settings.

## Source 12: security_responding_to_security_incidents.md > Common security incident scenarios > Credential exposure to public internet

Section: Common security incident scenarios > Credential exposure to public internet

activity associated with the exposed token. Depending on the scope and type of token, search for audit events related to: - Newly created users. - Tokens. - Malicious pipelines. - Changes to code. - Changes to project settings. #### Event types

- Review the available [audit events](../administration/compliance/audit_event_reports.md) for your group or namespace.
- Adversaries may attempt to create tokens, SSH keys, or user accounts to maintain persistence. Look for [audit events](../user/compliance/audit_event_types.md) related to these activities.
- Focus on CI-related [audit events](../user/compliance/audit_event_types.md#continuous-integration) to identify any modifications to CI/CD variables.
- Review [job logs](../administration/cicd/job_logs.md) for any pipelines ran by an adversary

## Source 13: security_responding_to_security_incidents.md > Common security incident scenarios > Detections

Section: Common security incident scenarios > Detections

GitLab SIRT maintains an active repository of detections in the [GitLab SIRT public project](https://gitlab.com/gitlab-security-oss/guard/-/tree/main/detections).

The detections in this repository are based on the audit events and in the general Sigma rule format. You can use sigma rule converter to get the rules in your desired format. Visit the repository for more information about Sigma format and tools related to it. Make sure you have GitLab audit logs ingested to your SIEM. You should follow the audit event streaming guide [for your self-managed instance](../administration/compliance/audit_event_streaming.md) or [GitLab.com top-level group](../user/compliance/audit_event_streaming.md) to stream audit events to your desired destination.

## Source 14: security_responding_to_security_incidents.md > Common security incident scenarios > Engaging GitLab for assistance with a security incident

Section: Common security incident scenarios > Engaging GitLab for assistance with a security incident

Before you ask GitLab for help, search the [GitLab documentation](https://docs.gitlab.com). You should engage support once you have performed the preliminary investigation on your end and have additional questions or need of assistance. Eligibility for assistance from GitLab Support is [determined by your license](https://about.gitlab.com/support/#gitlab-support-service-levels).

## Source 15: security_responding_to_security_incidents.md > Common security incident scenarios > Misconfigured project or group settings

Section: Common security incident scenarios > Misconfigured project or group settings

Security incidents can occur as a result of improperly configured project or group settings, potentially leading to unauthorized access to sensitive or proprietary data. These incidents may include but are not limited to:

- Changes in project visibility.
- Modifications to MR approval settings.
- Project deletions.
- Addition of suspicious webhooks to projects.
- Changes in protected branch settings.

#### Response

If you suspect unauthorized modifications to project settings, consider taking the following steps:

- Begin by reviewing the available [audit events](../administration/compliance/audit_event_reports.md) to identify the user responsible for the action.
- If the user account appears suspicious, follow the steps outlined in the [suspected compromised user account guide](responding_to_security_incidents.md#suspected-compromised-user-account).
- Consider reverting the settings to their original state by referring to the audit events and consulting the project owners and maintainers for guidance.

#### Event types

- Audit logs can be filtered based on the `target_type` field. Based on the security incident context, apply a filter to this field to narrow down the scope.
- Look for specific audit events of [compliance management](../user/compliance/audit_event_types.md#compliance-management) and [audit events of groups and projects](../user/compliance/audit_event_types.md#groups-and-projects).

## Source 16: security_responding_to_security_incidents.md > Common security incident scenarios > Suspected compromised instance

Section: Common security incident scenarios > Suspected compromised instance

GitLab Self-Managed customers and administrators are responsible for:

- The security of their underlying infrastructure.
- Keeping their GitLab installation up to date.

It is important to [regularly update GitLab](../policy/maintenance.md), update your operating system and its software, and harden your hosts in accordance with vendor guidance.

#### Response

If you suspect that your GitLab instance has been compromised, you should:

- Review the [audit events](../administration/compliance/audit_event_reports.md) available to you for suspicious account behavior.
- Review [all users](../administration/moderate_users.md) (including the Administrative root user), and follow the steps in the [suspected compromised user account guide](responding_to_security_incidents.md#suspected-compromised-user-account) if necessary.
- Review the Credentials Inventory, if available to you.
- Change any sensitive credentials, variables, tokens, and secrets. For example, those located in instance configuration, database, CI/CD pipelines, or elsewhere.
- Update to the latest version of GitLab and adopt a plan to update after every security patch release.
- In addition, the following suggestions are common steps taken in incident response plans when servers are compromised by malicious actors:
  1. Save any server state and logs to a write-once location, for later investigation.
  1. Look for unrecognized background processes.
  1. Check for open ports on the system. Our [default ports guide](../administration/package_information/defaults.md) can be used as a starting point.
  1. Rebuild the host from a known-good backup or from scratch, and apply all the latest security patches.
  1. Review network logs for uncommon traffic.
  1. Establish network monitoring and network-level controls.
  1. Restrict inbound and outbound network access to authorized users and servers only.
  1. Ensure all logs are routed to an independent write-only datastore.

#### Event types

Review [system access audit events](../user/compliance/audit_event_types.md#system-access) to determine any changes related to system settings, user permissions and user login events.

## Source 17: security_responding_to_security_incidents.md > Common security incident scenarios > Suspected compromised user account

Section: Common security incident scenarios > Suspected compromised user account

#### Response

If you suspect that a user account or bot account has been compromised, you should:

- [Block the user](../administration/moderate_users.md#block-a-user) to mitigate any current risk.
- Reset any credentials the user might have had access to. For example, users with the Maintainer or Owner role can view protected [CI/CD variables](../ci/variables/_index.md) and [runner registration tokens](tokens/_index.md#runner-registration-tokens-legacy).
- [Reset user passwords](reset_user_password.md).
- Get the user to [enable two factor authentication](../user/profile/account/two_factor_authentication.md) (2FA), and consider [enforcing 2FA for an instance or group](two_factor_authentication.md).
- After completing an investigation and mitigating impacts, unblock the user.

#### Event types

Review the [audit events](../administration/compliance/audit_event_reports.md) available to you to identify any suspicious account behavior. For example:

- Suspicious sign-in events.
- Creation or deletion of personal, project, and group access tokens.
- Creation or deletion of SSH or GPG keys.
- Creation, modification, or deletion of two-factor authentication.
- Changes to repositories.
- Changes to group or project configurations.
- Addition or modification of runners.
- Addition or modification of webhooks or Git hooks.
- Addition or modification of authorized OAuth applications.
- Changes to connected SAML identity providers.
- Changes to email addresses or notifications.

## Source 18: security_responding_to_security_incidents.md > General

When a security incident occurs, you should primarily follow the processes defined by your organization. The GitLab Security Operations team created this guide:

- For administrators and maintainers of GitLab Self-Managed instances and groups on GitLab.com.
- To provide additional information and best practices on how to respond to various security incidents related to GitLab services.
- As a supplement to the processes defined by your organization to handle security incidents. It is **not a replacement**.

Using this guide, you should feel confident in handling security incidents related to GitLab. Where necessary, the guide links to other parts of GitLab documentation.

> [!warning]
> Use the suggestions/recommendations mentioned in this guide at your own risk.
