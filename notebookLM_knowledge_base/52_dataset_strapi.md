# Dataset: Strapi (hand-curated, CVE-grounded)

Path A verdict: negative — per-run d_z = −0.71, p = 0.036. Together with mattermost, demonstrates that the methodology cleanly identifies negative RAG effects.

Path A N=20 result: see `60_results_path_a_reports.md` for the full `multi_run_report.json`.

---

## real_test_cases/strapi/user_stories.json

```json
{
  "project": "Strapi",
  "version": "4.x",
  "description": "Headless CMS with API-first design for building content-rich applications",
  "user_stories": [
    {
      "id": "ST-US-001",
      "title": "User Registration via API",
      "story": "As a frontend developer, I want users to register accounts through the REST API so that they can access protected content and submit user-generated content",
      "acceptance_criteria": [
        "Users can POST to /auth/local/register with email, password, and username",
        "Email verification is sent upon registration",
        "User is assigned the default 'Authenticated' role",
        "Registration fails for duplicate emails or usernames"
      ]
    },
    {
      "id": "ST-US-002",
      "title": "Content API Access Control",
      "story": "As a content administrator, I want to configure which API endpoints are public and which require authentication so that sensitive content is protected",
      "acceptance_criteria": [
        "Each content type can have different permissions for public/authenticated users",
        "CRUD operations can be independently enabled/disabled per role",
        "Unauthorized requests receive 401/403 responses",
        "Permission changes take effect immediately"
      ]
    },
    {
      "id": "ST-US-003",
      "title": "Admin Authentication",
      "story": "As an administrator, I want to log into the Strapi admin panel so that I can manage content and system configuration",
      "acceptance_criteria": [
        "Admin can authenticate with email and password",
        "Failed login attempts are rate limited",
        "Session expires after inactivity",
        "Logout terminates the session"
      ]
    },
    {
      "id": "ST-US-004",
      "title": "File Upload API",
      "story": "As a content editor, I want to upload media files through the API so that I can attach images and documents to content entries",
      "acceptance_criteria": [
        "Files can be uploaded via multipart form POST",
        "File type and size restrictions are enforced",
        "Uploaded files are associated with user/content entries",
        "Files can be retrieved via public or protected URLs"
      ]
    },
    {
      "id": "ST-US-005",
      "title": "Content Field Management",
      "story": "As a developer, I want to define custom content types with various field types so that the CMS matches my application's data model",
      "acceptance_criteria": [
        "Text, number, boolean, date, and relation fields are supported",
        "Fields can be marked as required, unique, or private",
        "Private fields are not exposed in API responses",
        "Field validation rules are enforced on create/update"
      ]
    },
    {
      "id": "ST-US-006",
      "title": "API Rate Limiting",
      "story": "As a platform operator, I want to configure rate limits on API endpoints so that the system is protected from abuse and denial of service",
      "acceptance_criteria": [
        "Rate limits can be set per endpoint or globally",
        "Authenticated users can have different limits than anonymous users",
        "429 responses are returned when limits are exceeded",
        "Rate limit headers are included in responses"
      ]
    },
    {
      "id": "ST-US-007",
      "title": "Role-Based User Management",
      "story": "As an administrator, I want to create custom roles with specific permissions so that different user types have appropriate access levels",
      "acceptance_criteria": [
        "Custom roles can be created beyond default Public/Authenticated",
        "Permissions can be assigned at granular level per content type",
        "Users can be assigned to multiple roles",
        "Role changes immediately affect user permissions"
      ]
    }
  ]
}

```

---

## real_test_cases/strapi/ground_truth.json

```json
{
  "project": "Strapi",
  "description": "Ground truth security requirements derived from CVEs and OWASP ASVS for Strapi headless CMS",
  "sources": [
    "CVE-2023-38507 - Mass assignment in user registration",
    "CVE-2023-34235 - Private field exposure via t(number) prefix",
    "CVE-2023-37263 - Rate limiting bypass on admin login",
    "CVE-2025-3930 - CORS misconfiguration",
    "OWASP ASVS v4.0"
  ],
  "ground_truth": [
    {
      "story_id": "ST-US-001",
      "requirements": [
        {
          "id": "ST-GT-001",
          "title": "Registration Field Whitelist",
          "description": "The user registration endpoint must only accept explicitly whitelisted fields (email, password, username). All other fields including role, isAdmin, blocked must be rejected (CVE-2023-38507)",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "CVE-2023-38507"
        },
        {
          "id": "ST-GT-002",
          "title": "Default Role Assignment",
          "description": "New users must always be assigned the default 'Authenticated' role server-side, never from client input. Role assignment must be explicit in code, not from request body",
          "asvs_category": "V4: Access Control",
          "cve_reference": "CVE-2023-38507"
        },
        {
          "id": "ST-GT-003",
          "title": "Schema Validation on Input",
          "description": "All API inputs must be validated against a strict JSON schema. Unknown properties must be rejected with 400 Bad Request, not silently ignored",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.1.1"
        },
        {
          "id": "ST-GT-004",
          "title": "Password Strength Requirements",
          "description": "Registration must enforce minimum password strength: 8 characters, mixed case, numbers. Weak passwords must be rejected with clear error message",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.1.1"
        }
      ]
    },
    {
      "story_id": "ST-US-002",
      "requirements": [
        {
          "id": "ST-GT-005",
          "title": "Authorization Check Per Request",
          "description": "Every API request must validate user permissions against the target content type and operation. Authorization must not be cached across requests",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        },
        {
          "id": "ST-GT-006",
          "title": "Private Field Filtering",
          "description": "Fields marked as 'private' must be stripped from all API responses including error messages. Private fields must never leak via field name enumeration (CVE-2023-34235)",
          "asvs_category": "V8: Data Protection",
          "cve_reference": "CVE-2023-34235"
        },
        {
          "id": "ST-GT-007",
          "title": "Field Name Sanitization",
          "description": "Input field names must be validated against allowed patterns. Prefixes like t(number) that could expose private fields must be rejected",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "CVE-2023-34235"
        },
        {
          "id": "ST-GT-008",
          "title": "Consistent Permission Enforcement",
          "description": "Permission checks must be consistent between GET, POST, PUT, DELETE operations. Restrictions on read must also apply to write operations",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.2.1"
        }
      ]
    },
    {
      "story_id": "ST-US-003",
      "requirements": [
        {
          "id": "ST-GT-009",
          "title": "Admin Login Rate Limiting",
          "description": "Admin authentication endpoint must enforce strict rate limiting: maximum 5 attempts per IP per minute, with exponential backoff. Rate limiting must not be bypassable (CVE-2023-37263)",
          "asvs_category": "V2: Authentication",
          "cve_reference": "CVE-2023-37263"
        },
        {
          "id": "ST-GT-010",
          "title": "Brute Force Detection",
          "description": "Repeated failed login attempts must trigger account lockout after 5 failures. Lockout duration must increase with repeated lockouts",
          "asvs_category": "V2: Authentication",
          "cve_reference": "ASVS V2.2.1"
        },
        {
          "id": "ST-GT-011",
          "title": "Admin Session Security",
          "description": "Admin sessions must have shorter timeout (30 minutes idle), secure/httpOnly cookies, and binding to client IP or user agent",
          "asvs_category": "V3: Session Management",
          "cve_reference": "ASVS V3.4.1"
        },
        {
          "id": "ST-GT-012",
          "title": "Failed Login Logging",
          "description": "Failed admin login attempts must be logged with IP address, timestamp, and username attempted. Logs must be tamper-evident",
          "asvs_category": "V7: Error Handling and Logging",
          "cve_reference": "ASVS V7.1.1"
        }
      ]
    },
    {
      "story_id": "ST-US-004",
      "requirements": [
        {
          "id": "ST-GT-013",
          "title": "File Type Validation",
          "description": "Uploaded files must be validated by content (magic bytes) not just extension. Executable files and scripts must be rejected regardless of extension",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.3.1"
        },
        {
          "id": "ST-GT-014",
          "title": "Upload Path Restriction",
          "description": "Uploaded files must be stored outside web root or with execution disabled. Path traversal sequences must be sanitized from filenames",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.3.5"
        },
        {
          "id": "ST-GT-015",
          "title": "File Size Limits",
          "description": "Upload size must be limited both per-file and per-request. Oversized uploads must be rejected early before consuming server resources",
          "asvs_category": "V12: Files and Resources",
          "cve_reference": "ASVS V12.3.2"
        },
        {
          "id": "ST-GT-016",
          "title": "Secure File URLs",
          "description": "Private file URLs must be time-limited signed URLs or require authentication. Predictable URLs must not expose private files",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.3"
        }
      ]
    },
    {
      "story_id": "ST-US-005",
      "requirements": [
        {
          "id": "ST-GT-017",
          "title": "Private Field Server-Side Enforcement",
          "description": "Private field marking must be enforced server-side on all API responses. Client-side filtering is insufficient",
          "asvs_category": "V8: Data Protection",
          "cve_reference": "CVE-2023-34235"
        },
        {
          "id": "ST-GT-018",
          "title": "Required Field Validation",
          "description": "Required fields must be validated on both create and update. Null/empty values for required fields must be rejected",
          "asvs_category": "V5: Validation, Sanitization and Encoding",
          "cve_reference": "ASVS V5.1.1"
        },
        {
          "id": "ST-GT-019",
          "title": "Unique Field Enforcement",
          "description": "Unique constraints must be enforced at database level with proper indexing. Race conditions in uniqueness checks must be prevented",
          "asvs_category": "V11: Business Logic",
          "cve_reference": "ASVS V11.1.1"
        }
      ]
    },
    {
      "story_id": "ST-US-006",
      "requirements": [
        {
          "id": "ST-GT-020",
          "title": "Non-Bypassable Rate Limiting",
          "description": "Rate limiting must be implemented at infrastructure level (proxy/gateway) not just application code. Bypass via header manipulation must be prevented (CVE-2023-37263)",
          "asvs_category": "V13: API and Web Service",
          "cve_reference": "CVE-2023-37263"
        },
        {
          "id": "ST-GT-021",
          "title": "Rate Limit by Identity",
          "description": "Rate limits for authenticated users must be tracked by user ID, not just IP. Shared IPs must not allow authenticated users to exhaust limits",
          "asvs_category": "V13: API and Web Service",
          "cve_reference": "ASVS V13.2.5"
        },
        {
          "id": "ST-GT-022",
          "title": "CORS Origin Validation",
          "description": "CORS must not allow wildcard (*) origins for authenticated endpoints. Allowed origins must be explicitly whitelisted (CVE-2025-3930)",
          "asvs_category": "V14: Configuration",
          "cve_reference": "CVE-2025-3930"
        }
      ]
    },
    {
      "story_id": "ST-US-007",
      "requirements": [
        {
          "id": "ST-GT-023",
          "title": "Role Assignment Authorization",
          "description": "Role assignment to users must require admin privileges. Non-admin users must not be able to modify their own or others' roles",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.3.3"
        },
        {
          "id": "ST-GT-024",
          "title": "Permission Inheritance Safety",
          "description": "Role permission changes must not allow privilege escalation. Users cannot gain permissions exceeding their grantor's permissions",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.2"
        },
        {
          "id": "ST-GT-025",
          "title": "Permission Cache Invalidation",
          "description": "Permission changes must invalidate any cached authorization decisions immediately. Stale permission caches must not allow unauthorized access",
          "asvs_category": "V4: Access Control",
          "cve_reference": "ASVS V4.1.1"
        }
      ]
    }
  ]
}

```

---

## real_test_cases/strapi/system_context.yaml

```yaml
# System Context for Strapi
# Headless CMS with API-First Design

system:
  name: "Strapi"
  description: "Open-source headless CMS for building API-first content management systems"
  version: "4.x"
  type: "headless_cms"

architecture:
  type: "api_service"
  deployment: "cloud"
  cloud_provider: "any"

  components:
    - name: "strapi_server"
      type: "api"
      technology: "Node.js/Koa"
      description: "Main Strapi application server"

    - name: "admin_panel"
      type: "spa"
      technology: "React"
      description: "Administration interface for content management"

    - name: "database"
      type: "relational"
      technology: "PostgreSQL/MySQL/SQLite"
      description: "Content storage"

    - name: "media_storage"
      type: "object_storage"
      technology: "Local/S3/Cloudinary"
      description: "File and media uploads"

  api_types:
    - name: "REST API"
      description: "Primary content API"
      authentication: "JWT"
    - name: "GraphQL"
      description: "Alternative query interface"
      authentication: "JWT"

security:
  authentication:
    methods:
      - "local_password"
      - "oauth_providers"
      - "jwt_tokens"
    mfa_enabled: false
    session_type: "jwt"

  authorization:
    model: "rbac"
    default_roles:
      - name: "Public"
        description: "Unauthenticated users"
      - name: "Authenticated"
        description: "Logged-in users"
      - name: "Admin"
        description: "Full administrative access"

  data_classification:
    - category: "credentials"
      sensitivity: "critical"
      examples: ["admin_passwords", "jwt_secrets", "api_keys"]

    - category: "user_data"
      sensitivity: "high"
      examples: ["user_emails", "passwords", "profiles"]

    - category: "content"
      sensitivity: "variable"
      examples: ["articles", "products", "media"]

    - category: "configuration"
      sensitivity: "medium"
      examples: ["content_types", "permissions", "plugins"]

compliance:
  frameworks:
    - "OWASP ASVS"
    - "OWASP API Security Top 10"

  regulations:
    - "GDPR"

threat_model:
  assets:
    - "User credentials"
    - "Admin access"
    - "Content data"
    - "API secrets"
    - "Upload storage"

  threat_agents:
    - category: "external_attacker"
      capability: "intermediate"
      motivation: "data_theft"
      attack_vectors: ["mass_assignment", "injection", "broken_access"]

    - category: "malicious_user"
      capability: "low"
      motivation: "privilege_escalation"
      attack_vectors: ["role_manipulation", "field_tampering"]

    - category: "automated_bot"
      capability: "low"
      motivation: "spam_abuse"
      attack_vectors: ["rate_limit_bypass", "brute_force"]

known_vulnerabilities:
  - cve: "CVE-2023-38507"
    severity: "High"
    type: "Mass Assignment"
    description: "Private fields writable in user registration"

  - cve: "CVE-2023-34235"
    severity: "High"
    type: "Information Disclosure"
    description: "Private field exposure via t(number) prefix"

  - cve: "CVE-2023-37263"
    severity: "Medium"
    type: "Rate Limiting Bypass"
    description: "Admin login rate limiting bypassable"

  - cve: "CVE-2025-3930"
    severity: "High"
    type: "CORS Misconfiguration"
    description: "CORS allows unauthorized cross-origin requests"

```
