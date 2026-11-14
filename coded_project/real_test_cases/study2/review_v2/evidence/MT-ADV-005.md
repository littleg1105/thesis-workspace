# Evidence for MT-ADV-005: Follower-synchronization endpoint security

This file is the same for each requirement of this story.

### A. Documentation excerpts for the identifiers of the fact sheet

For each identifier: up to three places in the documentation, each with two lines before and after. The search is a plain text search.

- `followers_synchronization` (2 lines in the documentation):
  - [spec_activitypub.md:910](../../../mastodon/docs/spec_activitypub.md#L910): "Collection-Synchronization: collectionId="https://social.sitedethib.com/users/Thib/followers", url="https://social.sitedethib.com/users/Thib/followers_synchronization", digest="b08ab6951c7d6cc2b91e17ebd9557da7fae02489728e9332fcb3a97748244d50" ```"
  - [spec_activitypub.md:917](../../../mastodon/docs/spec_activitypub.md#L917): "```http GET https://social.sitedethib.com/users/Thib/followers_synchronization HTTP/1.1 Signature: ... # a signature from an account on mastodon.social"
- `followers_synchronisation`: no line in the documentation contains this text.
- `/api/v1/follows/synchronize`: no line in the documentation contains this text.
- `Collection-Synchronization` (2 lines in the documentation):
  - [spec_activitypub.md:888](../../../mastodon/docs/spec_activitypub.md#L888): "Mastodon has a concept of "followers-only" posts, but expanding the followers collection is currently handled at the destination rather than at the origin (i.e., not with explicit addressing). Therefore, a mechanism to detect synchronization issues and correct them is needed. This mechanism must work on partial followers collections, rather than the full collection (which may not be public information). This collect…"
  - [spec_activitypub.md:908](../../../mastodon/docs/spec_activitypub.md#L908): "```http POST https://mastodon.social/users/foo/inbox HTTP/1.1 Collection-Synchronization: collectionId="https://social.sitedethib.com/users/Thib/followers", url="https://social.sitedethib.com/users/Thib/followers_synchronization","

### B. Other code-like names in the requirements

A script took each word that looks like a setting, an option, a command, a file, an endpoint or a class from the requirements. It searched for the whole name in the documentation folder of the project (file contents and file names), in the system description (part C), and in the source repository of the project (file contents and file names). The repository also holds source files of documentation that are not in the documentation folder. Names that are on the fact sheet are not repeated here. A note after a name says when it is a standard name (a programming language, a library, a framework, a vendor or a standard defines it) or not a name. AI models made these notes from general knowledge. The table is an aid. It can miss a name, and it can list a word that is not a name of the product.

| Name | Where the search found it | Lines |
|---|---|---|
| `digest` | documentation. | [spec_activitypub.md:892](../../../mastodon/docs/spec_activitypub.md#L892): "- `url` = a URL to a partial collection containing the identifier of every one of the sender's followers residing on the receiver's instance. MUST reside on the same domain as the actor itself, and SHOULD be only accessible with a signed query from the receiv…"; [spec_activitypub.md:896](../../../mastodon/docs/spec_activitypub.md#L896): "The digest is calculated by:"; [spec_activitypub.md:902](../../../mastodon/docs/spec_activitypub.md#L902): "For multiple followers, each SHA256 digest is XORed with the others. For example, with followers A and B: `digest = SHA256(A) XOR SHA256(B)`." (10 lines in total) |
| `http-signature` (standard name: IETF HTTP Signatures draft (draft-cavage-http-signatures)) | repository only (1 file). The documentation folder does not contain it. | "app/lib/signature_parser.rb:20: # Old versions of node-http-signature add an incorrect "Signature " prefix to the header" |
| `http_signature_draft.rb` | repository only (1 file). The documentation folder does not contain it. | "file: app/lib/http_signature_draft.rb" |
| `Net::HTTP` (standard name: Ruby standard library) | repository only (1 file). The documentation folder does not contain it. | "spec/support/fasp/provider_request_helper.rb:26: request = "Net::HTTP::#{method.to_s.classify}".constantize.new(URI(url), headers)" |
| `open_timeout` (standard name: Ruby standard library (Net::HTTP)) | **not found** in the documentation folder, the system description and the repository | |
| `publicKey` (standard name: W3ID Security Vocabulary (used with ActivityPub)) | documentation. | [spec_activitypub.md:270](../../../mastodon/docs/spec_activitypub.md#L270): "publicKey : Required for signatures. See [Public key](#publicKey)."; [spec_activitypub.md:352](../../../mastodon/docs/spec_activitypub.md#L352): "- [sec:publicKey (`https://w3id.org/security#publicKey`)](https://w3id.org/security#publicKey) - [sec:publicKeyPem (`https://w3id.org/security#publicKeyPem`)](https://w3id.org/security#publicKeyPem)"; [spec_activitypub.md:538](../../../mastodon/docs/spec_activitypub.md#L538): "### Public key {#publicKey}" (11 lines in total) |
| `read_timeout` (standard name: Ruby standard library (Net::HTTP)) | repository only (2 files). The documentation folder does not contain it. | "app/lib/request.rb:44: raise HTTP::TimeoutError, "Read timed out after #{@read_timeout} seconds" if timeout"; "app/lib/request.rb:58: timeout = true unless @socket.to_io.wait_readable([remaining_time, @read_timeout].min)" |
| `routes.rb` (standard name: Rails) | repository only (1 file). The documentation folder does not contain it. | "file: config/routes.rb" |
| `Signature` (standard name: IETF HTTP Signatures draft (draft-cavage-http-signatures)) | documentation. It is also in the system description (part C). The story text also contains it. | [spec_activitypub.md:888](../../../mastodon/docs/spec_activitypub.md#L888): "When delivering a message to a remote user, an optional `Collection-Synchronization` HTTP header is attached, following the same syntax as the `Signature` header, with the following attributes:"; [spec_activitypub.md:918](../../../mastodon/docs/spec_activitypub.md#L918): "GET https://social.sitedethib.com/users/Thib/followers_synchronization HTTP/1.1 Signature: ... # a signature from an account on mastodon.social"; [spec_security.md:18](../../../mastodon/docs/spec_security.md#L18): "Historically, Mastodon uses a proposed draft standard called [HTTP Signatures](https://datatracker.ietf.org/doc/html/draft-cavage-http-signatures). This is a specification for signing HTTP messages by using a `Signature:` header with your HTTP request." (18 lines in total) |
| `use_ssl` (standard name: Ruby standard library (Net::HTTP)) | **not found** in the documentation folder, the system description and the repository | |
| `WebFinger` (standard name: IETF RFC 7033) | documentation. | [spec_activitypub.md:152](../../../mastodon/docs/spec_activitypub.md#L152): "tag[].name : The plain-text WebFinger address of a profile Mention (`@user` or `@user@domain`), or the plain-text Hashtag (`#tag`), or the custom Emoji shortcode (`:thounking:`)"; [spec_activitypub.md:241](../../../mastodon/docs/spec_activitypub.md#L241): "preferredUsername : Used for WebFinger lookup. Must be unique on the domain, and must correspond to a WebFinger `acct:` URI."; [spec_webfinger.md:2](../../../mastodon/docs/spec_webfinger.md#L2): "--- title: WebFinger description: Translate `user@domain` mentions to actor profile URIs." (15 lines in total) |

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

- [spec_activitypub.md](../../../mastodon/docs/spec_activitypub.md) (928 lines)
