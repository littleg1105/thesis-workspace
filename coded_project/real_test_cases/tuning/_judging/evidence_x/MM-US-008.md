# Evidence for story MM-US-008

Product: mattermost

Documentation folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mattermost/docs

Repository folder: /Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/repos/mattermost

## Story block

As an admin, I want to invite guest users so external collaborators can access specific channels

Acceptance criteria:

1. Guests can be invited
2. Access is limited to specific channels
3. Guest actions are restricted
4. Guest sessions can be revoked

## System description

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

This product has no fact sheet and no documentation excerpts in this file. Check each project-specific claim of an item by search: first the documentation folder, then the repository folder.
