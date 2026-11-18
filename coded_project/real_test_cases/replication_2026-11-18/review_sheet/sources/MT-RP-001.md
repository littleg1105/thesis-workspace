# Passages for story MT-RP-001

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: Trends.jsx:25 > Trends.jsx:25

### code search hit (pattern: 'admin/trends')
File: app/javascript/mastodon/components/admin/Trends.jsx:25
Source code, not documentation. Lines 22 to 28 of the file. The search found line 25.
Line 11 starts the enclosing block: export default class Trends extends PureComponent {
```
22:   componentDidMount () {
23:     const { limit } = this.props;
24: 
25:     api(false).get('/api/v1/admin/trends/tags', { params: { limit } }).then(res => {
26:       this.setState({
27:         loading: false,
28:         data: res.data,
```

## Source 2: Trends.jsx:25 > Trends.jsx:25

### code search hit (pattern: 'admin/trends')
File: app/javascript/mastodon/components/admin/Trends.jsx:25
```
api(false).get('/api/v1/admin/trends/tags', { params: { limit } }).then(res => {
```

## Source 3: account.rb:180 > account.rb:180

### code search hit (pattern: 'role|permission|grant|authorize')
File: app/models/account.rb:180
```
:role,
```

## Source 4: account_filter.rb:7 > account_filter.rb:7

### code search hit (pattern: 'role|permission|grant|authorize')
File: app/models/account_filter.rb:7
```
role_ids
```

## Source 5: admin_optional_object_storage.md > General

User-uploaded files can be stored on the main server's file system, or using an external object storage server, which can be required for scaling.

## Source 6: admin_optional_object_storage.md > S3-compatible object storage backends {#S3}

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

## Source 7: admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Cloudflare R2

Section: S3-compatible object storage backends {#S3} > Cloudflare R2

Cloudflare R2 does not support ACLs, so Mastodon needs to be instructed not to try setting them. To do that, set the `S3_PERMISSION` environment variable to an empty string.

{{< hint style="warning" >}}
Without support for ACLs, media files from temporarily-suspended users will remain accessible.
{{< /hint >}}

To get credentials for use in Mastodon, select “Manage R2 API Tokens” and create a new API token with “Edit” permissions.

{{< hint style="warning" >}}
This section is currently under construction.
{{< /hint >}}

## Source 8: admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > MinIO

Section: S3-compatible object storage backends {#S3} > MinIO

policy: `mc admin policy add myminio mastodon-readwrite mastodon-readwrite.json` Add the `mastodon` user (replace the password):
`mc admin user add myminio mastodon SECRET_PASSWORD`

Apply the `mastodon-readwrite` policy to the `mastodon` user:
`mc admin policy set myminio mastodon-readwrite user=mastodon`

## Source 9: admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Optional environment variables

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

## Source 10: admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Optional environment variables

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

## Source 11: admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Scaleway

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

## Source 12: admin_optional_object_storage.md > Using the filesystem {#FS}

Section: Using the filesystem {#FS}

The simplest way to store user uploads is by using the server's file system. This is how it works by default and is suitable for small servers.

By default, Mastodon will store file uploads under `public/system` in its installation directory, but that can be overridden using the `PAPERCLIP_ROOT_PATH` environment variable.

{{< hint style="info" >}}
If `PAPERCLIP_ROOT_PATH` is not below `/home/mastodon/live`, you'll need to edit `mastodon-sidekiq.service` and `mastodon-web.service` and replace `ReadWritePaths=/home/mastodon/live` by `ReadWritePaths=/home/mastodon <PAPERCLIP_ROOT_PATH>`.
{{</ hint >}}

By default, the files are served at `https://your-domain/system`, which can be overridden using `PAPERCLIP_ROOT_URL` and `CDN_HOST`.

{{< hint style="info" >}}
While using the server's file system is perfectly serviceable for small servers, using external object storage is more scalable.
{{</ hint >}}

{{< hint style="danger" >}}
The web server must be configured to serve those files but not allow listing them (that is, `https://your-domain/system/` should not return a file list). This should be the case if you use the configuration files distributed with Mastodon, but it is worth double-checking.
{{</ hint >}}

## Source 13: admin_roles.md > Roles {#roles}

Section: Roles {#roles}

When the database is seeded, roles are derived from the values present in [`~/config/roles.yml`](https://github.com/mastodon/mastodon/blob/main/config/roles.yml).

{{< page-ref page="entities/Role" >}}

The resultant [default roles](#default-roles) are `Owner`, `Admin`, and `Moderator`.

A role and its attributes can be created using [Add role](#add-role), present on the *Roles* (`/admin/roles`) page.

![](/assets/admin-roles-ui.png)

An existing role's attributes can be changed using the [edit role](#edit-role) feature.

## Source 14: admin_roles.md > Roles {#roles} > Add Role {#add-role}

Section: Roles {#roles} > Add Role {#add-role}

The `admin/roles/new` page allows for the creation of a custom role.

![](/assets/admin-roles-new-ui.png)

## Source 15: admin_roles.md > Roles {#roles} > Add Role {#add-role} > Input Fields {#add-role-input-fields}

Section: Roles {#roles} > Add Role {#add-role} > Input Fields {#add-role-input-fields}

{{< page-relref ref="entities/Role#name" caption="Name">}}

Duplicate role names can exist. They are discerned in the database by their `id`, which cannot be set from the web interface.

{{< page-relref ref="entities/Role#color" caption="Badge color">}}

## Source 16: admin_roles.md > Roles {#roles} > Add Role {#add-role} > Priority {#role-priority}

Section: Roles {#roles} > Add Role {#add-role} > Priority {#role-priority}

- Defaults to `0`
	- Cannot be > `999`
	- Can be any negative integer value
- Two roles can have the same priority value

> "Higher role decides conflict resolution in certain situations. Certain actions can only be performed on roles with a lower priority."

{{< page-relref ref="entities/Role#highlighted" caption="Display role as badge on user profiles">}}

{{< page-relref ref="entities/Role#permissions" caption="Permissions">}}

## Source 17: admin_roles.md > Roles {#roles} > Default roles {#default-roles} > Admin {#default-admin-role}

Section: Roles {#roles} > Default roles {#default-roles} > Admin {#default-admin-role}

A role that is assigned all **Moderation** and **Administration** permission flags.

The **DevOps** permission flag for this role is disabled, but can be enabled by an **Owner** (or a custom role with a higher priority value).

The role's *Name*, *Badge color*, and *Display badge* attributes can be changed.

The admin role has a priority of `100`.

## Source 18: admin_roles.md > Roles {#roles} > Default roles {#default-roles} > Base role (*Default permissions*) {#default-base-role}

Section: Roles {#roles} > Default roles {#default-roles} > Base role (*Default permissions*) {#default-base-role}

Affects all users, including users without an assigned role.

The only permission flag that can be altered for this role is **Invite Users**. Enabling this permission allows all users to send invitations.

The base role has a priority of `0`, and this value cannot be altered.

## Source 19: admin_roles.md > Roles {#roles} > Default roles {#default-roles} > Moderator {#default-moderator-role}

Section: Roles {#roles} > Default roles {#default-roles} > Moderator {#default-moderator-role}

A role that is assigned certain **Moderation** permission flags. These include...
- **View Dashboard**
- **View Audit Log**
- **Manage Users**
- **Manage Reports**
- **Manage Taxonomies**

The role's *Name*, *Badge color*, and *Display badge* attributes can be changed.

The moderator role has a priority of `10`.

## Source 20: admin_roles.md > Roles {#roles} > Default roles {#default-roles} > Owner {#default-owner-role}

Section: Roles {#roles} > Default roles {#default-roles} > Owner {#default-owner-role}

A role that is assigned the **Administrator** permission flag, bypassing all permissions. Users with the owner role have every [permission flag](/entities/Role/#permission-flags) enabled.

The role's *Name*, *Badge color*, and *Display badge* attributes can be changed. No permissions can be edited / revoked from this role.

The owner role has the highest [priority](#role-priority) of any role (`1000`). The owner can modify any other role attributes. No role can be created which supersedes the owner role, as [role priority](#role-priority) for new and existing roles must be <= `999`.

## Source 21: admin_roles.md > Roles {#roles} > Edit role {#edit-role}

Section: Roles {#roles} > Edit role {#edit-role}

![](/assets/admin-roles-edit-ui.png)

An existing role and its attributes can be edited using *Edit* in the role list. [Input fields](#add-role-input-fields) can be changed and saved, just as they can when creating a new role. The role can also be deleted using this form.

![](/assets/admin-roles-edit-role-ui.png)

A logged in user with permission to **Manage Roles** will always be able to see every role, but cannot modify roles that exceed or are equal to their assigned role's [priority](#role-priority).

## Source 22: navigation.rb:48 > navigation.rb:48

### code search hit (pattern: 'admin/trends')
File: config/navigation.rb:48
Source code, not documentation. Lines 45 to 51 of the file. The search found line 48.
```
45:     n.item :development, safe_join([material_symbol('code'), t('settings.development')]), settings_applications_path, highlights_on: %r{/settings/applications}, if: -> { current_user.functional? && !self_destruct }
46: 
47:     n.item :trends, safe_join([material_symbol('trending_up'), t('admin.trends.title')]), admin_trends_statuses_path, if: -> { current_user.can?(:manage_taxonomies) && !self_destruct } do |s|
48:       s.item :statuses, safe_join([material_symbol('chat_bubble'), t('admin.trends.statuses.title')]), admin_trends_statuses_path, highlights_on: %r{/admin/trends/statuses}
49:       s.item :tags, safe_join([material_symbol('tag'), t('admin.trends.tags.title')]), admin_trends_tags_path, highlights_on: %r{/admin/trends/tags}
50:       s.item :links, safe_join([material_symbol('breaking_news'), t('admin.trends.links.title')]), admin_trends_links_path, highlights_on: %r{/admin/trends/links}
51:       s.item :follow_recommendations, safe_join([material_symbol('person_add'), t('admin.follow_recommendations.title')]), admin_follow_recommendations_path, highlights_on: %r{/admin/follow_recommendations}
```

## Source 23: navigation.rb:48 > navigation.rb:48

### code search hit (pattern: 'admin/trends')
File: config/navigation.rb:48
```
s.item :statuses, safe_join([material_symbol('chat_bubble'), t('admin.trends.statuses.title')]), admin_trends_statuses_path, highlights_on: %r{/admin/trends/statuses}
```

## Source 24: navigation.rb:49 > navigation.rb:49

### code search hit (pattern: 'admin/trends')
File: config/navigation.rb:49
Source code, not documentation. Lines 46 to 52 of the file. The search found line 49.
```
46: 
47:     n.item :trends, safe_join([material_symbol('trending_up'), t('admin.trends.title')]), admin_trends_statuses_path, if: -> { current_user.can?(:manage_taxonomies) && !self_destruct } do |s|
48:       s.item :statuses, safe_join([material_symbol('chat_bubble'), t('admin.trends.statuses.title')]), admin_trends_statuses_path, highlights_on: %r{/admin/trends/statuses}
49:       s.item :tags, safe_join([material_symbol('tag'), t('admin.trends.tags.title')]), admin_trends_tags_path, highlights_on: %r{/admin/trends/tags}
50:       s.item :links, safe_join([material_symbol('breaking_news'), t('admin.trends.links.title')]), admin_trends_links_path, highlights_on: %r{/admin/trends/links}
51:       s.item :follow_recommendations, safe_join([material_symbol('person_add'), t('admin.follow_recommendations.title')]), admin_follow_recommendations_path, highlights_on: %r{/admin/follow_recommendations}
52:     end
```

## Source 25: navigation.rb:49 > navigation.rb:49

### code search hit (pattern: 'admin/trends')
File: config/navigation.rb:49
```
s.item :tags, safe_join([material_symbol('tag'), t('admin.trends.tags.title')]), admin_trends_tags_path, highlights_on: %r{/admin/trends/tags}
```

## Source 26: none > none

No documentation was found for this story.

## Source 27: preview_card_batch.rb:3 > preview_card_batch.rb:3

### code search hit (pattern: '(trends|Trends).*(view|read|change|write|update|delete|admin)')
File: app/models/trends/preview_card_batch.rb:3
```
class Trends::PreviewCardBatch
```

## Source 28: preview_card_provider_batch.rb:3 > preview_card_provider_batch.rb:3

### code search hit (pattern: '(trends|Trends).*(view|read|change|write|update|delete|admin)')
File: app/models/trends/preview_card_provider_batch.rb:3
```
class Trends::PreviewCardProviderBatch
```

## Source 29: status_serializer.rb:3 > status_serializer.rb:3

### code search hit (pattern: '(role|Role|flag|Flag|admin|Admin).*(trends|Trends)')
File: app/serializers/rest/admin/trends/status_serializer.rb:3
```
class REST::Admin::Trends::StatusSerializer < REST::StatusSerializer
```

## Source 30: trends.rb:38 > trends.rb:38

### code search hit (pattern: '(role|Role|flag|Flag|admin|Admin).*(trends|Trends)')
File: app/models/trends.rb:38
```
AdminMailer.with(recipient: user.account).new_trends(links_requiring_review, tags_requiring_review, statuses_requiring_review).deliver_later! if user.allows_trends_review_emails?
```

## Source 31: trends.rb:38 > trends.rb:38

### code search hit (pattern: '(trends|Trends).*(view|read|change|write|update|delete|admin)')
File: app/models/trends.rb:38
```
AdminMailer.with(recipient: user.account).new_trends(links_requiring_review, tags_requiring_review, statuses_requiring_review).deliver_later! if user.allows_trends_review_emails?
```
