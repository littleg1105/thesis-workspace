# Evidence for story MT-FT-002

Product: mastodon

Documentation folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mastodon/docs

Repository folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/repos/mastodon

## Story block

As an administrator, I want to let our staff sign in to our social media server through the company identity provider, so that people use one trusted login and no one can fake an identity.

Acceptance criteria:

1. Only login statements that carry a valid signature from the company identity provider are accepted, and unsigned ones are rejected.
2. The identity provider's public certificate or its fingerprint is configured, so the server can check who really sent each login statement.
3. The server's own private key and certificate are stored safely and are never shown in logs or shared with users.
4. Sensitive parts of the login statement can be hidden from anyone who intercepts it, by turning on encryption of these statements.
5. Each account is linked to a stable user identifier, and the email address is trusted as verified only when this is a deliberate choice.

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
