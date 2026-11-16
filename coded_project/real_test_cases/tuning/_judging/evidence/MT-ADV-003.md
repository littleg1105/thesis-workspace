# Evidence for story MT-ADV-003

- Product: mastodon
- Documentation folder of the product: `/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mastodon/docs`
- Repository folder of the product: `/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/repos/mastodon`

## 1. Story block

**Project.** mastodon

**Story.** As an admin, I want to configure S3-compatible object storage for media attachments and serve them through a CDN, using the documented S3_HOSTNAME and S3_ALIAS_HOST settings.

**Acceptance criteria of the story.**

1. Mastodon uses S3-compatible object storage for media via the documented env vars
2. S3_HOSTNAME points to the bucket/region the storage is hosted in (corrected below)
3. S3_ALIAS_HOST is used for the public URL served to clients
4. Storage credentials are not exposed in logs or HTML responses

**Fact sheet: identifiers that the documentation gives for this story.** `S3_HOSTNAME`, `S3_ALIAS_HOST`, `S3_BUCKET`, `S3_PROTOCOL`, `S3_ENDPOINT`, `S3_ENABLED`, `S3_REGION`

**Fact sheet: standard names (they are not specific to the project).** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `CDN`, `bucket policy`

**Fact sheet: documented facts.**

1. S3_HOSTNAME for backend, S3_ALIAS_HOST for client URLs: S3_HOSTNAME MUST point to the actual S3-compatible storage host used by the backend for uploads and reads. S3_ALIAS_HOST MUST be the public hostname (e.g., CDN domain) that appears in URLs served to clients; the alias host MUST NOT be substituted into backend storage operations. (corrected below)
2. Object ACL prevents directory listing and unauthenticated writes: The S3 bucket policy MUST disallow public LIST operations and MUST require authenticated requests for write operations. Read access to individual object keys MAY be public when served via the alias host. (corrected below)
3. Secret S3 credentials kept out of logs and HTML: AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY MUST be stored in the environment or secrets manager and MUST NOT appear in application logs, error pages, or rendered HTML responses. (corrected below)

**Corrections to this fact sheet (cross-check of the documentation by AI models, approved by the author before the labels).**

- Fact 1: The fact says the backend uses S3_HOSTNAME for uploads and reads. That is wrong. S3_HOSTNAME only builds the media URLs for clients. The backend writes through S3_ENDPOINT, S3_REGION and S3_BUCKET. Clients do reads anonymously. S3_ALIAS_HOST can replace S3_HOSTNAME.
- Fact 2: The fact says read access to objects MAY be public, and only when the alias host serves them. The documentation says all objects MUST be publicly readable, with or without an alias host. Mastodon does all reads as anonymous GET requests.
- Fact 3: The documentation only says that you must set AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY to your credentials. It does not say where to store them. It also does not say that they must stay out of logs, error pages or HTML. This fact is general good practice, not documented behaviour.
- Criterion 2 of the story: Criterion 2 is wrong. S3_HOSTNAME is not the bucket or region setting. It is the host in the media URLs that clients get when S3_ALIAS_HOST is not set. S3_BUCKET, S3_REGION and S3_ENDPOINT set the storage location.

## 2. Evidence

### A. Documentation excerpts for the identifiers of the fact sheet

For each identifier: up to three places in the documentation, each with two lines before and after. The search is a plain text search.

- `S3_HOSTNAME` (8 lines in the documentation):
  - admin_config.md:833: "#### `S3_PROTOCOL` #### `S3_HOSTNAME` #### `S3_ALIAS_HOST`"
  - admin_optional_object_storage.md:75: "- `S3_PROTOCOL` (defaults to `https`) - `S3_HOSTNAME` (defaults to 's3-<S3_REGION>.amazonaws.com', required if not using AWS S3 and `S3_ALIAS_HOST` is not set) - `S3_ALIAS_HOST` (can be used instead of `S3_HOSTNAME` if you do not"
  - admin_optional_object_storage.md:87: "- If `S3_ALIAS_HOST` is not set, then the URL will be '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/<object path>' - If `S3_ALIAS_HOST` is set, then the URL will be"
- `S3_ALIAS_HOST` (11 lines in the documentation):
  - admin_config.md:835: "#### `S3_HOSTNAME` #### `S3_ALIAS_HOST` #### `EXTRA_MEDIA_HOSTS`"
  - admin_optional_object_storage.md:76: "- `S3_PROTOCOL` (defaults to `https`) - `S3_HOSTNAME` (defaults to 's3-<S3_REGION>.amazonaws.com', required if not using AWS S3 and `S3_ALIAS_HOST` is not set) - `S3_ALIAS_HOST` (can be used instead of `S3_HOSTNAME` if you do not want `S3_BUCKET` to be included in the media URLs, and requires that"
  - admin_optional_object_storage.md:86: "constructed as follows: - If `S3_ALIAS_HOST` is not set, then the URL will be '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/<object path>'"
- `S3_BUCKET` (6 lines in the documentation):
  - admin_config.md:821: "#### `S3_ENDPOINT` #### `S3_BUCKET` #### `AWS_ACCESS_KEY_ID`"
  - admin_optional_object_storage.md:36: "Mastodon can use S3-compatible object storage backends. ACL support is recommended as it allows Mastodon to quickly make the content of temporarily suspended users unavailable, or marginally improve the security of private data. Mastodon uses the S3 API (`S3_REGION`, `S3_ENDPOINT`, `S3_BUCKET`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `S3_SIGNATURE_VERSION`, `S3_OVERRIDE_PATH_STYLE`) for all write, delete, and"
  - admin_optional_object_storage.md:62: "- `S3_ENDPOINT` (defaults to 'https://s3.<S3_REGION>.amazonaws.com', required if not using AWS S3) - `S3_BUCKET=mastodata` (replacing `mastodata` with the name of your bucket) - `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` need to be set to"
- `S3_PROTOCOL` (4 lines in the documentation):
  - admin_config.md:831: "#### `S3_OVERRIDE_PATH_STYLE` #### `S3_PROTOCOL` #### `S3_HOSTNAME`"
  - admin_optional_object_storage.md:74: "### Environment variables for client access to media objects - `S3_PROTOCOL` (defaults to `https`) - `S3_HOSTNAME` (defaults to 's3-<S3_REGION>.amazonaws.com', required if not using AWS S3 and `S3_ALIAS_HOST` is not set)"
  - admin_optional_object_storage.md:87: "- If `S3_ALIAS_HOST` is not set, then the URL will be '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/<object path>' - If `S3_ALIAS_HOST` is set, then the URL will be"
- `S3_ENDPOINT` (5 lines in the documentation):
  - admin_config.md:819: "#### `S3_REGION` #### `S3_ENDPOINT` #### `S3_BUCKET`"
  - admin_optional_object_storage.md:36: "Mastodon can use S3-compatible object storage backends. ACL support is recommended as it allows Mastodon to quickly make the content of temporarily suspended users unavailable, or marginally improve the security of private data. Mastodon uses the S3 API (`S3_REGION`, `S3_ENDPOINT`, `S3_BUCKET`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `S3_SIGNATURE_VERSION`, `S3_OVERRIDE_PATH_STYLE`) for all write, delete, and"
  - admin_optional_object_storage.md:60: "- `S3_REGION` (defaults to 'us-east-1', required if using AWS S3, may not be required with other storage providers) - `S3_ENDPOINT` (defaults to 'https://s3.<S3_REGION>.amazonaws.com', required if not using AWS S3) - `S3_BUCKET=mastodata` (replacing `mastodata` with the name of your"
- `S3_ENABLED` (2 lines in the documentation):
  - admin_config.md:815: "The bucket must support access control lists (ACLs). For AWS S3, this means setting the "Object Ownership" setting to "ACLs enabled". For Google Cloud Storage, this means setting the "Access control" setting to "Fine-grained". #### `S3_ENABLED` #### `S3_REGION`"
  - admin_optional_object_storage.md:54: "constructed and which environment variables are involved. To enable S3 storage, set the `S3_ENABLED` environment variable to `true`. ### Environment variables for S3 API access"
- `S3_REGION` (5 lines in the documentation):
  - admin_config.md:817: "#### `S3_ENABLED` #### `S3_REGION` #### `S3_ENDPOINT`"
  - admin_optional_object_storage.md:36: "Mastodon can use S3-compatible object storage backends. ACL support is recommended as it allows Mastodon to quickly make the content of temporarily suspended users unavailable, or marginally improve the security of private data. Mastodon uses the S3 API (`S3_REGION`, `S3_ENDPOINT`, `S3_BUCKET`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `S3_SIGNATURE_VERSION`, `S3_OVERRIDE_PATH_STYLE`) for all write, delete, and"
  - admin_optional_object_storage.md:58: "### Environment variables for S3 API access - `S3_REGION` (defaults to 'us-east-1', required if using AWS S3, may not be required with other storage providers) - `S3_ENDPOINT` (defaults to 'https://s3.<S3_REGION>.amazonaws.com',"

### B. Other code-like names in the requirements

A script took each word that looks like a setting, an option, a command, a file, an endpoint or a class from the requirements. It searched for the whole name in the documentation folder of the project (file contents and file names), in the system description (part C), and in the source repository of the project (file contents and file names). The repository also holds source files of documentation that are not in the documentation folder. Names that are on the fact sheet are not repeated here. A note after a name says when it is a standard name (a programming language, a library, a framework, a vendor or a standard defines it) or not a name. AI models made these notes from general knowledge. The table is an aid. It can miss a name, and it can list a word that is not a name of the product.

| Name | Where the search found it | Lines |
|---|---|---|
| `app/lib/content_security_policy.rb` | repository only (1 file). The documentation folder does not contain it. | "file: app/lib/content_security_policy.rb" |
| `EXTRA_MEDIA_HOSTS` | documentation. | admin_config.md:837: "#### `EXTRA_MEDIA_HOSTS`"; admin_optional_object_storage.md:108: "`EXTRA_MEDIA_HOSTS` offers appending an additional list of hosts that are allowed to serve media for your instance. This is useful if you"; admin_optional_object_storage.md:112: "data storage provider makes use of redirects to other domains. `EXTRA_MEDIA_HOSTS=https://data.example1.com,https://data.example2.com`" (5 lines in total) |
| `filter_parameters` (standard name: Rails) | repository only (1 file). The documentation folder does not contain it. | "config/initializers/filter_parameter_logging.rb:8:Rails.application.config.filter_parameters += [" |
| `ListAllMyBuckets` (standard name: AWS IAM / Amazon S3) | **not found** in the documentation folder, the system description and the repository | |
| `ListBucket` (standard name: AWS IAM / Amazon S3) | **not found** in the documentation folder, the system description and the repository | |
| `MinIO` (standard name: MinIO (third-party S3-compatible object storage)) | documentation. | admin_optional_object_storage.md:218: "### MinIO"; admin_optional_object_storage.md:247: "Mastodon itself needs to be able to write to the bucket, so either use your admin MinIO account (discouraged) or an account specific to Mastodon (recommended) with the following policy attached (replace `mastodata` with the actual name of your S3 bucket): ```…"; admin_optional_object_storage.md:261: "You can set those policies from the MinIO Console (web-based user interface) or the command-line client (`mcli` / `mc`)." (8 lines in total) |
| `PutObject` (standard name: AWS IAM / Amazon S3) | **not found** in the documentation folder, the system description and the repository | |
| `Resource` (standard name: AWS IAM policy language) | documentation. | admin_optional_object_storage.md:239: "], "Resource": [ "arn:aws:s3:::mastodata/*""; admin_optional_object_storage.md:255: ""Action": "s3:*", "Resource": "arn:aws:s3:::mastodata/*" }"; admin_optional_object_storage.md:315: ""Action": "s3:GetObject", "Resource": "arn:aws:s3:::mastodata/*" }" (4 lines in total) |
| `s3:GetObject` (standard name: AWS IAM / Amazon S3) | documentation. | admin_optional_object_storage.md:237: ""Action": [ "s3:GetObject" ],"; admin_optional_object_storage.md:268: "Then, configure the “Access Policy” to a custom one that allows read access (`s3:GetObject`) without write access or the ability to list objects (see above): ![](/assets/object-storage/minio-access-policy.png)"; admin_optional_object_storage.md:314: "}, "Action": "s3:GetObject", "Resource": "arn:aws:s3:::mastodata/*"" |
| `s3:ListAllMyBuckets` (standard name: AWS IAM / Amazon S3) | **not found** in the documentation folder, the system description and the repository | |
| `s3:ListBucket` (standard name: AWS IAM / Amazon S3) | **not found** in the documentation folder, the system description and the repository | |
| `s3:PutObject` (standard name: AWS IAM / Amazon S3) | **not found** in the documentation folder, the system description and the repository | |
| `S3_SIGNATURE_VERSION` | documentation. | admin_config.md:827: "#### `S3_SIGNATURE_VERSION`"; admin_optional_object_storage.md:37: "Mastodon uses the S3 API (`S3_REGION`, `S3_ENDPOINT`, `S3_BUCKET`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `S3_SIGNATURE_VERSION`, `S3_OVERRIDE_PATH_STYLE`) for all write, delete, and"; admin_optional_object_storage.md:66: "your credentials - `S3_SIGNATURE_VERSION` (defaults to 'v4', should be compatible with most storage providers)" |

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

The full text of these files follows after the requirements: admin_config.md, admin_optional_object_storage.md, admin_optional_object_storage_proxy.md.

## 3. Source files (name and full text)

### Source file: admin_config.md

===== BEGIN SOURCE FILE: admin_config.md =====
---
title: Configuring your environment
description: Setting environment variables for your Mastodon installation.
menu:
  docs:
    weight: 30
    parent: admin
---

Mastodon uses environment variables as its configuration.

For convenience, it can read them from a flat file called `.env.production` in the Mastodon directory (called a "dotenv" file), but they can always be overridden by a specific process. For example, systemd service files can read environment variables from an `EnvironmentFile` or inline definitions with `Environment`, so you can have different configuration parameters for specific services. They can also be specified when calling Mastodon from the command line.

## Basic {#basic}

### Federation and display {#federation}

#### `LOCAL_DOMAIN`

This is the unique identifier of your server in the network. It cannot be safely changed later, as changing it will cause remote servers to confuse your existing accounts with entirely new ones. It has to be the domain name you are running the server under (without the protocol part, e.g. just `example.com`).

#### `WEB_DOMAIN`

`WEB_DOMAIN` is an optional environment variable allowing the installation of Mastodon on one domain, while having the users' handles on a different domain, e.g. addressing users as `@alice@example.com` but accessing Mastodon on `mastodon.example.com`. This may be useful if your domain name is already used for a different website but you still want to use it as a Mastodon identifier because it looks better or shorter.

As with `LOCAL_DOMAIN`, `WEB_DOMAIN` cannot be safely changed once set, as this will confuse remote servers that know of your previous settings and may break communication with them or make it unreliable. As the issues lie with remote servers' understanding of your accounts, re-installing Mastodon from scratch will not fix the issue. Therefore, please be extremely cautious when setting up `LOCAL_DOMAIN` and `WEB_DOMAIN`.

To install Mastodon on `mastodon.example.com` in such a way it can serve `@alice@example.com`, set `LOCAL_DOMAIN` to `example.com` and `WEB_DOMAIN` to `mastodon.example.com`. This also requires additional configuration on the server hosting `example.com` to redirect requests from `https://example.com/.well-known/webfinger` to `https://mastodon.example.com/.well-known/webfinger`. For instance, with nginx, the configuration could look like the following:

```nginx
location /.well-known/webfinger {
  add_header Access-Control-Allow-Origin '*';
  return 301 https://mastodon.example.com$request_uri;
}
```

{{< hint style="info" >}}
You must serve the redirect with CORS headers; otherwise, some functions of Mastodon's web UI will not work. For example: `Access-Control-Allow-Origin: *`
{{</ hint >}}

#### `ALTERNATE_DOMAINS`

If you have multiple domains pointed at your Mastodon server, this setting will allow Mastodon to recognize itself when users are addressed using those other domains. Separate the domains by commas, e.g. `foo.com,bar.com`

#### `ALLOWED_PRIVATE_ADDRESSES`

Comma-separated list of private IP addresses/subnets that are allowed in outgoing HTTP requests. Mastodon blocks HTTP requests to hosts on private IP address ranges (like `127.0.0.1` or `192.168.1.1/16`) to prevent [Server-side request forgeries](https://en.wikipedia.org/wiki/Server-side_request_forgery). This setting removes the specified IP addresses/subnets from being blocked.

#### `AUTHORIZED_FETCH`

Also called "secure mode". When set to `true`, the following changes occur:

- Mastodon will stop generating linked-data signatures for public posts, which prevents them from being re-distributed efficiently but without precise control. Since a linked-data object with a signature is entirely self-contained, it can be passed around without making extra requests to the server where it originates.
- Mastodon will require HTTP signature authentication on ActivityPub representations of public posts and profiles, which are normally available without any authentication. Profiles will only return barebones technical information when no authentication is supplied.
- Prior to v4.0.0: Mastodon will require any REST/streaming API access to have a user context (i.e. having gone through an OAuth authorization screen with an active user) when normally some API endpoints are available without any authentication.

As a result, through the authentication mechanism and avoiding re-distribution mechanisms that do not have your server in the loop, it becomes possible to enforce who can and cannot retrieve even public content from your server, e.g. servers whose domains you have blocked.

{{< hint style="warning" >}}
Unfortunately, secure mode is not without its drawbacks, which is why it is not enabled by default. Not all software in the fediverse can support it fully, in particular, some functionality will be broken with Mastodon servers older than 3.0; you lose some useful functionality even with up-to-date servers since linked-data signatures are used to make public conversation threads more complete; and because an authentication mechanism on public content means no caching is possible, it comes with an increased computational cost.
{{</ hint >}}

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

As of Mastodon v4.0.0, the web app is now used to render all requests, even for logged-out viewers. To make these views work, the web app makes public API requests to fetch accounts and statuses. If you would like to disallow this, then set this variable to `true`. Note that disallowing unauthenticated API access will cause profile and post permalinks to return an error to logged-out users, essentially making it so that the only way to view content is to either log in locally or fetch it via ActivityPub.

#### `SINGLE_USER_MODE`

If set to `true`, the front page of your Mastodon server will always redirect to the first profile in the database and registrations will be disabled.

#### `DISABLE_AUTOMATIC_SWITCHING_TO_APPROVED_REGISTRATIONS`

In order to prevent abandoned Mastodon servers from being used for spam, harassment and other malicious activity, Mastodon will automatically switch new user registrations to require moderator approval whenever they are left open and no activity (including non-moderation actions from apps) from any logged-in user with permission to access moderation reports has been detected in a full week. When this happens, users with the permission to change server settings will receive an email notification.

Setting `DISABLE_AUTOMATIC_SWITCHING_TO_APPROVED_REGISTRATIONS=true` disables this behavior.

**Version history:**\
4.2.8 - added

#### `DEFAULT_LOCALE`

By default, Mastodon will automatically detect the visitor's language from browser headers and display the Mastodon interface in that language (if it's supported) and otherwise fall back to English.
If you are running a language-specific or regional server, that behavior may mislead visitors who do not speak your language into signing up on your server. For this reason, you may want to set this variable to a specific language.

As of Mastodon 4.4.0, this environment variable does not override the visitor's browser language. To do that, also set `FORCE_DEFAULT_LOCALE=true`.

**Version history:**\
4.4.0 - changed to only affect the fallback/default language

Example value: `de`

The [list of supported languages](https://github.com/mastodon/mastodon/blob/main/config/initializers/i18n.rb) sometimes changes between versions, so make sure the version you are running supports the locale you want to use.

To see the full list of locales supported, run:

```bash
bin/rails runner 'puts Rails.application.config.i18n.available_locales.sort'
```

#### `FORCE_DEFAULT_LOCALE`

When set to `true`, skips the visitor's browser language detection feature and use `DEFAULT_LOCALE` (or English) instead, corresponding to the behavior of `DEFAULT_LOCALE` prior to Mastodon 4.4.0.

**Version history:**\
4.4.0 - added

### Secrets {#secrets}

#### `SECRET_KEY_BASE`

Generate with `rails secret`. Changing it will break all active browser sessions.

#### `OTP_SECRET`

Generate with `rails secret`. Changing it will break two-factor authentication.

#### `VAPID_PRIVATE_KEY`

Generate with `rake mastodon:webpush:generate_vapid_key`. Changing it will break push notifications.

#### `VAPID_PUBLIC_KEY`

Generate with `rake mastodon:webpush:generate_vapid_key`. Changing it will break push notifications.

### Deployment {#deployment}

#### `RAILS_ENV`

Environment. Can be `production`, `development`, or `test`. If you are running Mastodon on your personal computer for development purposes, use `development`. That is also the default. If you are running Mastodon online, use `production`. Mastodon will load different configuration defaults based on the environment.

{{< hint style="warning" >}}
This variable cannot be defined in dotenv (`.env`) files as it's used before they are loaded.
{{</ hint >}}

#### `RAILS_SERVE_STATIC_FILES`

If set to true, Mastodon will answer requests for files in its `public` directory. This may be necessary if the reverse proxy (e.g. nginx) has no file system access to the `public` directory itself, such as in a containerized environment. It is a suboptimal setting because serving static files directly from the file system will always be much faster than serving them through the Ruby on Rails process.

#### `RAILS_LOG_LEVEL`

Determines the amount of logs generated by Mastodon for the web and Sidekiq processes. Defaults to `info`, which generates a log entry about every request served by Mastodon and every background job processed by Mastodon. This can be useful but can get quite noisy and strain the I/O of your machine if there is a lot of traffic/activity. In that case, `warn` is recommended, which will only output information about things that are going wrong, and otherwise stay quiet. Possible values are `debug`, `info`, `warn`, `error`, `fatal` and `unknown`.

#### `LOG_LEVEL`

Determines the amount of logs generated by Mastodon for the streaming processes. Defaults to `info`. Possible values are `debug` and `info`.

#### `TRUSTED_PROXY_IP`

Tells the Mastodon web and streaming processes which IPs act as your trusted reverse proxy (e.g. nginx, Cloudflare). It affects how Mastodon determines the source IP of each request, which is used for important rate limits and security functions. If the value is set incorrectly then Mastodon could use the IP of the reverse proxy instead of the actual source.

By default, the loopback and private network address ranges are trusted. Specifically:

- `127.0.0.1/8`
- `::1/128`
- `10.0.0.0/8`
- `172.16.0.0/12`
- `192.168.0.0/16`
- `fc00::/7`

If you're using a single reverse proxy and it runs on the same machine or is in the same private network as your Mastodon web and streaming processes then you most likely don't need to modify this setting and can use the default. Or if you're using multiple reverse proxy servers and they're all in the same private network as your Mastodon web and streaming processes then, again, the default should be fine. However, if you're using a reverse proxy server that reaches your Mastodon web and streaming servers via a public IP address (for example if you're using Cloudflare or a similar proxy) then you'll need to set this variable. It should be the IPs of all reverse proxies in use, as a comma-separated list of IPs or IP ranges using [CIDR notation](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing#CIDR_notation). Note that when this variable is set the default ranges (mentioned above) will no longer be trusted, so if you have both an external reverse proxy _and_ a proxy on localhost then you must include the IPs (or IP ranges) of both.

Administrators and moderators can find what Mastodon sees as the source IP for each user by navigating to the Settings > Moderation > Accounts tab. You can use a tool like [IPInfo](https://ipinfo.io) to gauge whether the IP is being used by an end-user ISP, or by a server hosting your proxy.

#### `SOCKET`

Instead of binding to an IP address like `127.0.0.1`, you may bind to a Unix socket. This variable is process-specific, e.g. you need different values for every process, and it works for both web (Puma) processes and streaming API (Node.js) processes.

{{< hint style="warning" >}}
This variable cannot be defined in dotenv (`.env`) files as it's used before they are loaded.
{{</ hint >}}

#### `PORT`

If you are not using Unix sockets, this defines which port the process will listen on. This variable is process-specific, e.g. you need different values for every process, and it works for both web (Puma) processes and streaming API (Node.js) processes. By default, web listens on `3000` and streaming API on `4000`.

{{< hint style="warning" >}}
This variable cannot be defined in dotenv (`.env`) files as it's used before they are loaded.
{{</ hint >}}

#### `NODE_ENV`

Equivalent to `RAILS_ENV`, but for the streaming API (Node.js).

{{< hint style="warning" >}}
This variable cannot be defined in dotenv (`.env`) files as it's used before they are loaded.
{{</ hint >}}

#### `BIND`

If you are not using Unix sockets, this defines the IP to which the process will bind. Multiple processes can bind to the same IP as long as they listen on different ports. Defaults to `127.0.0.1`.

{{< hint style="warning" >}}
This variable cannot be defined in dotenv (`.env`) files as it's used before they are loaded.
{{</ hint >}}

#### `MASTODON_USE_LIBVIPS`

By default, Mastodon uses ImageMagick to process images in posts. As an alternative, [libvips](https://www.libvips.org) 8.13+ can be utilized, which has better performance and lower resource utilization.

When installing Mastodon from source, this defaults to `false`, set to `true` to enable.

When deploying the Mastodon project container image, this is hardcoded to `true` and should not be overridden.

**Version history:**\
4.3.0 - added

### Scaling options {#scaling}

{{< page-ref page="admin/scaling" >}}

#### `SIDEKIQ_CONCURRENCY`

Added in 4.1. Specific to Sidekiq, this variable determines how many different processes Sidekiq forks into. Defaults to `5`.

#### `WEB_CONCURRENCY`

Specific to Puma, this variable determines how many different processes Puma forks into. Defaults to `2`.

#### `MAX_THREADS`

Specific to Puma, this variable determines how many threads each Puma process maintains. Defaults to `5`.

#### `PERSISTENT_TIMEOUT`

Specific to Puma, this variable determines how long Puma should wait before closing a connection. Defaults to `20`.

#### `PREPARED_STATEMENTS`

By default, Mastodon uses the prepared statements feature of PostgreSQL, which offers some performance advantages. This feature is not available if you are using a connection pool where connections are shared between transactions and must thus be set to `false`. When you are scaling up, the advantages of having a transaction-based connection pool outweigh those provided by prepared statements.

#### `STREAMING_API_BASE_URL`

The streaming API can be deployed to a different domain/subdomain. This may improve the performance of the streaming API as in the default configuration long-lived streaming API requests are proxied through nginx, while serving the streaming API from a different domain/subdomain would allow one to skip nginx entirely.

Example value: `wss://streaming.example.com`

#### `STREAMING_CLUSTER_NUM` {{%removed%}} {#streaming_cluster_num}

{{< hint style="danger" >}}
**Removed:**\
The streaming server process now only uses a single Node.js process, to scale it further, you'll need to follow the documentation in the [scaling guide](/admin/scaling#streaming)
{{< /hint >}}

Specific to the streaming API, this variable determines how many different processes the streaming API forks into. Defaults to the number of CPU cores minus one.

## Backend {#backend}

### PostgreSQL {#postgresql}

#### `DB_HOST`

Defaults to `localhost`.

#### `DB_USER`

Defaults to `mastodon`.

#### `DB_NAME`

Defaults to `mastodon_production`.

#### `DB_PASS`

No default.

#### `DB_PORT`

Defaults to `5432`.

#### `DB_POOL`

Defines how many database connections to pool in the process. This value should cover every thread in the process, for this reason, it defaults to the value of `MAX_THREADS`.

#### `DB_SSLMODE`

PostgreSQL [SSL mode](https://www.postgresql.org/docs/10/libpq-ssl.html). Defaults to `prefer`.

#### `DATABASE_URL`

If provided, takes precedence over `DB_HOST`, `DB_USER`, `DB_NAME`, `DB_PASS` and `DB_PORT`.

Example value: `postgresql://user:password@localhost:5432`

#### `QUERY_LOG_TAGS_ENABLED`

If set to `true`, then ActiveRecord will insert comments at the end of every SQL statement, which can help analyzing the performance of the application.

The comments are formatted using the SqlCommenter format and the following attributes:
- `namespaced_controller`: full name of the controller for the HTTP request that generated this SQL statement
- `action`: name of the action for the HTTP request that generated this SQL statement
- `sidekiq_job_class`: class name of the Sidekiq job that generated this SQL statement

{{< hint style="warning" >}}
Enabling this option will disable prepared statements
{{</ hint >}}

Defaults to `false`.

**Version history:**\
4.4.0 - added

### PostgreSQL (read-only replica) {#postgresql-replica}

{{< hint style="info" >}}
If you want to use a read-only database replica, you can have more details [on this page](../scaling/#read-replicas)
{{</ hint >}}

#### `REPLICA_DB_HOST`

No default.

#### `REPLICA_DB_PORT`

No default.

#### `REPLICA_DB_NAME`

No default.

#### `REPLICA_DB_USER`

No default.

#### `REPLICA_DB_PASS`

No default.

#### `REPLICA_DATABASE_URL`

If provided, takes precedence over `REPLICA_DB_HOST`, `REPLICA_DB_PORT`, `REPLICA_DB_NAME`, `REPLICA_DB_USER` and `REPLICA_DB_PASS`

No default.

### Redis {#redis}

Mastodon uses Redis in three different ways:

* The web application itself uses redis to store data and communicate with the streaming server.
* Redis is used as cache backend for Rails' built-in caching functionality.
* Sidekiq, which we use to process background jobs, stores job data in redis.

You can use a single Redis instance for all three use cases. Simple use the appropriate `REDIS_*` variables mentioned below. But you can
also use two or even three distinct Redis instances by using the variables prefixed with `CACHE_` and `SIDEKIQ_`.

{{< hint style="info" >}}
It is advisable to use a separate Redis server for volatile cache. You may wish to do so if your single Redis server starts getting overwhelmed.
{{</ hint >}}

#### `REDIS_HOST`

Defaults to `localhost`.

#### `REDIS_PORT`

Defaults to `6379`.

#### `REDIS_USER`

Optional. The username used to connect to Redis.

**Version history:**\
4.3.0 - added

#### `REDIS_PASSWORD`

Optional. The password used to connect to Redis.

#### `REDIS_URL`

If provided, takes precedence over `REDIS_HOST`, `REDIS_PORT`, `REDIS_USER`, `REDIS_PASSWORD` and sentinel settings.

Example value: `redis://user:password@localhost:6379`

If you need to use TLS to connect to your Redis server, you must use `REDIS_URL` with the protocol scheme `rediss://` and set `REDIS_DRIVER` as described below.

#### `REDIS_DRIVER`

If provided, the driver for Redis connections is changed from using the Mastodon default hiredis driver to the standard Ruby driver. Using the Ruby driver is required to connect to Redis using TLS. Note that use of the Ruby driver may have an impact on Redis performance in some environments.

Defaults to `hiredis`, accepted values are `hiredis` or `ruby`.

**Version history:**\
4.3.0 - added

#### `REDIS_NAMESPACE`

If provided, namespaces all Redis keys. This allows the sharing of the same Redis database between different projects or Mastodon servers.

{{< hint style="warning" >}}
This option is deprecated. Sidekiq 7 removes support for namespaces, and so will a future version of Mastodon. We will attempt to document a clear migration path by the time that happens. If you are setting up a new instance, using this option is highly discouraged.
{{</ hint >}}

**Version history:**\
4.3.0 - deprecated

#### `REDIS_SENTINELS`

A comma-delimited list of Redis Sentinel instance HOST:PORTs. The port number is optional, if omitted it will use the value given in `REDIS_SENTINEL_PORT` or the default of `26379`.

Please note that if you would like to use Redis Sentinel you also need to specify `REDIS_SENTINEL_MASTER`.

**Version history:**\
4.3.0 - added

#### `REDIS_SENTINEL_MASTER`

The name of the Redis Sentinel master to connect to.

Please note that if you would like to use Redis Sentinel you also need to specify `REDIS_SENTINELS`.

**Version history:**\
4.3.0 - added

#### `REDIS_SENTINEL_PORT`

The default port for the sentinels given in `REDIS_SENTINELS`.

**Version history:**\
4.3.0 - added

#### `REDIS_SENTINEL_USERNAME`

The username used to authenticate with sentinels.

**Version history:**\
4.3.0 - added

#### `REDIS_SENTINEL_PASSWORD`

The password used to authenticate with sentinels.

**Version history:**\
4.3.0 - added

#### `CACHE_REDIS_HOST`

Defaults to the value of `REDIS_HOST`.

#### `CACHE_REDIS_PORT`

Defaults to the value of `REDIS_PORT`.

#### `CACHE_REDIS_USER`

Optional. The username used to connect to Redis.

**Version history:**\
4.3.0 - added

#### `CACHE_REDIS_PASSWORD`

Optional. The password used to connect to Redis.

#### `CACHE_REDIS_URL`

If provided, takes precedence over `CACHE_REDIS_HOST` and `CACHE_REDIS_PORT`. Defaults to the value of `REDIS_URL`.

#### `CACHE_REDIS_NAMESPACE`

Defaults to the value of `REDIS_NAMESPACE`.

#### `CACHE_REDIS_SENTINELS`

A comma-delimited list of Redis Sentinel instance HOST:PORTs. The port number is optional, if omitted it will use a default of `26379`.

Please note that if you would like to use Redis Sentinel you also need to specify `CACHE_REDIS_SENTINEL_MASTER`.

**Version history:**\
4.3.0 - added

#### `CACHE_REDIS_SENTINEL_MASTER`

The name of the Redis Sentinel master to connect to.

Please note that if you would like to use Redis Sentinel you also need to specify `CACHE_REDIS_SENTINELS`.

**Version history:**\
4.3.0 - added

#### `CACHE_REDIS_SENTINEL_PORT`

The default port for the sentinels given in `CACHE_REDIS_SENTINELS`.

**Version history:**\
4.3.0 - added

#### `CACHE_REDIS_SENTINEL_USERNAME`

The username used to authenticate with sentinels.

**Version history:**\
4.3.0 - added

#### `CACHE_REDIS_SENTINEL_PASSWORD`

The password used to authenticate with sentinels.

**Version history:**\
4.3.0 - added

#### `SIDEKIQ_REDIS_HOST`

Defaults to the value of `REDIS_HOST`.

#### `SIDEKIQ_REDIS_PORT`

Defaults to the value of `REDIS_PORT`.

#### `SIDEKIQ_REDIS_USER`

Optional. The username used to connect to Redis.

**Version history:**\
4.3.0 - added

#### `SIDEKIQ_REDIS_PASSWORD`

Optional. The password used to connect to Redis.

#### `SIDEKIQ_REDIS_URL`

If provided, takes precedence over `SIDEKIQ_REDIS_HOST` and `SIDEKIQ_REDIS_PORT`. Defaults to the value of `REDIS_URL`.

#### `SIDEKIQ_REDIS_NAMESPACE`

Defaults to the value of `REDIS_NAMESPACE`.

#### `SIDEKIQ_REDIS_SENTINELS`

A comma-delimited list of Redis Sentinel instance HOST:PORTs. The port number is optional, if omitted it will use a default of `26379`.

Please note that if you would like to use Redis Sentinel you also need to specify `SIDEKIQ_REDIS_SENTINEL_MASTER`.

**Version history:**\
4.3.0 - added

#### `SIDEKIQ_REDIS_SENTINEL_MASTER`

The name of the Redis Sentinel master to connect to.

Please note that if you would like to use Redis Sentinel you also need to specify `SIDEKIQ_REDIS_SENTINELS`.

**Version history:**\
4.3.0 - added

#### `SIDEKIQ_REDIS_SENTINEL_PORT`

The default port for the sentinels given in `SIDEKIQ_REDIS_SENTINELS`.

**Version history:**\
4.3.0 - added

#### `SIDEKIQ_REDIS_SENTINEL_USERNAME`

The username used to authenticate with sentinels.

**Version history:**\
4.3.0 - added

#### `SIDEKIQ_REDIS_SENTINEL_PASSWORD`

The password used to authenticate with sentinels.

**Version history:**\
4.3.0 - added

### Elasticsearch {#elasticsearch}

{{< page-ref page="admin/elasticsearch" >}}

#### `ES_ENABLED`

If set to `true`, Mastodon will use Elasticsearch for its search functions.

#### `ES_PRESET`

It controls the Elasticsearch indices configuration (number of shards and replica).

Possible values are:

- `single_node_cluster` (default)
- `small_cluster`
- `large_cluster`

See the [Elasticsearch setup page for details on each setting](../elasticsearch#choosing-the-correct-preset).

#### `ES_HOST`

Host of the Elasticsearch server. Defaults to `localhost`. If using TLS, prepend the hostname with `https://`. For example: `https://elastic.example.com`.

#### `ES_PORT`

Port of the Elasticsearch server. Defaults to `9200`

#### `ES_USER`

Used for optionally authenticating with Elasticsearch

#### `ES_PASS`

Used for optionally authenticating with Elasticsearch

#### `ES_PREFIX`

Useful if the Elasticsearch server is shared between multiple projects or different Mastodon servers. Defaults to the value of `REDIS_NAMESPACE`.

#### `ES_CA_FILE`

Override Certificate Authority bundle file to use. Useful when using self-signed certificates.

**Version history:**\
4.3.0 - added

### SMTP email delivery {#smtp}

#### `SMTP_SERVER`

#### `SMTP_PORT`

#### `SMTP_LOGIN`

#### `SMTP_PASSWORD`

#### `SMTP_FROM_ADDRESS`

#### `SMTP_DOMAIN`

#### `SMTP_DELIVERY_METHOD`

#### `SMTP_AUTH_METHOD`

#### `SMTP_CA_FILE`

#### `SMTP_OPENSSL_VERIFY_MODE`

#### `SMTP_ENABLE_STARTTLS_AUTO`

#### `SMTP_ENABLE_STARTTLS`

Set to `auto` (default), `always`, or `never`.

**Version history:**\
4.0.0 - added

#### `SMTP_TLS`

#### `SMTP_SSL`

Email configuration is based on the *action_mailer* component of the *Ruby on Rails* framework that Mastodon is built on. Complete documentation on action_mailer is available [here](https://guides.rubyonrails.org/action_mailer_basics.html#action-mailer-configuration). The client uses SMTP or derivatives: StartTLS + SMTP or SMTPS (SMTP over TLS).

### Basic configuration {#basic}

* `SMTP_SERVER`: Specify the server to use. For example `sub.domain.tld`.
* `SMTP_PORT`: By default, the value is `25` (the usual port for SMTP). If StartTLS is detected, it may be switched to port 587.
* `SMTP_DOMAIN`: Only required if a HELO domain is needed. Will be set to the `SMTP_SERVER` domain by default.
* `SMTP_FROM_ADDRESS`: Specify a sender address.
* `SMTP_DELIVERY_METHOD`: By default, the value is `smtp` (can also be `sendmail`).

### Authentication for the SMTP server {#smtpauthentication}

* `SMTP_LOGIN`: Login for the SMTP user.
* `SMTP_PASSWORD`:  Password for the SMTP user.
* `SMTP_AUTH_METHOD`: Either `plain` (default; the password is transmitted in the clear), `login` (password will be base64 encoded) or `cram_md5`.

### Secured SMTP
By default, a StartTLS connection will be attempted to the specified SMTP server.

* `SMTP_ENABLE_STARTTLS_AUTO`: Default `true`.
* `SMTP_CA_FILE`: A value may be specified, but on many Linux distros (e.g. Debian-based) this will be `/etc/ssl/certs/ca-certificates.crt`.
* `SMTP_OPENSSL_VERIFY_MODE`: `none` or `peer`. When using TLS, it may be useful to accept connections with a self-signed certificate.
* `SMTP_TLS`: `true` or `false` (default `false`)
* `SMTP_SSL`: `true` or `false` (default `false`)

Note that `TLSv1.3` and `TLSv1.2` are the only SSL/TLS protocols currently considered to be secure.

### Optional bulk email settings

Some transactional email providers require customers to use a separate set of SMTP credentials to send emails that are not transactional in nature. In Mastodon this applies to server announcements and terms of service changes that can result in a lot of emails to the server's users.

There is a second set of SMTP configuration environment variables for this. These variables are all prefixed with `BULK_`, so you have `BULK_SMTP_SERVER`, `BULK_SMTP_PORT` etc. These work exactly like their non-prefixed counterparts described above.

Usage of the bulk mail settings is completely optional. If you do not set these variables, the same SMTP settings are used for all outgoing emails.

**Version history:**\
4.4.0 - added support for optional bulk email settings

### Prometheus Metrics {#prometheus}

Mastodon optionally supports exposing some metrics using the Prometheus format.

For the Ruby processes, it is using the [`prometheus_exporter` gem](https://github.com/discourse/prometheus_exporter). Please refer to their documentation for more details.

By default, you will need to run a `prometheus_exporter` server (using `./bin/prometheus_exporter`) to collect the metrics and expose them to be scraped. See `MASTODON_PROMETHEUS_EXPORTER_LOCAL` if you want to change this behaviour.

Note that metrics in the Prometheus format are always enabled for the streaming server, and can be accessed at `http://streaming-server-host:port/metrics`

**Version history:**\
4.4.0 - added support for the Ruby processes

#### `MASTODON_PROMETHEUS_EXPORTER_ENABLED`

If set to `true`, Mastodon's Ruby processes (web & Sidekiq) will enable the Prometheus instrumentation.

#### `MASTODON_PROMETHEUS_EXPORTER_WEB_DETAILED_METRICS`

If set to `true`, the instrumentation will collect and expose per-controller/action metrics for every web request. Note that this might cause some resource overhead.

#### `MASTODON_PROMETHEUS_EXPORTER_SIDEKIQ_DETAILED_METRICS`

If set to `true`, the instrumentation will collect and expose per job metrics for every Sidekiq job. Note that this might cause some resource overhead.

#### `MASTODON_PROMETHEUS_EXPORTER_LOCAL`

If set to `true`, an in-process server will be started to expose the metrics, rather than trying to send them to an external `prometheus_exporter` server. This can be useful when running Sidekiq in a containerized environment to avoid the overhead of the external exporter. Metrics will be exposed on `http://host:port/metrics`

Important: this will not work for multi-process servers, like Puma, as every process will try to listen on the same port and will fail.

#### `PROMETHEUS_EXPORTER_HOST`

If the in-process server is not enabled, the metrics will be sent to this host (which should be running a `prometheus_exporter` server). Defaults to `localhost`.

#### `PROMETHEUS_EXPORTER_PORT`

If the in-process server is not enabled, the metrics will be sent to this host (which should be running a `prometheus_exporter` server). Defaults to `9394`.

#### `MASTODON_PROMETHEUS_EXPORTER_HOST`

If the in-process server is enabled, the in-process exporter will listen on this host. Defaults to `localhost`

#### `MASTODON_PROMETHEUS_EXPORTER_PORT`

If the in-process server is enabled, the in-process exporter will listen on this port. Defaults to `9394`

### OpenTelemetry {#otel}

Mastodon supports exporting tracing data using the OpenTelemetry protocol. The instrumentation uses the standard OTEL Ruby SDK, and should support the [standard OTEL environment configuration variables](https://opentelemetry.io/docs/languages/sdk-configuration/general/), with the exception of `OTEL_SERVICE_NAME` (see `OTEL_SERVICE_NAME_PREFIX` below). Mastodon currently only ships with the OLTP exporter.

**Version history:**\
4.3.0 - added support for the Ruby backend

#### `OTEL_SERVICE_NAME_PREFIX`

Prefix for the OTEL service names. The services names will be `$prefix/web` and `$prefix/sidekiq`. Defaults to `mastodon`.

#### `OTEL_SERVICE_NAME_SEPARATOR`

What character to use in service names when differentiating between different services. Defaults to `/` (i.e. `mastodon/web`).

#### `OTEL_EXPORTER_OTLP_ENDPOINT`

URL of the OLTP server to send the traces to. OpenTelemetry instrumentation is disabled if this variable is not set. No default (empty value).

### Translation services {#translation}

Mastodon supports integration with [DeepL] and [LibreTranslate] as backend language translation engines. Both services require separate setup and for configuration of Mastodon (via environment variables) to understand how to use them.

- DeepL needs `DEEPL_API_KEY` and `DEEPL_PLAN` (defaults to "free")
- LibreTranslate needs `LIBRE_TRANSLATE_API_KEY` and `LIBRE_TRANSLATE_ENDPOINT`

[DeepL]: https://www.deepl.com
[LibreTranslate]: https://libretranslate.com

## File storage {#files}

### CDN {#cdn}

#### `CDN_HOST`

You can serve static assets (logos, emojis, CSS, JS, etc) from a separate host, like a CDN (Content Delivery Network) as it can decrease loading times for your users.

Example value: `https://assets.example.com`

{{< hint style="info" >}}
You must serve the files with CORS headers, otherwise some functions of Mastodon's web UI will not work. For example, `Access-Control-Allow-Origin: *`
{{</ hint >}}

### Local file storage {#paperclip}

#### `PAPERCLIP_ROOT_PATH`

#### `PAPERCLIP_ROOT_URL`

### AWS S3 and compatible {#s3}

{{< page-ref page="admin/optional/object-storage" >}}

The bucket must support access control lists (ACLs). For AWS S3, this means setting the "Object Ownership" setting to "ACLs enabled". For Google Cloud Storage, this means setting the "Access control" setting to "Fine-grained".

#### `S3_ENABLED`

#### `S3_REGION`

#### `S3_ENDPOINT`

#### `S3_BUCKET`

#### `AWS_ACCESS_KEY_ID`

#### `AWS_SECRET_ACCESS_KEY`

#### `S3_SIGNATURE_VERSION`

#### `S3_OVERRIDE_PATH_STYLE`

#### `S3_PROTOCOL`

#### `S3_HOSTNAME`

#### `S3_ALIAS_HOST`

#### `EXTRA_MEDIA_HOSTS`

**Version history:**\
4.4.0 - added

#### `S3_OPEN_TIMEOUT`

#### `S3_READ_TIMEOUT`

#### `S3_RETRY_LIMIT`

#### `S3_FORCE_SINGLE_REQUEST`

#### `S3_ENABLE_CHECKSUM_MODE`

#### `S3_STORAGE_CLASS`

#### `S3_MULTIPART_THRESHOLD`

#### `S3_PERMISSION`

#### `S3_BATCH_DELETE_LIMIT`

#### `S3_BATCH_DELETE_RETRY`

### Swift {#swift}

#### `SWIFT_ENABLED`

#### `SWIFT_USERNAME`

#### `SWIFT_TENANT`

#### `SWIFT_PASSWORD`

#### `SWIFT_PROJECT_ID`

#### `SWIFT_AUTH_URL`

#### `SWIFT_CONTAINER`

#### `SWIFT_OBJECT_URL`

#### `SWIFT_REGION`

#### `SWIFT_DOMAIN_NAME`

#### `SWIFT_CACHE_TTL`

### HTTP Cache Buster

If configured, the Cache Buster feature will send a request to invalidate the cache for media files when they are deleted or made unavailable from your origin. This allows you to ensure that your caching layer / CDN is purged from any content that is removed from Mastodon.

{{< hint style="info" >}}
The way to achieve this is very dependent of your proxy/CDN provider and will require configuration. If you are using nginx for HTTP caching, you will want to look at the `proxy_cache_purge` configuration directive.
{{</ hint >}}

#### `CACHE_BUSTER_ENABLED`

If set to `true`, then Mastodon will send a cache-busting request to the media URL when deleting the file so the file can be purged from the cache.

Defaults to `false`

#### `CACHE_BUSTER_HTTP_METHOD`

Defaults to `GET`

#### `CACHE_BUSTER_SECRET_HEADER`

Name of the header containing the secret defined in `CACHE_BUSTER_SECRET`.

Defaults to an empty value, meaning no header will be added

#### `CACHE_BUSTER_SECRET`

Value of the `CACHE_BUSTER_SECRET_HEADER` header configured above.

## External authentication {#external-authentication}

### OmniAuth

#### `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH`
Allow existing users to log in using external authentication providers they have not previously used, provided they use the same e-mail address. This can be useful if you want to offer users the ability to migrate from one external provider to another, but this is a potential security risk, as this allows attackers to hijack an account if they manage to create a new identity with their target's e-mail address on any of your configured providers.

**Version history:**\
4.2.6 - added

#### `OMNIAUTH_ONLY`

#### `ONE_CLICK_SSO_LOGIN`
Enables the `Login or Register` button.
Useful for instances where all authentication takes place using a single
external provider (CAS, SAML or OIDC).

Enabling this will prevent caching for anonymous sessions.
And, when using OIDC discovery, the identity provider has to be available
before Mastodon starts.

### LDAP {#ldap}

#### `LDAP_ENABLED`

#### `LDAP_HOST`

#### `LDAP_PORT`

#### `LDAP_METHOD`

#### `LDAP_BASE`

#### `LDAP_BIND_DN`

#### `LDAP_PASSWORD`

#### `LDAP_UID`

#### `LDAP_SEARCH_FILTER`

#### `LDAP_MAIL`

#### `LDAP_UID_CONVERSION_ENABLED`

### PAM {#pam}

#### `PAM_ENABLED`

#### `PAM_EMAIL_DOMAIN`

#### `PAM_DEFAULT_SERVICE`

#### `PAM_CONTROLLED_SERVICE`

### CAS {#cas}

#### `CAS_ENABLED`

#### `CAS_DISPLAY_NAME`

#### `CAS_URL`

#### `CAS_HOST`

#### `CAS_PORT`

#### `CAS_SSL`

#### `CAS_VALIDATE_URL`

#### `CAS_CALLBACK_URL`

#### `CAS_LOGOUT_URL`

#### `CAS_LOGIN_URL`

#### `CAS_UID_FIELD`

#### `CAS_CA_PATH`

#### `CAS_DISABLE_SSL_VERIFICATION`

#### `CAS_UID_KEY`
The key to the username to use for the account.
The created account will be `@uid@domain.tld`.

#### `CAS_NAME_KEY`

#### `CAS_EMAIL_KEY`

#### `CAS_NICKNAME_KEY`

#### `CAS_FIRST_NAME_KEY`

#### `CAS_LAST_NAME_KEY`

#### `CAS_LOCATION_KEY`

#### `CAS_IMAGE_KEY`
The key to the image to use as account avatar.
The value in this key must be a URL to the image file.
It is important to use a supported file format (JPEG or PNG, not SVG).

#### `CAS_PHONE_KEY`

#### `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED`

### SAML {#saml}

#### `SAML_ENABLED`

#### `SAML_ACS_URL`

#### `SAML_ISSUER`

#### `SAML_IDP_SSO_TARGET_URL`

#### `SAML_IDP_CERT`

#### `SAML_IDP_CERT_FINGERPRINT`

#### `SAML_NAME_IDENTIFIER_FORMAT`

#### `SAML_CERT`

#### `SAML_PRIVATE_KEY`

#### `SAML_SECURITY_WANT_ASSERTION_SIGNED`

#### `SAML_SECURITY_WANT_ASSERTION_ENCRYPTED`

#### `SAML_SECURITY_ASSUME_EMAIL_IS_VERIFIED`

#### `SAML_ATTRIBUTES_STATEMENTS_UID`

#### `SAML_ATTRIBUTES_STATEMENTS_EMAIL`

#### `SAML_ATTRIBUTES_STATEMENTS_FULL_NAME`

#### `SAML_ATTRIBUTES_STATEMENTS_FIRST_NAME`

#### `SAML_ATTRIBUTES_STATEMENTS_LAST_NAME`

#### `SAML_UID_ATTRIBUTE`

#### `SAML_ATTRIBUTES_STATEMENTS_VERIFIED`

#### `SAML_ATTRIBUTES_STATEMENTS_VERIFIED_EMAIL`

## Hidden services {#hidden-services}

### TOR {#tor}

{{< page-ref page="admin/optional/tor" >}}

#### `http_proxy`

#### `http_hidden_proxy`

#### `ALLOW_ACCESS_TO_HIDDEN_SERVICE`

## Limits {#limits}

### Anti Spam / Abuse

#### `HCAPTCHA_SITE_KEY`
#### `HCAPTCHA_SECRET_KEY`

If set, registrations confirm page will display a captcha, see [Captcha](https://docs.joinmastodon.org/admin/optional/captcha/)

### Email domains

#### `EMAIL_DOMAIN_ALLOWLIST`

If set, registrations will not be possible with any emails **except** those from the specified domains. Pipe-separated values, e.g.: `foo.com|bar.com`

#### `EMAIL_DOMAIN_DENYLIST` {{%deprecated%}}

If set, registrations will not be possible with any emails from the specified domains. Pipe-separated values, e.g.: `foo.com|bar.com`

{{< hint style="warning" >}}
This option is deprecated. You can dynamically block email domains from the admin interface or the `tootctl` command-line interface.
{{</ hint >}}

### Sessions

#### `MAX_SESSION_ACTIVATIONS`

Defines the maximum number of browser sessions allowed per user, which defaults to 10. If a new browser session is created and the limit is exceeded, the oldest session is deleted, resulting in the user being logged out of that session.

### Home feeds

#### `USER_ACTIVE_DAYS`

Mastodon stores home feeds in RAM (specifically, in the Redis database). This makes them very fast to access and update, but it also means that you don't want to keep them there if they're not used, and you don't want to spend resources on inserting new items into home feeds that will not be accessed. For this reason, Mastodon periodically clears out home feeds of users who haven't been online in a while, and if they re-appear, it regenerates those home feeds from database data. By default, users are considered active if they have been online in the past `7` days.

Regeneration of home feeds is computationally expensive, if your Sidekiq is constantly doing it because your users come online every 3 days but your `USER_ACTIVE_DAYS` is set to 2, then consider adjusting it up.

{{< hint style="info" >}}
This setting has no relation to which users are considered active for the purposes of statistics, such as the Monthly Active Users number.
{{</ hint >}}

### Fetch All Replies {#fetch-all-replies}

**Version history:**\
4.4.0 - added\
4.5.0 - removed

{{< hint style="danger" >}}
Fetch All Replies has been enabled unconditionally in 4.5. The related configuration variables have consequently been removed.
{{< /hint >}}

Fetch all replies fetches the tree of replies beneath an expanded post by recursively requesting the [replies collections](https://www.w3.org/TR/activitystreams-vocabulary/#dfn-replies) of each of the statuses, and then requesting the status itself. Fetching replies is triggered by requesting the status's `context` - so will be triggered both from the web interface and external apps.

Specifically, posts will be fetched if
- The remote server correctly implements [ActivityPub/ActivityStreams Collections](https://www.w3.org/TR/activitypub/#collections), including [paging](https://www.w3.org/TR/activitystreams-core/#paging)
- The remote server allows requests for replies collections to be made from the default instance actor.
- Either
  - A status with a matching URI does not exist in the database OR
  - The status has not been fetched in `FETCH_REPLIES_COOLDOWN_MINUTES` AND
  - The status was created more than `FETCH_REPLIES_INITIAL_WAIT_MINUTES` ago

All visibility systems still apply - fetched replies will not be visible to accounts that are e.g. blocked by the post author if the fetching server is well behaved.

When fetching, posts from accounts that have no local followers are refetched as well, even if they are not listed in the parent status's `replies` collection. Since the account has no local followers, the fetching instance would not have received a `Delete` activity, so if on refetching the remote instance returns a `404`, the previously fetched status will be removed.

The need for and cost of fetching replies is likely to vary dramatically for servers of different sizes, so these configuration options allow server admins to tune resource usage: smaller instances may want to increase the limits, while larger instances may want to decrease them or lengthen the cooldown intervals.

#### `FETCH_REPLIES_ENABLED` {{%removed%}}

**Default:** `false`

Enable or disable fetching additional replies when a post's detailed view is expanded.

#### `FETCH_REPLIES_COOLDOWN_MINUTES` {{%removed%}}

**Default:** `15`

The amount of time to wait since the last fetch of a post and its replies since the last fetch.

Note that this applies per-status: triggering a fetch for a parent status and then triggering a reply for a child within the reply tree will not double-fetch the status.

#### `FETCH_REPLIES_INITIAL_WAIT_MINUTES` {{%removed%}}

**Default:** `5`

The amount of time after a post was created to wait before it is eligible for fetching replies

#### `FETCH_REPLIES_MAX_GLOBAL` {{%removed%}}

**Default:** `1000`

The maximum number of replies to fetch - total, recursively through a whole reply tree, per fetch action.

#### `FETCH_REPLIES_MAX_SINGLE` {{%removed%}}

**Default:** `500`

The maximum number of replies to fetch for a single status within a reply tree.

#### `FETCH_REPLIES_MAX_PAGES` {{%removed%}}

**Default:** `500`

The total number of ActivityPub `Collection` pages to fetch from a whole reply tree, per fetch action.


## Other {#other}

### DB migrations {#migrations}

#### `SKIP_POST_DEPLOYMENT_MIGRATIONS`

This variable only has any effect when running `rake db:migrate` and it is extremely specific to the Mastodon upgrade process. There are two types of database migrations, those that run before new code is deployed and running, and those that run after. By default, both types of migrations are executed. If you shut down all Mastodon processes before running migrations, then there is no difference. The variable makes sense for zero-downtime upgrades. You will see in the upgrade instructions of a specific Mastodon version if you need to use it or not.

### DB Encryption support

These three environment variables must be set to enable the Active Record
Encryption feature within Rails that Mastodon uses to encrypt and decrypt some
database attributes.

To generate values for these variables, you can run:
`bundle exec rake db:encryption:init`

- `ACTIVE_RECORD_ENCRYPTION_PRIMARY_KEY`
- `ACTIVE_RECORD_ENCRYPTION_DETERMINISTIC_KEY`
- `ACTIVE_RECORD_ENCRYPTION_KEY_DERIVATION_SALT`

**Version history:**\
4.3.0 - added

### StatsD (removed in 4.3.0) {#statsd}

{{< hint style="danger" >}}
StatsD support has been deprecated in Mastodon 4.2.0, and remove entirely in 4.3.0.
{{< /hint >}}

#### `STATSD_ADDR`

If set, Mastodon will log some events and metrics into a StatsD instance identified by its hostname and port.

Example value: `localhost:8125`

#### `STATSD_NAMESPACE`

If set, all StatsD keys will be prefixed with this. Defaults to `Mastodon.production` when `RAILS_ENV` is `production`, `Mastodon.development` when it's `development`, etc.

#### `STATSD_SIDEKIQ`

If set to `true`, Mastodon will log some Sidekiq metrics into StatsD. Defaults to `false`.

### Uncategorized or unsorted

#### `BUNDLE_GEMFILE`

Instructs bundler (ruby package manager) on how to build the application.

#### `DEEPL_API_KEY`

When using DeepL, the API key used to access the translation service.

#### `DEEPL_PLAN`

When using DeepL, the name of the configured plan.

**Version history:**\
4.2.6 - added

#### `LIBRE_TRANSLATE_ENDPOINT`

The endpoint (URL) with a running Libre Translate service.

#### `LIBRE_TRANSLATE_API_KEY`

When using Libre Translate, the API key used to access the translation service.

#### `GITHUB_REPOSITORY`

The source repository containing the application code. Defaults to `mastodon/mastodon`

#### `SOURCE_BASE_URL`

Defaults to `https://github.com/$GITHUB_REPOSITORY`

#### `FFMPEG_BINARY`

Defaults to empty value (not enabled)

#### `LOCAL_HTTPS`

In production environments, HTTPS is always enabled. In other environments, this config value enables HTTPS when set to `true`.

#### `PATH`

#### `MAX_FOLLOWS_THRESHOLD`

Limit the number of (unauthorized) follows or follow requests of an account. Defaults to `7500`.

#### `MAX_FOLLOWS_RATIO`

For accounts over the `MAX_FOLLOWS_THRESHOLD` limit of authorized follows, limits new unauthorized follows to follower count times this ratio. Defaults to `1.1`.

#### `IP_RETENTION_PERIOD`

Controls how long IP Address data connected to user records is preserved in the database. Defaults to `31536000` (1 year)

#### `SESSION_RETENTION_PERIOD`

Controls how long authentication sessions are kept valid without activity. Defaults to `31536000` (1 year)

#### `BACKTRACE`

Set to `1` to allow backtracing to Rails framework code.

#### `EMAIL_DOMAIN_LISTS_APPLY_AFTER_CONFIRMATION`

When set to `true`, causes a check of user email address against the blocked list after confirmation (by default this only happens before confirmation).

#### `DISABLE_FOLLOWERS_SYNCHRONIZATION`

When set to `true`, disables the follower synchronization action which occurs after some events.

#### `MAX_REQUEST_POOL_SIZE`

Limits the maximum size of the HTTP request pool used to interact with other servers. Defaults to `512`.

#### `GITHUB_API_TOKEN`

Used in a rake task for generating AUTHORS.md from GitHub commit history.
===== END SOURCE FILE: admin_config.md =====

### Source file: admin_optional_object_storage.md

===== BEGIN SOURCE FILE: admin_optional_object_storage.md =====
---
title: Object storage
description: Serving user-uploaded files in Mastodon using external object storage
menu:
  docs:
    weight: 15
    parent: admin-optional
---

User-uploaded files can be stored on the main server's file system, or using an external object storage server, which can be required for scaling.

## Using the filesystem {#FS}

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

## S3-compatible object storage backends {#S3}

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

### Environment variables for S3 API access

- `S3_REGION` (defaults to 'us-east-1', required if using AWS S3, may
  not be required with other storage providers)
- `S3_ENDPOINT` (defaults to 'https://s3.<S3_REGION>.amazonaws.com',
  required if not using AWS S3)
- `S3_BUCKET=mastodata` (replacing `mastodata` with the name of your
  bucket)
- `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` need to be set to
  your credentials
- `S3_SIGNATURE_VERSION` (defaults to 'v4', should be compatible with
  most storage providers)
- `S3_OVERRIDE_PATH_STYLE` (only used if `S3_ENDPOINT` is configured,
  set this to `true` if the storage provider requires API operations
  to be sent to '<S3_BUCKET>.<S3_ENDPOINT>` (domain-style))

### Environment variables for client access to media objects

- `S3_PROTOCOL` (defaults to `https`)
- `S3_HOSTNAME` (defaults to 's3-<S3_REGION>.amazonaws.com', required
  if not using AWS S3 and `S3_ALIAS_HOST` is not set)
- `S3_ALIAS_HOST` (can be used instead of `S3_HOSTNAME` if you do not
  want `S3_BUCKET` to be included in the media URLs, and requires that
  you have provisioned a reverse proxy or CDN in front of the storage
  provider)

As noted above, Mastodon will send URLs to clients when they need to
access media objects from the storage provider. The URLs are
constructed as follows:

- If `S3_ALIAS_HOST` is not set, then the URL will be
  '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/\<object path\>'

- If `S3_ALIAS_HOST` is set, then the URL will be
  '<S3_PROTOCOL>://<S3_ALIAS_HOST>/\<object path\>'

It is important to note that when `S3_ALIAS_HOST` is set, the bucket
name is **not** included in the generated URL; this means the bucket
name must be included in `S3_ALIAS_HOST` (referred to as
'domain-style' object access), or that `S3_ALIAS_HOST` must point to a
reverse proxy or CDN which can include the bucket name in the URL it
uses to send the request onward to the storage provider. This type of
configuration allows you to 'hide' the usage of the storage provider
from the instance's clients, which means you can change storage
providers without changing the resulting URLs.

In addition to hiding the usage of the storage provider, this can also
allow you to cache the media after retrieval from the storage
provider, reducing egress bandwidth costs from the storage
provider. This can be done in your own reverse proxy, or by using a
CDN.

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

### Optional environment variables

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

### MinIO

MinIO is an open-source implementation of an S3 object provider. This section does not cover how to install it, but how to configure a bucket for use in Mastodon.

You need to set a policy for anonymous access that allows read-only access to objects contained by the bucket without allowing listing them.

To do this, you need to set a custom policy (replace `mastodata` with the actual name of your S3 bucket):
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": [
                    "*"
                ]
            },
            "Action": [
                "s3:GetObject"
            ],
            "Resource": [
                "arn:aws:s3:::mastodata/*"
            ]
        }
    ]
}
```

Mastodon itself needs to be able to write to the bucket, so either use your admin MinIO account (discouraged) or an account specific to Mastodon (recommended) with the following policy attached (replace `mastodata` with the actual name of your S3 bucket):
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "s3:*",
            "Resource": "arn:aws:s3:::mastodata/*"
        }
    ]
}
```

You can set those policies from the MinIO Console (web-based user interface) or the command-line client (`mcli` / `mc`).

#### Using the MinIO Console

Connect to the MinIO Console web interface and create a new bucket (or navigate to your existing bucket):
![](/assets/object-storage/minio-bucket.png)

Then, configure the “Access Policy” to a custom one that allows read access (`s3:GetObject`) without write access or the ability to list objects (see above):
![](/assets/object-storage/minio-access-policy.png)

{{< hint style="info" >}}
If the MinIO Console does not allow you to set a “Custom” policy, you will likely need to update MinIO. If you are using MinIO in *standalone* or *filesystem* mode, [`RELEASE.2022-10-24T18-35-07Z`](https://github.com/minio/minio/releases/tag/RELEASE.2022-10-24T18-35-07Z) should be a safe version to update to that does not require [an involved migration procedure](https://min.io/docs/minio/linux/operations/install-deploy-manage/migrate-fs-gateway.html#migrate-from-gateway-or-filesystem-mode).
{{< /hint >}}

Create a new `mastodon-readwrite` policy (see above):
![](/assets/object-storage/minio-mastodon-readwrite.png)

Finally, create a new `mastodon` user with the `mastodon-readwrite` policy:
![](/assets/object-storage/minio-mastodon-user.png)

#### Using the command-line utility

The same can be achieved using the [MinIO Client](https://min.io/docs/minio/linux/reference/minio-mc.html) command-line utility (which can be called `mc` or `mcli` depending on where it is installed from).

Create a new bucket:
`mc mb myminio/mastodata`

Save the anonymous access policy from above as `anonymous-readonly-policy.json` and the Mastodon user access policy as `mastodon-readwrite.json` (make sure to replace `mastodata` with the name of your newly-created bucket).

Set the anonymous access policy for your bucket:
`mc anonymous set-json anonymous-readonly-policy.json myminio/mastodata`

Add a `mastodon-readwrite` policy:
`mc admin policy add myminio mastodon-readwrite mastodon-readwrite.json`

Add the `mastodon` user (replace the password):
`mc admin user add myminio mastodon SECRET_PASSWORD`

Apply the `mastodon-readwrite` policy to the `mastodon` user:
`mc admin policy set myminio mastodon-readwrite user=mastodon`

### Wasabi Object Storage

Create a new bucket and define its policy to allow objects to be anonymously readable but not listable:
```json
{
   "Version": "2012-10-17",
   "Statement": [
      {
         "Effect": "Allow",
         "Principal": {
           "AWS": "*"
         },
         "Action": "s3:GetObject",
         "Resource": "arn:aws:s3:::mastodata/*"
      }
   ]
}
```

![](/assets/object-storage/wasabi-access-policy.png)

{{< hint style="info" >}}
If you are using an old bucket, ensure you are not giving “Everyone” read access to objects through Wasabi's legacy Access Control settings, as that allows listing objects and take precedence over the IAM policy defined above.

![](/assets/object-storage/wasabi-access-control.png)
{{< /hint >}}

Then, create a `mastodon-readwrite` policy to grant read and write access to your bucket:
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "s3:*",
            "Resource": "arn:aws:s3:::mastodata/*"
        }
    ]
}
```

![](/assets/object-storage/wasabi-mastodon-readwrite.png)

Finally, create a new `mastodon` user and don't forget to enable the `mastodon-readwrite` policy:
![](/assets/object-storage/wasabi-mastodon-user.png)

On Mastodon's side, you need to set `S3_FORCE_SINGLE_REQUEST=true` to properly handle large uploads.

### DigitalOcean Spaces

In your DigitalOcean Spaces Bucket, make sure that “File Listing” is “Restricted” to users with access keys.

![](/assets/object-storage/do-spaces.png)

### Scaleway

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

### Exoscale

In Exoscale, your bucket should not have any read ACLs (Mastodon will set the ACLs on the object themselves as appropriate).

You need to create an API Key for the Mastodon app, restricted to the Object Storage (`sos`) service, restricted to your bucket, and with unrestricted operations.

![](/assets/object-storage/exoscale.png)

On Mastodon's side, you need to set `S3_FORCE_SINGLE_REQUEST=true` to properly handle large uploads.

### Cloudflare R2

Cloudflare R2 does not support ACLs, so Mastodon needs to be instructed not to try setting them. To do that, set the `S3_PERMISSION` environment variable to an empty string.

{{< hint style="warning" >}}
Without support for ACLs, media files from temporarily-suspended users will remain accessible.
{{< /hint >}}

To get credentials for use in Mastodon, select “Manage R2 API Tokens” and create a new API token with “Edit” permissions.

{{< hint style="warning" >}}
This section is currently under construction.
{{< /hint >}}
===== END SOURCE FILE: admin_optional_object_storage.md =====

### Source file: admin_optional_object_storage_proxy.md

===== BEGIN SOURCE FILE: admin_optional_object_storage_proxy.md =====
---
title: Proxying object storage through nginx
description: Serving user-uploaded files in Mastodon from your own domain
---

## Summary

When you are using Mastodon with an object storage provider like Amazon S3, Wasabi, Google Cloud or others, by default the URLs of the files go through the storage providers themselves. This has the following downsides:

- Bandwidth is usually metered and very expensive
- URLs will be broken if you decide to switch providers later

## Proxying

You can choose to serve the files from your own domain, incorporating caching in the process. In Mastodon, access patterns show that new files are often simultaneously accessed by many clients as they appear in new posts via the streaming API or are shared through federation; in contrast, older content is accessed less frequently. Therefore, relying solely on caching won't significantly reduce the bandwidth usage of your proxy from the actual object storage. To address this, we can implement a cache lock mechanism, which ensures that only one proxy request is made at a time.

Here is an example nginx configuration that accomplishes this:

```nginx
server {
  listen 443 ssl http2;
  listen [::]:443 ssl http2;
  server_name files.example.com;
  root /var/www/html;

  ssl_certificate     /etc/ssl/certs/ssl-cert-snakeoil.pem;
  ssl_certificate_key /etc/ssl/private/ssl-cert-snakeoil.key;

  keepalive_timeout 30;

  location = / {
    index index.html;
  }

  location / {
    try_files $uri @s3;
  }

  set $s3_backend 'https://YOUR_BUCKET_NAME.YOUR_S3_HOSTNAME';

  location @s3 {
    limit_except GET {
      deny all;
    }

    resolver 8.8.8.8;
    proxy_set_header Host YOUR_BUCKET_NAME.YOUR_S3_HOSTNAME;
    proxy_set_header Connection '';
    proxy_set_header Authorization '';
    proxy_hide_header Set-Cookie;
    proxy_hide_header 'Access-Control-Allow-Origin';
    proxy_hide_header 'Access-Control-Allow-Methods';
    proxy_hide_header 'Access-Control-Allow-Headers';
    proxy_hide_header x-amz-id-2;
    proxy_hide_header x-amz-request-id;
    proxy_hide_header x-amz-meta-server-side-encryption;
    proxy_hide_header x-amz-server-side-encryption;
    proxy_hide_header x-amz-bucket-region;
    proxy_hide_header x-amzn-requestid;
    proxy_ignore_headers Set-Cookie;
    proxy_pass $s3_backend$uri;
    proxy_intercept_errors off;

    proxy_cache CACHE;
    proxy_cache_valid 200 48h;
    proxy_cache_use_stale error timeout updating http_500 http_502 http_503 http_504;
    proxy_cache_lock on;

    expires 1y;
    add_header Cache-Control public;
    add_header 'Access-Control-Allow-Origin' '*';
    add_header X-Cache-Status $upstream_cache_status;
    add_header X-Content-Type-Options nosniff;
    add_header Content-Security-Policy "default-src 'none'; form-action 'none'";
  }
}
```

{{< hint style="info" >}}
We are using `$s3_backend` as a variable to force nginx to perform a DNS resolution on its value, as the IP of the object storage provider may not always remain the same.
In fact the pattern may even be different from provider to provider.
Ex. on Digital Ocean the pattern is https://YOUR_BUCKET_NAME.YOUR_S3_HOSTNAME/YOUR_BUCKET_NAME
{{</ hint >}}

This configuration does a few different things:

- Blocks all but GET requests to the object storage provider
- Prevents any authenticated requests to the object storage provider
- Prevents the object storage provider from setting cookies
- Removes unnecessary headers returned by the object storage provider
- Caches valid files for at most 48 hours
- Allows older cache to be used if the object storage is unavailable
- Uses a cache lock to prevent simultaneous requests to the object storage
- Makes all returned files cacheable by browsers for up to a year
- Adds CORS headers necessary for Mastodon's web UI
- Adds a special header that tells you if your request was a cache hit or miss

Make sure to replace:

- `files.example.com`
- `YOUR_BUCKET_NAME`
- `YOUR_S3_HOSTNAME`

With your actual values. Save your configuration to `/etc/nginx/sites-available/files.example.com` and then enable it with:

```bash
ln -s /etc/nginx/sites-available/files.example.com /etc/nginx/sites-enabled/
systemctl reload nginx
```

You'll also want to get an SSL certificate for it:

```bash
certbot --nginx -d files.example.com
systemctl reload nginx
```

At last, you'll want to make sure Mastodon is using your new proxy to generate file URLs. Edit your Mastodon's `.env.production` to add:

```bash
S3_ALIAS_HOST=files.example.com
```

(Optional) If your S3_ALIAS_HOST is using a 301 redirection or similar. Add the final location to the EXTRA_MEDIA_HOSTS

```bash
EXTRA_MEDIA_HOSTS=https://data.example1.com,https://data.example2.com
```

And restart Mastodon:

```bash
systemctl restart mastodon-sidekiq
systemctl reload mastodon-web
```

{{< hint style="success" >}}
**You can now visit your Mastodon in the browser to confirm everything loads correctly**
{{< /hint >}}

## Migration

If you were previously serving files locally and have migrated to a proxying approach, keep in mind that the "old" media URLs are still circulating and your server will continue getting requests for them for some time. You may want to add a `rewrite` or `redirect` rule to the `location ^~ /system/` section in `nginx.conf` which appropriately sends this traffic to the new location.
===== END SOURCE FILE: admin_optional_object_storage_proxy.md =====

