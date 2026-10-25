# Dataset: Mattermost (hand-curated, CVE-grounded)

Path A verdict: STRONGEST NEGATIVE — per-run d_z = −0.99, p = 0.0007. The 'RAG hurts' poster project. The most interesting probe for predictors of when RAG actively damages performance.

Path A N=20 result: see `60_results_path_a_reports.md` for the full `multi_run_report.json`.

---

## real_test_cases/mattermost/user_stories.json

```json
{
  "project": "Mattermost",
  "user_stories": [
    {
      "id": "MM-US-001",
      "title": "User Authentication via OIDC",
      "story": "As a user, I want to login using my corporate identity provider so I can access Mattermost with SSO",
      "acceptance_criteria": [
        "User clicks SSO login button",
        "Redirect to identity provider",
        "Token exchange completes",
        "User session is created"
      ]
    },
    {
      "id": "MM-US-002",
      "title": "Channel Search and Access",
      "story": "As a user, I want to search for channels including archived ones so I can find relevant conversations",
      "acceptance_criteria": [
        "Search returns matching channels",
        "Results respect team membership",
        "Archived channels are searchable",
        "Private channels show only to members"
      ]
    },
    {
      "id": "MM-US-003",
      "title": "SSO Mobile Login",
      "story": "As a mobile user, I want to login with SSO so I can access Mattermost on my phone",
      "acceptance_criteria": [
        "Mobile app opens SSO flow",
        "Redirect tokens are secure",
        "Session is created on mobile",
        "Credentials are not exposed"
      ]
    },
    {
      "id": "MM-US-004",
      "title": "Boards Import/Export",
      "story": "As a user, I want to import and export board data so I can transfer project information",
      "acceptance_criteria": [
        "Boards can be exported to file",
        "Files can be imported",
        "Data integrity is maintained",
        "Permissions are preserved"
      ]
    },
    {
      "id": "MM-US-005",
      "title": "File Attachment Upload",
      "story": "As a user, I want to attach files to my messages so I can share documents with my team",
      "acceptance_criteria": [
        "Files can be attached to messages",
        "File types are validated",
        "Files are scanned for malware",
        "Download links are generated"
      ]
    },
    {
      "id": "MM-US-006",
      "title": "Team and Channel Creation",
      "story": "As a team admin, I want to create teams and channels so I can organize my workspace",
      "acceptance_criteria": [
        "Teams can be created",
        "Channels can be added to teams",
        "Permissions can be configured",
        "Members can be invited"
      ]
    },
    {
      "id": "MM-US-007",
      "title": "Bot and Integration Setup",
      "story": "As an admin, I want to set up bots and integrations so I can automate workflows",
      "acceptance_criteria": [
        "Bot accounts can be created",
        "Access tokens are generated",
        "Webhooks can be configured",
        "Permissions are scoped"
      ]
    },
    {
      "id": "MM-US-008",
      "title": "Guest Account Management",
      "story": "As an admin, I want to invite guest users so external collaborators can access specific channels",
      "acceptance_criteria": [
        "Guests can be invited",
        "Access is limited to specific channels",
        "Guest actions are restricted",
        "Guest sessions can be revoked"
      ]
    }
  ]
}

```

---

## real_test_cases/mattermost/ground_truth.json

```json
{
  "project": "Mattermost",
  "description": "Ground truth security requirements derived from CVEs and OWASP ASVS for Mattermost collaboration platform",
  "sources": [
    "CVE-2025-12419 - Critical OAuth state parameter validation failure in OIDC",
    "CVE-2025-11777 - High authorization bypass allowing access to other teams' channel metadata",
    "CVE-2025-59480 - High SSO credential theft via redirect token in mobile app",
    "CVE-2025-20051 - Critical (9.9) arbitrary file read via Boards import/export",
    "OWASP ASVS v4.0"
  ],
  "ground_truth": [
    {
      "story_id": "MM-US-001",
      "requirements": [
        {
          "id": "MM-GT-001",
          "title": "OAuth State Parameter Validation",
          "description": "OAuth state parameter must be cryptographically random and validated on callback. State parameter bypass must be prevented (CVE-2025-12419)",
          "asvs_category": "V2: Authentication",
          "cve_reference": "CVE-2025-12419"
        },
        {
          "id": "MM-GT-002",
          "title": "Token Exchange Security",
          "description": "Authorization code exchange must verify state matches original request. Token injection attacks must be prevented",
          "asvs_category": "V2: Authentication",
          "cve_reference": "CVE-2025-12419"
        },
        {
          "id": "MM-GT-003",
          "title": "OIDC Provider Validation",
          "description": "OIDC provider responses must be validated for issuer, audience, and signature. Token tampering must be detected",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.8.2"
        }
      ]
    },
    {
      "story_id": "MM-US-002",
      "requirements": [
        {
          "id": "MM-GT-004",
          "title": "Team Membership Authorization",
          "description": "Channel search must verify user is member of target team. Non-members must not see team's channel metadata (CVE-2025-11777)",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2025-11777"
        },
        {
          "id": "MM-GT-005",
          "title": "Archived Channel Access Control",
          "description": "Archived channel search must respect team membership. Guest users must not access archived private channels",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2025-11777"
        },
        {
          "id": "MM-GT-006",
          "title": "Private Channel Enumeration Prevention",
          "description": "Private channel names must not be disclosed to non-members. Search results must filter based on membership",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2025-11777"
        }
      ]
    },
    {
      "story_id": "MM-US-003",
      "requirements": [
        {
          "id": "MM-GT-007",
          "title": "Mobile SSO Token Verification",
          "description": "Redirect tokens from SSO flow must verify origin is from trusted Mattermost server. Tokens from untrusted sources must be rejected (CVE-2025-59480)",
          "asvs_category": "V2: Authentication",
          "cve_reference": "CVE-2025-59480"
        },
        {
          "id": "MM-GT-008",
          "title": "SSO Redirect Security",
          "description": "SSO redirect URLs must be validated against allowlist. Redirects to attacker-controlled domains must be prevented",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "CVE-2025-59480"
        },
        {
          "id": "MM-GT-009",
          "title": "Mobile Session Security",
          "description": "Mobile sessions must use secure storage. Session tokens must not be extractable by other apps",
          "asvs_category": "V3: Session Management",
          "cve_reference": "ASVS V3.1.1"
        }
      ]
    },
    {
      "story_id": "MM-US-004",
      "requirements": [
        {
          "id": "MM-GT-010",
          "title": "Import File Path Validation",
          "description": "Board import files must validate all file paths. Path traversal allowing arbitrary file read must be prevented (CVE-2025-20051)",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "CVE-2025-20051"
        },
        {
          "id": "MM-GT-011",
          "title": "Import Archive Sandboxing",
          "description": "Import archive extraction must be sandboxed. Symlink and hardlink attacks must be prevented",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "CVE-2025-20051"
        },
        {
          "id": "MM-GT-012",
          "title": "Export Content Filtering",
          "description": "Board exports must filter sensitive data. System files and other users' data must not be includable in exports",
          "asvs_category": "V8: Data Protection",
          "cve_reference": "CVE-2025-20051"
        }
      ]
    },
    {
      "story_id": "MM-US-005",
      "requirements": [
        {
          "id": "MM-GT-013",
          "title": "File Type Validation",
          "description": "Uploaded files must be validated by content not just extension. Dangerous file types must be blocked",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.3.1"
        },
        {
          "id": "MM-GT-014",
          "title": "File Storage Isolation",
          "description": "Uploaded files must be stored in isolated location. Path traversal in filenames must be prevented",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.3.5"
        },
        {
          "id": "MM-GT-015",
          "title": "File Access Authorization",
          "description": "File downloads must verify user has access to the channel. Direct URL access must not bypass permissions",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        }
      ]
    },
    {
      "story_id": "MM-US-006",
      "requirements": [
        {
          "id": "MM-GT-016",
          "title": "Team Creation Authorization",
          "description": "Team creation must verify user has appropriate system permissions. Unauthorized team creation must be blocked",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "MM-GT-017",
          "title": "Channel Permission Enforcement",
          "description": "Channel operations must verify user role (admin, member, guest). Role-based restrictions must be enforced",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.2.1"
        },
        {
          "id": "MM-GT-018",
          "title": "Member Invitation Security",
          "description": "Member invitations must use secure tokens. Invitation links must be single-use and time-limited",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.5.2"
        }
      ]
    },
    {
      "story_id": "MM-US-007",
      "requirements": [
        {
          "id": "MM-GT-019",
          "title": "Bot Token Scope Restriction",
          "description": "Bot access tokens must be scopable to specific channels and permissions. Full system access must require explicit configuration",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.2"
        },
        {
          "id": "MM-GT-020",
          "title": "Webhook Secret Protection",
          "description": "Webhook URLs must be treated as secrets. Webhook endpoints must validate request signatures",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.1.1"
        },
        {
          "id": "MM-GT-021",
          "title": "Integration Rate Limiting",
          "description": "Bot and integration API calls must be rate limited. DoS via excessive integration activity must be prevented",
          "asvs_category": "V13: API and Web Service",
          "cve_reference": "ASVS V13.2.5"
        }
      ]
    },
    {
      "story_id": "MM-US-008",
      "requirements": [
        {
          "id": "MM-GT-022",
          "title": "Guest Channel Restriction",
          "description": "Guest accounts must only access explicitly granted channels. Guests must not see or access other channels",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "MM-GT-023",
          "title": "Guest Action Limitation",
          "description": "Guest accounts must have restricted actions (no team admin, limited integrations). Privilege escalation must be prevented",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.2.1"
        },
        {
          "id": "MM-GT-024",
          "title": "Guest Session Management",
          "description": "Guest sessions must have shorter expiration. Admin must be able to revoke all guest sessions immediately",
          "asvs_category": "V3: Session Management",
          "cve_reference": "ASVS V3.3.1"
        }
      ]
    }
  ]
}

```

---

## real_test_cases/mattermost/system_context.yaml

```yaml
project:
  name: Mattermost
  description: Open-source team collaboration platform for secure messaging, file sharing, and integrations
  tech_stack:
    - language: Go (backend), TypeScript/React (frontend)
    - database: PostgreSQL/MySQL
    - websocket: Real-time messaging
  security_profile: High - enterprise team communication with sensitive data

features:
  messaging:
    - Direct messages
    - Public and private channels
    - Threaded conversations
    - Message editing and deletion
    - Emoji reactions

  team_management:
    - Team creation and membership
    - Channel organization
    - Role-based permissions
    - Guest accounts
    - System admin controls

  file_sharing:
    - File upload in messages
    - Image preview generation
    - File search
    - Export functionality

  integrations:
    - Webhook support
    - Slash commands
    - Bot accounts
    - OAuth apps
    - Plugin system

  authentication:
    - Local authentication
    - OAuth/OIDC providers
    - LDAP/SAML integration
    - Multi-factor authentication
    - SSO support

data_sensitivity:
  critical:
    - User credentials
    - OAuth secrets
    - API tokens
    - SSO credentials
  high:
    - Private channel messages
    - Direct messages
    - File attachments
    - User information
  medium:
    - Public channel messages
    - Team metadata
    - Channel configurations

```
