# Dataset: GitLab (hand-curated, CVE-grounded)

Path A verdict: positive — per-run d_z = +1.10, p = 0.0019. Includes CVE-2024-0402 (CVSS 9.9 arbitrary file write) and CVE-2023-7028 (CVSS 10.0 account takeover) — high-severity grounding.

Path A N=20 result: see `60_results_path_a_reports.md` for the full `multi_run_report.json`.

---

## real_test_cases/gitlab/user_stories.json

```json
{
  "project": "GitLab",
  "user_stories": [
    {
      "id": "GL-US-001",
      "title": "Repository Creation and Access",
      "story": "As a user, I want to create repositories and control who can access them so I can manage my source code securely",
      "acceptance_criteria": [
        "User creates project with visibility level",
        "Repository is initialized",
        "Access permissions are set",
        "Clone URL is generated"
      ]
    },
    {
      "id": "GL-US-002",
      "title": "Merge Request Creation and Assignment",
      "story": "As a developer, I want to create merge requests and assign reviewers so my code changes can be reviewed",
      "acceptance_criteria": [
        "MR is created from branch",
        "Reviewers can be assigned",
        "Approvers can approve MR",
        "MR can be merged when approved"
      ]
    },
    {
      "id": "GL-US-003",
      "title": "CI/CD Pipeline Execution",
      "story": "As a developer, I want to run CI/CD pipelines to build and test my code automatically",
      "acceptance_criteria": [
        "Pipeline runs on push",
        "Jobs execute in defined stages",
        "Variables are injected securely",
        "Artifacts are stored"
      ]
    },
    {
      "id": "GL-US-004",
      "title": "Workspace File Operations",
      "story": "As a developer, I want to use workspaces to edit files directly in GitLab",
      "acceptance_criteria": [
        "Workspace can be created",
        "Files can be edited",
        "Changes can be committed",
        "Workspace runs in isolated environment"
      ]
    },
    {
      "id": "GL-US-005",
      "title": "Project Variable Management",
      "story": "As a project maintainer, I want to manage CI/CD variables so pipelines can access secrets securely",
      "acceptance_criteria": [
        "Variables can be created",
        "Variables can be masked",
        "Protected variables respect branch protection",
        "Variables are injected into jobs"
      ]
    },
    {
      "id": "GL-US-006",
      "title": "API Token Authentication",
      "story": "As a developer, I want to generate API tokens so I can interact with GitLab programmatically",
      "acceptance_criteria": [
        "Personal access tokens can be created",
        "Token scopes can be configured",
        "Tokens can be revoked",
        "Token usage is logged"
      ]
    },
    {
      "id": "GL-US-007",
      "title": "Issue Creation and Assignment",
      "story": "As a user, I want to create issues and assign them to team members so we can track work",
      "acceptance_criteria": [
        "Issues can be created with labels",
        "Assignees can be set",
        "Due dates can be configured",
        "Issue visibility respects project settings"
      ]
    },
    {
      "id": "GL-US-008",
      "title": "Group Permission Management",
      "story": "As a group owner, I want to manage member permissions so I can control access across projects",
      "acceptance_criteria": [
        "Members can be added with roles",
        "Role inheritance works across subgroups",
        "Permissions can be restricted",
        "Access can be time-limited"
      ]
    }
  ]
}

```

---

## real_test_cases/gitlab/ground_truth.json

```json
{
  "project": "GitLab",
  "description": "Ground truth security requirements derived from CVEs and OWASP ASVS for GitLab DevOps platform",
  "sources": [
    "CVE-2024-0402 - Arbitrary file write via workspace creation (CVSS 9.9)",
    "CVE-2023-7028 - Account takeover without user interaction (CVSS 10.0)",
    "CVE-2023-5933 - Arbitrary API PUT via unsanitized username input",
    "CVE-2024-0456 - Unauthorized MR assignee changes",
    "OWASP ASVS v4.0"
  ],
  "ground_truth": [
    {
      "story_id": "GL-US-001",
      "requirements": [
        {
          "id": "GL-GT-001",
          "title": "Repository Visibility Enforcement",
          "description": "Repository visibility settings (private, internal, public) must be enforced on all access paths including API, web, and Git protocols",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "GL-GT-002",
          "title": "Clone Authorization Check",
          "description": "Repository clone operations must verify user has at least Reporter access. Unauthorized clone attempts must be blocked with 403",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.2.1"
        },
        {
          "id": "GL-GT-003",
          "title": "Project Namespace Validation",
          "description": "Project namespace and path must be validated to prevent injection attacks. Special characters must be sanitized",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.1.1"
        }
      ]
    },
    {
      "story_id": "GL-US-002",
      "requirements": [
        {
          "id": "GL-GT-004",
          "title": "MR Assignee Authorization",
          "description": "Merge request assignees must be validated to have at least Guest access to the project. Non-members must not be assignable (CVE-2024-0456)",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2024-0456"
        },
        {
          "id": "GL-GT-005",
          "title": "MR Approval Permission Check",
          "description": "Only users with approval permission can approve merge requests. Approval from unqualified users must be rejected",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.2.1"
        },
        {
          "id": "GL-GT-006",
          "title": "Protected Branch Merge Restriction",
          "description": "Merging to protected branches must verify user has merge permission. Force merge attempts must be blocked",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        }
      ]
    },
    {
      "story_id": "GL-US-003",
      "requirements": [
        {
          "id": "GL-GT-007",
          "title": "Pipeline Configuration Validation",
          "description": "CI/CD pipeline YAML must be validated before execution. Malicious configurations must be rejected",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.1.1"
        },
        {
          "id": "GL-GT-008",
          "title": "Secret Variable Masking",
          "description": "Masked CI/CD variables must never appear in job logs or artifacts. Variable values must be redacted in all output",
          "asvs_category": "V8: Data Protection",
          "cve_reference": "ASVS V8.3.1"
        },
        {
          "id": "GL-GT-009",
          "title": "Runner Isolation",
          "description": "CI/CD jobs must run in isolated environments. Jobs from different projects must not access each other's data",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.3.1"
        }
      ]
    },
    {
      "story_id": "GL-US-004",
      "requirements": [
        {
          "id": "GL-GT-010",
          "title": "Workspace File Path Validation",
          "description": "Workspace file operations must validate paths to prevent arbitrary file write. Path traversal sequences must be blocked (CVE-2024-0402)",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "CVE-2024-0402"
        },
        {
          "id": "GL-GT-011",
          "title": "Workspace Sandbox Enforcement",
          "description": "Workspace operations must be confined to designated directories. Escape from workspace root must be prevented",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "CVE-2024-0402"
        },
        {
          "id": "GL-GT-012",
          "title": "Workspace Access Control",
          "description": "Workspace creation and access must verify user has developer permissions. Unauthorized workspace access must be blocked",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        }
      ]
    },
    {
      "story_id": "GL-US-005",
      "requirements": [
        {
          "id": "GL-GT-013",
          "title": "Variable Encryption at Rest",
          "description": "CI/CD variables must be encrypted at rest with application-level encryption. Database compromise must not expose plaintext secrets",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.1.1"
        },
        {
          "id": "GL-GT-014",
          "title": "Protected Variable Scope Enforcement",
          "description": "Protected variables must only be injected into protected branches/tags. Unprotected pipelines must not receive protected variables",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.2.2"
        },
        {
          "id": "GL-GT-015",
          "title": "Variable Management Authorization",
          "description": "Variable creation and modification must require maintainer permissions. Developers must not be able to access or modify variables",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        }
      ]
    },
    {
      "story_id": "GL-US-006",
      "requirements": [
        {
          "id": "GL-GT-016",
          "title": "Token Secure Generation",
          "description": "API tokens must be generated with cryptographically secure random generator. Tokens must have sufficient entropy (minimum 256 bits)",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.5.1"
        },
        {
          "id": "GL-GT-017",
          "title": "Token Scope Enforcement",
          "description": "API operations must verify token has required scope. Out-of-scope operations must be rejected with 403",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.2"
        },
        {
          "id": "GL-GT-018",
          "title": "Token Revocation Immediacy",
          "description": "Token revocation must take effect immediately. Revoked tokens must not grant any access on subsequent requests",
          "asvs_category": "V3: Session Management",
          "cve_reference": "ASVS V3.3.2"
        }
      ]
    },
    {
      "story_id": "GL-US-007",
      "requirements": [
        {
          "id": "GL-GT-019",
          "title": "Issue Visibility Enforcement",
          "description": "Issue visibility must respect project visibility and confidential flag. Confidential issues must only be visible to participants and project members",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "GL-GT-020",
          "title": "Issue Assignment Validation",
          "description": "Issue assignees must be validated to have project access. External users must not be assignable to private projects",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2024-0456"
        },
        {
          "id": "GL-GT-021",
          "title": "Issue Input Sanitization",
          "description": "Issue title and description must be sanitized to prevent XSS. Markdown rendering must escape dangerous content",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.3.1"
        }
      ]
    },
    {
      "story_id": "GL-US-008",
      "requirements": [
        {
          "id": "GL-GT-022",
          "title": "Username Input Sanitization",
          "description": "Username inputs in API requests must be sanitized to prevent injection attacks. Malicious usernames must not allow API manipulation (CVE-2023-5933)",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "CVE-2023-5933"
        },
        {
          "id": "GL-GT-023",
          "title": "Role Assignment Authorization",
          "description": "Role assignment must verify actor has owner or admin permissions. Self-elevation of roles must be prevented",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.3.3"
        },
        {
          "id": "GL-GT-024",
          "title": "Session Security for Account Changes",
          "description": "Critical account changes must validate current session state. Account takeover via session manipulation must be prevented (CVE-2023-7028)",
          "asvs_category": "V3: Session Management",
          "cve_reference": "CVE-2023-7028"
        }
      ]
    }
  ]
}

```

---

## real_test_cases/gitlab/system_context.yaml

```yaml
project:
  name: GitLab
  description: Complete DevOps platform providing Git repository management, CI/CD pipelines, issue tracking, and project management
  tech_stack:
    - language: Ruby
    - framework: Ruby on Rails
    - database: PostgreSQL
    - frontend: Vue.js
    - cache: Redis
    - search: Elasticsearch
  security_profile: Critical - source code hosting with CI/CD execution capabilities

features:
  repository_management:
    - Git repository hosting
    - Branch protection rules
    - Merge request workflows
    - Code review and approvals
    - Repository mirroring

  ci_cd:
    - Pipeline execution with YAML configuration
    - Runner management (shared, specific)
    - Environment variables and secrets
    - Deployment to environments
    - Artifact storage

  access_control:
    - Role-based access (Owner, Maintainer, Developer, Reporter, Guest)
    - Group and project level permissions
    - Protected branches and tags
    - Deploy tokens and keys
    - API token management

  collaboration:
    - Issue tracking and boards
    - Merge request discussions
    - Wiki pages
    - Snippets (code sharing)
    - User mentions and notifications

  security_features:
    - Vulnerability scanning
    - Secret detection
    - License compliance
    - Container scanning
    - Dependency scanning

data_sensitivity:
  critical:
    - Source code repositories
    - CI/CD secrets and variables
    - Deploy keys and tokens
    - SSH keys
  high:
    - API tokens
    - Pipeline configurations
    - User credentials
    - Issue contents
  medium:
    - Project metadata
    - User profiles
    - Public repositories

```
