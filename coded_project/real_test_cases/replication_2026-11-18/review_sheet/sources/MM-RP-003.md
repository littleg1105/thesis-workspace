# Passages for story MM-RP-003

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: client4.ts:857 > client4.ts:857

### code search hit (pattern: 'deactivat')
File: webapp/platform/client/src/client4.ts:857
```
return this.doFetch<{auth_service: 'magic_link' | ''; is_deactivated: boolean }>(
```

## Source 2: comply_embedded_json_audit_log_schema.md > Audit Log JSON Schema > Audit event types > Remote Clusters Events

Section: Audit Log JSON Schema > Audit event types > Remote Clusters Events

| **Event Name** | **Description** |
|----|----|
| `createRemoteCluster` | Creating remote cluster connections |
| `deleteRemoteCluster` | Deleting remote cluster connections |
| `generateRemoteClusterInvite` | Generating invites for remote clusters |
| `inviteRemoteClusterToChannel` | Inviting remote clusters to channels |
| `patchRemoteCluster` | Updating remote cluster properties |
| `remoteClusterAcceptInvite` | Accepting remote cluster invites |
| `remoteClusterAcceptMessage` | Accepting messages from remote clusters |
| `remoteUploadProfileImage` | Uploading profile images from remote clusters |
| `uninviteRemoteClusterToChannel` | Removing remote cluster invites from channels |
| `uploadRemoteData` | Uploading data from remote clusters |

## Source 3: comply_embedded_json_audit_log_schema.md > Audit Log JSON Schema > Audit event types > Team Management Events

Section: Audit Log JSON Schema > Audit event types > Team Management Events

| **Event Name**                | **Description**                        |
|-------------------------------|----------------------------------------|
| `addTeamMember`               | Adding members to teams                |
| `addTeamMembers`              | Adding multiple members to teams       |
| `addUserToTeamFromInvite`     | Adding users to teams from invitations |
| `createTeam`                  | Creating new teams                     |
| `deleteTeam`                  | Deleting teams                         |
| `importTeam`                  | Importing team data                    |
| `invalidateAllEmailInvites`   | Invalidating all email invitations     |
| `inviteGuestsToChannels`      | Inviting guests to channels            |
| `inviteUsersToTeam`           | Inviting users to teams                |
| `patchTeam`                   | Updating team properties               |
| `regenerateTeamInviteId`      | Regenerating team invitation IDs       |
| `removeTeamIcon`              | Removing team icons                    |
| `removeTeamMember`            | Removing members from teams            |
| `restoreTeam`                 | Restoring deleted teams                |
| `setTeamIcon`                 | Setting team icons                     |
| `updateTeam`                  | Updating team information              |
| `updateTeamMemberRoles`       | Updating team member roles             |
| `updateTeamMemberSchemeRoles` | Updating team member scheme roles      |
| `updateTeamPrivacy`           | Updating team privacy settings         |
| `updateTeamScheme`            | Updating team permission schemes       |

## Source 4: comply_embedded_json_audit_log_schema.md > Audit Log JSON Schema > Audit event types > User Management Events

Section: Audit Log JSON Schema > Audit event types > User Management Events

| **Event Name** | **Description** |
|----|----|
| `attachDeviceId` | Attaching device IDs to user sessions |
| `createUser` | Creating new user accounts |
| `createUserAccessToken` | Creating user access tokens |
| `deleteUser` | Deleting user accounts |
| `demoteUserToGuest` | Demoting users to guest status |
| `disableUserAccessToken` | Disabling user access tokens |
| `enableUserAccessToken` | Enabling user access tokens |
| `followThreadByUser` | Following message threads by user |
| `getUserAudits` | Retrieving user audit logs |
| `login` | User login events |
| `logout` | User logout events |
| `migrateAuthToLdap` | Migrating user authentication to LDAP |
| `migrateAuthToSaml` | Migrating user authentication to SAML |
| `patchUser` | Updating user properties |
| `promoteGuestToUser` | Promoting guest users to regular users |
| `resetPassword` | Resetting user passwords |
| `resetPasswordFailedAttempts` | Resetting password failed attempt counters |
| `revokeUserAccessToken` | Revoking user access tokens |
| `sendPasswordReset` | Sending password reset emails |
| `sendVerificationEmail` | Sending email verification messages |
| `setDefaultProfileImage` | Setting default profile images |
| `setProfileImage` | Setting custom profile images |
| `setUnreadThreadByPostId` | Setting unread thread status by post ID |
| `switchAccountType` | Switching account types |
| `unfollowThreadByUser` | Unfollowing message threads by user |
| `updatePassword` | Updating user passwords |
| `updateReadStateAllThreadsByUser` | Updating read state for all threads by user |
| `updateReadStateThreadByUser` | Updating read state for specific threads by user |
| `updateUser` | Updating user account information |
| `updateUserActive` | Updating user active/inactive status |
| `updateUserAuth` | Updating user authentication settings |
| `updateUserMfa` | Updating user multi-factor authentication |
| `updateUserRoles` | Updating user roles and permissions |
| `verifyUserEmail` | Verifying user email addresses |
| `verifyUserEmailWithoutToken` | Verifying user email without token |

## Source 5: configure_integrations_configuration_settings.md > Integrations configuration settings > Bot accounts > Disable bot accounts when owner is deactivated

Section: Integrations configuration settings > Bot accounts > Disable bot accounts when owner is deactivated

**True**: When a user is deactivated, disables all bot accounts managed by the user. To re-enable bot accounts, go to **Integrations \> Bot Accounts**.

**False**: When a user is deactivated, all bot accounts managed by the user remain active.

|  |
|----|
| This feature's `config.json` setting is `"DisableBotsWhenOwnerIsDeactivated": false` with options `true` and `false`. |

------------------------------------------------------------------------

## Source 6: configure_user_management_configuration_settings.md > User management configuration settings > Teams > Manage team membership

Section: User management configuration settings > Teams > Manage team membership

access all available teams. 2. Select the team from the list to view its configuration page. 3. In the **Team Management** section, enable the **Anyone can join this team** option. 4. Select **Save**.

![Enable Anyone can join this team option for a team using the System Console.](../../images/anyone-can-join-a-team.png)

#### Only specific email domains can join this team

Users can only join the team if their email matches one of the specified domains.

1.  Go to **System Console \> User Management \> Teams** to access all available teams.
2.  Select the team from the list to view its configuration page.
3.  In the **Team Management** section, enable the **Only specific email domains can join this team** option and add the specific domains.
4.  Select **Save**.

![Enable Only specific email domains can join this team option for a team using the System Console.](../../images/specific-email-domains-can-join-a-team.png)

## Source 7: configure_user_management_configuration_settings.md > User management configuration settings > Users

Section: User management configuration settings > Users

Mattermost system admins can provision and manage user accounts, team membership, roles and permissions, and update user email addresses, usernames, and authentication data.

## Source 8: configure_user_management_configuration_settings.md > User management configuration settings > Users > Deactivate users

Section: User management configuration settings > Users > Deactivate users

Re-activate a deactivated user by selecting **Activate**. #### What happens to deactivated user integrations? If you deactivate a Mattermost user who has integrations tied to their user account, consider the following consequences and recommendations based on the integration type:

- **Slash commands** will continue to work after user deactivation. Consider deleting the existing slash command and creating a new slash command associated with a different user account to decouple sensitive token data from the deactivated user account. Alternatively, consider regenerating the token of the existing slash command. Check that the deactivated user doesn't have access to the slash command **Request URL** which is the callback URL to receive the HTTP POST or GET event request when the slash command is run.
- **Outgoing webhooks** will continue to work after user deactivation. Consider regenerating the webhook token and check that the deactivated user no longer has access to the callback URLs, as having access would result in the deactivating user receiving the outgoing webhooks.
- **Incoming webhooks** will continue to work after user deactivation. Because the [URL produced](https://developers.mattermost.com/integrate/webhooks/incoming/#create-an-incoming-webhook) includes `xxx-generatedkey-xxx`, anyone who has the URL can post messages to the Mattermost instance. We recommend removing the incoming webhook and creating a new one associated with a different user account.
- **Bot accounts** won't continue to work after user deactivation when the `disable bot accounts when owner is deactivated <administration-guide/configure/integrations-configuration-settings:disable bot accounts when owner is deactivated>` is enabled. This configuration setting is enabled by default.
- **OAuth apps** won't continue to work after user deactivation, and associated tokens are deleted. Manual action is needed to keep these integrations running.

## Source 9: configure_user_management_configuration_settings.md > User management configuration settings > Users > Deactivate users

Section: User management configuration settings > Users > Deactivate users

To delete a user from your Mattermost deployment, you can deactivate the user's account. Deactivated users have an deactivated status, are logged out of Mattermost as soon as they are deactivated, and deactivated users can no longer log back in. You can manage the user's role, password, and email address while a user's account is deactivated.

> [!NOTE]
> - From Mattermost v10.10, when a user account is deactivated, the account's `availability <end-user-guide/preferences/set-your-status-availability:set your availability>` is automatically set to offline.
> - LDAP-managed users must be deactivated through LDAP, and can't be deactivated using the System Console or the API.

1.  Go to **System Console \> User Management \> Users** to access all user accounts.
2.  Select a **User** that you wish to activate or deactivate.
3.  If the selected user is currently active, you can find the **Deactivate** button in the **User Configuration** page.
4.  Select **Deactivate**, and confirm the deactivation. You can re-activate a deactivated user by selecting **Activate**.

![Deactivate a user in Mattermost using the System Console.](../../images/deactivate-user.png)

> [!TIP]
> Re-activate a deactivated user by selecting **Activate**.

#### What happens to deactivated user integrations?

If you deactivate a Mattermost user who has integrations tied to their user account, consider the following consequences and recommendations based on the integration type:

## Source 10: configure_user_management_configuration_settings.md > User management configuration settings > Users > Delete users

Section: User management configuration settings > Users > Delete users

From Mattermost v10.11, when using email/password for authentication, you can enable users to permanently delete their own accounts, or you can delete user accounts as a system administrator.

#### Enable account deletion

Define the URL for a **Delete Account Link** that users can access by going to their profile and selecting **Security \> Delete Your Account**. Leave this field blank to hide the abiltiy for users to delete their account.

|  |
|----|
| This feature's `config.json` setting is `"ServiceSettings.DeleteAccountLink": ""` with string input. |

When a user deletes their account, deleted accounts cannot be reactivated, and the user is automatically removed from all teams and channels.

#### What data is removed?

When an account is permanently deleted, the following data is permanently removed:

- User profile information (name, email, username)
- User preferences and settings
- User authentication credentials
- Direct message channel memberships
- Team and channel memberships
- User session data
- All posts and replies authored by the deleted user
- File uploads and attachments shared in channels by the user
- All webhooks, slash commands and OAuth apps created by the user

#### What data is retained?

After account deletion, audit logs referencing the user's actions, channel and team membership are retained.

## Source 11: configure_user_management_configuration_settings.md > User management configuration settings > Users > Find users

Section: User management configuration settings > Users > Find users

Find a user using the System Console.

1.  Go to **System Console \> User Management \> Users** to access all user accounts.
2.  Search for specific users by entering a partial or full username, user ID, first name, last name, or email address in the **Search** field and pressing `Enter`.

![Find a Mattermost user using the System Console.](../../images/find-users.png)

## Source 12: configure_user_management_configuration_settings.md > User management configuration settings > Users > Review user data

Section: User management configuration settings > Users > Review user data

From Mattermost v9.6, you can review the following user data in the System Console:

- **Email**: The user's email address.
- **Member since**: The number of days since the user joined the Mattermost server.
- **Last login**: The date of the user's last successful login to the server.
- **Last activity**: The total number of days since the user was last active on the server, which is typically based on the `user's availability <end-user-guide/preferences/set-your-status-availability:set your availability>`.
- **Last post**: The total number of days since the user's last sent message on the server.
- **Days active**: (PostgreSQL only) The total number of days in which the user has sent a message in Mattermost.
- **Messages posted**: (PostgreSQL only) The total number of messages the user has sent on the server.

From Mattermost v11.0, you can also review the following authentication data for each user:

- **Authentication Method**: Shows how users authenticate with the Mattermost server, including external authentication system details such as LDAP Distinguished Name (DN), SAML NameID, OAuth ID, or other external authentication identifiers. This information helps system administrators troubleshoot authentication issues and correlate Mattermost users with their external authentication systems.

By default, you see all columns of data and data for all time.

- Show or hide data all data columns exccept **User details** and **Actions**, as preferred.
- Filter results to the last 30 days, the previous month, and the last 6 months for **Last post**, **Days active**, and **Messages posted** user data.

## Source 13: configure_user_management_configuration_settings.md > User management configuration settings > Users > Update user's email

Section: User management configuration settings > Users > Update user's email

Update the emails of users using the System Console.

> [!NOTE]
> From Mattermost v10.9, email addresses enclosed in angle brackets (e.g., `<billy@example.com>`) will be rejected. To avoid issues, ensure all user emails comply with the plain address format (e.g., `billy@example.com`). In addition, we strongly recommend taking proactive steps to audit and update Mattermost user data to align with this product change, as impacted users may face issues accessing Mattermost or managing their user profile. You can update these user emails manually using `mmctl user email <administration-guide/manage/mmctl-command-line-tool:mmctl user email>`.

1.  Go to **System Console \> User Management \> Users** to access all user accounts.
2.  Select the user, and enter a new email in the **Email** field.
3.  Select **Save**.

![Update the email of a Mattermost user using the System Console.](../../images/user-email-update.png)

> [!TIP]
> You can also update the email from the **Actions** column on the **Users** page. Select **Update email**, enter the new email for the user, and then select **Save**.

## Source 14: constants.tsx:462 > constants.tsx:462

### code search hit (pattern: 'deactivat')
File: webapp/channels/src/utils/constants.tsx:462
```
DEACTIVATE_MEMBER_MODAL: 'deactivate_member_modal',
```

## Source 15: onboard_ad_ldap.md > AD/LDAP setup > Troubleshooting/FAQ > How do I deactivate users?

Section: AD/LDAP setup > Troubleshooting/FAQ > How do I deactivate users?

If a user has logged into Mattermost through AD/LDAP or SAML, you can choose how they are deactivated, whether manually or automatically.

There are three main ways to do this:

1.  **User deletion:** If the user is completely removed from the AD/LDAP server, they will be deactivated in Mattermost on the next synchronization.
2.  **User filter:** Set the `user filter <administration-guide/configure/authentication-configuration-settings:user filter>` to only select the subset of AD/LDAP users you want to have access to Mattermost. When someone is removed from the selected group, they will be deactivated in Mattermost on the next synchronization.
3.  **Manually deactivate**: Go to **System Console \> User Management \> Users**, select a user's role, and select **Deactivate**. When you manually deactivate a user, they can reactivate themselves by logging back in.

For AD/LDAP, to filter out deactivated users you must set the user filter to:

`(&(objectCategory=Person)(!(UserAccountControl:1.2.840.113556.1.4.803:=2)))`

Filters can also be used for excluding users who belong to certain groups. For AD/LDAP, the query to filter out groups is:

`(&(memberof=cn=ACME_ALL,ou=Users,dc=sademo,dc=com)`

`(!(memberof=cn=DEV_OPS,ou=Users,dc=sademo,dc=com)))`

When a user is deactivated in Mattermost via options one or two above, all the user's current sessions are revoked and they will be unable to log in or access Mattermost.

## Source 16: onboard_guest_accounts.md > Guest accounts > Manage guests > Disable guest accounts

Section: Guest accounts > Manage guests > Disable guest accounts

To disable the guest accounts feature, go to **System Console \> Authentication \> Guest Access**, then set **Enable Guest Access** to **False**. To deactivate individual guest accounts, go to **System Console \> User Management \> Users**. Select a user, then select **Deactivate**. You can re-activate individual guest accounts by selecting **Activate**.

- When a single guest account is deactivated or the guest account feature is disabled, guests are marked as `deactivated`, are logged out of Mattermost, and all guest sessions are revoked. In Mattermost Server versions prior to 5.18, disabling the guest account feature leaves current guest accounts as activated until they are manually deactivated.
- If you're using AD/LDAP and the guest access setting is disabled, the `guest` filter and existing guest users in System Console are deactivated. Additionally, no new guests can be invited or added using the filter as an authentication method. If a previous guest's credentials match the user filter (the only filter which is active when guest access is disabled), they will be reactivated and promoted to a member user upon their next login.
- Similarly, for SAML, when the guest access setting is disabled, the `guest` attribute and existing guest users in System Console are deactivated. Additionally, no new guests can be invited or added using the attribute as an authentication method. If a previous guest's credentials match the user attribute (the only attribute which is active when guest access is disabled), they will be reactivated and promoted to a member user upon their next login.

You can disable individual guest accounts in **System Console \> User Management** via **Manage Members**. When a single guest account is disabled or the feature is disabled, the guest will be marked as `deactivated`, be logged out of Mattermost, and all their sessions will be revoked.

## Source 17: remote_clusters.ts:15 > remote_clusters.ts:15

### code search hit (pattern: 'invit')
File: webapp/platform/types/src/remote_clusters.ts:15
```
invite: string;
```

## Source 18: useFocusTrap.ts:151 > useFocusTrap.ts:151

### code search hit (pattern: 'deactivat')
File: webapp/platform/components/src/hooks/useFocusTrap.ts:151
```
// Restore focus when trap is deactivated
```
