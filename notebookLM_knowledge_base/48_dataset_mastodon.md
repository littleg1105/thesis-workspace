# Dataset: Mastodon (hand-curated, CVE-grounded)

Path A verdict: STRONGEST POSITIVE — per-run d_z = +1.69, p = 0.0002. Notable because the KB has only 10 chunks — this is the data point that falsified the 'RAG benefit needs large KB' hypothesis.

Path A N=20 result: see `60_results_path_a_reports.md` for the full `multi_run_report.json`.

---

## real_test_cases/mastodon/user_stories.json

```json
{
  "project": "Mastodon",
  "user_stories": [
    {
      "id": "MT-US-001",
      "title": "User Registration and Verification",
      "story": "As a visitor, I want to create a Mastodon account so I can join the social network",
      "acceptance_criteria": [
        "Registration form collects email and password",
        "Email verification is required",
        "Username is validated",
        "Account is created upon verification"
      ]
    },
    {
      "id": "MT-US-002",
      "title": "Media Attachment Upload",
      "story": "As a user, I want to upload images and videos with my posts so I can share media content",
      "acceptance_criteria": [
        "Images can be attached to posts",
        "Videos are transcoded for playback",
        "Alt text can be added",
        "Media is processed securely"
      ]
    },
    {
      "id": "MT-US-003",
      "title": "Post Visibility Control",
      "story": "As a user, I want to control who can see my posts so I can manage my privacy",
      "acceptance_criteria": [
        "Public posts appear on timelines",
        "Followers-only posts restricted",
        "Direct messages reach only recipients",
        "Unlisted posts hidden from timelines"
      ]
    },
    {
      "id": "MT-US-004",
      "title": "oEmbed Preview Cards",
      "story": "As a user, I want to see preview cards for links I share so others can see link summaries",
      "acceptance_criteria": [
        "Links are fetched for metadata",
        "Preview card is generated",
        "Title and image are displayed",
        "External content is fetched safely"
      ]
    },
    {
      "id": "MT-US-005",
      "title": "LDAP Authentication",
      "story": "As an instance admin, I want to enable LDAP login so users can authenticate with corporate credentials",
      "acceptance_criteria": [
        "LDAP server can be configured",
        "Users can login with LDAP credentials",
        "LDAP attributes are mapped",
        "Fallback to local auth if LDAP fails"
      ]
    },
    {
      "id": "MT-US-006",
      "title": "OIDC Provider Integration",
      "story": "As a user, I want to login using my existing identity provider so I don't need a separate password",
      "acceptance_criteria": [
        "OIDC providers can be configured",
        "OAuth flow redirects to provider",
        "Tokens are validated",
        "Account is linked to provider"
      ]
    },
    {
      "id": "MT-US-007",
      "title": "Federation with Remote Instances",
      "story": "As a user, I want to follow users on other instances so I can see their posts in my timeline",
      "acceptance_criteria": [
        "Remote users can be searched",
        "Follow request is sent via ActivityPub",
        "Remote posts appear in timeline",
        "Interactions are federated"
      ]
    },
    {
      "id": "MT-US-008",
      "title": "Admin Moderation Tools",
      "story": "As an admin, I want to moderate content and users so I can maintain community standards",
      "acceptance_criteria": [
        "Reports can be reviewed",
        "Users can be suspended",
        "Content can be removed",
        "Moderation actions are logged"
      ]
    }
  ]
}

```

---

## real_test_cases/mastodon/ground_truth.json

```json
{
  "project": "Mastodon",
  "description": "Ground truth security requirements derived from CVEs and Cure53 audit for Mastodon federated social network",
  "sources": [
    "CVE-2023-36460 - Critical arbitrary file write/overwrite in media processing",
    "CVE-2023-36459 - Critical XSS via oEmbed preview cards",
    "CVE-2023-36461 - High LDAP injection in login endpoint",
    "CVE-2023-36462 - Medium DoS via slow HTTP responses",
    "Cure53 Security Audit",
    "OWASP ASVS v4.0"
  ],
  "ground_truth": [
    {
      "story_id": "MT-US-001",
      "requirements": [
        {
          "id": "MT-GT-001",
          "title": "Email Verification Enforcement",
          "description": "Account functionality must be restricted until email is verified. Unverified accounts must not be able to post or follow",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.1.4"
        },
        {
          "id": "MT-GT-002",
          "title": "Username Validation",
          "description": "Usernames must be validated against allowed characters. Reserved names and look-alike characters must be blocked",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.1.1"
        },
        {
          "id": "MT-GT-003",
          "title": "Password Strength Requirements",
          "description": "Passwords must meet minimum complexity requirements. Common passwords must be rejected",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.1.1"
        }
      ]
    },
    {
      "story_id": "MT-US-002",
      "requirements": [
        {
          "id": "MT-GT-004",
          "title": "Media File Content Validation",
          "description": "Uploaded media files must be validated by content (magic bytes) not just MIME type. File type spoofing must be detected and rejected (CVE-2023-36460)",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "CVE-2023-36460"
        },
        {
          "id": "MT-GT-005",
          "title": "Upload Path Isolation",
          "description": "Media processing must store files only in designated upload directories. Path traversal and arbitrary file write must be prevented (CVE-2023-36460)",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "CVE-2023-36460"
        },
        {
          "id": "MT-GT-006",
          "title": "Media Processing Sandbox",
          "description": "Image/video processing must be sandboxed or use safe libraries. Malicious media exploits must not compromise server",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "CVE-2023-36460"
        },
        {
          "id": "MT-GT-007",
          "title": "Upload Storage Outside Webroot",
          "description": "Uploaded files must be stored outside web root or with execution disabled. Uploaded scripts must not be executable",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.3.5"
        }
      ]
    },
    {
      "story_id": "MT-US-003",
      "requirements": [
        {
          "id": "MT-GT-008",
          "title": "Visibility Enforcement at API Level",
          "description": "Post visibility settings must be enforced at API level. Direct messages must only be visible to participants",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "MT-GT-009",
          "title": "Federation Visibility Respect",
          "description": "Visibility settings must be communicated and respected in federation. Remote instances must honor visibility flags",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.2.1"
        },
        {
          "id": "MT-GT-010",
          "title": "Direct Message Privacy",
          "description": "Direct messages must be encrypted in transit and only delivered to specified recipients. DM leakage must be prevented",
          "asvs_category": "V8: Data Protection",
          "cve_reference": "ASVS V8.1.1"
        }
      ]
    },
    {
      "story_id": "MT-US-004",
      "requirements": [
        {
          "id": "MT-GT-011",
          "title": "oEmbed Content Sanitization",
          "description": "oEmbed preview card content must be sanitized before rendering. XSS via oEmbed metadata must be prevented (CVE-2023-36459)",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "CVE-2023-36459"
        },
        {
          "id": "MT-GT-012",
          "title": "External Fetch SSRF Prevention",
          "description": "URL fetching for preview cards must prevent SSRF. Internal network addresses must be blocked",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.2.6"
        },
        {
          "id": "MT-GT-013",
          "title": "HTML Sanitization for Cards",
          "description": "HTML content in oEmbed responses must be sanitized through allowlist. Script injection must be blocked",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "CVE-2023-36459"
        }
      ]
    },
    {
      "story_id": "MT-US-005",
      "requirements": [
        {
          "id": "MT-GT-014",
          "title": "LDAP Injection Prevention",
          "description": "LDAP bind DN and search filters must be properly escaped. User input must not allow LDAP injection (CVE-2023-36461)",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "CVE-2023-36461"
        },
        {
          "id": "MT-GT-015",
          "title": "LDAP Connection Security",
          "description": "LDAP connections must use TLS/LDAPS. Plaintext LDAP must be disabled by default",
          "asvs_category": "V9: Communication",
          "cve_reference": "ASVS V9.1.1"
        },
        {
          "id": "MT-GT-016",
          "title": "LDAP Credential Protection",
          "description": "LDAP bind credentials must be stored encrypted. Credentials must not appear in logs or error messages",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.1.1"
        }
      ]
    },
    {
      "story_id": "MT-US-006",
      "requirements": [
        {
          "id": "MT-GT-017",
          "title": "OAuth State Parameter Validation",
          "description": "OAuth state parameter must be validated to prevent CSRF. State must be cryptographically random and bound to session",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.8.1"
        },
        {
          "id": "MT-GT-018",
          "title": "Token Validation Security",
          "description": "OIDC tokens must be validated for signature, expiration, and audience. Token tampering must be detected",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.8.2"
        },
        {
          "id": "MT-GT-019",
          "title": "Provider Redirect Validation",
          "description": "OAuth redirect URIs must be validated strictly. Open redirect to attacker-controlled domains must be prevented",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.1.5"
        }
      ]
    },
    {
      "story_id": "MT-US-007",
      "requirements": [
        {
          "id": "MT-GT-020",
          "title": "ActivityPub Signature Verification",
          "description": "Incoming ActivityPub messages must have HTTP signatures verified. Unsigned or invalid signatures must be rejected",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.2.1"
        },
        {
          "id": "MT-GT-021",
          "title": "Federation Rate Limiting",
          "description": "Incoming federation requests must be rate limited per instance. DoS via excessive federation requests must be prevented",
          "asvs_category": "V13: API and Web Service",
          "cve_reference": "CVE-2023-36462"
        },
        {
          "id": "MT-GT-022",
          "title": "Remote Actor Validation",
          "description": "Remote actors must be validated against their originating instance. Actor spoofing from different domains must be prevented",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.7.1"
        }
      ]
    },
    {
      "story_id": "MT-US-008",
      "requirements": [
        {
          "id": "MT-GT-023",
          "title": "Admin Action Authorization",
          "description": "Moderation actions must verify admin or moderator role. Privilege escalation to admin must be prevented",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "MT-GT-024",
          "title": "Moderation Audit Trail",
          "description": "All moderation actions must be logged with actor, action, target, and timestamp. Logs must be tamper-evident",
          "asvs_category": "V7: Error Handling and Logging",
          "cve_reference": "ASVS V7.1.1"
        },
        {
          "id": "MT-GT-025",
          "title": "Appeal Process Security",
          "description": "User appeals must be accessible only to the appealing user and admins. Appeal content must not leak to other users",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.2.1"
        }
      ]
    }
  ]
}

```

---

## real_test_cases/mastodon/system_context.yaml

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
