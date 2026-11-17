# Manual reading: KC-S2-003 (112 requirements, mixed, the option is hidden)

**Story.** Keep the LDAP bind password out of the realm configuration. As a realm administrator, I want the LDAP bind credential used by user federation to come from a secret store rather than being typed into the admin console, so that it never sits in plaintext inside the realm configuration or its exports.

**Criteria.**
1. The admin console field references the secret by a placeholder instead of the value
2. Secrets can be supplied as mounted files on Kubernetes or from a Java keystore
3. Secrets are scoped per realm following the documented naming convention
4. Realm and secret names containing underscores resolve correctly
5. The same mechanism covers the SMTP password and identity-provider client secrets

## R001

**Title.** Support Vault SPI for Secret Storage

**Description.** The system shall support the Vault SPI to store sensitive credentials, specifically providing out-of-the-box implementations for a plain-text file-based vault and a Java KeyStore-based vault.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and Java KeyStore-based vault (passage 1).

**Acceptance criteria.**
- The system can be built with the file-based vault enabled.
- The system can be built with the Java KeyStore-based vault enabled.
- Secrets can be retrieved from these vaults by the application.

**Implementation notes.** Use the build options `--vault=file` or `--vault=keystore` as described in the documentation.

## R002

**Title.** Allow Placeholder References for Secrets in Admin Console

**Description.** The Administration Console shall allow administrators to reference secrets stored in the vault using placeholders (e.g., ${vault.secretname}) instead of entering plaintext values for LDAP bind credentials, SMTP passwords, and OIDC client secrets.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password, LDAP Bind Credential, and OIDC identity providers Client Secret (passage 2). It also shows the placeholder format ${vault.realm-name_alias} (passage 6).

**Acceptance criteria.**
- The LDAP Bind Credential field accepts a placeholder string.
- The SMTP Password field accepts a placeholder string.
- The OIDC Client Secret field accepts a placeholder string.
- Plaintext values are not required if a valid placeholder is provided.

**Implementation notes.** Implement a resolver that intercepts configuration values starting with '${vault.' and replaces them with the actual secret from the configured vault before use.

## R003

**Title.** Handle Underscores in Realm and Secret Names

**Description.** The vault resolution logic shall correctly handle realm and secret names containing underscores by doubling all underscores in the name components to distinguish them from the separator underscore.

**Rationale.** The documentation states that to process the secret correctly, you double all underscores in the <secretname> and <realmname> when `REALM_UNDERSCORE_KEY` key resolver is used, and they are separated by a single underscore (passage 7).

**Acceptance criteria.**
- A realm named `sso_realm` and secret `ldap_credential` resolves to the file `sso__realm_ldap__credential`.
- The system correctly distinguishes between a separator underscore and an underscore within a name component.

**Implementation notes.** Ensure the key resolver implementation doubles underscores in both the realm name and the secret name before concatenating them with a single underscore.

## R004

**Title.** Secret referencing via placeholders in Administration Console

**Description.** The Administration Console must allow users to reference secrets using placeholders instead of plaintext values for SMTP Mail server Password, LDAP Bind Credentials, and OIDC identity providers Client Secret.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password, LDAP Bind Credential, and OIDC identity providers Client Secret in the Administration Console (passage 2). Secrets can be accessed via placeholders like '${vault.realm-name_alias}' (passage 6) or '${vault.ldapBc}' (passage 8).

**Acceptance criteria.**
- The SMTP Mail server Password field accepts a vault placeholder.
- The LDAP Bind Credential field accepts a vault placeholder.
- The OIDC identity providers Client Secret field accepts a vault placeholder.

**Implementation notes.** (none)

## R005

**Title.** Handle Underscores in Realm and Secret Names

**Description.** The system shall correctly resolve secret names and realm names that contain underscores by doubling all underscores in the name components, separating the realm and secret with a single underscore.

**Rationale.** The documentation states that to process the secret correctly, all underscores in the <secretname> are doubled, and when `REALM_UNDERSCORE_KEY` is used, underscores in <realmname> are also doubled, with <secretname> and <realmname> separated by a single underscore (passage 7).

**Acceptance criteria.**
- For realm `sso_realm` and secret `ldap_credential`, the system looks for file `sso__realm_ldap__credential`.
- For realm `myrealm` and secret `mysecret`, the system looks for file `myrealm_mysecret`.
- The system correctly maps the placeholder `${vault.ldap_credential}` in realm `sso_realm` to the correct file.

**Implementation notes.** Ensure the key resolver logic implements the doubling of underscores as described.

## R006

**Title.** Secret placeholder usage in Administration Console

**Description.** The Administration Console must allow users to reference secrets using placeholders instead of entering plaintext values for sensitive configuration fields.

**Rationale.** The documentation states that secrets stored in the vaults can be used in the Administration Console for SMTP Mail server Password, LDAP Bind Credential, and OIDC identity providers Client Secret (passage 2). Secrets can be accessed via placeholders like '${vault.realm-name_alias}' (passage 6) or '${vault.ldapBc}' (passage 8).

**Acceptance criteria.**
- The SMTP Mail server Password field accepts a vault placeholder.
- The LDAP Bind Credential field accepts a vault placeholder.
- The OIDC identity providers Client Secret field accepts a vault placeholder.

**Implementation notes.** (none)

## R007

**Title.** Realm-scoped secret naming convention

**Description.** For the file-based vault, secrets must follow a naming convention that scopes them to a specific realm.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis in Keycloak, requiring the naming convention '${vault.<realmname>_<secretname>}' (passage 5).

**Acceptance criteria.**
- File-based secrets are identified by a name containing the realm name and the secret name.

**Implementation notes.** (none)

## R008

**Title.** Realm-scoped Secret Naming and Underscore Resolution

**Description.** Secrets in the file-based vault must follow a per-realm naming convention and correctly resolve names containing underscores.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis using the naming convention ${vault.<realmname>_<secretname>} (passage 5). To process secrets correctly, all underscores in the <secretname> must be doubled, and when using the REALM_UNDERSCORE_KEY key resolver, underscores in <realmname> are also doubled and separated from <secretname> by a single underscore (passage 7).

**Acceptance criteria.**
- A secret for realm 'sso_realm' with name 'ldap_credential' resolves to the file name 'sso__realm_ldap__credential' (passage 7).
- Secrets are scoped per realm according to the documented naming convention (passage 5).

**Implementation notes.** The default key resolver is REALM_UNDERSCORE_KEY (passage 6).

## R009

**Title.** Realm-scoped secret naming convention

**Description.** Secrets in the file-based vault must follow a naming convention that scopes them per realm using the format ${vault.<realmname>_<secretname>}.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis in Keycloak, which requires a naming convention for the file: ${vault.<realmname>_<secretname>} (passage 5).

**Acceptance criteria.**
- Secrets are scoped per realm.
- The naming convention ${vault.<realmname>_<secretname>} is enforced for file-based secrets.

**Implementation notes.** (none)

## R010

**Title.** Extend Vault Support to SMTP and OIDC Secrets

**Description.** The same vault mechanism used for LDAP bind credentials must be available for obtaining the SMTP Mail server Password and the OIDC identity providers Client Secret.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password and the OIDC identity providers Client Secret (passage 2).

**Acceptance criteria.**
- The SMTP configuration field in the Admin Console accepts a vault placeholder.
- The OIDC Identity Provider configuration field for Client Secret accepts a vault placeholder.
- These secrets are resolved from the configured Vault at runtime.

**Implementation notes.** Ensure the SMTP and OIDC provider configurations check for the vault placeholder syntax similar to the LDAP provider.

## R011

**Title.** Underscore resolution in secret names

**Description.** The system must correctly process secret names by doubling all underscores in the <secretname>, and when using the REALM_UNDERSCORE_KEY key resolver, doubling underscores in <realmname> and separating the realm and secret name with a single underscore.

**Rationale.** The documentation states that to process the secret correctly, the system doubles all underscores in the <secretname>. When REALM_UNDERSCORE_KEY key resolver is used, underscores in <realmname> are also doubled and <secretname> and <realmname> is separated by a single underscore (passage 7).

**Acceptance criteria.**
- Underscores in <secretname> are doubled during processing.
- When using REALM_UNDERSCORE_KEY, underscores in <realmname> are doubled.
- When using REALM_UNDERSCORE_KEY, <realmname> and <secretname> are separated by a single underscore.

**Implementation notes.** (none)

## R012

**Title.** Realm-scoped secret naming and underscore resolution

**Description.** Secrets must be scoped per realm using a specific naming convention and must correctly resolve names containing underscores by doubling them.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis using the naming convention '${vault.<realmname>_<secretname>}' (passage 5). To process secrets correctly, all underscores in the <secretname> must be doubled, and when using the REALM_UNDERSCORE_KEY resolver, underscores in <realmname> are also doubled and separated from the <secretname> by a single underscore (passage 7).

**Acceptance criteria.**
- A secret for realm 'sso_realm' with name 'ldap_credential' resolves to 'sso__realm_ldap__credential' (passage 7).
- Secrets are correctly identified based on the realm they belong to.

**Implementation notes.** (none)

## R013

**Title.** Allow Vault References in Admin Console Fields

**Description.** The Administration Console shall allow the LDAP Bind Credential, SMTP Mail server Password, and OIDC identity provider Client Secret fields to accept a placeholder referencing a vault secret instead of a plaintext value.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password, the LDAP Bind Credential, and the OIDC identity providers Client Secret (passage 2).

**Acceptance criteria.**
- The LDAP Bind Credential field accepts a vault placeholder.
- The SMTP Password field accepts a vault placeholder.
- The OIDC Client Secret field accepts a vault placeholder.
- Plaintext values are not required if a valid vault placeholder is provided.

**Implementation notes.** Ensure the UI validates the placeholder format and does not store the resolved secret in the realm configuration database.

## R014

**Title.** LDAP bind credentials must be stored in a vault, not plaintext

**Description.** The system must not store the LDAP bind credential in plaintext within the realm configuration. The credential must be retrieved from a configured secret store (vault) at runtime.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the LDAP Bind Credential when using LDAP-based User Federation (passage 5). Storing credentials in plaintext in realm configuration exposes them during exports and backups.

**Acceptance criteria.**
- Realm configuration exports do not contain the LDAP bind password in plaintext.
- The LDAP bind credential is successfully retrieved from the configured vault during user federation operations.
- If the vault is unavailable, LDAP authentication fails securely without exposing the credential.

**Implementation notes.** Use the vault placeholder syntax in the LDAP federation configuration instead of the raw password value.

## R015

**Title.** Vault must support Java KeyStore and mounted file integrations

**Description.** The system must support at least two vault integration methods: a Java KeyStore-based vault (PKCS12 format) and mounted files on Kubernetes. The Java KeyStore vault must be configurable via runtime options.

**Rationale.** The documentation describes configuring the Java KeyStore-based vault using --vault-file, --vault-pass, and --vault-type parameters, with --vault-type defaulting to PKCS12 (passage 2). The user story requires support for mounted files on Kubernetes.

**Acceptance criteria.**
- Keycloak starts successfully with --vault-file pointing to a PKCS12 keystore
- Keycloak starts successfully with --vault-type=PKCS12 explicitly set
- Keycloak starts successfully with --vault-type omitted (defaults to PKCS12)
- Keycloak can read secrets from a mounted file on Kubernetes

**Implementation notes.** Create the PKCS12 keystore using keytool -importpass with the alias format <realm-name>_<alias>. Start Keycloak with bin/kc.sh start --vault-file=/path/to/keystore.p12 --vault-pass=<value> --vault-type=PKCS12.

## R016

**Title.** Secret scoping and naming convention

**Description.** Secrets retrieved from the vault must follow a naming convention that scopes them to the realm, using the format defined by the key resolver.

**Rationale.** The documentation states that the default key resolver is REALM_UNDERSCORE_KEY, which results in storing values using a specific alias format (passage 2).

**Acceptance criteria.**
- Secrets are scoped per realm
- The placeholder ${vault.realm-name_alias} correctly resolves secrets based on the realm name and alias

**Implementation notes.** (none)

## R017

**Title.** Configure Java KeyStore Vault Parameters

**Description.** The system must allow the administrator to specify the keystore file path, password, and type using the --vault-file, --vault-pass, and --vault-type runtime options when using the Java KeyStore vault.

**Rationale.** The documentation states that you can start Keycloak using the following runtime options: bin/kc.sh start --vault-file=/path/to/keystore.p12 --vault-pass=<value> --vault-type=<value> (passage 6).

**Acceptance criteria.**
- The system accepts the --vault-file, --vault-pass, and --vault-type parameters at startup.
- The system loads the keystore from the specified file using the provided password.
- The system defaults the vault type to PKCS12 if --vault-type is not specified.

**Implementation notes.** Ensure the keystore password is not logged and that the keystore file is loaded securely into memory.

## R018

**Title.** Prevent Plaintext Secrets in Realm Exports

**Description.** When exporting realm configurations, the system shall ensure that secrets referenced via vault placeholders are not resolved to their plaintext values in the export file, preserving the placeholder reference.

**Rationale.** The user story requires that secrets never sit in plaintext inside the realm configuration or its exports. The documentation implies that the admin console stores the placeholder, not the value (passage 8).

**Acceptance criteria.**
- Exporting a realm containing a vault-referenced LDAP password results in the export file containing the placeholder string, not the actual password.
- Importing a realm with vault placeholders correctly links to the existing vault secrets without requiring plaintext re-entry.

**Implementation notes.** The realm export/import logic must treat vault placeholders as opaque strings during serialization and deserialization, not as values to be resolved.

## R019

**Title.** Secret Referencing via Placeholders in Administration Console

**Description.** The Administration Console must allow users to reference secrets using placeholders instead of plaintext values for SMTP Mail server passwords, LDAP Bind Credentials, and OIDC identity provider Client Secrets.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password, the LDAP Bind Credential, and the OIDC identity providers Client Secret (passage 2). Secrets can be accessed in a realm via placeholders like ${vault.realm-name_alias} (passage 6).

**Acceptance criteria.**
- The LDAP Bind Credential field in the Admin Console accepts the ${vault.ldapBc} placeholder (passage 8).
- The SMTP Mail server Password field accepts vault placeholders.
- The OIDC identity provider Client Secret field accepts vault placeholders.

**Implementation notes.** (none)

## R020

**Title.** Extend Vault Support to SMTP and OIDC Secrets

**Description.** The same vault mechanism used for LDAP bind credentials must be available for obtaining the SMTP Mail server Password and the OIDC identity providers Client Secret.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password and the OIDC identity providers Client Secret (passage 2).

**Acceptance criteria.**
- The Admin Console SMTP configuration accepts a vault placeholder for the password.
- The Admin Console OIDC Identity Provider configuration accepts a vault placeholder for the Client Secret.
- The realm configuration does not store plaintext values for these fields when a vault placeholder is used.

**Implementation notes.** Refactor the credential storage logic for SMTP and OIDC providers to check for the `${vault.` prefix and delegate to the Vault SPI if present.

## R021

**Title.** Support File-Based and Java KeyStore Vaults

**Description.** The system must support both file-based and Java KeyStore-based vault implementations to allow secrets to be supplied as mounted files (e.g., on Kubernetes) or from a Java keystore.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and a Java KeyStore-based vault (passage 1). The file-based vault is useful for Kubernetes/OpenShift secrets, and the KeyStore vault is useful for bare metal installations (passage 1).

**Acceptance criteria.**
- The system can be built with the file-based vault enabled using the build option --vault=file.
- The system can be built with the Java KeyStore vault enabled using the build option --vault=keystore.
- Secrets can be successfully retrieved from a mounted directory when the file-based vault is active.
- Secrets can be successfully retrieved from a PKCS12 keystore file when the Java KeyStore vault is active.

**Implementation notes.** Ensure the build process correctly initializes the selected vault implementation and that the runtime configuration points to the correct source (directory or keystore file).

## R022

**Title.** Vault secrets must be scoped per realm using documented naming convention

**Description.** Secrets stored in the vault must be scoped to specific realms using the documented naming convention. The default key resolver REALM_UNDERSCORE_KEY must be used to ensure that secrets are resolved correctly based on the realm name and alias. Realm and secret names containing underscores must resolve correctly without ambiguity.

**Rationale.** The documentation states that the default key resolver is REALM_UNDERSCORE_KEY and that secrets can be accessed via the placeholder ${vault.realm-name_alias} (passage 2). Proper scoping prevents cross-realm secret leakage and ensures that each realm only accesses its own credentials.

**Acceptance criteria.**
- A secret stored with alias 'ldap_bind' in realm 'myrealm' is accessible via ${vault.myrealm_ldap_bind}.
- A secret stored with alias 'ldap_bind' in realm 'otherrealm' is not accessible via ${vault.myrealm_ldap_bind}.
- Realm names or aliases containing underscores (e.g., 'my_realm') resolve correctly to the intended vault entry.

**Implementation notes.** Use the REALM_UNDERSCORE_KEY resolver. When creating vault entries, ensure the alias format matches the expected realm-name_alias pattern. Test with realm names containing underscores to verify correct resolution.

## R023

**Title.** Support for Java KeyStore-based vault for secrets

**Description.** The system must allow secrets to be stored in and retrieved from a Java KeyStore-based vault.

**Rationale.** The documentation states that a Java KeyStore-based vault can be used by creating a KeyStore file and starting Keycloak with specific runtime options including --vault-file, --vault-pass, and --vault-type (passage 2).

**Acceptance criteria.**
- Secrets can be retrieved from a Java KeyStore-based vault.
- The vault can be configured using the --vault-file and --vault-pass runtime options.

**Implementation notes.** The default vault-type is PKCS12 (passage 2).

## R024

**Title.** Support Vault SPI for Secret Storage

**Description.** The system shall support the Vault SPI with at least two out-of-the-box implementations: a plain-text file-based vault and a Java KeyStore-based vault, to allow secrets to be stored externally to the realm configuration.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and Java KeyStore-based vault (passage 1).

**Acceptance criteria.**
- The system can be built with the file-based vault enabled.
- The system can be built with the Java KeyStore-based vault enabled.
- Secrets can be retrieved from both vault types.

**Implementation notes.** Use build options `--vault=file` or `--vault=keystore` as documented.

## R025

**Title.** LDAP bind credentials must be stored in a vault, not plaintext

**Description.** The system must not store the LDAP bind credential in plaintext within the realm configuration or its exports. The credential must be retrieved from a configured secret store (vault) at runtime.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the LDAP Bind Credential when using LDAP-based User Federation (passage 5). Storing credentials in plaintext in realm configuration exposes them to unauthorized access via configuration exports or database backups.

**Acceptance criteria.**
- LDAP bind credential is not present in plaintext in realm configuration exports
- LDAP bind credential is not present in plaintext in the database realm configuration table
- The LDAP federation provider successfully authenticates using the vault-provided credential

**Implementation notes.** Configure the Keycloak vault (e.g., Java KeyStore-based vault) and reference the LDAP bind credential using the vault placeholder syntax in the LDAP federation provider configuration.

## R026

**Title.** Support Java KeyStore Vault Configuration

**Description.** The system shall support the Java KeyStore-based vault, allowing secrets to be stored in a PKCS12 keystore file and accessed via placeholders like `${vault.realm-name_alias}`.

**Rationale.** The documentation states that the Java KeyStore-based vault implementation is useful for storing secrets in bare metal installations and can be started with `--vault-file` and `--vault-pass` options, with secrets accessed via `${vault.realm-name_alias}` (passage 6).

**Acceptance criteria.**
- The system can start with a specified keystore file and password.
- Secrets stored in the keystore with alias `<realm-name>_<alias>` are accessible via the placeholder `${vault.<alias>}`.
- The default keystore type is PKCS12.

**Implementation notes.** Ensure the keystore is encrypted and the password is provided securely at runtime.

## R027

**Title.** Enforce Realm-Specific Secret Naming Convention

**Description.** For the file-based vault, secret files must follow the naming convention `${vault.<realmname>_<secretname>}` to ensure secrets are scoped correctly to their respective realms.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis in Keycloak, which requires a naming convention for the file in place: `${vault.<realmname>_<secretname>}` (passage 5).

**Acceptance criteria.**
- A secret file named `realm1_secret1` is accessible only in realm `realm1`.
- A secret file named `realm2_secret1` is not accessible in realm `realm1`.
- The system correctly parses the realm name and secret name from the file name.

**Implementation notes.** Implement logic in the file-based vault resolver to parse the file name according to the specified convention and verify that the realm part matches the current realm context.

## R028

**Title.** Handling underscores in realm and secret names

**Description.** The system must correctly resolve secrets when underscores are present in the realm name or the secret name.

**Rationale.** The documentation states that to process the secret correctly, all underscores in the <secretname> are doubled, and when using the REALM_UNDERSCORE_KEY resolver, underscores in <realmname> are also doubled and separated from the <secretname> by a single underscore (passage 7).

**Acceptance criteria.**
- A realm named 'sso_realm' with a desired secret name 'ldap_credential' results in the file name 'sso__realm_ldap__credential' (passage 7).

**Implementation notes.** The default key resolver is REALM_UNDERSCORE_KEY (passage 6).

## R029

**Title.** Support Vault Placeholders for SMTP and OIDC Secrets

**Description.** The system must support the use of vault placeholders for SMTP mail server passwords and OIDC identity provider client secrets, ensuring these sensitive values are not stored in plaintext in the realm configuration.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password and the OIDC identity providers Client Secret when integrating external identity providers (passage 2).

**Acceptance criteria.**
- The SMTP configuration in the Admin Console accepts a vault placeholder for the password.
- The OIDC Identity Provider configuration in the Admin Console accepts a vault placeholder for the Client Secret.
- The plaintext values for SMTP and OIDC secrets are not stored in the realm configuration.

**Implementation notes.** Ensure the SMTP and OIDC provider configurations check for vault placeholder syntax and resolve the secrets via the Vault SPI.

## R030

**Title.** Use Vault Placeholders for SMTP and OIDC Secrets

**Description.** The Administration Console shall allow the SMTP Mail server Password and OIDC identity provider Client Secret fields to accept vault placeholders, ensuring these secrets are not stored in plaintext in the realm configuration.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password and the OIDC identity providers Client Secret (passage 2).

**Acceptance criteria.**
- An administrator can enter a vault placeholder in the SMTP Password field.
- An administrator can enter a vault placeholder in the OIDC Client Secret field.
- The realm configuration does not contain the plaintext SMTP or OIDC secrets when vault placeholders are used.

**Implementation notes.** Apply the same vault resolution logic used for LDAP credentials to the SMTP and OIDC configuration fields.

## R031

**Title.** Handle Underscores in Realm and Secret Names

**Description.** The system must correctly resolve secrets when realm names or secret names contain underscores by doubling all underscores in the secret name and realm name (when using REALM_UNDERSCORE_KEY) to distinguish them from the separator.

**Rationale.** The documentation states that to process the secret correctly, you double all underscores in the <secretname>. When REALM_UNDERSCORE_KEY key resolver is used, underscores in <realmname> are also doubled and <secretname> and <realmname> is separated by a single underscore (passage 7).

**Acceptance criteria.**
- A realm named 'sso_realm' and a secret named 'ldap_credential' resolves to the file 'sso__realm_ldap__credential'.
- A realm named 'myrealm' and a secret named 'my_secret' resolves to the file 'myrealm_my__secret'.
- The system correctly parses the doubled underscores to reconstruct the original realm and secret names.

**Implementation notes.** Ensure the key resolver logic correctly handles the escaping of underscores to prevent ambiguity between the realm/secret separator and underscores within the names.

## R032

**Title.** Handle Underscores in Realm and Secret Names

**Description.** The system must correctly resolve secret names and realm names that contain underscores by doubling all underscores in the `<secretname>` and `<realmname>` parts, separated by a single underscore, when using the `REALM_UNDERSCORE_KEY` key resolver.

**Rationale.** The documentation states that to process the secret correctly, you double all underscores in the <secretname>. When `REALM_UNDERSCORE_KEY` key resolver is used, underscores in <realmname> are also doubled and <secretname> and <realmname> is separated by a single underscore (passage 7).

**Acceptance criteria.**
- For realm `sso_realm` and secret `ldap_credential`, the file `sso__realm_ldap__credential` is correctly resolved.
- The system distinguishes between a separator underscore and a literal underscore in names.
- The Java KeyStore alias follows the same doubling convention.

**Implementation notes.** Update the key resolver logic to implement the doubling of underscores for both realm and secret names before constructing the file path or keystore alias.

## R033

**Title.** Configure Java KeyStore Vault

**Description.** The system shall support the Java KeyStore-based vault, allowing secrets to be stored in a PKCS12 keystore file and accessed via placeholders.

**Rationale.** The documentation states that the Java KeyStore-based vault is useful for storing secrets in bare metal installations and can be configured with `--vault-file`, `--vault-pass`, and `--vault-type` (passage 6).

**Acceptance criteria.**
- The system accepts `--vault-file`, `--vault-pass`, and `--vault-type` parameters.
- Secrets stored in the keystore are accessible via the `${vault.realm-name_alias}` placeholder.
- The default vault type is PKCS12.

**Implementation notes.** Use `keytool` to import passwords into the keystore with the alias `<realm-name>_<alias>` (passage 6).

## R034

**Title.** Handle Underscores in Realm and Secret Names

**Description.** The system shall correctly resolve secret names and realm names containing underscores by doubling all underscores in the `<secretname>` and `<realmname>` parts, separated by a single underscore, when using the `REALM_UNDERSCORE_KEY` resolver.

**Rationale.** The documentation states that to process the secret correctly, you double all underscores in the <secretname>. When `REALM_UNDERSCORE_KEY` key resolver is used, underscores in <realmname> are also doubled and <secretname> and <realmname> is separated by a single underscore (passage 7).

**Acceptance criteria.**
- For realm `sso_realm` and secret `ldap_credential`, the file `sso__realm_ldap__credential` is correctly resolved.
- The system does not confuse the separator underscore with underscores in the names.
- The placeholder `${vault.ldap_credential}` resolves correctly in realm `sso_realm`.

**Implementation notes.** Implement the doubling logic for underscores in the key resolver.

## R035

**Title.** Allow Vault References in Admin Console Fields

**Description.** The Administration Console must allow administrators to reference secrets stored in the vault using placeholders for the SMTP Mail server Password, LDAP Bind Credential, and OIDC identity providers Client Secret.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password, the LDAP Bind Credential when using LDAP-based User Federation, and the OIDC identity providers Client Secret (passage 2).

**Acceptance criteria.**
- The LDAP Bind Credential field accepts a vault placeholder.
- The SMTP Password field accepts a vault placeholder.
- The OIDC Client Secret field accepts a vault placeholder.
- The actual secret value is not stored in the realm configuration when a placeholder is used.

**Implementation notes.** Modify the Admin Console forms for LDAP, SMTP, and OIDC configurations to accept and validate vault placeholder syntax. Ensure the backend resolves these placeholders at runtime rather than storing the resolved value in the database.

## R036

**Title.** Enforce Realm-Scoped Secret Naming Convention

**Description.** The file-based vault shall resolve secrets using a naming convention that scopes secrets to specific realms, following the format `${vault.<realmname>_<secretname>}`.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis in Keycloak, which requires a naming convention for the file in place: `${vault.<realmname>_<secretname>}` (passage 5).

**Acceptance criteria.**
- A secret file named `realm1_secret1` is only accessible via the placeholder `${vault.secret1}` within `realm1`.
- A secret file named `realm1_secret1` is not accessible via the placeholder `${vault.secret1}` within `realm2`.

**Implementation notes.** Implement the key resolver logic to prepend the current realm name to the secret name when looking up files in the vault directory.

## R037

**Title.** Support Java KeyStore Vault Configuration

**Description.** The system must support the Java KeyStore-based vault, allowing secrets to be stored in a PKCS12 keystore file and accessed via placeholders like `${vault.realm-name_alias}`.

**Rationale.** The documentation states that the Java KeyStore-based vault implementation is useful for storing secrets in bare metal installations, encrypted using a password, and secrets can be accessed via the placeholder `${vault.realm-name_alias}` (passage 6).

**Acceptance criteria.**
- The system can load a PKCS12 keystore file specified by `--vault-file`.
- The system can decrypt secrets using the password provided by `--vault-pass`.
- The placeholder `${vault.realm-name_alias}` correctly retrieves the secret from the keystore.

**Implementation notes.** Implement the keystore vault resolver to load the PKCS12 file, handle the password, and retrieve secrets based on the alias derived from the realm and secret name.

## R038

**Title.** Support File-Based and Java KeyStore Vaults

**Description.** The system must support both file-based and Java KeyStore-based vault implementations. The file-based vault must read secrets from a configured directory, and the Java KeyStore vault must read secrets from a PKCS12 keystore file protected by a password.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations: a plain-text file-based vault and a Java KeyStore-based vault (passage 1). It details configuring the file-based vault with --vault-dir and the keystore vault with --vault-file and --vault-pass (passages 4, 6).

**Acceptance criteria.**
- Keycloak can be built and started with --vault=file and reads secrets from the directory specified by --vault-dir.
- Keycloak can be built and started with --vault=keystore and reads secrets from the file specified by --vault-file using the password from --vault-pass.
- The default keystore type is PKCS12 if --vault-type is not specified.

**Implementation notes.** Ensure the build process correctly enables the selected vault provider and that runtime options are validated.

## R039

**Title.** Support Vault SPI for LDAP Bind Credentials

**Description.** The system must support the Vault SPI to retrieve LDAP bind credentials from a secret store instead of storing them in plaintext in the realm configuration. The Admin Console must allow referencing these secrets via placeholders.

**Rationale.** The documentation states that Keycloak provides Vault SPI implementations and that secrets stored in vaults can be used to obtain the LDAP Bind Credential when using LDAP-based User Federation (passage 2). This prevents plaintext storage of critical credentials.

**Acceptance criteria.**
- The Admin Console LDAP User Federation configuration accepts a placeholder string for the Bind Credential.
- The system resolves the placeholder to the actual secret from the configured vault at runtime.
- The realm configuration JSON does not contain the plaintext LDAP bind password.

**Implementation notes.** Implement the Vault SPI integration for the LDAP User Federation provider. Ensure the credential field in the UI accepts the `${vault.<name>}` syntax.

## R040

**Title.** Vault must support Java KeyStore and mounted file integrations

**Description.** The secret vault mechanism must support at least two integration methods: a Java KeyStore-based vault (PKCS12 format) and mounted files (e.g., on Kubernetes). The Java KeyStore vault must be configurable via runtime options --vault-file, --vault-pass, and --vault-type. Secrets stored in the vault must be accessible via the same placeholder syntax regardless of the underlying vault type.

**Rationale.** The documentation states that the Java KeyStore-based vault can be configured using --vault-file, --vault-pass, and --vault-type parameters, with --vault-type defaulting to PKCS12 (passage 2). Supporting multiple vault types provides flexibility for different deployment environments (e.g., Kubernetes with mounted secrets vs. traditional deployments with keystores).

**Acceptance criteria.**
- Keycloak starts successfully with --vault-file=/path/to/keystore.p12 --vault-pass=<value> and resolves vault placeholders correctly.
- Keycloak starts successfully with a mounted file vault configuration and resolves vault placeholders correctly.
- The same placeholder syntax ${vault.realm-name_alias} works with both vault types.

**Implementation notes.** For Java KeyStore vaults, create the keystore using keytool -importpass with the alias format <realm-name>_<alias>. For Kubernetes deployments, use mounted secrets with the appropriate vault provider configuration.

## R041

**Title.** Allow Vault References in Admin Console Fields

**Description.** The Administration Console shall allow the LDAP Bind Credential, SMTP Mail server Password, and OIDC identity provider Client Secret fields to accept a vault placeholder reference instead of a plaintext value.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password, the LDAP Bind Credential, and the OIDC identity providers Client Secret (passage 2).

**Acceptance criteria.**
- The LDAP Bind Credential field accepts a placeholder string.
- The SMTP Password field accepts a placeholder string.
- The OIDC Client Secret field accepts a placeholder string.
- Plaintext values are not required if a valid vault reference is provided.

**Implementation notes.** The placeholder format is `${vault.<secretname>}` (passage 8).

## R042

**Title.** Realm-scoped secret naming and resolution

**Description.** Secrets must be scoped per realm using a specific naming convention and must correctly resolve names containing underscores.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis and require a naming convention: ${vault.<realmname>_<secretname>} (passage 5). To process secrets correctly, all underscores in the <secretname> must be doubled, and when using the REALM_UNDERSCORE_KEY resolver, underscores in <realmname> are also doubled and separated from <secretname> by a single underscore (passage 7).

**Acceptance criteria.**
- Secrets are correctly mapped to specific realms using the ${vault.<realmname>_<secretname>} convention.
- Underscores in the secret name are correctly processed by doubling them.
- The REALM_UNDERSCORE_KEY resolver correctly handles doubled underscores in both realm names and secret names (passage 7).

**Implementation notes.** Example: For realm 'sso_realm' and secret 'ldap_credential', the resulting file name is 'sso__realm_ldap__credential' (passage 7).

## R043

**Title.** Configure File-Based Vault Directory

**Description.** The system must allow the administrator to specify the base directory where file-based vault secrets are located using the --vault-dir runtime option.

**Rationale.** The documentation states that to configure a directory where these files should be mounted, enter this command: bin/kc.sh start --vault-dir=/my/path (passage 4).

**Acceptance criteria.**
- The system accepts the --vault-dir parameter at startup.
- The system reads secret files from the specified directory.
- If the directory does not exist or is not readable, the system logs an error and fails to start or handles the error gracefully.

**Implementation notes.** Validate the directory path and permissions at startup when the file-based vault is enabled.

## R044

**Title.** Support Vault SPI for LDAP Bind Credentials

**Description.** The system must support the Vault SPI to retrieve LDAP bind credentials from external secret stores instead of storing them in plaintext within the realm configuration. The Administration Console must allow referencing these secrets via placeholders in the LDAP User Federation configuration.

**Rationale.** The documentation states that Keycloak provides Vault SPI implementations and that secrets stored in vaults can be used to obtain the LDAP Bind Credential when using LDAP-based User Federation (passage 2). This prevents plaintext storage of critical credentials.

**Acceptance criteria.**
- The LDAP User Federation configuration field accepts a placeholder string (e.g., ${vault.ldapBc}) instead of a raw password.
- When a placeholder is used, the system resolves the secret from the configured Vault at runtime.
- The raw LDAP bind password is not stored in the realm configuration database or export files.

**Implementation notes.** Ensure the LDAP federation provider checks for the vault placeholder syntax and delegates resolution to the Vault SPI.

## R045

**Title.** Avoid plaintext credentials in configuration

**Description.** Sensitive credentials such as LDAP bind passwords, SMTP passwords, and identity-provider client secrets must not be stored in plaintext in the CLI or configuration files.

**Rationale.** The documentation advises to avoid setting passwords in plaintext by using the CLI or adding them to the conf/keycloak.conf file, recommending the use of a vault or mounted secret (passage 4).

**Acceptance criteria.**
- The LDAP bind password is not stored in plaintext in realm configuration or exports.
- The SMTP password is not stored in plaintext.
- Identity-provider client secrets are not stored in plaintext.

**Implementation notes.** (none)

## R046

**Title.** Support for multiple Vault SPI implementations

**Description.** The system must support a file-based vault implementation and a Java KeyStore-based vault implementation for storing secrets.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and Java KeyStore-based vault (passage 1).

**Acceptance criteria.**
- The system can use a file-based vault.
- The system can use a Java KeyStore-based vault.

**Implementation notes.** File-based vault can be enabled using 'bin/kc.sh build --vault=file' and Java KeyStore-based vault using 'bin/kc.sh build --vault=keystore' (passage 3).

## R047

**Title.** Secret referencing in Administration Console

**Description.** The Administration Console must allow users to reference secrets using placeholders instead of plaintext values for specific configuration fields.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password, the LDAP Bind Credential, and the OIDC identity providers Client Secret (passage 2).

**Acceptance criteria.**
- The SMTP Mail server Password can be obtained from the vault.
- The LDAP Bind Credential can be obtained from the vault.
- The OIDC identity providers Client Secret can be obtained from the vault.

**Implementation notes.** For LDAP, a placeholder like ${vault.ldapBc} can be used in the Admin Console (passage 8).

## R048

**Title.** Support for multiple Vault SPI implementations

**Description.** The system must support a file-based vault implementation and a Java KeyStore-based vault implementation for storing secrets.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and Java KeyStore-based vault (passage 1).

**Acceptance criteria.**
- The system allows enabling a file-based vault using the build option bin/kc.sh build --vault=file (passage 3).
- The system allows enabling a Java KeyStore-based vault using the build option bin/kc.sh build --vault=keystore (passage 3).

**Implementation notes.** The file-based vault is useful for Kubernetes/OpenShift secrets, while the Java KeyStore-based vault is useful for bare metal installations (passage 1).

## R049

**Title.** Support Vault SPI for LDAP Bind Credentials

**Description.** The system must support the Vault SPI to retrieve LDAP bind credentials from external secret stores instead of storing them in plaintext within the realm configuration. The admin console must allow referencing these secrets via placeholders.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and a Java KeyStore-based vault (passage 1). It also states that secrets stored in vaults can be used to obtain the LDAP Bind Credential when using LDAP-based User Federation (passage 2).

**Acceptance criteria.**
- The LDAP User Federation configuration in the Admin Console accepts a placeholder string (e.g., ${vault.ldapBc}) for the Bind Credential field.
- When a valid placeholder is provided, the system resolves the secret from the configured vault at runtime.
- The plaintext LDAP bind password is not stored in the realm's JSON export or database configuration.

**Implementation notes.** Ensure the LDAP User Federation provider checks for the vault placeholder syntax in the bind credential field and delegates resolution to the Vault SPI.

## R050

**Title.** Secret retrieval via Java KeyStore-based vault

**Description.** The system shall allow secrets to be retrieved from a Java KeyStore-based vault using placeholders.

**Rationale.** The documentation states that secrets stored in the vault can be accessed in a realm via a placeholder (passage 2).

**Acceptance criteria.**
- The LDAP bind password can be configured using a placeholder.
- The placeholder correctly resolves to a value stored in a Java KeyStore-based vault.

**Implementation notes.** The default key resolver is REALM_UNDERSCORE_KEY, which results in a placeholder format of ${vault.realm-name_alias} (passage 2).

## R051

**Title.** Vault keystore passwords must not be stored in plaintext

**Description.** The password used to access the vault keystore (e.g., --vault-pass) must not be set in plaintext via CLI arguments or in the keycloak.conf file. It must be provided via a secure mechanism such as a mounted secret or environment variable.

**Rationale.** The documentation states to avoid setting a password in plaintext by using the CLI or adding it to conf/keycloak.conf file, and instead use good practices such as using a vault / mounted secret (passage 4).

**Acceptance criteria.**
- The vault keystore password is not present in plaintext in keycloak.conf
- The vault keystore password is not present in plaintext in CLI startup arguments
- The vault keystore password is provided via a mounted secret or environment variable

**Implementation notes.** On Kubernetes, mount the vault keystore password as a secret and reference it via environment variable or mounted file. Do not hardcode the password in deployment manifests or configuration files.

## R052

**Title.** Realm-specific secret naming convention

**Description.** Secrets in the file-based vault must follow a naming convention that scopes them to a specific realm using the format ${vault.<realmname>_<secretname>}.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis in Keycloak, which requires a naming convention for the file in place: ${vault.<realmname>_<secretname>} (passage 5).

**Acceptance criteria.**
- Secrets are correctly identified and scoped to the appropriate realm based on the file naming convention.

**Implementation notes.** (none)

## R053

**Title.** Secret placeholder usage in Administration Console

**Description.** The Administration Console shall allow users to reference secrets using placeholders for SMTP Mail server Password, LDAP Bind Credentials, and OIDC identity providers Client Secret.

**Rationale.** Secrets stored in the vaults can be used at the following places of the Administration Console: SMTP Mail server Password, LDAP Bind Credential, and OIDC identity providers Client Secret (passage 2).

**Acceptance criteria.**
- The SMTP Mail server Password field accepts a secret placeholder.
- The LDAP Bind Credential field accepts a secret placeholder.
- The OIDC identity providers Client Secret field accepts a secret placeholder.

**Implementation notes.** For the Java KeyStore-based vault, secrets can be accessed via a placeholder such as '${vault.realm-name_alias}' when using the REALM_UNDERSCORE_KEY key resolver (passage 6).

## R054

**Title.** Realm-scoped secret naming convention

**Description.** The system shall use a naming convention for secrets that scopes them to a specific realm.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis in Keycloak, which requires a naming convention for the file in place: ${vault.<realmname>_<secretname>} (passage 5).

**Acceptance criteria.**
- Secrets are identified using the ${vault.<realmname>_<secretname>} pattern.
- Secrets are scoped to the specific realm defined in the name.

**Implementation notes.** (none)

## R055

**Title.** Configure File-Based Vault Directory

**Description.** The system shall allow configuration of a base directory for the file-based vault where secret files are mounted, such as via Kubernetes secrets.

**Rationale.** The documentation states that to configure a directory where mounted files should be looked up, the command `bin/kc.sh start --vault-dir=/my/path` is used (passage 4).

**Acceptance criteria.**
- The system accepts a `--vault-dir` parameter at startup.
- Secrets are read from the specified directory.

**Implementation notes.** The directory structure should match the naming convention for realm-specific secrets.

## R056

**Title.** Admin console must support vault placeholder references for secrets

**Description.** The admin console fields for sensitive credentials (LDAP bind password, SMTP password, OIDC client secret) must accept a vault placeholder reference instead of the raw secret value. The placeholder must follow the documented naming convention.

**Rationale.** The documentation states that secrets stored in the vault can be accessed in a realm via the placeholder ${vault.realm-name_alias} (passage 2). The documentation also states that vaults can be used for SMTP Mail server Password, LDAP Bind Credential, and OIDC identity providers Client Secret (passage 5).

**Acceptance criteria.**
- Admin console LDAP bind password field accepts a vault placeholder string
- Admin console SMTP password field accepts a vault placeholder string
- Admin console OIDC client secret field accepts a vault placeholder string
- The placeholder format follows the ${vault.realm-name_alias} convention

**Implementation notes.** Ensure the admin console validation allows the vault placeholder syntax and does not treat it as a plaintext password. The placeholder is resolved server-side at runtime.

## R057

**Title.** Avoid plaintext credentials in configuration

**Description.** Sensitive credentials such as keystore passwords must not be set in plaintext in the CLI or the keycloak.conf file.

**Rationale.** The documentation advises to avoid setting a password in plaintext by using the CLI or adding it to the conf/keycloak.conf file, recommending the use of a vault or mounted secret instead (passage 4).

**Acceptance criteria.**
- Sensitive credentials are not stored in plaintext in configuration files or CLI commands.
- The system supports using a vault or mounted secret for sensitive credentials.

**Implementation notes.** (none)

## R058

**Title.** Support Vault SPI for Secret Storage

**Description.** The system shall support the Vault SPI with at least two implementations: a plain-text file-based vault and a Java KeyStore-based vault, to allow secrets to be stored outside of the realm configuration.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and Java KeyStore-based vault (passage 1).

**Acceptance criteria.**
- The system can be built with the file-based vault enabled.
- The system can be built with the Java KeyStore-based vault enabled.
- Secrets can be retrieved from the active vault implementation.

**Implementation notes.** Use build options `--vault=file` or `--vault=keystore` to enable the respective implementations (passage 3).

## R059

**Title.** Support Vault SPI for Secret Storage

**Description.** The system shall support the Vault SPI with at least two out-of-the-box implementations: a plain-text file-based vault and a Java KeyStore-based vault, to allow secrets to be stored externally from the realm configuration.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and Java KeyStore-based vault (passage 1).

**Acceptance criteria.**
- The system can be built with the file-based vault enabled.
- The system can be built with the Java KeyStore-based vault enabled.
- Secrets can be retrieved from these vaults during runtime.

**Implementation notes.** Ensure the Vault SPI is correctly integrated into the configuration loading mechanism for LDAP, SMTP, and OIDC providers.

## R060

**Title.** Vault must support Java KeyStore-based secret storage

**Description.** The system must support a Java KeyStore-based vault implementation where secrets are stored as PBEKey entries within a PKCS12 keystore file. The keystore file path and password must be configurable via runtime options.

**Rationale.** The documentation states that to use the Java KeyStore-based vault, you need to create a KeyStore file and start Keycloak using runtime options --vault-file, --vault-pass, and --vault-type (passage 2). The default vault type is PKCS12.

**Acceptance criteria.**
- Keycloak starts successfully with --vault-file pointing to a valid PKCS12 keystore.
- Secrets stored in the keystore are accessible via the vault placeholder syntax.
- The --vault-type parameter defaults to PKCS12 when not specified.

**Implementation notes.** Create the keystore using keytool -importpass with the alias format <realm-name>_<alias>.

## R061

**Title.** Underscore resolution in secret names

**Description.** The system shall correctly resolve secret names and realm names that contain underscores by doubling the underscores during processing.

**Rationale.** The documentation states that to process the secret correctly, the system doubles all underscores in the <secretname>. When REALM_UNDERSCORE_KEY key resolver is used, underscores in <realmname> are also doubled and <secretname> and <realmname> is separated by a single underscore (passage 7).

**Acceptance criteria.**
- A realm named 'sso_realm' with a secret 'ldap_credential' resolves to the file name 'sso__realm_ldap__credential' (passage 7).
- Underscores in the secret name are doubled during processing.

**Implementation notes.** (none)

## R062

**Title.** Support for multiple Vault SPI implementations

**Description.** The system must support a file-based vault implementation and a Java KeyStore-based vault implementation for storing secrets.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and Java KeyStore-based vault (passage 1).

**Acceptance criteria.**
- The system can be built with the --vault=file option for file-based vaults (passage 3).
- The system can be built with the --vault=keystore option for Java KeyStore-based vaults (passage 3).
- The file-based vault can be configured using the --vault-dir runtime option (passage 4).
- The Java KeyStore-based vault can be configured using --vault-file and --vault-pass runtime options (passage 6).

**Implementation notes.** File-based vault is useful for Kubernetes/OpenShift secrets (passage 1). Java KeyStore-based vault can be encrypted using a password (passage 1).

## R063

**Title.** Prevent Plaintext Storage of LDAP Bind Credentials

**Description.** When a vault placeholder is used for the LDAP Bind Credential, the system shall not store the resolved plaintext password in the realm configuration or its exports.

**Rationale.** The user story requires that the LDAP bind credential never sits in plaintext inside the realm configuration or its exports. The documentation shows an example of using `${vault.ldapBc}` as the value for the Bind Credential (passage 8).

**Acceptance criteria.**
- The realm configuration database contains the placeholder, not the resolved password.
- Realm export files contain the placeholder, not the resolved password.
- The resolved password is only available in memory during LDAP authentication.

**Implementation notes.** Ensure the LDAP federation provider resolves the placeholder at runtime and does not cache the plaintext password in the configuration object.

## R064

**Title.** Enforce Realm-Specific Secret Naming Convention

**Description.** The file-based vault shall resolve secrets using a naming convention where the file name is `${vault.<realmname>_<secretname>}`, ensuring secrets are scoped per realm.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis in Keycloak, which requires a naming convention for the file in place: `${vault.<realmname>_<secretname>}` (passage 5).

**Acceptance criteria.**
- A secret file named `realm1_secret1` is accessible only in realm `realm1`.
- A secret file named `realm2_secret1` is not accessible in realm `realm1`.
- The system correctly maps the realm name and secret name to the file name.

**Implementation notes.** Implement the key resolver logic to parse the file name into realm and secret components.

## R065

**Title.** Support Vault SPI for LDAP Bind Credentials

**Description.** The system must support the Vault SPI to retrieve the LDAP bind credential for user federation from a secret store, allowing the admin console to reference the secret via a placeholder instead of storing the plaintext value in the realm configuration.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the LDAP Bind Credential when using LDAP-based User Federation (passage 2). This prevents plaintext storage of critical credentials in the realm configuration.

**Acceptance criteria.**
- The LDAP User Federation configuration in the Admin Console accepts a placeholder string (e.g., ${vault.ldapBc}) for the Bind Credential field.
- When a valid placeholder is provided, the system resolves the secret from the configured vault at runtime.
- The plaintext LDAP bind password is not persisted in the realm configuration database or exported realm JSON.

**Implementation notes.** Ensure the LDAP User Federation provider checks for the vault placeholder syntax in the bind credential field and delegates resolution to the Vault SPI.

## R066

**Title.** Support for File-based and Java KeyStore-based Vaults

**Description.** The system must support two out-of-the-box Vault SPI implementations: a plain-text file-based vault and a Java KeyStore-based vault.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and Java KeyStore-based vault (passage 1).

**Acceptance criteria.**
- The file-based vault can be enabled using the build option bin/kc.sh build --vault=file (passage 3).
- The Java KeyStore-based vault can be enabled using the build option bin/kc.sh build --vault=keystore (passage 3).
- The file-based vault allows setting a base directory via bin/kc.sh start --vault-dir=/my/path (passage 4).

**Implementation notes.** The file-based vault is useful for Kubernetes/OpenShift secrets mounted into the Keycloak Container (passage 1). The Java KeyStore-based vault can be encrypted using a password (passage 1).

## R067

**Title.** Handle Underscores in Realm and Secret Names

**Description.** The system must correctly resolve secret names and realm names that contain underscores. When using the REALM_UNDERSCORE_KEY resolver, underscores in the realm name and secret name must be doubled in the file name or alias to distinguish them from the separator underscore.

**Rationale.** The documentation states that to process secrets correctly, all underscores in the <secretname> and <realmname> must be doubled when REALM_UNDERSCORE_KEY is used, with a single underscore separating them (passage 7). Example: Realm 'sso_realm' and secret 'ldap_credential' result in file 'sso__realm_ldap__credential'.

**Acceptance criteria.**
- A realm named 'sso_realm' and secret 'ldap_credential' resolves to the file 'sso__realm_ldap__credential'.
- A realm named 'my_realm' and secret 'my_secret' resolves to the file 'my__realm_my__secret'.
- The system does not confuse the separator underscore with underscores within the names.

**Implementation notes.** Ensure the key resolver logic correctly parses the doubled underscores to reconstruct the original realm and secret names.

## R068

**Title.** Avoid plaintext credentials in configuration

**Description.** Sensitive credentials such as keystore passwords must not be set in plaintext in the CLI or the conf/keycloak.conf file.

**Rationale.** The documentation advises avoiding setting passwords in plaintext via CLI or configuration files, recommending the use of a vault or mounted secret (passage 4).

**Acceptance criteria.**
- Keystore passwords are not stored in plaintext in keycloak.conf
- Keystore passwords are not passed as plaintext arguments in the CLI

**Implementation notes.** Use a vault or a mounted secret to provide credentials.

## R069

**Title.** Support for multiple Vault SPI implementations

**Description.** The system must support a file-based vault implementation and a Java KeyStore-based vault implementation for storing secrets.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and Java KeyStore-based vault (passage 1).

**Acceptance criteria.**
- The system allows enabling a file-based vault using 'bin/kc.sh build --vault=file' (passage 3).
- The system allows enabling a Java KeyStore-based vault using 'bin/kc.sh build --vault=keystore' (passage 3).
- The file-based vault can be configured with a directory via '--vault-dir' (passage 4).
- The Java KeyStore-based vault can be configured with '--vault-file' and '--vault-pass' (passage 6).

**Implementation notes.** (none)

## R070

**Title.** Support for multiple vault implementations

**Description.** The system shall support retrieving secrets from a plain-text file-based vault and a Java KeyStore-based vault.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and Java KeyStore-based vault (passage 1).

**Acceptance criteria.**
- Secrets can be retrieved from a file-based vault.
- Secrets can be retrieved from a Java KeyStore-based vault.

**Implementation notes.** File-based vault can be enabled using 'bin/kc.sh build --vault=file' and KeyStore-based using 'bin/kc.sh build --vault=keystore' (passage 3).

## R071

**Title.** Support Vault SPI for Secret Storage

**Description.** The system must support the Vault SPI to store sensitive credentials, specifically providing out-of-the-box implementations for a plain-text file-based vault and a Java KeyStore-based vault.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and a Java KeyStore-based vault (passage 1).

**Acceptance criteria.**
- The system allows enabling the file-based vault via build option.
- The system allows enabling the Java KeyStore-based vault via build option.
- Secrets can be retrieved from these vaults for configuration fields.

**Implementation notes.** Implement the Vault SPI interface and provide the two specified implementations. Ensure the build process supports the flags to enable these vaults.

## R072

**Title.** Support Java KeyStore Vault for Bare Metal Secrets

**Description.** The system must support a Java KeyStore-based vault implementation that reads secrets from an encrypted keystore file, suitable for bare metal installations.

**Rationale.** The documentation states that the Java KeyStore-based vault implementation is useful for storing secrets in bare metal installations and is encrypted using a password (passage 1). It specifies that the keystore is configured via --vault-file, --vault-pass, and optionally --vault-type (defaulting to PKCS12) (passage 6).

**Acceptance criteria.**
- Keycloak can be built with the --vault=keystore option.
- Keycloak can be started with --vault-file, --vault-pass, and --vault-type options.
- Secrets are retrieved from the keystore using the specified password and type.

**Implementation notes.** Ensure the keystore vault implementation correctly handles PKCS12 format by default and allows overriding the type.

## R073

**Title.** Support File-Based Vault for Kubernetes Secrets

**Description.** The system must support a file-based vault implementation that reads secrets from a specified directory, allowing integration with Kubernetes/OpenShift mounted secrets.

**Rationale.** The documentation states that the file-based vault implementation is especially useful for Kubernetes/OpenShift secrets, where data fields are available in a mounted folder with a flat-file structure (passage 1). It specifies that the base directory for lookup is configured via the --vault-dir option (passage 4).

**Acceptance criteria.**
- Keycloak can be built with the --vault=file option.
- Keycloak can be started with --vault-dir=<path> to specify the location of secret files.
- Secrets are read from files in the specified directory based on the naming convention.

**Implementation notes.** Ensure the file-based vault implementation correctly maps the --vault-dir parameter to the filesystem path for secret lookup.

## R074

**Title.** Vault mechanism must cover SMTP and identity-provider client secrets

**Description.** The same vault mechanism used for LDAP bind credentials must also be available for obtaining the SMTP Mail server Password and the OIDC identity providers Client Secret when integrating external identity providers. These secrets must be retrievable via vault placeholders in the admin console.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password and the OIDC identity providers Client Secret when integrating external identity providers (passage 5). Consistent use of the vault mechanism across all sensitive configuration fields ensures uniform protection of critical credentials.

**Acceptance criteria.**
- The SMTP password field in the admin console accepts a vault placeholder string.
- The OIDC identity provider client secret field accepts a vault placeholder string.
- Keycloak successfully sends email using the SMTP password resolved from the vault.
- Keycloak successfully authenticates to the external identity provider using the client secret resolved from the vault.

**Implementation notes.** Use the same vault placeholder syntax ${vault.realm-name_alias} for SMTP and OIDC client secrets. Ensure the vault entries are created with appropriate aliases for each secret type.

## R075

**Title.** Secret scoping and naming convention

**Description.** Secrets retrieved from the vault must follow the realm-based naming convention to ensure correct scoping.

**Rationale.** The documentation states that the format of the -alias parameter depends on the key resolver, and the default is REALM_UNDERSCORE_KEY (passage 2).

**Acceptance criteria.**
- Secrets are scoped per realm.
- The placeholder correctly resolves when realm or secret names contain underscores using the REALM_UNDERSCORE_KEY resolver.

**Implementation notes.** (none)

## R076

**Title.** Vault secrets must be scoped per realm using documented naming convention

**Description.** Vault secrets must be scoped per realm. The key resolver must use the documented naming convention (e.g., REALM_UNDERSCORE_KEY) to map realm and alias names to vault entries. Realm and secret names containing underscores must resolve correctly.

**Rationale.** The documentation states that the default key resolver is REALM_UNDERSCORE_KEY and that the format of the -alias parameter depends on the key resolver used (passage 2). The documentation shows the placeholder format as ${vault.realm-name_alias} (passage 2).

**Acceptance criteria.**
- A secret stored with alias <realm-name>_<alias> is accessible via ${vault.realm-name_alias}
- Realm names containing underscores resolve to the correct vault entry
- Secret aliases containing underscores resolve to the correct vault entry
- A secret for realm A is not accessible from realm B

**Implementation notes.** Use the REALM_UNDERSCORE_KEY key resolver or configure an appropriate key resolver that handles underscores in realm and alias names correctly. Test with realm names and aliases that contain underscores.

## R077

**Title.** Secret retrieval via Java KeyStore-based vault

**Description.** The system shall allow secrets to be stored in and retrieved from a Java KeyStore-based vault.

**Rationale.** The documentation states that a Java KeyStore-based vault can be configured using a KeyStore file and accessed via runtime options (passage 2).

**Acceptance criteria.**
- Secrets can be stored in a .p12 keystore file
- Secrets can be accessed using the ${vault.realm-name_alias} placeholder

**Implementation notes.** The default key resolver is REALM_UNDERSCORE_KEY. The vault can be started using bin/kc.sh start with --vault-file, --vault-pass, and --vault-type parameters.

## R078

**Title.** LDAP bind credentials must be stored in a vault, not realm config

**Description.** The LDAP bind credential used for user federation must be retrieved from a configured secret vault (e.g., Java KeyStore or mounted file) rather than being stored in plaintext within the realm configuration. The admin console field for the LDAP bind credential must accept a vault placeholder reference instead of the raw secret value.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the LDAP Bind Credential when using LDAP-based User Federation (passage 5). Storing credentials in plaintext in realm configuration exposes them during exports and backups, violating the principle of least exposure for critical assets.

**Acceptance criteria.**
- The LDAP bind credential field in the admin console accepts a vault placeholder string (e.g., ${vault.realm-name_alias}) instead of a plaintext password.
- The realm configuration export does not contain the plaintext LDAP bind password when a vault placeholder is used.
- Keycloak successfully authenticates to the LDAP server using the credential resolved from the vault.

**Implementation notes.** Use the vault placeholder syntax ${vault.realm-name_alias} in the LDAP federation configuration. Ensure the vault is properly configured and accessible to the Keycloak server process.

## R079

**Title.** Secret placeholder resolution for realm-scoped secrets

**Description.** The system must resolve secrets using a placeholder syntax that follows a specific naming convention for realm scoping.

**Rationale.** The documentation states that secrets stored in the vault can be accessed in a realm via a placeholder using the REALM_UNDERSCORE_KEY key resolver (passage 2).

**Acceptance criteria.**
- Secrets are accessible via a placeholder syntax.
- The placeholder resolution follows the REALM_UNDERSCORE_KEY naming convention.

**Implementation notes.** (none)

## R080

**Title.** Enforce Realm-Scoped Secret Naming Convention

**Description.** The file-based vault shall resolve secrets using a naming convention that scopes secrets to a specific realm, following the pattern ${vault.<realmname>_<secretname>}.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis in Keycloak, which requires a naming convention for the file in place: ${vault.<realmname>_<secretname>} (passage 5).

**Acceptance criteria.**
- A secret file named 'realm1_secret1' is accessible only in realm 'realm1'.
- A secret file named 'realm2_secret1' is not accessible in realm 'realm1'.
- The system correctly parses the realm name from the file name.

**Implementation notes.** The key resolver must correctly identify the boundary between the realm name and the secret name based on the configured resolver logic.

## R081

**Title.** Enforce Realm-Specific Secret Naming Convention

**Description.** The system must scope secrets per realm using a specific naming convention for file-based vaults and key aliases for keystore vaults, ensuring that secrets from one realm are not accessible to another.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis, requiring a naming convention of ${vault.<realmname>_<secretname>} for files (passage 5). For keystores, the alias format depends on the key resolver, with the default REALM_UNDERSCORE_KEY resulting in ${vault.realm-name_alias} (passage 6).

**Acceptance criteria.**
- For file-based vaults, secrets are looked up in files named <realmname>_<secretname>.
- For keystore vaults, secrets are looked up using aliases formatted according to the configured key resolver (default REALM_UNDERSCORE_KEY).
- A secret defined for Realm A is not accessible when resolving a placeholder in Realm B.

**Implementation notes.** Implement the key resolver logic to correctly construct the file name or keystore alias based on the current realm context.

## R082

**Title.** Secret referencing in Administration Console

**Description.** The Administration Console must allow users to obtain the SMTP Mail server Password, LDAP Bind Credential, and OIDC identity providers Client Secret from secrets stored in vaults using placeholders.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password, the LDAP Bind Credential, and the OIDC identity providers Client Secret in the Administration Console (passage 2).

**Acceptance criteria.**
- The SMTP Mail server Password can be obtained from a vault.
- The LDAP Bind Credential can be obtained from a vault.
- The OIDC identity providers Client Secret can be obtained from a vault.
- The Admin Console uses placeholders to reference these secrets (e.g., ${vault.ldapBc}) (passage 8).

**Implementation notes.** (none)

## R083

**Title.** Vault mechanism must cover SMTP and identity-provider client secrets

**Description.** The same vault mechanism used for LDAP bind credentials must also be available for the SMTP mail server password and OIDC identity provider client secrets, ensuring consistent secret management across all sensitive configuration fields.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password and the OIDC identity providers Client Secret when integrating external identity providers (passage 5).

**Acceptance criteria.**
- The SMTP mail server password field accepts a vault placeholder.
- The OIDC identity provider client secret field accepts a vault placeholder.
- Both fields resolve the placeholder to the actual secret at runtime.
- Neither field stores the secret value in plaintext in the realm configuration.

**Implementation notes.** Ensure the vault placeholder syntax is supported in all three configuration areas: LDAP federation, SMTP settings, and OIDC identity provider settings.

## R084

**Title.** Realm-scoped secret naming convention

**Description.** Secrets must follow a specific naming convention to ensure they are scoped per realm.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis and require a naming convention: ${vault.<realmname>_<secretname>} (passage 5).

**Acceptance criteria.**
- Secrets are correctly identified using the ${vault.<realmname>_<secretname>} pattern.

**Implementation notes.** (none)

## R085

**Title.** Enforce Realm-Specific Secret Naming Convention

**Description.** Secrets must be scoped per realm using a specific naming convention. For the file-based vault, the file name must follow the pattern ${vault.<realmname>_<secretname>}. For the Java KeyStore vault, the alias must follow the pattern <realm-name>_<alias> using the REALM_UNDERSCORE_KEY resolver.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis requiring a naming convention ${vault.<realmname>_<secretname>} (passage 5). It also states that the keystore alias format depends on the key resolver, defaulting to REALM_UNDERSCORE_KEY which results in <realm-name>_<alias> (passage 6).

**Acceptance criteria.**
- A secret file named 'realm1_ldapBc' is only accessible via the placeholder ${vault.ldapBc} within the 'realm1' realm.
- A secret file named 'realm2_ldapBc' is not accessible from 'realm1'.
- A keystore entry with alias 'realm1_ldapBc' is resolved correctly for the 'realm1' realm.

**Implementation notes.** Implement strict matching of the realm name prefix in the vault lookup logic to prevent cross-realm secret access.

## R086

**Title.** Vault mechanism must cover SMTP password and OIDC client secrets

**Description.** The same vault mechanism used for LDAP bind credentials must also be available for the SMTP Mail server Password and the OIDC identity provider Client Secret. These fields in the admin console must accept vault placeholder references.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password and the OIDC identity providers Client Secret when integrating external identity providers (passage 5).

**Acceptance criteria.**
- SMTP Mail server Password field in admin console accepts a vault placeholder
- OIDC identity provider Client Secret field in admin console accepts a vault placeholder
- SMTP mail sending works using the vault-provided password
- OIDC identity provider integration works using the vault-provided client secret

**Implementation notes.** Use the same vault placeholder syntax ${vault.realm-name_alias} for SMTP and OIDC client secrets as for LDAP bind credentials. Ensure the vault contains entries for these secrets with the correct realm-scoped aliases.

## R087

**Title.** Admin console must support vault placeholder references for secrets

**Description.** The admin console fields for sensitive credentials (LDAP bind, SMTP password, OIDC client secret) must accept a placeholder reference to a vault entry rather than the secret value itself.

**Rationale.** The documentation states that secrets stored in the vaults can be used at the following places of the Administration Console: Obtain the SMTP Mail server Password, Obtain the LDAP Bind Credential, and Obtain the OIDC identity providers Client Secret (passage 5).

**Acceptance criteria.**
- The LDAP bind credential field in the admin console accepts a vault placeholder string.
- The SMTP password field in the admin console accepts a vault placeholder string.
- The OIDC identity provider client secret field in the admin console accepts a vault placeholder string.
- When a placeholder is used, the actual secret value is not displayed or stored in the realm configuration.

**Implementation notes.** The placeholder format follows the pattern ${vault.realm-name_alias} as described in the vault documentation.

## R088

**Title.** Use Vault Placeholders for LDAP Bind Credentials

**Description.** The Administration Console shall allow the LDAP Bind Credential field to accept a vault placeholder (e.g., `${vault.<secretname>}`) instead of a plaintext password, ensuring the actual secret is not stored in the realm configuration.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the LDAP Bind Credential when using LDAP-based User Federation (passage 2) and provides an example of using `${vault.ldapBc}` as the value for the Bind Credential (passage 8).

**Acceptance criteria.**
- An administrator can enter a vault placeholder in the LDAP Bind Credential field.
- The realm configuration does not contain the plaintext LDAP bind password when a vault placeholder is used.
- The system resolves the placeholder to the actual secret at runtime.

**Implementation notes.** Ensure the LDAP user federation module checks for the `${vault.` prefix and resolves the secret from the configured vault.

## R089

**Title.** Enforce Realm-Specific Secret Naming Convention

**Description.** The system shall resolve secret files for the file-based vault using the naming convention `${vault.<realmname>_<secretname>}`, ensuring secrets are scoped to the specific realm.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis and require the naming convention `${vault.<realmname>_<secretname>}` (passage 5).

**Acceptance criteria.**
- A secret file named `realm1_secret1` is accessible only in realm `realm1`.
- A secret file named `realm2_secret1` is not accessible in realm `realm1`.
- The system correctly parses the realm name and secret name from the filename.

**Implementation notes.** The key resolver `REALM_UNDERSCORE_KEY` is used by default (passage 6).

## R090

**Title.** Secret referencing in Administration Console

**Description.** The Administration Console must allow users to reference secrets using placeholders instead of plaintext values for SMTP Mail server Password, LDAP Bind Credential, and OIDC identity providers Client Secret.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password, the LDAP Bind Credential when using LDAP-based User Federation, and the OIDC identity providers Client Secret (passage 2).

**Acceptance criteria.**
- The SMTP Mail server Password field accepts a secret placeholder.
- The LDAP Bind Credential field accepts a secret placeholder.
- The OIDC identity providers Client Secret field accepts a secret placeholder.

**Implementation notes.** An example of using a placeholder is ${vault.ldapBc} (passage 8).

## R091

**Title.** Vault keystore passwords must not be stored in plaintext configuration

**Description.** The password used to access the vault keystore file must not be set in plaintext via CLI arguments or in the keycloak.conf file. It must be provided via a secure mechanism such as a mounted secret or environment variable.

**Rationale.** The documentation states: 'Avoid setting a password in plaintext by using the CLI or adding it to conf/keycloak.conf file. Instead use good practices such as using a vault / mounted secret' (passage 4).

**Acceptance criteria.**
- The --vault-pass parameter is not set in plaintext in keycloak.conf.
- The --vault-pass parameter is not set in plaintext in the startup command line.
- The vault keystore password is provided via a mounted secret file or environment variable in Kubernetes deployments.

**Implementation notes.** In Kubernetes, use a Secret resource to mount the vault password and reference it via environment variable or file mount.

## R092

**Title.** Secret referencing via placeholders in Administration Console

**Description.** The Administration Console must allow users to reference secrets using placeholders instead of entering plaintext values.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password, LDAP Bind Credential, and OIDC identity providers Client Secret in the Administration Console (passage 2). Secrets can be accessed via placeholders like ${vault.realm-name_alias} (passage 6) or ${vault.ldapBc} (passage 8).

**Acceptance criteria.**
- The SMTP Mail server Password field accepts a vault placeholder.
- The LDAP Bind Credential field accepts a vault placeholder.
- The OIDC identity providers Client Secret field accepts a vault placeholder.
- The placeholder syntax follows the documented format (e.g., ${vault.secretname}).

**Implementation notes.** (none)

## R093

**Title.** Support for multiple Vault SPI implementations

**Description.** The system must support a file-based vault implementation and a Java KeyStore-based vault implementation for storing secrets.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and Java KeyStore-based vault (passage 1).

**Acceptance criteria.**
- Secrets can be stored in a plain-text file-based vault.
- Secrets can be stored in a Java KeyStore-based vault encrypted using a password.

**Implementation notes.** File-based vault can be enabled using 'bin/kc.sh build --vault=file' and Java KeyStore-based using 'bin/kc.sh build --vault=keystore' (passage 3).

## R094

**Title.** Vault access credentials must not be stored in plaintext

**Description.** The password or access credentials for the vault itself (e.g., the keystore password) must not be stored in plaintext in configuration files or command-line arguments in production environments. Instead, use secure mechanisms such as environment variables, mounted secrets, or other secret management solutions to provide the vault access credentials to the Keycloak server.

**Rationale.** The documentation states that one should avoid setting a password in plaintext by using the CLI or adding it to conf/keycloak.conf file, and instead use good practices such as using a vault or mounted secret (passage 4). Protecting the vault access credentials is essential to prevent unauthorized access to all secrets stored in the vault.

**Acceptance criteria.**
- The vault password is not present in plaintext in keycloak.conf or command-line arguments in production deployments.
- The vault password is provided via a secure mechanism (e.g., environment variable, mounted secret, or external secret manager).
- Keycloak starts successfully and resolves vault placeholders when the vault password is provided via the secure mechanism.

**Implementation notes.** Use environment variables or mounted secrets to provide the --vault-pass value. In Kubernetes, use a Secret resource to mount the vault password. Avoid hardcoding the vault password in configuration files.

## R095

**Title.** Handle Underscores in Realm and Secret Names

**Description.** The vault key resolution logic shall correctly handle realm names and secret names that contain underscores by doubling all underscores in the names to distinguish them from the separator character.

**Rationale.** The documentation states that to process the secret correctly, you double all underscores in the <secretname> and <realmname> when REALM_UNDERSCORE_KEY key resolver is used (passage 7).

**Acceptance criteria.**
- A realm named 'sso_realm' and secret 'ldap_credential' resolves to file 'sso__realm_ldap__credential'.
- The system correctly un-doubles underscores to retrieve the correct secret for the realm and key.
- No ambiguity exists between a separator underscore and a literal underscore in the name.

**Implementation notes.** Ensure the key resolver logic strictly follows the doubling convention for both realm and secret names to prevent collision or misresolution.

## R096

**Title.** Support Java KeyStore Vault Configuration

**Description.** The system shall support the Java KeyStore-based vault, allowing secrets to be stored in a PKCS12 keystore file and accessed via placeholders, with the keystore password provided at runtime.

**Rationale.** The documentation states that the Java KeyStore-based vault implementation is useful for storing secrets in bare metal installations and can be started with `--vault-file`, `--vault-pass`, and `--vault-type` options (passage 6).

**Acceptance criteria.**
- The system can start with a specified keystore file and password.
- Secrets stored in the keystore can be accessed via the `${vault.realm-name_alias}` placeholder.
- The keystore password is not stored in the realm configuration.

**Implementation notes.** Ensure the keystore password is passed via runtime options or environment variables and not persisted in the database.

## R097

**Title.** Prevent Plaintext Secrets in Realm Configuration

**Description.** The system shall not store LDAP bind credentials, SMTP passwords, or OIDC client secrets in plaintext within the realm configuration if a valid vault reference is provided.

**Rationale.** The user story requires that secrets never sit in plaintext inside the realm configuration or its exports. The documentation shows that vault placeholders are used in the Admin Console for these fields (passage 8).

**Acceptance criteria.**
- When a vault placeholder is used for the LDAP Bind Credential, the realm configuration does not contain the plaintext password.
- When a vault placeholder is used for the SMTP Password, the realm configuration does not contain the plaintext password.
- When a vault placeholder is used for the OIDC Client Secret, the realm configuration does not contain the plaintext secret.
- Realm exports do not contain the plaintext values of secrets referenced by vault placeholders.

**Implementation notes.** Ensure that the realm configuration serialization logic replaces vault references with the placeholder string, not the resolved secret value.

## R098

**Title.** Vault secrets must be scoped per realm using documented naming convention

**Description.** Vault entries must be scoped to specific realms using the naming convention defined by the key resolver. The default key resolver is REALM_UNDERSCORE_KEY, which results in the alias format <realm-name>_<alias>.

**Rationale.** The documentation states that the default key resolver is REALM_UNDERSCORE_KEY and that secrets can be accessed via the placeholder ${vault.realm-name_alias} (passage 2). This ensures that secrets for one realm cannot be accidentally accessed by another.

**Acceptance criteria.**
- A vault entry named <realm-name>_<alias> is only accessible from the specified realm.
- A vault entry for realm A cannot be referenced by realm B.
- The naming convention correctly handles realm names and aliases containing underscores.

**Implementation notes.** Use the REALM_UNDERSCORE_KEY resolver or configure an alternative resolver that provides equivalent scoping.

## R099

**Title.** Underscore handling in secret and realm names

**Description.** The system must correctly resolve secrets when underscores are present in the realm name or the secret name by doubling the underscores in the filename.

**Rationale.** The documentation states that to process the secret correctly, all underscores in the <secretname> are doubled. When the REALM_UNDERSCORE_KEY key resolver is used, underscores in <realmname> are also doubled and <secretname> and <realmname> are separated by a single underscore (passage 7).

**Acceptance criteria.**
- A realm named 'sso_realm' with a secret named 'ldap_credential' resolves to the file 'sso__realm_ldap__credential' (passage 7).

**Implementation notes.** (none)

## R100

**Title.** Vault secret integration in Administration Console

**Description.** The Administration Console shall allow users to reference secrets stored in vaults using placeholders for SMTP Mail server Password, LDAP Bind Credentials, and OIDC identity providers Client Secret.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password, the LDAP Bind Credential, and the OIDC identity providers Client Secret in the Administration Console (passage 2).

**Acceptance criteria.**
- The SMTP Mail server Password field accepts a vault placeholder.
- The LDAP Bind Credential field accepts a vault placeholder.
- The OIDC identity providers Client Secret field accepts a vault placeholder.

**Implementation notes.** Secrets can be accessed via placeholders such as '${vault.realm-name_alias}' when using the REALM_UNDERSCORE_KEY key resolver (passage 6).

## R101

**Title.** Underscore resolution in secret and realm names

**Description.** The system shall correctly process secret names containing underscores by doubling all underscores in the <secretname> and doubling underscores in <realmname> when using the REALM_UNDERSCORE_KEY key resolver.

**Rationale.** To process the secret correctly, you double all underscores in the <secretname>. When REALM_UNDERSCORE_KEY key resolver is used, underscores in <realmname> are also doubled and <secretname> and <realmname> is separated by a single underscore (passage 7).

**Acceptance criteria.**
- Underscores in the secret name are doubled during processing.
- Underscores in the realm name are doubled when using the REALM_UNDERSCORE_KEY key resolver.
- The resulting name correctly separates the realm and secret with a single underscore.

**Implementation notes.** (none)

## R102

**Title.** Handle Underscores in Realm and Secret Names

**Description.** The system must correctly resolve secret names and realm names that contain underscores. Underscores in the realm name and secret name must be doubled in the file name or keystore alias to distinguish them from the separator.

**Rationale.** The documentation states that to process the secret correctly, all underscores in the <secretname> are doubled. When `REALM_UNDERSCORE_KEY` is used, underscores in <realmname> are also doubled, and they are separated by a single underscore (passage 7). Example: Realm `sso_realm` and secret `ldap_credential` result in file `sso__realm_ldap__credential`.

**Acceptance criteria.**
- A realm named `my_realm` and secret `my_secret` resolves to file `my__realm_my__secret`.
- A realm named `my_realm` and secret `my_secret` resolves to keystore alias `my__realm_my__secret`.
- The placeholder `${vault.my_secret}` correctly retrieves the value for realm `my_realm`.

**Implementation notes.** Ensure the string manipulation logic for doubling underscores is applied consistently for both file paths and keystore aliases.

## R103

**Title.** Support for multiple Vault SPI implementations

**Description.** The system must support a file-based vault implementation and a Java KeyStore-based vault implementation for storing secrets.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and Java KeyStore-based vault (passage 1).

**Acceptance criteria.**
- Secrets can be stored in a plain-text file-based vault.
- Secrets can be stored in a Java KeyStore-based vault encrypted using a password.

**Implementation notes.** File-based vault is useful for Kubernetes/OpenShift secrets. Java KeyStore-based vault is useful for bare metal installations (passage 1).

## R104

**Title.** Support Java KeyStore Vault Configuration

**Description.** The system shall support the Java KeyStore-based vault, allowing secrets to be stored in a PKCS12 keystore file and accessed via placeholders, with the keystore password provided at runtime.

**Rationale.** The documentation states that the Java KeyStore-based vault implementation is useful for storing secrets in bare metal installations and is encrypted using a password (passage 1). It details the runtime options --vault-file, --vault-pass, and --vault-type (passage 6).

**Acceptance criteria.**
- Keycloak starts successfully with --vault=keystore and valid keystore parameters.
- Secrets stored in the keystore are accessible via ${vault.realm-name_alias} placeholders.
- The keystore password is not stored in the realm configuration but provided via runtime options.

**Implementation notes.** Ensure the keystore file permissions are restricted and the password is passed securely (e.g., via environment variable or secure startup script) rather than hardcoded in config files.

## R105

**Title.** Realm-scoped secret naming convention

**Description.** The system shall implement a naming convention for secrets to ensure they are scoped per realm, specifically using the format '${vault.<realmname>_<secretname>}' for file-based vaults.

**Rationale.** Kubernetes/OpenShift Secrets are used on a per-realm basis in Keycloak, which requires a naming convention for the file in place: ${vault.<realmname>_<secretname>} (passage 5).

**Acceptance criteria.**
- File-based secrets follow the ${vault.<realmname>_<secretname>} naming convention.
- Secrets are correctly scoped to the specific realm.

**Implementation notes.** (none)

## R106

**Title.** Support for multiple Vault SPI implementations

**Description.** The system shall support retrieving secrets from a plain-text file-based vault and a Java KeyStore-based vault.

**Rationale.** Keycloak provides two out-of-the-box implementations of the Vault SPI: a plain-text file-based vault and Java KeyStore-based vault (passage 1).

**Acceptance criteria.**
- Secrets can be retrieved from a file-based vault.
- Secrets can be retrieved from a Java KeyStore-based vault.

**Implementation notes.** File-based vault can be enabled using 'bin/kc.sh build --vault=file' and Java KeyStore-based vault using 'bin/kc.sh build --vault=keystore' (passage 3).

## R107

**Title.** Underscore handling in secret resolution

**Description.** The system must correctly resolve secret names when underscores are present in the realm name or the secret name.

**Rationale.** The documentation states that to process the secret correctly, all underscores in the <secretname> are doubled, and when using the REALM_UNDERSCORE_KEY key resolver, underscores in <realmname> are also doubled and separated from the <secretname> by a single underscore (passage 7).

**Acceptance criteria.**
- A realm named 'sso_realm' with a secret 'ldap_credential' resolves to the file name 'sso__realm_ldap__credential' (passage 7).

**Implementation notes.** (none)

## R108

**Title.** Enforce Realm-Specific Secret Naming Convention

**Description.** The system must scope secrets per realm using a specific naming convention for file-based vaults, where the file name follows the pattern ${vault.<realmname>_<secretname>}.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis in Keycloak, which requires a naming convention for the file in place: ${vault.<realmname>_<secretname>} (passage 5).

**Acceptance criteria.**
- A secret file named <realmname>_<secretname> is correctly resolved for the specified realm.
- A secret file with a name not matching the current realm's prefix is not accessible from that realm's configuration.
- The system correctly identifies the realm context when resolving the placeholder.

**Implementation notes.** Implement the key resolver logic to parse the realm name from the file name or keystore alias and match it against the current realm context.

## R109

**Title.** Support Vault Placeholders for SMTP and OIDC Secrets

**Description.** The system must allow the SMTP mail server password and OIDC identity provider client secrets to be retrieved from the vault using placeholders, consistent with the LDAP bind credential mechanism.

**Rationale.** The documentation states that secrets stored in the vaults can be used to obtain the SMTP Mail server Password and the OIDC identity providers Client Secret when integrating external identity providers (passage 2).

**Acceptance criteria.**
- The SMTP configuration in the Admin Console accepts a vault placeholder for the password field.
- The OIDC Identity Provider configuration in the Admin Console accepts a vault placeholder for the Client Secret field.
- The system resolves these placeholders from the configured vault at runtime.

**Implementation notes.** Ensure the SMTP and OIDC Identity Provider providers check for the vault placeholder syntax and delegate resolution to the Vault SPI.

## R110

**Title.** Enforce Realm-Specific Secret Naming Convention

**Description.** Secrets must be scoped per realm. The file-based vault must use the naming convention `${vault.<realmname>_<secretname>}`. The Java KeyStore vault must use the alias format `<realm-name>_<alias>` with the `REALM_UNDERSCORE_KEY` resolver.

**Rationale.** The documentation states that Kubernetes/OpenShift Secrets are used on a per-realm basis requiring a naming convention `${vault.<realmname>_<secretname>}` (passage 5). For the KeyStore, the alias format depends on the key resolver, defaulting to `REALM_UNDERSCORE_KEY` which results in `<realm-name>_<alias>` (passage 6).

**Acceptance criteria.**
- A secret file named `realm1_ldapBc` is only accessible via the placeholder `${vault.ldapBc}` within realm `realm1`.
- A secret in the keystore with alias `realm1_ldapBc` is resolved correctly for realm `realm1`.
- Accessing a secret from a different realm fails or returns null.

**Implementation notes.** Implement the key resolver logic to parse the realm name from the current context and construct the correct file path or keystore alias.

## R111

**Title.** Support File-Based and Java KeyStore Vaults

**Description.** The system must support both file-based and Java KeyStore-based vault implementations. The file-based vault must be configurable via a base directory, and the Java KeyStore vault must be configurable via a keystore file and password.

**Rationale.** The documentation states that Keycloak provides two out-of-the-box implementations: a plain-text file-based vault and a Java KeyStore-based vault (passage 1). It details configuration for both, including `--vault-dir` for files and `--vault-file`/`--vault-pass` for keystores (passages 4, 6).

**Acceptance criteria.**
- Keycloak can be built and started with `--vault=file` and `--vault-dir` options.
- Keycloak can be built and started with `--vault=keystore`, `--vault-file`, and `--vault-pass` options.
- Secrets are successfully retrieved from both vault types.

**Implementation notes.** Ensure the build process correctly enables the selected vault type. Validate that the keystore password is not logged or exposed in process arguments if possible, or document the risk.

## R112

**Title.** Handle Underscores in Realm and Secret Names

**Description.** The system must correctly resolve secret names and realm names that contain underscores by doubling the underscores in the file name or alias, preventing ambiguity in the naming convention.

**Rationale.** The documentation states that to process secrets correctly, all underscores in the <secretname> must be doubled. When using the REALM_UNDERSCORE_KEY resolver, underscores in <realmname> are also doubled, and the realm and secret are separated by a single underscore (passage 7).

**Acceptance criteria.**
- If the realm name is 'sso_realm' and the secret name is 'ldap_credential', the file name must be 'sso__realm_ldap__credential'.
- The system correctly parses the doubled underscores to identify the realm and secret boundaries.
- Secrets with underscores in their names are resolved correctly without conflict.

**Implementation notes.** Implement the string manipulation logic to double underscores in realm and secret names before constructing the file path or keystore alias.
