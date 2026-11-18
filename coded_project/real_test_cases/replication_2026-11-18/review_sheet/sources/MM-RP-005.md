# Passages for story MM-RP-005

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: api.go:5524 > api.go:5524

### code search hit (pattern: 'UpdateChannelMemberRoles')
File: server/public/plugin/plugintest/api.go:5524
```
// UpdateChannelMemberRoles provides a mock function with given fields: channelId, userID, newRoles
```

## Source 2: client4.go:3062 > client4.go:3062

### code search hit (pattern: 'func.*ChannelRoles')
File: server/public/model/client4.go:3062
```
func (c *Client4) UpdateChannelRoles(ctx context.Context, channelId, userId, roles string) (*Response, error) {
```

## Source 3: index.ts:29 > index.ts:29

### code search hit (pattern: 'func.*ChannelRoles')
File: webapp/channels/src/components/channel_view/index.ts:29
```
function isMissingChannelRoles(state: GlobalState, channel?: Channel) {
```

## Source 4: onboard_ad_ldap_groups_synchronization.md > AD/LDAP groups > Use AD/LDAP synchronized groups to manage team or private channel membership > Assign roles to group members

Section: AD/LDAP groups > Use AD/LDAP synchronized groups to manage team or private channel membership > Assign roles to group members

Group members can be assigned predefined roles by system admins, which are applied across the group during the scheduled sychronization. The roles are:

- Member (default)
- Team admin (in teams)
- Channel admin (in channels)

The permissions for each role can be viewed and modified in **System Console \> Permissions**.

**To set the Team admin role in a synced group**

1.  Go to **System Console \> User Management \> Teams**.
2.  Select **Edit** next to the team you want to configure.
3.  Ensure that **Sync Group Members** is enabled.
4.  Choose **Add Group** to add one or more groups to the team. If there are groups already associated to default users into the team, they will already be present.
5.  Select the arrow next to the current role in the **Roles** column to display and select the **Team Admin** option.
6.  Repeat as needed for any other synced groups you have added.
7.  Select **Save**.

Roles are updated on the next scheduled AD/LDAP synchronization.

**To set the Channel Admin role in a synced group**

1.  Go to **System Console \> User Management \> Channels**.
2.  Select **Edit** next to the team you want to configure.
3.  Ensure that **Sync Group Members** is enabled.
4.  Choose **Add Group** to add one or more groups to the team. If there are groups already associated with default users in the team, they'll be listed.
5.  Select the arrow next to the current role in the **Roles** column to display and select the **Channel Admin** option.
6.  Repeat as needed for any other synced groups you have added.
7.  Select **Save**.

Roles are updated on the next scheduled AD/LDAP synchronization.

> [!NOTE]
> Members who have been synced as part of a group cannot have their role changed via **View Members** in Mattermost.

## Source 5: onboard_ad_ldap_groups_synchronization.md > AD/LDAP groups > Use AD/LDAP synchronized groups to manage team or private channel membership > Disable group-synchronized management of teams and private channels

Section: AD/LDAP groups > Use AD/LDAP synchronized groups to manage team or private channel membership > Disable group-synchronized management of teams and private channels

To remove the management of members by synchronized groups in a team, disable **Sync Group Members** under **System Console \> User Management \> Teams \> Team Management**. Alternatively, you can also run the `mmctl group team disable <administration-guide/manage/mmctl-command-line-tool:mmctl group team disable>` command.

To remove the management of members by synchronized groups in a channel, disable **Sync Group Members** under **System Console \> User Management \> Channels \> Channel Management**. Alternatively, you can also run the `mmctl group channel disable <administration-guide/manage/mmctl-command-line-tool:mmctl group channel disable>` command.

## Source 6: onboard_ad_ldap_groups_synchronization.md > AD/LDAP groups > Use AD/LDAP synchronized groups to manage team or private channel membership > Manage membership of a team or channel with synchronized groups

Section: AD/LDAP groups > Use AD/LDAP synchronized groups to manage team or private channel membership > Manage membership of a team or channel with synchronized groups

3. Convert the team to have its membership managed by synchronized groups by running the `mmctl group team enable <administration-guide/manage/mmctl-command-line-tool:mmctl group team enable>` command. To manage membership of a private channel with synchronized groups:

1.  Go to **System Console \> User Management \> Channels**. Select the channel you want to manage with group synchronization.
2.  Under **Channel Management**, enable **Sync Group Members**. Please ensure the channel is set to **private**.
3.  Add one or more groups to the channel. If there are groups already associated with default users in the team, they'll be listed.
4.  Review the notice in the footer of the screen for any users that are not part of groups who will be removed from the channel on the next synchronization.
5.  Select **Save**.

Members will be updated on the next scheduled AD/LDAP synchronization. Alternatively, you can use the mmctl to set a private channel to be managed by groups:

1.  Ensure there is at least one group already associated to the channel. You can view and add default channels to a group via **System Console \> User Management \> Groups \> Group Configuration**. Please see more information on adding default teams and channels `here <administration-guide/onboard/ad-ldap-groups-synchronization:add default teams or channels for the group>`. Additionally, you can use the mmctl to view if there is already a group associated to the channel by running the `mmctl group channel list <administration-guide/manage/mmctl-command-line-tool:mmctl group channel list>` command.
2.  Convert the team to have its membership managed by synchronized groups by running the `mmctl group channel enable <administration-guide/manage/mmctl-command-line-tool:mmctl group channel enable>` command.

## Source 7: onboard_ad_ldap_groups_synchronization.md > AD/LDAP groups > Use AD/LDAP synchronized groups to manage team or private channel membership > Manage membership of a team or channel with synchronized groups

Section: AD/LDAP groups > Use AD/LDAP synchronized groups to manage team or private channel membership > Manage membership of a team or channel with synchronized groups

To manage membership of a private team with synchronized groups:

1.  Go to **System Console \> User Management \> Teams**. Select the team you want to manage with group synchronization.
2.  Under **Team Management**, enable **Sync Group Members**. If **Anyone can join this team** is enabled or if specific email domains are set, they will be disabled by the Sync Group Members feature.
3.  Add one or more groups to the team. If there are groups already associated with default users in the team, they'll be listed.
4.  Review the notice in the footer of the screen for any users that are not part of groups who will be removed from the team on the next synchronization.
5.  Select **Save**. Members will be updated on the next scheduled AD/LDAP synchronization.

Alternatively, you can use the mmctl tools to set the team to be managed by groups:

1.  Ensure there is at least one group already associated to the team. You can view and add default teams to a group via **System Console \> User Management \> Groups \> Group Configuration**. Please see more information on adding default teams and channels `here <administration-guide/onboard/ad-ldap-groups-synchronization:add default teams or channels for the group>`. Additionally, you can use the mmctl to confirm if there is already a group associated to the team by running the `mmctl group team list <administration-guide/manage/mmctl-command-line-tool:mmctl group team list>` command.
2.  Ensure **Team Settings \> General \> Allow any user with an account on this server to join this team** is set to **No**.
3.  Convert the team to have its membership managed by synchronized groups by running the `mmctl group team enable <administration-guide/manage/mmctl-command-line-tool:mmctl group team enable>` command.

To manage membership of a private channel with synchronized groups:

## Source 8: onboard_advanced_permissions.md > Advanced permissions

Section: Advanced permissions

Mattermost system admins using Mattermost Cloud or Mattermost Server can use Advanced Permissions to customize which users can perform specific actions, such as creating teams, managing channels, and configuring webhooks. The Mattermost permission system is based on a modified RBAC (role-based access control) architecture, using roles to determine which users have the ability to perform various actions.

Two permission schemes are provided in Mattermost:

- **System Scheme**: Applies permissions universally across all teams and channels.
- **Team Override Schemes**: Allow admins to customize permissions for each team.

This document describes the types of permissions that can be given to users of Mattermost using schemes as well as channel settings and roles. The `permissions backend documentation </administration-guide/onboard/advanced-permissions-backend-infrastructure>` provides additional technical details around permissions.

## Source 9: onboard_advanced_permissions.md > Advanced permissions > Administration tools

Section: Advanced permissions > Administration tools

There are a number of API and mmctl tools available for admins to help in configuring and troubleshooting the permissions system:

1.  Reset all permissions to the default on new installations using the `mmctl permissions reset <administration-guide/manage/mmctl-command-line-tool:mmctl permissions reset>` command.
2.  Use the [GetAllRoles](https://api.mattermost.com/#tag/roles/operation/GetAllRoles) API endpoint to get a list of all roles.
3.  Add permissions to a role using the `mmctl permissions add <administration-guide/manage/mmctl-command-line-tool:mmctl permissions add>` command.

## Source 10: onboard_advanced_permissions.md > Advanced permissions > Backend infrastructure

Section: Advanced permissions > Backend infrastructure

Technical admins or developers looking for a deeper understanding of the permissions backend can refer to our `permissions backend documentation </administration-guide/onboard/advanced-permissions-backend-infrastructure>`.

## Source 11: onboard_advanced_permissions.md > Advanced permissions > Channel permissions

Section: Advanced permissions > Channel permissions

The channel permissions interface is accessed in **System Console \> User Management \> Channels**.

## Source 12: onboard_advanced_permissions.md > Advanced permissions > Channel permissions > Advanced access controls

Section: Advanced permissions > Channel permissions > Advanced access controls

See the `team and channel management <administration-guide/manage/team-channel-members:advanced access controls>` documentation for details on available channel access controls.

## Source 13: onboard_advanced_permissions.md > Advanced permissions > Glossary

Section: Advanced permissions > Glossary

- **Permission:** The ability to execute certain actions. Permissions are granted to roles.
- **Roles:** A set of permissions. Users or groups are assigned to roles.
- **Group:** A set of users, usually synced from AD/LDAP. Groups are assigned to roles in the context of teams, channels, or system-wide.
- **Default Roles:** All Members, Guests (if enabled), channel admins, team admins, system admins.
- **System Scheme:** A set of default roles that apply system-wide.
- **Team Override Scheme:** A set of default roles that apply only in the team specified. Permissions granted to roles in a Team Override Scheme overrides roles in the System Scheme.
- **System-wide:** Applies across the entire system, including all teams of which the user is a member.
- **Team-wide:** Applies in a specific team only.

## Source 14: onboard_advanced_permissions.md > Advanced permissions > Permissions structure

Section: Advanced permissions > Permissions structure

The Mattermost System Console provides a number of elements for Admins to control the permissions in their system.

## Source 15: onboard_advanced_permissions.md > Advanced permissions > Permissions structure > System scheme

Section: Advanced permissions > Permissions structure > System scheme

You can set the default permissions granted to system admins, team admins, channel admins, guests (if enabled), and all members. The permissions granted in the System Scheme apply system-wide, meaning:

- **Guests:** If Guest Accounts are enabled, permissions apply to guest users in all channels, in all teams.
- **All Members:** Permissions apply to all members, including admins, in all channels, in all teams.
- **Channel Administrators:** Permissions apply to all channel admins in all channels, in all teams.
- **Team Administrators:** Permissions apply to all team admins, in all teams.

To override the System Scheme default permissions in a specific team, you must set up a Team Override Scheme.

You can access the System Scheme interface by going to **System Console \> User Management \> Permissions \> System Scheme**.

![image](../../images/system-scheme.png)

## Source 16: onboard_advanced_permissions.md > Advanced permissions > Permissions structure > Team override scheme

Section: Advanced permissions > Permissions structure > Team override scheme

On systems with multiple `Mattermost teams <end-user-guide/collaborate/organize-using-teams:single team versus multiple teams>`, each team may operate and collaborate in a unique way. Team Override Schemes give Admins the flexibility to tailor permissions to the needs of each team.

When you use this permission scheme:

- The permissions granted in a Team Override Scheme apply only in the teams which are assigned to the scheme.
- The System Scheme does not apply to teams that are added to a Team Override Scheme.
- Teams can only belong to one Team Override Scheme.

You can access the Team Override Scheme interface by going to **System Console \> User Management \> Permissions \> Team Override Schemes**.

![image](../../images/team-scheme.png)

## Source 17: onboard_advanced_permissions.md > Advanced permissions > Recipes

Section: Advanced permissions > Recipes

This section provides some examples of common permissions use cases for team management, channel management, and overall permissions.

## Source 18: onboard_advanced_permissions.md > Advanced permissions > Recipes > Convert public channels to private channels

Section: Advanced permissions > Recipes > Convert public channels to private channels

#### Allow anyone to convert public channels to private channels

Example: Set the default setting to allow all members, team admins, and channel admins to convert public channels to private.

1.  Go to **System Console \> User Management \> Permissions**.
2.  Select **Edit Scheme**.
3.  In the **All Members** panel, uncheck the box for **Manage Public Channels \> Convert Channels**.

This permission is applied to all other roles (excluding the Guest role). When this permission is not enabled for all members, it must be manually applied to team admins and channel admins if required.

## Source 19: onboard_advanced_permissions.md > Advanced permissions > Recipes > Public and private channel management

Section: Advanced permissions > Recipes > Public and private channel management

#### Restrict who can rename & edit channels

Example: As the default for the entire system, restrict renaming channels and editing headers and purposes to admins only.

1.  Go to **System Console \> User Management \> Permissions**.
2.  Select **Edit Scheme**.
3.  In the **All Members** panel, uncheck the box for **Manage Public Channels \> Manage Channel Settings**.

The **Manage Channel Settings** option is now only available to channel admins, team admins, and system admins.

#### Restrict who can create channels in specific teams

Example: In Team C, restrict public channel creation to admins. As the default for all other teams, allow everyone to create public channels.

1.  Go to **System Console \> User Management \> Permissions**.
2.  Select **Edit Scheme**.
3.  In the **All Members** panel, in the **Manage Public Channels** menu, check the box for **Create Channels**. This sets the system default to allow creation of public channels on all teams.
4.  Select **Save**.
5.  Select the arrow to return to the **Permission Schemes** interface.
6.  Select **New Team Override Scheme**.

> 1.  Name and describe the scheme. For example, `Contractor Scheme` with description `Restrict public channel creation to Admins only`.
> 2.  Select **Add Teams** to add Team B to the **Select teams to override permissions** list, locate Team B, then select **Add**.
> 3.  In the **All Members** panel, in the **Manage Public Channels** section, uncheck the box for **Create Channels**.
> 4.  In the **Team Administrators** panel, in the **Manage Public Channels** section, check the box for **Create Channels**.

## Source 20: onboard_advanced_permissions.md > Advanced permissions > Recipes > Team management

Section: Advanced permissions > Recipes > Team management

#### Ensure users only see each other when in the same team or channel

Example: A classified organization wants to use Mattermost teams for classified projects. In each project, team members can't know about members outside of their project, and `@mentions </end-user-guide/collaborate/mention-people>` can't disclose the names of people outside of a classified project.

Use the `mmctl permissions remove <administration-guide/manage/mmctl-command-line-tool:mmctl permissions remove>` command to revoke the `view_member` permission from the `system_user` role: `mmctl permissions remove system_user view_member`.

#### Only allow admins, in a specific team, to add members

Example: In Team A, only allow system and team admins to add new team members. As the default for all other teams, allow all users to add and invite new members.

1.  Go to **System Console \> User Management \> Permissions**.
2.  Select **Edit Scheme**.
3.  In the **All Members \> Teams** panel, check the box for **Add Team Members**. This sets the system default for all teams.
4.  Select **Save**.
5.  Select the back arrow to return to the **Permission Schemes** menu.
6.  Select **New Team Override Scheme**.

> 1.  Name and describe the scheme. For example, `Authorized Personnel Only` with description `Restrict adding team members to eam and System Admins.`
> 2.  Select **Add Teams** to add Team B to the **Select teams to override permissions** list, locate Team B, then select **Add**.
> 3.  In the **All Members** panel, uncheck the box for **Add Team Members**.
> 4.  In the **Team Administrators** panel, check the box for **Add Team Members**.

7.  Select **Save**.
8.  Select the back arrow to return to the **Permission Schemes** menu.

## Source 21: onboard_guest_accounts.md > Guest accounts > Manage guests

Section: Guest accounts > Manage guests

See the following documentation to learn more about managing guests:

- `invite people </end-user-guide/collaborate/invite-people>` to teams and channels
- `manage channel members <end-user-guide/collaborate/manage-channel-members:remove other members from a channel>`
- `remove people from teams <end-user-guide/collaborate/organize-using-teams:remove people from teams>`

> [!TIP]
> You can also use the `/kick` or `/remove` slash commands to remove a guest from a channel.

When a guest has been removed from all channels within a team, and if they belong to other teams, they will default into the last channel on the last team they have accessed. If they are removed from all channels on all teams, they'll be taken to a screen letting them know they have no channels assigned.

## Source 22: roles.ts:115 > roles.ts:115

### code search hit (pattern: 'func.*ChannelRoles')
File: webapp/channels/src/packages/mattermost-redux/src/selectors/entities/roles.ts:115
```
export function getMyChannelRoles(state: GlobalState): Record<string, Set<string>> {
```

## Source 23: team.go:215 > team.go:215

### code search hit (pattern: 'UpdateMemberRole')
File: server/public/pluginapi/team.go:215
```
// UpdateMemberRoles updates the role for a team membership.
```

## Source 24: websocket_actions.jsx:1049 > websocket_actions.jsx:1049

### code search hit (pattern: 'UpdateMemberRole')
File: webapp/channels/src/actions/websocket_actions.jsx:1049
```
function handleUpdateMemberRoleEvent(msg) {
```

## Source 25: websocket_actions.jsx:433 > websocket_actions.jsx:433

### code search hit (pattern: 'UpdateMemberRole')
File: webapp/channels/src/actions/websocket_actions.jsx:433
```
handleUpdateMemberRoleEvent(msg);
```
