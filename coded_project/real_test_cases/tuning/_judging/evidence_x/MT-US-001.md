# Evidence for story MT-US-001

Product: mastodon

Documentation folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mastodon/docs

Repository folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/repos/mastodon

## Story block

As a visitor, I want to create a Mastodon account so I can join the social network

Acceptance criteria:

1. Registration form collects email and password
2. Email verification is required
3. Username is validated
4. Account is created upon verification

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
