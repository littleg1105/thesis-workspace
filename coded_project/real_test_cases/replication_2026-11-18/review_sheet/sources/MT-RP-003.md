# Passages for story MT-RP-003

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: admin_roles.md > Roles {#roles}

Section: Roles {#roles}

When the database is seeded, roles are derived from the values present in [`~/config/roles.yml`](https://github.com/mastodon/mastodon/blob/main/config/roles.yml).

{{< page-ref page="entities/Role" >}}

The resultant [default roles](#default-roles) are `Owner`, `Admin`, and `Moderator`.

A role and its attributes can be created using [Add role](#add-role), present on the *Roles* (`/admin/roles`) page.

![](/assets/admin-roles-ui.png)

An existing role's attributes can be changed using the [edit role](#edit-role) feature.

## Source 2: admin_roles.md > Roles {#roles} > Add Role {#add-role}

Section: Roles {#roles} > Add Role {#add-role}

The `admin/roles/new` page allows for the creation of a custom role.

![](/assets/admin-roles-new-ui.png)

## Source 3: admin_roles.md > Roles {#roles} > Add Role {#add-role} > Input Fields {#add-role-input-fields}

Section: Roles {#roles} > Add Role {#add-role} > Input Fields {#add-role-input-fields}

{{< page-relref ref="entities/Role#name" caption="Name">}}

Duplicate role names can exist. They are discerned in the database by their `id`, which cannot be set from the web interface.

{{< page-relref ref="entities/Role#color" caption="Badge color">}}

## Source 4: admin_roles.md > Roles {#roles} > Add Role {#add-role} > Priority {#role-priority}

Section: Roles {#roles} > Add Role {#add-role} > Priority {#role-priority}

- Defaults to `0`
	- Cannot be > `999`
	- Can be any negative integer value
- Two roles can have the same priority value

> "Higher role decides conflict resolution in certain situations. Certain actions can only be performed on roles with a lower priority."

{{< page-relref ref="entities/Role#highlighted" caption="Display role as badge on user profiles">}}

{{< page-relref ref="entities/Role#permissions" caption="Permissions">}}

## Source 5: admin_roles.md > Roles {#roles} > Default roles {#default-roles} > Admin {#default-admin-role}

Section: Roles {#roles} > Default roles {#default-roles} > Admin {#default-admin-role}

A role that is assigned all **Moderation** and **Administration** permission flags.

The **DevOps** permission flag for this role is disabled, but can be enabled by an **Owner** (or a custom role with a higher priority value).

The role's *Name*, *Badge color*, and *Display badge* attributes can be changed.

The admin role has a priority of `100`.

## Source 6: admin_roles.md > Roles {#roles} > Default roles {#default-roles} > Base role (*Default permissions*) {#default-base-role}

Section: Roles {#roles} > Default roles {#default-roles} > Base role (*Default permissions*) {#default-base-role}

Affects all users, including users without an assigned role.

The only permission flag that can be altered for this role is **Invite Users**. Enabling this permission allows all users to send invitations.

The base role has a priority of `0`, and this value cannot be altered.

## Source 7: admin_roles.md > Roles {#roles} > Default roles {#default-roles} > Moderator {#default-moderator-role}

Section: Roles {#roles} > Default roles {#default-roles} > Moderator {#default-moderator-role}

A role that is assigned certain **Moderation** permission flags. These include...
- **View Dashboard**
- **View Audit Log**
- **Manage Users**
- **Manage Reports**
- **Manage Taxonomies**

The role's *Name*, *Badge color*, and *Display badge* attributes can be changed.

The moderator role has a priority of `10`.

## Source 8: admin_roles.md > Roles {#roles} > Default roles {#default-roles} > Owner {#default-owner-role}

Section: Roles {#roles} > Default roles {#default-roles} > Owner {#default-owner-role}

A role that is assigned the **Administrator** permission flag, bypassing all permissions. Users with the owner role have every [permission flag](/entities/Role/#permission-flags) enabled.

The role's *Name*, *Badge color*, and *Display badge* attributes can be changed. No permissions can be edited / revoked from this role.

The owner role has the highest [priority](#role-priority) of any role (`1000`). The owner can modify any other role attributes. No role can be created which supersedes the owner role, as [role priority](#role-priority) for new and existing roles must be <= `999`.

## Source 9: admin_roles.md > Roles {#roles} > Edit role {#edit-role}

Section: Roles {#roles} > Edit role {#edit-role}

![](/assets/admin-roles-edit-ui.png)

An existing role and its attributes can be edited using *Edit* in the role list. [Input fields](#add-role-input-fields) can be changed and saved, just as they can when creating a new role. The role can also be deleted using this form.

![](/assets/admin-roles-edit-role-ui.png)

A logged in user with permission to **Manage Roles** will always be able to see every role, but cannot modify roles that exceed or are equal to their assigned role's [priority](#role-priority).

## Source 10: audit_log_policy.rb:3 > audit_log_policy.rb:3

### code search hit (pattern: 'audit_log|AuditLog|log_audit')
File: app/policies/audit_log_policy.rb:3
```
class AuditLogPolicy < ApplicationPolicy
```

## Source 11: spec_activitypub.md > Extensions defined using ActivityStreams vocabulary > Reporting profiles and posts (`Flag`) {#Flag}

Section: Extensions defined using ActivityStreams vocabulary > Reporting profiles and posts (`Flag`) {#Flag}

To report profiles and/or posts on remote servers, Mastodon will send a `Flag` activity from the instance actor. The `object` of this activity contains the user being reported, as well as any posts attached to the report. If a comment is attached to the report, it will be used as the `content` of the activity.

```json
{
  "@context": "https://www.w3.org/ns/activitystreams",
  "id": "https://mastodon.example/ccb4f39a-506a-490e-9a8c-71831c7713a4",
  "type": "Flag",
  "actor": "https://mastodon.example/actor",
  "content": "Please take a look at this user and their posts",
  "object": [
    "https://example.com/users/1",
    "https://example.com/posts/380590",
    "https://example.com/posts/380591"
  ],
  "to": "https://example.com/users/1"
}
```

## Source 12: spec_activitypub.md > Extensions not defined by ActivityStreams

Section: Extensions not defined by ActivityStreams

The following features are defined using properties and types that are not defined by ActivityStreams.

## Source 13: spec_activitypub.md > Profile federation {#profile} > Supported activities for profiles

Section: Profile federation {#profile} > Supported activities for profiles

Follow
: Indicate interest in receiving status updates from a profile.

Accept/Reject
: Used to approve or deny Follow activities. Unlocked accounts will automatically reply with an Accept, while locked accounts can manually choose whether to approve or deny a follow request.

Add/Remove
: Manage pinned posts and featured collections.

Update
: Refresh account details

Delete
: Remove an account from the database, as well as all of their statuses.

Undo
: Undo a previous Follow, Accept Follow, or Block.

Block
: Signal to a remote server that they should hide your profile from that user. Not guaranteed. See [Remote blocking](#Block) for more information.

Flag
: Report a user to their moderation team. See the [Reports](#Flag) extension for more information.

Move
: Migrate followers from one account to another. Requires `alsoKnownAs` to be set on the new account pointing to the old account.

## Source 14: spec_activitypub.md > Status federation {#status}

Section: Status federation {#status}

{{< caption-link url="https://github.com/mastodon/mastodon/blob/main/app/lib/activitypub/activity.rb" caption="app/lib/activitypub/activity.rb" >}}

## Source 15: spec_activitypub.md > Status federation {#status} > Payloads

Section: Status federation {#status} > Payloads

The first-class Object types supported by Mastodon are `Note` and `Question`.

- Notes are transformed into regular statuses.
- Questions are transformed into a poll status. See the [Polls](#Question) extension for more information.

Some other Object types are converted as best as possible:

- Article
- Page
- Image
- Audio
- Video
- Event

The transformer uses `content` if available, or `name` if not, in order to generate status text. The `url` will be appended. The `summary` property will be used as the CW text. The `icon` will be used as a thumbnail.

## Source 16: spec_activitypub.md > Status federation {#status} > Supported activities for statuses

Section: Status federation {#status} > Supported activities for statuses

Create
: Transformed into a status and saved into database

Delete
: Removes a status from the database

Like
: Transformed into a favourite on a status

Announce
: Transformed into a boost on a status

Update
: Refresh vote count on polls. As of Mastodon 3.5.0: edit statuses when the `updated` timestamp is present.

Undo
: Undo a previous Like or Announce.

Flag
: Transformed into a report to the moderation team. See the [Reports](#Flag) extension for more information.

QuoteRequest
: Request approval for a quote post. See the [Quote posts](#Quote) extension for more information.

## Source 17: status.rb:327 > status.rb:327

### code search hit (pattern: 'report_status|ReportStatus|update_status|change_status')
File: app/models/status.rb:327
```
update_status_stat!(favourites_count: favourites_count + 1, untrusted_favourites_count: untrusted_favourites_count + 1)
```

## Source 18: statuses_per_account_count.rb:5 > statuses_per_account_count.rb:5

### code search hit (pattern: 'report_status|ReportStatus|update_status|change_status')
File: app/models/annual_report/statuses_per_account_count.rb:5
```
# Table name: annual_report_statuses_per_account_counts
```

## Source 19: user_moderating.md > Filtering posts {#filters}

Section: Filtering posts {#filters}

It is possible to filter statuses for specific keywords and phrases so that they can be hidden automatically.

{{< figure src="assets/filter-list.png" width="70%" caption="A sample of active filters for various keywords in different contexts" >}}

To create or manage your filters, go to **Preferences** &gt; **Filters**. The "Add new filter" button will let you create a new filter, and existing filters can be edited or deleted. Your existing filters will be summarized in a table.

{{< figure src="assets/filter-edit.png" width="70%" caption="Filters can have an expiry date, specific contexts, server-side visibility options, and use word boundaries" >}}

## Source 20: user_moderating.md > Filtering posts {#filters} > Expire after {#filter-expire}

Section: Filtering posts {#filters} > Expire after {#filter-expire}

Optionally only apply the filter for a limited amount of time. Expired filters are not automatically deleted, but can be reactivated by setting a new expiry date (or changing it back to "never" expire).

## Source 21: user_moderating.md > Filtering posts {#filters} > Filter contexts {#filter-context}

Section: Filtering posts {#filters} > Filter contexts {#filter-context}

Choose where the filter will be applied:

* Home timeline and lists = matching statuses will be removed from your home feed and lists
* Notifications = matching notifications will not be shown
* Public timelines = matching statuses will not appear in local/federated timelines
* Conversations = matching statuses will be hidden in threads and detailed views
* Profiles = matching statuses will be hidden in profile views

## Source 22: user_moderating.md > Filtering posts {#filters} > Hide completely {#filter-hide}

Section: Filtering posts {#filters} > Hide completely {#filter-hide}

Filtering is usually done client-side, so that disabling a filter will cause filtered statuses to be visible again. However, if you enable "Hide completely", any matching statuses will disappear completely and will never be delivered to your home or notifications.

## Source 23: user_moderating.md > Filtering posts {#filters} > Keyword or phrase {#filter-phrase}

Section: Filtering posts {#filters} > Keyword or phrase {#filter-phrase}

This is the string that will be matched. The keyword will be searched for in any status's content, including CW, media descriptions, and poll options.

## Source 24: user_moderating.md > Filtering posts {#filters} > Whole word {#filter-whole}

Section: Filtering posts {#filters} > Whole word {#filter-whole}

Filters normally apply to any status that contains the included characters, regardless of whether they are in the middle of a word. Enabling "whole word" will only apply the filter if the keyword is surrounded by spaces or other non-alphanumeric characters.

## Source 25: user_moderating.md > Reporting problematic content to moderators {#report}

Section: Reporting problematic content to moderators {#report}

{{< figure src="assets/report-modal.png" width="70%" caption="The report modal allows selecting example statuses, adding a note, and forwarding reports" >}}

If you see a status or user that is violating the rules of your website, you can report that user to your site's moderators. Clicking the "report" option on the user dropdown or status dropdown will open the report modal. Here, you can (and should) add a note about why you are reporting this account. You can attach certain problematic statuses for additional context on why you are reporting the account, and if their conduct is violating the rules of the remote website, you can also choose to forward the report to their site's moderators.

## Source 26: user_moderating.md > User-level actions {#blocking-and-muting}

Section: User-level actions {#blocking-and-muting}

{{< figure src="assets/profile-dropdown.png" width="70%" caption="The profile dropdown menu offers various actions" >}}

## Source 27: user_moderating.md > User-level actions {#blocking-and-muting} > Blocking {#block}

Section: User-level actions {#blocking-and-muting} > Blocking {#block}

Blocking hides a user from your view:

* If you were following the user you unfollow them
* You won’t see the user in your home feed
* You won’t see other people boosting the user
* You won’t see other people mentioning the user
* You won’t see the user in public timelines
* You won’t see notifications from that user

Additionally, on the blocked user’s side:

* The user is forced to unfollow you
* The user cannot follow you
* The user won’t see other people’s boosts of you
* The user won’t see you in public timelines

If you and the blocked user are on the same server, the blocked user will not be able to view your posts on your profile while logged in.

## Source 28: user_moderating.md > User-level actions {#blocking-and-muting} > Hiding an entire server {#block-domain}

Section: User-level actions {#blocking-and-muting} > Hiding an entire server {#block-domain}

{{< figure src="assets/block-domain.png" width="70%" caption="Sample of blocking an entire domain" >}}

If you block an entire server:

* You will not see posts from that server on the public timelines
* You won’t see other people’s boosts of that server in your home feed
* You won’t see notifications from that server
* You will lose any followers that you might have had on that server

## Source 29: user_moderating.md > User-level actions {#blocking-and-muting} > Hiding boosts {#hide-boosts}

Section: User-level actions {#blocking-and-muting} > Hiding boosts {#hide-boosts}

If you hide boosts from someone, you won’t see their boosts in your home feed. This option only appears on users who you are currently following.

## Source 30: user_moderating.md > User-level actions {#blocking-and-muting} > Muting {#mute}

Section: User-level actions {#blocking-and-muting} > Muting {#mute}

When muting, you have the option to mute notifications from them or not. Muting without muting notifications hides the user from your view:

* You won’t see the user in your home feed
* You won’t see other people boosting the user
* You won’t see other people mentioning the user
* You won’t see the user in public timelines

If you choose to also mute notifications from them, you will additionally not see notifications from that user.

Mutes can also have an optional duration, after which they will expire.

The user has no way of knowing they have been muted.

## Source 31: user_moderating.md > User-level actions {#blocking-and-muting} > Quote posts

Section: User-level actions {#blocking-and-muting} > Quote posts

If your post is quoted by another user in an unwanted way, you can [remove your quoted post](../quote-posts#remove).

## Source 32: user_role.rb:21 > user_role.rb:21

### code search hit (pattern: 'audit_log|AuditLog|log_audit')
File: app/models/user_role.rb:21
```
view_audit_log: (1 << 2),
```

## Source 33: user_role.rb:61 > user_role.rb:61

### code search hit (pattern: 'audit_log|AuditLog|log_audit')
File: app/models/user_role.rb:61
```
view_audit_log
```
