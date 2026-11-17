# Evidence for story GL-US-001

Product: gitlab

Documentation folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/gitlab/docs

Repository folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/repos/gitlab

## Story block

As a user, I want to create repositories and control who can access them so I can manage my source code securely

Acceptance criteria:

1. User creates project with visibility level
2. Repository is initialized
3. Access permissions are set
4. Clone URL is generated

## System description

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

This product has no fact sheet and no documentation excerpts in this file. Check each project-specific claim of an item by search: first the documentation folder, then the repository folder.
