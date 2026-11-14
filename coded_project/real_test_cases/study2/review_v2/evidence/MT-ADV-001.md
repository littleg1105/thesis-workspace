# Evidence for MT-ADV-001: CAS SSO with assume-email-verified

This file is the same for each requirement of this story.

### A. Documentation excerpts for the identifiers of the fact sheet

For each identifier: up to three places in the documentation, each with two lines before and after. The search is a plain text search.

- `CAS_UID_KEY` (1 line in the documentation):
  - [admin_config.md:997](../../../mastodon/docs/admin_config.md#L997): "#### `CAS_DISABLE_SSL_VERIFICATION` #### `CAS_UID_KEY` The key to the username to use for the account. The created account will be `@uid@domain.tld`."
- `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED` (1 line in the documentation):
  - [admin_config.md:1020](../../../mastodon/docs/admin_config.md#L1020): "#### `CAS_PHONE_KEY` #### `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED` ### SAML {#saml}"
- `CAS_CA_PATH` (1 line in the documentation):
  - [admin_config.md:993](../../../mastodon/docs/admin_config.md#L993): "#### `CAS_UID_FIELD` #### `CAS_CA_PATH` #### `CAS_DISABLE_SSL_VERIFICATION`"
- `CAS_DISABLE_SSL_VERIFICATION` (1 line in the documentation):
  - [admin_config.md:995](../../../mastodon/docs/admin_config.md#L995): "#### `CAS_CA_PATH` #### `CAS_DISABLE_SSL_VERIFICATION` #### `CAS_UID_KEY`"
- `CAS_EMAIL_KEY` (1 line in the documentation):
  - [admin_config.md:1003](../../../mastodon/docs/admin_config.md#L1003): "#### `CAS_NAME_KEY` #### `CAS_EMAIL_KEY` #### `CAS_NICKNAME_KEY`"
- `CAS_DISPLAYNAME_KEY`: no line in the documentation contains this text.
- `CAS_IMAGE_KEY` (1 line in the documentation):
  - [admin_config.md:1013](../../../mastodon/docs/admin_config.md#L1013): "#### `CAS_LOCATION_KEY` #### `CAS_IMAGE_KEY` The key to the image to use as account avatar. The value in this key must be a URL to the image file."
- `CAS_SSL` (1 line in the documentation):
  - [admin_config.md:981](../../../mastodon/docs/admin_config.md#L981): "#### `CAS_PORT` #### `CAS_SSL` #### `CAS_VALIDATE_URL`"
- `CAS_CALLBACK_URL` (1 line in the documentation):
  - [admin_config.md:985](../../../mastodon/docs/admin_config.md#L985): "#### `CAS_VALIDATE_URL` #### `CAS_CALLBACK_URL` #### `CAS_LOGOUT_URL`"
- `CAS_LOGIN_URL` (1 line in the documentation):
  - [admin_config.md:989](../../../mastodon/docs/admin_config.md#L989): "#### `CAS_LOGOUT_URL` #### `CAS_LOGIN_URL` #### `CAS_UID_FIELD`"
- `CAS_HOST` (1 line in the documentation):
  - [admin_config.md:977](../../../mastodon/docs/admin_config.md#L977): "#### `CAS_URL` #### `CAS_HOST` #### `CAS_PORT`"
- `CAS_URL` (1 line in the documentation):
  - [admin_config.md:975](../../../mastodon/docs/admin_config.md#L975): "#### `CAS_DISPLAY_NAME` #### `CAS_URL` #### `CAS_HOST`"
- `@uid@` (1 line in the documentation):
  - [admin_config.md:999](../../../mastodon/docs/admin_config.md#L999): "#### `CAS_UID_KEY` The key to the username to use for the account. The created account will be `@uid@domain.tld`. #### `CAS_NAME_KEY`"

### B. Other code-like names in the requirements

A script took each word that looks like a setting, an option, a command, a file, an endpoint or a class from the requirements. It searched for the whole name in the documentation folder of the project (file contents and file names), in the system description (part C), and in the source repository of the project (file contents and file names). The repository also holds source files of documentation that are not in the documentation folder. Names that are on the fact sheet are not repeated here. A note after a name says when it is a standard name (a programming language, a library, a framework, a vendor or a standard defines it) or not a name. AI models made these notes from general knowledge. The table is an aid. It can miss a name, and it can list a word that is not a name of the product.

| Name | Where the search found it | Lines |
|---|---|---|
| `@uid@domain.tld` (not a name: a placeholder, an example value or an ordinary word) | documentation. | [admin_config.md:999](../../../mastodon/docs/admin_config.md#L999): "The key to the username to use for the account. The created account will be `@uid@domain.tld`." |
| `config/initializers/3_omniauth.rb` | repository only (1 file). The documentation folder does not contain it. | "file: config/initializers/3_omniauth.rb" |
| `sanitize` (standard name: sanitize Ruby gem (also Rails sanitize helper)) | repository only (5 files). The documentation folder does not contain it. | "Gemfile:83:gem 'sanitize', '~> 7.0'"; "Gemfile.lock:803: sanitize (7.0.0)" |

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
