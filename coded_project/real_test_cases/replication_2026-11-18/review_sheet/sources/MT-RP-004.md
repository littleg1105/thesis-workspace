# Passages for story MT-RP-004

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: account.rb:180 > account.rb:180

### code search hit (pattern: 'permission|grant|role|access_control')
File: app/models/account.rb:180
```
:role,
```

## Source 2: account_batch.rb:90 > account_batch.rb:90

### code search hit (pattern: 'limit_server|suspend_account|halt_delivery|destroy_domain')
File: app/models/form/account_batch.rb:90
```
suspend_account(account)
```

## Source 3: account_filter.rb:51 > account_filter.rb:51

### code search hit (pattern: 'permission|grant|role|access_control')
File: app/models/account_filter.rb:51
```
when 'role_ids'
```

## Source 4: account_filter.rb:7 > account_filter.rb:7

### code search hit (pattern: 'permission|grant|role|access_control')
File: app/models/account_filter.rb:7
```
role_ids
```

## Source 5: admin_config.md > Basic {#basic} > Federation and display {#federation}

Section: Basic {#basic} > Federation and display {#federation}

some useful functionality even with up-to-date servers since linked-data signatures are used to make public conversation threads more complete; and because an authentication mechanism on public content means no caching is possible, it comes with an increased computational cost. {{</ hint >}}

{{< hint style="warning" >}}
Secure mode does not hide HTML representations of public posts and profiles. HTML is a more lossy format compared to first-class ActivityPub representations or the REST API but it is still a potential vector for scraping content.
{{</ hint >}}

#### `LIMITED_FEDERATION_MODE`

When set to `true`, Mastodon will restrict federation to servers you have manually approved only, as well as disable all public pages and some REST APIs. Limited federation mode is based on secure mode (`AUTHORIZED_FETCH`).

Consider the impact of this feature on other features:

- When limited federation mode is enabled, domain blocks are ignored and domain allows are enabled. When switching an existing instance to limited federation mode, the following command should be used to remove any already existent data on non-allowed domains:

```bash
    tootctl domain purge --limited-federation-mode
    ```

- When limited federation mode is disabled, domain allows are ignored and domain blocks are enabled. When disabling this mode (thus placing the server in a wider network) you may want to first import a domain blocklist to reduce the possibility of accidentally exposing your community to bad actors.

{{< hint style="warning" >}}
This mode is intended for private use only, such as in academic institutions or internal company networks, as it effectively creates a data silo, which is contrary to Mastodon's mission of decentralization.
{{</ hint >}}

{{< hint style="info" >}}
This setting was known as `WHITELIST_MODE` prior to 3.1.5.
{{</ hint >}}

#### `DISALLOW_UNAUTHENTICATED_API_ACCESS`

## Source 6: admin_config.md > File storage {#files} > Local file storage {#paperclip}

Section: File storage {#files} > Local file storage {#paperclip}

#### `PAPERCLIP_ROOT_PATH`

#### `PAPERCLIP_ROOT_URL`

## Source 7: admin_moderation.md > Moderating entire websites {#server-wide-moderation}

Section: Moderating entire websites {#server-wide-moderation}

Because individually moderating a large volume of users from a misbehaving server can be exhausting, it is possible to pre-emptively moderate against all users from that particular server using a so-called **domain block**, which comes with several different levels of severity. Go to **Preferences** &gt; **Moderation** &gt; **Federation**, then click "Add new domain block" to block a server.

## Source 8: admin_moderation.md > Moderating individual users {#individual-moderation} > Limit {#limit-user}

Section: Moderating individual users {#individual-moderation} > Limit {#limit-user}

Previously known as "silencing". A limited account is hidden from all other users on that instance, except for its followers. All of the content is still there, and it can still be found via search, mentions, and following, but the content is invisible publicly. Notifications about activities from limited accounts will be handled according to account-level notification preferences (which default to "filter" for limited accounts).

If a limited account attempts to follow a user on that instance, the follow is converted into a follow request.

At this moment, limit does not affect federation. A locally limited account is *not* limited automatically on other servers. Account limitations are reversible.

## Source 9: admin_optional_object_storage.md > General

User-uploaded files can be stored on the main server's file system, or using an external object storage server, which can be required for scaling.

## Source 10: admin_optional_object_storage.md > S3-compatible object storage backends {#S3}

Section: S3-compatible object storage backends {#S3}

Mastodon can use S3-compatible object storage backends. ACL support is recommended as it allows Mastodon to quickly make the content of temporarily suspended users unavailable, or marginally improve the security of private data.

Mastodon uses the S3 API (`S3_REGION`, `S3_ENDPOINT`, `S3_BUCKET`,
`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `S3_SIGNATURE_VERSION`,
`S3_OVERRIDE_PATH_STYLE`) for all write, delete, and
permissions-modification operations. This includes media uploads (from
the web interface, from Mastodon API clients, and from ActivityPub
servers), media deletion (when a post is edited or deleted), and
blocking access to media (when an account is suspended).

Mastodon sends URLs to the web interface, Mastodon API clients, and
ActivityPub servers for all 'read' operations. As a result those
operations are anonymous (no authentication or authorization needed)
and use plain HTTP GET methods, which means they can be routed through
reverse proxies and CDNs, and can be cached. It also means that those
URLs can contain host/domain names which are entirely different from
those used by the S3 storage provider itself, if desired. See the
detailed documentation below which describes how those URLs are
constructed and which environment variables are involved.

To enable S3 storage, set the `S3_ENABLED` environment variable to `true`.

## Source 11: admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Cloudflare R2

Section: S3-compatible object storage backends {#S3} > Cloudflare R2

Cloudflare R2 does not support ACLs, so Mastodon needs to be instructed not to try setting them. To do that, set the `S3_PERMISSION` environment variable to an empty string.

{{< hint style="warning" >}}
Without support for ACLs, media files from temporarily-suspended users will remain accessible.
{{< /hint >}}

To get credentials for use in Mastodon, select “Manage R2 API Tokens” and create a new API token with “Edit” permissions.

{{< hint style="warning" >}}
This section is currently under construction.
{{< /hint >}}

## Source 12: admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > DigitalOcean Spaces

Section: S3-compatible object storage backends {#S3} > DigitalOcean Spaces

In your DigitalOcean Spaces Bucket, make sure that “File Listing” is “Restricted” to users with access keys.

![](/assets/object-storage/do-spaces.png)

## Source 13: admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Environment variables for client access to media objects

Section: S3-compatible object storage backends {#S3} > Environment variables for client access to media objects

the usage of the storage provider, this can also allow you to cache the media after retrieval from the storage provider, reducing egress bandwidth costs from the storage provider. This can be done in your own reverse proxy, or by using a CDN.

`EXTRA_MEDIA_HOSTS` offers appending an additional list of hosts that
are allowed to serve media for your instance. This is useful if you 
include external media in your custom CSS or about page, or if your 
data storage provider makes use of redirects to other domains.
`EXTRA_MEDIA_HOSTS=https://data.example1.com,https://data.example2.com`

{{< page-ref page="admin/optional/object-storage-proxy.md" >}}

{{< hint style="info" >}}
You must serve the files with CORS headers, otherwise some functions of Mastodon's web UI will not work. For example, `Access-Control-Allow-Origin: *`
{{</ hint >}}

{{< hint style="info" >}}
If you change the domain name where you host your files (e.g. from local to object-storage, or between object-storage hosts), you must ensure that the new domain name is added to the `Content-Security-Policy` header of your instance at least one week before the change, because the service workers for Mastodon will cache the value for up to a week. Otherwise your users will see broken images.
{{</ hint >}}

## Source 14: admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Optional environment variables

Section: S3-compatible object storage backends {#S3} > Optional environment variables

#### `S3_OPEN_TIMEOUT`

Default: 5 (seconds)

The number of seconds before the HTTP handler should timeout while trying to open a new HTTP session.

#### `S3_READ_TIMEOUT`

Default: 5 (seconds)

The number of seconds before the HTTP handler should timeout while waiting for an HTTP response.

#### `S3_RETRY_LIMIT`

Adjusting this may be needed for some S3 providers, particularly when there are connectivity issues between the Mastodon server and the S3 storage. This may be observed when posts from other instances have missing media.

Defaults to `0`, not suggested to increase beyond `3` due to holding up workers for longer than necessary.

**Version history:**\
4.3.0 - added

#### `S3_FORCE_SINGLE_REQUEST`

Default: false

Set this to `true` if you run into trouble processing large files.

#### `S3_ENABLE_CHECKSUM_MODE`

Default: false

Enables verification of object checksums when Mastodon is retrieving
an object from the storage provider. This feature is available in AWS
S3 but may not be available in other S3-compatible implementations.

#### `S3_STORAGE_CLASS`

Default: none

When using AWS S3, this variable can be set to one of the [storage
class](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html)
options which influence the storage selected for uploaded objects (and
thus their access times and costs). If no storage class is specified
then AWS S3 will use the `STANDARD` class, but options include
`REDUCED_REDUNDANCY`, `GLACIER`, and others.

#### `S3_MULTIPART_THRESHOLD`

Default: 15 (megabytes)

Objects of this size and smaller will be uploaded in a single
operation, but larger objects will be uploaded using the multipart
chunking mechanism, which can improve transfer speeds and reliability.

#### `S3_PERMISSION`

Default: `public-read`

Defines the S3 object ACL when uploading new files. Use caution when
using [S3 Block Public
Access](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html)
and turning on the `BlockPublicAcls` option, as uploading objects with
ACL `public-read` will fail (403). In that case, set `S3_PERMISSION`
to `private`.

## Source 15: admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Optional environment variables

Section: S3-compatible object storage backends {#S3} > Optional environment variables

and turning on the `BlockPublicAcls` option, as uploading objects with ACL `public-read` will fail (403). In that case, set `S3_PERMISSION` to `private`.

{{< hint style="danger" >}}
Regardless of the ACL configuration, your
S3 bucket must be set up to ensure that all objects are publicly
readable but not writable or listable. At the same time, Mastodon
itself should have write access to the bucket. This configuration is
generally consistent across all S3 providers, and common ones are
highlighted below.
{{</ hint >}}

#### `S3_BATCH_DELETE_LIMIT`

Default: `1000`

The official [Amazon S3
API](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObjects.html)
can handle deleting 1,000 objects in one batch job, but some providers
may have issues handling this many in one request, or offer lower
limits.

#### `S3_BATCH_DELETE_RETRY`

Default: 3

During batch delete operations, S3 providers may periodically fail or
timeout while processing deletion requests. Mastodon will back off and
retry the request up to this maximum number of times.

## Source 16: admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Scaleway

Section: S3-compatible object storage backends {#S3} > Scaleway

If you want to use Scaleway Object Storage, we strongly recommend you create a Scaleway project dedicated to your Mastodon instance assets and use a custom IAM policy.

First, create a new Scaleway project, in which you create your object storage bucket. You need to set your bucket visibility to "Private" to not allow objects to be listed.

![](/assets/object-storage/scaleway-bucket.png)

Now that your bucket is created, you need to create API keys to be used in your Mastodon instance configuration.

Head to the IAM settings (in your organization menu, top right of the screen), and create a new IAM policy (eg `mastodon-media-access`)

![](/assets/object-storage/scaleway-policy.jpg)

This policy needs to have one rule, allowing it to read, write and delete objects in the Scaleway project you created above (the scope).

![](/assets/object-storage/scaleway-policy-rules.jpg)

Then head to the IAM Applications page, and create a new one (eg `my-mastodon-instance`) and select the policy you created above.

Finally, click on the application you just created, then "API Keys", and create a new API key to use in your instance configuration. You should use the "Yes, set up preferred Project" option and select the project you created above as the default project for this key.

![](/assets/object-storage/scaleway-api-key.png)

Copy the Access Key ID and Secret, and use them for your `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` Mastodon config variables.

## Source 17: admin_roles.md > Roles {#roles}

Section: Roles {#roles}

When the database is seeded, roles are derived from the values present in [`~/config/roles.yml`](https://github.com/mastodon/mastodon/blob/main/config/roles.yml).

{{< page-ref page="entities/Role" >}}

The resultant [default roles](#default-roles) are `Owner`, `Admin`, and `Moderator`.

A role and its attributes can be created using [Add role](#add-role), present on the *Roles* (`/admin/roles`) page.

![](/assets/admin-roles-ui.png)

An existing role's attributes can be changed using the [edit role](#edit-role) feature.

## Source 18: admin_roles.md > Roles {#roles} > Add Role {#add-role}

Section: Roles {#roles} > Add Role {#add-role}

The `admin/roles/new` page allows for the creation of a custom role.

![](/assets/admin-roles-new-ui.png)

## Source 19: admin_roles.md > Roles {#roles} > Add Role {#add-role} > Input Fields {#add-role-input-fields}

Section: Roles {#roles} > Add Role {#add-role} > Input Fields {#add-role-input-fields}

{{< page-relref ref="entities/Role#name" caption="Name">}}

Duplicate role names can exist. They are discerned in the database by their `id`, which cannot be set from the web interface.

{{< page-relref ref="entities/Role#color" caption="Badge color">}}

## Source 20: admin_roles.md > Roles {#roles} > Add Role {#add-role} > Priority {#role-priority}

Section: Roles {#roles} > Add Role {#add-role} > Priority {#role-priority}

- Defaults to `0`
	- Cannot be > `999`
	- Can be any negative integer value
- Two roles can have the same priority value

> "Higher role decides conflict resolution in certain situations. Certain actions can only be performed on roles with a lower priority."

{{< page-relref ref="entities/Role#highlighted" caption="Display role as badge on user profiles">}}

{{< page-relref ref="entities/Role#permissions" caption="Permissions">}}

## Source 21: admin_roles.md > Roles {#roles} > Default roles {#default-roles} > Admin {#default-admin-role}

Section: Roles {#roles} > Default roles {#default-roles} > Admin {#default-admin-role}

A role that is assigned all **Moderation** and **Administration** permission flags.

The **DevOps** permission flag for this role is disabled, but can be enabled by an **Owner** (or a custom role with a higher priority value).

The role's *Name*, *Badge color*, and *Display badge* attributes can be changed.

The admin role has a priority of `100`.

## Source 22: admin_roles.md > Roles {#roles} > Default roles {#default-roles} > Base role (*Default permissions*) {#default-base-role}

Section: Roles {#roles} > Default roles {#default-roles} > Base role (*Default permissions*) {#default-base-role}

Affects all users, including users without an assigned role.

The only permission flag that can be altered for this role is **Invite Users**. Enabling this permission allows all users to send invitations.

The base role has a priority of `0`, and this value cannot be altered.

## Source 23: admin_roles.md > Roles {#roles} > Default roles {#default-roles} > Moderator {#default-moderator-role}

Section: Roles {#roles} > Default roles {#default-roles} > Moderator {#default-moderator-role}

A role that is assigned certain **Moderation** permission flags. These include...
- **View Dashboard**
- **View Audit Log**
- **Manage Users**
- **Manage Reports**
- **Manage Taxonomies**

The role's *Name*, *Badge color*, and *Display badge* attributes can be changed.

The moderator role has a priority of `10`.

## Source 24: admin_roles.md > Roles {#roles} > Default roles {#default-roles} > Owner {#default-owner-role}

Section: Roles {#roles} > Default roles {#default-roles} > Owner {#default-owner-role}

A role that is assigned the **Administrator** permission flag, bypassing all permissions. Users with the owner role have every [permission flag](/entities/Role/#permission-flags) enabled.

The role's *Name*, *Badge color*, and *Display badge* attributes can be changed. No permissions can be edited / revoked from this role.

The owner role has the highest [priority](#role-priority) of any role (`1000`). The owner can modify any other role attributes. No role can be created which supersedes the owner role, as [role priority](#role-priority) for new and existing roles must be <= `999`.

## Source 25: admin_roles.md > Roles {#roles} > Edit role {#edit-role}

Section: Roles {#roles} > Edit role {#edit-role}

![](/assets/admin-roles-edit-ui.png)

An existing role and its attributes can be edited using *Edit* in the role list. [Input fields](#add-role-input-fields) can be changed and saved, just as they can when creating a new role. The role can also be deleted using this form.

![](/assets/admin-roles-edit-role-ui.png)

A logged in user with permission to **Manage Roles** will always be able to see every role, but cannot modify roles that exceed or are equal to their assigned role's [priority](#role-priority).

## Source 26: instance_policy.rb:5 > instance_policy.rb:5

### code search hit (pattern: 'ManageFederation|manage_federation|federation_permission')
File: app/policies/instance_policy.rb:5
```
role.can?(:manage_federation)
```

## Source 27: notification_mailer.rb:90 > notification_mailer.rb:90

### code search hit (pattern: 'federation|domain|server|remote_server')
File: app/mailers/notification_mailer.rb:90
```
'List-ID' => "<#{@type}.#{@me.username}.#{Rails.configuration.x.local_domain}>",
```

## Source 28: spec_activitypub.md > Profile federation {#profile} > Supported activities for profiles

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

## Source 29: user_role.rb:24 > user_role.rb:24

### code search hit (pattern: 'ManageFederation|manage_federation|federation_permission')
File: app/models/user_role.rb:24
```
manage_federation: (1 << 5),
```

## Source 30: user_role.rb:67 > user_role.rb:67

### code search hit (pattern: 'ManageFederation|manage_federation|federation_permission')
File: app/models/user_role.rb:67
```
manage_federation
```
