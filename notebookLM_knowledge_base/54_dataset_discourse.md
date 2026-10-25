# Dataset: Discourse (hand-curated, CVE-grounded)

Path A verdict: null — per-run d_z = +0.011, p = 0.816.

Path A N=20 result: see `60_results_path_a_reports.md` for the full `multi_run_report.json`.

---

## real_test_cases/discourse/user_stories.json

```json
{
  "project": "Discourse",
  "user_stories": [
    {
      "id": "DC-US-001",
      "title": "User Registration and Email Verification",
      "story": "As a visitor, I want to register for a forum account so I can participate in discussions",
      "acceptance_criteria": [
        "User provides email, username, and password",
        "Email verification is sent",
        "Account is activated after verification",
        "User starts at Trust Level 0"
      ]
    },
    {
      "id": "DC-US-002",
      "title": "Topic Creation with Category Access",
      "story": "As a user, I want to create topics in categories I have access to so I can start discussions",
      "acceptance_criteria": [
        "User selects accessible category",
        "Topic title and body are provided",
        "Topic is created with user as author",
        "Category permissions are enforced"
      ]
    },
    {
      "id": "DC-US-003",
      "title": "Private Message Sending",
      "story": "As a user, I want to send private messages to other users so we can communicate privately",
      "acceptance_criteria": [
        "User selects message recipients",
        "Message content is composed",
        "Message is delivered to recipients only",
        "Recipients can reply"
      ]
    },
    {
      "id": "DC-US-004",
      "title": "File Upload in Posts",
      "story": "As a user, I want to upload images and files in my posts so I can share content",
      "acceptance_criteria": [
        "Supported file types can be uploaded",
        "File size limits are enforced",
        "Files are accessible in the post",
        "Image previews are generated"
      ]
    },
    {
      "id": "DC-US-005",
      "title": "Login-Required Site Access",
      "story": "As a site admin, I want to make my forum login-required so only registered users can view content",
      "acceptance_criteria": [
        "Anonymous users cannot view content",
        "Login page is displayed to visitors",
        "Authenticated users see all allowed content",
        "Homepage respects login requirement"
      ]
    },
    {
      "id": "DC-US-006",
      "title": "Moderator Post Flagging Review",
      "story": "As a moderator, I want to review flagged posts so I can take appropriate action on reported content",
      "acceptance_criteria": [
        "Flagged posts appear in review queue",
        "Moderator can approve or reject flags",
        "Action options include delete, edit, warn",
        "Flag resolution is logged"
      ]
    },
    {
      "id": "DC-US-007",
      "title": "Admin Screened Email Management",
      "story": "As an admin, I want to manage screened emails list so I can block spam registrations",
      "acceptance_criteria": [
        "Emails can be added to block list",
        "Wildcard patterns are supported",
        "Blocked emails cannot register",
        "Only admins can view the list"
      ]
    },
    {
      "id": "DC-US-008",
      "title": "User Group Permission Assignment",
      "story": "As an admin, I want to create groups with specific permissions so I can control access to categories",
      "acceptance_criteria": [
        "Groups can be created with names",
        "Category permissions assigned per group",
        "Users can be added to groups",
        "Permissions are enforced on access"
      ]
    }
  ]
}

```

---

## real_test_cases/discourse/ground_truth.json

```json
{
  "project": "Discourse",
  "description": "Ground truth security requirements derived from CVEs and OWASP ASVS for Discourse forum platform",
  "sources": [
    "CVE-2025-46813 - Content visibility checks not applied to homepage in login-required sites",
    "CVE-2024-52589 - Moderators could view screened emails without permission",
    "CVE-2024-55948 - Users with lower privileges accessing restricted functionality",
    "OWASP ASVS v4.0"
  ],
  "ground_truth": [
    {
      "story_id": "DC-US-001",
      "requirements": [
        {
          "id": "DC-GT-001",
          "title": "Email Verification Enforcement",
          "description": "User accounts must remain restricted until email verification is completed. Unverified accounts must not be able to post or message",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.1.4"
        },
        {
          "id": "DC-GT-002",
          "title": "Registration Rate Limiting",
          "description": "Registration endpoint must enforce rate limiting per IP to prevent mass account creation. Excessive registrations must trigger CAPTCHA or blocking",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.2.1"
        },
        {
          "id": "DC-GT-003",
          "title": "Username Uniqueness Validation",
          "description": "Usernames must be unique and validated against reserved names and homoglyph attacks. Similar-looking usernames must be prevented",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.1.1"
        },
        {
          "id": "DC-GT-004",
          "title": "Secure Password Storage",
          "description": "Passwords must be hashed with bcrypt or Argon2 with appropriate cost factor. Plaintext passwords must never be stored or logged",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.4.1"
        }
      ]
    },
    {
      "story_id": "DC-US-002",
      "requirements": [
        {
          "id": "DC-GT-005",
          "title": "Category Permission Enforcement",
          "description": "Topic creation must verify user has create permission for target category. Unauthorized users must receive 403 Forbidden response",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "DC-GT-006",
          "title": "Trust Level Requirement Check",
          "description": "Topic creation must verify user meets minimum trust level for category. Trust level bypass attempts must be blocked",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.2.1"
        },
        {
          "id": "DC-GT-007",
          "title": "Content Sanitization",
          "description": "Topic content must be sanitized to prevent XSS attacks. HTML injection and script execution must be blocked",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.3.1"
        }
      ]
    },
    {
      "story_id": "DC-US-003",
      "requirements": [
        {
          "id": "DC-GT-008",
          "title": "PM Recipient Authorization",
          "description": "Private messages must only be delivered to specified recipients. Recipients must have PM enabled and not have blocked sender",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "DC-GT-009",
          "title": "PM Content Access Control",
          "description": "PM content must only be accessible to participants. Database queries must filter by participant membership",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.2.2"
        },
        {
          "id": "DC-GT-010",
          "title": "PM Rate Limiting",
          "description": "PM sending must be rate-limited per user and trust level. New users must have stricter limits to prevent spam",
          "asvs_category": "V13: API and Web Service",
          "cve_reference": "ASVS V13.2.5"
        }
      ]
    },
    {
      "story_id": "DC-US-004",
      "requirements": [
        {
          "id": "DC-GT-011",
          "title": "Upload File Type Validation",
          "description": "Uploaded files must be validated by content magic bytes, not just extension. Executable and dangerous file types must be rejected",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.3.1"
        },
        {
          "id": "DC-GT-012",
          "title": "Upload Path Traversal Prevention",
          "description": "Upload filenames must be sanitized to prevent path traversal attacks. Files must be stored with generated safe names",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.3.5"
        },
        {
          "id": "DC-GT-013",
          "title": "Image Processing Security",
          "description": "Image processing must be sandboxed or use safe libraries. Image bomb and malicious image attacks must be prevented",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.3.4"
        }
      ]
    },
    {
      "story_id": "DC-US-005",
      "requirements": [
        {
          "id": "DC-GT-014",
          "title": "Login-Required Homepage Protection",
          "description": "When login-required mode is enabled, homepage content must not be visible to unauthenticated users. All content endpoints must respect this setting (CVE-2025-46813)",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2025-46813"
        },
        {
          "id": "DC-GT-015",
          "title": "Consistent Authentication Check",
          "description": "Authentication status must be checked consistently across all routes when login-required is enabled. No routes should bypass this check",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2025-46813"
        },
        {
          "id": "DC-GT-016",
          "title": "API Access Control for Login-Required",
          "description": "API endpoints must enforce login-required setting equally to web routes. JSON and RSS feeds must respect login requirement",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2025-46813"
        }
      ]
    },
    {
      "story_id": "DC-US-006",
      "requirements": [
        {
          "id": "DC-GT-017",
          "title": "Moderator Role Verification",
          "description": "Moderator actions must verify user has moderator role for the specific category. Category-scoped moderators must not affect other categories",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "DC-GT-018",
          "title": "Moderation Action Logging",
          "description": "All moderation actions must be logged with actor, action, target, timestamp. Logs must be tamper-evident and auditable",
          "asvs_category": "V7: Error Handling and Logging",
          "cve_reference": "ASVS V7.1.1"
        },
        {
          "id": "DC-GT-019",
          "title": "Flag Queue Access Restriction",
          "description": "Flagged content review queue must only be accessible to users with review permissions. Non-moderators must not see flagged content details",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.2.1"
        }
      ]
    },
    {
      "story_id": "DC-US-007",
      "requirements": [
        {
          "id": "DC-GT-020",
          "title": "Admin-Only Screened Email Access",
          "description": "Screened emails list must only be viewable and editable by admins. Moderators without admin privileges must not access this list (CVE-2024-52589)",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2024-52589"
        },
        {
          "id": "DC-GT-021",
          "title": "Sensitive Admin Endpoints Protection",
          "description": "All admin-only endpoints must verify admin role before processing. Role checks must not be bypassable via parameter manipulation",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2024-52589"
        },
        {
          "id": "DC-GT-022",
          "title": "Admin Action Audit Trail",
          "description": "Changes to screened lists must be logged with admin identity and timestamp. Audit logs must be preserved and protected",
          "asvs_category": "V7: Error Handling and Logging",
          "cve_reference": "ASVS V7.1.1"
        }
      ]
    },
    {
      "story_id": "DC-US-008",
      "requirements": [
        {
          "id": "DC-GT-023",
          "title": "Permission Inheritance Safety",
          "description": "Group permissions must not allow privilege escalation. Users cannot gain permissions exceeding their granting admin's permissions",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2024-55948"
        },
        {
          "id": "DC-GT-024",
          "title": "Group Membership Authorization",
          "description": "Adding users to groups must verify the actor has group management permissions. Self-adding to privileged groups must be prevented",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2024-55948"
        },
        {
          "id": "DC-GT-025",
          "title": "Permission Cache Invalidation",
          "description": "Group permission changes must invalidate affected user sessions immediately. Cached permissions must not grant revoked access",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        }
      ]
    }
  ]
}

```

---

## real_test_cases/discourse/system_context.yaml

```yaml
project:
  name: Discourse
  description: Open-source community forum platform with modern discussion features, moderation tools, and extensive plugin ecosystem
  tech_stack:
    - language: Ruby
    - framework: Ruby on Rails
    - database: PostgreSQL
    - frontend: Ember.js
    - cache: Redis
  security_profile: High - public forums with user-generated content and moderation

features:
  user_management:
    - User registration with email verification
    - OAuth/OIDC social login integration
    - Trust level system (0-4) based on activity
    - User profile customization
    - Two-factor authentication support

  content_creation:
    - Topic and post creation
    - Rich text editor with markdown support
    - Image and file uploads in posts
    - Quote and reply threading
    - Post editing with revision history

  access_control:
    - Category-based visibility (public, restricted, staff-only)
    - Group membership with permissions
    - Role hierarchy (Admin, Moderator, Regular, Member)
    - Private messages (PM) between users
    - Login-required site mode

  moderation:
    - Post flagging and review queue
    - User suspension and silencing
    - Screened emails, IPs, and words
    - Topic closing and archiving
    - Post editing by moderators

  plugins_and_integration:
    - Plugin system for extensibility
    - Webhook integrations
    - API for external access
    - Custom theme components
    - SSO integration

data_sensitivity:
  critical:
    - User passwords and 2FA secrets
    - Admin credentials
    - API keys
  high:
    - Private messages
    - User email addresses
    - Screened email lists
    - Moderation logs
  medium:
    - Public posts and topics
    - User profiles
    - Category configurations

```
