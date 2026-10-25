# Dataset: Joomla (hand-curated, CVE-grounded)

Path A verdict: null — per-run d_z = −0.289, p = 0.231.

Path A N=20 result: see `60_results_path_a_reports.md` for the full `multi_run_report.json`.

---

## real_test_cases/joomla/user_stories.json

```json
{
  "project": "Joomla",
  "user_stories": [
    {
      "id": "JM-US-001",
      "title": "User Registration and Login",
      "story": "As a visitor, I want to register and login to the website so I can access member-only content",
      "acceptance_criteria": [
        "Registration form collects user details",
        "Email verification is sent",
        "User can login with credentials",
        "Password reset is available"
      ]
    },
    {
      "id": "JM-US-002",
      "title": "Article Creation and Publishing",
      "story": "As an author, I want to create and publish articles so visitors can read my content",
      "acceptance_criteria": [
        "Article editor provides formatting",
        "Category can be assigned",
        "Publishing date can be set",
        "Article appears on frontend"
      ]
    },
    {
      "id": "JM-US-003",
      "title": "Media File Upload",
      "story": "As a content manager, I want to upload images and documents so I can use them in articles",
      "acceptance_criteria": [
        "Files can be uploaded via media manager",
        "File types are validated",
        "Files are organized in folders",
        "Files can be inserted into articles"
      ]
    },
    {
      "id": "JM-US-004",
      "title": "User Group Permission Management",
      "story": "As an administrator, I want to configure user group permissions so I can control access to content and features",
      "acceptance_criteria": [
        "User groups can be created",
        "Permissions can be assigned per asset",
        "Access levels control content visibility",
        "Users inherit group permissions"
      ]
    },
    {
      "id": "JM-US-005",
      "title": "Extension Installation",
      "story": "As a super admin, I want to install extensions so I can add new functionality to the site",
      "acceptance_criteria": [
        "Extensions can be installed from package",
        "Extension settings can be configured",
        "Extensions integrate with core",
        "Extensions can be disabled/uninstalled"
      ]
    },
    {
      "id": "JM-US-006",
      "title": "Password Reset Flow",
      "story": "As a user, I want to reset my password so I can regain access if I forget it",
      "acceptance_criteria": [
        "Reset request accepts email",
        "Reset token is sent via email",
        "Token allows password change",
        "Old sessions are invalidated"
      ]
    },
    {
      "id": "JM-US-007",
      "title": "Category-Based Content Access",
      "story": "As an administrator, I want to restrict content by category so different user groups see different content",
      "acceptance_criteria": [
        "Categories have access levels",
        "Articles inherit category access",
        "Menu items respect access",
        "Unauthorized access shows error"
      ]
    },
    {
      "id": "JM-US-008",
      "title": "Admin Backend Access",
      "story": "As an administrator, I want to access the backend panel to manage the website",
      "acceptance_criteria": [
        "Backend requires authentication",
        "Admin session is separate from frontend",
        "Backend actions are logged",
        "Session timeout is enforced"
      ]
    }
  ]
}

```

---

## real_test_cases/joomla/ground_truth.json

```json
{
  "project": "Joomla",
  "description": "Ground truth security requirements derived from CVEs and OWASP ASVS for Joomla CMS",
  "sources": [
    "CVE-2025-22213 - Critical malicious file upload vulnerability",
    "CVE-2025-25227 - High authentication bypass vulnerability",
    "CVE-2025-25226 - High SQL injection vulnerability",
    "CVE-2024-40749 - Medium ACL violation",
    "OWASP ASVS v4.0"
  ],
  "ground_truth": [
    {
      "story_id": "JM-US-001",
      "requirements": [
        {
          "id": "JM-GT-001",
          "title": "Authentication Credential Security",
          "description": "Login authentication must properly validate session tokens. Bypass of authentication mechanism must be prevented (CVE-2025-25227)",
          "asvs_category": "V2: Authentication",
          "cve_reference": "CVE-2025-25227"
        },
        {
          "id": "JM-GT-002",
          "title": "Secure Password Hashing",
          "description": "Passwords must be hashed using bcrypt with cost factor 10 or higher. Legacy MD5 hashes must be migrated on login",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.4.1"
        },
        {
          "id": "JM-GT-003",
          "title": "Registration Input Validation",
          "description": "All registration inputs must be validated and sanitized. SQL injection via registration fields must be prevented (CVE-2025-25226)",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "CVE-2025-25226"
        },
        {
          "id": "JM-GT-004",
          "title": "Brute Force Protection",
          "description": "Login must implement rate limiting and account lockout. Brute force attacks must trigger progressive delays",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.2.1"
        }
      ]
    },
    {
      "story_id": "JM-US-002",
      "requirements": [
        {
          "id": "JM-GT-005",
          "title": "SQL Parameterization for Content",
          "description": "All database queries for article operations must use parameterized statements. SQL injection via article fields must be prevented",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "CVE-2025-25226"
        },
        {
          "id": "JM-GT-006",
          "title": "Content Authorship Validation",
          "description": "Article creation and modification must verify user has appropriate permissions. Author spoofing must be prevented",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "JM-GT-007",
          "title": "Content XSS Prevention",
          "description": "Article content must be sanitized on output to prevent XSS. User-supplied HTML must be filtered through allowlist",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.3.1"
        }
      ]
    },
    {
      "story_id": "JM-US-003",
      "requirements": [
        {
          "id": "JM-GT-008",
          "title": "File Upload Type Validation",
          "description": "Uploaded files must be validated by content (magic bytes) not extension. Executable files must be rejected regardless of extension (CVE-2025-22213)",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "CVE-2025-22213"
        },
        {
          "id": "JM-GT-009",
          "title": "Upload Directory Protection",
          "description": "Upload directories must have execution disabled. PHP/script files in upload directories must not execute",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "CVE-2025-22213"
        },
        {
          "id": "JM-GT-010",
          "title": "File Path Sanitization",
          "description": "Upload filenames must be sanitized to prevent path traversal. Directory escape sequences must be removed",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.3.5"
        },
        {
          "id": "JM-GT-011",
          "title": "Double Extension Prevention",
          "description": "Files with double extensions (e.g., file.php.jpg) must be rejected. MIME type spoofing must be detected",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "CVE-2025-22213"
        }
      ]
    },
    {
      "story_id": "JM-US-004",
      "requirements": [
        {
          "id": "JM-GT-012",
          "title": "ACL Enforcement Consistency",
          "description": "Access control checks must be applied consistently across all access paths. ACL bypass via parameter manipulation must be prevented (CVE-2024-40749)",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2024-40749"
        },
        {
          "id": "JM-GT-013",
          "title": "Permission Inheritance Validation",
          "description": "Permission inheritance must be calculated correctly. Child assets must not have more permissions than allowed by parent",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.2"
        },
        {
          "id": "JM-GT-014",
          "title": "Super Admin Protection",
          "description": "Super admin accounts must have additional protections. Non-super users must not be able to modify super admin settings",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.3.3"
        }
      ]
    },
    {
      "story_id": "JM-US-005",
      "requirements": [
        {
          "id": "JM-GT-015",
          "title": "Extension Package Validation",
          "description": "Extension packages must be validated before installation. Malicious code in extensions must be detected and blocked",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.1.1"
        },
        {
          "id": "JM-GT-016",
          "title": "Extension Installation Authorization",
          "description": "Extension installation must require super admin permissions. Admin users without super admin must not install extensions",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "JM-GT-017",
          "title": "Extension Integrity Verification",
          "description": "Extensions should be verified against official checksums when available. Tampered extensions should trigger warnings",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.2.5"
        }
      ]
    },
    {
      "story_id": "JM-US-006",
      "requirements": [
        {
          "id": "JM-GT-018",
          "title": "Reset Token Security",
          "description": "Password reset tokens must be cryptographically random with minimum 128 bits entropy. Tokens must be single-use and time-limited",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.5.2"
        },
        {
          "id": "JM-GT-019",
          "title": "Reset Email Enumeration Prevention",
          "description": "Password reset must not reveal whether email exists in system. Response must be identical for valid and invalid emails",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.5.4"
        },
        {
          "id": "JM-GT-020",
          "title": "Session Invalidation on Reset",
          "description": "All existing sessions must be invalidated when password is reset. Active sessions must not persist after credential change",
          "asvs_category": "V3: Session Management",
          "cve_reference": "ASVS V3.3.2"
        }
      ]
    },
    {
      "story_id": "JM-US-007",
      "requirements": [
        {
          "id": "JM-GT-021",
          "title": "Access Level Enforcement",
          "description": "Content access levels must be enforced on all retrieval paths. Direct URL access must not bypass access checks",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2024-40749"
        },
        {
          "id": "JM-GT-022",
          "title": "Category Permission Propagation",
          "description": "Category access restrictions must propagate to all contained articles. Child content must respect parent category access level",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "JM-GT-023",
          "title": "Guest vs Authenticated Separation",
          "description": "Content marked for registered users must not be accessible to guests. Authentication status must be verified before content retrieval",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.2.1"
        }
      ]
    },
    {
      "story_id": "JM-US-008",
      "requirements": [
        {
          "id": "JM-GT-024",
          "title": "Backend Session Isolation",
          "description": "Admin backend sessions must be separate from frontend sessions. Frontend session compromise must not grant backend access",
          "asvs_category": "V3: Session Management",
          "cve_reference": "ASVS V3.1.1"
        },
        {
          "id": "JM-GT-025",
          "title": "Admin Action Logging",
          "description": "All backend administrative actions must be logged with user, action, timestamp. Logs must be tamper-evident",
          "asvs_category": "V7: Error Handling and Logging",
          "cve_reference": "ASVS V7.1.1"
        },
        {
          "id": "JM-GT-026",
          "title": "Admin Session Timeout",
          "description": "Admin sessions must have configurable idle timeout (default 15 minutes). Session must lock after timeout, requiring re-authentication",
          "asvs_category": "V3: Session Management",
          "cve_reference": "ASVS V3.3.1"
        }
      ]
    }
  ]
}

```

---

## real_test_cases/joomla/system_context.yaml

```yaml
project:
  name: Joomla CMS
  description: Open-source content management system for building websites and web applications
  tech_stack:
    - language: PHP
    - database: MySQL/MariaDB/PostgreSQL
    - frontend: Bootstrap, jQuery
  security_profile: High - public CMS with extensible plugin architecture

features:
  content_management:
    - Article creation and publishing
    - Category organization
    - Media manager for files
    - Menu management
    - Module and component system

  user_management:
    - User registration and authentication
    - User groups with ACL
    - Profile management
    - Password reset workflow

  access_control:
    - Access Control Lists (ACL)
    - Viewing access levels
    - Category-based permissions
    - Frontend and backend separation

  extensions:
    - Component installation
    - Module and plugin system
    - Template/theme system
    - Language pack support

  administration:
    - Backend admin panel
    - Global configuration
    - System maintenance
    - Update management

data_sensitivity:
  critical:
    - User passwords
    - Database credentials
    - Session tokens
    - Admin access
  high:
    - User email addresses
    - Private articles
    - Configuration settings
  medium:
    - Public content
    - Media files
    - Category structure

```
