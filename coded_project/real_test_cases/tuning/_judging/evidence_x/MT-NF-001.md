# Evidence for story MT-NF-001

Product: mastodon

Documentation folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mastodon/docs

Repository folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/repos/mastodon

## Story block

As a journalist, I want my private messages to other users to be unreadable by anyone who runs the servers, so that my sources can share sensitive details safely.

Acceptance criteria:

1. Only the sender and the chosen recipients can read the text of a private message.
2. People who run the sender's server or the recipient's server cannot read the stored message text.
3. A user can restore access to old private messages after signing in on a new device.
4. Replies between the same people stay grouped so the user can follow the exchange in order.

## System description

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

This product has no fact sheet and no documentation excerpts in this file. Check each project-specific claim of an item by search: first the documentation folder, then the repository folder.
