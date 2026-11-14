# Evidence for practice item P5 (MT-ADV-004: Safe OIDC account re-attachment)

### A. Documentation excerpts for the identifiers of the fact sheet

For each identifier: up to three places in the documentation, each with two lines before and after. The search is a plain text search.

- `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` (1 line in the documentation):
  - [admin_config.md:918](../../../mastodon/docs/admin_config.md#L918): "### OmniAuth #### `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` Allow existing users to log in using external authentication providers they have not previously used, provided they use the same e-mail address. This can be useful if you want to offer users the ability to migrate from one external provider to another, but this is a potential security risk, as this allows attackers to hijack an account if they manage to create …"
- `ONE_CLICK_SSO_LOGIN` (1 line in the documentation):
  - [admin_config.md:926](../../../mastodon/docs/admin_config.md#L926): "#### `OMNIAUTH_ONLY` #### `ONE_CLICK_SSO_LOGIN` Enables the `Login or Register` button. Useful for instances where all authentication takes place using a single"
- `OIDC_`: no line in the documentation contains this text.

### B. Other code-like names in the requirements

A script took each word that looks like a setting, an option, a command, a file, an endpoint or a class from the requirements. It searched for the whole name in the documentation folder of the project (file contents and file names), in the system description (part C), and in the source repository of the project (file contents and file names). The repository also holds source files of documentation that are not in the documentation folder. Names that are on the fact sheet are not repeated here. A note after a name says when it is a standard name (a programming language, a library, a framework, a vendor or a standard defines it) or not a name. AI models made these notes from general knowledge. The table is an aid. It can miss a name, and it can list a word that is not a name of the product.

| Name | Where the search found it | Lines |
|---|---|---|
| `reattach_attempts` | **not found** in the documentation folder, the system description and the repository | |
| `user_id` (not a name: a placeholder, an example value or an ordinary word) | repository only (54 files). The documentation folder does not contain it. | "CHANGELOG.md:1475:- Add index to backups on `user_id` column ([mjankowski](https://github.com/mastodon/mastodon/pull/25647))"; "app/controllers/admin/users/roles_controller.rb:27: @user = User.find(params[:user_id])" |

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
