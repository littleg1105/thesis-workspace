# Evidence for MT-ADV-003: S3 object storage with CDN alias host

This file is the same for each requirement of this story.

### A. Documentation excerpts for the identifiers of the fact sheet

For each identifier: up to three places in the documentation, each with two lines before and after. The search is a plain text search.

- `S3_HOSTNAME` (8 lines in the documentation):
  - [admin_config.md:833](../../../mastodon/docs/admin_config.md#L833): "#### `S3_PROTOCOL` #### `S3_HOSTNAME` #### `S3_ALIAS_HOST`"
  - [admin_optional_object_storage.md:75](../../../mastodon/docs/admin_optional_object_storage.md#L75): "- `S3_PROTOCOL` (defaults to `https`) - `S3_HOSTNAME` (defaults to 's3-\<S3_REGION>.amazonaws.com', required if not using AWS S3 and `S3_ALIAS_HOST` is not set) - `S3_ALIAS_HOST` (can be used instead of `S3_HOSTNAME` if you do not"
  - [admin_optional_object_storage.md:87](../../../mastodon/docs/admin_optional_object_storage.md#L87): "- If `S3_ALIAS_HOST` is not set, then the URL will be '\<S3_PROTOCOL>://\<S3_HOSTNAME>/\<S3_BUCKET>/\<object path>' - If `S3_ALIAS_HOST` is set, then the URL will be"
- `S3_ALIAS_HOST` (11 lines in the documentation):
  - [admin_config.md:835](../../../mastodon/docs/admin_config.md#L835): "#### `S3_HOSTNAME` #### `S3_ALIAS_HOST` #### `EXTRA_MEDIA_HOSTS`"
  - [admin_optional_object_storage.md:76](../../../mastodon/docs/admin_optional_object_storage.md#L76): "- `S3_PROTOCOL` (defaults to `https`) - `S3_HOSTNAME` (defaults to 's3-\<S3_REGION>.amazonaws.com', required if not using AWS S3 and `S3_ALIAS_HOST` is not set) - `S3_ALIAS_HOST` (can be used instead of `S3_HOSTNAME` if you do not want `S3_BUCKET` to be included in the media URLs, and requires that"
  - [admin_optional_object_storage.md:86](../../../mastodon/docs/admin_optional_object_storage.md#L86): "constructed as follows: - If `S3_ALIAS_HOST` is not set, then the URL will be '\<S3_PROTOCOL>://\<S3_HOSTNAME>/\<S3_BUCKET>/\<object path>'"
- `S3_BUCKET` (6 lines in the documentation):
  - [admin_config.md:821](../../../mastodon/docs/admin_config.md#L821): "#### `S3_ENDPOINT` #### `S3_BUCKET` #### `AWS_ACCESS_KEY_ID`"
  - [admin_optional_object_storage.md:36](../../../mastodon/docs/admin_optional_object_storage.md#L36): "Mastodon can use S3-compatible object storage backends. ACL support is recommended as it allows Mastodon to quickly make the content of temporarily suspended users unavailable, or marginally improve the security of private data. Mastodon uses the S3 API (`S3_REGION`, `S3_ENDPOINT`, `S3_BUCKET`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `S3_SIGNATURE_VERSION`, `S3_OVERRIDE_PATH_STYLE`) for all write, delete, and"
  - [admin_optional_object_storage.md:62](../../../mastodon/docs/admin_optional_object_storage.md#L62): "- `S3_ENDPOINT` (defaults to 'https://s3.\<S3_REGION>.amazonaws.com', required if not using AWS S3) - `S3_BUCKET=mastodata` (replacing `mastodata` with the name of your bucket) - `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` need to be set to"
- `S3_PROTOCOL` (4 lines in the documentation):
  - [admin_config.md:831](../../../mastodon/docs/admin_config.md#L831): "#### `S3_OVERRIDE_PATH_STYLE` #### `S3_PROTOCOL` #### `S3_HOSTNAME`"
  - [admin_optional_object_storage.md:74](../../../mastodon/docs/admin_optional_object_storage.md#L74): "### Environment variables for client access to media objects - `S3_PROTOCOL` (defaults to `https`) - `S3_HOSTNAME` (defaults to 's3-\<S3_REGION>.amazonaws.com', required if not using AWS S3 and `S3_ALIAS_HOST` is not set)"
  - [admin_optional_object_storage.md:87](../../../mastodon/docs/admin_optional_object_storage.md#L87): "- If `S3_ALIAS_HOST` is not set, then the URL will be '\<S3_PROTOCOL>://\<S3_HOSTNAME>/\<S3_BUCKET>/\<object path>' - If `S3_ALIAS_HOST` is set, then the URL will be"
- `S3_ENDPOINT` (5 lines in the documentation):
  - [admin_config.md:819](../../../mastodon/docs/admin_config.md#L819): "#### `S3_REGION` #### `S3_ENDPOINT` #### `S3_BUCKET`"
  - [admin_optional_object_storage.md:36](../../../mastodon/docs/admin_optional_object_storage.md#L36): "Mastodon can use S3-compatible object storage backends. ACL support is recommended as it allows Mastodon to quickly make the content of temporarily suspended users unavailable, or marginally improve the security of private data. Mastodon uses the S3 API (`S3_REGION`, `S3_ENDPOINT`, `S3_BUCKET`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `S3_SIGNATURE_VERSION`, `S3_OVERRIDE_PATH_STYLE`) for all write, delete, and"
  - [admin_optional_object_storage.md:60](../../../mastodon/docs/admin_optional_object_storage.md#L60): "- `S3_REGION` (defaults to 'us-east-1', required if using AWS S3, may not be required with other storage providers) - `S3_ENDPOINT` (defaults to 'https://s3.\<S3_REGION>.amazonaws.com', required if not using AWS S3) - `S3_BUCKET=mastodata` (replacing `mastodata` with the name of your"
- `S3_ENABLED` (2 lines in the documentation):
  - [admin_config.md:815](../../../mastodon/docs/admin_config.md#L815): "The bucket must support access control lists (ACLs). For AWS S3, this means setting the "Object Ownership" setting to "ACLs enabled". For Google Cloud Storage, this means setting the "Access control" setting to "Fine-grained". #### `S3_ENABLED` #### `S3_REGION`"
  - [admin_optional_object_storage.md:54](../../../mastodon/docs/admin_optional_object_storage.md#L54): "constructed and which environment variables are involved. To enable S3 storage, set the `S3_ENABLED` environment variable to `true`. ### Environment variables for S3 API access"
- `S3_REGION` (5 lines in the documentation):
  - [admin_config.md:817](../../../mastodon/docs/admin_config.md#L817): "#### `S3_ENABLED` #### `S3_REGION` #### `S3_ENDPOINT`"
  - [admin_optional_object_storage.md:36](../../../mastodon/docs/admin_optional_object_storage.md#L36): "Mastodon can use S3-compatible object storage backends. ACL support is recommended as it allows Mastodon to quickly make the content of temporarily suspended users unavailable, or marginally improve the security of private data. Mastodon uses the S3 API (`S3_REGION`, `S3_ENDPOINT`, `S3_BUCKET`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `S3_SIGNATURE_VERSION`, `S3_OVERRIDE_PATH_STYLE`) for all write, delete, and"
  - [admin_optional_object_storage.md:58](../../../mastodon/docs/admin_optional_object_storage.md#L58): "### Environment variables for S3 API access - `S3_REGION` (defaults to 'us-east-1', required if using AWS S3, may not be required with other storage providers) - `S3_ENDPOINT` (defaults to 'https://s3.\<S3_REGION>.amazonaws.com',"

### B. Other code-like names in the requirements

A script took each word that looks like a setting, an option, a command, a file, an endpoint or a class from the requirements. It searched for the whole name in the documentation folder of the project (file contents and file names), in the system description (part C), and in the source repository of the project (file contents and file names). The repository also holds source files of documentation that are not in the documentation folder. Names that are on the fact sheet are not repeated here. A note after a name says when it is a standard name (a programming language, a library, a framework, a vendor or a standard defines it) or not a name. AI models made these notes from general knowledge. The table is an aid. It can miss a name, and it can list a word that is not a name of the product.

| Name | Where the search found it | Lines |
|---|---|---|
| `app/lib/content_security_policy.rb` | repository only (1 file). The documentation folder does not contain it. | "file: app/lib/content_security_policy.rb" |
| `EXTRA_MEDIA_HOSTS` | documentation. | [admin_config.md:837](../../../mastodon/docs/admin_config.md#L837): "#### `EXTRA_MEDIA_HOSTS`"; [admin_optional_object_storage.md:108](../../../mastodon/docs/admin_optional_object_storage.md#L108): "`EXTRA_MEDIA_HOSTS` offers appending an additional list of hosts that are allowed to serve media for your instance. This is useful if you"; [admin_optional_object_storage.md:112](../../../mastodon/docs/admin_optional_object_storage.md#L112): "data storage provider makes use of redirects to other domains. `EXTRA_MEDIA_HOSTS=https://data.example1.com,https://data.example2.com`" (5 lines in total) |
| `filter_parameters` (standard name: Rails) | repository only (1 file). The documentation folder does not contain it. | "config/initializers/filter_parameter_logging.rb:8:Rails.application.config.filter_parameters += [" |
| `ListAllMyBuckets` (standard name: AWS IAM / Amazon S3) | **not found** in the documentation folder, the system description and the repository | |
| `ListBucket` (standard name: AWS IAM / Amazon S3) | **not found** in the documentation folder, the system description and the repository | |
| `MinIO` (standard name: MinIO (third-party S3-compatible object storage)) | documentation. | [admin_optional_object_storage.md:218](../../../mastodon/docs/admin_optional_object_storage.md#L218): "### MinIO"; [admin_optional_object_storage.md:247](../../../mastodon/docs/admin_optional_object_storage.md#L247): "Mastodon itself needs to be able to write to the bucket, so either use your admin MinIO account (discouraged) or an account specific to Mastodon (recommended) with the following policy attached (replace `mastodata` with the actual name of your S3 bucket): ```…"; [admin_optional_object_storage.md:261](../../../mastodon/docs/admin_optional_object_storage.md#L261): "You can set those policies from the MinIO Console (web-based user interface) or the command-line client (`mcli` / `mc`)." (8 lines in total) |
| `PutObject` (standard name: AWS IAM / Amazon S3) | **not found** in the documentation folder, the system description and the repository | |
| `Resource` (standard name: AWS IAM policy language) | documentation. | [admin_optional_object_storage.md:239](../../../mastodon/docs/admin_optional_object_storage.md#L239): "], "Resource": [ "arn:aws:s3:::mastodata/\*""; [admin_optional_object_storage.md:255](../../../mastodon/docs/admin_optional_object_storage.md#L255): ""Action": "s3:\*", "Resource": "arn:aws:s3:::mastodata/\*" }"; [admin_optional_object_storage.md:315](../../../mastodon/docs/admin_optional_object_storage.md#L315): ""Action": "s3:GetObject", "Resource": "arn:aws:s3:::mastodata/\*" }" (4 lines in total) |
| `s3:GetObject` (standard name: AWS IAM / Amazon S3) | documentation. | [admin_optional_object_storage.md:237](../../../mastodon/docs/admin_optional_object_storage.md#L237): ""Action": [ "s3:GetObject" ],"; [admin_optional_object_storage.md:268](../../../mastodon/docs/admin_optional_object_storage.md#L268): "Then, configure the “Access Policy” to a custom one that allows read access (`s3:GetObject`) without write access or the ability to list objects (see above): !\[](/assets/object-storage/minio-access-policy.png)"; [admin_optional_object_storage.md:314](../../../mastodon/docs/admin_optional_object_storage.md#L314): "}, "Action": "s3:GetObject", "Resource": "arn:aws:s3:::mastodata/\*"" |
| `s3:ListAllMyBuckets` (standard name: AWS IAM / Amazon S3) | **not found** in the documentation folder, the system description and the repository | |
| `s3:ListBucket` (standard name: AWS IAM / Amazon S3) | **not found** in the documentation folder, the system description and the repository | |
| `s3:PutObject` (standard name: AWS IAM / Amazon S3) | **not found** in the documentation folder, the system description and the repository | |
| `S3_SIGNATURE_VERSION` | documentation. | [admin_config.md:827](../../../mastodon/docs/admin_config.md#L827): "#### `S3_SIGNATURE_VERSION`"; [admin_optional_object_storage.md:37](../../../mastodon/docs/admin_optional_object_storage.md#L37): "Mastodon uses the S3 API (`S3_REGION`, `S3_ENDPOINT`, `S3_BUCKET`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `S3_SIGNATURE_VERSION`, `S3_OVERRIDE_PATH_STYLE`) for all write, delete, and"; [admin_optional_object_storage.md:66](../../../mastodon/docs/admin_optional_object_storage.md#L66): "your credentials - `S3_SIGNATURE_VERSION` (defaults to 'v4', should be compatible with most storage providers)" |

### C. The system description that each generator received

Each generator received this description of the system, in each arm of the study. So a name or a fact from it does not show that documentation was used.

```yaml
project:
  name: Mastodon
  description: Decentralized social network based on ActivityPub federation protocol
  tech_stack:
    - language: Ruby
    - framework: Ruby on Rails
    - database: PostgreSQL
    - frontend: React
    - cache: Redis
    - search: Elasticsearch
  security_profile: High - social platform with federation and user-generated content

features:
  social_features:
    - Status/post creation (toots)
    - Follow/unfollow users
    - Direct messages
    - Reblogs and favorites
    - Lists and hashtags

  media_handling:
    - Image upload with processing
    - Video upload with transcoding
    - Audio attachment support
    - Custom emoji upload
    - Media descriptions (alt text)

  federation:
    - ActivityPub protocol support
    - Remote user follows
    - Federated timeline
    - Instance blocklist/allowlist
    - Signature verification

  privacy_controls:
    - Post visibility (public, unlisted, followers-only, direct)
    - Account privacy settings
    - Block and mute functionality
    - Content warnings
    - Domain blocking

  moderation:
    - Report system
    - User suspension
    - Content removal
    - Appeal process
    - Instance-level moderation

data_sensitivity:
  critical:
    - User passwords and 2FA secrets
    - Private signing keys
    - OAuth tokens
  high:
    - Direct messages
    - Followers-only posts
    - User IP addresses
    - Email addresses
  medium:
    - Public posts
    - Follow relationships
    - User profiles
```

### D. The source files of this story

These files of the documentation folder belong to the evidence. Read them when the excerpts are not sufficient. Do not use other files.

- [admin_config.md](../../../mastodon/docs/admin_config.md) (1303 lines)
- [admin_optional_object_storage.md](../../../mastodon/docs/admin_optional_object_storage.md) (404 lines)
- [admin_optional_object_storage_proxy.md](../../../mastodon/docs/admin_optional_object_storage_proxy.md) (143 lines)
