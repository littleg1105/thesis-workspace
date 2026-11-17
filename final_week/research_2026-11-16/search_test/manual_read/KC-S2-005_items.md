# Manual reading: KC-S2-005 (123 requirements, mixed, the option is hidden)

**Story.** Operate Keycloak in FIPS approved mode. As the compliance lead at a government contractor, I want our Keycloak deployment to run in FIPS 140-2 approved mode, so that only validated cryptography is used for TLS, password hashing and token signing while existing users can still log in.

**Criteria.**
1. Keycloak starts with the FIPS-validated cryptography provider in approved mode and logs confirm it
2. Server keystore and truststore use a keystore type permitted in approved mode
3. Users whose existing passwords are shorter than the approved-mode minimum can still authenticate
4. Realm, client and identity-provider keys meet the approved-mode minimum sizes
5. The required provider libraries are deployed with the server

## R001

**Title.** Maintain User Authentication Compatibility

**Description.** Users with existing passwords that do not meet the new FIPS-compliant minimum length or complexity must still be able to authenticate, potentially through a migration or exception mechanism.

**Rationale.** The user story explicitly states that users whose existing passwords are shorter than the approved-mode minimum can still authenticate. This requires a strategy for handling legacy credentials.

**Acceptance criteria.**
- Users with pre-existing short passwords can successfully log in
- A mechanism exists to prompt or force password updates to meet FIPS standards

**Implementation notes.** Configure Keycloak to allow login for existing users while enforcing new password policies for new users or password changes. Consider a forced password reset policy for non-compliant accounts.

## R002

**Title.** Minimum Key Sizes for RSA and HMAC

**Description.** All RSA keys used for the realm, clients, and identity providers must be at least 2048 bits. HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long), including client secrets used for Signed JWT with Client Secret.

**Rationale.** The documentation states that RSA keys of 1024 bits do not work and 2048 is the minimum for realm, client, and IDP keys (passage 3). It also states that HMAC SHA-XXX keys must be at least 112 bits or 14 characters long, including client secrets for Signed JWT with Client Secret (passage 3 and passage 4).

**Acceptance criteria.**
- RSA keys smaller than 2048 bits are rejected
- HMAC SHA-XXX keys/client secrets shorter than 14 characters are rejected

**Implementation notes.** (none)

## R003

**Title.** FIPS 140-2 Approved Mode Operation

**Description.** Keycloak must be configured to run in FIPS 140-2 approved mode using the BCFIPS bits and the --fips-mode=strict option.

**Rationale.** To run in FIPS compliant mode, BouncyCastle-FIPS bits must be added to the Keycloak distribution and the --fips-mode=strict option must be used to ensure BouncyCastle FIPS uses approved mode (passage 2, passage 6).

**Acceptance criteria.**
- The startup log contains 'KC' provider with the note about 'Approved' 'Mode'
- The server uses only FIPS approved cryptography algorithms

**Implementation notes.** Ensure BouncyCastle-FIPS bits are added to the distribution as they are not shipped with Keycloak (passage 2).

## R004

**Title.** Legacy Password Authentication Support

**Description.** The system must allow users with existing passwords that are shorter than the new FIPS-mandated minimum length to authenticate.

**Rationale.** The user story requires that existing users can still log in even if their passwords are shorter than the approved-mode minimum.

**Acceptance criteria.**
- Users with legacy passwords can successfully authenticate in FIPS mode.

**Implementation notes.** (none)

## R005

**Title.** Deployment of BCFIPS Provider Libraries

**Description.** The required BouncyCastle FIPS provider libraries must be present in the server and CLI environments.

**Rationale.** The documentation states that for the CLI to use BCFIPS, the BCFIPS jars must be copied to the CLI library folder (passage 6).

**Acceptance criteria.**
- The server and CLI tools successfully utilize BCFIPS dependencies.
- Required jars (bc-fips, bctls-fips, bcutil-fips) are present in the appropriate library folders.

**Implementation notes.** Copy jars to $KEYCLOAK_HOME/bin/client/lib/ for CLI usage.

## R006

**Title.** Deploy FIPS-Validated Provider Libraries

**Description.** The Keycloak server must include the BouncyCastle FIPS (BCFIPS) provider libraries in its classpath to ensure that only FIPS-validated cryptography is used.

**Rationale.** The documentation states that Keycloak uses only FIPS approved cryptography algorithms in FIPS mode, and that the BCFIPS provider is used for this purpose (passage 1, 5). The CLI section also mentions copying BCFIPS jars to ensure they are used (passage 6), implying the server must have them available.

**Acceptance criteria.**
- The `bc-fips-*.jar`, `bctls-fips-*.jar`, and `bcutil-fips-*.jar` files are present in the Keycloak providers directory.
- The server startup log confirms the BCFIPS provider is loaded and active.
- No plain BouncyCastle (non-FIPS) jars are present that could override the FIPS providers.

**Implementation notes.** Ensure the FIPS jars are copied to `$KEYCLOAK_HOME/providers/` or the equivalent container path. Verify the version matches the Keycloak version.

## R007

**Title.** FIPS Compliant Cryptography for TLS and Tokens

**Description.** Keycloak must use only FIPS approved cryptography algorithms for its functionality when running in FIPS 140-2 compliant mode.

**Rationale.** The documentation states that in FIPS 140-2 compliant mode, Keycloak will use only FIPS approved cryptography algorithms for its functionality (passage 1).

**Acceptance criteria.**
- All cryptographic operations (TLS, token signing, hashing) use FIPS approved algorithms

**Implementation notes.** (none)

## R008

**Title.** Use BCFKS Keystore Type in Strict Mode

**Description.** When running in FIPS strict mode, the server keystore and truststore must use the BCFKS keystore type, as it is the default and permitted type for approved mode.

**Rationale.** The documentation states that in strict mode, the default keystore type (as well as default truststore type) is BCFKS, and if a different type is used, it is required to use the option `--https-key-store-type` with the appropriate type (passage 5).

**Acceptance criteria.**
- The server configuration uses `bcfks` as the keystore type for the HTTPS key store.
- The server configuration uses `bcfks` as the truststore type for the HTTPS trust store.

**Implementation notes.** Ensure the keystore files are generated as BCFKS or explicitly set `--https-key-store-type=bcfks` and `--https-trust-store-type=bcfks` if not using defaults.

## R009

**Title.** Ensure System FIPS Mode is Enabled

**Description.** The operating system on which Keycloak runs must be in FIPS mode. This ensures that the underlying OpenJDK is in FIPS mode and uses only FIPS-enabled security providers.

**Rationale.** The documentation states that to run in FIPS 140-2, Keycloak should run on a FIPS 140-2 enabled system, and when the system is in FIPS mode, it makes sure that the underlying OpenJDK is in FIPS mode as well (passage 1).

**Acceptance criteria.**
- The command 'fips-mode-setup --check' returns that the system is in FIPS mode
- The Java security providers configured in 'java.security' are FIPS-enabled

**Implementation notes.** It is recommended that the system is in FIPS mode since installation rather than subsequently enabling it.

## R010

**Title.** Approved Keystore Types for Strict Mode

**Description.** When running in strict mode, the server must use BCFKS keystores for the server keystore and truststore.

**Rationale.** In strict mode, jks and pkcs12 keystores are not supported and it is required to use another keystore like bcfks (passage 6, passage 7).

**Acceptance criteria.**
- The server uses BCFKS for the server keystore
- The server uses BCFKS for the truststore

**Implementation notes.** Use the --https-key-store-type=bcfks option (passage 6).

## R011

**Title.** Deployment of BCFIPS Provider Libraries

**Description.** The BouncyCastle FIPS (BCFIPS) and related dependencies must be present in the server and CLI environments.

**Rationale.** The documentation states that for the CLI to use BCFIPS, the BCFIPS jars must be present in the CLI library folder (passage 6).

**Acceptance criteria.**
- BCFIPS jars are present in the server/CLI library folders.

**Implementation notes.** Copy jars such as bc-fips-*.jar, bctls-fips-*.jar, and bcutil-fips-*.jar to the appropriate library folders (passage 6).

## R012

**Title.** Restriction of JWE Algorithms in Strict Mode

**Description.** JSON Web Encryption (JWE) using the RSA1_5 algorithm is not allowed in strict mode.

**Rationale.** The documentation states that JWE with algorithm RSA1_5 is not allowed in strict mode by default (passage 3).

**Acceptance criteria.**
- Attempts to use RSA1_5 for JWE in strict mode are rejected.

**Implementation notes.** (none)

## R013

**Title.** Enforce minimum client secret length for JWT authentication

**Description.** Clients using the `Signed JWT with Client Secret` authentication method must use client secrets that are at least 14 characters long. This ensures compliance with the FIPS approved-mode requirement for HMAC SHA-XXX keys to be at least 112 bits.

**Rationale.** The documentation states that HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long) in FIPS strict mode, and that client secrets for `client-secret-jwt` should be at least 14 characters long (passage 3).

**Acceptance criteria.**
- All clients using `client-secret-jwt` authentication have secrets of at least 14 characters.
- The server rejects or warns about client secrets shorter than 14 characters in FIPS strict mode.
- Newly generated client secrets meet the 14-character minimum requirement.

**Implementation notes.** Audit existing client secrets for `client-secret-jwt` clients and regenerate any that are shorter than 14 characters. Use Keycloak-generated secrets, which always fulfill this requirement.

## R014

**Title.** Password Hashing and Compatibility in FIPS Mode

**Description.** In BCFIPS approved mode, user passwords must be at least 112 bits (effectively 14 characters) when using the PBKDF2 algorithm. To allow existing users with shorter passwords to authenticate, the system must support padding via the max-padding-length property for pbkdf2-sha512 or pbkdf2-sha256.

**Rationale.** The documentation states that BCFIPS approved mode requires passwords to be at least 112 bits (effectively 14 characters) with PBKDF2 algorithm (passage 1). It also states that adding the max-padding-length option for pbkdf2-sha256 ensures users with shorter passwords can log in (passage 3).

**Acceptance criteria.**
- Users with passwords shorter than 14 characters can authenticate if max-padding-length is configured.
- The system uses PBKDF2 for password hashing in FIPS approved mode.

**Implementation notes.** Use --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 or --spi-password-hashing--pbkdf2-sha256--max-padding-length=14.

## R015

**Title.** Use BCFKS Keystore Type in Strict Mode

**Description.** When running in FIPS strict mode, the server keystore and truststore must use the BCFKS type, as this is the default and permitted type for approved mode.

**Rationale.** The documentation states that in strict mode, the default keystore type (as well as default truststore type) is BCFKS, and if a different type is used, it must be explicitly specified (passage 5).

**Acceptance criteria.**
- The `--https-key-store-type` is set to `bcfks` or left as default in strict mode
- The `--https-trust-store-type` is set to `bcfks` or left as default in strict mode

**Implementation notes.** Ensure the keystore files are generated as BCFKS keystores. If using PKCS12, explicit configuration is required, but BCFKS is the recommended default for strict mode.

## R016

**Title.** Ensure password compatibility for existing users in FIPS mode

**Description.** Users with existing passwords shorter than the FIPS approved-mode minimum (14 characters for PBKDF2) must still be able to authenticate. The server must be configured to handle shorter passwords from non-FIPS environments, for example by setting the `max-padding-length` property of the `pbkdf2-sha512` provider to 14, or by ensuring the realm password policy enforces a minimum length of 14 characters for new passwords.

**Rationale.** The documentation states that BCFIPS approved mode requires passwords to be at least 112 bits (effectively 14 characters) with PBKDF2, and that setting `max-padding-length` to 14 allows verification of previously stored shorter passwords (passage 1). It also notes that if users have shorter passwords from a non-FIPS environment, this option ensures they can log in (passage 1).

**Acceptance criteria.**
- Users with passwords shorter than 14 characters created before FIPS migration can successfully log in.
- The server configuration includes the `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14` option or an equivalent realm password policy.
- New passwords created after FIPS migration meet the 14-character minimum requirement.

**Implementation notes.** Start the Keycloak server with the option `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14` to support legacy shorter passwords. Alternatively, set the realm password policy to require a minimum length of 14 characters for new passwords.

## R017

**Title.** Deploy FIPS-Validated Provider Libraries

**Description.** The Keycloak server deployment must include the BouncyCastle FIPS provider libraries to ensure only FIPS-approved cryptography algorithms are used.

**Rationale.** The documentation states that Keycloak supports running in FIPS 140-2 compliant mode where it will use only FIPS approved cryptography algorithms, and this requires the system to be in FIPS mode and use FIPS enabled security providers (passage 1).

**Acceptance criteria.**
- The BouncyCastle FIPS JAR files are present in the Keycloak providers directory.
- The Java security configuration points to the FIPS-enabled security providers.

**Implementation notes.** Ensure the `bc-fips-*.jar`, `bctls-fips-*.jar`, and `bcutil-fips-*.jar` files are deployed with the server.

## R018

**Title.** Approved Keystore Types for Strict Mode

**Description.** When operating in strict mode, Keycloak must not use jks or pkcs12 keystores. An alternative such as bcfks must be used.

**Rationale.** The documentation states that jks and pkcs12 keystores are not supported in Keycloak when using strict mode and it is required to use another keystore like bcfks (passage 1).

**Acceptance criteria.**
- Keycloak fails to start or throws an error if jks or pkcs12 keystores are used in strict mode
- Keycloak successfully starts using bcfks in strict mode

**Implementation notes.** (none)

## R019

**Title.** FIPS Compliant Keystore and Truststore Types

**Description.** When running in strict FIPS mode, the server must use the BCFKS keystore type for the HTTPS keystore and truststore.

**Rationale.** The documentation states that in strict mode, the default keystore type (as well as default truststore type) is BCFKS (passage 5).

**Acceptance criteria.**
- The server is started with the appropriate --https-key-store-type=bcfks option if a different type is used (passage 5).

**Implementation notes.** If using a different keystore type, the --https-key-store-type option must be used (passage 5).

## R020

**Title.** Password and Key Minimum Security Standards

**Description.** The system must enforce minimum security standards for passwords, realm keys, client keys, and identity-provider keys as required by the FIPS approved mode.

**Rationale.** The user story requires that existing users can still log in even if passwords are shorter than the approved-mode minimum, and that keys meet approved-mode minimum sizes.

**Acceptance criteria.**
- Users with passwords shorter than the FIPS minimum can still authenticate
- Realm, client, and identity-provider keys meet the minimum sizes required by the approved mode

**Implementation notes.** (none)

## R021

**Title.** Enable FIPS 140-2 Approved Mode

**Description.** The Keycloak server must be configured to run in FIPS 140-2 approved mode by enabling the 'fips' feature and setting the 'fips-mode' option to 'strict'. This ensures that only FIPS-validated cryptography algorithms are used for all cryptographic operations.

**Rationale.** The documentation states that the 'fips-mode' option is automatically set to 'non-strict' when the 'fips' feature is enabled, but using '--features=fips --fips-mode=strict' results in BouncyCastle FIPS using 'approved mode' with stricter security requirements (passage 6).

**Acceptance criteria.**
- Keycloak starts with the command line arguments including '--features=fips' and '--fips-mode=strict'.
- The startup log contains a message indicating the KC provider is in 'Approved Mode', e.g., 'FIPS1402Provider created: KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)'.

**Implementation notes.** Ensure the underlying system (e.g., RHEL) is in FIPS mode and the OpenJDK is configured to use FIPS-enabled security providers.

## R022

**Title.** Approved Keystore Types for Strict Mode

**Description.** When operating in strict mode, Keycloak must use supported keystore types. Specifically, jks and pkcs12 keystores are not supported.

**Rationale.** The documentation states that jks and pkcs12 keystores are not supported in Keycloak when using strict mode (passage 1).

**Acceptance criteria.**
- Keycloak fails to start or throws an error if jks or pkcs12 keystores are used in strict mode.
- Keycloak successfully uses bcfks keystores in strict mode.

**Implementation notes.** Consider using bcfks as mentioned in the documentation.

## R023

**Title.** Enable FIPS 140-2 Strict Mode

**Description.** The Keycloak server must be started with the `fips` feature enabled and the `fips-mode` option set to `strict` to ensure BouncyCastle FIPS operates in approved mode.

**Rationale.** The documentation states that the `fips-mode` option is automatically set to `non-strict` when the `fips` feature is enabled, but the more secure alternative is to use `--features=fips --fips-mode=strict` in which case BouncyCastle FIPS will use "approved mode" (passage 5).

**Acceptance criteria.**
- The server startup command includes `--features=fips` and `--fips-mode=strict`.
- The server startup log contains the string `FIPS1402Provider created: KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)`.

**Implementation notes.** Use the command `bin/kc.sh start --features=fips --fips-mode=strict`.

## R024

**Title.** Support Legacy Short Passwords in Approved Mode

**Description.** Users with existing passwords shorter than the 14-character minimum required by BCFIPS approved mode must still be able to authenticate. This is achieved by configuring the 'max-padding-length' property of the 'pbkdf2-sha512' password hashing provider to 14, which allows verification of shorter hashes by adding padding.

**Rationale.** The documentation states that BCFIPS approved mode requires passwords to be at least 112 bits (effectively 14 characters) with PBKDF2, but setting 'max-padding-length' to 14 for the 'pbkdf2-sha512' provider allows backwards compatibility with previously stored shorter passwords (passage 7).

**Acceptance criteria.**
- The server is started with the option '--spi-password-hashing--pbkdf2-sha512--max-padding-length=14' or equivalent configuration.
- A user with a password shorter than 14 characters can successfully log in.

**Implementation notes.** This setting is backwards compatible and does not break FIPS compliance. It allows verification of hashes created with shorter passwords.

## R025

**Title.** Use BCFKS Keystore Type in Strict Mode

**Description.** When running in FIPS strict mode, the server keystore and truststore must use the BCFKS keystore type, or the specific keystore type must be explicitly configured if a different type is used.

**Rationale.** The documentation states that in strict mode, the default keystore type (as well as default truststore type) is BCFKS, and if a different keystore type is used, it is required to use the option `--https-key-store-type` with the appropriate type (passage 5).

**Acceptance criteria.**
- The server configuration uses BCFKS as the keystore type, or explicitly specifies the keystore type via `--https-key-store-type`.
- The server starts successfully without keystore type errors in strict mode.

**Implementation notes.** Ensure the keystore file is generated as BCFKS or explicitly set `--https-key-store-type=bcfks` if using a BCFKS keystore.

## R026

**Title.** Restriction on JWE RSA1_5 Algorithm

**Description.** JSON Web Encryption (JWE) using the RSA1_5 algorithm is not allowed in strict mode.

**Rationale.** The documentation states that JWE with algorithm RSA1_5 is not allowed in strict mode by default (passage 3).

**Acceptance criteria.**
- Attempts to use JWE with RSA1_5 in strict mode are rejected

**Implementation notes.** (none)

## R027

**Title.** Deploy FIPS-Validated Provider Libraries

**Description.** The Keycloak server must be deployed with the BouncyCastle FIPS dependencies (bc-fips, bctls-fips, bcutil-fips) to ensure only validated cryptography is used.

**Rationale.** The documentation states that to run in FIPS mode, Keycloak should use FIPS approved cryptography algorithms, and for CLI tools, BCFIPS dependencies must be present; by extension, the server requires these libraries to function in FIPS mode (passage 1, passage 6).

**Acceptance criteria.**
- The `bc-fips-*.jar`, `bctls-fips-*.jar`, and `bcutil-fips-*.jar` files are present in the Keycloak providers directory.
- The server startup log confirms the use of FIPS-enabled security providers.

**Implementation notes.** Ensure the FIPS-enabled JARs are included in the deployment package or container image.

## R028

**Title.** Enable BCFIPS Strict Approved Mode

**Description.** Keycloak must be configured to run in BCFIPS strict mode to ensure BouncyCastle FIPS uses approved mode.

**Rationale.** The documentation states that using --features=fips --fips-mode=strict results in BouncyCastle FIPS using approved mode (passage 5).

**Acceptance criteria.**
- The startup log contains 'KC' provider with the note about 'Approved' 'Mode'
- The log entry matches the format: FIPS1402Provider created: KC(BCFIPS version [version] Approved Mode, FIPS-JVM: enabled) (passage 5)

**Implementation notes.** Use the command line arguments --features=fips --fips-mode=strict (passage 5).

## R029

**Title.** Approved Keystore and Truststore Types

**Description.** When running in FIPS strict mode, the server must use BCFKS keystore and truststore types.

**Rationale.** The documentation states that in strict mode, the default keystore type and default truststore type is BCFKS, and that jks and pkcs12 keystores are not supported in Keycloak when using strict mode (passage 6, passage 7).

**Acceptance criteria.**
- The server uses BCFKS for the keystore
- The server uses BCFKS for the truststore

**Implementation notes.** If a different keystore type is desired, the --https-key-store-type option must be used (passage 6).

## R030

**Title.** Ensure Key Sizes Meet FIPS Approved Minimums

**Description.** Realm, client, and identity-provider keys must meet the minimum size requirements for FIPS 140-2 approved mode to ensure cryptographic strength.

**Rationale.** The user story requires that keys meet approved-mode minimum sizes. While the documentation does not specify exact bit lengths, FIPS 140-2 generally requires RSA keys of at least 2048 bits. The documentation mentions generating keys with RSA (passage 3), implying standard cryptographic practices apply.

**Acceptance criteria.**
- All RSA keys used for signing and encryption are at least 2048 bits in length.
- No keys smaller than the FIPS 140-2 minimum are present in the realm or client configurations.

**Implementation notes.** Audit existing keys and regenerate any that are below the FIPS 140-2 minimum size (e.g., RSA < 2048 bits).

## R031

**Title.** Use FIPS-approved keystore types in strict mode

**Description.** The Keycloak server must use a keystore type supported in FIPS strict mode for its server keystore and truststore. The `jks` and `pkcs12` keystore types are not supported in Keycloak when using strict mode. Operators must use an alternative keystore type, such as `bcfks`, for importing or generating keystores for OIDC or SAML clients and realm keys.

**Rationale.** The documentation states that `jks` and `pkcs12` keystores are not supported in Keycloak when using strict mode, and it is required to use another keystore like `bcfks` (passage 1).

**Acceptance criteria.**
- The server configuration specifies a keystore type other than `jks` or `pkcs12` when FIPS strict mode is enabled.
- The server starts successfully without keystore-related errors in FIPS strict mode.
- Realm keys and client keys are stored in a keystore type compatible with FIPS strict mode.

**Implementation notes.** Configure the Keycloak server to use the `bcfks` keystore type for realm keys and client certificates when operating in FIPS strict mode. Avoid using `jks` or `pkcs12` for these components.

## R032

**Title.** Backward Compatibility for Short Passwords

**Description.** Keycloak must allow authentication for existing users with passwords shorter than the 14-character FIPS approved minimum.

**Rationale.** The documentation states that BCFIPS approved mode requires passwords to be at least 112 bits (effectively 14 characters) with PBKDF2 algorithm, but users can use the property max-padding-length of provider pbkdf2-sha512 of SPI password-hashing set to 14 to provide additional padding when verifying a hash (passage 7).

**Acceptance criteria.**
- Users with passwords shorter than 14 characters can successfully authenticate
- The --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 option is applied if necessary

**Implementation notes.** Alternatively, the password policy for realms can be set to require passwords at least 14 characters long (passage 7).

## R033

**Title.** Cryptographic Algorithm Compliance

**Description.** Keycloak must use only FIPS approved cryptography algorithms for all functionality when running in FIPS 140-2 compliant mode.

**Rationale.** The documentation states that in FIPS 140-2 compliant mode, Keycloak will use only FIPS approved cryptography algorithms for its functionality (passage 1).

**Acceptance criteria.**
- All cryptographic operations (TLS, hashing, signing) use FIPS approved algorithms

**Implementation notes.** (none)

## R034

**Title.** Enforce FIPS 140-2 Approved Mode Cryptography Provider

**Description.** The Keycloak server must be configured to start with the FIPS-validated cryptography provider in approved mode. The server logs must confirm that the FIPS provider is active and in approved mode upon startup.

**Rationale.** The user story requires the deployment to run in FIPS 140-2 approved mode to ensure only validated cryptography is used. Passage 4 mentions migrating to a FIPS environment and implies the need for specific configuration to enable this mode.

**Acceptance criteria.**
- Server startup logs explicitly state that the FIPS provider is active in approved mode.
- No non-FIPS compliant cryptographic algorithms are used for TLS, password hashing, or token signing.

**Implementation notes.** Configure the Java security providers to prioritize the BCFIPS provider in approved mode. Verify via logs that the provider is loaded correctly.

## R035

**Title.** Deploy FIPS-Validated BouncyCastle Library

**Description.** The FIPS-validated version of the BouncyCastle library (BCFIPS) must be downloaded and added to the Keycloak distribution. The default BouncyCastle library shipped with Keycloak is not FIPS compliant and must be replaced or supplemented with the FIPS-validated bits.

**Rationale.** The documentation states that the default version of the BouncyCastle library shipped with Keycloak is not FIPS compliant, and to run in FIPS compliant mode, one needs to download BouncyCastle-FIPS bits and add them to the Keycloak distribution (passage 2).

**Acceptance criteria.**
- The Keycloak distribution contains the FIPS-validated BouncyCastle library files
- Keycloak uses the BCFIPS bits instead of the default BouncyCastle bits when executing in FIPS mode

**Implementation notes.** Download the BouncyCastle-FIPS bits from the official source and place them in the Keycloak lib directory as per vendor instructions.

## R036

**Title.** Minimum Key Sizes for RSA and HMAC

**Description.** All RSA keys used for the realm, clients, and identity providers must be at least 2048 bits. HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long), including client secrets used for Signed JWT with Client Secret.

**Rationale.** The documentation states that RSA keys of 1024 bits do not work and 2048 is the minimum for realm, client, and IDP keys (passage 3). It also states that HMAC SHA-XXX keys must be at least 112 bits or 14 characters long, including client secrets for Signed JWT with Client Secret (passage 3).

**Acceptance criteria.**
- RSA keys smaller than 2048 bits are rejected or fail to function.
- Client secrets for Signed JWT with Client Secret are at least 14 characters long.

**Implementation notes.** (none)

## R037

**Title.** Use Permitted Keystore Types in Approved Mode

**Description.** The server keystore and truststore must use a keystore type permitted in FIPS approved (strict) mode. The 'jks' and 'pkcs12' keystores are not supported in strict mode. The 'bcfks' keystore type is the default and recommended type for strict mode.

**Rationale.** The documentation states that in strict mode, the default keystore type is BCFKS, and 'jks' and 'pkcs12' keystores are not supported in Keycloak when using strict mode (passage 6, passage 7).

**Acceptance criteria.**
- The server keystore is of type 'bcfks'
- The server truststore is of type 'bcfks'
- No 'jks' or 'pkcs12' keystores are used for server SSL configuration in strict mode

**Implementation notes.** Generate keystores using the 'bcfks' type. If using a different type, explicitly specify it with '--https-key-store-type'.

## R038

**Title.** Password Algorithm Compliance

**Description.** The system must use FIPS-compliant password hashing algorithms, such as pbkdf2-sha512, instead of argon2 when in a FIPS environment.

**Rationale.** The documentation states that argon2 is not supported for FIPS 140-2 and recommends overriding the default to pbkdf2-sha512 for FIPS compliance (passage 4).

**Acceptance criteria.**
- The password hashing algorithm is set to a FIPS-compliant algorithm like pbkdf2-sha512
- Users with argon2 hashes are identified as unable to login in FIPS mode unless migrated

**Implementation notes.** (none)

## R039

**Title.** Approved Keystore and Truststore Types

**Description.** When running in strict FIPS mode, the server must use the BCFKS keystore and truststore types.

**Rationale.** The documentation states that in strict mode, the default keystore type (as well as default truststore type) is BCFKS (passage 5).

**Acceptance criteria.**
- The server is configured with --https-key-store-type=bcfks
- The truststore is configured with the appropriate type if it is not the default

**Implementation notes.** If a different keystore type is used, the --https-key-store-type option must be used (passage 5).

## R040

**Title.** Minimum RSA Key Size

**Description.** All RSA keys used by the realm, clients, and identity providers must be at least 2048 bits.

**Rationale.** The documentation states that RSA keys of 1024 bits do not work and 2048 is the minimum for realm keys, client keys, and IDP keys (passage 3).

**Acceptance criteria.**
- Keycloak rejects or fails to use RSA keys with a bit length less than 2048 in strict mode
- Realm, client, and IDP keys of 2048 bits or higher are accepted

**Implementation notes.** (none)

## R041

**Title.** Ensure Cryptographic Key Sizes Meet FIPS Standards

**Description.** All cryptographic keys used for realm, client, and identity-provider configurations (including OIDC and SAML client keys) must meet the minimum size requirements enforced by FIPS 140-2 approved mode. Keys that do not meet these standards must be regenerated.

**Rationale.** The documentation implies that strict mode results in stricter security requirements on cryptography and security algorithms (passage 6). While specific key sizes are not listed in the provided passages, FIPS 140-2 generally mandates minimum key lengths (e.g., RSA 2048+). The requirement is derived from the need to comply with 'approved mode' restrictions (passage 6, 7).

**Acceptance criteria.**
- All realm signing keys meet FIPS 140-2 minimum key length requirements.
- All client and identity-provider keys meet FIPS 140-2 minimum key length requirements.
- No keys below the FIPS minimum size are present in the system.

**Implementation notes.** Verify existing keys in the Admin Console or database. Regenerate any keys that are too short for FIPS approved mode.

## R042

**Title.** Enforce FIPS 140-2 Approved Mode Cryptography Provider

**Description.** The Keycloak server must be configured to start with the FIPS-validated cryptography provider in approved mode. The server logs must confirm that the FIPS provider is active and in approved mode upon startup.

**Rationale.** The user story requires the deployment to run in FIPS 140-2 approved mode to ensure only validated cryptography is used. Passage 1 and 3 describe the restrictions and behaviors specific to strict/approved mode, implying the provider must be explicitly enabled and verified.

**Acceptance criteria.**
- Server startup logs contain a confirmation message indicating the FIPS provider is active in approved mode.
- No non-FIPS compliant cryptographic algorithms are used for TLS, password hashing, or token signing.

**Implementation notes.** Configure the Java security provider order to prioritize the BCFIPS provider in approved mode. Verify via logs that the provider is loaded correctly.

## R043

**Title.** Enable BCFIPS Strict Approved Mode

**Description.** Keycloak must be configured to run in BCFIPS strict mode to ensure the use of approved cryptography and security algorithms.

**Rationale.** The documentation states that using the option --features=fips --fips-mode=strict results in BouncyCastle FIPS using approved mode, which imposes stricter security requirements on cryptography and security algorithms (passage 5).

**Acceptance criteria.**
- The startup log contains 'KC' provider with the note about 'Approved' 'Mode'
- The startup log shows 'FIPS1402Provider created: KC(BCFIPS version 2.0102 Approved Mode, FIPS-JVM: enabled)'

**Implementation notes.** Use the command line arguments --features=fips --fips-mode=strict.

## R044

**Title.** Minimum Cryptographic Key Sizes

**Description.** All keys used for realm, client, and identity-provider configurations must meet the minimum size requirements defined by the FIPS approved mode.

**Rationale.** The user story requires that realm, client and identity-provider keys meet the approved-mode minimum sizes.

**Acceptance criteria.**
- Key sizes for all security-sensitive entities are verified against FIPS standards.

**Implementation notes.** (none)

## R045

**Title.** Enforce Minimum Key Sizes for Realm, Client, and IDP Keys

**Description.** All RSA keys used by the Keycloak realm, clients, and identity providers must be at least 2048 bits in length. Keys of 1024 bits are not permitted in FIPS approved mode.

**Rationale.** Passage 3 states that RSA keys of 1024 bits do not work in strict mode and that 2048 is the minimum. This applies to realm keys, client keys, and IDP keys. Passage 4 reinforces this by stating that all functionality relying on keys must use RSA keys of at least 2048 bits before switching to FIPS strict mode.

**Acceptance criteria.**
- All realm keys, client keys, and IDP keys are RSA keys with a size of 2048 bits or greater.
- No 1024-bit RSA keys are present in the realm or client configurations.

**Implementation notes.** Audit existing keys in the Admin Console. Regenerate any keys smaller than 2048 bits. Ensure new keys are generated with a minimum size of 2048 bits.

## R046

**Title.** Deploy FIPS-Validated BouncyCastle Library

**Description.** The FIPS-validated version of the BouncyCastle library (BCFIPS) must be downloaded and added to the Keycloak distribution. The default BouncyCastle library shipped with Keycloak is not FIPS compliant and must be replaced or supplemented by the FIPS-validated bits for the server to operate in FIPS mode.

**Rationale.** The documentation states that the default BouncyCastle library is not FIPS compliant, and to run in FIPS compliant mode, one needs to download BouncyCastle-FIPS bits and add them to the Keycloak distribution (passage 2).

**Acceptance criteria.**
- The Keycloak distribution includes the BouncyCastle FIPS validated library.
- The server uses the BCFIPS bits instead of the default BouncyCastle bits when executing in FIPS mode.

**Implementation notes.** Keycloak does not ship the FIPS validated BouncyCastle library officially; it must be manually added to the distribution.

## R047

**Title.** FIPS Compliant Cryptographic Algorithms

**Description.** Keycloak must use only FIPS approved cryptography algorithms for all its functionality when running in FIPS 140-2 compliant mode.

**Rationale.** The documentation states that in FIPS 140-2 compliant mode, Keycloak will use only FIPS approved cryptography algorithms for its functionality (passage 1).

**Acceptance criteria.**
- All cryptographic operations (TLS, hashing, signing) use algorithms validated under FIPS 140-2.
- The system is running on a FIPS 140-2 enabled system (e.g., RHEL or Fedora with FIPS enabled) (passage 1).

**Implementation notes.** (none)

## R048

**Title.** Support Legacy Short Passwords in Approved Mode

**Description.** Users with existing passwords shorter than the 14-character minimum required by BCFIPS approved mode must still be able to authenticate. This is achieved by configuring the 'max-padding-length' property of the 'pbkdf2-sha512' password hashing provider to 14, which allows verification of shorter hashes by padding them.

**Rationale.** The documentation states that BCFIPS approved mode requires passwords to be at least 112 bits (effectively 14 characters) with PBKDF2 (passage 7). It also states that setting 'max-padding-length' to 14 for the 'pbkdf2-sha512' provider allows verification of previously stored shorter passwords and is backwards compatible (passage 7).

**Acceptance criteria.**
- The server is started with the option '--spi-password-hashing--pbkdf2-sha512--max-padding-length=14' or equivalent configuration.
- A user with a password shorter than 14 characters (stored before FIPS mode was enabled) can successfully log in.

**Implementation notes.** This setting does not break FIPS compliance but allows legacy passwords to work (passage 7). New passwords should ideally be 14+ characters.

## R049

**Title.** Cryptographic Algorithm Compliance

**Description.** All cryptographic functionality must use only FIPS approved cryptography algorithms.

**Rationale.** The documentation states that when running in FIPS 140-2 compliant mode, Keycloak will use only FIPS approved cryptography algorithms for its functionality (passage 1).

**Acceptance criteria.**
- All cryptographic operations (TLS, hashing, signing) use algorithms approved by FIPS 140-2.

**Implementation notes.** (none)

## R050

**Title.** Minimum Cryptographic Key Sizes

**Description.** All keys used for realms, clients, and identity providers must meet the minimum key size requirements defined by the FIPS approved mode.

**Rationale.** The documentation states that strict mode results in stricter security requirements on cryptography and security algorithms (passage 5).

**Acceptance criteria.**
- Realm keys meet FIPS minimum size
- Client keys meet FIPS minimum size
- Identity provider keys meet FIPS minimum size

**Implementation notes.** (none)

## R051

**Title.** Enable BCFIPS Strict Approved Mode

**Description.** Keycloak must be configured to run in BCFIPS strict mode to ensure the use of approved cryptography and security algorithms.

**Rationale.** The documentation states that using --features=fips --fips-mode=strict results in BouncyCastle FIPS using approved mode, which imposes stricter security requirements on cryptography and security algorithms (passage 5).

**Acceptance criteria.**
- The startup log contains 'KC' provider with the note about 'Approved' 'Mode'
- The startup log shows 'FIPS1402Provider created: KC(BCFIPS version 2.0102 Approved Mode, FIPS-JVM: enabled)'

**Implementation notes.** Use the command line arguments --features=fips --fips-mode=strict (passage 5).

## R052

**Title.** Verify FIPS Mode on Host System

**Description.** The underlying operating system must be in FIPS mode to ensure the OpenJDK uses FIPS-enabled security providers.

**Rationale.** The documentation states that to run in FIPS 140-2, Keycloak should run on a FIPS 140-2 enabled system, and that the system in FIPS mode ensures the underlying OpenJDK is in FIPS mode (passage 1).

**Acceptance criteria.**
- The command `fips-mode-setup --check` returns a success status on the host system.
- The Keycloak server log confirms that FIPS-JVM is enabled.

**Implementation notes.** Enable FIPS mode on the host system before deploying Keycloak, preferably during installation.

## R053

**Title.** Verify Cryptographic Provider Initialization

**Description.** The Keycloak server startup logs must confirm that the FIPS-validated cryptography provider is initialized in approved mode.

**Rationale.** The documentation states that when starting the server in strict mode, the startup log should contain `KC` provider with the note about `Approved` `Mode` such as `FIPS1402Provider created: KC(BCFIPS version 2.0102 Approved Mode, FIPS-JVM: enabled)` (passage 5).

**Acceptance criteria.**
- The startup log explicitly logs the initialization of the FIPS1402Provider in Approved Mode.
- The log confirms that FIPS-JVM is enabled.

**Implementation notes.** Enable TRACE logging for crypto-related packages (`org.keycloak.common.crypto`, `org.keycloak.crypto`) during verification to ensure detailed provider initialization logs are available.

## R054

**Title.** Maintain User Authentication Compatibility in FIPS Mode

**Description.** The Keycloak deployment must ensure that existing users can continue to authenticate after switching to FIPS approved mode. This includes handling password hashing algorithms that may have different minimum requirements or behaviors in FIPS mode, ensuring that legacy password hashes remain valid or are migrated appropriately without breaking login functionality.

**Rationale.** The user story explicitly requires that 'existing users can still log in' and that 'Users whose existing passwords are shorter than the approved-mode minimum can still authenticate'. While the documentation does not specify the exact password hashing algorithm changes in FIPS mode, it confirms that FIPS mode restricts the system to FIPS approved algorithms (passage 1), which may impact legacy password hash compatibility. General security best practices for cryptographic migration require maintaining backward compatibility or providing a migration path.

**Acceptance criteria.**
- Users with pre-existing accounts can successfully log in after enabling FIPS strict mode.
- No authentication failures occur due to cryptographic algorithm mismatches for existing user credentials.

**Implementation notes.** Test authentication flows for a sample of existing users before full rollout. Verify that the password hashing algorithm used by Keycloak in FIPS mode is compatible with existing stored hashes or that a re-hash strategy is in place.

## R055

**Title.** Enable FIPS 140-2 Approved Mode

**Description.** The Keycloak server must be configured to run in FIPS 140-2 approved mode by enabling the 'fips' feature and setting the 'fips-mode' option to 'strict'. This ensures that only FIPS-validated cryptographic algorithms are used for all security functions.

**Rationale.** The documentation states that to run BouncyCastle FIPS in 'approved mode', the server must be started with '--features=fips --fips-mode=strict' (passage 6). This mode enforces stricter security requirements on cryptography and security algorithms (passage 6).

**Acceptance criteria.**
- The server startup command includes '--features=fips' and '--fips-mode=strict'.
- The server startup log contains a message indicating the KC provider is in 'Approved Mode' (e.g., 'FIPS1402Provider created: KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)').

**Implementation notes.** Ensure the underlying system (e.g., RHEL) is in FIPS mode before starting Keycloak. Verify with 'fips-mode-setup --check' (passage 1).

## R056

**Title.** Ensure FIPS-Compliant Password Hashing Algorithm

**Description.** The password hashing algorithm must be FIPS 140-2 compliant. If the default algorithm is `argon2`, it must be overridden to a FIPS-compliant algorithm such as `pbkdf2-sha512` before users are created or migrated.

**Rationale.** Passage 4 states that `argon2` is not supported for FIPS 140-2 and that users with `argon2` hashed passwords will not be able to log in after switching to FIPS. It recommends overriding the default algorithm to `pbkdf2-sha512` for FIPS compliance.

**Acceptance criteria.**
- The realm password policy specifies a FIPS-compliant hashing algorithm (e.g., `pbkdf2-sha512`).
- No new users are created with `argon2` hashed passwords in a FIPS environment.

**Implementation notes.** Set the realm password policy to use `pbkdf2-sha512`. If migrating existing users with `argon2` hashes, force a password reset for those users.

## R057

**Title.** Ensure Client Secrets Meet Minimum Length for JWT Authentication

**Description.** Clients using 'Signed JWT with Client Secret' authentication must have secrets that are at least 14 characters long to comply with FIPS approved mode requirements for HMAC keys.

**Rationale.** Passage 3 states that 'HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long)' and specifically mentions that client secrets for 'Signed JWT with Client Secret' should be at least 14 characters long. Passage 4 also advises ensuring clients use at least 14-character secrets.

**Acceptance criteria.**
- All clients configured with 'Signed JWT with Client Secret' have secrets of at least 14 characters.
- The server validates or enforces this length during client configuration or authentication.

**Implementation notes.** Audit existing client secrets. Regenerate any secrets shorter than 14 characters using the Keycloak server's secret generation feature, which fulfills this requirement.

## R058

**Title.** Backward Compatibility for Short Passwords

**Description.** Keycloak must allow authentication for existing users with passwords shorter than 14 characters when in strict mode.

**Rationale.** BCFIPS approved mode requires passwords to be at least 112 bits (effectively 14 characters) with PBKDF2 algorithm, but padding can be used to allow shorter passwords (passage 7).

**Acceptance criteria.**
- Users with passwords shorter than 14 characters can successfully authenticate
- The property max-padding-length of provider pbkdf2-sha512 of SPI password-hashing is set to 14

**Implementation notes.** Use the startup option --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 (passage 7).

## R059

**Title.** Disable Incompatible Authentication Methods in FIPS Mode

**Description.** Kerberos authentication must be disabled or removed from the realm configuration when operating in FIPS mode, as it may not work and is automatically switched to DISABLED during migration.

**Rationale.** Passage 4 states that Kerberos authentication may not work in a FIPS environment and that the Kerberos authenticator is automatically switched to DISABLED when migrated to FIPS. It recommends removing Kerberos user storage providers and disabling Kerberos-related functionality in LDAP providers.

**Acceptance criteria.**
- No Kerberos authenticators are enabled in any authentication flow.
- No Kerberos user storage providers are configured in the realm.

**Implementation notes.** Remove Kerberos authenticators from authentication flows. Disable Kerberos functionality in LDAP providers. Remove Kerberos user storage providers.

## R060

**Title.** Enable FIPS 140-2 Approved Mode

**Description.** The Keycloak server must be configured to run in FIPS 140-2 approved mode by enabling the 'fips' feature and setting the 'fips-mode' option to 'strict'. This ensures that only FIPS-validated cryptographic algorithms are used for all security functions.

**Rationale.** The documentation states that the 'fips-mode' option is automatically set to 'non-strict' when the 'fips' feature is enabled, but the more secure alternative is to use '--features=fips --fips-mode=strict' in which case BouncyCastle FIPS will use 'approved mode' (passage 6).

**Acceptance criteria.**
- Keycloak starts with the command line arguments '--features=fips --fips-mode=strict'
- The startup log contains the message 'FIPS1402Provider created: KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)'

**Implementation notes.** Ensure the underlying system (e.g., RHEL) is in FIPS mode before starting Keycloak. Verify with 'fips-mode-setup --check'.

## R061

**Title.** Password Hashing and Compatibility for FIPS

**Description.** In BCFIPS approved mode, passwords must be at least 112 bits (effectively 14 characters) using the PBKDF2 algorithm. To allow existing users with shorter passwords to authenticate, the max-padding-length property must be configured for the pbkdf2-sha512 provider to 14. For users with pbkdf2-sha256, the --spi-password-hashing--pbkdf2-sha256--max-padding-length=14 option should be added.

**Rationale.** The documentation states that BCFIPS approved mode requires passwords to be at least 112 bits (effectively 14 characters) with PBKDF2 algorithm (passage 1). It also states that adding the max-padding-length=14 option for pbkdf2-sha256 ensures users with shorter passwords can log in (passage 3).

**Acceptance criteria.**
- Users with passwords shorter than 14 characters can authenticate when max-padding-length is configured
- Password hashing uses PBKDF2 in BCFIPS approved mode

**Implementation notes.** Use --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 or --spi-password-hashing--pbkdf2-sha256--max-padding-length=14 depending on the algorithm used.

## R062

**Title.** Deploy FIPS-Validated Provider Libraries

**Description.** The Keycloak server deployment must include the BouncyCastle FIPS provider libraries to ensure only FIPS-approved cryptographic algorithms are used.

**Rationale.** The documentation states that Keycloak supports running in FIPS 140-2 compliant mode where it will use only FIPS approved cryptography algorithms, and this requires running on a FIPS 140-2 enabled system with FIPS enabled security providers (passage 1).

**Acceptance criteria.**
- The Keycloak server process loads the BouncyCastle FIPS provider.
- The system is verified to be in FIPS mode using `fips-mode-setup --check`.

**Implementation notes.** Ensure the underlying OpenJDK is in FIPS mode and uses FIPS enabled security providers. Verify system FIPS status with `fips-mode-setup --check`.

## R063

**Title.** Minimum Cryptographic Key Sizes

**Description.** All keys used for realms, clients, and identity providers must meet the minimum size requirements defined by the FIPS approved mode.

**Rationale.** The documentation states that strict mode results in stricter security requirements on cryptography and security algorithms (passage 5).

**Acceptance criteria.**
- Realm keys meet FIPS approved minimum sizes
- Client keys meet FIPS approved minimum sizes
- Identity provider keys meet FIPS approved minimum sizes

**Implementation notes.** (none)

## R064

**Title.** Enforce Minimum Length for HMAC and Client Secrets

**Description.** HMAC SHA-XXX keys and client secrets used for authentication (e.g., in `client-secret-jwt`) must be at least 112 bits (or 14 characters) long.

**Rationale.** Passage 3 states that HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long) in strict mode. It specifically mentions that client secrets for OIDC clients using `Signed JWT with Client Secret` should be at least 14 characters long.

**Acceptance criteria.**
- All client secrets configured for `client-secret-jwt` authentication are at least 14 characters long.
- All HMAC keys used in the system are at least 112 bits in length.

**Implementation notes.** Regenerate any client secrets shorter than 14 characters. Use Keycloak-generated secrets which fulfill this requirement.

## R065

**Title.** Verify FIPS-Validated Provider Libraries are Deployed

**Description.** The Keycloak server deployment must include the BouncyCastle FIPS (BCFIPS) provider libraries. The server must detect and use these FIPS-enabled dependencies instead of plain BouncyCastle dependencies to ensure all cryptographic operations are performed by the validated module.

**Rationale.** The documentation states that to run in FIPS mode, Keycloak uses only FIPS approved cryptography algorithms. For CLI tools, it notes that BCFIPS dependencies must be present for the tool to automatically use them instead of plain BC (passage 6). While passage 6 is about CLI, the principle applies to the server: the FIPS feature relies on the presence of FIPS-enabled security providers in the JVM environment (passage 1).

**Acceptance criteria.**
- The Keycloak server process loads the BCFIPS provider.
- The startup log confirms the use of the FIPS-enabled security providers.

**Implementation notes.** Ensure the container image or server installation includes the `bc-fips-*.jar`, `bctls-fips-*.jar`, and `bcutil-fips-*.jar` libraries in the providers directory or classpath as required by the FIPS feature (passage 6).

## R066

**Title.** Maintain User Authentication Compatibility

**Description.** Users with existing passwords that may not meet new FIPS-approved mode constraints (e.g., minimum length or complexity) must still be able to authenticate.

**Rationale.** The user story explicitly states that users whose existing passwords are shorter than the approved-mode minimum can still authenticate. This is a business requirement to ensure continuity of service during the transition to FIPS mode.

**Acceptance criteria.**
- Users with pre-existing passwords that do not meet new FIPS-related password policies can still log in.
- Password verification uses FIPS-approved hashing algorithms (e.g., PBKDF2, bcrypt) without rejecting valid existing hashes.

**Implementation notes.** Ensure that the password hashing algorithm used for verification is FIPS-approved and that existing password hashes are compatible with the new configuration.

## R067

**Title.** FIPS 140-2 Approved Mode Operation

**Description.** Keycloak must be configured to run in BCFIPS approved mode using the --fips-mode=strict option.

**Rationale.** To run in FIPS compliant mode, Keycloak must use BCFIPS bits and strict mode ensures BouncyCastle FIPS uses approved mode (passage 2, passage 6).

**Acceptance criteria.**
- The startup log contains 'KC' provider with a note about 'Approved' 'Mode'
- The server is started with the --fips-mode=strict flag

**Implementation notes.** Ensure BouncyCastle-FIPS bits are added to the Keycloak distribution as they are not shipped by default (passage 2).

## R068

**Title.** Enforce Minimum Key Sizes for Cryptographic Keys

**Description.** Realm, client, and identity-provider keys must meet the minimum size requirements imposed by FIPS 140-2 approved mode. Cryptographic keys used for signing tokens and securing communications must be generated with algorithms and key sizes that are FIPS-validated.

**Rationale.** The user story requires that keys meet approved-mode minimum sizes. While the documentation does not specify exact bit lengths for all key types, it states that strict mode results in stricter security requirements on cryptography and security algorithms (passage 6).

**Acceptance criteria.**
- All signing keys for realms, clients, and identity providers are generated using FIPS-validated algorithms.
- Key sizes meet the minimum requirements for the respective algorithms in FIPS approved mode.

**Implementation notes.** Verify that existing keys are compliant or regenerate them using the FIPS-validated provider.

## R069

**Title.** Disable Kerberos authentication in FIPS environment

**Description.** Kerberos authentication must be disabled in the FIPS environment. If the authentication flow uses the `Kerberos` authenticator, it will be automatically switched to `DISABLED` when migrated to FIPS. Operators should remove any `Kerberos` user storage providers and disable `Kerberos` related functionality in LDAP providers before switching to FIPS.

**Rationale.** The documentation states that Kerberos authentication may not work in FIPS mode, and that the `Kerberos` authenticator is automatically switched to `DISABLED` when migrated to FIPS (passage 4).

**Acceptance criteria.**
- No `Kerberos` user storage providers are configured in realms when FIPS mode is enabled.
- The `Kerberos` authenticator is not present in any active authentication flow.
- LDAP providers do not have `Kerberos` related functionality enabled.

**Implementation notes.** Before enabling FIPS mode, remove all `Kerberos` user storage providers from realms and disable `Kerberos` functionality in LDAP providers. Verify that no authentication flows use the `Kerberos` authenticator.

## R070

**Title.** Enforce minimum RSA key size of 2048 bits

**Description.** All RSA keys used by the Keycloak realm, clients, and identity providers must be at least 2048 bits in length. RSA keys of 1024 bits are not supported in FIPS strict mode. This applies to realm keys, client keys, and IDP keys.

**Rationale.** The documentation states that RSA keys of 1024 bits do not work in FIPS strict mode and that 2048 is the minimum, applying to realm keys, client keys, and IDP keys (passage 3).

**Acceptance criteria.**
- All realm keys are RSA keys of at least 2048 bits.
- All client keys are RSA keys of at least 2048 bits.
- All identity provider keys are RSA keys of at least 2048 bits.
- The server rejects or fails to load keys smaller than 2048 bits in FIPS strict mode.

**Implementation notes.** Audit all existing realm, client, and IDP keys to ensure they are at least 2048 bits. Regenerate any keys that are smaller than 2048 bits before enabling FIPS strict mode.

## R071

**Title.** FIPS Compliant Keystore and Truststore Types

**Description.** When running in strict FIPS mode, the server must use the BCFKS keystore type for the HTTPS keystore and truststore.

**Rationale.** The documentation states that in strict mode, the default keystore type (as well as default truststore type) is BCFKS (passage 5).

**Acceptance criteria.**
- The HTTPS keystore type is set to 'bcfks'
- The truststore type is set to 'bcfks'

**Implementation notes.** If a different keystore type is desired, the '--https-key-store-type' option must be used (passage 5).

## R072

**Title.** Approved Keystore and Truststore Types

**Description.** When running in strict FIPS mode, the server must use BCFKS for the default keystore and truststore types.

**Rationale.** The documentation states that in strict mode, the default keystore type (as well as default truststore type) is BCFKS (passage 5).

**Acceptance criteria.**
- The server is configured with a BCFKS keystore type
- If a different type is used, the --https-key-store-type option is explicitly provided (passage 5)

**Implementation notes.** If using a different keystore type, use the --https-key-store-type option (passage 5).

## R073

**Title.** Disable unsupported JWE algorithms in FIPS strict mode

**Description.** JSON Web Encryption (JWE) with the `RSA1_5` algorithm must not be allowed in FIPS strict mode. Only `RSA-OAEP` and `RSA-OAEP-256` are permitted. The server must not use the backward compatibility system property `-Dorg.bouncycastle.rsa.allow_pkcs15_enc=true` in production FIPS strict mode deployments.

**Rationale.** The documentation states that JWE with algorithm `RSA1_5` is not allowed in strict mode by default, and that `RSA-OAEP` and `RSA-OAEP-256` are still available (passage 3).

**Acceptance criteria.**
- The server does not accept JWE tokens encrypted with `RSA1_5` in FIPS strict mode.
- The server accepts JWE tokens encrypted with `RSA-OAEP` or `RSA-OAEP-256`.
- The system property `-Dorg.bouncycastle.rsa.allow_pkcs15_enc=true` is not set in the production environment.

**Implementation notes.** Ensure that the Keycloak server is not started with the `-Dorg.bouncycastle.rsa.allow_pkcs15_enc=true` system property when in FIPS strict mode. Configure clients to use `RSA-OAEP` or `RSA-OAEP-256` for JWE.

## R074

**Title.** Approved Keystore and Truststore Types

**Description.** When running in strict FIPS mode, the server must use the BCFKS keystore type for the server keystore and truststore.

**Rationale.** The documentation states that in strict mode, the default keystore type (as well as default truststore type) is BCFKS (passage 5).

**Acceptance criteria.**
- The server is configured with --https-key-store-type=bcfks
- The truststore is configured with the appropriate type for strict mode

**Implementation notes.** If a different keystore type is desired, the --https-key-store-type option must be used.

## R075

**Title.** Use Permitted Keystore Types in FIPS Approved Mode

**Description.** The server keystore and truststore must use a keystore type that is permitted in FIPS approved mode. Specifically, `jks` and `pkcs12` keystores are not supported in strict mode; a supported type such as `bcfks` must be used.

**Rationale.** Passage 1 states that `jks` and `pkcs12` keystores are not supported in Keycloak when using strict mode and that `bcfks` is required. Passage 2 notes that `pkcs12` works in non-approved mode but has limitations in FIPS mode regarding secret keys, reinforcing the need for a compliant keystore type in approved mode.

**Acceptance criteria.**
- The server configuration specifies a keystore type other than `jks` or `pkcs12` (e.g., `bcfks`).
- The server starts successfully without keystore-related errors in FIPS approved mode.

**Implementation notes.** Generate or import keystores using the `bcfks` type. Ensure the `java.security` file is configured to use FIPS-enabled providers.

## R076

**Title.** Approved Keystore Types for Strict Mode

**Description.** When running in strict mode, Keycloak must use BCFKS or other supported keystore types; jks and pkcs12 are not supported.

**Rationale.** In strict mode, jks and pkcs12 keystores are not supported and it is required to use another keystore like bcfks (passage 7).

**Acceptance criteria.**
- The server successfully starts using a bcfks keystore type
- The server does not attempt to use jks or pkcs12 in strict mode

**Implementation notes.** Use the --https-key-store-type=bcfks option if a BCFKS keystore is used (passage 6).

## R077

**Title.** Handle password hashing algorithm migration for FIPS compliance

**Description.** If users have passwords hashed with algorithms not supported in FIPS 140-2 (such as `argon2`), they must be able to reset their passwords after migrating to the FIPS environment. The server should support password reset mechanisms for users whose passwords cannot be verified in FIPS mode.

**Rationale.** The documentation states that `argon2` is not supported for FIPS 140-2, and that users with `argon2`-hashed passwords will not be able to log in after switching to FIPS, recommending password reset via 'Forget password' or email (passage 4).

**Acceptance criteria.**
- Users with `argon2`-hashed passwords can reset their passwords after FIPS migration.
- The password reset flow works correctly in FIPS mode.
- New passwords are hashed with a FIPS-compliant algorithm (e.g., `pbkdf2-sha512`).

**Implementation notes.** Before migrating to FIPS, identify users with `argon2`-hashed passwords. After migration, send password reset emails to these users or instruct them to use the 'Forget password' feature. Ensure the realm password policy uses a FIPS-compliant algorithm like `pbkdf2-sha512` for new passwords.

## R078

**Title.** Ensure Cryptographic Key Sizes Meet FIPS Standards

**Description.** All cryptographic keys used for TLS, token signing, and password hashing must meet the minimum size requirements defined by FIPS 140-2 approved mode.

**Rationale.** The user story requires that realm, client, and identity-provider keys meet approved-mode minimum sizes. FIPS 140-2 approved mode enforces specific minimum key lengths for RSA and other algorithms.

**Acceptance criteria.**
- TLS server certificate uses RSA keys of at least 2048 bits
- JWT signing keys use RSA keys of at least 2048 bits
- Password hashing algorithms use parameters compliant with FIPS 140-2

**Implementation notes.** Audit existing realm and client keys. Regenerate any keys that do not meet the minimum size requirements for FIPS 140-2 approved mode.

## R079

**Title.** Minimum HMAC SHA-XXX Key Length

**Description.** HMAC SHA-XXX keys, including client secrets used for Signed JWT with Client Secret, must be at least 112 bits or 14 characters long.

**Rationale.** The documentation states that HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long) and client secrets for Signed JWT with Client Secret must meet this requirement (passage 3).

**Acceptance criteria.**
- Client secrets used for Signed JWT with Client Secret are verified to be at least 14 characters long
- HMAC SHA-XXX keys are validated against the 112-bit minimum

**Implementation notes.** (none)

## R080

**Title.** Enable FIPS 140-2 Strict Approved Mode

**Description.** Keycloak must be configured to run in BouncyCastle FIPS (BCFIPS) 'approved mode' using the '--fips-mode=strict' option.

**Rationale.** The documentation states that using '--features=fips --fips-mode=strict' results in BouncyCastle FIPS using 'approved mode', which imposes stricter security requirements on cryptography and security algorithms (passage 5).

**Acceptance criteria.**
- The startup log contains 'KC' provider with the note about 'Approved' 'Mode' (e.g., 'FIPS1402Provider created: KC(BCFIPS version 2.0102 Approved Mode, FIPS-JVM: enabled)')
- The server is started with the '--fips-mode=strict' flag

**Implementation notes.** Ensure the underlying system is FIPS 140-2 enabled (e.g., RHEL or Fedora) so that OpenJDK is also in FIPS mode (passage 1).

## R081

**Title.** Support Legacy Short Passwords in FIPS Approved Mode

**Description.** Users with existing passwords shorter than the 14-character minimum required by BCFIPS approved mode must still be able to authenticate. This is achieved by configuring the password hashing provider to allow additional padding for verification.

**Rationale.** Passage 1 states that 'User passwords must be 14 characters or longer' in strict mode but provides a mechanism to allow shorter passwords by setting 'max-padding-length' of the 'pbkdf2-sha512' provider to 14. This ensures backwards compatibility for existing users.

**Acceptance criteria.**
- A user with a password shorter than 14 characters can successfully log in.
- The server configuration includes the 'max-padding-length' parameter for the password hashing provider.

**Implementation notes.** Set the server startup option '--spi-password-hashing--pbkdf2-sha512--max-padding-length=14'. If using older algorithms like pbkdf2-sha256, also set '--spi-password-hashing--pbkdf2-sha256--max-padding-length=14' as noted in Passage 3.

## R082

**Title.** FIPS Compliant Keystore and Truststore Configuration

**Description.** When running in strict FIPS mode, the server must use the BCFKS keystore type for the server keystore and truststore.

**Rationale.** The documentation states that in strict mode, the default keystore type (as well as default truststore type) is BCFKS (passage 5).

**Acceptance criteria.**
- The server is started with the appropriate --https-key-store-type=bcfks option if a different type is used.
- The keystore and truststore types are permitted in approved mode.

**Implementation notes.** If using a different keystore type than BCFKS in strict mode, the --https-key-store-type option must be used.

## R083

**Title.** Use Permitted Keystore Types in FIPS Approved Mode

**Description.** The server keystore and truststore must use a keystore type that is permitted in FIPS approved mode. PKCS12 and JKS keystores are not supported in strict mode; a supported type such as BCFKS must be used.

**Rationale.** Passage 1 states that 'jks and pkcs12 keystores are not supported in Keycloak when using strict mode' and that 'it is required to use another keystore (like bcfks)'. Passage 2 notes that PKCS12 keystores do not manage secret keys in FIPS mode due to BCFIPS provider limitations.

**Acceptance criteria.**
- The server keystore and truststore are configured to use a keystore type other than JKS or PKCS12 (e.g., BCFKS).
- The server starts successfully without keystore-related errors in FIPS approved mode.

**Implementation notes.** Generate or import keystores using a supported type like BCFKS. Avoid using keytool with -storetype pkcs12 or jks for the server keystore in this mode.

## R084

**Title.** Use BCFKS Keystore Type for FIPS Approved Mode

**Description.** When running in FIPS strict (approved) mode, the server keystore and truststore must use the BCFKS keystore type. If a different keystore type is required, it must be explicitly specified using the `--https-key-store-type` option, but BCFKS is the default and recommended type for this mode.

**Rationale.** The documentation states that in strict mode, the default keystore type (as well as default truststore type) is BCFKS. If a different keystore type is used, it is required to use the option `--https-key-store-type` with the appropriate type (passage 5).

**Acceptance criteria.**
- The server configuration uses the BCFKS keystore type for the HTTPS keystore.
- If a non-BCFKS keystore is used, the `--https-key-store-type` parameter is explicitly set to the correct type.

**Implementation notes.** Generate the keystore using the BCFKS format compatible with the FIPS provider. Note that PKCS12 keystores do not manage secret (symmetric) keys in FIPS mode (passage 3).

## R085

**Title.** Minimum Cryptographic Key Sizes

**Description.** All keys used for realm, client, and identity-provider configurations must meet the minimum size requirements defined by the FIPS approved mode.

**Rationale.** The user story requires that keys meet the approved-mode minimum sizes to ensure compliance.

**Acceptance criteria.**
- All realm keys meet FIPS minimum size requirements
- All client keys meet FIPS minimum size requirements
- All identity-provider keys meet FIPS minimum size requirements

**Implementation notes.** (none)

## R086

**Title.** Cryptographic Algorithm Compliance

**Description.** All cryptographic algorithms used for TLS, password hashing, and token signing must be FIPS approved.

**Rationale.** The documentation states that when running in FIPS 140-2 compliant mode, Keycloak will use only FIPS approved cryptography algorithms for its functionality (passage 1).

**Acceptance criteria.**
- Verification that no non-approved algorithms are used for TLS, hashing, or signing

**Implementation notes.** (none)

## R087

**Title.** Ensure Compatibility with Existing User Credentials

**Description.** The Keycloak deployment in FIPS approved mode must allow users with existing passwords that may not meet new strict cryptographic minimums to continue authenticating successfully.

**Rationale.** The user story requires that existing users can still log in. While the documentation does not specify password hashing algorithm changes in FIPS mode, the requirement for backward compatibility is a functional constraint of the story. General security best practices dictate that existing valid credentials should not be invalidated by a cryptographic mode change unless explicitly migrated.

**Acceptance criteria.**
- Users with pre-existing passwords can successfully authenticate after enabling FIPS strict mode.
- No mass password reset is required for existing users due to the FIPS mode change.

**Implementation notes.** Verify that the password hashing algorithm used for existing users is compatible with the FIPS-approved provider or that the provider supports verification of legacy hashes.

## R088

**Title.** Validate Key Sizes for Approved Mode

**Description.** Realm, client, and identity-provider keys must meet the minimum size requirements enforced by the FIPS approved mode cryptography provider.

**Rationale.** The user story requires that keys meet approved-mode minimum sizes. The documentation states that strict mode results in stricter security requirements on cryptography and security algorithms (passage 5). Specific minimum sizes are not detailed in the provided passages, so this is a general requirement based on the story's acceptance criteria.

**Acceptance criteria.**
- All realm signing keys meet the minimum key size required by FIPS 140-2 approved mode.
- All client and identity-provider keys meet the minimum key size required by FIPS 140-2 approved mode.
- The server rejects or warns about keys that do not meet the minimum size requirements during startup or configuration.

**Implementation notes.** Audit existing realm and client keys to ensure they comply with FIPS 140-2 minimum key length standards (e.g., RSA 2048-bit or higher).

## R089

**Title.** Support Legacy Short Passwords in Approved Mode

**Description.** Users with existing passwords shorter than the 14-character minimum required by BCFIPS approved mode must still be able to authenticate. This is achieved by configuring the 'max-padding-length' property of the 'pbkdf2-sha512' password hashing provider to 14.

**Rationale.** The documentation states that BCFIPS approved mode requires passwords to be at least 112 bits (effectively 14 characters) with PBKDF2, and setting the property 'max-padding-length' of provider 'pbkdf2-sha512' of SPI 'password-hashing' to 14 provides additional padding when verifying a hash, allowing shorter previously stored passwords to work (passage 7).

**Acceptance criteria.**
- The server is started with the option '--spi-password-hashing--pbkdf2-sha512--max-padding-length=14'
- A user with a password shorter than 14 characters can successfully log in

**Implementation notes.** This setting is backwards compatible with previously stored passwords. It does not break FIPS compliance.

## R090

**Title.** Enable FIPS 140-2 Strict Mode

**Description.** The Keycloak server must be started with the FIPS feature enabled and the fips-mode option set to strict to ensure BouncyCastle FIPS operates in approved mode.

**Rationale.** The documentation states that the `fips-mode` option is automatically set to `non-strict` when the `fips` feature is enabled, but the more secure alternative is to use `--features=fips` `--fips-mode=strict` in which case BouncyCastle FIPS will use "approved mode" (passage 5).

**Acceptance criteria.**
- The server startup command includes `--features=fips` and `--fips-mode=strict`.
- The server startup log contains the string `FIPS1402Provider created: KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)`.

**Implementation notes.** Use the command line arguments `--features=fips --fips-mode=strict` when starting the Keycloak server.

## R091

**Title.** Legacy Password Authentication Support

**Description.** The system must allow authentication for existing users whose passwords do not meet the new FIPS-compliant minimum length requirements.

**Rationale.** The user story specifies that existing users must still be able to log in despite changes to approved-mode minimums.

**Acceptance criteria.**
- Users with passwords shorter than the FIPS-approved minimum can successfully authenticate

**Implementation notes.** (none)

## R092

**Title.** Deployment of BCFIPS Provider Libraries

**Description.** The required BouncyCastle FIPS (BCFIPS) dependencies must be present in the server and CLI environments.

**Rationale.** The documentation states that for the CLI to use BCFIPS, the BCFIPS jars must be copied to the CLI library folder (passage 6).

**Acceptance criteria.**
- BCFIPS jars are present in the server's provider directory
- BCFIPS jars are present in the CLI library folder for kcadm.sh and kcreg.sh

**Implementation notes.** Copy jars such as bc-fips-*.jar, bctls-fips-*.jar, and bcutil-fips-*.jar to the appropriate library folders.

## R093

**Title.** Ensure FIPS-Compliant System Environment

**Description.** The Keycloak server must run on a system where FIPS 140-2 is enabled at the OS level, ensuring the underlying OpenJDK uses only FIPS-enabled security providers.

**Rationale.** The documentation states that to run in FIPS 140-2, Keycloak should run on a FIPS 140-2 enabled system, usually RHEL or Fedora, and that the system in FIPS mode ensures OpenJDK uses only FIPS enabled security providers (passage 1).

**Acceptance criteria.**
- The host system reports FIPS mode as enabled (e.g., via `fips-mode-setup --check`).
- The Java security providers configured in `java.security` are FIPS-enabled.
- Keycloak startup logs confirm the use of FIPS-enabled providers.

**Implementation notes.** Verify the OS is RHEL 8/9 or compatible with FIPS enabled. Check `java.security` for FIPS providers.

## R094

**Title.** Maintain User Authentication Compatibility

**Description.** Users with existing passwords that do not meet the new FIPS-approved minimum length or complexity requirements must still be able to authenticate, or be prompted to update their credentials in a secure manner.

**Rationale.** The user story explicitly states that users whose existing passwords are shorter than the approved-mode minimum can still authenticate. This is a business requirement to ensure continuity of service during the transition to FIPS mode.

**Acceptance criteria.**
- Users with pre-existing passwords can log in successfully after enabling FIPS strict mode.
- If password policies are tightened, a mechanism exists to allow legacy logins or force password resets without locking out users.
- No authentication failures occur solely due to password length changes in the FIPS configuration.

**Implementation notes.** Test authentication with a sample of existing users. Verify that the password hashing algorithm (e.g., PBKDF2, Argon2) is FIPS-compliant and that legacy hashes can be verified.

## R095

**Title.** Use Permitted Keystore Types in Approved Mode

**Description.** The server keystore and truststore must use a keystore type permitted in FIPS approved (strict) mode. The 'jks' and 'pkcs12' keystores are not supported in strict mode. The 'bcfks' keystore type is the default in strict mode and should be used, or another supported type must be explicitly configured.

**Rationale.** The documentation states that in strict mode, the default keystore type is BCFKS, and 'jks' and 'pkcs12' keystores are not supported in Keycloak when using strict mode (passage 6, passage 7).

**Acceptance criteria.**
- The server keystore and truststore are not of type 'jks' or 'pkcs12'.
- The keystore type is 'bcfks' or another type explicitly supported in strict mode.
- If a non-default keystore type is used, the '--https-key-store-type' option is set appropriately.

**Implementation notes.** Generate keystores using the 'bcfks' type or ensure the configuration explicitly specifies a supported type if not using the default.

## R096

**Title.** Backward Compatibility for Short Passwords

**Description.** Keycloak must allow authentication for users with passwords shorter than 14 characters when running in FIPS approved mode.

**Rationale.** BCFIPS approved mode requires passwords to be at least 112 bits (effectively 14 characters) with PBKDF2 algorithm, but the property max-padding-length of provider pbkdf2-sha512 of SPI password-hashing can be set to 14 to provide additional padding for verification (passage 7).

**Acceptance criteria.**
- Users with passwords shorter than 14 characters can successfully authenticate
- The --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 option is used if necessary

**Implementation notes.** Alternatively, set the password policy in the realm to require passwords at least 14 characters long (passage 7).

## R097

**Title.** FIPS 140-2 Approved Mode Operation

**Description.** Keycloak must be configured to run in FIPS 140-2 approved mode using the BCFIPS bits and the --fips-mode=strict option.

**Rationale.** The documentation states that Keycloak supports running in FIPS 140-2 compliant mode (passage 1), requires BouncyCastle-FIPS bits to be added to the distribution to achieve compliance (passage 2), and that using --fips-mode=strict results in BouncyCastle FIPS using approved mode (passage 6).

**Acceptance criteria.**
- The startup log contains 'KC' provider with a note about 'Approved' 'Mode'
- The server uses only FIPS approved cryptography algorithms

**Implementation notes.** Ensure BouncyCastle-FIPS bits are added to the Keycloak distribution as they are not shipped by default (passage 2).

## R098

**Title.** Deploy Required FIPS Provider Libraries

**Description.** The Keycloak server deployment must include the required FIPS-validated provider libraries (e.g., BCFIPS) to support approved mode operation.

**Rationale.** The user story acceptance criteria explicitly state that 'The required provider libraries are deployed with the server'. Passage 2 mentions that the 'BCFIPS provider' imposes limitations, implying its presence is necessary for FIPS mode.

**Acceptance criteria.**
- The BCFIPS provider library is present in the server's classpath or provider directory.
- The server can load the BCFIPS provider without errors.

**Implementation notes.** Ensure the BCFIPS JAR files are included in the Keycloak distribution or added to the provider directory. Verify the version is compatible with the Keycloak version.

## R099

**Title.** Deployment of BCFIPS Provider Libraries

**Description.** The BouncyCastle FIPS (BCFIPS) dependencies must be present in the CLI library folder for CLI tools to use them.

**Rationale.** The documentation states that for Client Registration CLI or Admin CLI to use BouncyCastle FIPS dependencies, the jars must be copied to the CLI library folder (passage 6).

**Acceptance criteria.**
- bc-fips-*.jar is present in $KEYCLOAK_HOME/bin/client/lib/
- bctls-fips-*.jar is present in $KEYCLOAK_HOME/bin/client/lib/
- bcutil-fips-*.jar is present in $KEYCLOAK_HOME/bin/client/lib/

**Implementation notes.** Copy the jars from the providers directory to the bin/client/lib/ directory (passage 6).

## R100

**Title.** Enable FIPS 140-2 Strict Approved Mode

**Description.** Keycloak must be configured to run in strict FIPS mode using BouncyCastle FIPS in approved mode.

**Rationale.** The documentation states that using --features=fips and --fips-mode=strict results in BouncyCastle FIPS using approved mode, which imposes stricter security requirements on cryptography and security algorithms (passage 5).

**Acceptance criteria.**
- The startup log contains 'KC' provider with the note about 'Approved' 'Mode'
- The log entry matches the format: FIPS1402Provider created: KC(BCFIPS version 2.0102 Approved Mode, FIPS-JVM: enabled) (passage 5)

**Implementation notes.** Use the command line arguments --features=fips --fips-mode=strict (passage 5).

## R101

**Title.** Support Legacy Short Passwords in FIPS Approved Mode

**Description.** Users whose existing passwords are shorter than the 14-character minimum required by BCFIPS approved mode with PBKDF2 must still be able to authenticate. This can be achieved by setting the `max-padding-length` property of the `pbkdf2-sha512` provider to 14.

**Rationale.** Passage 1 states that BCFIPS approved mode requires passwords to be at least 112 bits (effectively 14 characters) with PBKDF2. It explicitly provides the `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14` option to allow verification of shorter previously stored passwords without breaking FIPS compliance.

**Acceptance criteria.**
- A user with a password shorter than 14 characters, hashed with `pbkdf2-sha512`, can successfully log in.
- The server configuration includes the `max-padding-length=14` setting for the `pbkdf2-sha512` provider.

**Implementation notes.** Set the server startup option `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14`. If using `pbkdf2-sha256` for legacy users, also set `--spi-password-hashing--pbkdf2-sha256--max-padding-length=14` as noted in Passage 3.

## R102

**Title.** Enable FIPS 140-2 Strict Mode

**Description.** The Keycloak server must be started with the FIPS feature enabled and the FIPS mode set to strict to ensure BouncyCastle FIPS operates in approved mode.

**Rationale.** The documentation states that the `fips-mode` option is automatically set to `non-strict` when the `fips` feature is enabled, and that `--fips-mode=strict` is required to use BouncyCastle FIPS in "approved mode" (passage 5).

**Acceptance criteria.**
- The server startup command includes `--features=fips` and `--fips-mode=strict`.
- The startup log contains the message `FIPS1402Provider created: KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)`.

**Implementation notes.** Use the command `bin/kc.sh start --features=fips --fips-mode=strict`.

## R103

**Title.** Use BCFKS Keystore Type for Approved Mode

**Description.** The server keystore and truststore must use the BCFKS keystore type, which is the default in strict FIPS mode. If a different type is used, it must be explicitly configured and validated for FIPS compliance.

**Rationale.** The documentation states that in strict mode, the default keystore type (as well as default truststore type) is BCFKS, and using a different type requires the `--https-key-store-type` option (passage 5).

**Acceptance criteria.**
- The keystore file used for HTTPS is of type BCFKS.
- The truststore file used for HTTPS is of type BCFKS.
- If non-default types are used, the `--https-key-store-type` and `--https-trust-store-type` arguments are explicitly set to FIPS-compliant types.

**Implementation notes.** Ensure the keystore is generated as BCFKS. If using PKCS12, note that it does not manage secret keys in FIPS mode (passage 3).

## R104

**Title.** Deploy FIPS-Validated BouncyCastle Library

**Description.** The FIPS-validated version of the BouncyCastle library (BCFIPS) must be downloaded and added to the Keycloak distribution. The default BouncyCastle library shipped with Keycloak is not FIPS compliant and must be replaced or supplemented with the FIPS-validated bits.

**Rationale.** The documentation states that the default BouncyCastle library is not FIPS compliant, and to run in FIPS compliant mode, one must download BouncyCastle-FIPS bits and add them to the Keycloak distribution (passage 2). When Keycloak executes in FIPS mode, it uses the BCFIPS bits (passage 2).

**Acceptance criteria.**
- The Keycloak distribution includes the FIPS-validated BouncyCastle library files.
- The server configuration or classpath prioritizes the FIPS-validated BouncyCastle provider over the default one.

**Implementation notes.** Keycloak does not ship the FIPS validated BouncyCastle library officially; it must be manually added to the distribution (passage 2).

## R105

**Title.** Approved Keystore Types for Strict Mode

**Description.** When using strict mode, Keycloak must not use jks or pkcs12 keystores. A different keystore, such as bcfks, must be used.

**Rationale.** The documentation states that jks and pkcs12 keystores are not supported in Keycloak when using strict mode and it is required to use another keystore like bcfks (passage 1).

**Acceptance criteria.**
- Keycloak fails to start or throws an error if jks or pkcs12 is used in strict mode
- Keycloak successfully starts using bcfks in strict mode

**Implementation notes.** (none)

## R106

**Title.** Deployment of BCFIPS Provider Libraries

**Description.** The required BouncyCastle FIPS dependencies must be present in the server and CLI environments.

**Rationale.** The documentation states that for the CLI to use BCFIPS, BCFIPS jars must be present in the CLI library folder (passage 6).

**Acceptance criteria.**
- BCFIPS jars are present in the appropriate library folders
- The CLI tool automatically uses BCFIPS dependencies when it detects the corresponding jars (passage 6)

**Implementation notes.** Copy jars to the CLI library folder (passage 6).

## R107

**Title.** Deployment of BCFIPS Provider Libraries

**Description.** The BouncyCastle FIPS (BCFIPS) and related provider libraries must be present in the Keycloak environment to support FIPS mode.

**Rationale.** The documentation states that for the CLI to use BCFIPS, BCFIPS jars must be present in the library folder (passage 6).

**Acceptance criteria.**
- BCFIPS provider libraries are deployed and accessible by the Keycloak server

**Implementation notes.** (none)

## R108

**Title.** Use Permitted Keystore Types in Approved Mode

**Description.** The server keystore and truststore must use a keystore type permitted in FIPS approved (strict) mode. Specifically, 'jks' and 'pkcs12' keystores are not supported in strict mode. The default keystore type in strict mode is 'bcfks'. If a different type is used, it must be explicitly specified via configuration options.

**Rationale.** The documentation states that in strict mode, 'jks' and 'pkcs12' keystores are not supported in Keycloak (passage 7). It also states that the default keystore type in strict mode is BCFKS (passage 6).

**Acceptance criteria.**
- The server keystore type is not 'jks' or 'pkcs12'.
- If the keystore type is not the default 'bcfks', the '--https-key-store-type' option is explicitly set to a supported type.
- The truststore type, if used, is also compatible with strict mode.

**Implementation notes.** In strict mode, the default keystore type is BCFKS. If using a different type, use '--https-key-store-type' (passage 6). PKCS12 keystores do not manage secret keys in FIPS mode (passage 4).

## R109

**Title.** Password Hashing Compatibility for Existing Users

**Description.** To allow users with existing passwords shorter than 14 characters to authenticate in FIPS mode, the server must use appropriate padding for PBKDF2 algorithms.

**Rationale.** The documentation states that BCFIPS approved mode requires passwords to be at least 112 bits (effectively 14 characters) with PBKDF2 algorithm, and setting max-padding-length for pbkdf2-sha512 or pbkdf2-sha256 allows shorter passwords to work (passage 1, passage 3).

**Acceptance criteria.**
- Users with passwords shorter than 14 characters can successfully authenticate when max-padding-length is configured
- The max-padding-length property is applied to pbkdf2-sha512 and pbkdf2-sha256 providers

**Implementation notes.** Use --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 or --spi-password-hashing--pbkdf2-sha256--max-padding-length=14

## R110

**Title.** Enable BCFIPS Strict Approved Mode

**Description.** Keycloak must be configured to run in BCFIPS strict mode to ensure the use of approved cryptography and security algorithms.

**Rationale.** The documentation states that using --features=fips --fips-mode=strict results in BouncyCastle FIPS using approved mode, which imposes stricter security requirements on cryptography and security algorithms (passage 5).

**Acceptance criteria.**
- The startup log contains 'KC' provider with the note about 'Approved' 'Mode'
- The startup log shows 'FIPS1402Provider created: KC(BCFIPS version 2.0102 Approved Mode, FIPS-JVM: enabled)'

**Implementation notes.** Use the command line arguments --features=fips --fips-mode=strict.

## R111

**Title.** Enable FIPS Strict Mode for Approved Cryptography

**Description.** The Keycloak server must be configured to run with the FIPS feature enabled and the fips-mode option set to strict. This ensures that the BouncyCastle FIPS provider operates in 'approved mode', restricting the system to only FIPS 140-2 validated cryptographic algorithms for all operations including TLS, password hashing, and token signing.

**Rationale.** The documentation states that the `fips-mode` option is automatically set to `non-strict` when the `fips` feature is enabled, which runs BCFIPS in 'non-approved mode'. To meet the compliance requirement for approved mode, the server must be started with `--features=fips --fips-mode=strict` (passage 5).

**Acceptance criteria.**
- The server startup command includes `--features=fips` and `--fips-mode=strict`.
- The server startup log contains the message `FIPS1402Provider created: KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)`.

**Implementation notes.** Ensure the underlying operating system (e.g., RHEL) is in FIPS mode before starting Keycloak, as Keycloak relies on the system's FIPS-enabled OpenJDK and security providers (passage 1).

## R112

**Title.** Validate Cryptographic Key Sizes for Approved Mode

**Description.** All cryptographic keys used for realm, client, and identity-provider operations must meet the minimum size requirements for FIPS 140-2 approved mode. This includes RSA keys for signing and symmetric keys for encryption.

**Rationale.** The user story requires that realm, client, and identity-provider keys meet approved-mode minimum sizes. While the documentation does not specify exact bit lengths, FIPS 140-2 approved mode enforces stricter security requirements on cryptography and security algorithms (passage 5).

**Acceptance criteria.**
- RSA keys used for JWT signing are at least 2048 bits (or higher as per FIPS 140-2 Level 2/3 requirements).
- Symmetric keys used for encryption are at least 128 bits (AES-128) or higher.
- No weak or deprecated algorithms (e.g., MD5, SHA-1, DES) are used for key generation or signing.

**Implementation notes.** Audit existing realm and client keys. Regenerate any keys that do not meet FIPS 140-2 minimums. Use `keytool` with FIPS-compliant algorithms (e.g., SHA512withRSA) for new keys (passage 3).

## R113

**Title.** Verify FIPS Mode on Host System

**Description.** The underlying operating system must be in FIPS mode to ensure the OpenJDK uses FIPS-enabled security providers.

**Rationale.** The documentation states that to run in FIPS 140-2, Keycloak should run on a FIPS 140-2 enabled system, which ensures the underlying OpenJDK is in FIPS mode (passage 1).

**Acceptance criteria.**
- The command `fips-mode-setup --check` returns success on the host system
- The Java security configuration reflects FIPS-enabled providers

**Implementation notes.** Verify the host OS is RHEL or Fedora with FIPS enabled during installation. Check the `java.security` file to confirm FIPS providers are listed.

## R114

**Title.** Maintain User Authentication Compatibility

**Description.** Users with existing passwords that do not meet the new FIPS-approved minimum length or complexity must still be able to authenticate, potentially through a migration or exception process.

**Rationale.** The user story requires that users whose existing passwords are shorter than the approved-mode minimum can still authenticate. This is a business requirement to ensure continuity of service during the transition to FIPS mode.

**Acceptance criteria.**
- Users with pre-existing passwords that do not meet the new FIPS-compliant password policy can still log in.
- A mechanism exists to prompt or force password updates for non-compliant passwords without blocking access.

**Implementation notes.** Configure the password policy to allow existing users to log in but require a password change on next login if the password does not meet the new FIPS-compliant standards.

## R115

**Title.** Verify FIPS Mode on Host System

**Description.** The host system running Keycloak must be in FIPS mode to guarantee that the underlying OpenJDK uses FIPS-enabled security providers.

**Rationale.** The documentation states that to run in FIPS 140-2, Keycloak should run on a FIPS 140-2 enabled system, and when the system is in FIPS mode, it makes sure that the underlying OpenJDK is in FIPS mode as well (passage 1).

**Acceptance criteria.**
- The command `fips-mode-setup --check` returns a status indicating FIPS mode is enabled on the host.
- The Keycloak startup log confirms the use of FIPS-enabled security providers.

**Implementation notes.** Enable FIPS mode on the host OS (e.g., RHEL) before deploying Keycloak.

## R116

**Title.** Enable FIPS 140-2 Strict Mode

**Description.** The Keycloak server must be started with the `fips` feature enabled and the `fips-mode` option set to `strict` to ensure BouncyCastle FIPS operates in approved mode.

**Rationale.** The documentation states that `--fips-mode=strict` is required to run BouncyCastle FIPS in 'approved mode', which imposes stricter security requirements on cryptography and security algorithms (passage 5).

**Acceptance criteria.**
- Server startup command includes `--features=fips` and `--fips-mode=strict`
- Startup logs contain the string 'Approved Mode' associated with the KC provider

**Implementation notes.** Use the command `bin/kc.sh start --features=fips --fips-mode=strict`. Verify the log output for `FIPS1402Provider created: KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)`.

## R117

**Title.** Ensure System-Level FIPS Compliance for Cryptographic Operations

**Description.** The Keycloak server must run on a system where FIPS 140-2 mode is enabled at the operating system level. This ensures that the underlying OpenJDK uses only FIPS-enabled security providers. Running on a non-FIPS enabled platform does not guarantee FIPS compliance.

**Rationale.** The documentation states that to run in FIPS 140-2, Keycloak should run on a FIPS 140-2 enabled system (usually RHEL or Fedora). When the system is in FIPS mode, it ensures the underlying OpenJDK is in FIPS mode as well (passage 1). It also states that on non-FIPS enabled platforms, FIPS compliance cannot be strictly guaranteed (passage 8).

**Acceptance criteria.**
- The host system reports FIPS mode as enabled (e.g., via `fips-mode-setup --check`).
- The Keycloak server log confirms that FIPS-JVM is enabled.

**Implementation notes.** Verify the host OS configuration before deploying Keycloak. If using containers, ensure the base image and host kernel support FIPS mode (passage 7).

## R118

**Title.** Enable FIPS 140-2 Approved Mode

**Description.** The Keycloak server must be started with the FIPS feature enabled and the FIPS mode set to strict to ensure BouncyCastle FIPS operates in approved mode. The startup log must confirm the provider is in 'Approved Mode'.

**Rationale.** The documentation states that using `--features=fips` `--fips-mode=strict` results in BouncyCastle FIPS using 'approved mode' with stricter security requirements, and the startup log should contain a note about 'Approved Mode' (passage 5).

**Acceptance criteria.**
- Server startup command includes `--features=fips` and `--fips-mode=strict`.
- Startup log contains the string 'Approved Mode' associated with the KC provider.
- No non-FIPS approved cryptographic algorithms are used for TLS, hashing, or signing.

**Implementation notes.** Use the command `bin/kc.sh start --features=fips --fips-mode=strict`. Verify the log output for `FIPS1402Provider created: KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)`.

## R119

**Title.** Use BCFKS Keystore Type in Strict Mode

**Description.** When running in FIPS strict mode, the server keystore and truststore must use the BCFKS keystore type, as it is the default and permitted type for approved mode.

**Rationale.** The documentation states that in strict mode, the default keystore type (as well as default truststore type) is BCFKS, and if a different type is used, the option `--https-key-store-type` must be specified (passage 5).

**Acceptance criteria.**
- The server configuration uses the BCFKS keystore type for the HTTPS keystore.
- The server configuration uses the BCFKS keystore type for the HTTPS truststore, or explicitly specifies the type if different.

**Implementation notes.** Ensure the keystore files are generated as BCFKS or explicitly set `--https-key-store-type=bcfks` if using a non-default type.

## R120

**Title.** Enforce Minimum Key Sizes for Realm, Client, and IDP Keys

**Description.** All RSA keys used by the Keycloak realm, clients, and identity providers must be at least 2048 bits in length. Keys smaller than 2048 bits are not supported in FIPS approved mode.

**Rationale.** Passage 3 states that 'RSA keys of 1024 bits do not work (2048 is the minimum)' and that this applies to realm keys, client keys, and IDP keys. Passage 4 reinforces this by stating to 'Make sure that all the Keycloak functionality relying on keys... use RSA keys of at least 2048 bits'.

**Acceptance criteria.**
- All realm keys are RSA with a size of 2048 bits or greater.
- All client keys and IDP keys are RSA with a size of 2048 bits or greater.
- The server rejects or fails to start if a key smaller than 2048 bits is detected.

**Implementation notes.** Audit existing keys in the Admin Console. Regenerate any keys that are smaller than 2048 bits. Ensure new key generation defaults to 2048 bits or higher.

## R121

**Title.** FIPS Compliant Cryptography for TLS and Tokens

**Description.** Keycloak must use only FIPS approved cryptography algorithms for all functionality including TLS, password hashing, and token signing.

**Rationale.** The documentation states that in FIPS 140-2 compliant mode, Keycloak will use only FIPS approved cryptography algorithms for its functionality (passage 1).

**Acceptance criteria.**
- All cryptographic operations use algorithms approved by FIPS 140-2

**Implementation notes.** (none)

## R122

**Title.** Ensure Cryptographic Key Sizes Meet FIPS Minimums

**Description.** All cryptographic keys used for TLS, password hashing, and token signing (realm, client, and identity-provider keys) must meet the minimum size requirements defined by FIPS 140-2 approved mode.

**Rationale.** The user story requires that realm, client, and identity-provider keys meet the approved-mode minimum sizes. While the documentation does not specify the exact minimums, it states that strict mode results in stricter security requirements on cryptography and security algorithms (passage 5).

**Acceptance criteria.**
- TLS server certificate keys are at least 2048 bits (RSA) or equivalent.
- Realm signing keys are at least 2048 bits (RSA) or equivalent.
- Client and Identity Provider keys meet the minimum size requirements for FIPS 140-2.

**Implementation notes.** Audit existing keys and rotate any that do not meet FIPS 140-2 minimum size requirements.

## R123

**Title.** Deploy FIPS-Validated Provider Libraries

**Description.** The Keycloak server deployment must include the BouncyCastle FIPS provider libraries (bc-fips, bctls-fips, bcutil-fips) to replace standard BouncyCastle dependencies.

**Rationale.** The documentation states that to run in FIPS mode, Keycloak uses only FIPS approved cryptography algorithms, and the CLI/server must use BouncyCastle FIPS dependencies instead of plain BouncyCastle (passage 6, passage 1).

**Acceptance criteria.**
- The `providers` directory contains `bc-fips-*.jar`, `bctls-fips-*.jar`, and `bcutil-fips-*.jar`
- The server startup log confirms the use of FIPS-enabled security providers

**Implementation notes.** Ensure the FIPS jars are present in the Keycloak providers directory. For containers, these are typically included in the base image or must be added during the build stage.
