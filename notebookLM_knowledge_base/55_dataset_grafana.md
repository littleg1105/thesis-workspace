# Dataset: Grafana (hand-curated, CVE-grounded)

Path A verdict: null — per-run d_z = −0.120, p = 0.681.

Path A N=20 result: see `60_results_path_a_reports.md` for the full `multi_run_report.json`.

---

## real_test_cases/grafana/user_stories.json

```json
{
  "project": "Grafana",
  "user_stories": [
    {
      "id": "GR-US-001",
      "title": "Data Source Configuration",
      "story": "As an admin, I want to configure data sources with credentials so dashboards can query metrics",
      "acceptance_criteria": [
        "Data source type can be selected",
        "Connection settings are configured",
        "Credentials are stored securely",
        "Connection can be tested"
      ]
    },
    {
      "id": "GR-US-002",
      "title": "Dashboard Creation and Sharing",
      "story": "As a user, I want to create dashboards and share them with my team so we can visualize data together",
      "acceptance_criteria": [
        "Panels can be added to dashboard",
        "Dashboard can be saved",
        "Permissions can be set",
        "Dashboard can be shared via link"
      ]
    },
    {
      "id": "GR-US-003",
      "title": "Alert Rule Configuration",
      "story": "As an editor, I want to create alert rules so I'm notified when metrics exceed thresholds",
      "acceptance_criteria": [
        "Alert conditions can be defined",
        "Notification channels can be selected",
        "Alert is triggered when condition met",
        "Alert history is recorded"
      ]
    },
    {
      "id": "GR-US-004",
      "title": "User and Team Management",
      "story": "As an org admin, I want to manage users and teams so I can control access to dashboards",
      "acceptance_criteria": [
        "Users can be invited to org",
        "Teams can be created",
        "Roles can be assigned",
        "Permissions are enforced"
      ]
    },
    {
      "id": "GR-US-005",
      "title": "Plugin Installation",
      "story": "As an admin, I want to install plugins so I can extend Grafana's functionality",
      "acceptance_criteria": [
        "Plugins can be installed from catalog",
        "Plugin settings can be configured",
        "Plugins integrate with dashboards",
        "Plugins can be updated/removed"
      ]
    },
    {
      "id": "GR-US-006",
      "title": "API Token Generation",
      "story": "As a user, I want to generate API tokens so I can automate Grafana operations",
      "acceptance_criteria": [
        "Service account can be created",
        "Token can be generated",
        "Token permissions are scoped",
        "Token can be revoked"
      ]
    },
    {
      "id": "GR-US-007",
      "title": "Dashboard Export and Import",
      "story": "As an editor, I want to export and import dashboards so I can transfer configurations",
      "acceptance_criteria": [
        "Dashboard can be exported as JSON",
        "JSON can be imported to create dashboard",
        "Variables are preserved",
        "Data source mappings handled"
      ]
    },
    {
      "id": "GR-US-008",
      "title": "Explore Query Interface",
      "story": "As a user, I want to use Explore to run ad-hoc queries against data sources",
      "acceptance_criteria": [
        "Query can be entered",
        "Results are visualized",
        "Query history is saved",
        "Data source permissions respected"
      ]
    }
  ]
}

```

---

## real_test_cases/grafana/ground_truth.json

```json
{
  "project": "Grafana",
  "description": "Ground truth security requirements derived from CVEs and OWASP ASVS for Grafana monitoring platform",
  "sources": [
    "CVE-2024-11741 - Integration misconfiguration exposed to viewers",
    "CVE-2024-7870 - Organization admin could elevate privileges globally",
    "Multiple Stored XSS vulnerabilities in trace attributes, alerts, dashboards",
    "Directory traversal CVE for CSV file access",
    "OWASP ASVS v4.0"
  ],
  "ground_truth": [
    {
      "story_id": "GR-US-001",
      "requirements": [
        {
          "id": "GR-GT-001",
          "title": "Credential Encryption at Rest",
          "description": "Data source credentials (passwords, API keys, tokens) must be encrypted at rest using strong encryption (AES-256). Database compromise must not expose plaintext credentials",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.1.1"
        },
        {
          "id": "GR-GT-002",
          "title": "Credential Access Restriction",
          "description": "Data source credentials must only be accessible to admins. Viewers and editors must not be able to retrieve or view stored credentials (CVE-2024-11741)",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2024-11741"
        },
        {
          "id": "GR-GT-003",
          "title": "Connection Test Authorization",
          "description": "Data source connection testing must verify user has admin permissions. Test functionality must not bypass credential protection",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        }
      ]
    },
    {
      "story_id": "GR-US-002",
      "requirements": [
        {
          "id": "GR-GT-004",
          "title": "Dashboard Permission Enforcement",
          "description": "Dashboard access must enforce folder and dashboard-level permissions. Unauthorized users must not be able to view, edit, or delete dashboards",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "GR-GT-005",
          "title": "Dashboard Content Sanitization",
          "description": "Dashboard JSON content must be sanitized to prevent stored XSS. Malicious scripts in panel titles or descriptions must be neutralized",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "Stored XSS CVEs"
        },
        {
          "id": "GR-GT-006",
          "title": "Shared Link Token Security",
          "description": "Dashboard share links must use cryptographically secure tokens. Links must be revocable and have configurable expiration",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.5.1"
        }
      ]
    },
    {
      "story_id": "GR-US-003",
      "requirements": [
        {
          "id": "GR-GT-007",
          "title": "Alert Rule Input Sanitization",
          "description": "Alert rule names, labels, and annotations must be sanitized to prevent XSS. Alert content must be properly escaped when rendered",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "Stored XSS CVEs"
        },
        {
          "id": "GR-GT-008",
          "title": "Notification Channel Secret Protection",
          "description": "Notification channel secrets (webhook URLs, API keys) must be encrypted. Secrets must not appear in API responses",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.1.1"
        },
        {
          "id": "GR-GT-009",
          "title": "Alert Creation Authorization",
          "description": "Alert rule creation must verify user has editor permissions for the data source. Viewers must not be able to create alerts",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        }
      ]
    },
    {
      "story_id": "GR-US-004",
      "requirements": [
        {
          "id": "GR-GT-010",
          "title": "Role Assignment Boundary",
          "description": "Organization admins must not be able to assign roles beyond organization scope. Global admin elevation must be prevented (CVE-2024-7870)",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2024-7870"
        },
        {
          "id": "GR-GT-011",
          "title": "Cross-Organization Isolation",
          "description": "Users in one organization must not access resources in other organizations. Organization boundaries must be strictly enforced",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.3.1"
        },
        {
          "id": "GR-GT-012",
          "title": "User Invitation Security",
          "description": "User invitations must use secure tokens with expiration. Invitation links must be single-use and organization-scoped",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.5.2"
        }
      ]
    },
    {
      "story_id": "GR-US-005",
      "requirements": [
        {
          "id": "GR-GT-013",
          "title": "Plugin Signature Verification",
          "description": "Plugins must be cryptographically signed. Unsigned or tampered plugins must be rejected by default",
          "asvs_category": "V6: Stored Cryptography",
          "cve_reference": "ASVS V6.2.5"
        },
        {
          "id": "GR-GT-014",
          "title": "Plugin Sandbox Isolation",
          "description": "Plugins must run in isolated contexts. Plugins must not be able to access other plugins' data or bypass security controls",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.3.1"
        },
        {
          "id": "GR-GT-015",
          "title": "Plugin Installation Authorization",
          "description": "Plugin installation must require server admin permissions. Organization admins must not be able to install system-wide plugins",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        }
      ]
    },
    {
      "story_id": "GR-US-006",
      "requirements": [
        {
          "id": "GR-GT-016",
          "title": "Service Account Permission Scoping",
          "description": "Service account tokens must be scopable to specific permissions. Tokens must not inherit full user permissions automatically",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.2"
        },
        {
          "id": "GR-GT-017",
          "title": "Token Rotation Support",
          "description": "Service account tokens must support rotation. Old tokens must be invalidatable without disrupting service",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.5.3"
        },
        {
          "id": "GR-GT-018",
          "title": "Token Audit Logging",
          "description": "All API token usage must be logged with timestamp, endpoint, and result. Logs must be tamper-evident",
          "asvs_category": "V7: Error Handling and Logging",
          "cve_reference": "ASVS V7.1.1"
        }
      ]
    },
    {
      "story_id": "GR-US-007",
      "requirements": [
        {
          "id": "GR-GT-019",
          "title": "Dashboard JSON Schema Validation",
          "description": "Imported dashboard JSON must be validated against schema. Malformed or malicious JSON must be rejected",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.1.1"
        },
        {
          "id": "GR-GT-020",
          "title": "Import Permission Verification",
          "description": "Dashboard import must verify user has create permission in target folder. Unauthorized imports must be blocked",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "GR-GT-021",
          "title": "Export Credential Stripping",
          "description": "Dashboard exports must strip all embedded credentials. Data source secrets must never appear in exported JSON",
          "asvs_category": "V8: Data Protection",
          "cve_reference": "ASVS V8.3.1"
        }
      ]
    },
    {
      "story_id": "GR-US-008",
      "requirements": [
        {
          "id": "GR-GT-022",
          "title": "Query Data Source Authorization",
          "description": "Explore queries must verify user has query permission for the data source. Unauthorized data source access must be blocked",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "GR-GT-023",
          "title": "Trace Attribute Sanitization",
          "description": "Trace attributes displayed in Explore must be sanitized. XSS via trace attribute values must be prevented",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "Stored XSS CVEs"
        },
        {
          "id": "GR-GT-024",
          "title": "File Path Traversal Prevention",
          "description": "Explore CSV file downloads must sanitize paths. Directory traversal attacks must be prevented",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "Directory Traversal CVE"
        }
      ]
    }
  ]
}

```

---

## real_test_cases/grafana/system_context.yaml

```yaml
project:
  name: Grafana
  description: Open-source analytics and monitoring platform with dashboards, alerting, and data source integrations
  tech_stack:
    - language: Go (backend), TypeScript (frontend)
    - database: SQLite/MySQL/PostgreSQL
    - frontend: React
  security_profile: High - accesses sensitive monitoring data and credentials

features:
  visualization:
    - Dashboard creation and management
    - Panel types (graphs, tables, gauges)
    - Variables and templating
    - Dashboard sharing and embedding

  data_sources:
    - Multiple data source types (Prometheus, InfluxDB, Elasticsearch, SQL)
    - Data source credential management
    - Query builder and editor
    - Alerting rules on data

  access_control:
    - Role-based access (Admin, Editor, Viewer)
    - Organization management
    - Team-based permissions
    - Folder-level access control

  alerting:
    - Alert rule configuration
    - Notification channels
    - Alert history and silencing
    - Multi-dimensional alerting

  integrations:
    - Plugin system for data sources and panels
    - API for automation
    - SSO integration (OAuth, SAML, LDAP)
    - Provisioning via config files

data_sensitivity:
  critical:
    - Data source credentials (database passwords, API keys)
    - Service account tokens
    - Encryption keys
  high:
    - Alert notification secrets
    - User credentials
    - API tokens
  medium:
    - Dashboard configurations
    - Query data
    - User preferences

```
