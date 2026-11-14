# Evidence for MT-ADV-002: Limited federation mode for closed instance

This file is the same for each requirement of this story.

### A. Documentation excerpts for the identifiers of the fact sheet

For each identifier: up to three places in the documentation, each with two lines before and after. The search is a plain text search.

- `LIMITED_FEDERATION_MODE` (1 line in the documentation):
  - [admin_config.md:67](../../../mastodon/docs/admin_config.md#L67): "{{\</ hint >}} #### `LIMITED_FEDERATION_MODE` When set to `true`, Mastodon will restrict federation to servers you have manually approved only, as well as disable all public pages and some REST APIs. Limited federation mode is based on secure mode (`AUTHORIZED_FETCH`)."
- `AUTHORIZED_FETCH` (4 lines in the documentation):
  - [admin_config.md:49](../../../mastodon/docs/admin_config.md#L49): "Comma-separated list of private IP addresses/subnets that are allowed in outgoing HTTP requests. Mastodon blocks HTTP requests to hosts on private IP address ranges (like `127.0.0.1` or `192.168.1.1/16`) to prevent [Server-side request forgeries](https://en.wikipedia.org/wiki/Server-side_request_forgery). This setting removes the specified IP addresses/subnets from being blocked. #### `AUTHORIZED_FETCH` Also called …"
  - [admin_config.md:69](../../../mastodon/docs/admin_config.md#L69): "#### `LIMITED_FEDERATION_MODE` When set to `true`, Mastodon will restrict federation to servers you have manually approved only, as well as disable all public pages and some REST APIs. Limited federation mode is based on secure mode (`AUTHORIZED_FETCH`). Consider the impact of this feature on other features:"
  - [admin_moderation.md:56](../../../mastodon/docs/admin_moderation.md#L56): "For remote accounts, suspending will make them unfollow any local account. Those relationships are not restored in case the remote account is unsuspended, even within the 30-day time window. Note that by default, users suspended by a server will still be able to view posts from that server. To change this default behavior, server admins can set the `AUTHORIZED_FETCH` environment variable - see the documentation for …"
- `DISALLOW_UNAUTHENTICATED_API_ACCESS` (1 line in the documentation):
  - [admin_config.md:89](../../../mastodon/docs/admin_config.md#L89): "{{\</ hint >}} #### `DISALLOW_UNAUTHENTICATED_API_ACCESS` As of Mastodon v4.0.0, the web app is now used to render all requests, even for logged-out viewers. To make these views work, the web app makes public API requests to fetch accounts and statuses. If you would like to disallow this, then set this variable to `true`. Note that disallowing unauthenticated API access will cause profile and post permalinks to retur…"

### B. Other code-like names in the requirements

A script took each word that looks like a setting, an option, a command, a file, an endpoint or a class from the requirements. It searched for the whole name in the documentation folder of the project (file contents and file names), in the system description (part C), and in the source repository of the project (file contents and file names). The repository also holds source files of documentation that are not in the documentation folder. Names that are on the fact sheet are not repeated here. A note after a name says when it is a standard name (a programming language, a library, a framework, a vendor or a standard defines it) or not a name. AI models made these notes from general knowledge. The table is an aid. It can miss a name, and it can list a word that is not a name of the product.

| Name | Where the search found it | Lines |
|---|---|---|
| `accounts` | documentation. | [README.md:41](../../../mastodon/docs/README.md#L41): "\*\*Safety and moderation tools\*\* - Mastodon includes private posts, locked accounts, phrase filtering, muting, blocking, and many other features, along with a reporting and moderation system."; [admin_config.md:20](../../../mastodon/docs/admin_config.md#L20): "This is the unique identifier of your server in the network. It cannot be safely changed later, as changing it will cause remote servers to confuse your existing accounts with entirely new ones. It has to be the domain name you are running the server under (w…"; [admin_config.md:26](../../../mastodon/docs/admin_config.md#L26): "As with `LOCAL_DOMAIN`, `WEB_DOMAIN` cannot be safely changed once set, as this will confuse remote servers that know of your previous settings and may break communication with them or make it unreliable. As the issues lie with remote servers' understanding o…" (21 lines in total) |
| `cache_spec.rb` | repository only (2 files). The documentation folder does not contain it. | "file: spec/lib/mastodon/cli/cache_spec.rb"; "file: spec/requests/cache_spec.rb" |
| `domain` | documentation. | [admin_config.md:20](../../../mastodon/docs/admin_config.md#L20): "This is the unique identifier of your server in the network. It cannot be safely changed later, as changing it will cause remote servers to confuse your existing accounts with entirely new ones. It has to be the domain name you are running the server under (w…"; [admin_config.md:24](../../../mastodon/docs/admin_config.md#L24): "`WEB_DOMAIN` is an optional environment variable allowing the installation of Mastodon on one domain, while having the users' handles on a different domain, e.g. addressing users as `@alice@example.com` but accessing Mastodon on `mastodon.example.com`. This m…"; [admin_config.md:73](../../../mastodon/docs/admin_config.md#L73): "- When limited federation mode is enabled, domain blocks are ignored and domain allows are enabled. When switching an existing instance to limited federation mode, the following command should be used to remove any already existent data on non-allowed domains:" (49 lines in total) |
| `Follow` (standard name: ActivityStreams 2.0 / ActivityPub (W3C)) | documentation. It is also in the system description (part C). | [spec_activitypub.md:211](../../../mastodon/docs/spec_activitypub.md#L211): "Follow : Indicate interest in receiving status updates from a profile."; [spec_activitypub.md:215](../../../mastodon/docs/spec_activitypub.md#L215): "Accept/Reject : Used to approve or deny Follow activities. Unlocked accounts will automatically reply with an Accept, while locked accounts can manually choose whether to approve or deny a follow request."; [spec_activitypub.md:227](../../../mastodon/docs/spec_activitypub.md#L227): "Undo : Undo a previous Follow, Accept Follow, or Block." (6 lines in total) |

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
- [admin_moderation.md](../../../mastodon/docs/admin_moderation.md) (139 lines)
