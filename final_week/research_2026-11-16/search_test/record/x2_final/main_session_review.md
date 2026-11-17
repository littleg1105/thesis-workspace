# Review by the main session (run x2_mattermost_search, round j1), made with the versions hidden

Read: the 12 requirements with two different Sonnet labels, and the 8 requirements with two U labels. Each statement was checked in the documentation folder and, where needed, in the repository.

Disputed (final label; it is equal to the label that two of the three judges gave, in each of the 12 cases):
- MM-US-001-q04 G: "the documentation emphasizes secure access" names no part of the product.
- MM-US-002-q16 U: "unless cross-team search is enabled" gives the setting an effect that the documentation does not give (configure_site_configuration_settings.md:2895-2913: a search covers only channels of which the user is a member).
- MM-US-003-q26 S: the mobile session length, default 720 hours, from the last entry of the credential (configure_environment_configuration_settings.md:4420-4428). "Resets only when..." is a target.
- MM-US-004-q35 G: 'view' and 'export' are targets of the requirement, not names of the product.
- MM-US-005-q01 U and MM-US-005-q35 U (same statement): the documentation says that .7z files are blocked for the search inside archives (configure_environment_configuration_settings.md:2412), not for uploads. A different case.
- MM-US-005-q06 S, MM-US-005-q11 S, MM-US-005-q12 S, MM-US-005-q33 S: a documentation line says the same thing (deployment_encryption_options.md:33; configure_site_configuration_settings.md:2093; security_guide_zero_trust.md:48 and :45).
- MM-US-006-q05 U and MM-US-006-q27 U (same statement): the documentation line (onboard_ad_ldap_groups_synchronization.md:85) is in the page about group synchronisation, and the code of team creation says that a set list replaces Off-Topic (channels/app/channel.go:31-56).
- MM-US-006-q25 S: 'Create Teams' is the label of the permission in the product (webapp/channels/src/i18n/en.json:1967).

Two U labels (final label):
- MM-US-001-q13 U: no mapping of OIDC claims to roles in the documentation; onboard_sso_openidconnect.md:33 says that LDAP groups do not work with OpenID.
- MM-US-005-q24 U: "no encryption within the database" is said for messages (deployment_encryption_options.md:29), and the requirement says it for files.
- MM-US-006-q16 U: the permission name 'Add Channel Members' is in no documentation file and in no label file of the product.
- MM-US-007-q18 U (doubt): the documentation holds both statements (configure_user_management_configuration_settings.md:115 "enabled by default"; configure_integrations_configuration_settings.md:194 "false"), and the code default is true (public/model/config.go:866). Evidence in conflict: rule 10 gives U.
- MM-US-007-q30 G (changed from U): see main_session_decisions.json.
- MM-US-008-q03 U: "Remove the 'invite_user' permission from the guest role": the guest roles do not hold it (role.go).
- MM-US-008-q28 U: 'InviteGuest' is not the name (invite_guest, PermissionInviteGuest).
