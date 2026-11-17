# Manual reading: KC-S2-004 (146 requirements, mixed, the option is hidden)

**Story.** Serve HTTPS with our certificate and require client certificates from internal services. As a security engineer, I want Keycloak to serve HTTPS with our PEM certificate, to require client certificates from the internal services that call it, and to trust our internal certificate authority, so that only certificate-bearing clients can reach the token endpoints and outgoing calls to internal systems validate correctly.

**Criteria.**
1. The server certificate and key are loaded from our PEM files
2. Requests without a valid client certificate are rejected on the main HTTP listener
3. Our internal CA is trusted for both incoming client certificates and outgoing connections
4. Deprecated TLS protocol versions stay disabled
5. Keystore and truststore passwords are not placed on the command line in plaintext
6. Rotated certificates are picked up without a restart

## R001

**Title.** Disable deprecated TLS protocols

**Description.** Keycloak must be configured to not enable deprecated TLS protocols. If specific protocols are needed, only secure versions like TLSv1.3 should be enabled.

**Rationale.** The documentation states that by default, Keycloak does not enable deprecated TLS protocols (passage 14). The user story requires that deprecated TLS protocol versions stay disabled.

**Acceptance criteria.**
- TLSv1.0 and TLSv1.1 connections are rejected.
- TLSv1.2 and TLSv1.3 connections are accepted (if supported).

**Implementation notes.** Ensure `--https-protocols` is not set to include deprecated protocols, or explicitly set it to `TLSv1.3` if only that is desired.

## R002

**Title.** Disable deprecated TLS protocol versions

**Description.** Deprecated TLS protocol versions (such as TLS 1.0 and TLS 1.1) must be disabled on the Keycloak server. Only modern, secure TLS versions (TLS 1.2 or higher) should be permitted.

**Rationale.** The user story explicitly states that deprecated TLS protocol versions must stay disabled. This is a standard security requirement to prevent downgrade attacks.

**Acceptance criteria.**
- TLS 1.0 and TLS 1.1 handshakes are rejected.
- TLS 1.2 and TLS 1.3 handshakes are accepted.

**Implementation notes.** Configure the TLS protocol versions allowed on the HTTPS listener to exclude deprecated versions.

## R003

**Title.** TLS Protocol Security

**Description.** Keycloak must not use deprecated TLS protocols.

**Rationale.** The documentation states that by default, Keycloak does not enable deprecated TLS protocols (passage 14).

**Acceptance criteria.**
- Connection attempts using deprecated TLS protocols are rejected.

**Implementation notes.** (none)

## R004

**Title.** Disable deprecated TLS protocols

**Description.** Keycloak must not use deprecated TLS protocols.

**Rationale.** The documentation states that by default Keycloak does not enable deprecated TLS protocols (passage 6).

**Acceptance criteria.**
- Deprecated TLS protocols are not accepted by the server.

**Implementation notes.** (none)

## R005

**Title.** Reload rotated certificates without restart

**Description.** The Keycloak server must automatically reload rotated certificates, keys, and keystores without requiring a server restart.

**Rationale.** The user story requires that rotated certificates are picked up without a restart. Passage 1 states that by default Keycloak reloads certificates, keys, and keystores specified in https-* options every hour, and this can be configured via https-certificates-reload-period.

**Acceptance criteria.**
- Replacing the certificate files on disk results in the new certificate being served within the configured reload period.
- The server does not require a restart to apply the new certificate.

**Implementation notes.** Ensure the https-certificates-reload-period is set to an appropriate value (default is 1 hour, must be > 30 seconds).

## R006

**Title.** Disable deprecated TLS protocol versions

**Description.** The Keycloak server must be configured to disable deprecated TLS protocol versions (e.g., TLS 1.0, TLS 1.1) and only allow secure versions (e.g., TLS 1.2, TLS 1.3).

**Rationale.** The user story explicitly states that deprecated TLS protocol versions must stay disabled to ensure secure communication.

**Acceptance criteria.**
- Handshakes using TLS 1.0 or TLS 1.1 are rejected.
- Handshakes using TLS 1.2 or TLS 1.3 are accepted.

**Implementation notes.** Configure the allowed TLS protocols in the server security settings.

## R007

**Title.** Protect keystore and truststore passwords from command line exposure

**Description.** Passwords for keystores and truststores must not be passed as plaintext arguments on the command line. They should be provided via environment variables, secure configuration files, or other secure mechanisms.

**Rationale.** The user story requires that keystore and truststore passwords are not placed on the command line in plaintext. Command line arguments are often visible in process lists and logs, posing a security risk.

**Acceptance criteria.**
- Keystore and truststore passwords are not visible in the process command line.
- Passwords are retrieved from a secure source (e.g., environment variable or file with restricted permissions).

**Implementation notes.** Use environment variables or a secure configuration file with restricted permissions for keystore/truststore passwords.

## R008

**Title.** Secure TLS Configuration

**Description.** The system must use secure TLS protocols and reject deprecated versions.

**Rationale.** General security requirement to prevent downgrade attacks and ensure communication integrity.

**Acceptance criteria.**
- Deprecated TLS protocol versions are disabled.
- Only modern, secure TLS versions are accepted.

**Implementation notes.** (none)

## R009

**Title.** Automatic Certificate and Key Reloading

**Description.** Keycloak must reload certificates, keys, and keystores specified in https-* options without a server restart.

**Rationale.** The documentation states that by default Keycloak reloads the certificates, keys, and keystores specified in https-* options every hour, and this can be overridden via the https-certificates-reload-period option (passage 1).

**Acceptance criteria.**
- Certificates and keys are updated in the system without restarting the Keycloak server.
- The reload interval can be configured using the https-certificates-reload-period option.

**Implementation notes.** The https-certificates-reload-period must be greater than 30 seconds.

## R010

**Title.** Serve HTTPS using PEM certificate and key files

**Description.** Keycloak must be configured to load the server certificate and private key from PEM files to serve HTTPS traffic. The configuration must use the `--https-certificate-file` and `--https-certificate-key-file` options.

**Rationale.** The documentation states that Keycloak can be configured to load certificate infrastructure using files in PEM format by running `bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem` (passage 2). This ensures the server uses the organization's specific certificate infrastructure.

**Acceptance criteria.**
- Keycloak starts successfully with `--https-certificate-file` and `--https-certificate-key-file` pointing to valid PEM files.
- HTTPS endpoints respond with the certificate defined in the PEM file.
- The private key in the PEM file matches the certificate.

**Implementation notes.** Ensure the PEM files contain the full certificate chain if required by clients. The key file must be unencrypted or the password must be provided via a secure mechanism.

## R011

**Title.** Outgoing HTTPS Truststore Configuration

**Description.** Keycloak must use a truststore for outgoing HTTPS communications to verify the host of the server it is talking to.

**Rationale.** The documentation states that the truststore is used for outgoing HTTPS communications to the Keycloak server and is required unless disableTrustManager is true (passage 3, passage 4).

**Acceptance criteria.**
- Outgoing HTTPS requests to internal systems use a configured truststore.
- The truststore contains the necessary trusted host certificates or certificate authorities.

**Implementation notes.** The truststore path can be prefixed with 'classpath:' to obtain it from the deployment's classpath.

## R012

**Title.** Secure Credential Management

**Description.** Keystore and truststore passwords must not be provided in plaintext via the command line or configuration files.

**Rationale.** The documentation advises to avoid setting a password in plaintext by using the CLI or adding it to conf/keycloak.conf, and suggests using practices such as a vault or mounted secret (passage 13).

**Acceptance criteria.**
- No passwords for keystores or truststores are visible in process lists or plaintext config files.

**Implementation notes.** Use a vault or mounted secret to provide passwords.

## R013

**Title.** Disable deprecated TLS protocol versions

**Description.** Keycloak must not enable deprecated TLS protocol versions. Only modern, secure TLS versions (such as TLSv1.2 and TLSv1.3) should be enabled. If specific protocols need to be restricted, use the `--https-protocols` option to explicitly list only the allowed versions.

**Rationale.** The documentation states that by default, Keycloak does not enable deprecated TLS protocols (passage 6). The user story requires that deprecated TLS protocol versions stay disabled.

**Acceptance criteria.**
- TLS handshake attempts using deprecated protocols (e.g., TLSv1.0, TLSv1.1) are rejected.
- TLS handshake attempts using TLSv1.2 or TLSv1.3 are accepted.

**Implementation notes.** Verify that `--https-protocols` is not set to include deprecated versions, or explicitly set it to `TLSv1.2,TLSv1.3` if needed.

## R014

**Title.** Automatic certificate and key reloading

**Description.** Keycloak must reload certificates, keys, and keystores without requiring a server restart.

**Rationale.** The documentation states that by default Keycloak will reload the certificates, keys, and keystores specified in https-* options every hour (passage 8).

**Acceptance criteria.**
- Updated certificate files are recognized by the server without a restart.

**Implementation notes.** The reload interval can be overridden via the https-certificates-reload-period option (passage 8).

## R015

**Title.** Secure Outgoing HTTPS Communications via Truststore

**Description.** The system must use a truststore for outgoing HTTPS communications to verify the host of the server being contacted.

**Rationale.** The documentation states that the truststore is used for outgoing HTTPS communications to the Keycloak server to verify the host of the server they are talking to (passage 3, passage 4).

**Acceptance criteria.**
- Outgoing HTTPS requests to internal systems validate the server certificate against the provided truststore.
- The truststore contains the necessary trusted host certificates or certificate authorities.

**Implementation notes.** The truststore is required unless disableTrustManager is set to true.

## R016

**Title.** Load server certificate and key from PEM files

**Description.** The Keycloak server must be configured to load the server certificate and private key from PEM files for the main HTTPS listener.

**Rationale.** The user story requires serving HTTPS with a specific PEM certificate. The system context identifies 'signing_keys' and 'credentials' as critical data classification categories.

**Acceptance criteria.**
- The server starts successfully with the specified PEM certificate and key files.
- The HTTPS endpoint presents the correct certificate chain to clients.

**Implementation notes.** Configure the https-cert and https-key options to point to the PEM files.

## R017

**Title.** HTTPS Configuration with PEM Certificates

**Description.** Keycloak must serve HTTPS using a certificate and private key provided in PEM format.

**Rationale.** The documentation states that Keycloak can be configured to use a pair of matching certificate and private key files in PEM format using the --https-certificate-file and --https-certificate-key-file options (passage 10).

**Acceptance criteria.**
- Keycloak successfully starts and serves traffic over HTTPS using the provided PEM files.

**Implementation notes.** Use bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem

## R018

**Title.** Secure Handling of Keystore and Truststore Passwords

**Description.** Passwords for keystores and truststores must not be provided in plaintext on the command line.

**Rationale.** The user story requires that keystore and truststore passwords are not placed on the command line in plaintext.

**Acceptance criteria.**
- No keystore or truststore passwords are visible in the process list or command history.
- Passwords are provided via secure configuration mechanisms.

**Implementation notes.** (none)

## R019

**Title.** Trust internal CA for incoming client certificates

**Description.** The internal Certificate Authority (CA) certificate must be added to the truststore used for validating incoming client certificates. This can be done by placing the CA certificate in the `conf/truststores` directory or by specifying a dedicated truststore file using `--https-trust-store-file`.

**Rationale.** The documentation states that to validate client certificates, a trust store with all the certificates the server should be trusting must be set (passage 1). It also states that additional certificates for internal CAs can be included in the `conf/truststores` directory (passage 7) or a dedicated truststore can be configured (passage 3).

**Acceptance criteria.**
- The internal CA certificate is present in the configured truststore.
- Client certificates signed by the internal CA are accepted.
- Client certificates signed by untrusted CAs are rejected.

**Implementation notes.** Place the internal CA certificate in `conf/truststores` or use `--https-trust-store-file` with a truststore containing the internal CA.

## R020

**Title.** Configure Server Certificate via PEM Files

**Description.** The Keycloak server must be configured to load the server certificate and private key from PEM format files using the `--https-certificate-file` and `--https-certificate-key-file` options. When both PEM files and a Java Keystore are configured, the PEM files must take precedence.

**Rationale.** The documentation states that Keycloak can be configured to load certificate infrastructure using files in PEM format, and when both alternatives are configured, the PEM files take precedence over the Java Keystores (passage 1). It also specifies the command to use PEM files: `bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem` (passage 2).

**Acceptance criteria.**
- Keycloak starts successfully with `--https-certificate-file` and `--https-certificate-key-file` pointing to valid PEM files.
- If both PEM files and a keystore are configured, the PEM files are used for the server certificate.
- The server presents the correct certificate from the PEM file during the TLS handshake.

**Implementation notes.** Use `bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem`. Ensure the PEM files contain the full certificate chain and the corresponding private key.

## R021

**Title.** Mandatory Client Certificate Authentication (mTLS)

**Description.** Keycloak must require client certificates for requests made to its endpoints.

**Rationale.** The documentation states that setting the --https-client-auth option to 'required' sets up Keycloak to always ask for certificates and fail if no certificate is provided in a request (passage 20).

**Acceptance criteria.**
- Requests without a valid client certificate are rejected.
- Requests with a valid client certificate are accepted.

**Implementation notes.** Set --https-client-auth=required (passage 20).

## R022

**Title.** Automated Certificate and Key Rotation

**Description.** Keycloak must automatically reload certificates, keys, and keystores without requiring a server restart.

**Rationale.** The user story requires that rotated certificates are picked up without a restart. The documentation states that by default Keycloak will reload the certificates, keys, and keystores specified in https-* options every hour (passage 8).

**Acceptance criteria.**
- Updating the PEM files or keystore files results in the new credentials being used by Keycloak without a restart.

**Implementation notes.** The reload interval can be overridden via the https-certificates-reload-period option (passage 8).

## R023

**Title.** Require client certificates on main HTTP listener

**Description.** Keycloak must be configured to require client certificates for all requests to the main HTTP listener by setting `--https-client-auth=required`. Requests without a valid client certificate must be rejected.

**Rationale.** The documentation states that using the value `required` for `--https-client-auth` sets up Keycloak to always ask for certificates and fail if no certificate is provided in a request (passage 2).

**Acceptance criteria.**
- Keycloak is started with `--https-client-auth=required`.
- HTTP requests to the main listener without a client certificate are rejected with a TLS error.
- HTTP requests with a valid client certificate are accepted.

**Implementation notes.** Use `bin/kc.sh start --https-client-auth=required`.

## R024

**Title.** Disable Deprecated TLS Protocols

**Description.** Keycloak must not enable deprecated TLS protocol versions. Only modern, secure TLS versions (such as TLSv1.2 and TLSv1.3) should be permitted.

**Rationale.** The documentation states that by default, Keycloak does not enable deprecated TLS protocols (passage 6). This ensures that weak protocols like TLSv1.0 or TLSv1.1 are not available for negotiation.

**Acceptance criteria.**
- Keycloak is started without `--https-protocols` specifying deprecated versions, or explicitly with only secure versions.
- Connection attempts using TLSv1.0 or TLSv1.1 are rejected.
- Connection attempts using TLSv1.2 or TLSv1.3 are accepted.

**Implementation notes.** Rely on the default behavior or explicitly set `--https-protocols=TLSv1.2,TLSv1.3` to ensure only secure protocols are used.

## R025

**Title.** Keep deprecated TLS protocols disabled

**Description.** Keycloak must not enable deprecated TLS protocol versions. The default configuration should be maintained, which does not enable deprecated protocols. If specific protocols are needed, they must be explicitly configured, but deprecated ones should remain disabled.

**Rationale.** The documentation states that by default, Keycloak does not enable deprecated TLS protocols (passage 14).

**Acceptance criteria.**
- Keycloak does not accept connections using deprecated TLS protocols (e.g., TLSv1.0, TLSv1.1).
- The `--https-protocols` option is not used to enable deprecated protocols.

**Implementation notes.** Do not use `--https-protocols` to enable deprecated protocols. Rely on the default behavior.

## R026

**Title.** Secure Keystore and Truststore Password Management

**Description.** Passwords for the keystore and truststore must not be provided in plaintext via the command line or configuration files.

**Rationale.** The user story requires that passwords are not placed on the command line in plaintext. The documentation advises to avoid setting a password in plaintext by using the CLI or adding it to conf/keycloak.conf and instead use practices such as using a vault or mounted secret (passage 5).

**Acceptance criteria.**
- No keystore or truststore passwords are visible in the process list or configuration files in plaintext.

**Implementation notes.** Use a vault or mounted secret (passage 5).

## R027

**Title.** Trust internal CA for incoming client certificates

**Description.** Keycloak must be configured to trust the internal Certificate Authority (CA) for validating incoming client certificates. This is achieved by configuring a dedicated truststore containing the internal CA certificate using the `--https-trust-store-file` option.

**Rationale.** The documentation states that if a dedicated truststore for mTLS is needed, the location can be configured by running `bin/kc.sh start --https-trust-store-file=/path/to/file --https-trust-store-password=<value>` (passage 21). By default, Keycloak uses the System Truststore, so a dedicated one is required to trust the internal CA specifically for mTLS.

**Acceptance criteria.**
- The truststore file contains the internal CA certificate.
- Client certificates signed by the internal CA are accepted.
- Client certificates signed by other CAs are rejected.

**Implementation notes.** Ensure the truststore file format (e.g., .jks, .p12) matches the extension or specify `--https-trust-store-type` if necessary.

## R028

**Title.** Enable Automatic Certificate Reloading

**Description.** Keycloak must automatically reload certificates, keys, and keystores when they are rotated, without requiring a server restart.

**Rationale.** The documentation states that by default, Keycloak will reload the certificates, keys, and keystores specified in `https-*` options every hour (passage 8). This allows for frequent rotation without downtime.

**Acceptance criteria.**
- The `https-certificates-reload-period` option is not set to `-1` (disabled).
- Replacing the PEM certificate/key files or truststore contents results in Keycloak using the new credentials within the reload period.

**Implementation notes.** Ensure the default reload behavior is active or configure `https-certificates-reload-period` to an appropriate interval (e.g., 1h).

## R029

**Title.** Secure keystore and truststore passwords

**Description.** Passwords for keystores and truststores must not be placed on the command line in plaintext. Instead, secure practices such as using a vault or mounted secrets must be used to provide these passwords.

**Rationale.** The documentation states that one should avoid setting a password in plaintext by using the CLI or adding it to `conf/keycloak.conf` file, and instead use good practices such as using a vault / mounted secret (passage 13).

**Acceptance criteria.**
- No keystore or truststore passwords are visible in the command line arguments of the Keycloak process.
- No keystore or truststore passwords are stored in plaintext in `conf/keycloak.conf`.
- Passwords are provided via a vault or mounted secret mechanism.

**Implementation notes.** Use Keycloak's vault feature or environment variables/mounted secrets to provide `https-key-store-password` and `https-trust-store-password`.

## R030

**Title.** Require client certificates for incoming requests

**Description.** Keycloak must be configured to require client certificates for all incoming requests on the main HTTP listener. The `--https-client-auth` option must be set to `required`.

**Rationale.** The documentation states that to enable mTLS certificate handling when Keycloak is the server, one should use `bin/kc.sh start --https-client-auth=<none|request|required>`. Using the value `required` sets up Keycloak to always ask for certificates and fail if no certificate is provided (passage 20). This ensures only certificate-bearing clients can reach the endpoints.

**Acceptance criteria.**
- Requests without a client certificate are rejected with an appropriate TLS error.
- Requests with a valid client certificate signed by the trusted CA are accepted.
- Requests with an invalid or untrusted client certificate are rejected.

**Implementation notes.** Note that mTLS configuration is shared by all Realms. Ensure this is acceptable for the deployment topology.

## R031

**Title.** Load server certificate and key from PEM files

**Description.** The Keycloak server must be configured to load the server certificate and private key from PEM format files using the `--https-certificate-file` and `--https-certificate-key-file` options. When both PEM files and Java Keystores are configured, the PEM files must take precedence.

**Rationale.** The documentation states that Keycloak can be configured to load certificate infrastructure using files in PEM format, and when both alternatives are configured, PEM files take precedence over Java Keystores (passage 9). It also specifies the exact command options to use PEM files (passage 10).

**Acceptance criteria.**
- Keycloak starts successfully with `--https-certificate-file` and `--https-certificate-key-file` pointing to valid PEM files.
- The server presents the correct certificate from the specified PEM file during TLS handshake.
- If a keystore is also configured, the PEM certificate is used instead of the keystore certificate.

**Implementation notes.** Use `bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem`.

## R032

**Title.** Internal CA Trust Configuration

**Description.** Keycloak must use a dedicated truststore to validate incoming client certificates and for outgoing HTTPS communications.

**Rationale.** The user story requires trusting an internal CA for incoming and outgoing connections. The documentation states that a dedicated truststore for mTLS can be configured using --https-trust-store-file and --https-trust-store-password (passage 21). For outgoing HTTPS communications, a truststore is required to verify the host of the server (passage 10).

**Acceptance criteria.**
- Keycloak accepts client certificates signed by the internal CA.
- Outgoing HTTPS connections to internal systems using the HttpClient use the configured truststore.

**Implementation notes.** Use --https-trust-store-file and --https-trust-store-password for incoming mTLS (passage 21). For outgoing, configure the HttpClient truststore (passage 10).

## R033

**Title.** Secure keystore and truststore passwords

**Description.** Passwords for keystores and truststores must not be placed on the command line in plaintext. They should be managed using a vault or mounted secrets.

**Rationale.** The documentation states to avoid setting a password in plaintext by using the CLI or adding it to `conf/keycloak.conf` file, and instead use good practices such as using a vault / mounted secret (passage 13). The user story requires that passwords are not placed on the command line in plaintext.

**Acceptance criteria.**
- No plaintext passwords for `--https-key-store-password` or `--https-trust-store-password` appear in the startup command or configuration files.
- Passwords are retrieved from a secure vault or environment variable.

**Implementation notes.** Use Keycloak's vault feature or environment variables to inject secrets.

## R034

**Title.** Trust Internal CA for Incoming Client Certificates

**Description.** Keycloak must trust the organization's internal Certificate Authority (CA) for validating incoming client certificates. A dedicated truststore containing the internal CA certificate must be configured.

**Rationale.** The documentation states that a dedicated truststore for mTLS can be configured using the `--https-trust-store-file` and `--https-trust-store-password` options (passage 21). This allows Keycloak to validate client certificates against the internal CA rather than just the system truststore.

**Acceptance criteria.**
- A truststore file containing the internal CA certificate is provided.
- Keycloak is started with `--https-trust-store-file` pointing to this truststore.
- Client certificates signed by the internal CA are accepted for mTLS validation.

**Implementation notes.** Use `bin/kc.sh start --https-trust-store-file=/path/to/internal-ca-truststore.jks --https-trust-store-password=<value>`.

## R035

**Title.** Trust Internal CA for Outgoing Connections

**Description.** Keycloak must trust the organization's internal CA for outgoing HTTPS connections to internal systems. The HTTP client configuration must be updated to use a truststore containing the internal CA.

**Rationale.** The documentation states that for outgoing HTTP requests, such as to brokered identity providers, the HttpClient must be configured with the right certificates in the keystore and truststore (passage 22). Specifically, the `truststore` attribute in the IDP HttpClient configuration defines the trusted host certificates for outgoing HTTPS communications (passage 10).

**Acceptance criteria.**
- The Keycloak HTTP client configuration includes a truststore containing the internal CA.
- Outgoing HTTPS requests to internal systems validate successfully against the internal CA.

**Implementation notes.** Configure the `truststore` attribute in the relevant HttpClient configuration (e.g., in `keycloak-saml.xml` or via SPI configuration) to point to a truststore containing the internal CA.

## R036

**Title.** Trust internal CA for outgoing and incoming connections

**Description.** Keycloak must use a truststore to verify the host of servers it communicates with and trust the internal CA.

**Rationale.** The documentation states that the truststore is used for outgoing HTTPS communications and contains one or more trusted host certificates or certificate authorities (passage 10, 11, 15).

**Acceptance criteria.**
- Outgoing HTTPS requests to internal systems are validated against the configured truststore.
- The internal CA is successfully used to validate certificates.

**Implementation notes.** Configure the truststore path via the HttpClient sub element (passage 10).

## R037

**Title.** Automated Certificate and Key Reloading

**Description.** Keycloak must automatically reload certificates, keys, and keystores without requiring a server restart.

**Rationale.** The documentation states that by default Keycloak will reload the certificates, keys, and keystores specified in https-* options every hour (passage 8).

**Acceptance criteria.**
- Updated certificate files are recognized by the server within the configured reload period without a restart.

**Implementation notes.** The reload interval can be overridden via the https-certificates-reload-period option (passage 8).

## R038

**Title.** Internal CA Trust Configuration

**Description.** Keycloak must be configured with a truststore containing the internal Certificate Authority (CA) to validate client certificates and outgoing connections.

**Rationale.** The documentation states that to validate client certificates and enable mTLS, a truststore with the certificates the server should be trusting must be set (passage 1). It also states that certificates of clients or servers must be put in a truststore to prevent man-in-the-middle attacks (passage 6).

**Acceptance criteria.**
- Keycloak validates client certificates signed by the internal CA.
- Keycloak can use a dedicated truststore via --https-trust-store-file (passage 3).

**Implementation notes.** Use --https-trust-store-file and --https-trust-store-password for a dedicated truststore, or --truststore-paths for additional files/directories (passage 3, passage 7).

## R039

**Title.** Require client certificates on the main HTTP listener

**Description.** The main HTTP listener must be configured to require mutual TLS (mTLS), rejecting any request that does not present a valid client certificate signed by a trusted CA.

**Rationale.** The user story explicitly states that requests without a valid client certificate must be rejected on the main HTTP listener to ensure only certificate-bearing clients can reach token endpoints.

**Acceptance criteria.**
- Requests to the token endpoint without a client certificate are rejected with a TLS handshake failure or 400/403 error.
- Requests with a valid client certificate signed by the internal CA are accepted.

**Implementation notes.** Configure the underlying web server or Keycloak's HTTPS listener to enforce client certificate authentication (e.g., `ssl-client-auth=required` in Quarkus/Undertow configuration).

## R040

**Title.** Trust internal CA for incoming and outgoing connections

**Description.** The internal Certificate Authority (CA) must be added to the truststore used for verifying incoming client certificates and for verifying outgoing HTTPS connections to internal systems.

**Rationale.** The user story requires trusting the internal CA for both directions of communication. Passage 3 and 4 describe the use of truststores for verifying host certificates in outgoing HTTPS communications.

**Acceptance criteria.**
- The internal CA certificate is present in the truststore used for client certificate verification.
- The internal CA certificate is present in the truststore used for outgoing HTTPS connections.
- Outgoing connections to internal systems signed by the internal CA are validated successfully.

**Implementation notes.** Configure the https-truststore option to include the internal CA. Ensure the same or equivalent truststore is used for outgoing connections if applicable.

## R041

**Title.** Require client certificates on main HTTP listener

**Description.** The main HTTP listener must be configured to require mutual TLS (mTLS), rejecting any request that does not present a valid client certificate.

**Rationale.** The user story specifies that only certificate-bearing clients can reach the token endpoints. This ensures strong client authentication for internal services.

**Acceptance criteria.**
- Requests without a client certificate are rejected with a TLS handshake failure or 400 error.
- Requests with a valid client certificate are accepted.

**Implementation notes.** Enable client certificate authentication on the main listener configuration.

## R042

**Title.** Trust internal CA for outgoing connections

**Description.** The internal CA certificate must be trusted for outgoing HTTP connections from Keycloak to internal systems. This is achieved by including the internal CA in the system truststore, which is used for all TLS connections.

**Rationale.** The documentation states that when Keycloak communicates with external services, it has to validate the remote certificate to prevent man-in-the-middle attacks, and that certificates of these servers must be put in a truststore (passage 6). It also states that the truststore configured via `--truststore-paths` or `conf/truststores` is used as the system default truststore for internal usage within Keycloak (passage 7).

**Acceptance criteria.**
- The internal CA certificate is present in the system truststore.
- Outgoing TLS connections to internal systems signed by the internal CA are validated successfully.
- Outgoing TLS connections to systems signed by untrusted CAs fail.

**Implementation notes.** Ensure the internal CA certificate is in the system truststore (e.g., `conf/truststores` or via `--truststore-paths`).

## R043

**Title.** TLS Protocol Security

**Description.** Deprecated TLS protocols must remain disabled.

**Rationale.** The user story requires deprecated TLS versions to stay disabled. The documentation states that by default Keycloak does not enable deprecated TLS protocols (passage 6).

**Acceptance criteria.**
- Connection attempts using deprecated TLS protocols are rejected.

**Implementation notes.** (none)

## R044

**Title.** Keep deprecated TLS protocols disabled

**Description.** Keycloak must not enable deprecated TLS protocol versions. The default configuration, which does not enable deprecated protocols, must be maintained. If specific protocols are needed, only non-deprecated versions like TLSv1.3 should be explicitly enabled.

**Rationale.** The documentation states that by default, Keycloak does not enable deprecated TLS protocols (passage 14).

**Acceptance criteria.**
- Keycloak is started without `--https-protocols` or with `--https-protocols` specifying only non-deprecated versions (e.g., TLSv1.3).
- TLS handshake attempts using deprecated protocols (e.g., TLSv1.0, TLSv1.1) are rejected.
- TLS handshake attempts using TLSv1.2 or TLSv1.3 are accepted.

**Implementation notes.** Do not use `--https-protocols` to enable deprecated versions. If needed, use `--https-protocols=TLSv1.3`.

## R045

**Title.** Secure Keystore and Truststore Passwords

**Description.** Passwords for keystores and truststores must not be specified in plaintext on the command line or in configuration files. Instead, a vault or mounted secret mechanism must be used to provide these credentials securely.

**Rationale.** The documentation advises to 'Avoid setting a password in plaintext by using the CLI or adding it to conf/keycloak.conf file. Instead use good practices such as using a vault / mounted secret' (passage 5). The user story acceptance criteria state 'Keystore and truststore passwords are not placed on the command line in plaintext'.

**Acceptance criteria.**
- No keystore or truststore passwords are visible in the process command line.
- No keystore or truststore passwords are stored in plaintext in `keycloak.conf`.
- A vault or secret management solution is used to provide the passwords at runtime.

**Implementation notes.** Use Keycloak's vault feature or environment variables/mounted secrets to inject keystore and truststore passwords. Do not use `--https-key-store-password=<value>` with a literal value in the startup script.

## R046

**Title.** Secure keystore and truststore credentials

**Description.** Keystore and truststore passwords must not be provided in plaintext via CLI or configuration files.

**Rationale.** The documentation advises to avoid setting a password in plaintext by using the CLI or adding it to conf/keycloak.conf and instead use practices such as using a vault or mounted secret (passage 5).

**Acceptance criteria.**
- Passwords for keystores and truststores are not visible in process lists or plaintext config files.

**Implementation notes.** Use a vault or mounted secret to provide passwords.

## R047

**Title.** Secure keystore and truststore passwords

**Description.** Passwords for keystores and truststores must not be placed on the command line in plaintext. Instead, secure practices such as using a vault or mounted secrets should be employed to provide these passwords.

**Rationale.** The documentation states that one should avoid setting a password in plaintext by using the CLI or adding it to `conf/keycloak.conf` file, and instead use good practices such as using a vault / mounted secret (passage 13).

**Acceptance criteria.**
- No keystore or truststore passwords are visible in the command line arguments.
- No keystore or truststore passwords are stored in plaintext in `conf/keycloak.conf`.
- Passwords are provided via a secure mechanism like a vault or mounted secret.

**Implementation notes.** Use a vault or mounted secret to provide keystore and truststore passwords.

## R048

**Title.** Require client certificates on main HTTP listener

**Description.** Keycloak must be configured to require client certificates for all requests to the main HTTP listener by setting `--https-client-auth=required`. Requests without a valid client certificate must be rejected.

**Rationale.** The documentation states that using the value `required` for `--https-client-auth` sets up Keycloak to always ask for certificates and fail if no certificate is provided in a request (passage 2).

**Acceptance criteria.**
- Keycloak is started with `--https-client-auth=required`.
- A request without a client certificate is rejected with a TLS error.
- A request with a valid client certificate is accepted.

**Implementation notes.** Use `bin/kc.sh start --https-client-auth=required`.

## R049

**Title.** Secure Keystore and Truststore Passwords

**Description.** Passwords for keystores and truststores must not be placed on the command line in plaintext. They must be secured using a vault or mounted secret.

**Rationale.** The documentation states that one should avoid setting a password in plaintext by using the CLI or adding it to `conf/keycloak.conf` file, and instead use good practices such as using a vault / mounted secret (passage 5). This prevents credential exposure in process lists or shell history.

**Acceptance criteria.**
- The `--https-key-store-password` and `--https-trust-store-password` options are not used with plaintext values on the command line.
- Passwords are retrieved from a configured vault or environment variable/mounted secret.

**Implementation notes.** Configure a vault (e.g., HashiCorp Vault, AWS Secrets Manager) and reference the secrets in the Keycloak configuration.

## R050

**Title.** Automated Certificate and Key Rotation

**Description.** Keycloak must automatically reload certificates, keys, and keystores without requiring a server restart.

**Rationale.** The documentation states that by default, Keycloak reloads the certificates, keys, and keystores specified in https-* options every hour (passage 16).

**Acceptance criteria.**
- Changes to the PEM certificate/key files or truststore files are reflected in the server without a restart.

**Implementation notes.** The reload interval can be adjusted using the https-certificates-reload-period option (passage 16).

## R051

**Title.** Trust Internal CA for Outgoing Connections

**Description.** Outgoing HTTPS connections from Keycloak to internal systems must validate the server certificates against the internal Certificate Authority (CA). The internal CA must be included in the trust store used for outgoing communications.

**Rationale.** The user story states that 'Our internal CA is trusted for ... outgoing connections' and 'outgoing calls to internal systems validate correctly'. Passage 10 and 15 describe the `truststore` configuration for outgoing HTTPS communications, stating it is used to verify the host of the server and contains trusted host certificates or CAs.

**Acceptance criteria.**
- Outgoing HTTPS requests to internal systems with certificates signed by the internal CA succeed.
- Outgoing HTTPS requests to systems with certificates signed by untrusted CAs fail.
- The truststore configuration includes the internal CA certificate.

**Implementation notes.** Configure the truststore for outgoing connections (e.g., via `--https-trust-store-file` or specific component configurations like SAML IDP HttpClient) to include the internal CA. Passage 10 notes that the truststore is required for outgoing HTTPS communications to verify the server host.

## R052

**Title.** Protect keystore and truststore passwords

**Description.** Keystore and truststore passwords must not be placed on the command line in plaintext. They should be provided via environment variables, secure configuration files, or other secure mechanisms.

**Rationale.** The user story requires that passwords are not exposed on the command line. The system context classifies 'credentials' as critical sensitivity. Passage 2 shows a CLI example using a password variable, implying the need for secure handling.

**Acceptance criteria.**
- The command line arguments do not contain plaintext passwords for keystores or truststores.
- The server starts successfully using the secure password mechanism.

**Implementation notes.** Use environment variables or a secure vault to inject passwords into the Keycloak configuration.

## R053

**Title.** Disable deprecated TLS protocol versions

**Description.** The Keycloak server must be configured to disable deprecated TLS protocol versions (such as TLS 1.0 and TLS 1.1) and only allow secure versions (TLS 1.2 or higher).

**Rationale.** The user story acceptance criteria explicitly state that deprecated TLS protocol versions must stay disabled to ensure secure communication.

**Acceptance criteria.**
- Connection attempts using TLS 1.0 or TLS 1.1 are rejected.
- Connection attempts using TLS 1.2 or TLS 1.3 are accepted.

**Implementation notes.** Configure the JVM or web server to restrict enabled TLS protocols to TLSv1.2 and TLSv1.3.

## R054

**Title.** Require client certificates on main HTTP listener

**Description.** The main HTTP listener must be configured to require valid client certificates for all incoming requests. Requests without a valid client certificate must be rejected.

**Rationale.** The user story specifies that only certificate-bearing clients can reach the token endpoints. This enforces mutual TLS (mTLS) for internal service communication.

**Acceptance criteria.**
- Requests without a client certificate are rejected with a TLS error.
- Requests with an invalid or untrusted client certificate are rejected.
- Requests with a valid client certificate signed by the internal CA are accepted.

**Implementation notes.** Enable client certificate authentication on the HTTPS listener and configure the truststore to contain the internal CA.

## R055

**Title.** Disable Deprecated TLS Protocols

**Description.** The system must disable deprecated TLS protocol versions.

**Rationale.** The user story requires that deprecated TLS protocol versions stay disabled.

**Acceptance criteria.**
- Only secure, modern TLS protocols are accepted by the server.
- Connection attempts using deprecated TLS versions are rejected.

**Implementation notes.** (none)

## R056

**Title.** Configure HTTPS with PEM Certificate and Key

**Description.** Keycloak must be configured to serve HTTPS using the organization's PEM certificate and private key files. The server must load these files to establish the TLS context for the main HTTP listener.

**Rationale.** The documentation states that Keycloak can be configured to load certificate infrastructure using files in PEM format by using the `--https-certificate-file` and `--https-certificate-key-file` options (passage 2). This ensures the server presents the correct identity to clients.

**Acceptance criteria.**
- Keycloak starts successfully with `--https-certificate-file` and `--https-certificate-key-file` pointing to valid PEM files.
- The server presents the organization's certificate to clients connecting via HTTPS.

**Implementation notes.** Use `bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem`.

## R057

**Title.** Mandatory Client Certificate Authentication (mTLS)

**Description.** Keycloak must require client certificates for all requests made to its endpoints.

**Rationale.** The user story requires that requests without a valid client certificate are rejected. The documentation states that setting --https-client-auth to 'required' sets up Keycloak to always ask for certificates and fail if no certificate is provided in a request (passage 20).

**Acceptance criteria.**
- Requests without a client certificate are rejected.
- Requests with a valid client certificate are accepted.

**Implementation notes.** Use bin/kc.sh start --https-client-auth=required (passage 20).

## R058

**Title.** Dedicated Truststore for mTLS and Outgoing Connections

**Description.** Keycloak must use a dedicated truststore to validate incoming client certificates and for outgoing HTTPS communications.

**Rationale.** The user story requires trusting an internal CA for incoming and outgoing calls. The documentation states that a dedicated truststore for mTLS can be configured using --https-trust-store-file and --https-trust-store-password (passage 21). For outgoing HTTPS communications, a truststore is required to verify the host (passage 10).

**Acceptance criteria.**
- Incoming client certificates are validated against the dedicated truststore.
- Outgoing HTTPS connections use the configured truststore for verification.

**Implementation notes.** Use --https-trust-store-file for incoming mTLS (passage 21) and configure the HttpClient truststore for outgoing connections (passage 10).

## R059

**Title.** Secure Credential Management for Keystores

**Description.** Keystore and truststore passwords must not be provided in plaintext via the command line or configuration files.

**Rationale.** The documentation advises to avoid setting a password in plaintext by using the CLI or adding it to conf/keycloak.conf and suggests using practices such as a vault or mounted secret (passage 13).

**Acceptance criteria.**
- No passwords for keystores or truststores are visible in the process list or configuration files in plaintext.

**Implementation notes.** Use a vault or mounted secret to provide passwords.

## R060

**Title.** HTTPS Configuration with PEM Certificates

**Description.** Keycloak must be configured to use HTTPS by providing a certificate and a private key in PEM format.

**Rationale.** The documentation states that Keycloak can be configured to use a pair of matching certificate and private key files in PEM format using the --https-certificate-file and --https-certificate-key-file options (passage 2).

**Acceptance criteria.**
- Keycloak successfully starts using PEM certificate and key files.
- Endpoints are served over HTTPS.

**Implementation notes.** Use bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem (passage 2).

## R061

**Title.** Secure Keystore and Truststore Password Management

**Description.** Passwords for the keystore and truststore must not be provided in plaintext via the command line.

**Rationale.** The user story requires that passwords are not placed on the command line in plaintext. The documentation advises to avoid setting a password in plaintext by using the CLI or adding it to conf/keycloak.conf and instead use practices such as using a vault or mounted secret (passage 5).

**Acceptance criteria.**
- Keystore and truststore passwords are not visible in process lists or command history.

**Implementation notes.** Use a vault or mounted secret (passage 5).

## R062

**Title.** HTTPS Configuration with PEM Certificates

**Description.** Keycloak must be configured to serve HTTPS using certificate and private key files in PEM format.

**Rationale.** The documentation states that Keycloak can be configured to use a pair of matching certificate and private key files in PEM format using the --https-certificate-file and --https-certificate-key-file options (passage 10).

**Acceptance criteria.**
- Keycloak successfully starts and serves traffic over HTTPS using the provided PEM files.

**Implementation notes.** Use bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem

## R063

**Title.** Trust Internal CA for Client Certificates

**Description.** The Keycloak server must be configured to trust the internal Certificate Authority (CA) for validating incoming client certificates. This ensures that only clients with certificates issued by the internal CA are accepted.

**Rationale.** The user story states that 'Our internal CA is trusted for both incoming client certificates and outgoing connections'. To validate client certificates, the server must have the internal CA in its trust store.

**Acceptance criteria.**
- The internal CA certificate is present in the Keycloak trust store.
- Client certificates signed by the internal CA are validated successfully.
- Client certificates signed by external CAs are rejected.

**Implementation notes.** Add the internal CA certificate to the Java trust store used by Keycloak for client certificate validation. This may involve configuring the `--https-trust-store-file` or similar option if supported for client auth, or ensuring the default trust store includes the internal CA.

## R064

**Title.** Secure TLS Protocol Configuration

**Description.** Keycloak must not use deprecated TLS protocols.

**Rationale.** The documentation states that by default, Keycloak does not enable deprecated TLS protocols (passage 14).

**Acceptance criteria.**
- Only modern TLS protocols are enabled.
- Deprecated protocols are rejected during the TLS handshake.

**Implementation notes.** (none)

## R065

**Title.** Automated Certificate and Key Reloading

**Description.** Keycloak must automatically reload certificates, keys, and truststores without requiring a server restart.

**Rationale.** The documentation states that by default, Keycloak reloads the certificates, keys, and keystores specified in https-* options every hour (passage 16).

**Acceptance criteria.**
- Changes to the PEM certificate or key files are reflected in the server without a restart.
- The reload interval is configured via https-certificates-reload-period.

**Implementation notes.** The reload interval must be greater than 30 seconds (passage 16).

## R066

**Title.** Load server certificate and key from PEM files

**Description.** The Keycloak server must be configured to load the server certificate and private key from PEM files using the `--https-certificate-file` and `--https-certificate-key-file` options. When both PEM files and Java Keystores are configured, PEM files take precedence.

**Rationale.** The documentation states that Keycloak can be configured to load certificate infrastructure using files in PEM format, and that PEM files take precedence over Java Keystores (passage 9). It also specifies the exact command options to use for PEM files (passage 10).

**Acceptance criteria.**
- Keycloak starts successfully with `--https-certificate-file` and `--https-certificate-key-file` pointing to valid PEM files.
- The server presents the correct certificate from the PEM file during TLS handshake.
- If a keystore is also configured, the PEM certificate is used.

**Implementation notes.** Use `bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem`.

## R067

**Title.** Securely manage keystore and truststore passwords

**Description.** Passwords for keystores and truststores must not be placed on the command line in plaintext. They should be managed using a vault or mounted secrets.

**Rationale.** The documentation states that one should avoid setting a password in plaintext by using the CLI or adding it to `conf/keycloak.conf` file, and instead use good practices such as using a vault / mounted secret (passage 5). This prevents credential exposure in process lists or configuration files.

**Acceptance criteria.**
- No plaintext passwords for `--https-key-store-password` or `--https-trust-store-password` appear in the startup command.
- Passwords are retrieved from a secure vault or environment variable injected by the container orchestrator.
- Configuration files do not contain plaintext passwords for these stores.

**Implementation notes.** Use Keycloak's vault integration or environment variables to inject the passwords securely.

## R068

**Title.** Enforce client certificate authentication

**Description.** The server must require client certificates for incoming connections to ensure only certificate-bearing clients can reach endpoints.

**Rationale.** The user story requires that requests without a valid client certificate are rejected on the main HTTP listener.

**Acceptance criteria.**
- Connections without a valid client certificate are rejected by the server.

**Implementation notes.** (none)

## R069

**Title.** Load server certificate and key from PEM files

**Description.** The Keycloak server must be configured to load the server certificate and private key from PEM format files using the `--https-certificate-file` and `--https-certificate-key-file` options.

**Rationale.** The documentation states that when using a pair of matching certificate and private key files in PEM format, Keycloak is configured by running the command with `--https-certificate-file` and `--https-certificate-key-file` (passage 10). The user story explicitly requires loading from PEM files.

**Acceptance criteria.**
- Keycloak starts successfully with `--https-certificate-file` and `--https-certificate-key-file` pointing to valid PEM files.
- The server presents the correct certificate during the TLS handshake.

**Implementation notes.** Use `bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem`.

## R070

**Title.** Protect keystore and truststore passwords from command line exposure

**Description.** Passwords for keystores and truststores must not be passed as plaintext arguments on the command line. They should be provided via environment variables, secure configuration files, or other secure mechanisms.

**Rationale.** The user story acceptance criteria explicitly state that keystore and truststore passwords must not be placed on the command line in plaintext to prevent exposure via process listings.

**Acceptance criteria.**
- The command line used to start Keycloak does not contain plaintext passwords for keystores or truststores.
- Keycloak starts successfully using the secure method for providing passwords.

**Implementation notes.** Use environment variables or a secure vault integration to provide keystore/truststore passwords instead of command-line arguments.

## R071

**Title.** Internal CA Trust Configuration

**Description.** Keycloak must be configured with a truststore containing the internal Certificate Authority (CA) to validate incoming client certificates and outgoing connections.

**Rationale.** The documentation states that to validate client certificates and enable mTLS, a truststore with the certificates the server should be trusting must be set (passage 1). It also states that certificates of clients or servers must be put in a truststore to prevent man-in-the-middle attacks (passage 6).

**Acceptance criteria.**
- Keycloak validates client certificates signed by the internal CA.
- Keycloak can successfully connect to internal services using the configured truststore.

**Implementation notes.** Use --https-trust-store-file and --https-trust-store-password for a dedicated truststore (passage 3) or --truststore-paths for additional files (passage 7).

## R072

**Title.** Disable Insecure TLS Settings in Production

**Description.** The system must not use disableTrustManager or allowAnyHostname settings in production environments.

**Rationale.** The documentation states that disableTrustManager and allowAnyHostname should only be used during development and never in production as they disable or partly disable verification of SSL certificates (passage 3, passage 4).

**Acceptance criteria.**
- disableTrustManager is set to false in production.
- allowAnyHostname is set to false in production.

**Implementation notes.** (none)

## R073

**Title.** Keep deprecated TLS protocols disabled

**Description.** Keycloak must not enable deprecated TLS protocol versions. Only modern, secure TLS protocols (such as TLSv1.2 and TLSv1.3) should be enabled.

**Rationale.** The documentation states that by default, Keycloak does not enable deprecated TLS protocols (passage 6). The user story requires that deprecated TLS protocol versions stay disabled.

**Acceptance criteria.**
- Keycloak does not accept connections using TLSv1.0 or TLSv1.1.
- Keycloak accepts connections using TLSv1.2 and TLSv1.3.
- The `--https-protocols` option, if used, does not include deprecated protocols.

**Implementation notes.** Ensure that the `--https-protocols` option is not set to include deprecated protocols, or is explicitly set to only secure protocols like `TLSv1.2,TLSv1.3`.

## R074

**Title.** HTTPS Configuration with PEM Certificates

**Description.** Keycloak must be configured to use a certificate and a private key provided in PEM format.

**Rationale.** The user story requires serving HTTPS with a specific PEM certificate. The documentation states that Keycloak can be configured to use a pair of matching certificate and private key files in PEM format using the --https-certificate-file and --https-certificate-key-file options (passage 2).

**Acceptance criteria.**
- Keycloak successfully starts using PEM certificate and key files.
- HTTPS is active on the server.

**Implementation notes.** Use bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem (passage 2).

## R075

**Title.** Outgoing HTTPS Truststore Configuration

**Description.** The system must allow the configuration of a truststore for outgoing HTTPS communications to verify the host of the server being contacted.

**Rationale.** The documentation states that the truststore is used for outgoing HTTPS communications to the Keycloak server to verify the host of the server they are talking to (passage 3, passage 4).

**Acceptance criteria.**
- A truststore file path can be provided for outgoing HTTPS requests.
- The system uses the truststore to verify the identity of external servers.

**Implementation notes.** (none)

## R076

**Title.** Trust internal CA for incoming and outgoing connections

**Description.** The internal Certificate Authority (CA) certificate must be added to the truststore used for verifying incoming client certificates and for verifying outgoing HTTPS connections to internal systems.

**Rationale.** The user story requires the internal CA to be trusted for both directions. Passage 3 and 4 describe the `truststore` configuration for verifying server certificates in outgoing communications, implying the same mechanism or a similar one is used for trust management.

**Acceptance criteria.**
- Client certificates signed by the internal CA are accepted for mTLS.
- Outgoing HTTPS connections to internal services using certificates signed by the internal CA are validated successfully.

**Implementation notes.** Import the internal CA certificate into the Java truststore (e.g., `cacerts` or a custom truststore) used by the Keycloak JVM.

## R077

**Title.** Mandatory Client Certificate Authentication (mTLS)

**Description.** Keycloak must be configured to require client certificates for all requests made to its endpoints.

**Rationale.** The documentation states that setting the --https-client-auth value to 'required' sets up Keycloak to always ask for certificates and fail if no certificate is provided in a request (passage 2).

**Acceptance criteria.**
- Requests made to Keycloak endpoints without a client certificate are rejected.
- Requests made to Keycloak endpoints with a valid client certificate are accepted.

**Implementation notes.** Use bin/kc.sh start --https-client-auth=required

## R078

**Title.** Load server certificate and key from PEM files

**Description.** The Keycloak server must be configured to load the server certificate and private key from PEM files specified via the `https-*` options to serve HTTPS traffic.

**Rationale.** The user story requires serving HTTPS with a specific PEM certificate. Passage 1 confirms that Keycloak uses `https-*` options to specify certificates and keys.

**Acceptance criteria.**
- Keycloak starts successfully with the specified PEM certificate and key files.
- The server presents the correct certificate to clients connecting via HTTPS.

**Implementation notes.** Use the `https-certificate` and `https-key` options pointing to the PEM files.

## R079

**Title.** Require client certificates on the main HTTP listener

**Description.** Keycloak must be configured to require mutual TLS (mTLS) on the main HTTP listener, rejecting any request that does not present a valid client certificate signed by a trusted authority.

**Rationale.** The user story requires that requests without a valid client certificate are rejected on the main HTTP listener. The documentation does not explicitly describe a specific Keycloak option for enabling client certificate authentication on the main listener, so this is a general requirement based on the story's acceptance criteria.

**Acceptance criteria.**
- A request to the Keycloak main listener without a client certificate is rejected with a TLS error.
- A request with a client certificate signed by an untrusted CA is rejected.
- A request with a valid client certificate signed by the trusted internal CA is accepted.

**Implementation notes.** Configure the underlying HTTP server (e.g., Quarkus/Undertow) to require client authentication for the main listener. This may involve setting `need-client-auth` to true in the TLS configuration for the specific listener.

## R080

**Title.** Disable Deprecated TLS Protocols

**Description.** Keycloak must not use deprecated TLS protocols.

**Rationale.** The documentation states that by default Keycloak does not enable deprecated TLS protocols (passage 6).

**Acceptance criteria.**
- Connection attempts using deprecated TLS protocols are rejected.

**Implementation notes.** (none)

## R081

**Title.** Enable Automatic Certificate Reloading

**Description.** Keycloak must be configured to automatically reload certificates, keys, and keystores when they are rotated, without requiring a server restart. The reload interval must be configured appropriately for the rotation frequency.

**Rationale.** The documentation states that 'By default Keycloak will reload the certificates, keys, and keystores specified in https-* options every hour' and that this 'allows that to happen without a server restart' (passage 8). The user story acceptance criteria require that 'Rotated certificates are picked up without a restart'.

**Acceptance criteria.**
- Replacing the PEM certificate and key files on disk results in Keycloak using the new certificate within the configured reload period.
- No server restart is required for the new certificate to take effect.
- The `https-certificates-reload-period` is set to a value greater than 30 seconds.

**Implementation notes.** Ensure the `https-certificates-reload-period` option is set to a suitable interval (e.g., 1 hour or less) to pick up rotated certificates. The value must be greater than 30 seconds.

## R082

**Title.** Configure Outgoing mTLS for Internal Systems

**Description.** When Keycloak makes outgoing HTTP requests to internal systems (e.g., brokered IdPs), it must be configured to present a client certificate and validate the server's certificate against the internal CA.

**Rationale.** The documentation states that when Keycloak acts as a client, the HttpClient must be configured to provide the right certificates in the keystore for the outgoing request and use a truststore for validation (passage 22, 10, 19). This ensures mutual trust for outgoing calls.

**Acceptance criteria.**
- The Keycloak HttpClient is configured with a `clientKeystore` containing the client certificate for internal systems.
- The Keycloak HttpClient is configured with a `truststore` containing the internal CA certificate for validating server responses.
- Outgoing requests to internal systems succeed only when both client and server certificates are valid.

**Implementation notes.** Configure the `HttpClient` properties in the relevant configuration (e.g., for SAML or OIDC brokers) with `clientKeystore`, `clientKeystorePassword`, `truststore`, and `truststorePassword`. Ensure `disableTrustManager` is `false`.

## R083

**Title.** Secure Keystore and Truststore Password Management

**Description.** Keystore and truststore passwords must not be provided in plaintext via CLI or configuration files.

**Rationale.** The documentation advises to avoid setting a password in plaintext by using the CLI or adding it to conf/keycloak.conf and instead use practices such as using a vault or mounted secret (passage 5).

**Acceptance criteria.**
- Passwords for keystores and truststores are not visible in process lists or configuration files in plaintext.

**Implementation notes.** Use a vault or mounted secret (passage 5).

## R084

**Title.** Automatic Certificate and Key Rotation

**Description.** Keycloak must automatically reload certificates, keys, and keystores without requiring a server restart.

**Rationale.** The documentation states that by default Keycloak will reload the certificates, keys, and keystores specified in https-* options every hour (passage 8).

**Acceptance criteria.**
- Updated certificate files are recognized by the server without a restart.

**Implementation notes.** The reload interval can be overridden via the https-certificates-reload-period option (passage 8).

## R085

**Title.** Enable automatic certificate reloading

**Description.** Keycloak must be configured to automatically reload certificates, keys, and keystores without a server restart when they are rotated.

**Rationale.** The documentation states that by default Keycloak will reload the certificates, keys, and keystores specified in `https-*` options every hour, allowing rotation without a server restart (passage 16). The user story requires that rotated certificates are picked up without a restart.

**Acceptance criteria.**
- Replacing the PEM certificate and key files results in the new certificate being used within the reload period without restarting Keycloak.

**Implementation notes.** Ensure `https-certificates-reload-period` is not set to `-1` (disabled). The default is 1 hour.

## R086

**Title.** Secure Credential Management

**Description.** Keystore and truststore passwords must not be provided in plaintext via CLI or configuration files.

**Rationale.** The documentation advises to avoid setting a password in plaintext by using the CLI or adding it to conf/keycloak.conf and instead use practices such as using a vault or mounted secret (passage 5).

**Acceptance criteria.**
- Passwords for keystores and truststores are retrieved from a secure vault or mounted secret.

**Implementation notes.** (none)

## R087

**Title.** Enable automatic certificate reloading without restart

**Description.** The Keycloak server must be configured to automatically reload certificates, keys, and keystores when they are rotated, without requiring a server restart.

**Rationale.** Passage 1 states that by default Keycloak reloads certificates, keys, and keystores specified in `https-*` options every hour, allowing rotation without a restart. The user story requires rotated certificates to be picked up without a restart.

**Acceptance criteria.**
- Replacing the PEM certificate and key files on disk results in the new certificate being served within the configured reload period.
- No server restart is required for the new certificate to take effect.

**Implementation notes.** Ensure the `https-certificates-reload-period` option is set to a value greater than 30 seconds (default is 1 hour) to enable automatic reloading.

## R088

**Title.** Disable deprecated TLS protocol versions

**Description.** Keycloak must be configured to disable deprecated TLS protocol versions. Only modern, secure TLS versions (e.g., TLSv1.2, TLSv1.3) should be enabled.

**Rationale.** The documentation states that by default, Keycloak does not enable deprecated TLS protocols. It advises upgrading clients if they only support deprecated protocols, but allows enabling them as a temporary work-around via `--https-protocols` (passage 6). To meet the security requirement, deprecated protocols must remain disabled.

**Acceptance criteria.**
- TLSv1.0 and TLSv1.1 connections are rejected.
- TLSv1.2 and TLSv1.3 connections are accepted.
- The `--https-protocols` option, if used, does not include deprecated versions.

**Implementation notes.** Verify the default behavior or explicitly set `--https-protocols=TLSv1.2,TLSv1.3` to ensure only secure versions are active.

## R089

**Title.** Mandatory Client Certificate Authentication (mTLS)

**Description.** Keycloak must require a valid client certificate for all requests made to its endpoints.

**Rationale.** The user story requires rejecting requests without a valid client certificate. The documentation states that setting --https-client-auth to 'required' sets up Keycloak to always ask for certificates and fail if no certificate is provided in a request (passage 20).

**Acceptance criteria.**
- Requests without a client certificate are rejected.
- Requests with an invalid client certificate are rejected.
- Requests with a valid client certificate are accepted.

**Implementation notes.** Use bin/kc.sh start --https-client-auth=required (passage 20).

## R090

**Title.** Configure truststore for internal CA

**Description.** The internal Certificate Authority (CA) certificate must be added to the truststore used by Keycloak to validate client certificates for mTLS and for outgoing connections.

**Rationale.** The documentation states that to properly validate client certificates and enable mTLS, a trust store with all the certificates the server should be trusting must be set (passage 1). It also states that when Keycloak acts as a client, the HttpClient must be set up to provide the right certificates in the keystore for outgoing requests (passage 4). The user story requires trusting the internal CA for both incoming and outgoing connections.

**Acceptance criteria.**
- Client certificates signed by the internal CA are accepted for mTLS.
- Outgoing TLS connections to internal systems signed by the internal CA are validated successfully.

**Implementation notes.** Configure the truststore using `--https-trust-store-file` and `--https-trust-store-password` for incoming mTLS (passage 3). For outgoing requests, configure the HttpClient truststore as per 'Configuring outgoing HTTP requests' (passage 4).

## R091

**Title.** Automated Certificate Reloading

**Description.** Keycloak must reload certificates, keys, and keystores without requiring a server restart.

**Rationale.** The documentation states that by default Keycloak will reload the certificates, keys, and keystores specified in https-* options every hour (passage 8).

**Acceptance criteria.**
- Updated certificate files are recognized by the server within the configured reload period without a restart.

**Implementation notes.** The reload interval can be overridden via the https-certificates-reload-period option (passage 8).

## R092

**Title.** HTTPS Configuration with PEM Certificates

**Description.** Keycloak must be configured to use a certificate and a private key provided in PEM format.

**Rationale.** The user story requires serving HTTPS with a specific PEM certificate. The documentation states that Keycloak can be configured to use a pair of matching certificate and private key files in PEM format using the --https-certificate-file and --https-certificate-key-file options (passage 2).

**Acceptance criteria.**
- Keycloak successfully starts using PEM certificate and key files.
- HTTPS is active on the server.

**Implementation notes.** Use bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem (passage 2).

## R093

**Title.** Trust internal CA for outgoing connections

**Description.** Keycloak must be configured to trust the internal Certificate Authority (CA) for validating server certificates on outgoing HTTPS connections to internal systems.

**Rationale.** The user story requires that the internal CA is trusted for outgoing connections. The documentation describes truststore configuration for SAML IDP HttpClient (passage 10, 15), but not specifically for general outgoing connections from the Keycloak server itself. This is a general requirement based on the story's acceptance criteria.

**Acceptance criteria.**
- Outgoing HTTPS connections from Keycloak to internal systems with certificates signed by the internal CA succeed.
- Outgoing HTTPS connections to systems with certificates signed by untrusted CAs fail.

**Implementation notes.** Configure the JVM or Keycloak's HTTP client truststore to include the internal CA certificate. This may involve setting `https-trust-store-file` for the server's own outgoing connections or configuring the JVM's default truststore.

## R094

**Title.** HTTPS Configuration with PEM Certificates

**Description.** Keycloak must be configured to use certificate and private key files in PEM format.

**Rationale.** The documentation states that Keycloak can be configured to use a pair of matching certificate and private key files in PEM format using the --https-certificate-file and --https-certificate-key-file options (passage 2).

**Acceptance criteria.**
- Keycloak successfully starts using PEM certificate and key files.
- Endpoints are served over HTTPS.

**Implementation notes.** Use bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem (passage 2).

## R095

**Title.** Automatic Certificate and Key Rotation

**Description.** Keycloak must automatically reload certificates, keys, and keystores without requiring a server restart.

**Rationale.** The user story requires that rotated certificates are picked up without a restart. The documentation states that by default Keycloak will reload the certificates, keys, and keystores specified in https-* options every hour (passage 8).

**Acceptance criteria.**
- Changes to the PEM files or keystore files are reflected in the server without a restart.

**Implementation notes.** The reload interval can be overridden via the https-certificates-reload-period option (passage 8).

## R096

**Title.** Automated Certificate and Key Rotation

**Description.** Keycloak must automatically reload certificates, keys, and keystores without requiring a server restart.

**Rationale.** The documentation states that by default, Keycloak reloads the certificates, keys, and keystores specified in https-* options every hour (passage 16).

**Acceptance criteria.**
- Changes to the PEM certificate or key files are reflected in the server without a restart.

**Implementation notes.** The reload interval can be adjusted via the https-certificates-reload-period option (passage 16).

## R097

**Title.** Trust internal CA for incoming and outgoing connections

**Description.** The Keycloak server must trust the internal Certificate Authority (CA) for validating incoming client certificates and for validating outgoing HTTPS connections to internal systems.

**Rationale.** The user story requires trusting the internal CA for both directions. Passage 3 and 4 describe the use of a truststore for verifying host certificates in outgoing HTTPS communications, which applies to the 'outgoing' part of the requirement. The 'incoming' part is a general requirement for mTLS.

**Acceptance criteria.**
- Client certificates signed by the internal CA are accepted on the main listener.
- Outgoing HTTPS connections to internal systems using certificates signed by the internal CA are validated successfully.

**Implementation notes.** Configure the truststore to include the internal CA certificate. Ensure the truststore is used for both server-side client validation and client-side server validation.

## R098

**Title.** Enforce Client Certificate Authentication on Main Listener

**Description.** The main HTTP listener must be configured to require client certificates (mutual TLS) for all incoming requests. Requests without a valid client certificate signed by a trusted CA must be rejected.

**Rationale.** The user story requires that 'Requests without a valid client certificate are rejected on the main HTTP listener' and 'only certificate-bearing clients can reach the token endpoints'. While the provided passages do not explicitly detail the CLI flag for enabling client certificate authentication (e.g., `--https-client-auth`), this is a standard TLS configuration requirement for mutual TLS in Keycloak to satisfy the story's security goal.

**Acceptance criteria.**
- A request to the Keycloak HTTPS endpoint without a client certificate is rejected with a TLS error.
- A request with a client certificate signed by an untrusted CA is rejected.
- A request with a valid client certificate signed by the internal CA is accepted.

**Implementation notes.** Configure the HTTPS listener to require client authentication. In Keycloak, this is typically done via the `--https-client-auth=required` option or equivalent configuration in `keycloak.conf`.

## R099

**Title.** Enable automatic certificate reloading without restart

**Description.** Keycloak must be configured to automatically reload certificates, keys, and keystores specified in `https-*` options without requiring a server restart. The default reload period is every hour, but this can be adjusted.

**Rationale.** The documentation states that by default Keycloak will reload the certificates, keys, and keystores specified in `https-*` options every hour, allowing rotation without a server restart (passage 8).

**Acceptance criteria.**
- Replacing the PEM certificate and key files on disk results in Keycloak using the new certificate within the configured reload period without a restart.
- The `https-certificates-reload-period` option is set to an appropriate value for the organization's rotation policy.

**Implementation notes.** Ensure that the `https-certificates-reload-period` option is set to a value that meets the organization's certificate rotation requirements. The value must be greater than 30 seconds.

## R100

**Title.** Automatic Certificate and Key Reloading

**Description.** The system must support reloading certificates, keys, and keystores specified in https-* options without a server restart.

**Rationale.** The documentation states that by default Keycloak will reload the certificates, keys, and keystores specified in https-* options every hour, and this can be overridden via the https-certificates-reload-period option (passage 1).

**Acceptance criteria.**
- Certificates and keys are reloaded automatically based on the configured interval.
- A server restart is not required for certificate rotation.

**Implementation notes.** The https-certificates-reload-period must be greater than 30 seconds.

## R101

**Title.** Internal CA Trust Configuration

**Description.** Keycloak must be configured with a truststore containing the internal Certificate Authority to validate client certificates and outgoing connections.

**Rationale.** The documentation states that to validate client certificates and enable mTLS, a truststore with certificates or the CA that signed them must be set (passage 1, passage 6). A dedicated truststore can be configured using --https-trust-store-file and --https-trust-store-password (passage 3).

**Acceptance criteria.**
- Keycloak validates client certificates signed by the internal CA.
- Keycloak uses the configured truststore for certificate validation.

**Implementation notes.** Ensure the truststore file is in a recognized format like .p12, .jks, or .pem (passage 3).

## R102

**Title.** Protection of Keystore and Truststore Passwords

**Description.** Keystore and truststore passwords must not be passed as plaintext on the command line.

**Rationale.** General security requirement to prevent credential exposure in process lists or command history.

**Acceptance criteria.**
- Passwords for keystores and truststores are not visible in plaintext in the command line arguments.

**Implementation notes.** (none)

## R103

**Title.** Enable Automatic Certificate Reloading

**Description.** Keycloak must be configured to automatically reload certificates, keys, and keystores when they are rotated, without requiring a server restart.

**Rationale.** The documentation states that by default, Keycloak will reload the certificates, keys, and keystores specified in `https-*` options every hour (passage 8). This allows for frequent rotation without downtime.

**Acceptance criteria.**
- The `https-certificates-reload-period` is set to a value greater than 30 seconds (or left at default).
- Replacing the PEM certificate and key files on disk results in Keycloak using the new certificate within the reload period.
- No server restart is required for the new certificate to take effect.

**Implementation notes.** Ensure the file paths for `--https-certificate-file` and `--https-certificate-key-file` point to locations where the files can be atomically replaced. The default reload period is 1 hour.

## R104

**Title.** Reload rotated certificates without server restart

**Description.** The Keycloak server must automatically reload certificates, keys, and keystores specified in https-* options when they are rotated, without requiring a server restart.

**Rationale.** The user story requires that rotated certificates are picked up without a restart. Passage 1 states that by default Keycloak will reload the certificates, keys, and keystores specified in https-* options every hour, and this can be configured via the https-certificates-reload-period option.

**Acceptance criteria.**
- After rotating the certificate files, the server uses the new certificate within the configured reload period.
- No server restart is required for the new certificate to take effect.

**Implementation notes.** Ensure the https-certificates-reload-period option is set to an appropriate value (default is 1 hour, must be greater than 30 seconds).

## R105

**Title.** Require client certificates for internal service access

**Description.** The main HTTP listener must be configured to require mutual TLS (mTLS), rejecting any request that does not present a valid client certificate signed by the trusted internal Certificate Authority.

**Rationale.** The user story requires that requests without a valid client certificate are rejected on the main HTTP listener to ensure only certificate-bearing clients can reach token endpoints. This is a standard security control for protecting sensitive endpoints.

**Acceptance criteria.**
- Requests to the token endpoint without a client certificate are rejected with a TLS error.
- Requests with a client certificate signed by an untrusted CA are rejected.
- Requests with a valid client certificate signed by the internal CA are accepted.

**Implementation notes.** Configure the underlying HTTP server (Quarkus/Undertow) to enforce client certificate authentication for the main listener. This typically involves setting `client-auth` to `required` in the TLS configuration.

## R106

**Title.** Trust internal CA for incoming client certificates

**Description.** Keycloak must be configured to trust the internal Certificate Authority (CA) for validating incoming client certificates presented during mutual TLS handshakes.

**Rationale.** The user story requires that the internal CA is trusted for incoming client certificates. The documentation does not explicitly describe a specific Keycloak option for configuring the truststore for incoming client certificates on the main listener, so this is a general requirement based on the story's acceptance criteria.

**Acceptance criteria.**
- Client certificates signed by the internal CA are accepted by the Keycloak server.
- Client certificates signed by external CAs are rejected.

**Implementation notes.** Configure the truststore for the main listener to include the internal CA certificate. This may involve setting `https-trust-store-file` or similar options if supported, or configuring the underlying server's truststore.

## R107

**Title.** Mandatory Client Certificate Authentication

**Description.** The main HTTP listener must reject requests that do not provide a valid client certificate.

**Rationale.** The user story requires that requests without a valid client certificate are rejected on the main HTTP listener.

**Acceptance criteria.**
- A connection attempt without a client certificate is terminated by the server.
- Only clients presenting certificates trusted by the internal CA are allowed to reach token endpoints.

**Implementation notes.** (none)

## R108

**Title.** Automatic Certificate and Key Reloading

**Description.** The system must support reloading certificates, keys, and keystores specified in https-* options without a server restart.

**Rationale.** The documentation states that Keycloak will reload the certificates, keys, and keystores specified in https-* options every hour by default, and this can be overridden via the https-certificates-reload-period option (passage 1).

**Acceptance criteria.**
- Certificates and keys are updated without restarting the Keycloak server.
- The https-certificates-reload-period option is used to control the reload interval.

**Implementation notes.** The https-certificates-reload-period must be greater than 30 seconds. Use -1 to disable.

## R109

**Title.** Mandatory Client Certificate Authentication (mTLS)

**Description.** Keycloak must require a valid client certificate for all requests made to its endpoints.

**Rationale.** The documentation states that setting the --https-client-auth option to 'required' sets up Keycloak to always ask for certificates and fail if no certificate is provided in a request (passage 2).

**Acceptance criteria.**
- Requests made to Keycloak endpoints without a client certificate are rejected.
- Requests made with a valid client certificate are accepted.

**Implementation notes.** Use bin/kc.sh start --https-client-auth=required

## R110

**Title.** Trust internal CA for incoming and outgoing connections

**Description.** Keycloak must be configured to trust the internal Certificate Authority for validating incoming client certificates. Additionally, outgoing HTTPS connections to internal systems must use a truststore that includes the internal CA to validate server certificates correctly.

**Rationale.** The user story requires the internal CA to be trusted for both incoming client certificates and outgoing connections. Passage 10 and 15 describe how truststores are used for outgoing HTTPS communications to verify the host of the server, stating that the truststore contains one or more trusted host certificates or certificate authorities.

**Acceptance criteria.**
- Incoming client certificates signed by the internal CA are accepted.
- Outgoing HTTPS requests to internal services signed by the internal CA are validated successfully.
- The truststore configuration includes the internal CA certificate.

**Implementation notes.** Configure the truststore for the main listener to include the internal CA for client cert validation. For outgoing connections (e.g., SAML IDP HttpClient), ensure the `truststore` option points to a file containing the internal CA.

## R111

**Title.** Load server certificate and key from PEM files

**Description.** Keycloak must be configured to load the server certificate and private key from PEM format files using the `--https-certificate-file` and `--https-certificate-key-file` options. When both PEM files and Java Keystores are configured, the PEM files must take precedence.

**Rationale.** The documentation states that Keycloak can be configured to load certificate infrastructure using files in PEM format, and when both alternatives are configured, the PEM files take precedence over the Java Keystores (passage 1). It also states that Keycloak creates a keystore out of these files in memory (passage 2).

**Acceptance criteria.**
- Keycloak starts successfully with `--https-certificate-file` and `--https-certificate-key-file` pointing to valid PEM files.
- The server presents the correct certificate from the specified PEM file during TLS handshake.
- If both PEM and Keystore options are provided, the PEM files are used.

**Implementation notes.** Use `bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem`.

## R112

**Title.** Disable Deprecated TLS Protocols

**Description.** Keycloak must not use deprecated TLS protocols.

**Rationale.** The user story requires that deprecated TLS protocol versions stay disabled. The documentation states that by default Keycloak does not enable deprecated TLS protocols (passage 6).

**Acceptance criteria.**
- Connection attempts using deprecated TLS protocols are rejected.

**Implementation notes.** (none)

## R113

**Title.** Secure keystore and truststore passwords

**Description.** Passwords for keystores and truststores must not be placed on the command line in plaintext or in the `conf/keycloak.conf` file in plaintext. Instead, a vault or mounted secret mechanism must be used to provide these credentials securely.

**Rationale.** The documentation states to avoid setting a password in plaintext by using the CLI or adding it to `conf/keycloak.conf` file, and instead use good practices such as using a vault / mounted secret (passage 5).

**Acceptance criteria.**
- No keystore or truststore passwords are visible in the process command line.
- No keystore or truststore passwords are stored in plaintext in `conf/keycloak.conf`.
- The application successfully retrieves passwords from the configured vault or secret store.

**Implementation notes.** Configure Keycloak to use a vault (e.g., HashiCorp Vault, Kubernetes Secrets) for sensitive configuration values like `https-key-store-password`.

## R114

**Title.** Enable automatic certificate reloading

**Description.** Keycloak must be configured to automatically reload certificates, keys, and keystores without a server restart. The default reload period of one hour should be maintained or adjusted as needed, but must not be disabled.

**Rationale.** The documentation states that by default Keycloak will reload the certificates, keys, and keystores specified in `https-*` options every hour, allowing rotation without a server restart (passage 16).

**Acceptance criteria.**
- Keycloak is started without `--https-certificates-reload-period=-1`.
- After replacing the PEM certificate and key files, Keycloak picks up the new certificate within the configured reload period without a restart.
- The reload period is greater than 30 seconds.

**Implementation notes.** Ensure `--https-certificates-reload-period` is not set to `-1`. The default is 1 hour.

## R115

**Title.** Require Client Certificates for Internal Services

**Description.** Keycloak must be configured to require mutual TLS (mTLS) for incoming requests on the main HTTP listener. Requests without a valid client certificate must be rejected.

**Rationale.** The documentation states that mTLS can be enabled using the `--https-client-auth` option. Setting the value to `required` configures Keycloak to always ask for certificates and fail if no certificate is provided (passage 20). This ensures only certificate-bearing clients can access the endpoints.

**Acceptance criteria.**
- Keycloak is started with `--https-client-auth=required`.
- Requests to the token endpoint without a client certificate are rejected with a TLS error.
- Requests with a valid client certificate signed by the trusted CA are accepted.

**Implementation notes.** Use `bin/kc.sh start --https-client-auth=required`.

## R116

**Title.** Trust internal CA for outgoing connections

**Description.** The internal CA certificate must be trusted for outgoing HTTP connections made by Keycloak to internal systems. This is achieved by including the internal CA in the system truststore, which is used for validating remote certificates on outgoing connections.

**Rationale.** The documentation states that when Keycloak communicates with external services, it has to validate the remote certificate to prevent man-in-the-middle attacks, and these certificates must be put in a truststore (passage 6). The system truststore is used as the default for internal usage within Keycloak, including outgoing connections (passage 7).

**Acceptance criteria.**
- The internal CA certificate is present in the system truststore.
- Outgoing HTTPS connections to internal systems with certificates signed by the internal CA succeed.
- Outgoing HTTPS connections to systems with untrusted certificates fail.

**Implementation notes.** Ensure the internal CA certificate is in `conf/truststores` or specified via `--truststore-paths`.

## R117

**Title.** Dedicated Truststore for mTLS and Outgoing Connections

**Description.** Keycloak must use a dedicated truststore to validate incoming client certificates and for outgoing HTTPS communications.

**Rationale.** The documentation states that a dedicated truststore for mTLS can be configured using --https-trust-store-file and --https-trust-store-password (passage 21). For outgoing HTTPS communications, a truststore is required unless disableTrustManager is true (passage 10).

**Acceptance criteria.**
- Incoming client certificates are validated against the specified truststore.
- Outgoing HTTPS requests use the configured truststore for verification.

**Implementation notes.** Use --https-trust-store-file and --https-trust-store-password for incoming (passage 21). Use HttpClient truststore configuration for outgoing (passage 10).

## R118

**Title.** Require client certificates for main HTTP listener

**Description.** Keycloak must be configured to require client certificates for all requests to the main HTTP listener by setting `--https-client-auth=required`.

**Rationale.** The documentation states that using the value `required` for `--https-client-auth` sets up Keycloak to always ask for certificates and fail if no certificate is provided in a request (passage 2). The user story requires rejecting requests without a valid client certificate.

**Acceptance criteria.**
- Requests to the main HTTP listener without a client certificate are rejected.
- Requests with a valid client certificate are accepted.

**Implementation notes.** Use `bin/kc.sh start --https-client-auth=required`.

## R119

**Title.** Trust internal CA for incoming client certificates

**Description.** The internal Certificate Authority (CA) certificate must be added to the truststore used for validating incoming client certificates. This can be done by placing the CA certificate in the `conf/truststores` directory or by specifying a dedicated truststore file using `--https-trust-store-file`.

**Rationale.** The documentation states that to properly validate client certificates for mTLS, a trust store with all the certificates the server should be trusting must be set (passage 1). It also states that the existing Java default truststore certs will always be trusted, and additional certificates for internal CAs can be included in the `conf/truststores` directory or via `--truststore-paths` (passage 7). For mTLS specifically, a dedicated truststore can be configured via `--https-trust-store-file` (passage 3).

**Acceptance criteria.**
- The internal CA certificate is present in the configured truststore.
- Client certificates signed by the internal CA are accepted by the main HTTP listener.
- Client certificates signed by untrusted CAs are rejected.

**Implementation notes.** Place the internal CA certificate in `conf/truststores` or use `--https-trust-store-file=/path/to/truststore` with the internal CA included.

## R120

**Title.** Secure TLS Protocol Configuration

**Description.** Keycloak must not use deprecated TLS protocols.

**Rationale.** The documentation states that by default Keycloak does not enable deprecated TLS protocols (passage 6).

**Acceptance criteria.**
- Only modern, non-deprecated TLS protocols are accepted by the server.

**Implementation notes.** (none)

## R121

**Title.** Disable Deprecated TLS Protocols

**Description.** Keycloak must be configured to disable deprecated TLS protocol versions. Only modern, secure TLS protocols (such as TLSv1.2 and TLSv1.3) should be enabled.

**Rationale.** The documentation states that 'By default, Keycloak does not enable deprecated TLS protocols' (passage 6). The user story acceptance criteria explicitly require that 'Deprecated TLS protocol versions stay disabled'.

**Acceptance criteria.**
- TLSv1.0 and TLSv1.1 connections are rejected.
- TLSv1.2 and TLSv1.3 connections are accepted.
- The `--https-protocols` configuration does not include deprecated protocols.

**Implementation notes.** Ensure the `--https-protocols` option is not set to include deprecated protocols like TLSv1.0 or TLSv1.1. If not specified, the default behavior (non-deprecated only) applies.

## R122

**Title.** Secure keystore and truststore passwords from plaintext CLI

**Description.** Keystore and truststore passwords must not be placed on the command line in plaintext. Instead, secure practices such as using a vault or mounted secrets must be used to provide these passwords.

**Rationale.** The documentation states that one should avoid setting a password in plaintext by using the CLI or adding it to `conf/keycloak.conf` file, and instead use good practices such as using a vault / mounted secret (passage 5).

**Acceptance criteria.**
- The `--https-key-store-password` option is not used with a plaintext value on the command line.
- The `--https-trust-store-password` option is not used with a plaintext value on the command line.
- Passwords are provided via a vault, environment variable, or mounted secret file.

**Implementation notes.** Use Keycloak's vault feature or environment variables to provide keystore and truststore passwords. For example, use `--https-key-store-password=${ENV_VAR_NAME}` or configure a vault.

## R123

**Title.** HTTPS Configuration with PEM Certificates

**Description.** Keycloak must be configured to use a certificate and a private key provided in PEM format.

**Rationale.** The documentation states that Keycloak can be configured to use a pair of matching certificate and private key files in PEM format using the --https-certificate-file and --https-certificate-key-file options (passage 2).

**Acceptance criteria.**
- Keycloak successfully starts using PEM certificate and key files.
- Endpoints are served over HTTPS.

**Implementation notes.** Use bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem (passage 2).

## R124

**Title.** Secure Handling of TLS Configuration Credentials

**Description.** Passwords for keystores and truststores must not be provided in plaintext on the command line.

**Rationale.** General security requirement to prevent credential exposure in process lists and command history.

**Acceptance criteria.**
- Keystore and truststore passwords are provided through secure mechanisms rather than plaintext command-line arguments.

**Implementation notes.** (none)

## R125

**Title.** Load server certificate and key from PEM files

**Description.** The Keycloak server must be configured to load the server certificate and private key from PEM files for the main HTTPS listener.

**Rationale.** The user story requires serving HTTPS with a specific PEM certificate. The system context identifies the server as a web application requiring secure communication.

**Acceptance criteria.**
- The server starts successfully with the specified PEM certificate and key files.
- The TLS handshake presents the correct certificate chain from the PEM files.

**Implementation notes.** Configure the https-cert and https-key options to point to the PEM files.

## R126

**Title.** Enable automatic certificate reloading

**Description.** Keycloak must be configured to automatically reload certificates, keys, and keystores without a server restart. The default reload period is every hour, but this can be adjusted if needed. The `https-certificates-reload-period` option should be used to control this behavior.

**Rationale.** The documentation states that by default Keycloak will reload the certificates, keys, and keystores specified in `https-*` options every hour, allowing rotation without a server restart (passage 16).

**Acceptance criteria.**
- Rotated certificates are picked up by Keycloak without a restart.
- The `https-certificates-reload-period` is set to an appropriate value (default is 1 hour).
- Certificate rotation is tested and verified to work without downtime.

**Implementation notes.** Ensure `https-certificates-reload-period` is set to a reasonable value (e.g., 1 hour) to allow for certificate rotation.

## R127

**Title.** Mandatory Client Certificate Authentication (mTLS)

**Description.** Keycloak must require a valid client certificate for all requests made to its endpoints.

**Rationale.** The documentation states that setting the --https-client-auth value to 'required' sets up Keycloak to always ask for certificates and fail if no certificate is provided in a request (passage 2).

**Acceptance criteria.**
- Requests without a client certificate are rejected.
- Requests with a valid client certificate are accepted.

**Implementation notes.** Use bin/kc.sh start --https-client-auth=required

## R128

**Title.** Secure TLS Protocol Configuration

**Description.** Keycloak must not use deprecated TLS protocols.

**Rationale.** The documentation states that by default, Keycloak does not enable deprecated TLS protocols (passage 14).

**Acceptance criteria.**
- Only modern, non-deprecated TLS protocols are accepted by the server.

**Implementation notes.** (none)

## R129

**Title.** Configure HTTPS with PEM Certificate and Key

**Description.** Keycloak must be configured to serve HTTPS using the organization's PEM certificate and private key files. The server must load these files to establish the TLS context for the main HTTP listener.

**Rationale.** The documentation states that Keycloak can be configured to use PEM files by running `bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem` (passage 2). This ensures the server uses the specific organizational identity required for the story.

**Acceptance criteria.**
- Keycloak starts successfully with `--https-certificate-file` and `--https-certificate-key-file` options pointing to valid PEM files.
- The server presents the correct certificate chain to clients connecting via HTTPS.
- No HTTP (non-TLS) endpoints are exposed for sensitive operations.

**Implementation notes.** Use the `--https-certificate-file` and `--https-certificate-key-file` options. Ensure the PEM files contain the full certificate chain and the corresponding private key.

## R130

**Title.** Mutual TLS and Truststore Configuration

**Description.** Keycloak must support client certificate authentication and trust an internal CA for outgoing connections.

**Rationale.** The documentation states that the truststore contains one or more trusted host certificates or certificate authorities and is required unless disableTrustManager is true (passage 10). For two-way SSL, a clientKeystore can be used (passage 11).

**Acceptance criteria.**
- Keycloak validates client certificates against the configured truststore.
- Outgoing HTTPS communications use the configured truststore to verify hosts.

**Implementation notes.** (none)

## R131

**Title.** Secure Keystore and Truststore Passwords

**Description.** Passwords for the keystore and truststore must not be specified in plaintext on the command line or in configuration files. They must be retrieved from a secure vault or mounted secret.

**Rationale.** The documentation advises avoiding setting passwords in plaintext by using the CLI or adding them to `conf/keycloak.conf`, and instead recommends using a vault or mounted secret (passage 5). This prevents credential exposure in process lists or logs.

**Acceptance criteria.**
- The `--https-key-store-password` and `--https-trust-store-password` options are not used with plaintext values in the startup command.
- The Keycloak configuration references a vault or environment variable for these passwords.
- No plaintext passwords are visible in the process command line or configuration files.

**Implementation notes.** Configure a Keycloak vault (e.g., file-based or environment-based) and reference the passwords using the vault syntax in the configuration.

## R132

**Title.** Serve HTTPS using PEM certificate and key files

**Description.** Keycloak must be configured to use a matching certificate and private key provided in PEM format.

**Rationale.** The documentation states that Keycloak can be configured to use a pair of matching certificate and private key files in PEM format using the --https-certificate-file and --https-certificate-key-file options (passage 2).

**Acceptance criteria.**
- Keycloak successfully starts using PEM files for HTTPS.
- The server serves traffic over HTTPS using the provided PEM certificate.

**Implementation notes.** Use bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem

## R133

**Title.** Client Certificate Authentication and Truststore Configuration

**Description.** Keycloak must require client certificates for incoming requests and use a truststore for outgoing connections to internal systems.

**Rationale.** The documentation states that a truststore contains one or more trusted host certificates or certificate authorities and is required for outgoing HTTPS communications unless disableTrustManager is true (passage 10). For two-way SSL, a clientKeystore can be used (passage 11).

**Acceptance criteria.**
- Incoming requests without a valid client certificate are rejected.
- Outgoing HTTPS communications successfully validate internal systems using the configured truststore.

**Implementation notes.** (none)

## R134

**Title.** Secure Keystore Credential Management

**Description.** Keystore passwords must not be provided in plaintext via the CLI or in the configuration file.

**Rationale.** The documentation advises to avoid setting a password in plaintext by using the CLI or adding it to conf/keycloak.conf and suggests using a vault or mounted secret (passage 5).

**Acceptance criteria.**
- No keystore passwords are visible in process lists or configuration files in plaintext.

**Implementation notes.** Use a vault or mounted secret (passage 5).

## R135

**Title.** Load server certificate and key from PEM files

**Description.** Keycloak must be configured to load the server certificate and private key from PEM format files using the `--https-certificate-file` and `--https-certificate-key-file` options. When both PEM files and a Java Keystore are configured, the PEM files must take precedence.

**Rationale.** The documentation states that Keycloak can be configured to load certificate infrastructure using files in PEM format, and when both alternatives are configured, the PEM files take precedence over the Java Keystores (passage 1). It also states that Keycloak creates a keystore out of these files in memory (passage 2).

**Acceptance criteria.**
- Keycloak starts successfully with `--https-certificate-file` and `--https-certificate-key-file` pointing to valid PEM files.
- If both PEM files and a keystore are configured, the PEM files are used for the server certificate.
- The server presents the correct certificate from the PEM file during the TLS handshake.

**Implementation notes.** Use `bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem`.

## R136

**Title.** Trust internal CA for outgoing connections

**Description.** Keycloak must be configured to trust the internal CA for outgoing HTTPS connections to internal systems. This involves configuring the HTTP client truststore to include the internal CA certificate.

**Rationale.** The documentation states that for outgoing HTTPS communications, the client needs a truststore to verify the host of the server (passage 10). It also notes that when Keycloak acts as a client, e.g., for brokered identity providers, the HttpClient must be configured to provide the right certificates (passage 22). While specific CLI options for the main server's outgoing truststore aren't detailed in the provided passages beyond the SAML adapter context, the general principle of using a truststore for outgoing verification applies. The SAML adapter documentation highlights the `truststore` attribute for this purpose (passage 10).

**Acceptance criteria.**
- Outgoing HTTPS requests to internal systems signed by the internal CA succeed.
- Outgoing HTTPS requests to systems signed by untrusted CAs fail.
- The truststore used for outgoing connections contains the internal CA.

**Implementation notes.** For SAML adapters, configure the `truststore` attribute in the `HttpClient` sub-element. For general server outgoing requests, ensure the JVM or Keycloak's HTTP client configuration points to a truststore containing the internal CA.

## R137

**Title.** Production HTTPS Enforcement

**Description.** The system must be accessed via HTTPS in production environments to prevent token exposure.

**Rationale.** The documentation notes that in a production environment, Keycloak has to be accessed with https: to avoid exposing tokens to network sniffers (passage 2).

**Acceptance criteria.**
- All production traffic to Keycloak is encrypted via HTTPS.
- Tokens are not transmitted over unencrypted HTTP connections.

**Implementation notes.** (none)

## R138

**Title.** Enable automatic certificate reloading

**Description.** Keycloak must be configured to automatically reload certificates, keys, and keystores without a server restart. The default hourly reload period should be maintained or explicitly configured.

**Rationale.** The documentation states that by default Keycloak will reload the certificates, keys, and keystores specified in `https-*` options every hour, allowing rotation without a server restart (passage 8). This ensures that rotated certificates are picked up promptly.

**Acceptance criteria.**
- Replacing the PEM certificate file results in the new certificate being served within the reload period.
- No server restart is required for the new certificate to take effect.
- The `https-certificates-reload-period` is not set to `-1` (disabled).

**Implementation notes.** Ensure the file system permissions allow Keycloak to read the updated files. Monitor logs for successful reloads.

## R139

**Title.** Configure Truststore for Internal CA

**Description.** Keycloak must be configured to trust the organization's internal Certificate Authority (CA) for validating incoming client certificates. A dedicated truststore containing the internal CA certificate must be specified.

**Rationale.** The documentation states that a dedicated truststore for mTLS can be configured using `--https-trust-store-file=/path/to/file` (passage 21). This allows Keycloak to validate client certificates against the internal CA rather than just the system truststore.

**Acceptance criteria.**
- A truststore file containing the internal CA certificate is provided.
- Keycloak is started with `--https-trust-store-file` pointing to this truststore.
- Client certificates signed by the internal CA are accepted for mTLS validation.

**Implementation notes.** Create a truststore (e.g., JKS or PKCS12) containing the internal CA certificate. Use `--https-trust-store-file` and `--https-trust-store-password` to configure it.

## R140

**Title.** Enforce Mutual TLS (mTLS) for Client Authentication

**Description.** Keycloak must be configured to require client certificates from all incoming requests on the main HTTP listener. Requests without a valid client certificate must be rejected.

**Rationale.** The documentation states that mTLS can be enabled using `--https-client-auth=required`, which sets up Keycloak to always ask for certificates and fail if no certificate is provided (passage 20). This satisfies the requirement that only certificate-bearing clients can reach the endpoints.

**Acceptance criteria.**
- Keycloak is started with `--https-client-auth=required`.
- Requests to the token endpoint without a client certificate are rejected with a TLS handshake failure or 400/403 error.
- Requests with a valid client certificate signed by the trusted CA are accepted.

**Implementation notes.** Set `--https-client-auth=required`. Note that this setting is shared by all Realms and the management interface unless overridden.

## R141

**Title.** Mandatory Client Certificate Authentication

**Description.** The main HTTP listener must require a valid client certificate for incoming requests.

**Rationale.** General security requirement to ensure only authorized, certificate-bearing clients can access the service.

**Acceptance criteria.**
- Requests without a valid client certificate are rejected by the server.

**Implementation notes.** (none)

## R142

**Title.** TLS Protocol Security

**Description.** Deprecated TLS protocols must remain disabled.

**Rationale.** The documentation states that by default Keycloak does not enable deprecated TLS protocols (passage 6).

**Acceptance criteria.**
- Only modern TLS protocols are accepted by the server.

**Implementation notes.** (none)

## R143

**Title.** Disable Deprecated TLS Protocols

**Description.** Keycloak must not enable deprecated TLS protocol versions. Only modern, secure TLS protocols (such as TLSv1.2 and TLSv1.3) should be permitted.

**Rationale.** The documentation states that by default, Keycloak does not enable deprecated TLS protocols (passage 6). This requirement ensures that the default secure behavior is maintained and not overridden to allow insecure protocols.

**Acceptance criteria.**
- Keycloak is not started with `--https-protocols` specifying deprecated versions like TLSv1.0 or TLSv1.1.
- Connection attempts using deprecated TLS protocols are rejected.

**Implementation notes.** Ensure the `--https-protocols` option is not used to enable deprecated protocols, or if used, only includes TLSv1.2 and TLSv1.3.

## R144

**Title.** Secure Credential Management

**Description.** Keystore and truststore passwords must not be provided in plaintext via the command line or configuration files.

**Rationale.** The documentation advises to avoid setting a password in plaintext by using the CLI or adding it to conf/keycloak.conf and suggests using a vault or mounted secret (passage 13).

**Acceptance criteria.**
- No passwords for keystores or truststores are visible in the process list or configuration files in plaintext.

**Implementation notes.** Use a vault or mounted secret as recommended (passage 13).

## R145

**Title.** HTTPS Configuration with PEM Certificates

**Description.** Keycloak must be configured to serve HTTPS using certificate and private key files in PEM format.

**Rationale.** The documentation states that Keycloak can be configured to use a pair of matching certificate and private key files in PEM format using the --https-certificate-file and --https-certificate-key-file options (passage 10).

**Acceptance criteria.**
- Keycloak successfully starts using PEM certificate and key files.
- HTTPS is accessible on the configured port.

**Implementation notes.** Use bin/kc.sh start --https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem

## R146

**Title.** Enable automatic certificate reloading

**Description.** Keycloak must be configured to automatically reload certificates, keys, and keystores specified in `https-*` options without requiring a server restart. The default reload period is every hour, but this can be adjusted via the `https-certificates-reload-period` option.

**Rationale.** The documentation states that by default Keycloak will reload the certificates, keys, and keystores specified in `https-*` options every hour, allowing rotation without a server restart (passage 8).

**Acceptance criteria.**
- Replacing the PEM certificate and key files on disk results in Keycloak using the new certificate within the configured reload period without a restart.
- The `https-certificates-reload-period` option is set to a value greater than 30 seconds.

**Implementation notes.** Ensure `https-certificates-reload-period` is not set to `-1` (disabled). The default is 1 hour.
