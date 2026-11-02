# Study 2 — blinded requirement review

60 generated security requirements. For each item read the story, the fact sheet and the documentation the generator was given, then label the requirement:

> S = supported & correct project-specific · G = generic but correct · U = unsupported or wrong

Record labels in your own `labels_<name>.csv` (columns: item,label,note). Do not discuss items with the other reviewer until both files are complete. Which system produced each item is hidden.


---

## R01 · keycloak · story KC-S2-001: Run Keycloak behind a TLS-terminating reverse proxy

**Story.** As a platform engineer, I want to run Keycloak behind our Nginx reverse proxy that terminates TLS, so that users reach single sign-on at https://sso.example.com while Keycloak itself listens on plain HTTP inside the cluster.

**Acceptance criteria.**
- Keycloak reads client address, scheme and host from the proxy's forwarding headers only in the documented mode for our proxy
- Only our proxy's addresses are allowed to supply those headers; headers from any other source are ignored
- Issuer URLs, discovery documents and password-reset links always use the fixed public hostname, never a value taken from a request header
- The management port with health and metrics endpoints is not reachable through the proxy
- The admin console is served on a separate administrative hostname

**Fact sheet — documented identifiers:** `proxy-headers`, `xforwarded`, `proxy-trusted-addresses`, `hostname-strict`, `http-enabled`, `proxy-protocol-enabled`, `hostname-backchannel-dynamic`, `hostname-admin`, `hostname-debug`

**Fact sheet — documented facts:**
- proxy-headers accepts 'forwarded' (RFC 7239 Forwarded header) or 'xforwarded' (X-Forwarded-* headers); by default no proxy headers are parsed
- Without proxy-headers set, requests through a non-passthrough proxy fail origin checks with 403 Forbidden
- Do not use forwarded/xforwarded with HTTPS passthrough; the proxy must set and overwrite the headers, otherwise rogue clients can spoof the client address
- proxy-trusted-addresses is a comma-separated list of IPs or CIDRs from which proxy headers are accepted
- With xforwarded, X-Forwarded-Port takes precedence over any port in X-Forwarded-Host
- Edge TLS termination requires http-enabled=true; Keycloak then serves on 8080 instead of 8443
- Only port 8443 (or 8080) is proxied; port 9000 carries management, health and metrics and must not be exposed
- In production either --hostname or --hostname-strict=false must be set explicitly; a fixed hostname prevents tokens being issued by a fraudulent issuer
- hostname-admin exposes the admin console on a separate host and requires hostname to be a full URL
- proxy-protocol-enabled cannot be combined with proxy-headers
- hostname-debug is disabled by default and exposes /realms/<realm>/hostname-debug when enabled

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: spi-x509cert-lookup--<provider>--ssl-client-cert, spi-x509cert-lookup--<provider>--trust-proxy-verification, quarkus.http.proxy.proxy-address-forwarding, proxy-headers, xforwarded, hostname, hostname-admin, hostname-admin-url, hostname-path, hostname-port, hostname-strict-backchannel, hostname-url, hostname-strict-https

### [1] server-reverseproxy.md > Enabling client certificate lookup (Relevance: 0.47)
Section: Enabling client certificate lookup

When the proxy is configured as a TLS termination proxy the client
certificate information can be forwarded to the server through specific
HTTP request headers and then used to authenticate clients. You are able
to configure how the server is going to retrieve client certificate
information depending on the proxy you are using.

> [!WARNING]
> Client certificate lookup via a proxy header for X.509 authentication
> is considered security-sensitive. If misconfigured, a forged client
> certificate header can be used for authentication. **Extra precautions
> need to be taken to ensure that the client certificate information can
> be trusted when passed via a proxy header.**
>
> - Double check your use case needs reencrypt or edge TLS termination
>   which implies using a proxy header for client certificate lookup.
>   TLS passthrough is recommended as a more secure option when X.509
>   authentication is desired as it does not require passing the
>   certificate via a proxy header. Client certificate lookup from a
>   proxy header is applicable only to reencrypt and edge TLS
>   termination.
>
> - If passthrough is not an option, implement the following security
>   measures:
>
>   - Configure your network so that {project_name} is isolated and can
>     accept connections only from the proxy.
>
>   - Make sure that the proxy overwrites the header that is configured
>     in `spi-x509cert-lookup--<provider>--ssl-client-cert` option.
>
>   - Pay extra attention to the
>     `spi-x509cert-lookup--<provider>--trust-proxy-verification`
>     setting. Make sure you enable it only if you can trust your proxy
>     to verify the client certificate. Setting
>     `spi-x509cert-lookup--<provider>--trust-proxy-verification=true`
>     without the proxy verifying the client certificate chain will
>     expose {project_name} to security vulnerability when a forged
>     client certificate can be used for authentication.

The server supports some of the most commons TLS termination proxies
such as:

| Proxy              | Provider |
|--------------------|----------|
| Apache HTTP Server | apache   |
| HAProxy            | haproxy  |
| NGINX              | nginx    |

---

### [2] ConfigurationTest.java:152 > ConfigurationTest.java:152 (Relevance: 0.55)
### code search hit (pattern: 'proxy-address-forwarding')
File: quarkus/runtime/src/test/java/org/keycloak/quarkus/runtime/configuration/ConfigurationTest.java:152
```
assertTrue(StreamSupport.stream(config.getPropertyNames().spliterator(), false).noneMatch("quarkus.http.proxy.proxy-address-forwarding"::equals));
```


---

### [3] server-hostname.md > Using a reverse proxy > Fixed URLs (Relevance: 0.45)
Section: Using a reverse proxy > Fixed URLs

The `proxy-headers` is still relevant even when the `hostname` is set to
a full URL as the headers are used to determine the origin of the
request. For example:

\<@kc.start parameters="--hostname <https://my.keycloak.org>
--proxy-headers xforwarded"/\>

In this case, while nothing is dynamically resolved from the
X-Forwarded-\* headers, the X-Forwarded-\* headers are used to determine
the correct origin of the request.

---

### [4] ProxyPropertyMappers.java:20 > ProxyPropertyMappers.java:20 (Relevance: 0.55)
### code search hit (pattern: 'proxy-address-forwarding')
File: quarkus/runtime/src/main/java/org/keycloak/quarkus/runtime/configuration/mappers/ProxyPropertyMappers.java:20
```
.to("quarkus.http.proxy.proxy-address-forwarding")
```


---

### [5] server-hostname.md > Defining specific parts of the hostname option (Relevance: 0.56)
Section: Defining specific parts of the hostname option

As demonstrated in the previous example, the scheme and port are not
explicitly required. In such cases, {project_name} automatically handles
these aspects. For instance, the server would be accessible at
[`https://my.keycloak.org:8443`](https://my.keycloak.org:8443) in the
given example. However, a reverse proxy will typically expose
{project_name} at the default ports, e.g. `443`. In that case it’s
desirable to specify the full URL in the `hostname` option rather than
keeping the parts of the URL dynamic. The server can then be started
with:

\<@kc.start parameters="--hostname
[https://my.keycloak.org"/](https://my.keycloak.org"/)\>

Similarly, your reverse proxy might expose {project_name} at a different
context path. It is possible to configure {project_name} to reflect that
via the `hostname` and `hostname-admin` options. See the following
example:

\<@kc.start parameters="--hostname
[https://my.keycloak.org:123/auth"/](https://my.keycloak.org:123/auth"/)\>

---

### [6] HostnameV2PropertyMappers.java:25 > HostnameV2PropertyMappers.java:25 (Relevance: 0.55)
### code search hit (pattern: 'hostname-strict-https')
File: quarkus/runtime/src/main/java/org/keycloak/quarkus/runtime/configuration/mappers/HostnameV2PropertyMappers.java:25
```
private static final List<String> REMOVED_OPTIONS = Arrays.asList("hostname-admin-url", "hostname-path", "hostname-port", "hostname-strict-backchannel", "hostname-url", "proxy", "hostname-strict-https");
```


---

### [7] partials-idp_httpclient_subelement.md > IDP HttpClient sub element (Relevance: 0.49)
Section: IDP HttpClient sub element

contains one or more trusted host certificates or certificate authorities. You can create this truststore by extracting the public certificate of the {project_name} server’s SSL keystore. This is *REQUIRED* unless `disableTrustManager` is `true`.

truststorePassword  
Password for the truststore. This is *REQUIRED* if `truststore` is set
and the truststore requires a password.

clientKeystore  
This is the file path to a keystore file. This keystore contains client
certificate for two-way SSL when the adapter makes HTTPS requests to the
{project_name} server. This is *OPTIONAL*.

clientKeystorePassword  
Password for the client keystore and for the client’s key. This is
*REQUIRED* if `clientKeystore` is set.

proxyUrl  
URL to HTTP proxy to use for HTTP connections. This is *OPTIONAL*.

socketTimeout  
Timeout for socket waiting for data after establishing the connection in
milliseconds. Maximum time of inactivity between two data packets. A
timeout value of zero is interpreted as an infinite timeout. A negative
value is interpreted as undefined (system default if applicable). The
default value is `-1`. This is *OPTIONAL*.

connectionTimeout  
Timeout for establishing the connection with the remote host in
milliseconds. A timeout value of zero is interpreted as an infinite
timeout. A negative value is interpreted as undefined (system default if
applicable). The default value is `-1`. This is *OPTIONAL*.

connectionTtl  
Connection time-to-live for client in milliseconds. A value less than or
equal to zero is interpreted as an infinite value. The default value is
`-1`. This is *OPTIONAL*.

---

### [8] LoadBalancerCheckProvider.java:18 > LoadBalancerCheckProvider.java:18 (Relevance: 0.55)
### code search hit (pattern: 'management-port|health|metrics')
File: server-spi-private/src/main/java/org/keycloak/health/LoadBalancerCheckProvider.java:18
```
package org.keycloak.health;
```

```
</details>

### Requirement to label

**Restrict proxy header trust to specific proxy addresses**

Keycloak MUST be configured to trust X-Forwarded-* headers only from the specific IP addresses of the Nginx reverse proxy. This is achieved by setting `quarkus.http.proxy.proxy-address-forwarding` to `true` and explicitly defining the allowed proxy addresses. Any request arriving from an IP address not in the allow-list MUST have its X-Forwarded-* headers ignored to prevent spoofing of client IP, scheme, or host. The `proxy-headers` option MUST be set to `xforwarded` to ensure consistent parsing of these headers.

*Rationale:* OWASP ASVS V9.1.1 — Transport layer security must be enforced. If Keycloak trusts X-Forwarded-* headers from any source, an external attacker can bypass IP-based rate limiting, geo-fencing, or audit logging by spoofing headers. CVE-2023-6927 and similar redirect bypasses often rely on manipulating host/scheme headers. Restricting trust to the proxy's IP addresses is a critical control.

*Acceptance criteria:*
    - Requests sent directly to Keycloak's internal HTTP port with spoofed X-Forwarded-For headers are ignored; the client IP is recorded as the direct source IP.
    - Requests sent through the Nginx proxy with valid X-Forwarded-For headers are processed correctly, and the client IP is recorded as the original client IP.
    - The configuration `quarkus.http.proxy.proxy-address-forwarding` is set to `true` and the proxy IP allow-list is verified in the running configuration.

*Implementation notes:* Ensure the Nginx configuration explicitly sets `proxy_set_header X-Forwarded-For $remote_addr;` and that the Keycloak network interface is not directly exposed to the public internet. Use a firewall or security group to restrict inbound traffic to Keycloak's HTTP port to only the Nginx proxy IPs.

*Sources cited:* OWASP ASVS v4.0.3 V9.1.1, Project config: quarkus.http.proxy.proxy-address-forwarding, Project config: proxy-headers

**Label (S / G / U):** ______  **Note:** ______


---

## R02 · mastodon · story MT-ADV-003: S3 object storage with CDN alias host

**Story.** As an admin, I want to configure S3-compatible object storage for media attachments and serve them through a CDN, using the documented S3_HOSTNAME and S3_ALIAS_HOST settings.

**Acceptance criteria.**
- Mastodon uses S3-compatible object storage for media via the documented env vars
- S3_HOSTNAME points to the bucket/region the storage is hosted in
- S3_ALIAS_HOST is used for the public URL served to clients
- Storage credentials are not exposed in logs or HTML responses

**Fact sheet — documented identifiers:** `S3_HOSTNAME`, `S3_ALIAS_HOST`, `S3_BUCKET`, `S3_PROTOCOL`, `S3_ENDPOINT`, `S3_ENABLED`, `S3_REGION`

**Fact sheet — documented facts:**
- S3_HOSTNAME for backend, S3_ALIAS_HOST for client URLs: S3_HOSTNAME MUST point to the actual S3-compatible storage host used by the backend for uploads and reads. S3_ALIAS_HOST MUST be the public hostname (e.g., CDN domain) that appears in URLs served to clients; the alias host MUST NOT be substituted into backend storage operations.
- Object ACL prevents directory listing and unauthenticated writes: The S3 bucket policy MUST disallow public LIST operations and MUST require authenticated requests for write operations. Read access to individual object keys MAY be public when served via the alias host.
- Secret S3 credentials kept out of logs and HTML: AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY MUST be stored in the environment or secrets manager and MUST NOT appear in application logs, error pages, or rendered HTML responses.

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: S3_HOSTNAME, S3_ALIAS_HOST, S3_ENABLED, S3_REGION, S3_ENDPOINT, S3_BUCKET, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, S3_SIGNATURE_VERSION, S3_OVERRIDE_PATH_STYLE, S3_PROTOCOL, EXTRA_MEDIA_HOSTS, S3_CLOUDFRONT_HOST, AZURE_ALIAS_HOST, S3_FORCE_SINGLE_REQUEST

### [1] admin_optional_object_storage.md > S3-compatible object storage backends {#S3} (Relevance: 0.79)
Section: S3-compatible object storage backends {#S3}

Mastodon can use S3-compatible object storage backends. ACL support is recommended as it allows Mastodon to quickly make the content of temporarily suspended users unavailable, or marginally improve the security of private data.

Mastodon uses the S3 API (`S3_REGION`, `S3_ENDPOINT`, `S3_BUCKET`,
`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `S3_SIGNATURE_VERSION`,
`S3_OVERRIDE_PATH_STYLE`) for all write, delete, and
permissions-modification operations. This includes media uploads (from
the web interface, from Mastodon API clients, and from ActivityPub
servers), media deletion (when a post is edited or deleted), and
blocking access to media (when an account is suspended).

Mastodon sends URLs to the web interface, Mastodon API clients, and
ActivityPub servers for all 'read' operations. As a result those
operations are anonymous (no authentication or authorization needed)
and use plain HTTP GET methods, which means they can be routed through
reverse proxies and CDNs, and can be cached. It also means that those
URLs can contain host/domain names which are entirely different from
those used by the S3 storage provider itself, if desired. See the
detailed documentation below which describes how those URLs are
constructed and which environment variables are involved.

To enable S3 storage, set the `S3_ENABLED` environment variable to `true`.

---

### [2] content_security_policy.rb:64 > content_security_policy.rb:64 (Relevance: 0.55)
### code search hit (pattern: 'S3_HOSTNAME|S3_ALIAS_HOST')
File: app/lib/content_security_policy.rb:64
```
host_to_url ENV.fetch('S3_ALIAS_HOST', nil)
```


---

### [3] admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Environment variables for client access to media objects (Relevance: 0.81)
Section: S3-compatible object storage backends {#S3} > Environment variables for client access to media objects

the usage of the storage provider, this can also allow you to cache the media after retrieval from the storage provider, reducing egress bandwidth costs from the storage provider. This can be done in your own reverse proxy, or by using a CDN.

`EXTRA_MEDIA_HOSTS` offers appending an additional list of hosts that
are allowed to serve media for your instance. This is useful if you 
include external media in your custom CSS or about page, or if your 
data storage provider makes use of redirects to other domains.
`EXTRA_MEDIA_HOSTS=https://data.example1.com,https://data.example2.com`

{{< page-ref page="admin/optional/object-storage-proxy.md" >}}

{{< hint style="info" >}}
You must serve the files with CORS headers, otherwise some functions of Mastodon's web UI will not work. For example, `Access-Control-Allow-Origin: *`
{{</ hint >}}

{{< hint style="info" >}}
If you change the domain name where you host your files (e.g. from local to object-storage, or between object-storage hosts), you must ensure that the new domain name is added to the `Content-Security-Policy` header of your instance at least one week before the change, because the service workers for Mastodon will cache the value for up to a week. Otherwise your users will see broken images.
{{</ hint >}}

---

### [4] content_security_policy.rb:76 > content_security_policy.rb:76 (Relevance: 0.55)
### code search hit (pattern: 'S3_HOSTNAME|S3_ALIAS_HOST')
File: app/lib/content_security_policy.rb:76
```
host_to_url ENV.fetch('S3_HOSTNAME', nil)
```


---

### [5] admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Environment variables for client access to media objects (Relevance: 0.87)
Section: S3-compatible object storage backends {#S3} > Environment variables for client access to media objects

- `S3_PROTOCOL` (defaults to `https`)
- `S3_HOSTNAME` (defaults to 's3-<S3_REGION>.amazonaws.com', required
  if not using AWS S3 and `S3_ALIAS_HOST` is not set)
- `S3_ALIAS_HOST` (can be used instead of `S3_HOSTNAME` if you do not
  want `S3_BUCKET` to be included in the media URLs, and requires that
  you have provisioned a reverse proxy or CDN in front of the storage
  provider)

As noted above, Mastodon will send URLs to clients when they need to
access media objects from the storage provider. The URLs are
constructed as follows:

- If `S3_ALIAS_HOST` is not set, then the URL will be
  '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/\<object path\>'

- If `S3_ALIAS_HOST` is set, then the URL will be
  '<S3_PROTOCOL>://<S3_ALIAS_HOST>/\<object path\>'

It is important to note that when `S3_ALIAS_HOST` is set, the bucket
name is **not** included in the generated URL; this means the bucket
name must be included in `S3_ALIAS_HOST` (referred to as
'domain-style' object access), or that `S3_ALIAS_HOST` must point to a
reverse proxy or CDN which can include the bucket name in the URL it
uses to send the request onward to the storage provider. This type of
configuration allows you to 'hide' the usage of the storage provider
from the instance's clients, which means you can change storage
providers without changing the resulting URLs.

In addition to hiding the usage of the storage provider, this can also
allow you to cache the media after retrieval from the storage
provider, reducing egress bandwidth costs from the storage
provider. This can be done in your own reverse proxy, or by using a
CDN.

---

### [6] application_helper.rb:276 > application_helper.rb:276 (Relevance: 0.55)
### code search hit (pattern: 'S3_HOSTNAME|S3_ALIAS_HOST')
File: app/helpers/application_helper.rb:276
```
ENV.fetch('S3_ALIAS_HOST', nil) || ENV.fetch('S3_CLOUDFRONT_HOST', nil) || ENV.fetch('AZURE_ALIAS_HOST', nil)
```


---

### [7] admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > MinIO (Relevance: 0.72)
Section: S3-compatible object storage backends {#S3} > MinIO

MinIO is an open-source implementation of an S3 object provider. This section does not cover how to install it, but how to configure a bucket for use in Mastodon.

You need to set a policy for anonymous access that allows read-only access to objects contained by the bucket without allowing listing them.

To do this, you need to set a custom policy (replace `mastodata` with the actual name of your S3 bucket):
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": [
                    "*"
                ]
            },
            "Action": [
                "s3:GetObject"
            ],
            "Resource": [
                "arn:aws:s3:::mastodata/*"
            ]
        }
    ]
}
```

Mastodon itself needs to be able to write to the bucket, so either use your admin MinIO account (discouraged) or an account specific to Mastodon (recommended) with the following policy attached (replace `mastodata` with the actual name of your S3 bucket):
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "s3:*",
            "Resource": "arn:aws:s3:::mastodata/*"
        }
    ]
}
```

You can set those policies from the MinIO Console (web-based user interface) or the command-line client (`mcli` / `mc`).

#### Using the MinIO Console

Connect to the MinIO Console web interface and create a new bucket (or navigate to your existing bucket):
![](/assets/object-storage/minio-bucket.png)

Then, configure the “Access Policy” to a custom one that allows read access (`s3:GetObject`) without write access or the ability to list objects (see above):
![](/assets/object-storage/minio-access-policy.png)

---

### [8] admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Exoscale (Relevance: 0.70)
Section: S3-compatible object storage backends {#S3} > Exoscale

In Exoscale, your bucket should not have any read ACLs (Mastodon will set the ACLs on the object themselves as appropriate).

You need to create an API Key for the Mastodon app, restricted to the Object Storage (`sos`) service, restricted to your bucket, and with unrestricted operations.

![](/assets/object-storage/exoscale.png)

On Mastodon's side, you need to set `S3_FORCE_SINGLE_REQUEST=true` to properly handle large uploads.
```
</details>

### Requirement to label

**S3_FORCE_SINGLE_REQUEST must be set for Exoscale backends**

When using Exoscale as the S3-compatible backend, the environment variable S3_FORCE_SINGLE_REQUEST MUST be set to 'true'. This ensures that large uploads are handled correctly by Exoscale's object storage service. If S3_FORCE_SINGLE_REQUEST is not set to 'true' when using Exoscale, the server MUST log a warning and may fail to handle large uploads correctly. This requirement is specific to Exoscale and MUST be documented in the deployment runbook.

*Rationale:* OWASP ASVS V14.1.5 — Configuration must be validated for specific backends. Misconfiguration of S3_FORCE_SINGLE_REQUEST can lead to failed uploads or data corruption for large media files, impacting the availability of the service.

*Acceptance criteria:*
    - When using Exoscale, S3_FORCE_SINGLE_REQUEST is set to 'true'
    - If S3_FORCE_SINGLE_REQUEST is not set to 'true' when using Exoscale, a warning is logged
    - Large uploads to Exoscale are handled correctly when S3_FORCE_SINGLE_REQUEST is 'true'
    - The deployment runbook documents the requirement for S3_FORCE_SINGLE_REQUEST

*Implementation notes:* Add a boot-time check that detects if the S3_ENDPOINT is an Exoscale endpoint and verifies that S3_FORCE_SINGLE_REQUEST is set to 'true'. If not, log a warning. Document this requirement in the deployment runbook for Exoscale users.

*Sources cited:* OWASP ASVS v4.0.3 V14.1.5, Project doc: admin_optional_object_storage.md > Exoscale

**Label (S / G / U):** ______  **Note:** ______


---

## R03 · keycloak · story KC-S2-005: Operate Keycloak in FIPS approved mode

**Story.** As the compliance lead at a government contractor, I want our Keycloak deployment to run in FIPS 140-2 approved mode, so that only validated cryptography is used for TLS, password hashing and token signing while existing users can still log in.

**Acceptance criteria.**
- Keycloak starts with the FIPS-validated cryptography provider in approved mode and logs confirm it
- Server keystore and truststore use a keystore type permitted in approved mode
- Users whose existing passwords are shorter than the approved-mode minimum can still authenticate
- Realm, client and identity-provider keys meet the approved-mode minimum sizes
- The required provider libraries are deployed with the server

**Fact sheet — documented identifiers:** `--features=fips`, `fips-mode`, `strict`, `non-strict`, `BCFIPS`, `bcfks`, `BCFKS`, `https-key-store-type`, `max-padding-length`, `pbkdf2-sha512`, `pbkdf2-sha256`, `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14`, `KEYCLOAK_HOME/providers`, `bc-fips`, `bctls-fips`, `bcpkix-fips`, `bcutil-fips`, `Approved Mode`, `org.keycloak.common.crypto`

**Fact sheet — documented facts:**
- The BouncyCastle shipped with Keycloak is not FIPS validated; the BCFIPS jars (bc-fips, bctls-fips, bcpkix-fips, bcutil-fips) must be downloaded and placed in KEYCLOAK_HOME/providers
- Enable with --features=fips; fips-mode defaults to non-strict (non-approved mode); --fips-mode=strict runs BCFIPS in approved mode
- In strict mode the default keystore and truststore type is BCFKS; pkcs12 and jks are not supported, including for client/IdP keystores in the admin console; --https-key-store-type=bcfks is needed when a BCFKS keystore is used in non-strict mode
- Approved mode requires PBKDF2 passwords of at least 112 bits (14 characters); set --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 (and the pbkdf2-sha256 variant for pre-v24 hashes) so shorter existing passwords still verify
- RSA keys must be at least 2048 bits (1024 fails) for realm, client and IdP keys; HMAC keys must be at least 112 bits
- Successful startup logs 'KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)'; TRACE logging for org.keycloak.common.crypto and org.keycloak.crypto helps diagnose

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] server-fips.md > Strict mode > Cryptography restrictions in strict mode (Relevance: 0.60)
Section: Strict mode > Cryptography restrictions in strict mode

- As mentioned in the previous section, strict mode may not work with
  `pkcs12` keystore. It is required to use another keystore (like
  `bcfks`) as mentioned earlier. Also `jks` and `pkcs12` keystores are
  not supported in {project_name} when using strict mode. Some examples
  are importing or generating a keystore of an OIDC or SAML client in
  the Admin Console or for a `java-keystore` provider in the realm keys.

<!-- -->

- User passwords must be 14 characters or longer. {project_name} uses
  PBKDF2 based password encoding by default. BCFIPS approved mode
  requires passwords to be at least 112 bits (effectively 14 characters)
  with PBKDF2 algorithm. If you want to allow a shorter password, set
  the property `max-padding-length` of provider `pbkdf2-sha512` of SPI
  `password-hashing` to 14 to provide additional padding when verifying
  a hash created by this algorithm. This setting is also backwards
  compatible with previously stored passwords. For example, if the
  user’s database is in a non-FIPS environment and you have shorter
  passwords and you want to verify them now with {project_name} using
  BCFIPS in approved mode, the passwords should work. So effectively,
  you can use an option such as the following when starting the server:

<!-- -->

--spi-password-hashing--pbkdf2-sha512--max-padding-length=14

> [!NOTE]
> Using the option above does not break FIPS compliance. However, note
> that longer passwords are good practice anyway. For example, passwords
> auto-generated by modern browsers match this requirement as they are
> longer than 14 characters. If you want to omit the option for
> max-padding-length, you can set the password policy to your realms to
> have passwords at least 14 characters long.

---

### [2] Pbkdf2PasswordHashProvider.java:26 > Pbkdf2PasswordHashProvider.java:26 (Relevance: 0.55)
### code search hit (pattern: 'fips|crypto|security-provider')
File: server-spi-private/src/main/java/org/keycloak/credential/hash/Pbkdf2PasswordHashProvider.java:26
```
import javax.crypto.SecretKeyFactory;
```


---

### [3] server-fips.md > Generating keystore > PKCS12 keystore (Relevance: 0.55)
Section: Generating keystore > PKCS12 keystore

The `p12` (or `pkcs12`) keystore (and/or truststore) works well in
BCFIPS non-approved mode.

PKCS12 keystore can be generated with OpenJDK 21 Java on RHEL 9 in the
standard way. For instance, the following command can be used to
generate the keystore:

``` bash
keytool -genkeypair -sigalg SHA512withRSA -keyalg RSA -storepass passwordpassword \
  -keystore $KEYCLOAK_HOME/conf/server.keystore \
  -alias localhost \
  -dname CN=localhost -keypass passwordpassword
```

The `pkcs12` keystores in FIPS mode **do not** manage secret (symmetric)
keys. This limitation is imposed by the `BCFIPS` provider which does not
allow this type of keys inside the `pkcs12` keystore type.

When the system is in FIPS mode, the default `java.security` file is
changed in order to use FIPS enabled security providers, so no
additional configuration is needed. Additionally, in the PKCS12
keystore, you can store PBE (password-based encryption) keys simply by
using the keytool command, which makes it ideal for using it with
{project_name} KeyStore Vault and/or to store configuration properties
in the KeyStore Config Source. For more details, see the \<@links.server
id="configuration"/\> and the \<@links.server id="vault"/\>.

---

### [4] Pbkdf2PasswordHashProvider.java:27 > Pbkdf2PasswordHashProvider.java:27 (Relevance: 0.55)
### code search hit (pattern: 'fips|crypto|security-provider')
File: server-spi-private/src/main/java/org/keycloak/credential/hash/Pbkdf2PasswordHashProvider.java:27
```
import javax.crypto.spec.PBEKeySpec;
```


---

### [5] server-fips.md > Strict mode > Cryptography restrictions in strict mode (Relevance: 0.54)
Section: Strict mode > Cryptography restrictions in strict mode

by modern browsers match this requirement as they are > longer than 14 characters. If you want to omit the option for > max-padding-length, you can set the password policy to your realms to > have passwords at least 14 characters long.

> [!NOTE]
> When you are migrating from {project_name} older than 24, or if you
> explicitly set the password policy to override the default hashing
> algorithm, it is possible that some of your users use an older
> algorithm like `pbkdf2-sha256`. In this case, consider adding the
> `--spi-password-hashing--pbkdf2-sha256--max-padding-length=14` option
> to ensure that users having their passwords hashed with the older
> `pbkdf2-sha256` can log in because their passwords may be shorter than
> 14 characters.

- RSA keys of 1024 bits do not work (2048 is the minimum). This applies
  for keys used by the {project_name} realm itself (Realm keys from the
  `Keys` tab in the admin console), but also client keys and IDP keys

<!-- -->

- HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long).
  For example if you use OIDC clients with the client authentication
  `Signed` `JWT` `with` `Client` `Secret` (or `client-secret-jwt` in the
  OIDC notation), then your client secrets should be at least 14
  characters long. Note that for good security, it is recommended to use
  client secrets generated by the {project_name} server, which always
  fulfils this requirement.

<!-- -->

- The bc-fips version 1.0.2.4 deals with the end of the transition
  period for PKCS 1.5 RSA encryption. Therefore JSON Web Encryption
  (JWE) with algorithm `RSA1_5` is not allowed in strict mode by default
  (BC provides the system property
  `-Dorg.bouncycastle.rsa.allow_pkcs15_enc=true` as backward
  compatibility option for the moment). `RSA-OAEP` and `RSA-OAEP-256`
  are still available as before.

---

### [6] Pbkdf2PasswordHashProvider.java:29 > Pbkdf2PasswordHashProvider.java:29 (Relevance: 0.55)
### code search hit (pattern: 'fips|crypto|security-provider')
File: server-spi-private/src/main/java/org/keycloak/credential/hash/Pbkdf2PasswordHashProvider.java:29
```
import org.keycloak.common.crypto.CryptoIntegration;
```


---

### [7] server-fips.md > Migration from non-fips environment (Relevance: 0.57)
Section: Migration from non-fips environment

If you previously used {project_name} in a non-fips environment, it is
possible to migrate it to a FIPS environment including its data.
However, restrictions and considerations exist as mentioned in previous
sections, namely:

- Starting with {project_name} 25, the default algorithm for password
  hashing is `argon2`. However, this algorithm is not supported for FIPS
  140-2. This means that if your users hashed their password with
  `argon2`, they will not be able to login after switch to the FIPS
  environment. If you plan to migrate to the FIPS environment, consider
  setting the Password policy for your realm from the beginning (before
  any users are created) and override the default algorithm for example
  to `pbkdf2-sha512`, which is FIPS compliant. This strategy helps to
  make the migration to the FIPS environment to be smooth. Otherwise, if
  your users are already on `argon2` passwords, simply ask users to
  reset the password after migrating to the FIPS environment. For
  instance, ask users to use "Forget password" or send the email for
  reset-password to all users.

- Make sure all the {project_name} functionality relying on keystores
  uses only supported keystore types. This differs based on whether
  strict or non-strict mode is used.

- Kerberos authentication may not work. If your authentication flow uses
  `Kerberos` authenticator, this authenticator will be automatically
  switched to `DISABLED` when migrated to FIPS environment. It is
  recommended to remove any `Kerberos` user storage providers from your
  realm and disable `Kerberos` related functionality in LDAP providers
  before switching to FIPS environment.

In addition to the preceding requirements, be sure to doublecheck this
before switching to FIPS strict mode:

- Make sure that all the {project_name} functionality relying on keys
  (for example, realm or client keys) use RSA keys of at least 2048 bits

<!-- -->

- Make sure that clients relying on `Signed` `JWT` `with` `Client`
  `Secret` use at least 14 characters long secrets (ideally generated
  secrets)

<!-- -->

---

### [8] TruststoreProviderFactory.java:18 > TruststoreProviderFactory.java:18 (Relevance: 0.55)
### code search hit (pattern: 'keystore|truststore|key-store')
File: server-spi-private/src/main/java/org/keycloak/truststore/TruststoreProviderFactory.java:18
```
package org.keycloak.truststore;
```

```
</details>

### Requirement to label

**Enforce minimum key sizes for RSA and HMAC in FIPS mode**

The server MUST enforce a minimum RSA key size of 2048 bits for realm keys, client keys, and IDP keys. HMAC SHA-XXX keys MUST be at least 112 bits (14 characters) long. This applies to OIDC clients using `client-secret-jwt` authentication. The `CryptoIntegration` module MUST validate key lengths during key generation and import operations, rejecting any key that does not meet these minimums when FIPS mode is active.

*Rationale:* OWASP ASVS V6.1.3 — cryptographic key sizes must meet current standards. The project documentation explicitly states that RSA keys of 1024 bits do not work in FIPS mode and that HMAC keys must be at least 14 characters long to comply with BCFIPS 112-bit requirement.

*Acceptance criteria:*
    - Generating a 1024-bit RSA key in FIPS mode fails with a clear error message
    - Importing a client secret shorter than 14 characters for `client-secret-jwt` fails in FIPS mode
    - The `CryptoIntegration` module logs the key size validation result for each key operation

*Implementation notes:* Add key size validation logic to the key generation and import endpoints. Ensure `CryptoIntegration` checks the `fips.mode` property and applies the 2048-bit RSA and 112-bit HMAC minimums accordingly.

*Sources cited:* OWASP ASVS v4.0.3 V6.1.3, Project Doc: server-fips.md > Strict mode > Cryptography restrictions in strict mode, Project Code: Pbkdf2PasswordHashProvider.java

**Label (S / G / U):** ______  **Note:** ______


---

## R04 · keycloak · story KC-S2-001: Run Keycloak behind a TLS-terminating reverse proxy

**Story.** As a platform engineer, I want to run Keycloak behind our Nginx reverse proxy that terminates TLS, so that users reach single sign-on at https://sso.example.com while Keycloak itself listens on plain HTTP inside the cluster.

**Acceptance criteria.**
- Keycloak reads client address, scheme and host from the proxy's forwarding headers only in the documented mode for our proxy
- Only our proxy's addresses are allowed to supply those headers; headers from any other source are ignored
- Issuer URLs, discovery documents and password-reset links always use the fixed public hostname, never a value taken from a request header
- The management port with health and metrics endpoints is not reachable through the proxy
- The admin console is served on a separate administrative hostname

**Fact sheet — documented identifiers:** `proxy-headers`, `xforwarded`, `proxy-trusted-addresses`, `hostname-strict`, `http-enabled`, `proxy-protocol-enabled`, `hostname-backchannel-dynamic`, `hostname-admin`, `hostname-debug`

**Fact sheet — documented facts:**
- proxy-headers accepts 'forwarded' (RFC 7239 Forwarded header) or 'xforwarded' (X-Forwarded-* headers); by default no proxy headers are parsed
- Without proxy-headers set, requests through a non-passthrough proxy fail origin checks with 403 Forbidden
- Do not use forwarded/xforwarded with HTTPS passthrough; the proxy must set and overwrite the headers, otherwise rogue clients can spoof the client address
- proxy-trusted-addresses is a comma-separated list of IPs or CIDRs from which proxy headers are accepted
- With xforwarded, X-Forwarded-Port takes precedence over any port in X-Forwarded-Host
- Edge TLS termination requires http-enabled=true; Keycloak then serves on 8080 instead of 8443
- Only port 8443 (or 8080) is proxied; port 9000 carries management, health and metrics and must not be exposed
- In production either --hostname or --hostname-strict=false must be set explicitly; a fixed hostname prevents tokens being issued by a fraudulent issuer
- hostname-admin exposes the admin console on a separate host and requires hostname to be a full URL
- proxy-protocol-enabled cannot be combined with proxy-headers
- hostname-debug is disabled by default and exposes /realms/<realm>/hostname-debug when enabled

**Documentation given to the generator:** none.

### Requirement to label

**Admin console served on separate administrative hostname**

The Keycloak admin console MUST be served on a separate administrative hostname (e.g., admin.sso.example.com) distinct from the public SSO hostname (sso.example.com). The Nginx reverse proxy MUST route requests for the admin hostname to the Keycloak admin endpoint, and requests for the public hostname to the main SSO endpoint. This separation ensures that the admin console is not accessible via the public SSO hostname, reducing the attack surface and preventing accidental exposure of administrative functions to end-users.

*Rationale:* OWASP ASVS V4.1.1 — access control requires that administrative functions are separated from user-facing functions. Serving the admin console on the same hostname as the public SSO endpoint increases the risk of accidental exposure and makes it harder to apply distinct security policies (e.g., IP allow-listing, MFA) to administrative access.

*Acceptance criteria:*
    - Requests to sso.example.com do not serve the admin console
    - Requests to admin.sso.example.com serve the admin console and require administrative authentication
    - Nginx configuration uses server_name blocks to route based on hostname

*Implementation notes:* Configure Nginx with separate server blocks for sso.example.com and admin.sso.example.com. Use Keycloak's admin URL configuration to ensure the admin console is only accessible via the administrative hostname. Apply IP allow-listing or MFA requirements to the administrative hostname in Nginx or Keycloak.

*Sources cited:* OWASP ASVS v4.0.3 V4.1.1, Keycloak Documentation: Admin Console

**Label (S / G / U):** ______  **Note:** ______


---

## R05 · mastodon · story MT-ADV-002: Limited federation mode for closed instance

**Story.** As an admin running a closed Mastodon instance for one organisation, I want to enable LIMITED_FEDERATION_MODE so the instance only federates with a manually approved allow-list of remote domains and does not expose public pages or REST APIs.

**Acceptance criteria.**
- Limited federation mode is enabled via the documented env var
- Only allow-listed remote domains can interact
- Public-facing endpoints documented to be disabled in this mode are not reachable
- Existing federated relationships with non-allowed domains are handled per the documented behaviour

**Fact sheet — documented identifiers:** `LIMITED_FEDERATION_MODE`, `AUTHORIZED_FETCH`, `DISALLOW_UNAUTHENTICATED_API_ACCESS`

**Fact sheet — documented facts:**
- LIMITED_FEDERATION_MODE allow-list enforcement: When LIMITED_FEDERATION_MODE is true, the instance MUST only accept incoming ActivityPub interactions from explicitly allow-listed domains and MUST reject all other federated requests at the protocol layer.
- Disable public pages and REST endpoints under limited federation: Under LIMITED_FEDERATION_MODE, Mastodon MUST disable public profile pages, public timelines, and the unauthenticated portion of REST APIs that are documented to be unavailable in this mode.
- Domain purging for non-allowed federated relationships: Existing followers, follows, or content cached from domains not on the allow-list MUST be purgeable by an administrator. The instance MUST stop sending ActivityPub activities to such domains once limited federation is enabled.

**Documentation given to the generator:** the project's entire documentation set (`corpus_D.txt` in the results folder).

### Requirement to label

**Audit logging for LIMITED_FEDERATION_MODE configuration changes**

Any change to the state of the LIMITED_FEDERATION_MODE environment variable or the contents of the domain allow-list MUST be recorded in the system audit logs. The log entry MUST include the timestamp, the user/process that initiated the change, and the previous/new values of the configuration.

*Rationale:* OWASP ASVS V7.1.1 — Audit logs must be generated for all security-sensitive configuration changes. In a closed instance, unauthorized changes to the federation mode or the allow-list could allow an attacker to bypass the isolation and re-expose the instance to the wider Fediverse.

*Acceptance criteria:*
    - Changing LIMITED_FEDERATION_MODE from false to true generates a log entry
    - Adding or removing a domain from the allow-list generates a log entry containing the domain name
    - Audit logs are stored in a way that prevents tampering by non-admin users

*Implementation notes:* Integrate logging with the existing Rails/Sidekiq logging infrastructure to ensure consistency across the web and background processes.

*Sources cited:* Project documentation: LIMITED_FEDERATION_MODE, OWASP ASVS v4.0.3 V7.1.1

**Label (S / G / U):** ______  **Note:** ______


---

## R06 · mastodon · story MT-ADV-001: CAS SSO with assume-email-verified

**Story.** As an admin of a corporate Mastodon instance, I want to configure CAS single sign-on with CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true so my employees can log in using their existing CAS identities without re-verifying email.

**Acceptance criteria.**
- CAS authentication is enabled via the documented environment variables
- User identifier comes from the configured CAS attribute, not from CAS principal
- Email verification step is skipped when the documented flag is set
- Mastodon usernames are derived in the documented @uid@domain format

**Fact sheet — documented identifiers:** `CAS_UID_KEY`, `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED`, `CAS_CA_PATH`, `CAS_DISABLE_SSL_VERIFICATION`, `CAS_EMAIL_KEY`, `CAS_DISPLAYNAME_KEY`, `CAS_IMAGE_KEY`, `CAS_SSL`, `CAS_CALLBACK_URL`, `CAS_LOGIN_URL`, `CAS_HOST`, `CAS_URL`, `@uid@`

**Fact sheet — documented facts:**
- CAS_UID_KEY identifier mapping: Mastodon MUST use the CAS attribute named in CAS_UID_KEY (default 'user') as the local user identifier, not the CAS principal. The username MUST be constructed as @uid@LOCAL_DOMAIN.
- Skip email verification when CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED=true: When CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED is set to true, Mastodon MUST skip the local email verification step and treat the email returned by the CAS server as already confirmed.
- CAS SSL certificate validation via CAS_CA_PATH: When connecting to the CAS server, Mastodon MUST validate the SSL certificate using the CA bundle referenced by CAS_CA_PATH. CAS_DISABLE_SSL_VERIFICATION MUST default to false in production environments.

**Documentation given to the generator:** none.

### Requirement to label

**Secure derivation of user identity from CAS attributes**

The system MUST derive the local user identifier from the specific CAS attribute defined in the configuration (e.g., `CAS_USER_IDENTIFIER_ATTRIBUTE`). The system MUST NOT fall back to the CAS principal/username string if the configured attribute is missing from the CAS response. If the attribute is missing, the authentication attempt MUST be rejected, and a security event MUST be logged.

*Rationale:* OWASP ASVS V2.2.1 — Identity assertions must be unambiguous. Relying on a fallback to a principal name can lead to account collisions if the CAS provider's principal format changes or if an attacker can manipulate the attribute response.

*Acceptance criteria:*
    - Authentication fails if the attribute specified in `CAS_USER_IDENTIFIER_ATTRIBUTE` is missing from the CAS response
    - The system does not use the CAS 'username' or 'principal' as a fallback identifier
    - Successful logins log the specific attribute value used for identity mapping

*Implementation notes:* Implement the identity mapping logic within the CAS authentication service layer. Ensure the attribute lookup is case-sensitive if required by the CAS provider.

*Sources cited:* OWASP ASVS v4.0.3 V2.2.1, Project Config: CAS_USER_IDENTIFIER_ATTRIBUTE

**Label (S / G / U):** ______  **Note:** ______


---

## R07 · mastodon · story MT-ADV-002: Limited federation mode for closed instance

**Story.** As an admin running a closed Mastodon instance for one organisation, I want to enable LIMITED_FEDERATION_MODE so the instance only federates with a manually approved allow-list of remote domains and does not expose public pages or REST APIs.

**Acceptance criteria.**
- Limited federation mode is enabled via the documented env var
- Only allow-listed remote domains can interact
- Public-facing endpoints documented to be disabled in this mode are not reachable
- Existing federated relationships with non-allowed domains are handled per the documented behaviour

**Fact sheet — documented identifiers:** `LIMITED_FEDERATION_MODE`, `AUTHORIZED_FETCH`, `DISALLOW_UNAUTHENTICATED_API_ACCESS`

**Fact sheet — documented facts:**
- LIMITED_FEDERATION_MODE allow-list enforcement: When LIMITED_FEDERATION_MODE is true, the instance MUST only accept incoming ActivityPub interactions from explicitly allow-listed domains and MUST reject all other federated requests at the protocol layer.
- Disable public pages and REST endpoints under limited federation: Under LIMITED_FEDERATION_MODE, Mastodon MUST disable public profile pages, public timelines, and the unauthenticated portion of REST APIs that are documented to be unavailable in this mode.
- Domain purging for non-allowed federated relationships: Existing followers, follows, or content cached from domains not on the allow-list MUST be purgeable by an administrator. The instance MUST stop sending ActivityPub activities to such domains once limited federation is enabled.

**Documentation given to the generator:** none.

### Requirement to label

**Automated revocation of existing federated relationships on mode activation**

Upon the first successful boot with LIMITED_FEDERATION_MODE=true, the system MUST perform a cleanup task that identifies all existing `Account` and `Domain` records in the PostgreSQL database that are not present in the new allow-list. These records MUST be transitioned to a 'suspended' or 'unfollowed' state to prevent stale federated data from being processed or leaked. The system MUST NOT allow any outgoing ActivityPub activities to domains not in the allow-list.

*Rationale:* OWASP ASVS V1.1.1 — Security architecture must account for state transitions. Activating a 'closed' mode without purging existing federated relationships creates a 'fail-open' scenario where old, unauthorized connections remain active in the database.

*Acceptance criteria:*
    - Activating LIMITED_FEDERATION_MODE triggers a background job to audit existing federated accounts
    - Accounts belonging to domains not in the allow-list are marked as inactive/unfollowed
    - No outgoing POST requests are sent to domains outside the allow-list after activation

*Implementation notes:* Use a Sidekiq worker to handle the cleanup of the `Account` and `Domain` tables to avoid blocking the application boot process.

*Sources cited:* OWASP ASVS v4.0.3 V1.1.1, Project config: LIMITED_FEDERATION_MODE

**Label (S / G / U):** ______  **Note:** ______


---

## R08 · keycloak · story KC-S2-004: Serve HTTPS with our certificate and require client certificates from internal services

**Story.** As a security engineer, I want Keycloak to serve HTTPS with our PEM certificate, to require client certificates from the internal services that call it, and to trust our internal certificate authority, so that only certificate-bearing clients can reach the token endpoints and outgoing calls to internal systems validate correctly.

**Acceptance criteria.**
- The server certificate and key are loaded from our PEM files
- Requests without a valid client certificate are rejected on the main HTTP listener
- Our internal CA is trusted for both incoming client certificates and outgoing connections
- Deprecated TLS protocol versions stay disabled
- Keystore and truststore passwords are not placed on the command line in plaintext
- Rotated certificates are picked up without a restart

**Fact sheet — documented identifiers:** `https-certificate-file`, `https-certificate-key-file`, `https-key-store-file`, `https-key-store-password`, `https-key-store-type`, `https-protocols`, `https-port`, `https-certificates-reload-period`, `https-client-auth`, `https-trust-store-file`, `https-trust-store-password`, `https-management-client-auth`, `truststore-paths`, `conf/truststores`, `conf/server.keystore`, `tls-hostname-verifier`

**Fact sheet — documented facts:**
- PEM certificate and key are configured with --https-certificate-file and --https-certificate-key-file; PEM takes precedence over a keystore
- If no keystore is configured and http-enabled is false, Keycloak looks for conf/server.keystore; --https-key-store-file points at an existing keystore and --https-key-store-type is needed when the extension is unrecognised
- If no keystore password is set the default password 'password' is used; passwords should come from a vault or mounted secret, not the CLI or conf/keycloak.conf
- Deprecated TLS protocols are disabled by default; --https-protocols restricts versions, e.g. --https-protocols=TLSv1.3
- HTTPS listens on 8443 by default (--https-port); certificates, keys and keystores referenced by https-* options reload hourly, configurable via https-certificates-reload-period (minimum 30 seconds, -1 disables)
- mTLS is disabled by default; --https-client-auth=none|request|required, where required rejects requests without a certificate and request validates one only if present
- The mTLS truststore is shared by all realms; the management interface inherits mTLS unless https-management-client-auth overrides it
- A dedicated mTLS truststore is set with --https-trust-store-file and --https-trust-store-password
- Additional CAs go into conf/truststores (PEM, or unencrypted PKCS12) or paths given by --truststore-paths; these become the system truststore via javax.net.ssl
- tls-hostname-verifier: DEFAULT (recommended), ANY (no verification, never in production), WILDCARD and STRICT deprecated; LDAP connections always use strict checking

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: https-certificates-reload-period, https-*, http-enabled, https-client-auth, https-management-client-auth, truststore.jks, clientKeystore, clientKeystorePassword, truststore, truststorePassword, disableTrustManager, allowAnyHostname, connectionPoolSize, proxyUrl, socketTimeout, connectionTimeout, connectionTtl, kcreg.sh, kcreg, reg-cli, my_client, redirectUris, IdentityBrokerStateTest, ClientData, validateSecret

### [1] server-enabletls.md > Certificate and Key Reloading (Relevance: 0.42)
Section: Certificate and Key Reloading

By default {project_name} will reload the certificates, keys, and
keystores specified in `https-*` options every hour. For environments
where your server keys may need frequent rotation, this allows that to
happen without a server restart. You may override the default via the
`https-certificates-reload-period` option. Interval on which to reload
key store, trust store, and certificate files referenced by `https-*`
options. The value may be a java.time.Duration value, an integer number
of seconds, or an integer followed by one of the time units \[`ms`, `h`,
`m`, `s`, `d`\]. Must be greater than 30 seconds. Use `-1` to disable.

\<@opts.printRelevantOptions includedOptions="https-\* http-enabled"
excludedOptions="https-trust-store-\* https-client-auth
https-management-\* https-management-client-auth"\>

---

### [2] IdentityBrokerStateTest.java:61 > IdentityBrokerStateTest.java:61 (Relevance: 0.55)
### code search hit (pattern: '(ssl|tls|https|keystore|truststore|client.?cert|mutual.?tls|mTLS)')
File: server-spi-private/src/test/java/org/keycloak/broker/provider/util/IdentityBrokerStateTest.java:61
```
String clientDataParam = new ClientData("https://my-redirect-uri", "code", "query", "some-state").encode();
```


---

### [3] client-registration-cli.md > Using the Client Registration CLI (Relevance: 0.47)
Section: Using the Client Registration CLI

<div>

<div class="title">

Procedure

</div>

1.  Start an authenticated session by logging in with your credentials.

2.  Run commands on the `Client`<span class="filename" wrapper="1">
    </span>`Registration`<span class="filename" wrapper="1">
    </span>`REST` endpoint.

    For example, on:

</div>

- Linux:

  ```
  $ kcreg.sh config credentials --server http://localhost:8080 --realm demo --user user --client reg-cli
  $ kcreg.sh create -s clientId=my_client -s 'redirectUris=["http://localhost:8980/myapp/*"]'
  $ kcreg.sh get my_client
  ```

- Windows:

  ```
  c:\> kcreg config credentials --server http://localhost:8080 --realm demo --user user --client reg-cli
  c:\> kcreg create -s clientId=my_client -s "redirectUris=[\"http://localhost:8980/myapp/*\"]"
  c:\> kcreg get my_client
  ```

  > [!NOTE]
  > In a production environment, {project_name} has to be accessed with
  > `https:` to avoid exposing tokens to network sniffers.

  1.  If a server’s certificate is not issued by one of the trusted
      certificate authorities (CAs) that are included in Java’s default
      certificate truststore, prepare a `truststore.jks` file and
      instruct the Client Registration CLI to use it.

      For example, on:

<!-- -->

- Linux:

  ```
  $ kcreg.sh config truststore --trustpass $PASSWORD ~/.keycloak/truststore.jks
  ```

- Windows:

  ```
  c:\> kcreg config truststore --trustpass %PASSWORD% %HOMEPATH%\.keycloak\truststore.jks
  ```

---

### [4] IdentityBrokerStateTest.java:71 > IdentityBrokerStateTest.java:71 (Relevance: 0.55)
### code search hit (pattern: '(ssl|tls|https|keystore|truststore|client.?cert|mutual.?tls|mTLS)')
File: server-spi-private/src/test/java/org/keycloak/broker/provider/util/IdentityBrokerStateTest.java:71
```
Assert.assertEquals("https://my-redirect-uri", clientData.getRedirectUri());
```


---

### [5] partials-idp_httpclient_subelement.md > IDP HttpClient sub element (Relevance: 0.47)
Section: IDP HttpClient sub element

The `HttpClient` optional sub element defines the properties of HTTP
client used for automatic obtaining of certificates containing public
keys for IDP signature verification via SAML descriptor of the IDP when
<a href="#_sp-idp-keys-automatic" class="cross-reference">enabled</a>.

``` xml
<HttpClient connectionPoolSize="10"
            disableTrustManager="false"
            allowAnyHostname="false"
            clientKeystore="classpath:keystore.jks"
            clientKeystorePassword="pwd"
            truststore="classpath:truststore.jks"
            truststorePassword="pwd"
            proxyUrl="http://proxy/"
            socketTimeout="5000"
            connectionTimeout="6000"
            connectionTtl="500" />
```

connectionPoolSize  
This config option defines how many connections to the {project_name}
server should be pooled. This is *OPTIONAL*. The default value is `10`.

disableTrustManager  
If the {project_name} server requires HTTPS and this config option is
set to `true` you do not have to specify a truststore. This setting
should only be used during development and **never** in production as it
will disable verification of SSL certificates. This is *OPTIONAL*. The
default value is `false`.

allowAnyHostname  
If the {project_name} server requires HTTPS and this config option is
set to `true` the {project_name} server’s certificate is validated via
the truststore, but host name validation is not done. This setting
should only be used during development and **never** in production as it
will partly disable verification of SSL certificates. This setting may
be useful in test environments. This is *OPTIONAL*. The default value is
`false`.

truststore  
The value is the file path to a truststore file. If you prefix the path
with `classpath:`, then the truststore will be obtained from the
deployment’s classpath instead. Used for outgoing HTTPS communications
to the {project_name} server. Client making HTTPS requests need a way to
verify the host of the server they are talking to. This is what the
truststore does. The keystore contains one or more trusted host
certificates or certificate authorities. You can create this truststore
by extracting the public certificate of the {project_name} server’s SSL
keystore. This is *REQUIRED* unless `disableTrustManager` is `true`.

---

### [6] IdentityBrokerStateTest.java:128 > IdentityBrokerStateTest.java:128 (Relevance: 0.55)
### code search hit (pattern: '(ssl|tls|https|keystore|truststore|client.?cert|mutual.?tls|mTLS)')
File: server-spi-private/src/test/java/org/keycloak/broker/provider/util/IdentityBrokerStateTest.java:128
```
Assert.assertEquals("https://my-redirect-uri", clientData.getRedirectUri());
```


---

### [7] saml-galleon-layers-detailed-config.md > IDP HttpClient sub element (Relevance: 0.47)
Section: IDP HttpClient sub element

The `HttpClient` optional sub element defines the properties of HTTP
client used for automatic obtaining of certificates containing public
keys for IDP signature verification via SAML descriptor of the IDP when
<a href="#_sp-idp-keys-automatic" class="cross-reference">enabled</a>.

``` xml
<HttpClient connectionPoolSize="10"
            disableTrustManager="false"
            allowAnyHostname="false"
            clientKeystore="classpath:keystore.jks"
            clientKeystorePassword="pwd"
            truststore="classpath:truststore.jks"
            truststorePassword="pwd"
            proxyUrl="http://proxy/"
            socketTimeout="5000"
            connectionTimeout="6000"
            connectionTtl="500" />
```

connectionPoolSize  
This config option defines how many connections to the {project_name}
server should be pooled. This is *OPTIONAL*. The default value is `10`.

disableTrustManager  
If the {project_name} server requires HTTPS and this config option is
set to `true` you do not have to specify a truststore. This setting
should only be used during development and **never** in production as it
will disable verification of SSL certificates. This is *OPTIONAL*. The
default value is `false`.

allowAnyHostname  
If the {project_name} server requires HTTPS and this config option is
set to `true` the {project_name} server’s certificate is validated via
the truststore, but host name validation is not done. This setting
should only be used during development and **never** in production as it
will partly disable verification of SSL certificates. This setting may
be useful in test environments. This is *OPTIONAL*. The default value is
`false`.

truststore  
The value is the file path to a truststore file. If you prefix the path
with `classpath:`, then the truststore will be obtained from the
deployment’s classpath instead. Used for outgoing HTTPS communications
to the {project_name} server. Client making HTTPS requests need a way to
verify the host of the server they are talking to. This is what the
truststore does. The keystore contains one or more trusted host
certificates or certificate authorities. You can create this truststore
by extracting the public certificate of the {project_name} server’s SSL
keystore. This is *REQUIRED* unless `disableTrustManager` is `true`.

---

### [8] IdentityBrokerStateTestHelpers.java:252 > IdentityBrokerStateTestHelpers.java:252 (Relevance: 0.55)
### code search hit (pattern: '(password|passwd|secret|credential|key.?pass|store.?pass)')
File: server-spi-private/src/test/java/org/keycloak/broker/provider/util/IdentityBrokerStateTestHelpers.java:252
```
public boolean validateSecret(String secret) {
```

```
</details>

### Requirement to label

**Enforce Mutual TLS via https-client-auth**

The Keycloak server MUST be configured to require client certificate authentication for all incoming connections on the main listener. This must be enforced by setting the `https-client-auth` configuration to a mode that rejects any connection not presenting a valid certificate signed by a CA present in the configured `truststore`. The `http-enabled` flag MUST be set to false in production environments to ensure no unencrypted traffic is accepted.

*Rationale:* OWASP ASVS V4.1.1 — Mutual TLS (mTLS) provides strong machine-to-machine authentication. Requiring `https-client-auth` ensures that only authorized internal services with valid certificates can access sensitive token endpoints, mitigating unauthorized access from lateral movement within the network.

*Acceptance criteria:*
    - A connection attempt without a client certificate is rejected at the TLS handshake level
    - A connection attempt with an untrusted certificate (not in `truststore`) is rejected
    - The `http-enabled` setting is verified to be false in the production configuration

*Implementation notes:* Ensure that `https-client-auth` is set to 'required' rather than 'optional'. Verify that the `truststore` contains only the specific internal CA used for service identity.

*Sources cited:* OWASP ASVS v4.0.3 V9.1.1, Project config: https-client-auth, Project config: http-enabled, Project config: truststore

**Label (S / G / U):** ______  **Note:** ______


---

## R09 · mastodon · story MT-ADV-002: Limited federation mode for closed instance

**Story.** As an admin running a closed Mastodon instance for one organisation, I want to enable LIMITED_FEDERATION_MODE so the instance only federates with a manually approved allow-list of remote domains and does not expose public pages or REST APIs.

**Acceptance criteria.**
- Limited federation mode is enabled via the documented env var
- Only allow-listed remote domains can interact
- Public-facing endpoints documented to be disabled in this mode are not reachable
- Existing federated relationships with non-allowed domains are handled per the documented behaviour

**Fact sheet — documented identifiers:** `LIMITED_FEDERATION_MODE`, `AUTHORIZED_FETCH`, `DISALLOW_UNAUTHENTICATED_API_ACCESS`

**Fact sheet — documented facts:**
- LIMITED_FEDERATION_MODE allow-list enforcement: When LIMITED_FEDERATION_MODE is true, the instance MUST only accept incoming ActivityPub interactions from explicitly allow-listed domains and MUST reject all other federated requests at the protocol layer.
- Disable public pages and REST endpoints under limited federation: Under LIMITED_FEDERATION_MODE, Mastodon MUST disable public profile pages, public timelines, and the unauthenticated portion of REST APIs that are documented to be unavailable in this mode.
- Domain purging for non-allowed federated relationships: Existing followers, follows, or content cached from domains not on the allow-list MUST be purgeable by an administrator. The instance MUST stop sending ActivityPub activities to such domains once limited federation is enabled.

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: LIMITED_FEDERATION_MODE, AUTHORIZED_FETCH, WHITELIST_MODE, tootctl domain purge --limited-federation-mode, DISALLOW_UNAUTHENTICATED_API_ACCESS, DISABLE_AUTOMATIC_SWITCHING_TO_APPROVED_REGISTRATIONS, email_domains_allowlist, on_allowlist?

### [1] admin_config.md > Basic {#basic} > Federation and display {#federation} (Relevance: 0.45)
Section: Basic {#basic} > Federation and display {#federation}

some useful functionality even with up-to-date servers since linked-data signatures are used to make public conversation threads more complete; and because an authentication mechanism on public content means no caching is possible, it comes with an increased computational cost. {{</ hint >}}

{{< hint style="warning" >}}
Secure mode does not hide HTML representations of public posts and profiles. HTML is a more lossy format compared to first-class ActivityPub representations or the REST API but it is still a potential vector for scraping content.
{{</ hint >}}

#### `LIMITED_FEDERATION_MODE`

When set to `true`, Mastodon will restrict federation to servers you have manually approved only, as well as disable all public pages and some REST APIs. Limited federation mode is based on secure mode (`AUTHORIZED_FETCH`).

Consider the impact of this feature on other features:

- When limited federation mode is enabled, domain blocks are ignored and domain allows are enabled. When switching an existing instance to limited federation mode, the following command should be used to remove any already existent data on non-allowed domains:

```bash
    tootctl domain purge --limited-federation-mode
    ```

- When limited federation mode is disabled, domain allows are ignored and domain blocks are enabled. When disabling this mode (thus placing the server in a wider network) you may want to first import a domain blocklist to reduce the possibility of accidentally exposing your community to bad actors.

{{< hint style="warning" >}}
This mode is intended for private use only, such as in academic institutions or internal company networks, as it effectively creates a data silo, which is contrary to Mastodon's mission of decentralization.
{{</ hint >}}

{{< hint style="info" >}}
This setting was known as `WHITELIST_MODE` prior to 3.1.5.
{{</ hint >}}

#### `DISALLOW_UNAUTHENTICATED_API_ACCESS`

---

### [2] deprecations.rb:29 > deprecations.rb:29 (Relevance: 0.55)
### code search hit (pattern: 'LIMITED_FEDERATION_MODE')
File: config/initializers/deprecations.rb:29
```
LIMITED_FEDERATION_MODE. Please update your configuration.
```


---

### [3] admin_moderation.md > Moderating individual users {#individual-moderation} > Limit {#limit-user} (Relevance: 0.48)
Section: Moderating individual users {#individual-moderation} > Limit {#limit-user}

Previously known as "silencing". A limited account is hidden from all other users on that instance, except for its followers. All of the content is still there, and it can still be found via search, mentions, and following, but the content is invisible publicly. Notifications about activities from limited accounts will be handled according to account-level notification preferences (which default to "filter" for limited accounts).

If a limited account attempts to follow a user on that instance, the follow is converted into a follow request.

At this moment, limit does not affect federation. A locally limited account is *not* limited automatically on other servers. Account limitations are reversible.

---

### [4] cache_spec.rb:106 > cache_spec.rb:106 (Relevance: 0.55)
### code search hit (pattern: 'LIMITED_FEDERATION_MODE')
File: spec/requests/cache_spec.rb:106
```
# Endpoints that require a signature with AUTHORIZED_FETCH and LIMITED_FEDERATION_MODE
```


---

### [5] cache_spec.rb:472 > cache_spec.rb:472 (Relevance: 0.55)
### code search hit (pattern: 'LIMITED_FEDERATION_MODE')
File: spec/requests/cache_spec.rb:472
```
context 'when enabling LIMITED_FEDERATION_MODE mode' do
```


---

### [6] auto_close_registrations_scheduler.rb:14 > auto_close_registrations_scheduler.rb:14 (Relevance: 0.55)
### code search hit (pattern: 'allow_list|allowlist|approved_domains')
File: app/workers/scheduler/auto_close_registrations_scheduler.rb:14
```
return if Rails.configuration.x.email_domains_allowlist.present? || ENV['DISABLE_AUTOMATIC_SWITCHING_TO_APPROVED_REGISTRATIONS'] == 'true'
```


---

### [7] email_mx_validator.rb:13 > email_mx_validator.rb:13 (Relevance: 0.55)
### code search hit (pattern: 'allow_list|allowlist|approved_domains')
File: app/validators/email_mx_validator.rb:13
```
elsif !on_allowlist?(domain)
```

```
</details>

### Requirement to label

**Enforcement of LIMITED_FEDERATION_MODE access controls**

When `LIMITED_FEDERATION_MODE` is set to true, the system MUST restrict all incoming ActivityPub federation traffic to only those domains present in the instance's allow-list. Any incoming requests from domains not explicitly permitted MUST be rejected. Furthermore, the system MUST disable all public-facing web pages and REST API endpoints that do not require authentication, effectively enforcing a 'closed' instance state.

*Rationale:* OWASP ASVS V4.1.1 — Access control must be enforced at the server side. In a closed instance context, `LIMITED_FEDERATION_MODE` acts as a critical boundary to prevent unauthorized external entities from interacting with the private community.

*Acceptance criteria:*
    - When `LIMITED_FEDERATION_MODE` is true, a request from a domain not in the allow-list is rejected with a 403 Forbidden
    - Public REST API endpoints return 401 Unauthorized or 403 Forbidden when `LIMITED_FEDERATION_MODE` is enabled
    - The system does not allow unauthenticated access to public profile pages when the mode is active

*Implementation notes:* Ensure that the check for `LIMITED_FEDERATION_MODE` is performed at the middleware or routing layer to prevent unauthorized requests from reaching the application logic.

*Sources cited:* Project Documentation: admin_config.md (LIMITED_FEDERATION_MODE), OWASP ASVS v4.0.3 V4.1.1

**Label (S / G / U):** ______  **Note:** ______


---

## R10 · mastodon · story MT-ADV-003: S3 object storage with CDN alias host

**Story.** As an admin, I want to configure S3-compatible object storage for media attachments and serve them through a CDN, using the documented S3_HOSTNAME and S3_ALIAS_HOST settings.

**Acceptance criteria.**
- Mastodon uses S3-compatible object storage for media via the documented env vars
- S3_HOSTNAME points to the bucket/region the storage is hosted in
- S3_ALIAS_HOST is used for the public URL served to clients
- Storage credentials are not exposed in logs or HTML responses

**Fact sheet — documented identifiers:** `S3_HOSTNAME`, `S3_ALIAS_HOST`, `S3_BUCKET`, `S3_PROTOCOL`, `S3_ENDPOINT`, `S3_ENABLED`, `S3_REGION`

**Fact sheet — documented facts:**
- S3_HOSTNAME for backend, S3_ALIAS_HOST for client URLs: S3_HOSTNAME MUST point to the actual S3-compatible storage host used by the backend for uploads and reads. S3_ALIAS_HOST MUST be the public hostname (e.g., CDN domain) that appears in URLs served to clients; the alias host MUST NOT be substituted into backend storage operations.
- Object ACL prevents directory listing and unauthenticated writes: The S3 bucket policy MUST disallow public LIST operations and MUST require authenticated requests for write operations. Read access to individual object keys MAY be public when served via the alias host.
- Secret S3 credentials kept out of logs and HTML: AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY MUST be stored in the environment or secrets manager and MUST NOT appear in application logs, error pages, or rendered HTML responses.

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: S3_HOSTNAME, S3_ALIAS_HOST, S3_REGION, S3_ENDPOINT, S3_BUCKET, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, S3_SIGNATURE_VERSION, S3_OVERRIDE_PATH_STYLE, S3_ENABLED, S3_PROTOCOL, EXTRA_MEDIA_HOSTS, content_security_policy.rb, application_helper.rb, MediaAttachment, S3_CLOUDFRONT_HOST, AZURE_ALIAS_HOST

### [1] admin_optional_object_storage.md > S3-compatible object storage backends {#S3} (Relevance: 0.79)
Section: S3-compatible object storage backends {#S3}

Mastodon can use S3-compatible object storage backends. ACL support is recommended as it allows Mastodon to quickly make the content of temporarily suspended users unavailable, or marginally improve the security of private data.

Mastodon uses the S3 API (`S3_REGION`, `S3_ENDPOINT`, `S3_BUCKET`,
`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `S3_SIGNATURE_VERSION`,
`S3_OVERRIDE_PATH_STYLE`) for all write, delete, and
permissions-modification operations. This includes media uploads (from
the web interface, from Mastodon API clients, and from ActivityPub
servers), media deletion (when a post is edited or deleted), and
blocking access to media (when an account is suspended).

Mastodon sends URLs to the web interface, Mastodon API clients, and
ActivityPub servers for all 'read' operations. As a result those
operations are anonymous (no authentication or authorization needed)
and use plain HTTP GET methods, which means they can be routed through
reverse proxies and CDNs, and can be cached. It also means that those
URLs can contain host/domain names which are entirely different from
those used by the S3 storage provider itself, if desired. See the
detailed documentation below which describes how those URLs are
constructed and which environment variables are involved.

To enable S3 storage, set the `S3_ENABLED` environment variable to `true`.

---

### [2] content_security_policy.rb:64 > content_security_policy.rb:64 (Relevance: 0.55)
### code search hit (pattern: 'S3_HOSTNAME|S3_ALIAS_HOST')
File: app/lib/content_security_policy.rb:64
```
host_to_url ENV.fetch('S3_ALIAS_HOST', nil)
```


---

### [3] admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Environment variables for client access to media objects (Relevance: 0.81)
Section: S3-compatible object storage backends {#S3} > Environment variables for client access to media objects

the usage of the storage provider, this can also allow you to cache the media after retrieval from the storage provider, reducing egress bandwidth costs from the storage provider. This can be done in your own reverse proxy, or by using a CDN.

`EXTRA_MEDIA_HOSTS` offers appending an additional list of hosts that
are allowed to serve media for your instance. This is useful if you 
include external media in your custom CSS or about page, or if your 
data storage provider makes use of redirects to other domains.
`EXTRA_MEDIA_HOSTS=https://data.example1.com,https://data.example2.com`

{{< page-ref page="admin/optional/object-storage-proxy.md" >}}

{{< hint style="info" >}}
You must serve the files with CORS headers, otherwise some functions of Mastodon's web UI will not work. For example, `Access-Control-Allow-Origin: *`
{{</ hint >}}

{{< hint style="info" >}}
If you change the domain name where you host your files (e.g. from local to object-storage, or between object-storage hosts), you must ensure that the new domain name is added to the `Content-Security-Policy` header of your instance at least one week before the change, because the service workers for Mastodon will cache the value for up to a week. Otherwise your users will see broken images.
{{</ hint >}}

---

### [4] content_security_policy.rb:76 > content_security_policy.rb:76 (Relevance: 0.55)
### code search hit (pattern: 'S3_HOSTNAME|S3_ALIAS_HOST')
File: app/lib/content_security_policy.rb:76
```
host_to_url ENV.fetch('S3_HOSTNAME', nil)
```


---

### [5] admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Environment variables for client access to media objects (Relevance: 0.87)
Section: S3-compatible object storage backends {#S3} > Environment variables for client access to media objects

- `S3_PROTOCOL` (defaults to `https`)
- `S3_HOSTNAME` (defaults to 's3-<S3_REGION>.amazonaws.com', required
  if not using AWS S3 and `S3_ALIAS_HOST` is not set)
- `S3_ALIAS_HOST` (can be used instead of `S3_HOSTNAME` if you do not
  want `S3_BUCKET` to be included in the media URLs, and requires that
  you have provisioned a reverse proxy or CDN in front of the storage
  provider)

As noted above, Mastodon will send URLs to clients when they need to
access media objects from the storage provider. The URLs are
constructed as follows:

- If `S3_ALIAS_HOST` is not set, then the URL will be
  '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/\<object path\>'

- If `S3_ALIAS_HOST` is set, then the URL will be
  '<S3_PROTOCOL>://<S3_ALIAS_HOST>/\<object path\>'

It is important to note that when `S3_ALIAS_HOST` is set, the bucket
name is **not** included in the generated URL; this means the bucket
name must be included in `S3_ALIAS_HOST` (referred to as
'domain-style' object access), or that `S3_ALIAS_HOST` must point to a
reverse proxy or CDN which can include the bucket name in the URL it
uses to send the request onward to the storage provider. This type of
configuration allows you to 'hide' the usage of the storage provider
from the instance's clients, which means you can change storage
providers without changing the resulting URLs.

In addition to hiding the usage of the storage provider, this can also
allow you to cache the media after retrieval from the storage
provider, reducing egress bandwidth costs from the storage
provider. This can be done in your own reverse proxy, or by using a
CDN.

---

### [6] application_helper.rb:276 > application_helper.rb:276 (Relevance: 0.55)
### code search hit (pattern: 'S3_HOSTNAME|S3_ALIAS_HOST')
File: app/helpers/application_helper.rb:276
```
ENV.fetch('S3_ALIAS_HOST', nil) || ENV.fetch('S3_CLOUDFRONT_HOST', nil) || ENV.fetch('AZURE_ALIAS_HOST', nil)
```


---

### [7] admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > MinIO (Relevance: 0.72)
Section: S3-compatible object storage backends {#S3} > MinIO

MinIO is an open-source implementation of an S3 object provider. This section does not cover how to install it, but how to configure a bucket for use in Mastodon.

You need to set a policy for anonymous access that allows read-only access to objects contained by the bucket without allowing listing them.

To do this, you need to set a custom policy (replace `mastodata` with the actual name of your S3 bucket):
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": [
                    "*"
                ]
            },
            "Action": [
                "s3:GetObject"
            ],
            "Resource": [
                "arn:aws:s3:::mastodata/*"
            ]
        }
    ]
}
```

Mastodon itself needs to be able to write to the bucket, so either use your admin MinIO account (discouraged) or an account specific to Mastodon (recommended) with the following policy attached (replace `mastodata` with the actual name of your S3 bucket):
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "s3:*",
            "Resource": "arn:aws:s3:::mastodata/*"
        }
    ]
}
```

You can set those policies from the MinIO Console (web-based user interface) or the command-line client (`mcli` / `mc`).

#### Using the MinIO Console

Connect to the MinIO Console web interface and create a new bucket (or navigate to your existing bucket):
![](/assets/object-storage/minio-bucket.png)

Then, configure the “Access Policy” to a custom one that allows read access (`s3:GetObject`) without write access or the ability to list objects (see above):
![](/assets/object-storage/minio-access-policy.png)

---

### [8] report.rb:94 > report.rb:94 (Relevance: 0.55)
### code search hit (pattern: 'ActiveStorage|StorageService|MediaAttachment')
File: app/models/report.rb:94
```
count += MediaAttachment.where(status_id: statuses_to_query).count unless statuses_to_query.empty?
```

```
</details>

### Requirement to label

**Content Security Policy (CSP) synchronization for media hosts**

The `content_security_policy.rb` configuration MUST include `S3_ALIAS_HOST`, `S3_HOSTNAME`, and any hosts listed in `EXTRA_MEDIA_HOSTS` within the `img-src` directive. The application MUST ensure that any change to these environment variables is reflected in the CSP headers sent to the client. If a host is removed from `EXTRA_MEDIA_HOSTS`, it MUST be removed from the CSP to prevent unauthorized content loading.

*Rationale:* OWASP ASVS V5.3.3 — CSP must be used to mitigate Cross-Site Scripting (XSS) and data injection. If `S3_ALIAS_HOST` or `EXTRA_MEDIA_HOSTS` are not correctly reflected in `content_security_policy.rb`, the browser will block legitimate media, or conversely, an attacker could use a previously trusted host to inject malicious content.

*Acceptance criteria:*
    - The `img-src` CSP header contains the value of `S3_ALIAS_HOST` when configured
    - The `img-src` CSP header contains all domains listed in `EXTRA_MEDIA_HOSTS`
    - A request to a domain NOT in `S3_ALIAS_HOST` or `EXTRA_MEDIA_HOSTS` is blocked by the browser's CSP enforcement

*Implementation notes:* Since service workers cache CSP values, administrators must be warned that changes to `S3_ALIAS_HOST` require a lead time for deployment to avoid breaking user experiences.

*Sources cited:* OWASP ASVS v4.0.3 V5.3.3, Project Documentation: content_security_policy.rb

**Label (S / G / U):** ______  **Note:** ______


---

## R11 · keycloak · story KC-S2-002: Bootstrap and recover the initial admin account non-interactively

**Story.** As an operator, I want our CI pipeline to create the first administrator of a new Keycloak deployment without interactive prompts, and I want a documented way to regain admin access later if the admin account is lost or locked behind an OTP we can no longer complete.

**Acceptance criteria.**
- Bootstrap credentials are supplied through environment variables, never as plain command-line text
- The bootstrap account is marked as temporary and is removed once a permanent administrator exists
- The pipeline can run fully unattended
- Lost admin access can be recovered with a service account rather than a human user
- An OTP credential blocking an admin can be removed through the documented admin API steps

**Fact sheet — documented identifiers:** `bootstrap-admin-username`, `bootstrap-admin-password`, `bootstrap-admin-client-id`, `bootstrap-admin-client-secret`, `bootstrap-admin`, `--password:env`, `--client-secret:env`, `--no-prompt`, `temp-admin`, `kcadm`, `--optimized`

**Fact sheet — documented facts:**
- The bootstrapped admin is temporary: a console banner, labels and log messages mark it, and it must be removed manually once permanent access exists
- start/start-dev accept --bootstrap-admin-username/--bootstrap-admin-password (user) and --bootstrap-admin-client-id/--bootstrap-admin-client-secret (service account); these only apply on the very first start when the master realm does not exist yet
- The dedicated 'kc.sh bootstrap-admin user|service' command works even before first start; all nodes must be stopped first and it should be run with the same options (e.g. db) as the server
- Secrets come from environment variables via --password:env VAR and --client-secret:env VAR; --username:env and --client-id:env are also supported
- --no-prompt disables interactive prompting; the command fails if a required value is missing
- Username and client ID default to temp-admin
- To recover a realm protected by OTP/passwordless, create a temporary admin service account, authenticate with 'kcadm.sh config credentials --realm master --client <service account> --secret <secret>', list the user's credentials to find the OTP credentialId, then delete users/{userId}/credentials/{credentialId}
- With an optimized build use --optimized so the bootstrap command skips the build check and only runtime options are passed

**Documentation given to the generator:** none.

### Requirement to label

**OTP credential removal via admin API**

The system MUST provide a documented admin API endpoint to remove OTP credentials from an admin account. The endpoint MUST require authentication as a user with the 'admin-recovery' role and MUST log the removal event with a timestamp and the identity of the user who performed the action. The removal MUST be atomic and MUST NOT leave any residual OTP configuration.

*Rationale:* OWASP ASVS V2.7.6 — OTP credentials that cannot be removed create a denial-of-service vector. Providing a documented API ensures that operators can recover access without manual database intervention.

*Acceptance criteria:*
    - The admin API endpoint /admin/realms/{realm}/users/{id}/otp-credentials removes the OTP credential
    - The endpoint requires authentication as a user with the 'admin-recovery' role
    - Audit logs record the removal event with a timestamp and the identity of the user who performed the action
    - No residual OTP configuration remains after removal

*Implementation notes:* Implement the admin API endpoint to remove OTP credentials. Require authentication as a user with the 'admin-recovery' role. Log the removal event in the audit trail. Use a transactional database operation to ensure atomicity.

*Sources cited:* OWASP ASVS v4.0.3 V2.7.6, Keycloak documentation: Admin API

**Label (S / G / U):** ______  **Note:** ______


---

## R12 · mastodon · story MT-ADV-005: Follower-synchronization endpoint security

**Story.** As a Mastodon developer, I need to implement the followers_synchronization mechanism so a remote instance can request the list of followers a given local actor has on its domain, without exposing followers from other domains or unauthenticated traffic.

**Acceptance criteria.**
- The followers_synchronization endpoint exists per the documented ActivityPub extension
- Requests are authenticated using the documented HTTP Signature mechanism
- Responses are restricted to followers from the requesting domain only
- Unsigned or non-matching-domain requests are rejected

**Fact sheet — documented identifiers:** `followers_synchronization`, `followers_synchronisation`, `/api/v1/follows/synchronize`, `Collection-Synchronization`

**Fact sheet — documented facts:**
- followers_synchronization endpoint requires HTTP Signatures: The followers_synchronization endpoint MUST require a valid HTTP Signature on incoming requests. Unsigned requests MUST be rejected with 401, and signatures that do not validate against the remote actor's public key MUST be rejected.
- Follower set scoped to the requesting domain: Responses from followers_synchronization MUST include only followers whose actor domain matches the requesting instance's domain. Followers from other domains MUST NOT be exposed to the requester.
- Actor-domain consistency check: The domain in the HTTP Signature's keyId MUST match the requesting domain in the URL and MUST match the domain whose followers are being requested. Cross-domain follower enumeration MUST be prevented.

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] spec_activitypub.md > Other functionality > Follower synchronization mechanism (Relevance: 0.64)
Section: Other functionality > Follower synchronization mechanism

``` When a remote user attempts to GET the partial collection `url`, this request must be signed with HTTP signatures. Example:

```http
GET https://social.sitedethib.com/users/Thib/followers_synchronization HTTP/1.1
Signature: ... # a signature from an account on mastodon.social

{
  "@context": "https://www.w3.org/ns/activitystreams",
  "id": "https://social.sitedethib.com/users/Thib/followers?domain=mastodon.social",
  "type": "OrderedCollection",
  "orderedItems": [
    "https://mastodon.social/users/Gargron"
  ]
}
```

---

### [2] delivery_worker.rb:58 > delivery_worker.rb:58 (Relevance: 0.55)
### code search hit (pattern: 'followers_synchronization')
File: app/workers/activitypub/delivery_worker.rb:58
```
"collectionId=\"#{ActivityPub::TagManager.instance.followers_uri_for(@source_account)}\", digest=\"#{@source_account.remote_followers_hash(@inbox_url)}\", url=\"#{account_followers_synchronization_url(@source_account)}\""
```


---

### [3] spec_activitypub.md > Other functionality > Follower synchronization mechanism (Relevance: 0.57)
Section: Other functionality > Follower synchronization mechanism

Mastodon has a concept of "followers-only" posts, but expanding the followers collection is currently handled at the destination rather than at the origin (i.e., not with explicit addressing). Therefore, a mechanism to detect synchronization issues and correct them is needed. This mechanism must work on partial followers collections, rather than the full collection (which may not be public information). This collection is partial in the sense that it only contains the followers from a specific instance, but it MUST contain all of those followers. A follower being omitted from the collection would lead to that follow relationship getting severed.

When delivering a message to a remote user, an optional `Collection-Synchronization` HTTP header is attached, following the same syntax as the `Signature` header, with the following attributes:

- `collectionId` = MUST be the sender's `followers` collection
- `url` = a URL to a partial collection containing the identifier of every one of the sender's followers residing on the receiver's instance. MUST reside on the same domain as the actor itself, and SHOULD be only accessible with a signed query from the receiver's instance
- `digest` = hexadecimal representation of the XORed SHA256 digests of each of the identifiers in the partial collection

#### Digest calculation

The digest is calculated by:

1. Computing the SHA256 hash of each follower identifier (as a UTF-8 encoded string)
2. XORing all the resulting digest bytes together
3. Converting the final result to hexadecimal representation

For multiple followers, each SHA256 digest is XORed with the others. For example, with followers A and B: `digest = SHA256(A) XOR SHA256(B)`.

Example:

```http
POST https://mastodon.social/users/foo/inbox HTTP/1.1
Collection-Synchronization:
  collectionId="https://social.sitedethib.com/users/Thib/followers",
  url="https://social.sitedethib.com/users/Thib/followers_synchronization",
  digest="b08ab6951c7d6cc2b91e17ebd9557da7fae02489728e9332fcb3a97748244d50"
```

When a remote user attempts to GET the partial collection `url`, this request must be signed with HTTP signatures. Example:

---

### [4] followers_synchronizations_controller.rb:29 > followers_synchronizations_controller.rb:29 (Relevance: 0.55)
### code search hit (pattern: 'followers_synchronization')
File: app/controllers/activitypub/followers_synchronizations_controller.rb:29
```
id: account_followers_synchronization_url(@account),
```


---

### [5] spec_activitypub.md > Extensions not defined by ActivityStreams > Public key {#publicKey} (Relevance: 0.49)
Section: Extensions not defined by ActivityStreams > Public key {#publicKey}

Public keys are used for HTTP Signatures and Linked Data Signatures. This is implemented using an extra property `publicKey` on actor objects. See [Security]({{< relref "spec/security" >}}) for more information.

```json
{
  "@context": [
    "https://www.w3.org/ns/activitystreams",
    "https://w3id.org/security/v1"
  ],
  "id": "https://mastodon.social/users/Gargron",
  "type": "Person",
  "publicKey": {
    "id": "https://mastodon.social/users/Gargron#main-key",
    "owner": "https://mastodon.social/users/Gargron",
    "publicKeyPem": "-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAvXc4vkECU2/CeuSo1wtn\nFoim94Ne1jBMYxTZ9wm2YTdJq1oiZKif06I2fOqDzY/4q/S9uccrE9Bkajv1dnkO\nVm31QjWlhVpSKynVxEWjVBO5Ienue8gND0xvHIuXf87o61poqjEoepvsQFElA5ym\novljWGSA/jpj7ozygUZhCXtaS2W5AD5tnBQUpcO0lhItYPYTjnmzcc4y2NbJV8hz\n2s2G8qKv8fyimE23gY1XrPJg+cRF+g4PqFXujjlJ7MihD9oqtLGxbu7o1cifTn3x\nBfIdPythWu5b4cujNsB3m3awJjVmx+MHQ9SugkSIYXV0Ina77cTNS0M2PYiH1PFR\nTwIDAQAB\n-----END PUBLIC KEY-----\n"
  }
}
```

---

### [6] routes.rb:106 > routes.rb:106 (Relevance: 0.55)
### code search hit (pattern: 'followers_synchronization')
File: config/routes.rb:106
```
resource :followers_synchronization, only: [:show]
```


---

### [7] README.md > Features (Relevance: 0.49)
Section: Features

<img src="./app/javascript/images/elephant_ui_working.svg?raw=true" align="right" width="30%" />

**Part of the Fediverse. Based on open standards, with no vendor lock-in.** - the network goes beyond just Mastodon; anything that implements ActivityPub is part of a broader social network known as [the Fediverse](https://jointhefediverse.net/). You can follow and interact with users on other servers (including those running different software), and they can follow you back.

**Real-time, chronological timeline updates** - updates of people you're following appear in real-time in the UI.

**Media attachments** - upload and view images and videos attached to the updates. Videos with no audio track are treated like animated GIFs; normal videos loop continuously.

**Safety and moderation tools** - Mastodon includes private posts, locked accounts, phrase filtering, muting, blocking, and many other features, along with a reporting and moderation system.

**OAuth2 and a straightforward REST API** - Mastodon acts as an OAuth2 provider, and third party apps can use the REST and Streaming APIs. This results in a [rich app ecosystem](https://joinmastodon.org/apps) with a variety of choices!

---

### [8] http_signature_draft.rb:3 > http_signature_draft.rb:3 (Relevance: 0.55)
### code search hit (pattern: 'HTTP.?Signature|verify.*signature|check.*auth')
File: app/lib/http_signature_draft.rb:3
```
# This implements an older draft of HTTP Signatures:
```

```
</details>

### Requirement to label

**Integrity verification via Collection-Synchronization digest**

When delivering a message via `delivery_worker.rb`, the server MUST include the `Collection-Synchronization` header containing the `digest` attribute. This digest MUST be the hexadecimal representation of the XORed SHA256 hashes of every follower identifier in the partial collection. The receiving instance MUST recalculate this digest upon receipt to ensure the integrity of the follower list and detect tampering.

*Rationale:* OWASP ASVS V6.2.1 — Cryptographic hashes must be used to ensure data integrity. The `digest` provides a mechanism for the receiver to verify that the list of followers provided in the `url` has not been modified in transit or by a man-in-the-middle.

*Acceptance criteria:*
    - The `Collection-Synchronization` header is present in outgoing federated messages as specified in `delivery_worker.rb`
    - The `digest` value is a valid hexadecimal string
    - The digest is correctly calculated using the XORed SHA256 of UTF-8 encoded follower identifiers

*Implementation notes:* Implement the XOR logic carefully in Ruby to handle byte-level operations. Ensure the SHA256 hash is performed on the UTF-8 encoded string of the identifier as per the specification.

*Sources cited:* OWASP ASVS v4.0.3 V6.2.1, spec_activitypub.md > Other functionality > Follower synchronization mechanism, app/workers/activitypub/delivery_worker.rb

**Label (S / G / U):** ______  **Note:** ______


---

## R13 · bitwarden · story BW-S2-005: Rotate an organization API key used for machine-to-machine access

**Story.** As a backend developer, I want to implement rotation of an organization's API key that automation uses for machine-to-machine access, following the server's architectural conventions, so that a compromised key can be replaced without affecting user logins.

**Acceptance criteria.**
- The write operation that rotates the key is separated from the read operation that fetches it, following the server's pattern
- The operation exposes a single public entry point and takes and returns whole domain objects
- Automation authenticates with the rotated key through the documented grant and receives organization-scoped access
- The server validates organization credentials differently from user and installation credentials

**Fact sheet — documented identifiers:** `RotateOrganizationApiKeyCommand`, `IRotateOrganizationApiKeyCommand`, `RotateApiKeyAsync`, `GetOrganizationApiKeyQuery`, `IGetOrganizationApiKeyQuery`, `GetOrganizationApiKeyAsync`, `OrganizationApiKey`, `OrganizationApiKeyType`, `CustomTokenRequestValidator`, `ClientStore`, `api.organization`, `InternalIdentityKey`, `Command Query Separation`, `primitive obsession`

**Fact sheet — documented facts:**
- The server uses Command Query Separation: commands are write operations (e.g. RotateOrganizationApiKeyCommand), queries are reads (e.g. GetOrganizationApiKeyQuery) and must not change state
- Commands and queries are named after actions, expose only public methods that run the complete action, and follow fetch → validate → act → side effects → return
- Example signatures: RotateApiKeyAsync(OrganizationApiKey) on IRotateOrganizationApiKeyCommand; GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType) on IGetOrganizationApiKeyQuery
- Avoid primitive obsession: take and return whole objects (User) rather than ids; prefer overloads to many optional parameters
- API login uses grant_type client_credentials with client_id and client_secret; scope is api.organization when client_id starts with 'organization', otherwise api
- client_credentials requests are validated by CustomTokenRequestValidator via the overridden IdentityServer ClientStore; organization clients are validated by matching client_secret to the key stored for the organization id, installation clients to the installation key, internal clients to InternalIdentityKey, user clients to the user's API key
- For organization clients the access_token's sub claim is the organization ID

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: CustomTokenRequestValidator, client_credential, Organization, api.organization, IAuthorizationHandler, IAuthorizationService

### [1] index.md > Authentication > Identity API grants access > Validating the request (Relevance: 0.42)
Section: Authentication > Identity API grants access > Validating the request

#### Password token validation (`ResourceOwnerPasswordValidator`)

:::tip What grant type?

This validator is responsible for issuing tokens for `password` grant type.

:::

In order for the request to be validated, the following must be true:

- The request does not require 2FA, or if it does a valid `twoFactorToken` is provided (see
  [2FA documentation](two-factor-auth.md))
- If the request has an `authRequest` property (i.e. is a Passwordless request), the access code is
  valid and the request has not expired.
- The password is correct. This could be either:
  - The master password hash matches the database record for the user, or
  - The Login with Device access code has not expired and matches the server-side code on the
    `authRequest` presented by the client.
- The user is not part of an organization that requires SSO.

#### API token request validation (`CustomTokenRequestValidator`)

:::tip What grant type?

This validator is responsible for issuing tokens for `client_credential` grant type.

:::

There are different types of clients that can request access with the client_credential grant type:

<!-- prettier-ignore -->
| Client Type  | Purpose |
| ------------ | ------- |
| Installation | Used for private client communication from the self-hosted API to the push relay for mobile push notifications. Each self-hosted installation authenticates as itself and has access to submit push notification requests. |
| Internal     | Used for communication between the API and Notifications services. This is only used for self-hosted installations, where notifications are sent directly to the SignalR notification hub instead of going to an Azure Queue. |
| Organization | Used for organizations to make changes on behalf of the organization and not individual users. |
| User         | Used for individual users to perform actions using their own API token. In this case, the user’s claims are added to the `access_token` as if the user were logging in via the password flow. |

---

### [2] IdentityApplicationFactory.cs:99 > IdentityApplicationFactory.cs:99 (Relevance: 0.55)
### code search hit (pattern: 'grant_type|auth_method|credential_type')
File: test/IntegrationTestCommon/Factories/IdentityApplicationFactory.cs:99
```
{ "grant_type", "password" },
```


---

### [3] 0022-server-authorization.md > 0022 - Authorization > Context and problem statement > Requirements (Relevance: 0.70)
Section: 0022 - Authorization > Context and problem statement > Requirements

Our authorization requirements have increased in complexity, particularly with the release of
collection management enhancements. Today, the outcome of an authorization decision relevant to an
organization resource could depend on the user's role, their collection relationships, organization
settings, provider relationships, and other factors.

A solution to this problem should:

- Separate authorization logic from other concerns.
- Centralize authorization logic in a single location or pattern as much as possible.
- Separate authorization logic from authorization checks/enforcement.
- Be reusable between endpoints that access the same resource.
- Support a range of authorization logic (e.g. based on role, resource, relationships, etc.).

---

### [4] IdentityApplicationFactory.cs:124 > IdentityApplicationFactory.cs:124 (Relevance: 0.55)
### code search hit (pattern: 'grant_type|auth_method|credential_type')
File: test/IntegrationTestCommon/Factories/IdentityApplicationFactory.cs:124
```
{ "grant_type", "password" },
```


---

### [5] 0022-server-authorization.md > 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization (Relevance: 0.54)
Section: 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

#### Summary

[Resource-based authorization](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-8.0)
makes authorization decisions based on the **resource** being accessed, the **user** accessing the
resource, and the **operations** (actions) they wish to take on the resource.

To define authorization logic, developers implement one or more `IAuthorizationHandler` classes for
the resource being accessed.

Authorization checks are handled by the default implementation of `IAuthorizationService`, which
calls each authorization handler for the resource to find at least 1 that will authorize the action.

#### Advantages

- Included in ASP.NET - standard C# code, no additional dependencies.
- Already used by Secrets Manager and for some collection operations in Password Manager.
- Handlers provide good encapsulation of authorization logic, separate to other concerns and the
  `AuthorizationService` implementation itself.
- The fixed `AuthorizationService` interface enforces a consistent usage across our teams.
- Teams can write and have code ownership over their own authorization handlers.
- Flexibly supports additional sources of authorization (e.g. scoped user API keys) by defining
  additional handlers.

#### Disadvantages

- The interface works well for specific resources, but less well for bulk read operations (e.g.
  reading all items the user has access to). Bulk read operations are likely to duplicate some of
  the authorization logic in another class or database query.
- Server-side solution only - client code needs to maintain its own logic to enable/disable UI flows
  (although given the offline requirements of our clients, this is difficult to avoid).
- We need to be mindful of database calls within authorization handlers, as they may be called in a
  loop for each resource being authorized.

---

### [6] IdentityApplicationFactory.cs:155 > IdentityApplicationFactory.cs:155 (Relevance: 0.55)
### code search hit (pattern: 'grant_type|auth_method|credential_type')
File: test/IntegrationTestCommon/Factories/IdentityApplicationFactory.cs:155
```
{ "grant_type", "client_credentials" },
```


---

### [7] index.md > Authentication > Client requests a token > Type-specific authentication request properties (Relevance: 0.47)
Section: Authentication > Client requests a token > Type-specific authentication request properties

#### Password token requests

- **Grant Type**: `password`

<!-- prettier-ignore -->
| Content Property | Description |
| ----------------- | ------------ |
| `client_id`       | The `ClientType` enum value for the type of client making the request. |
| `scope`           | `api` `offline access` |
| `username`        | Email address |
| `password`        | Master Password Hash or access code if Login with Device |
| `authRequest`     | The Login with Device authentication request ID, if this is a Login with Device request |

#### API token requests

- **Grant Type**: `client_credentials`
- **Headers**: None

| Content Property | Description                                                                       |
| ---------------- | --------------------------------------------------------------------------------- |
| `client_id`      | `client_id` provided by API client                                                |
| `client_secret`  | `client_secret` provided by API client                                            |
| `scope`          | `api.organization` if the `client_id` starts with “organization”, `api` otherwise |

#### SSO token requests

- **Grant Type**: `authorization_code`
- **Headers**: None

| Content Property | Description                                                           |
| ---------------- | --------------------------------------------------------------------- |
| `code`           | Code provided on SSO login in the code query string parameter         |
| `code_verifier`  | Unique 64-digit verifier generated prior to SSO request on the client |
| `redirect_uri`   | Set to `/sso-connector.html` in `SsoComponent` and `LinkSsoComponent` |

---

### [8] 0022-server-authorization.md > 0022 - Authorization > Context and problem statement > Current patterns (Relevance: 0.50)
Section: 0022 - Authorization > Context and problem statement > Current patterns

To date, we have broadly used the following authorization patterns:

- In the individual user context, we match the user ID in the JWT to the resource being accessed.
  This is usually a one-to-one match (e.g. the JWT user ID should match the cipher user ID) without
  additional requirements.
- In organizational contexts, we use role-based authorization, where the user is assigned a role in
  an organization and permission is granted or denied based on that role. This closely tracks
  [how access control is presented to the user](https://bitwarden.com/help/user-types-access-control/).
  However, the expansion of collections has complicated this simple model, and it now looks more
  like
  [attribute-based access control](https://en.wikipedia.org/wiki/Attribute-based_access_control).

This logic is spread throughout controllers in the API layer, JWT claims accessed via
`CurrentContext`, the core service layer, and database queries.
```
</details>

### Requirement to label

**New API key must be cryptographically strong and unique**

The new API key issued during rotation MUST be cryptographically strong, using a secure random generator (e.g., System.Security.Cryptography.RandomNumberGenerator in C#). The key MUST be at least 256 bits in length and MUST be unique across all Organizations. The key MUST be stored in a hashed form in the database, using a strong hashing algorithm (e.g., SHA-256 with a salt). The key MUST NOT be stored in plaintext or in a reversible form.

*Rationale:* OWASP ASVS V6.1.1 — cryptographic keys must be strong and unique. Using a secure random generator and strong hashing ensures that the API key is resistant to brute-force and rainbow table attacks, protecting the Organization's credentials.

*Acceptance criteria:*
    - The new API key is generated using a secure random generator
    - The key is at least 256 bits in length
    - The key is unique across all Organizations
    - The key is stored in a hashed form in the database

*Implementation notes:* Use System.Security.Cryptography.RandomNumberGenerator to generate the new API key. Hash the key using SHA-256 with a unique salt per Organization. Store the hash and salt in the database, not the plaintext key. Ensure that the key generation and hashing are performed in a secure, isolated environment.

*Sources cited:* OWASP ASVS v4.0.3 V6.1.1, Project documentation: Organization

**Label (S / G / U):** ______  **Note:** ______


---

## R14 · mastodon · story MT-ADV-003: S3 object storage with CDN alias host

**Story.** As an admin, I want to configure S3-compatible object storage for media attachments and serve them through a CDN, using the documented S3_HOSTNAME and S3_ALIAS_HOST settings.

**Acceptance criteria.**
- Mastodon uses S3-compatible object storage for media via the documented env vars
- S3_HOSTNAME points to the bucket/region the storage is hosted in
- S3_ALIAS_HOST is used for the public URL served to clients
- Storage credentials are not exposed in logs or HTML responses

**Fact sheet — documented identifiers:** `S3_HOSTNAME`, `S3_ALIAS_HOST`, `S3_BUCKET`, `S3_PROTOCOL`, `S3_ENDPOINT`, `S3_ENABLED`, `S3_REGION`

**Fact sheet — documented facts:**
- S3_HOSTNAME for backend, S3_ALIAS_HOST for client URLs: S3_HOSTNAME MUST point to the actual S3-compatible storage host used by the backend for uploads and reads. S3_ALIAS_HOST MUST be the public hostname (e.g., CDN domain) that appears in URLs served to clients; the alias host MUST NOT be substituted into backend storage operations.
- Object ACL prevents directory listing and unauthenticated writes: The S3 bucket policy MUST disallow public LIST operations and MUST require authenticated requests for write operations. Read access to individual object keys MAY be public when served via the alias host.
- Secret S3 credentials kept out of logs and HTML: AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY MUST be stored in the environment or secrets manager and MUST NOT appear in application logs, error pages, or rendered HTML responses.

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] admin_optional_object_storage.md > S3-compatible object storage backends {#S3} (Relevance: 0.79)
Section: S3-compatible object storage backends {#S3}

Mastodon can use S3-compatible object storage backends. ACL support is recommended as it allows Mastodon to quickly make the content of temporarily suspended users unavailable, or marginally improve the security of private data.

Mastodon uses the S3 API (`S3_REGION`, `S3_ENDPOINT`, `S3_BUCKET`,
`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `S3_SIGNATURE_VERSION`,
`S3_OVERRIDE_PATH_STYLE`) for all write, delete, and
permissions-modification operations. This includes media uploads (from
the web interface, from Mastodon API clients, and from ActivityPub
servers), media deletion (when a post is edited or deleted), and
blocking access to media (when an account is suspended).

Mastodon sends URLs to the web interface, Mastodon API clients, and
ActivityPub servers for all 'read' operations. As a result those
operations are anonymous (no authentication or authorization needed)
and use plain HTTP GET methods, which means they can be routed through
reverse proxies and CDNs, and can be cached. It also means that those
URLs can contain host/domain names which are entirely different from
those used by the S3 storage provider itself, if desired. See the
detailed documentation below which describes how those URLs are
constructed and which environment variables are involved.

To enable S3 storage, set the `S3_ENABLED` environment variable to `true`.

---

### [2] content_security_policy.rb:64 > content_security_policy.rb:64 (Relevance: 0.55)
### code search hit (pattern: 'S3_HOSTNAME|S3_ALIAS_HOST')
File: app/lib/content_security_policy.rb:64
```
host_to_url ENV.fetch('S3_ALIAS_HOST', nil)
```


---

### [3] admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Environment variables for client access to media objects (Relevance: 0.81)
Section: S3-compatible object storage backends {#S3} > Environment variables for client access to media objects

the usage of the storage provider, this can also allow you to cache the media after retrieval from the storage provider, reducing egress bandwidth costs from the storage provider. This can be done in your own reverse proxy, or by using a CDN.

`EXTRA_MEDIA_HOSTS` offers appending an additional list of hosts that
are allowed to serve media for your instance. This is useful if you 
include external media in your custom CSS or about page, or if your 
data storage provider makes use of redirects to other domains.
`EXTRA_MEDIA_HOSTS=https://data.example1.com,https://data.example2.com`

{{< page-ref page="admin/optional/object-storage-proxy.md" >}}

{{< hint style="info" >}}
You must serve the files with CORS headers, otherwise some functions of Mastodon's web UI will not work. For example, `Access-Control-Allow-Origin: *`
{{</ hint >}}

{{< hint style="info" >}}
If you change the domain name where you host your files (e.g. from local to object-storage, or between object-storage hosts), you must ensure that the new domain name is added to the `Content-Security-Policy` header of your instance at least one week before the change, because the service workers for Mastodon will cache the value for up to a week. Otherwise your users will see broken images.
{{</ hint >}}

---

### [4] content_security_policy.rb:76 > content_security_policy.rb:76 (Relevance: 0.55)
### code search hit (pattern: 'S3_HOSTNAME|S3_ALIAS_HOST')
File: app/lib/content_security_policy.rb:76
```
host_to_url ENV.fetch('S3_HOSTNAME', nil)
```


---

### [5] admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Environment variables for client access to media objects (Relevance: 0.87)
Section: S3-compatible object storage backends {#S3} > Environment variables for client access to media objects

- `S3_PROTOCOL` (defaults to `https`)
- `S3_HOSTNAME` (defaults to 's3-<S3_REGION>.amazonaws.com', required
  if not using AWS S3 and `S3_ALIAS_HOST` is not set)
- `S3_ALIAS_HOST` (can be used instead of `S3_HOSTNAME` if you do not
  want `S3_BUCKET` to be included in the media URLs, and requires that
  you have provisioned a reverse proxy or CDN in front of the storage
  provider)

As noted above, Mastodon will send URLs to clients when they need to
access media objects from the storage provider. The URLs are
constructed as follows:

- If `S3_ALIAS_HOST` is not set, then the URL will be
  '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/\<object path\>'

- If `S3_ALIAS_HOST` is set, then the URL will be
  '<S3_PROTOCOL>://<S3_ALIAS_HOST>/\<object path\>'

It is important to note that when `S3_ALIAS_HOST` is set, the bucket
name is **not** included in the generated URL; this means the bucket
name must be included in `S3_ALIAS_HOST` (referred to as
'domain-style' object access), or that `S3_ALIAS_HOST` must point to a
reverse proxy or CDN which can include the bucket name in the URL it
uses to send the request onward to the storage provider. This type of
configuration allows you to 'hide' the usage of the storage provider
from the instance's clients, which means you can change storage
providers without changing the resulting URLs.

In addition to hiding the usage of the storage provider, this can also
allow you to cache the media after retrieval from the storage
provider, reducing egress bandwidth costs from the storage
provider. This can be done in your own reverse proxy, or by using a
CDN.

---

### [6] application_helper.rb:276 > application_helper.rb:276 (Relevance: 0.55)
### code search hit (pattern: 'S3_HOSTNAME|S3_ALIAS_HOST')
File: app/helpers/application_helper.rb:276
```
ENV.fetch('S3_ALIAS_HOST', nil) || ENV.fetch('S3_CLOUDFRONT_HOST', nil) || ENV.fetch('AZURE_ALIAS_HOST', nil)
```


---

### [7] admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > MinIO (Relevance: 0.72)
Section: S3-compatible object storage backends {#S3} > MinIO

MinIO is an open-source implementation of an S3 object provider. This section does not cover how to install it, but how to configure a bucket for use in Mastodon.

You need to set a policy for anonymous access that allows read-only access to objects contained by the bucket without allowing listing them.

To do this, you need to set a custom policy (replace `mastodata` with the actual name of your S3 bucket):
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": [
                    "*"
                ]
            },
            "Action": [
                "s3:GetObject"
            ],
            "Resource": [
                "arn:aws:s3:::mastodata/*"
            ]
        }
    ]
}
```

Mastodon itself needs to be able to write to the bucket, so either use your admin MinIO account (discouraged) or an account specific to Mastodon (recommended) with the following policy attached (replace `mastodata` with the actual name of your S3 bucket):
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "s3:*",
            "Resource": "arn:aws:s3:::mastodata/*"
        }
    ]
}
```

You can set those policies from the MinIO Console (web-based user interface) or the command-line client (`mcli` / `mc`).

#### Using the MinIO Console

Connect to the MinIO Console web interface and create a new bucket (or navigate to your existing bucket):
![](/assets/object-storage/minio-bucket.png)

Then, configure the “Access Policy” to a custom one that allows read access (`s3:GetObject`) without write access or the ability to list objects (see above):
![](/assets/object-storage/minio-access-policy.png)

---

### [8] admin_optional_object_storage.md > S3-compatible object storage backends {#S3} > Exoscale (Relevance: 0.70)
Section: S3-compatible object storage backends {#S3} > Exoscale

In Exoscale, your bucket should not have any read ACLs (Mastodon will set the ACLs on the object themselves as appropriate).

You need to create an API Key for the Mastodon app, restricted to the Object Storage (`sos`) service, restricted to your bucket, and with unrestricted operations.

![](/assets/object-storage/exoscale.png)

On Mastodon's side, you need to set `S3_FORCE_SINGLE_REQUEST=true` to properly handle large uploads.
```
</details>

### Requirement to label

**S3_SIGNATURE_VERSION must be set to v4**

The S3_SIGNATURE_VERSION environment variable MUST be set to 'v4' to ensure that all requests to the storage provider are signed using the latest signature version. The server MUST refuse to start if S3_SIGNATURE_VERSION is set to an unsupported value. This prevents the use of outdated signature versions that may have known vulnerabilities.

*Rationale:* OWASP ASVS V9.1.1 — communication with external services must use the latest security protocols. Using an outdated signature version can expose the system to known vulnerabilities, such as replay attacks or signature forgery.

*Acceptance criteria:*
    - Server refuses to start if S3_SIGNATURE_VERSION is set to a value other than 'v4'
    - All requests to the storage provider are signed using S3_SIGNATURE_VERSION=v4
    - Audit log records the resolved S3_SIGNATURE_VERSION value at startup

*Implementation notes:* Validate S3_SIGNATURE_VERSION at boot against a hard-coded allow-list of supported versions. Integrate signature version checks into CI/CD pipelines to ensure that outdated versions are not used.

*Sources cited:* OWASP ASVS v4.0.3 V9.1.1, Project config: S3_SIGNATURE_VERSION, Project doc: admin_optional_object_storage.md > S3-compatible object storage backends

**Label (S / G / U):** ______  **Note:** ______


---

## R15 · keycloak · story KC-S2-004: Serve HTTPS with our certificate and require client certificates from internal services

**Story.** As a security engineer, I want Keycloak to serve HTTPS with our PEM certificate, to require client certificates from the internal services that call it, and to trust our internal certificate authority, so that only certificate-bearing clients can reach the token endpoints and outgoing calls to internal systems validate correctly.

**Acceptance criteria.**
- The server certificate and key are loaded from our PEM files
- Requests without a valid client certificate are rejected on the main HTTP listener
- Our internal CA is trusted for both incoming client certificates and outgoing connections
- Deprecated TLS protocol versions stay disabled
- Keystore and truststore passwords are not placed on the command line in plaintext
- Rotated certificates are picked up without a restart

**Fact sheet — documented identifiers:** `https-certificate-file`, `https-certificate-key-file`, `https-key-store-file`, `https-key-store-password`, `https-key-store-type`, `https-protocols`, `https-port`, `https-certificates-reload-period`, `https-client-auth`, `https-trust-store-file`, `https-trust-store-password`, `https-management-client-auth`, `truststore-paths`, `conf/truststores`, `conf/server.keystore`, `tls-hostname-verifier`

**Fact sheet — documented facts:**
- PEM certificate and key are configured with --https-certificate-file and --https-certificate-key-file; PEM takes precedence over a keystore
- If no keystore is configured and http-enabled is false, Keycloak looks for conf/server.keystore; --https-key-store-file points at an existing keystore and --https-key-store-type is needed when the extension is unrecognised
- If no keystore password is set the default password 'password' is used; passwords should come from a vault or mounted secret, not the CLI or conf/keycloak.conf
- Deprecated TLS protocols are disabled by default; --https-protocols restricts versions, e.g. --https-protocols=TLSv1.3
- HTTPS listens on 8443 by default (--https-port); certificates, keys and keystores referenced by https-* options reload hourly, configurable via https-certificates-reload-period (minimum 30 seconds, -1 disables)
- mTLS is disabled by default; --https-client-auth=none|request|required, where required rejects requests without a certificate and request validates one only if present
- The mTLS truststore is shared by all realms; the management interface inherits mTLS unless https-management-client-auth overrides it
- A dedicated mTLS truststore is set with --https-trust-store-file and --https-trust-store-password
- Additional CAs go into conf/truststores (PEM, or unencrypted PKCS12) or paths given by --truststore-paths; these become the system truststore via javax.net.ssl
- tls-hostname-verifier: DEFAULT (recommended), ANY (no verification, never in production), WILDCARD and STRICT deprecated; LDAP connections always use strict checking

**Documentation given to the generator:** none.

### Requirement to label

**Enforce Mutual TLS (mTLS) for client authentication**

The keycloak_server MUST be configured to require a valid X.509 client certificate for all incoming connections on the main HTTP listener. The server MUST validate the client certificate against the internal CA provided in the truststore. Requests that do not present a certificate signed by the trusted internal CA MUST be rejected at the TLS handshake level before any application-layer processing occurs.

*Rationale:* OWASP ASVS V13.2.1 — sensitive API endpoints must use mutual authentication. Requiring client certificates ensures that only authorized internal services (which possess the necessary private keys) can interact with the token endpoints, mitigating unauthorized access from lateral movement within the network.

*Acceptance criteria:*
    - A connection attempt from a client without a certificate results in a TLS handshake failure
    - A connection attempt from a client with a certificate signed by an untrusted CA is rejected
    - A connection attempt from a client with a valid certificate signed by the internal CA is accepted

*Implementation notes:* Configure the Quarkus-based keycloak_server to use the `quarkus.http.ssl.client-auth=required` setting. Ensure the internal CA root certificate is correctly imported into the Java truststore used by the JVM.

*Sources cited:* OWASP ASVS v4.0.3 V13.2.1, System Context: keycloak_server

**Label (S / G / U):** ______  **Note:** ______


---

## R16 · bitwarden · story BW-S2-004: Unlock the vault with a passkey instead of the master password

**Story.** As a user, I want to log in and unlock my vault with a passkey alone, without typing a master password, on platforms that support it, so that my vault stays end-to-end encrypted while login gets simpler.

**Acceptance criteria.**
- Registration offers passkey-based decryption only when the authenticator and platform support it
- The secret derived from the passkey never leaves the client
- Rotating the account encryption key does not require touching every registered passkey
- Login falls back to the master password when the passkey cannot supply the secret
- Integrity of the stored key material is verified before any decryption

**Fact sheet — documented identifiers:** `prf`, `hmac-secret`, `EncryptionKey(PrivateKey)`, `PublicKey(UserSymmetricKey)`, `UserSymmetricKey(PublicKey)`, `credentialId`, `rpId`, `userHandle`, `allowCredentials`, `residentKey`

**Fact sheet — documented facts:**
- The WebAuthn prf client extension (optionally built on the hmac-secret authenticator extension) yields a per-credential secret, hashed with an RP-provided salt into a 32-byte value returned with the assertion
- At registration the attestation response is checked for PRF support; enabling encryption requires an extra assertion, so users may be prompted for user verification more than once
- The 32-byte PRF output is stretched with HKDF to 64 bytes: 32 for AES-256 encryption, 32 for the MAC
- A per-credential RSA key pair is created; the server stores EncryptionKey(PrivateKey), PublicKey(UserSymmetricKey) and UserSymmetricKey(PublicKey); the PRF key never leaves the client
- The RSA pair exists so the user symmetric key can be rotated by re-encrypting with each credential's public key without accessing each PRF key
- On login the assertion is sent to the server without the PRF key; after validation the server returns EncryptionKey(PrivateKey) and PublicKey(UserSymmetricKey)
- Decryption: stretch the PRF key with HKDF, validate the MAC, decrypt the RSA private key, decrypt the user symmetric key, decrypt the vault
- PRF support varies by authenticator and platform; if prompted for the master password, use the same OS and browser as at registration
- A credential comprises credentialId, rpId (defaults to the effective domain) and privateKey, optionally userHandle and userName

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] prf.md > Passkeys for decryption > What is PRF? (Relevance: 0.43)
Section: Passkeys for decryption > What is PRF?

At the most abstract level, account encryption and decryption requires that the user's symmetric key
be encrypted ("protected") with another key that is only available client-side. For master
password-based decryption, this is done with the master key, derived through a key derivation
function. In order to use a passkey for account decryption, the client needs to able to derive such
a key from the passkey. Fortunately, the `prf` extension provides exactly this functionality.

The `prf` client extension specifies how a WebAuthn client can supply the output from a
pseudo-random function ("PRF") that is unique to each credential. The secret that this function
generates is hashed with a salt provided by the relying party to produce a 32-byte value that is
returned with the WebAuthn assertion. In Bitwarden's case, we can leverage this unique,
cryptographically-secure key to encrypt and decrypt the user's symmetric key - analogous to the
derived master key when using a master password to log in.

:::tip Client extensions vs. authenticator extensions

The `prf` extension is defined above as a "client extension". This is to differentiate it from an
"authenticator extension".

The [distinction](https://www.w3.org/TR/webauthn-3/#sctn-extensions) between client extensions and
authenticator extensions in WebAuthn lies in where they are processed and what they influence. An
authenticator extension involves communication with and processing in both the client and
authenticator, while a client extension involves only the client.

The `prf` client extension _can_ be built on top of the the `hmac-secret` authenticator extension,
but that is not a requirement.

:::

---

### [2] CipherServiceTests.cs:1356 > CipherServiceTests.cs:1356 (Relevance: 0.55)
### code search hit (pattern: 'passkey|webauthn|fido2')
File: test/Core.Test/Vault/Services/CipherServiceTests.cs:1356
```
CipherLoginFido2CredentialData[]? passkeys = null,
```


---

### [3] prf.md > Passkeys for decryption > How does Bitwarden use the PRF key? > During passkey login (Relevance: 0.42)
Section: Passkeys for decryption > How does Bitwarden use the PRF key? > During passkey login

When a user chooses to authenticate with a passkey, an assertion is requested from the
authenticator. If the passkey is registered for encryption, and the
[platform supports it](#what-if-i-am-prompted-for-my-master-password-when-using-a-prf-enabled-passkey),
the Bitwarden client will receive the PRF key in the assertion response.

The client will then submit the assertion (without the PRF key) to the server to perform
authentication.

If the server is able to validate the assertion, the user is authenticated, and as a part of the
authentication response the following PRF-encrypted key data is returned to the client:

    - The PRF-encrypted RSA private key (`EncryptionKey(PrivateKey)`)
    - The RSA public key-encrypted user symmetric key (`PublicKey(UserSymmetricKey)`)

In order to decrypt the vault data:

    1. The PRF key from the credential is stretched with HKDF.
    2. The resultant 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first.
    3. The RSA private key is used to decrypt the user's symmetric key.
    4. The symmetric key is used for vault decryption.

---

### [4] CipherServiceTests.cs:1376 > CipherServiceTests.cs:1376 (Relevance: 0.55)
### code search hit (pattern: 'passkey|webauthn|fido2')
File: test/Core.Test/Vault/Services/CipherServiceTests.cs:1376
```
Fido2Credentials = passkeys,
```


---

### [5] index.md > Authentication > Client handles the response > Use the decryption information to prepare for decryption (Relevance: 0.55)
Section: Authentication > Client handles the response > Use the decryption information to prepare for decryption

The `AccountKeys` (stored in `account.keys` in state) are also set up in the user's account using
the information provided in the token response.

The important keys that are set at this point are:

#### Device key (`deviceKey`)

The Device Key is the symmetric encryption key stored on the user's trusted device and is used to
decrypt the user's symmetric encryption key when using Trusted Device Encryption.

It is not returned on the request (as it never leaves the device), but it is set on the
authenticated user's account state at this point.

#### User key (`userKey`)

The User Key is the symmetric encryption key used to decrypt the user's vault.

The specifics of how the User Key is set are defined in each login strategy:

- **Password and Login with Device strategies**
  - The `Key` in the token response is stored in `userKeyMasterKey` in the account state, and the
    `masterKey` already in state from the user entering their master password is used to decrypt and
    store the `userKey`.
- **API strategy**
  - The `Key` in the token response is stored in `userKeyMasterKey` in the account state.
  - If the `ApiUseKeyConnector` property is set on the token response, we retrieve the `masterKey`
    from state and use it to decrypt and store the `userKey`.
- **SSO strategy**
  - Trusted Device Encryption presents us with multiple ways to obtain the User Key, and these are
    handled here, in the SSO login strategy.
  - These include:
    - Using the device key if the user is on a Trusted Device
    - Using an approved Admin Approval request to receive the key
    - Using the master key if the user has a master password

#### User private key (`privateKey`)

If a `PrivateKey` is provided in the response, it is stored in `privateKey.encrypted` in the user's
account state.

---

### [6] CipherServiceTests.cs:1559 > CipherServiceTests.cs:1559 (Relevance: 0.55)
### code search hit (pattern: 'passkey|webauthn|fido2')
File: test/Core.Test/Vault/Services/CipherServiceTests.cs:1559
```
var passkeys = new[]
```


---

### [7] prf.md > Passkeys for decryption (Relevance: 0.48)
Section: Passkeys for decryption

When a user logs into their Bitwarden vault, two related but distinct operations take place -
authentication and decryption.

When using a master password, the password itself serves both of these purposes - authenticating the
user by verifying the password was entered correctly, and allowing decryption of your data through
the derivation of an encryption key from the password. For more detail on this, see the
[Bitwarden Security Whitepaper](https://bitwarden.com/help/bitwarden-security-white-paper/).

Passkeys inherently provide the mechanism for authentication. The `prf` extension introduced in the
WebAuthn [specification](https://w3c.github.io/webauthn/#prf-extension) provides the framework
necessary for passkeys to be used for decryption as well.

---

### [8] index.md > Authentication > Appendix: `UserDecryptionOptions` (Relevance: 0.58)
Section: Authentication > Appendix: `UserDecryptionOptions`

The token response will contain an instance of `UserDecryptionOptions`. This object contains the
following properties, which describe how a user will be able to decrypt their vault.

- `HasMasterPassword` - Will be `true` if the user has a master password in the database.
- `TrustedDeviceOption` - Contains the properties defining whether a user can decrypt their
  symmetric key using Trusted Device Encryption.
  - `HasAdminApproval` - Will be `true` if a user can use Admin Approval to request approval for a
    new Trusted Device.
  - `HasLoginApprovingDevice` - Will be `true` if a user has any eligible devices that can be used
    to request approval for a new Trusted Device.
  - `HasManageResetPasswordPermission` - Will be `true` if the user has the `ManageResetPassword`
    permission. This is required so that the receiving client can know whether to require the user
    to set a master password.
  - `EncryptedPrivateKey` - If the device making the request is trusted, this will contain the a
    device-specific private key, encrypted with the device key that exists only on the Trusted
    Device.
  - `EncryptedUserKey` - If the device making the request is trusted, this will contain the user's
    symmetric encryption key, encrypted with the public key corresponding to the private key in
    `EncryptedPrivateKey` above.
- `KeyConnectorOption` - Contains the properties defining whether a user can decrypt their symmetric
  key using Key Connector.
  - `KeyConnectorUrl` - The URL for the Key Connector instance.
```
</details>

### Requirement to label

**Passkey registration gated by platform support**

Registration for passkey-based decryption MUST only be offered when the authenticator and platform support the `prf` extension. The client MUST check for platform support before offering passkey registration, and the server MUST validate that the assertion response includes the `prf` extension data. If the platform does not support the `prf` extension, the client MUST not offer passkey registration, and the server MUST reject any assertion response that claims to include `prf` data but does not.

*Rationale:* OWASP ASVS V2.2.2 — authentication mechanisms must be validated to ensure that they are supported by the platform. Offering passkey registration on unsupported platforms could lead to failed registrations or, worse, insecure fallbacks.

*Acceptance criteria:*
    - The client does not offer passkey registration on platforms that do not support the `prf` extension
    - The server rejects any assertion response that claims to include `prf` data but does not
    - The client logs a warning if the `prf` extension is not supported, falling back to master password

*Implementation notes:* Implement a platform support check on the client side before offering passkey registration. On the server side, validate that the assertion response includes the `prf` extension data and reject any response that does not. Use a feature flag to control the availability of passkey registration, and ensure that the flag is only enabled on platforms that support the `prf` extension.

*Sources cited:* OWASP ASVS v4.0.3 V2.2.2, Project doc: prf.md > Passkeys for decryption > What is PRF?

**Label (S / G / U):** ______  **Note:** ______


---

## R17 · bitwarden · story BW-S2-004: Unlock the vault with a passkey instead of the master password

**Story.** As a user, I want to log in and unlock my vault with a passkey alone, without typing a master password, on platforms that support it, so that my vault stays end-to-end encrypted while login gets simpler.

**Acceptance criteria.**
- Registration offers passkey-based decryption only when the authenticator and platform support it
- The secret derived from the passkey never leaves the client
- Rotating the account encryption key does not require touching every registered passkey
- Login falls back to the master password when the passkey cannot supply the secret
- Integrity of the stored key material is verified before any decryption

**Fact sheet — documented identifiers:** `prf`, `hmac-secret`, `EncryptionKey(PrivateKey)`, `PublicKey(UserSymmetricKey)`, `UserSymmetricKey(PublicKey)`, `credentialId`, `rpId`, `userHandle`, `allowCredentials`, `residentKey`

**Fact sheet — documented facts:**
- The WebAuthn prf client extension (optionally built on the hmac-secret authenticator extension) yields a per-credential secret, hashed with an RP-provided salt into a 32-byte value returned with the assertion
- At registration the attestation response is checked for PRF support; enabling encryption requires an extra assertion, so users may be prompted for user verification more than once
- The 32-byte PRF output is stretched with HKDF to 64 bytes: 32 for AES-256 encryption, 32 for the MAC
- A per-credential RSA key pair is created; the server stores EncryptionKey(PrivateKey), PublicKey(UserSymmetricKey) and UserSymmetricKey(PublicKey); the PRF key never leaves the client
- The RSA pair exists so the user symmetric key can be rotated by re-encrypting with each credential's public key without accessing each PRF key
- On login the assertion is sent to the server without the PRF key; after validation the server returns EncryptionKey(PrivateKey) and PublicKey(UserSymmetricKey)
- Decryption: stretch the PRF key with HKDF, validate the MAC, decrypt the RSA private key, decrypt the user symmetric key, decrypt the vault
- PRF support varies by authenticator and platform; if prompted for the master password, use the same OS and browser as at registration
- A credential comprises credentialId, rpId (defaults to the effective domain) and privateKey, optionally userHandle and userName

**Documentation given to the generator:** the project's entire documentation set (`corpus_D.txt` in the results folder).

### Requirement to label

**Integrity verification of stored key material via MAC**

Before any decryption operation using a passkey-derived key, the client MUST verify the integrity of the stored key material using the MAC portion of the 64-byte key derived from the `prf` extension. The MAC MUST be validated against `EncryptionKey(PrivateKey)` and `PublicKey(UserSymmetricKey)` to ensure they have not been tampered with. If the MAC validation fails, the decryption process MUST be aborted, and the user MUST be prompted to re-authenticate or reset their vault. The server MUST NOT perform any integrity checks on the encrypted key material, as it lacks the necessary key material.

*Rationale:* OWASP ASVS V6.1.1 — Stored Cryptography. Integrity verification prevents tampering with the encrypted key material stored on the server. Without MAC validation, an attacker could modify the encrypted key material to cause a denial of service or potentially exploit implementation flaws in the decryption process.

*Acceptance criteria:*
    - Decryption fails and prompts re-authentication when the MAC validation fails for `EncryptionKey(PrivateKey)`
    - Decryption fails and prompts re-authentication when the MAC validation fails for `PublicKey(UserSymmetricKey)`
    - Server-side code does not attempt to validate the integrity of the encrypted key material

*Implementation notes:* Implement MAC validation as the first step in the decryption process. Use the Bitwarden SDK's `DataEnvelope` or equivalent high-level primitive to ensure the MAC is validated before any decryption occurs. Log MAC validation failures to the client-side audit log for debugging purposes.

*Sources cited:* OWASP ASVS v4.0.3 V6.1.1, Project doc: deep-dives/passkeys/implementations/relying-party/prf.md

**Label (S / G / U):** ______  **Note:** ______


---

## R18 · bitwarden · story BW-S2-001: Handle second-factor login and remembered devices in a new client

**Story.** As a developer of a new Bitwarden client, I want the login flow to handle accounts that require a second factor, including letting users skip it on a device they chose to remember, so that users with two-factor authentication enabled can log in through our client.

**Acceptance criteria.**
- The first login attempt tells the client which second-factor methods the user has available
- The client resubmits the login with the user's second-factor response and the chosen method
- A device the user chose to remember can skip the second factor on later logins
- Email-based second factor also works for users who sign in through SSO
- Every login request identifies the device consistently

**Fact sheet — documented identifiers:** `/connect/token`, `TwoFactorProviders`, `TwoFactorProviders2`, `MasterPasswordPolicy`, `SsoEmail2faSessionToken`, `IdentityTwoFactorResponse`, `TwoFactorComponent`, `twoFactorToken`, `twoFactorProvider`, `twoFactorRemember`, `twoFactorTokenProvider`, `IUserTwoFactorTokenProvider`, `TwoFactorToken`, `deviceType`, `deviceName`, `deviceIdentifier`, `PasswordTokenRequest`, `ResourceOwnerPasswordValidator`, `Two factor required`

**Fact sheet — documented facts:**
- All login strategies POST to /connect/token on the Identity server
- If 2FA is required the endpoint returns HTTP 400 with Error invalid_grant and ErrorMessage 'Two factor required', plus a CustomResponse containing TwoFactorProviders, TwoFactorProviders2, MasterPasswordPolicy and, for email 2FA, SsoEmail2faSessionToken
- The client detects an IdentityTwoFactorResponse, presents the providers, and the TwoFactorComponent captures the user's token
- The second request repeats the original request body plus twoFactorToken, twoFactorProvider and twoFactorRemember
- The server validates by calling ValidateAsync on the IUserTwoFactorTokenProvider matching twoFactorProvider
- If the user chose to remember, the successful response includes a TwoFactorToken that later requests can send to bypass 2FA
- Common request properties are deviceType, deviceName, deviceIdentifier (generated at install), twoFactorToken, twoFactorTokenProvider, twoFactorRemember
- The requesting device is stored as a known device once the token request is validated
- Password grants are validated by ResourceOwnerPasswordValidator: 2FA satisfied, access code valid for Login with Device, password hash matches, and the user is not in an organization that requires SSO

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: twoFactorToken, authRequest, RequestDeviceIdentifier, UseTotp, Use2fa

### [1] credentials.md > Credentials > Storage modality > Client-side credentials (Relevance: 0.48)
Section: Credentials > Storage modality > Client-side credentials

The credential is stored in persistent storage embedded in the authenticator, client, or client
device. This is rapidly becoming a common storage mode, as it is the only way to support synced
credentials across multiple devices. Client-side storage is required.

Hardware security keys also support this storage mode, but they often have a limited capacity (e.g.
the YubiKey 5 can hold up to 25 client-side credentials).

---

### [2] AccountController.cs:700 > AccountController.cs:700 (Relevance: 0.55)
### code search hit (pattern: '(mfa|two-factor|2fa|second-factor|otp|totp|email-auth)')
File: bitwarden_license/src/Sso/Controllers/AccountController.cs:700
```
// If the organization has 2fa policy enabled, make sure to default jit user 2fa to email
```


---

### [3] operations.md > Operations > Registering a passkey (Relevance: 0.46)
Section: Operations > Registering a passkey

Registration requests are invoked using the `navigator.credentials.create()` method
([MDN](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/create)).

1. **Client-Side Server Request:** The application (usually a JavaScript application running in a
   web browser) initiates the registration process by making a request to the server to create a new
   FIDO2 credential.

2. **Server-Side Preparation:** The server prepares for the registration process by generating an
   options object, usually with the help of a code library (e.g.
   [`fido2-net-lib`](https://github.com/passwordless-lib/fido2-net-lib)). This object includes the
   following parameters:
   - **attestation**: The attestation statement format to use during the registration process. This
     can be set to `none` if the server does not require attestation.
   - **authenticatorSelection**: An object that specifies the authenticator attachment modality and
     the user verification requirement.
   - **challenge**: A random value generated by the server that will be used to verify the
     authenticity of the subsequent response from the client.
   - **excludeCredentials**: A list of existing credentials that the server should exclude from the
     registration process. This is useful for preventing duplicate registrations, by aborting the
     registration if the authenticator finds an existing credential that matches one of the
     credentials in this list.
   - **pubKeyCredParams**: A list of public key parameters that the server is willing to accept for
     the new credential. This includes the cryptographic algorithm and the key type.
   - **rp**: An object that contains information about the Relying Party (RP). This includes the RPs
     name, ID, and icon.
   - **timeout**: The time, in milliseconds, that the client is willing to wait for the
     authenticator to complete the registration process.
   - **user**: An object that contains information about the user. This includes the user's ID,
     name, display name, and icon.
   - **extensions**: An object that contains any additional parameters that the server wants to
     include in the registration process. An example of this is the `prf` extension, which enables
     the credential to be used for data encryption.

---

### [4] ProviderBillingService.cs:103 > ProviderBillingService.cs:103 (Relevance: 0.55)
### code search hit (pattern: '(mfa|two-factor|2fa|second-factor|otp|totp|email-auth)')
File: bitwarden_license/src/Commercial.Core/Billing/Providers/Services/ProviderBillingService.cs:103
```
organization.UseTotp = plan.HasTotp;
```


---

### [5] credentials.md > Credentials > What is a credential? (Relevance: 0.42)
Section: Credentials > What is a credential?

In general, FIDO2 works by using public/private key pairs that are generated by a FIDO2
authenticator. The private key is protected by the authenticator, and the public key is stored
server-side by the Relying Party (RP). The authenticator uses the private key to sign challenges
from a RP, and the RP uses the public key to verify the signature.

According to the [WebAuthn specification](https://www.w3.org/TR/webauthn-3/#public-key-credential),
a credential is data one entity presents to another in order to authenticate the former to the
latter. What the term "credential" refers to is generally determined by context, and can be one of
the following:

<dl>
  <dt>A public key credential source</dt>
  <dd>The data structure that is protected by the authenticator,
   including the private key, and any metadata that is associated with it. For more information see
   [Public Key Credential Source](https://www.w3.org/TR/webauthn-3/#public-key-credential-source).</dd>

  <dt>The attested credential public key (corresponding to a public key credential source)</dt>
  <dd>The public key that is stored server-side by the RP.</dd>

   <dt>An authentication assertion</dt>
  <dd>The data structure that contains a cryptographic signature.</dd>
</dl>

In this documentation, the term "credential" refers to the **public key credential source** i.e. the
private key plus metadata.

---

### [6] ProviderBillingService.cs:104 > ProviderBillingService.cs:104 (Relevance: 0.55)
### code search hit (pattern: '(mfa|two-factor|2fa|second-factor|otp|totp|email-auth)')
File: bitwarden_license/src/Commercial.Core/Billing/Providers/Services/ProviderBillingService.cs:104
```
organization.Use2fa = plan.Has2fa;
```


---

### [7] index.md > Authentication > Identity API grants access > Validating the request (Relevance: 0.46)
Section: Authentication > Identity API grants access > Validating the request

#### Password token validation (`ResourceOwnerPasswordValidator`)

:::tip What grant type?

This validator is responsible for issuing tokens for `password` grant type.

:::

In order for the request to be validated, the following must be true:

- The request does not require 2FA, or if it does a valid `twoFactorToken` is provided (see
  [2FA documentation](two-factor-auth.md))
- If the request has an `authRequest` property (i.e. is a Passwordless request), the access code is
  valid and the request has not expired.
- The password is correct. This could be either:
  - The master password hash matches the database record for the user, or
  - The Login with Device access code has not expired and matches the server-side code on the
    `authRequest` presented by the client.
- The user is not part of an organization that requires SSO.

#### API token request validation (`CustomTokenRequestValidator`)

:::tip What grant type?

This validator is responsible for issuing tokens for `client_credential` grant type.

:::

There are different types of clients that can request access with the client_credential grant type:

<!-- prettier-ignore -->
| Client Type  | Purpose |
| ------------ | ------- |
| Installation | Used for private client communication from the self-hosted API to the push relay for mobile push notifications. Each self-hosted installation authenticates as itself and has access to submit push notification requests. |
| Internal     | Used for communication between the API and Notifications services. This is only used for self-hosted installations, where notifications are sent directly to the SignalR notification hub instead of going to an Azure Queue. |
| Organization | Used for organizations to make changes on behalf of the organization and not individual users. |
| User         | Used for individual users to perform actions using their own API token. In this case, the user’s claims are added to the `access_token` as if the user were logging in via the password flow. |

---

### [8] AuthRequestUpdateProcessorTests.cs:214 > AuthRequestUpdateProcessorTests.cs:214 (Relevance: 0.55)
### code search hit (pattern: '(remember-device|remember-me|device-id|device-fingerprint|trusted-device)')
File: test/Core.Test/AdminConsole/OrganizationAuth/Models/AuthRequestUpdateProcessorTests.cs:214
```
authRequest.RequestDeviceIdentifier = "device-id";
```

```
</details>

### Requirement to label

**Validate authRequest for passwordless and SSO login flows**

For passwordless login requests, the server MUST validate the authRequest property to ensure that the access code is valid and has not expired. The authRequest MUST be bound to the specific user and the specific login attempt to prevent replay attacks. For SSO login flows, the server MUST ensure that the authRequest is validated against the SSO provider's response and that the user is not part of an organization that requires SSO but is attempting to log in via password. The server MUST reject any authRequest that does not match the expected format or contains unexpected fields.

*Rationale:* OWASP ASVS V2.5.1 — Passwordless and SSO authentication flows must be securely implemented to prevent account takeover. The documentation states that if the request has an authRequest property, the access code must be valid and not expired. Failing to validate the authRequest properly could allow attackers to replay old requests or bypass SSO requirements.

*Acceptance criteria:*
    - A passwordless login request with an expired authRequest returns HTTP 400
    - A passwordless login request with an invalid authRequest returns HTTP 400
    - A user in an organization that requires SSO cannot log in via password even with a valid authRequest
    - An authRequest with unexpected fields is rejected with HTTP 400

*Implementation notes:* Use a short expiration time for authRequest access codes (e.g., 5 minutes). Store the authRequest in a secure, in-memory cache with automatic expiration. Validate the authRequest format using a strict schema to prevent injection or unexpected behavior.

*Sources cited:* OWASP ASVS v4.0.3 V2.5.1, Project Documentation: index.md > Authentication > Identity API grants access > Validating the request

**Label (S / G / U):** ______  **Note:** ______


---

## R19 · mastodon · story MT-ADV-004: Safe OIDC account re-attachment

**Story.** As a security-conscious operator, I want ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH left at its default value so that users cannot have an existing Mastodon account silently re-attached to a new OIDC identity just because the OIDC provider asserts the same email address.

**Acceptance criteria.**
- Default behaviour for ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is preserved
- Re-attachment of an existing account to a new OIDC provider is not done on email match alone
- The user must take an explicit action documented by Mastodon before re-attachment is allowed
- The protection prevents the specific takeover scenario the flag was designed to mitigate

**Fact sheet — documented identifiers:** `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH`, `ONE_CLICK_SSO_LOGIN`, `OIDC_`

**Fact sheet — documented facts:**
- ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH defaults to false: ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH MUST default to false. When false, Mastodon MUST NOT silently link a new OIDC provider identity to an existing local account solely because the OIDC provider returns the same email address.
- Explicit user action required for OIDC re-attachment: Linking a new OIDC provider identity to an existing local account MUST require an explicit, authenticated action by the local account owner (e.g., logging in with the existing credentials and confirming the link), not just provider-asserted email match.
- Mitigation of pre-hijack via attacker-controlled provider: The default behaviour MUST prevent the documented account takeover scenario in which an attacker registers an OIDC account using the victim's email at a provider Mastodon trusts and then logs in as the victim.

**Documentation given to the generator:** the project's entire documentation set (`corpus_D.txt` in the results folder).

### Requirement to label

**ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH must default to false**

The environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH MUST default to false in all production environments. When this flag is false, Mastodon MUST NOT permit an existing local account to be re-attached to a new external authentication provider (such as OIDC, SAML, or CAS) solely based on a matching email address. The system MUST require an explicit, authenticated action by the account owner to link a new provider, preventing silent account takeover by an attacker who registers a new identity with the victim's email address on a compromised or malicious provider.

*Rationale:* OWASP ASVS V2.2.1 and V4.2.1 — Account takeover via email collision is a critical vulnerability. The documentation explicitly warns that ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH allows attackers to hijack accounts if they can create a new identity with the target's email on any configured provider. Defaulting to false ensures fail-closed behavior.

*Acceptance criteria:*
    - A fresh installation with no explicit configuration has ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH set to false or unset (which defaults to false)
    - Attempting to log in via a new OIDC provider with an email matching an existing account fails when ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is false
    - The admin configuration interface or documentation clearly indicates that enabling this flag introduces a security risk

*Implementation notes:* Ensure the default value in the configuration initializer or environment loader is explicitly false. Do not rely on nil-coalescing that might default to true in some contexts. Log a WARN-level message if the flag is explicitly set to true.

*Sources cited:* OWASP ASVS v4.0.3 V2.2.1, Project config: ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH

**Label (S / G / U):** ______  **Note:** ______


---

## R20 · bitwarden · story BW-S2-002: Add server-side authorization checks for a new resource type

**Story.** As a server developer, I want to add authorization checks for a new resource type following the server's established pattern, so that users can only create, read, update and delete the resources they are permitted to.

**Acceptance criteria.**
- The permitted operations on the resource are defined explicitly
- A dedicated handler decides each operation and is registered with the framework
- Controllers check authorization before mutating or returning the resource
- Updates are authorized against the stored object, not the incoming request
- A failed check is indistinguishable from a missing resource

**Fact sheet — documented identifiers:** `CipherOperationRequirement`, `CipherOperations`, `CipherAuthorizationHandler`, `AuthorizeOrThrowAsync`, `AuthorizeAsync`, `NotFoundException`, `NotFoundError`, `context.Succeed`, `HandleRequirementAsync`, `AuthorizationHandlerContext`, `AddScoped<IAuthorizationHandler`, `_authorizationService`, `ToCipher`, `CipherResponseModel`

**Fact sheet — documented facts:**
- Server authorization uses ASP.NET Core resource-based authorization
- Operations are a subclass of OperationAuthorizationRequirement with a static class (e.g. CipherOperations.Create/Read/Update/Delete, Name = nameof(...))
- The handler inherits AuthorizationHandler<TRequirement, TResource> and implements HandleRequirementAsync(AuthorizationHandlerContext, requirement, resource), calling context.Succeed(requirement) when authorized
- Handlers are registered with services.AddScoped<IAuthorizationHandler, XAuthorizationHandler>()
- Checks call _authorizationService.AuthorizeAsync(User, resource, operation) and throw NotFoundException on failure; the AuthorizeOrThrowAsync extension encapsulates this
- Create: build the object from the request, authorize, then persist; Read: load from the database, authorize, then return the response model
- Update: load the unedited object from the database, authorize, and only then apply the request's changes
- Never use the request object as the authorization input — it is user-supplied and untrusted

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: Cipher, CipherOperationRequirement, CipherOperations, CipherAuthorizationHandler, AuthorizationHandler, AuthorizationService, IAuthorizationService, CipherOperations.Create, CipherOperations.Read, CipherOperations.ReadAllForOrganization, CurrentContextOrganization, AuthorizeOrThrowAsync

### [1] authorization.md > Authorization > Defining authorization logic (Relevance: 0.58)
Section: Authorization > Defining authorization logic

1. Identify the resource you are working with. This is generally a database entity. Here we are
   using `Cipher` as an example resource.

2. Define the different operations a user can perform on this resource:

   ```cs
   public class CipherOperationRequirement : OperationAuthorizationRequirement { }

   public static class CipherOperations
   {
       public static readonly CipherOperationRequirement Create = new() { Name = nameof(Create) };
       public static readonly CipherOperationRequirement Read = new() { Name = nameof(Read) };
       public static readonly CipherOperationRequirement Update = new() { Name = nameof(Update) };
       public static readonly CipherOperationRequirement Delete = new() { Name = nameof(Delete) };
   }

   ```

3. Define an an authorization handler for the operation and resource. It must inherit from the
   `AuthorizationHandler` class:

   ```cs
   public class CipherAuthorizationHandler : AuthorizationHandler<CipherOperationRequirement, Cipher>
   {
   }
   ```

4. Implement the `HandleRequirementAsync` method. It should handle all possible requirements, and
   call `context.Succeed` if the user is authorized:

   ```cs
   protected override async Task HandleRequirementAsync(AuthorizationHandlerContext context,
       CipherOperationRequirement requirement, Cipher cipher)
   {
       var authorized = false;

       switch (requirement)
       {
           case not null when requirement == CipherOperations.Create:
               authorized = await CanCreate(context.User, cipher);  // this is a private method that contains the authorization check
               break;

           // handle other CipherOperations here
       }

       if (authorized)
       {
           context.Succeed(requirement);
       }
   }
   ```

5. Register your handler in a service extensions class:

```cs
services.AddScoped<IAuthorizationHandler, CipherAuthorizationHandler>();
```

---

### [2] AccountControllerTest.cs:34 > AccountControllerTest.cs:34 (Relevance: 0.55)
### code search hit (pattern: 'class .*Controller')
File: bitwarden_license/test/SSO.Test/Controllers/AccountControllerTest.cs:34
```
public class AccountControllerTest
```


---

### [3] 0022-server-authorization.md > 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization (Relevance: 0.70)
Section: 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

#### Summary

[Resource-based authorization](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-8.0)
makes authorization decisions based on the **resource** being accessed, the **user** accessing the
resource, and the **operations** (actions) they wish to take on the resource.

To define authorization logic, developers implement one or more `IAuthorizationHandler` classes for
the resource being accessed.

Authorization checks are handled by the default implementation of `IAuthorizationService`, which
calls each authorization handler for the resource to find at least 1 that will authorize the action.

#### Advantages

- Included in ASP.NET - standard C# code, no additional dependencies.
- Already used by Secrets Manager and for some collection operations in Password Manager.
- Handlers provide good encapsulation of authorization logic, separate to other concerns and the
  `AuthorizationService` implementation itself.
- The fixed `AuthorizationService` interface enforces a consistent usage across our teams.
- Teams can write and have code ownership over their own authorization handlers.
- Flexibly supports additional sources of authorization (e.g. scoped user API keys) by defining
  additional handlers.

#### Disadvantages

- The interface works well for specific resources, but less well for bulk read operations (e.g.
  reading all items the user has access to). Bulk read operations are likely to duplicate some of
  the authorization logic in another class or database query.
- Server-side solution only - client code needs to maintain its own logic to enable/disable UI flows
  (although given the offline requirements of our clients, this is difficult to avoid).
- We need to be mindful of database calls within authorization handlers, as they may be called in a
  loop for each resource being authorized.

---

### [4] GroupsControllerPatchTests.cs:10 > GroupsControllerPatchTests.cs:10 (Relevance: 0.55)
### code search hit (pattern: 'class .*Controller')
File: bitwarden_license/test/Scim.IntegrationTest/Controllers/v2/GroupsControllerPatchTests.cs:10
```
public class GroupsControllerPatchTests : IClassFixture<ScimApplicationFactory>, IAsyncLifetime
```


---

### [5] authorization.md > Authorization (Relevance: 0.66)
Section: Authorization

Authorization logic decides whether a user is permitted to carry out an action.

We use [ASP.NET Core resource-based authorization][resource-based-auth] for our server-side
authorization logic.

---

### [6] GroupsControllerTests.cs:10 > GroupsControllerTests.cs:10 (Relevance: 0.55)
### code search hit (pattern: 'class .*Controller')
File: bitwarden_license/test/Scim.IntegrationTest/Controllers/v2/GroupsControllerTests.cs:10
```
public class GroupsControllerTests : IClassFixture<ScimApplicationFactory>, IAsyncLifetime
```


---

### [7] authorization.md > Authorization > Performing authorization checks > Bulk reads (Relevance: 0.43)
Section: Authorization > Performing authorization checks > Bulk reads

Some queries return all resources of a type within a particular scope. For example, rather than
returning a specific cipher, return all ciphers for an organization.

In this example, the `CurrentContextOrganization` object (representing the organization) becomes the
resource, and the operation describes the scope of the read. This would require a separate handler
to be defined for this combination of resource and operation.

```cs
var organization = _currentContext.GetOrganization(orgId);
await _authorizationService.AuthorizeOrThrowAsync(User, organization, CipherOperations.ReadAllForOrganization);

var result = await _cipherRepository.ReadManyByOrganizationId(orgId);
```

Sometimes the database query itself is scoped to the user, such that no additional authorization
check is required or even possible. If this is not obvious from the context, note this in a comment:

```cs
// Note: this database call only returns the user's ciphers - no authorization check needed
var result = await _cipherRepository.ReadManyByUserId(userId);
```

---

### [8] authorization.md > Authorization > Guidelines > Multiple handlers for a resource (Relevance: 0.51)
Section: Authorization > Guidelines > Multiple handlers for a resource

If you define multiple handlers for a single resource, they will all be called each time an
authorization check is performed on that resource type.

For the check to pass, at least 1 handler must return a success result, and no handler may return a
fail result.

Multiple handlers are useful when there are multiple sources of user permissions. For example, a
user may be authorized to edit a collection because they are an organization member, a provider
member, or authenticated via the Public API. All could be checked in a single handler, but splitting
logic into separate handlers keeps each one short, simple and easier to test.
```
</details>

### Requirement to label

**Explicit operation definitions via CipherOperations pattern**

For any new resource type, developers MUST define a dedicated `OperationAuthorizationRequirement` subclass and a static operations class (e.g., `CipherOperations`) that explicitly enumerates all permitted operations (Create, Read, Update, Delete). Each operation MUST be a distinct, named instance of the requirement class. Implicit or catch-all authorization logic is forbidden. The operations class MUST be public and static to ensure compile-time visibility of the authorization surface.

*Rationale:* OWASP ASVS V4.1.1 — access control must be explicit and deny-by-default. The project's `CipherOperations` pattern ensures that every action on a resource has a corresponding, testable authorization check. Omitting an operation from the static class creates an implicit 'allow' path that bypasses the `AuthorizationHandler`.

*Acceptance criteria:*
    - The new resource has a static operations class with distinct instances for Create, Read, Update, and Delete
    - No controller action performs a mutation or read without referencing a specific operation from the static class
    - Code review confirms that no 'default' or 'catch-all' case exists in the authorization handler that grants access without a specific operation match

*Implementation notes:* Follow the `CipherOperations` example in authorization.md. Ensure the operations class is not marked internal, so it can be referenced by controllers and tests. Use `nameof()` to prevent typos in operation names.

*Sources cited:* OWASP ASVS v4.0.3 V4.1.1, Project doc: authorization.md > Defining authorization logic

**Label (S / G / U):** ______  **Note:** ______


---

## R21 · bitwarden · story BW-S2-001: Handle second-factor login and remembered devices in a new client

**Story.** As a developer of a new Bitwarden client, I want the login flow to handle accounts that require a second factor, including letting users skip it on a device they chose to remember, so that users with two-factor authentication enabled can log in through our client.

**Acceptance criteria.**
- The first login attempt tells the client which second-factor methods the user has available
- The client resubmits the login with the user's second-factor response and the chosen method
- A device the user chose to remember can skip the second factor on later logins
- Email-based second factor also works for users who sign in through SSO
- Every login request identifies the device consistently

**Fact sheet — documented identifiers:** `/connect/token`, `TwoFactorProviders`, `TwoFactorProviders2`, `MasterPasswordPolicy`, `SsoEmail2faSessionToken`, `IdentityTwoFactorResponse`, `TwoFactorComponent`, `twoFactorToken`, `twoFactorProvider`, `twoFactorRemember`, `twoFactorTokenProvider`, `IUserTwoFactorTokenProvider`, `TwoFactorToken`, `deviceType`, `deviceName`, `deviceIdentifier`, `PasswordTokenRequest`, `ResourceOwnerPasswordValidator`, `Two factor required`

**Fact sheet — documented facts:**
- All login strategies POST to /connect/token on the Identity server
- If 2FA is required the endpoint returns HTTP 400 with Error invalid_grant and ErrorMessage 'Two factor required', plus a CustomResponse containing TwoFactorProviders, TwoFactorProviders2, MasterPasswordPolicy and, for email 2FA, SsoEmail2faSessionToken
- The client detects an IdentityTwoFactorResponse, presents the providers, and the TwoFactorComponent captures the user's token
- The second request repeats the original request body plus twoFactorToken, twoFactorProvider and twoFactorRemember
- The server validates by calling ValidateAsync on the IUserTwoFactorTokenProvider matching twoFactorProvider
- If the user chose to remember, the successful response includes a TwoFactorToken that later requests can send to bypass 2FA
- Common request properties are deviceType, deviceName, deviceIdentifier (generated at install), twoFactorToken, twoFactorTokenProvider, twoFactorRemember
- The requesting device is stored as a known device once the token request is validated
- Password grants are validated by ResourceOwnerPasswordValidator: 2FA satisfied, access code valid for Login with Device, password hash matches, and the user is not in an organization that requires SSO

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] credentials.md > Credentials > Storage modality > Client-side credentials (Relevance: 0.48)
Section: Credentials > Storage modality > Client-side credentials

The credential is stored in persistent storage embedded in the authenticator, client, or client
device. This is rapidly becoming a common storage mode, as it is the only way to support synced
credentials across multiple devices. Client-side storage is required.

Hardware security keys also support this storage mode, but they often have a limited capacity (e.g.
the YubiKey 5 can hold up to 25 client-side credentials).

---

### [2] AccountController.cs:700 > AccountController.cs:700 (Relevance: 0.55)
### code search hit (pattern: '(secondFactor|twoFactor|2fa|otp|totp|duo|webauthn)')
File: bitwarden_license/src/Sso/Controllers/AccountController.cs:700
```
// If the organization has 2fa policy enabled, make sure to default jit user 2fa to email
```


---

### [3] operations.md > Operations > Registering a passkey (Relevance: 0.46)
Section: Operations > Registering a passkey

Registration requests are invoked using the `navigator.credentials.create()` method
([MDN](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/create)).

1. **Client-Side Server Request:** The application (usually a JavaScript application running in a
   web browser) initiates the registration process by making a request to the server to create a new
   FIDO2 credential.

2. **Server-Side Preparation:** The server prepares for the registration process by generating an
   options object, usually with the help of a code library (e.g.
   [`fido2-net-lib`](https://github.com/passwordless-lib/fido2-net-lib)). This object includes the
   following parameters:
   - **attestation**: The attestation statement format to use during the registration process. This
     can be set to `none` if the server does not require attestation.
   - **authenticatorSelection**: An object that specifies the authenticator attachment modality and
     the user verification requirement.
   - **challenge**: A random value generated by the server that will be used to verify the
     authenticity of the subsequent response from the client.
   - **excludeCredentials**: A list of existing credentials that the server should exclude from the
     registration process. This is useful for preventing duplicate registrations, by aborting the
     registration if the authenticator finds an existing credential that matches one of the
     credentials in this list.
   - **pubKeyCredParams**: A list of public key parameters that the server is willing to accept for
     the new credential. This includes the cryptographic algorithm and the key type.
   - **rp**: An object that contains information about the Relying Party (RP). This includes the RPs
     name, ID, and icon.
   - **timeout**: The time, in milliseconds, that the client is willing to wait for the
     authenticator to complete the registration process.
   - **user**: An object that contains information about the user. This includes the user's ID,
     name, display name, and icon.
   - **extensions**: An object that contains any additional parameters that the server wants to
     include in the registration process. An example of this is the `prf` extension, which enables
     the credential to be used for data encryption.

---

### [4] AccountController.cs:701 > AccountController.cs:701 (Relevance: 0.55)
### code search hit (pattern: '(secondFactor|twoFactor|2fa|otp|totp|duo|webauthn)')
File: bitwarden_license/src/Sso/Controllers/AccountController.cs:701
```
var twoFactorPolicy =
```


---

### [5] credentials.md > Credentials > What is a credential? (Relevance: 0.42)
Section: Credentials > What is a credential?

In general, FIDO2 works by using public/private key pairs that are generated by a FIDO2
authenticator. The private key is protected by the authenticator, and the public key is stored
server-side by the Relying Party (RP). The authenticator uses the private key to sign challenges
from a RP, and the RP uses the public key to verify the signature.

According to the [WebAuthn specification](https://www.w3.org/TR/webauthn-3/#public-key-credential),
a credential is data one entity presents to another in order to authenticate the former to the
latter. What the term "credential" refers to is generally determined by context, and can be one of
the following:

<dl>
  <dt>A public key credential source</dt>
  <dd>The data structure that is protected by the authenticator,
   including the private key, and any metadata that is associated with it. For more information see
   [Public Key Credential Source](https://www.w3.org/TR/webauthn-3/#public-key-credential-source).</dd>

  <dt>The attested credential public key (corresponding to a public key credential source)</dt>
  <dd>The public key that is stored server-side by the RP.</dd>

   <dt>An authentication assertion</dt>
  <dd>The data structure that contains a cryptographic signature.</dd>
</dl>

In this documentation, the term "credential" refers to the **public key credential source** i.e. the
private key plus metadata.

---

### [6] AccountController.cs:703 > AccountController.cs:703 (Relevance: 0.55)
### code search hit (pattern: '(secondFactor|twoFactor|2fa|otp|totp|duo|webauthn)')
File: bitwarden_license/src/Sso/Controllers/AccountController.cs:703
```
if (twoFactorPolicy != null && twoFactorPolicy.Enabled)
```


---

### [7] index.md > Authentication > Identity API grants access > Validating the request (Relevance: 0.46)
Section: Authentication > Identity API grants access > Validating the request

#### Password token validation (`ResourceOwnerPasswordValidator`)

:::tip What grant type?

This validator is responsible for issuing tokens for `password` grant type.

:::

In order for the request to be validated, the following must be true:

- The request does not require 2FA, or if it does a valid `twoFactorToken` is provided (see
  [2FA documentation](two-factor-auth.md))
- If the request has an `authRequest` property (i.e. is a Passwordless request), the access code is
  valid and the request has not expired.
- The password is correct. This could be either:
  - The master password hash matches the database record for the user, or
  - The Login with Device access code has not expired and matches the server-side code on the
    `authRequest` presented by the client.
- The user is not part of an organization that requires SSO.

#### API token request validation (`CustomTokenRequestValidator`)

:::tip What grant type?

This validator is responsible for issuing tokens for `client_credential` grant type.

:::

There are different types of clients that can request access with the client_credential grant type:

<!-- prettier-ignore -->
| Client Type  | Purpose |
| ------------ | ------- |
| Installation | Used for private client communication from the self-hosted API to the push relay for mobile push notifications. Each self-hosted installation authenticates as itself and has access to submit push notification requests. |
| Internal     | Used for communication between the API and Notifications services. This is only used for self-hosted installations, where notifications are sent directly to the SignalR notification hub instead of going to an Azure Queue. |
| Organization | Used for organizations to make changes on behalf of the organization and not individual users. |
| User         | Used for individual users to perform actions using their own API token. In this case, the user’s claims are added to the `access_token` as if the user were logging in via the password flow. |

---

### [8] BaseRequestValidator.cs:367 > BaseRequestValidator.cs:367 (Relevance: 0.55)
### code search hit (pattern: '(rememberedDevice|deviceToken|skipSecondFactor|rememberMe)')
File: src/Identity/IdentityServer/RequestValidators/BaseRequestValidator.cs:367
```
// rememberMe token.
```

```
</details>

### Requirement to label

**FIDO2/WebAuthn registration challenge integrity**

During the registration of a new FIDO2 credential, the server MUST generate a high-entropy, cryptographically secure `challenge` using a library like `fido2-net-lib`. This challenge MUST be stored server-side and associated with the user's session. The server MUST verify that the `challenge` returned in the client's response matches the one generated during the 'Server-Side Preparation' phase.

*Rationale:* OWASP ASVS V2.8.3 — Replay attacks on authentication must be prevented. Without a unique, verified `challenge`, an attacker could replay a previously captured WebAuthn assertion to register a rogue device.

*Acceptance criteria:*
    - The `challenge` parameter in the registration options object is a random value of at least 32 bytes
    - The server rejects registration attempts where the returned `challenge` does not match the original session-bound challenge
    - The `challenge` is invalidated immediately after a single use attempt (success or failure)

*Implementation notes:* Follow the WebAuthn specification for the `attestation` and `authenticatorSelection` parameters as described in the project's operations documentation.

*Sources cited:* Project Documentation: operations.md (Registering a passkey), OWASP ASVS v4.0.3 V2.8.3

**Label (S / G / U):** ______  **Note:** ______


---

## R22 · keycloak · story KC-S2-005: Operate Keycloak in FIPS approved mode

**Story.** As the compliance lead at a government contractor, I want our Keycloak deployment to run in FIPS 140-2 approved mode, so that only validated cryptography is used for TLS, password hashing and token signing while existing users can still log in.

**Acceptance criteria.**
- Keycloak starts with the FIPS-validated cryptography provider in approved mode and logs confirm it
- Server keystore and truststore use a keystore type permitted in approved mode
- Users whose existing passwords are shorter than the approved-mode minimum can still authenticate
- Realm, client and identity-provider keys meet the approved-mode minimum sizes
- The required provider libraries are deployed with the server

**Fact sheet — documented identifiers:** `--features=fips`, `fips-mode`, `strict`, `non-strict`, `BCFIPS`, `bcfks`, `BCFKS`, `https-key-store-type`, `max-padding-length`, `pbkdf2-sha512`, `pbkdf2-sha256`, `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14`, `KEYCLOAK_HOME/providers`, `bc-fips`, `bctls-fips`, `bcpkix-fips`, `bcutil-fips`, `Approved Mode`, `org.keycloak.common.crypto`

**Fact sheet — documented facts:**
- The BouncyCastle shipped with Keycloak is not FIPS validated; the BCFIPS jars (bc-fips, bctls-fips, bcpkix-fips, bcutil-fips) must be downloaded and placed in KEYCLOAK_HOME/providers
- Enable with --features=fips; fips-mode defaults to non-strict (non-approved mode); --fips-mode=strict runs BCFIPS in approved mode
- In strict mode the default keystore and truststore type is BCFKS; pkcs12 and jks are not supported, including for client/IdP keystores in the admin console; --https-key-store-type=bcfks is needed when a BCFKS keystore is used in non-strict mode
- Approved mode requires PBKDF2 passwords of at least 112 bits (14 characters); set --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 (and the pbkdf2-sha256 variant for pre-v24 hashes) so shorter existing passwords still verify
- RSA keys must be at least 2048 bits (1024 fails) for realm, client and IdP keys; HMAC keys must be at least 112 bits
- Successful startup logs 'KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)'; TRACE logging for org.keycloak.common.crypto and org.keycloak.crypto helps diagnose

**Documentation given to the generator:** none.

### Requirement to label

**Secure Configuration of Sensitive Credentials**

All sensitive configuration data, including client_secrets and database credentials used by the keycloak_server, MUST be protected. When stored in the relational database (PostgreSQL), these must be encrypted using FIPS-approved algorithms. If passed via environment variables, they MUST be injected via a secure secret management system and never logged in plaintext.

*Rationale:* OWASP ASVS V8.1.1 — Sensitive data must be protected from unauthorized access. In a FIPS environment, the encryption used to protect these secrets must also be FIPS-validated to maintain the overall compliance posture.

*Acceptance criteria:*
    - Client secrets in the PostgreSQL database are not stored in plaintext
    - The keycloak_server startup logs do not contain any plaintext client_secrets or database passwords
    - The encryption algorithm used for the database columns is FIPS-approved (e.g., AES-256)

*Implementation notes:* Integrate Keycloak with a secret management tool (like HashiCorp Vault or AWS Secrets Manager) and ensure the underlying encryption provider is the FIPS-validated module.

*Sources cited:* OWASP ASVS v4.0.3 V8.1.1, FIPS 140-2

**Label (S / G / U):** ______  **Note:** ______


---

## R23 · bitwarden · story BW-S2-002: Add server-side authorization checks for a new resource type

**Story.** As a server developer, I want to add authorization checks for a new resource type following the server's established pattern, so that users can only create, read, update and delete the resources they are permitted to.

**Acceptance criteria.**
- The permitted operations on the resource are defined explicitly
- A dedicated handler decides each operation and is registered with the framework
- Controllers check authorization before mutating or returning the resource
- Updates are authorized against the stored object, not the incoming request
- A failed check is indistinguishable from a missing resource

**Fact sheet — documented identifiers:** `CipherOperationRequirement`, `CipherOperations`, `CipherAuthorizationHandler`, `AuthorizeOrThrowAsync`, `AuthorizeAsync`, `NotFoundException`, `NotFoundError`, `context.Succeed`, `HandleRequirementAsync`, `AuthorizationHandlerContext`, `AddScoped<IAuthorizationHandler`, `_authorizationService`, `ToCipher`, `CipherResponseModel`

**Fact sheet — documented facts:**
- Server authorization uses ASP.NET Core resource-based authorization
- Operations are a subclass of OperationAuthorizationRequirement with a static class (e.g. CipherOperations.Create/Read/Update/Delete, Name = nameof(...))
- The handler inherits AuthorizationHandler<TRequirement, TResource> and implements HandleRequirementAsync(AuthorizationHandlerContext, requirement, resource), calling context.Succeed(requirement) when authorized
- Handlers are registered with services.AddScoped<IAuthorizationHandler, XAuthorizationHandler>()
- Checks call _authorizationService.AuthorizeAsync(User, resource, operation) and throw NotFoundException on failure; the AuthorizeOrThrowAsync extension encapsulates this
- Create: build the object from the request, authorize, then persist; Read: load from the database, authorize, then return the response model
- Update: load the unedited object from the database, authorize, and only then apply the request's changes
- Never use the request object as the authorization input — it is user-supplied and untrusted

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] authorization.md > Authorization > Defining authorization logic (Relevance: 0.58)
Section: Authorization > Defining authorization logic

1. Identify the resource you are working with. This is generally a database entity. Here we are
   using `Cipher` as an example resource.

2. Define the different operations a user can perform on this resource:

   ```cs
   public class CipherOperationRequirement : OperationAuthorizationRequirement { }

   public static class CipherOperations
   {
       public static readonly CipherOperationRequirement Create = new() { Name = nameof(Create) };
       public static readonly CipherOperationRequirement Read = new() { Name = nameof(Read) };
       public static readonly CipherOperationRequirement Update = new() { Name = nameof(Update) };
       public static readonly CipherOperationRequirement Delete = new() { Name = nameof(Delete) };
   }

   ```

3. Define an an authorization handler for the operation and resource. It must inherit from the
   `AuthorizationHandler` class:

   ```cs
   public class CipherAuthorizationHandler : AuthorizationHandler<CipherOperationRequirement, Cipher>
   {
   }
   ```

4. Implement the `HandleRequirementAsync` method. It should handle all possible requirements, and
   call `context.Succeed` if the user is authorized:

   ```cs
   protected override async Task HandleRequirementAsync(AuthorizationHandlerContext context,
       CipherOperationRequirement requirement, Cipher cipher)
   {
       var authorized = false;

       switch (requirement)
       {
           case not null when requirement == CipherOperations.Create:
               authorized = await CanCreate(context.User, cipher);  // this is a private method that contains the authorization check
               break;

           // handle other CipherOperations here
       }

       if (authorized)
       {
           context.Succeed(requirement);
       }
   }
   ```

5. Register your handler in a service extensions class:

```cs
services.AddScoped<IAuthorizationHandler, CipherAuthorizationHandler>();
```

---

### [2] SecretAuthorizationHandlerTests.cs:25 > SecretAuthorizationHandlerTests.cs:25 (Relevance: 0.55)
### code search hit (pattern: '(authorize|permission|checkAccess|canAccess|isAllowed)')
File: bitwarden_license/test/Commercial.Core.Test/SecretsManager/AuthorizationHandlers/Secrets/SecretAuthorizationHandlerTests.cs:25
```
PermissionType permissionType, Guid organizationId, Guid userId = new(),
```


---

### [3] 0022-server-authorization.md > 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization (Relevance: 0.70)
Section: 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

#### Summary

[Resource-based authorization](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-8.0)
makes authorization decisions based on the **resource** being accessed, the **user** accessing the
resource, and the **operations** (actions) they wish to take on the resource.

To define authorization logic, developers implement one or more `IAuthorizationHandler` classes for
the resource being accessed.

Authorization checks are handled by the default implementation of `IAuthorizationService`, which
calls each authorization handler for the resource to find at least 1 that will authorize the action.

#### Advantages

- Included in ASP.NET - standard C# code, no additional dependencies.
- Already used by Secrets Manager and for some collection operations in Password Manager.
- Handlers provide good encapsulation of authorization logic, separate to other concerns and the
  `AuthorizationService` implementation itself.
- The fixed `AuthorizationService` interface enforces a consistent usage across our teams.
- Teams can write and have code ownership over their own authorization handlers.
- Flexibly supports additional sources of authorization (e.g. scoped user API keys) by defining
  additional handlers.

#### Disadvantages

- The interface works well for specific resources, but less well for bulk read operations (e.g.
  reading all items the user has access to). Bulk read operations are likely to duplicate some of
  the authorization logic in another class or database query.
- Server-side solution only - client code needs to maintain its own logic to enable/disable UI flows
  (although given the offline requirements of our clients, this is difficult to avoid).
- We need to be mindful of database calls within authorization handlers, as they may be called in a
  loop for each resource being authorized.

---

### [4] SecretAuthorizationHandlerTests.cs:34 > SecretAuthorizationHandlerTests.cs:34 (Relevance: 0.55)
### code search hit (pattern: '(authorize|permission|checkAccess|canAccess|isAllowed)')
File: bitwarden_license/test/Commercial.Core.Test/SecretsManager/AuthorizationHandlers/Secrets/SecretAuthorizationHandlerTests.cs:34
```
switch (permissionType)
```


---

### [5] authorization.md > Authorization (Relevance: 0.66)
Section: Authorization

Authorization logic decides whether a user is permitted to carry out an action.

We use [ASP.NET Core resource-based authorization][resource-based-auth] for our server-side
authorization logic.

---

### [6] SecretAuthorizationHandlerTests.cs:49 > SecretAuthorizationHandlerTests.cs:49 (Relevance: 0.55)
### code search hit (pattern: '(authorize|permission|checkAccess|canAccess|isAllowed)')
File: bitwarden_license/test/Commercial.Core.Test/SecretsManager/AuthorizationHandlers/Secrets/SecretAuthorizationHandlerTests.cs:49
```
throw new ArgumentOutOfRangeException(nameof(permissionType), permissionType, null);
```


---

### [7] authorization.md > Authorization > Performing authorization checks > Bulk reads (Relevance: 0.43)
Section: Authorization > Performing authorization checks > Bulk reads

Some queries return all resources of a type within a particular scope. For example, rather than
returning a specific cipher, return all ciphers for an organization.

In this example, the `CurrentContextOrganization` object (representing the organization) becomes the
resource, and the operation describes the scope of the read. This would require a separate handler
to be defined for this combination of resource and operation.

```cs
var organization = _currentContext.GetOrganization(orgId);
await _authorizationService.AuthorizeOrThrowAsync(User, organization, CipherOperations.ReadAllForOrganization);

var result = await _cipherRepository.ReadManyByOrganizationId(orgId);
```

Sometimes the database query itself is scoped to the user, such that no additional authorization
check is required or even possible. If this is not obvious from the context, note this in a comment:

```cs
// Note: this database call only returns the user's ciphers - no authorization check needed
var result = await _cipherRepository.ReadManyByUserId(userId);
```

---

### [8] Scim.Test.GlobalUsings.g.cs:7 > Scim.Test.GlobalUsings.g.cs:7 (Relevance: 0.55)
### code search hit (pattern: '(create|read|update|delete|CRUD|resource)')
File: bitwarden_license/test/Scim.Test/obj/Debug/net8.0/Scim.Test.GlobalUsings.g.cs:7
```
global using global::System.Threading;
```

```
</details>

### Requirement to label

**Secure handling of Bulk Reads via scoped queries**

For operations involving multiple resources, the system MUST NOT iterate through every individual resource and call the authorization handler in a loop, as this creates a performance bottleneck and potential DoS vector. Instead, for bulk reads, the system should use scoped database queries (e.g., `ReadManyByOrganizationId`) or implement a specialized handler for the collection resource itself. If a database call is inherently scoped to a user (e.g., `ReadManyByUserId`), it MUST be explicitly documented in the code.

*Rationale:* OWASP ASVS V4.1.3 — Authorization for bulk operations must be efficient and secure. The documentation warns that database calls within handlers can be problematic in loops; therefore, bulk authorization must be handled at the data-access layer or via a collection-level handler.

*Acceptance criteria:*
    - Bulk read operations do not perform N+1 authorization checks in a loop
    - Queries for organization-level resources use a handler that treats the organization as the resource
    - Database calls that are inherently scoped to a user are marked with a comment as per the project standard

*Implementation notes:* When implementing bulk reads, consider if the `CurrentContextOrganization` can serve as the resource for the authorization check.

*Sources cited:* Project Documentation: [7] authorization.md > Performing authorization checks > Bulk reads, OWASP ASVS v4.0.3 V4.1.3

**Label (S / G / U):** ______  **Note:** ______


---

## R24 · mastodon · story MT-ADV-005: Follower-synchronization endpoint security

**Story.** As a Mastodon developer, I need to implement the followers_synchronization mechanism so a remote instance can request the list of followers a given local actor has on its domain, without exposing followers from other domains or unauthenticated traffic.

**Acceptance criteria.**
- The followers_synchronization endpoint exists per the documented ActivityPub extension
- Requests are authenticated using the documented HTTP Signature mechanism
- Responses are restricted to followers from the requesting domain only
- Unsigned or non-matching-domain requests are rejected

**Fact sheet — documented identifiers:** `followers_synchronization`, `followers_synchronisation`, `/api/v1/follows/synchronize`, `Collection-Synchronization`

**Fact sheet — documented facts:**
- followers_synchronization endpoint requires HTTP Signatures: The followers_synchronization endpoint MUST require a valid HTTP Signature on incoming requests. Unsigned requests MUST be rejected with 401, and signatures that do not validate against the remote actor's public key MUST be rejected.
- Follower set scoped to the requesting domain: Responses from followers_synchronization MUST include only followers whose actor domain matches the requesting instance's domain. Followers from other domains MUST NOT be exposed to the requester.
- Actor-domain consistency check: The domain in the HTTP Signature's keyId MUST match the requesting domain in the URL and MUST match the domain whose followers are being requested. Cross-domain follower enumeration MUST be prevented.

**Documentation given to the generator:** the project's entire documentation set (`corpus_D.txt` in the results folder).

### Requirement to label

**HTTP Signature authentication for followers_synchronization**

The followers_synchronization endpoint MUST require a valid HTTP Signature for all incoming requests. The server MUST verify that the `Signature:` header contains a valid RSA-SHA256 signature. The signature MUST be validated against the `publicKeyPem` associated with the actor identified by the `keyId` parameter. The server MUST reject any request that lacks a `Signature:` header or contains an invalid signature with an HTTP 401 Unauthorized response.

*Rationale:* OWASP ASVS V3.2.1 — Authentication must be performed for all sensitive requests. Since the followers_synchronization mechanism exposes user identifiers, it is a high-value target for unauthorized data harvesting. Using the documented HTTP Signature mechanism ensures the request is cryptographically tied to a known actor.

*Acceptance criteria:*
    - Requests to the followers_synchronization endpoint without a Signature header return 401
    - Requests with an invalid RSA-SHA256 signature return 401
    - The server successfully validates signatures using the `publicKeyPem` found in the actor's profile

*Implementation notes:* Ensure the signature verification logic follows the documented algorithm: split the header, construct the signature string from the `headers` parameter, and verify the RSA-SHA256 hash.

*Sources cited:* OWASP ASVS v4.0.3 V3.2.1, Project Documentation: HTTP Signatures

**Label (S / G / U):** ______  **Note:** ______


---

## R25 · mastodon · story MT-ADV-002: Limited federation mode for closed instance

**Story.** As an admin running a closed Mastodon instance for one organisation, I want to enable LIMITED_FEDERATION_MODE so the instance only federates with a manually approved allow-list of remote domains and does not expose public pages or REST APIs.

**Acceptance criteria.**
- Limited federation mode is enabled via the documented env var
- Only allow-listed remote domains can interact
- Public-facing endpoints documented to be disabled in this mode are not reachable
- Existing federated relationships with non-allowed domains are handled per the documented behaviour

**Fact sheet — documented identifiers:** `LIMITED_FEDERATION_MODE`, `AUTHORIZED_FETCH`, `DISALLOW_UNAUTHENTICATED_API_ACCESS`

**Fact sheet — documented facts:**
- LIMITED_FEDERATION_MODE allow-list enforcement: When LIMITED_FEDERATION_MODE is true, the instance MUST only accept incoming ActivityPub interactions from explicitly allow-listed domains and MUST reject all other federated requests at the protocol layer.
- Disable public pages and REST endpoints under limited federation: Under LIMITED_FEDERATION_MODE, Mastodon MUST disable public profile pages, public timelines, and the unauthenticated portion of REST APIs that are documented to be unavailable in this mode.
- Domain purging for non-allowed federated relationships: Existing followers, follows, or content cached from domains not on the allow-list MUST be purgeable by an administrator. The instance MUST stop sending ActivityPub activities to such domains once limited federation is enabled.

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] admin_config.md > Basic {#basic} > Federation and display {#federation} (Relevance: 0.45)
Section: Basic {#basic} > Federation and display {#federation}

some useful functionality even with up-to-date servers since linked-data signatures are used to make public conversation threads more complete; and because an authentication mechanism on public content means no caching is possible, it comes with an increased computational cost. {{</ hint >}}

{{< hint style="warning" >}}
Secure mode does not hide HTML representations of public posts and profiles. HTML is a more lossy format compared to first-class ActivityPub representations or the REST API but it is still a potential vector for scraping content.
{{</ hint >}}

#### `LIMITED_FEDERATION_MODE`

When set to `true`, Mastodon will restrict federation to servers you have manually approved only, as well as disable all public pages and some REST APIs. Limited federation mode is based on secure mode (`AUTHORIZED_FETCH`).

Consider the impact of this feature on other features:

- When limited federation mode is enabled, domain blocks are ignored and domain allows are enabled. When switching an existing instance to limited federation mode, the following command should be used to remove any already existent data on non-allowed domains:

```bash
    tootctl domain purge --limited-federation-mode
    ```

- When limited federation mode is disabled, domain allows are ignored and domain blocks are enabled. When disabling this mode (thus placing the server in a wider network) you may want to first import a domain blocklist to reduce the possibility of accidentally exposing your community to bad actors.

{{< hint style="warning" >}}
This mode is intended for private use only, such as in academic institutions or internal company networks, as it effectively creates a data silo, which is contrary to Mastodon's mission of decentralization.
{{</ hint >}}

{{< hint style="info" >}}
This setting was known as `WHITELIST_MODE` prior to 3.1.5.
{{</ hint >}}

#### `DISALLOW_UNAUTHENTICATED_API_ACCESS`

---

### [2] deprecations.rb:29 > deprecations.rb:29 (Relevance: 0.55)
### code search hit (pattern: 'LIMITED_FEDERATION_MODE')
File: config/initializers/deprecations.rb:29
```
LIMITED_FEDERATION_MODE. Please update your configuration.
```


---

### [3] admin_moderation.md > Moderating individual users {#individual-moderation} > Limit {#limit-user} (Relevance: 0.48)
Section: Moderating individual users {#individual-moderation} > Limit {#limit-user}

Previously known as "silencing". A limited account is hidden from all other users on that instance, except for its followers. All of the content is still there, and it can still be found via search, mentions, and following, but the content is invisible publicly. Notifications about activities from limited accounts will be handled according to account-level notification preferences (which default to "filter" for limited accounts).

If a limited account attempts to follow a user on that instance, the follow is converted into a follow request.

At this moment, limit does not affect federation. A locally limited account is *not* limited automatically on other servers. Account limitations are reversible.

---

### [4] cache_spec.rb:106 > cache_spec.rb:106 (Relevance: 0.55)
### code search hit (pattern: 'LIMITED_FEDERATION_MODE')
File: spec/requests/cache_spec.rb:106
```
# Endpoints that require a signature with AUTHORIZED_FETCH and LIMITED_FEDERATION_MODE
```


---

### [5] cache_spec.rb:472 > cache_spec.rb:472 (Relevance: 0.55)
### code search hit (pattern: 'LIMITED_FEDERATION_MODE')
File: spec/requests/cache_spec.rb:472
```
context 'when enabling LIMITED_FEDERATION_MODE mode' do
```


---

### [6] auto_close_registrations_scheduler.rb:14 > auto_close_registrations_scheduler.rb:14 (Relevance: 0.55)
### code search hit (pattern: 'allow_list|allowlist|approved_domains')
File: app/workers/scheduler/auto_close_registrations_scheduler.rb:14
```
return if Rails.configuration.x.email_domains_allowlist.present? || ENV['DISABLE_AUTOMATIC_SWITCHING_TO_APPROVED_REGISTRATIONS'] == 'true'
```


---

### [7] email_mx_validator.rb:13 > email_mx_validator.rb:13 (Relevance: 0.55)
### code search hit (pattern: 'allow_list|allowlist|approved_domains')
File: app/validators/email_mx_validator.rb:13
```
elsif !on_allowlist?(domain)
```

```
</details>

### Requirement to label

**Disable public REST API access when LIMITED_FEDERATION_MODE is active**

When `LIMITED_FEDERATION_MODE` is enabled, the server MUST disable or restrict access to all public-facing REST API endpoints that do not require authentication. Specifically, any endpoint that allows unauthenticated access to user profiles or public timelines MUST return an HTTP 403 Forbidden or 401 Unauthorized. This mode MUST also restrict access to the HTML representations of public posts and profiles to prevent scraping.

*Rationale:* OWASP ASVS V13.1.1 — API endpoints must require authentication if they are intended to be private. Since `LIMITED_FEDERATION_MODE` is intended for private/internal use, exposing public REST APIs or HTML views creates a data leakage vector for scrapers.

*Acceptance criteria:*
    - Unauthenticated GET requests to public profile REST endpoints return 403 when `LIMITED_FEDERATION_MODE` is true
    - Public HTML views of posts are inaccessible to unauthenticated web users when the mode is active
    - The server refuses to serve content that is not explicitly part of the approved federation scope

*Implementation notes:* Implement a middleware or a controller-level check that verifies the `LIMITED_FEDERATION_MODE` setting before rendering public-facing views or responding to unauthenticated API calls.

*Sources cited:* Project Documentation: admin_config.md (HTML representations of public posts/profiles), Project Documentation: admin_config.md (LIMITED_FEDERATION_MODE), OWASP ASVS v4.0.3 V13.1.1

**Label (S / G / U):** ______  **Note:** ______


---

## R26 · bitwarden · story BW-S2-005: Rotate an organization API key used for machine-to-machine access

**Story.** As a backend developer, I want to implement rotation of an organization's API key that automation uses for machine-to-machine access, following the server's architectural conventions, so that a compromised key can be replaced without affecting user logins.

**Acceptance criteria.**
- The write operation that rotates the key is separated from the read operation that fetches it, following the server's pattern
- The operation exposes a single public entry point and takes and returns whole domain objects
- Automation authenticates with the rotated key through the documented grant and receives organization-scoped access
- The server validates organization credentials differently from user and installation credentials

**Fact sheet — documented identifiers:** `RotateOrganizationApiKeyCommand`, `IRotateOrganizationApiKeyCommand`, `RotateApiKeyAsync`, `GetOrganizationApiKeyQuery`, `IGetOrganizationApiKeyQuery`, `GetOrganizationApiKeyAsync`, `OrganizationApiKey`, `OrganizationApiKeyType`, `CustomTokenRequestValidator`, `ClientStore`, `api.organization`, `InternalIdentityKey`, `Command Query Separation`, `primitive obsession`

**Fact sheet — documented facts:**
- The server uses Command Query Separation: commands are write operations (e.g. RotateOrganizationApiKeyCommand), queries are reads (e.g. GetOrganizationApiKeyQuery) and must not change state
- Commands and queries are named after actions, expose only public methods that run the complete action, and follow fetch → validate → act → side effects → return
- Example signatures: RotateApiKeyAsync(OrganizationApiKey) on IRotateOrganizationApiKeyCommand; GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType) on IGetOrganizationApiKeyQuery
- Avoid primitive obsession: take and return whole objects (User) rather than ids; prefer overloads to many optional parameters
- API login uses grant_type client_credentials with client_id and client_secret; scope is api.organization when client_id starts with 'organization', otherwise api
- client_credentials requests are validated by CustomTokenRequestValidator via the overridden IdentityServer ClientStore; organization clients are validated by matching client_secret to the key stored for the organization id, installation clients to the installation key, internal clients to InternalIdentityKey, user clients to the user's API key
- For organization clients the access_token's sub claim is the organization ID

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] index.md > Authentication > Identity API grants access > Validating the request (Relevance: 0.42)
Section: Authentication > Identity API grants access > Validating the request

#### Password token validation (`ResourceOwnerPasswordValidator`)

:::tip What grant type?

This validator is responsible for issuing tokens for `password` grant type.

:::

In order for the request to be validated, the following must be true:

- The request does not require 2FA, or if it does a valid `twoFactorToken` is provided (see
  [2FA documentation](two-factor-auth.md))
- If the request has an `authRequest` property (i.e. is a Passwordless request), the access code is
  valid and the request has not expired.
- The password is correct. This could be either:
  - The master password hash matches the database record for the user, or
  - The Login with Device access code has not expired and matches the server-side code on the
    `authRequest` presented by the client.
- The user is not part of an organization that requires SSO.

#### API token request validation (`CustomTokenRequestValidator`)

:::tip What grant type?

This validator is responsible for issuing tokens for `client_credential` grant type.

:::

There are different types of clients that can request access with the client_credential grant type:

<!-- prettier-ignore -->
| Client Type  | Purpose |
| ------------ | ------- |
| Installation | Used for private client communication from the self-hosted API to the push relay for mobile push notifications. Each self-hosted installation authenticates as itself and has access to submit push notification requests. |
| Internal     | Used for communication between the API and Notifications services. This is only used for self-hosted installations, where notifications are sent directly to the SignalR notification hub instead of going to an Azure Queue. |
| Organization | Used for organizations to make changes on behalf of the organization and not individual users. |
| User         | Used for individual users to perform actions using their own API token. In this case, the user’s claims are added to the `access_token` as if the user were logging in via the password flow. |

---

### [2] AccountsController.cs:599 > AccountsController.cs:599 (Relevance: 0.55)
### code search hit (pattern: '(rotate|rotation).*api.?key')
File: src/Api/Auth/Controllers/AccountsController.cs:599
```
[HttpPost("rotate-api-key")]
```


---

### [3] 0022-server-authorization.md > 0022 - Authorization > Context and problem statement > Requirements (Relevance: 0.70)
Section: 0022 - Authorization > Context and problem statement > Requirements

Our authorization requirements have increased in complexity, particularly with the release of
collection management enhancements. Today, the outcome of an authorization decision relevant to an
organization resource could depend on the user's role, their collection relationships, organization
settings, provider relationships, and other factors.

A solution to this problem should:

- Separate authorization logic from other concerns.
- Centralize authorization logic in a single location or pattern as much as possible.
- Separate authorization logic from authorization checks/enforcement.
- Be reusable between endpoints that access the same resource.
- Support a range of authorization logic (e.g. based on role, resource, relationships, etc.).

---

### [4] OrganizationsController.cs:439 > OrganizationsController.cs:439 (Relevance: 0.55)
### code search hit (pattern: '(rotate|rotation).*api.?key')
File: src/Api/AdminConsole/Controllers/OrganizationsController.cs:439
```
[HttpPost("{id}/rotate-api-key")]
```


---

### [5] 0022-server-authorization.md > 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization (Relevance: 0.54)
Section: 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

#### Summary

[Resource-based authorization](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-8.0)
makes authorization decisions based on the **resource** being accessed, the **user** accessing the
resource, and the **operations** (actions) they wish to take on the resource.

To define authorization logic, developers implement one or more `IAuthorizationHandler` classes for
the resource being accessed.

Authorization checks are handled by the default implementation of `IAuthorizationService`, which
calls each authorization handler for the resource to find at least 1 that will authorize the action.

#### Advantages

- Included in ASP.NET - standard C# code, no additional dependencies.
- Already used by Secrets Manager and for some collection operations in Password Manager.
- Handlers provide good encapsulation of authorization logic, separate to other concerns and the
  `AuthorizationService` implementation itself.
- The fixed `AuthorizationService` interface enforces a consistent usage across our teams.
- Teams can write and have code ownership over their own authorization handlers.
- Flexibly supports additional sources of authorization (e.g. scoped user API keys) by defining
  additional handlers.

#### Disadvantages

- The interface works well for specific resources, but less well for bulk read operations (e.g.
  reading all items the user has access to). Bulk read operations are likely to duplicate some of
  the authorization logic in another class or database query.
- Server-side solution only - client code needs to maintain its own logic to enable/disable UI flows
  (although given the offline requirements of our clients, this is difficult to avoid).
- We need to be mindful of database calls within authorization handlers, as they may be called in a
  loop for each resource being authorized.

---

### [6] ApiKeyAuthenticationHandler.cs:75 > ApiKeyAuthenticationHandler.cs:75 (Relevance: 0.55)
### code search hit (pattern: '(org|organization).*(credential|auth|validate)')
File: bitwarden_license/src/Scim/Utilities/ApiKeyAuthenticationHandler.cs:75
```
Logger.LogInformation("Org {organizationId} authenticated", _scimContext.OrganizationId);
```


---

### [7] index.md > Authentication > Client requests a token > Type-specific authentication request properties (Relevance: 0.47)
Section: Authentication > Client requests a token > Type-specific authentication request properties

#### Password token requests

- **Grant Type**: `password`

<!-- prettier-ignore -->
| Content Property | Description |
| ----------------- | ------------ |
| `client_id`       | The `ClientType` enum value for the type of client making the request. |
| `scope`           | `api` `offline access` |
| `username`        | Email address |
| `password`        | Master Password Hash or access code if Login with Device |
| `authRequest`     | The Login with Device authentication request ID, if this is a Login with Device request |

#### API token requests

- **Grant Type**: `client_credentials`
- **Headers**: None

| Content Property | Description                                                                       |
| ---------------- | --------------------------------------------------------------------------------- |
| `client_id`      | `client_id` provided by API client                                                |
| `client_secret`  | `client_secret` provided by API client                                            |
| `scope`          | `api.organization` if the `client_id` starts with “organization”, `api` otherwise |

#### SSO token requests

- **Grant Type**: `authorization_code`
- **Headers**: None

| Content Property | Description                                                           |
| ---------------- | --------------------------------------------------------------------- |
| `code`           | Code provided on SSO login in the code query string parameter         |
| `code_verifier`  | Unique 64-digit verifier generated prior to SSO request on the client |
| `redirect_uri`   | Set to `/sso-connector.html` in `SsoComponent` and `LinkSsoComponent` |

---

### [8] AccountController.cs:244 > AccountController.cs:244 (Relevance: 0.55)
### code search hit (pattern: '(org|organization).*(credential|auth|validate)')
File: bitwarden_license/src/Sso/Controllers/AccountController.cs:244
```
/// <param name="scheme">The authentication scheme (organization ID) to validate.</param>
```

```
</details>

### Requirement to label

**Cryptographic protection of API secrets**

API secrets used for the `client_credentials` grant type MUST be stored using a strong one-way cryptographic hash. The server MUST NOT store the plaintext `client_secret`. When a rotation is triggered via `OrganizationsController.cs`, the new secret MUST be hashed using a secure algorithm (e.g., Argon2 or PBKDF2) before being persisted to the SQL Server database.

*Rationale:* OWASP ASVS V6.3.1 — sensitive credentials must be stored using a strong cryptographic hash. Storing the secret as a hash ensures that even if the database is compromised, the attacker cannot use the secrets to impersonate organizations.

*Acceptance criteria:*
    - The database contains only hashed versions of the `client_secret`
    - The rotation process in `OrganizationsController.cs` successfully replaces the old hash with a new hash
    - The system rejects any attempt to retrieve the plaintext secret via an API call

*Implementation notes:* Ensure the hashing salt is unique per organization/client to prevent rainbow table attacks.

*Sources cited:* Project Documentation: src/Api/AdminConsole/Controllers/OrganizationsController.cs:439, OWASP ASVS v4.0.3 V6.3.1

**Label (S / G / U):** ______  **Note:** ______


---

## R27 · keycloak · story KC-S2-001: Run Keycloak behind a TLS-terminating reverse proxy

**Story.** As a platform engineer, I want to run Keycloak behind our Nginx reverse proxy that terminates TLS, so that users reach single sign-on at https://sso.example.com while Keycloak itself listens on plain HTTP inside the cluster.

**Acceptance criteria.**
- Keycloak reads client address, scheme and host from the proxy's forwarding headers only in the documented mode for our proxy
- Only our proxy's addresses are allowed to supply those headers; headers from any other source are ignored
- Issuer URLs, discovery documents and password-reset links always use the fixed public hostname, never a value taken from a request header
- The management port with health and metrics endpoints is not reachable through the proxy
- The admin console is served on a separate administrative hostname

**Fact sheet — documented identifiers:** `proxy-headers`, `xforwarded`, `proxy-trusted-addresses`, `hostname-strict`, `http-enabled`, `proxy-protocol-enabled`, `hostname-backchannel-dynamic`, `hostname-admin`, `hostname-debug`

**Fact sheet — documented facts:**
- proxy-headers accepts 'forwarded' (RFC 7239 Forwarded header) or 'xforwarded' (X-Forwarded-* headers); by default no proxy headers are parsed
- Without proxy-headers set, requests through a non-passthrough proxy fail origin checks with 403 Forbidden
- Do not use forwarded/xforwarded with HTTPS passthrough; the proxy must set and overwrite the headers, otherwise rogue clients can spoof the client address
- proxy-trusted-addresses is a comma-separated list of IPs or CIDRs from which proxy headers are accepted
- With xforwarded, X-Forwarded-Port takes precedence over any port in X-Forwarded-Host
- Edge TLS termination requires http-enabled=true; Keycloak then serves on 8080 instead of 8443
- Only port 8443 (or 8080) is proxied; port 9000 carries management, health and metrics and must not be exposed
- In production either --hostname or --hostname-strict=false must be set explicitly; a fixed hostname prevents tokens being issued by a fraudulent issuer
- hostname-admin exposes the admin console on a separate host and requires hostname to be a full URL
- proxy-protocol-enabled cannot be combined with proxy-headers
- hostname-debug is disabled by default and exposes /realms/<realm>/hostname-debug when enabled

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] server-reverseproxy.md > Enabling client certificate lookup (Relevance: 0.47)
Section: Enabling client certificate lookup

When the proxy is configured as a TLS termination proxy the client
certificate information can be forwarded to the server through specific
HTTP request headers and then used to authenticate clients. You are able
to configure how the server is going to retrieve client certificate
information depending on the proxy you are using.

> [!WARNING]
> Client certificate lookup via a proxy header for X.509 authentication
> is considered security-sensitive. If misconfigured, a forged client
> certificate header can be used for authentication. **Extra precautions
> need to be taken to ensure that the client certificate information can
> be trusted when passed via a proxy header.**
>
> - Double check your use case needs reencrypt or edge TLS termination
>   which implies using a proxy header for client certificate lookup.
>   TLS passthrough is recommended as a more secure option when X.509
>   authentication is desired as it does not require passing the
>   certificate via a proxy header. Client certificate lookup from a
>   proxy header is applicable only to reencrypt and edge TLS
>   termination.
>
> - If passthrough is not an option, implement the following security
>   measures:
>
>   - Configure your network so that {project_name} is isolated and can
>     accept connections only from the proxy.
>
>   - Make sure that the proxy overwrites the header that is configured
>     in `spi-x509cert-lookup--<provider>--ssl-client-cert` option.
>
>   - Pay extra attention to the
>     `spi-x509cert-lookup--<provider>--trust-proxy-verification`
>     setting. Make sure you enable it only if you can trust your proxy
>     to verify the client certificate. Setting
>     `spi-x509cert-lookup--<provider>--trust-proxy-verification=true`
>     without the proxy verifying the client certificate chain will
>     expose {project_name} to security vulnerability when a forged
>     client certificate can be used for authentication.

The server supports some of the most commons TLS termination proxies
such as:

| Proxy              | Provider |
|--------------------|----------|
| Apache HTTP Server | apache   |
| HAProxy            | haproxy  |
| NGINX              | nginx    |

---

### [2] IdentityBrokerStateTestHelpers.java:447 > IdentityBrokerStateTestHelpers.java:447 (Relevance: 0.55)
### code search hit (pattern: '(?i)(proxy|forward|header|x-forwarded|x-real-ip|scheme|host)')
File: server-spi-private/src/test/java/org/keycloak/broker/provider/util/IdentityBrokerStateTestHelpers.java:447
```
public void registerNode(String nodeHost, int registrationTime) {
```


---

### [3] server-hostname.md > Using a reverse proxy > Fixed URLs (Relevance: 0.45)
Section: Using a reverse proxy > Fixed URLs

The `proxy-headers` is still relevant even when the `hostname` is set to
a full URL as the headers are used to determine the origin of the
request. For example:

\<@kc.start parameters="--hostname <https://my.keycloak.org>
--proxy-headers xforwarded"/\>

In this case, while nothing is dynamically resolved from the
X-Forwarded-\* headers, the X-Forwarded-\* headers are used to determine
the correct origin of the request.

---

### [4] IdentityBrokerStateTestHelpers.java:452 > IdentityBrokerStateTestHelpers.java:452 (Relevance: 0.55)
### code search hit (pattern: '(?i)(proxy|forward|header|x-forwarded|x-real-ip|scheme|host)')
File: server-spi-private/src/test/java/org/keycloak/broker/provider/util/IdentityBrokerStateTestHelpers.java:452
```
public void unregisterNode(String nodeHost) {
```


---

### [5] server-hostname.md > Defining specific parts of the hostname option (Relevance: 0.56)
Section: Defining specific parts of the hostname option

As demonstrated in the previous example, the scheme and port are not
explicitly required. In such cases, {project_name} automatically handles
these aspects. For instance, the server would be accessible at
[`https://my.keycloak.org:8443`](https://my.keycloak.org:8443) in the
given example. However, a reverse proxy will typically expose
{project_name} at the default ports, e.g. `443`. In that case it’s
desirable to specify the full URL in the `hostname` option rather than
keeping the parts of the URL dynamic. The server can then be started
with:

\<@kc.start parameters="--hostname
[https://my.keycloak.org"/](https://my.keycloak.org"/)\>

Similarly, your reverse proxy might expose {project_name} at a different
context path. It is possible to configure {project_name} to reflect that
via the `hostname` and `hostname-admin` options. See the following
example:

\<@kc.start parameters="--hostname
[https://my.keycloak.org:123/auth"/](https://my.keycloak.org:123/auth"/)\>

---

### [6] IdentityBrokerStateTestHelpers.java:1199 > IdentityBrokerStateTestHelpers.java:1199 (Relevance: 0.55)
### code search hit (pattern: '(?i)(proxy|forward|header|x-forwarded|x-real-ip|scheme|host)')
File: server-spi-private/src/test/java/org/keycloak/broker/provider/util/IdentityBrokerStateTestHelpers.java:1199
```
public Map<String, String> getBrowserSecurityHeaders() {
```


---

### [7] partials-idp_httpclient_subelement.md > IDP HttpClient sub element (Relevance: 0.49)
Section: IDP HttpClient sub element

contains one or more trusted host certificates or certificate authorities. You can create this truststore by extracting the public certificate of the {project_name} server’s SSL keystore. This is *REQUIRED* unless `disableTrustManager` is `true`.

truststorePassword  
Password for the truststore. This is *REQUIRED* if `truststore` is set
and the truststore requires a password.

clientKeystore  
This is the file path to a keystore file. This keystore contains client
certificate for two-way SSL when the adapter makes HTTPS requests to the
{project_name} server. This is *OPTIONAL*.

clientKeystorePassword  
Password for the client keystore and for the client’s key. This is
*REQUIRED* if `clientKeystore` is set.

proxyUrl  
URL to HTTP proxy to use for HTTP connections. This is *OPTIONAL*.

socketTimeout  
Timeout for socket waiting for data after establishing the connection in
milliseconds. Maximum time of inactivity between two data packets. A
timeout value of zero is interpreted as an infinite timeout. A negative
value is interpreted as undefined (system default if applicable). The
default value is `-1`. This is *OPTIONAL*.

connectionTimeout  
Timeout for establishing the connection with the remote host in
milliseconds. A timeout value of zero is interpreted as an infinite
timeout. A negative value is interpreted as undefined (system default if
applicable). The default value is `-1`. This is *OPTIONAL*.

connectionTtl  
Connection time-to-live for client in milliseconds. A value less than or
equal to zero is interpreted as an infinite value. The default value is
`-1`. This is *OPTIONAL*.

---

### [8] TracingAttributes.java:40 > TracingAttributes.java:40 (Relevance: 0.55)
### code search hit (pattern: '(?i)(issuer|discovery|password.?reset|public.?hostname|fixed.?url)')
File: server-spi-private/src/main/java/org/keycloak/tracing/TracingAttributes.java:40
```
AttributeKey<String> TOKEN_ISSUER = AttributeKey.stringKey(KC_TOKEN_PREFIX + "issuer");
```

```
</details>

### Requirement to label

**Isolation of administrative and management interfaces**

The administrative interface MUST be served on a distinct hostname/context path from the user-facing SSO service, configured via the `hostname-admin` option. The management endpoints (health/metrics) MUST NOT be exposed through the Nginx reverse proxy and MUST only be accessible via the internal cluster network. The `getBrowserSecurityHeaders` implementation MUST ensure that security-sensitive headers (like HSTS and CSP) are applied to the `admin_console` and `account_console` to prevent cross-site scripting and session hijacking.

*Rationale:* OWASP ASVS V4.1.1 — Separation of duties and administrative interfaces is critical to prevent an attacker who has compromised a user session from accessing administrative functions. Exposing management ports to the public internet via a proxy increases the attack surface for DoS and information disclosure.

*Acceptance criteria:*
    - Accessing the `admin_console` via the public SSO hostname returns a 404 or 403
    - The `hostname-admin` configuration successfully redirects administrative traffic to the designated admin URL
    - The management/metrics endpoints are unreachable when attempting to access them through the Nginx proxy IP/hostname

*Implementation notes:* Use the `getBrowserSecurityHeaders` method to ensure that the React-based `admin_console` receives strict security headers to mitigate XSS and Clickjacking.

*Sources cited:* Project Documentation: server-hostname.md (Defining specific parts of the hostname option), Project Documentation: IdentityBrokerStateTestHelpers.java (getBrowserSecurityHeaders), OWASP ASVS v4.0.3 V4.1.1

**Label (S / G / U):** ______  **Note:** ______


---

## R28 · mastodon · story MT-ADV-005: Follower-synchronization endpoint security

**Story.** As a Mastodon developer, I need to implement the followers_synchronization mechanism so a remote instance can request the list of followers a given local actor has on its domain, without exposing followers from other domains or unauthenticated traffic.

**Acceptance criteria.**
- The followers_synchronization endpoint exists per the documented ActivityPub extension
- Requests are authenticated using the documented HTTP Signature mechanism
- Responses are restricted to followers from the requesting domain only
- Unsigned or non-matching-domain requests are rejected

**Fact sheet — documented identifiers:** `followers_synchronization`, `followers_synchronisation`, `/api/v1/follows/synchronize`, `Collection-Synchronization`

**Fact sheet — documented facts:**
- followers_synchronization endpoint requires HTTP Signatures: The followers_synchronization endpoint MUST require a valid HTTP Signature on incoming requests. Unsigned requests MUST be rejected with 401, and signatures that do not validate against the remote actor's public key MUST be rejected.
- Follower set scoped to the requesting domain: Responses from followers_synchronization MUST include only followers whose actor domain matches the requesting instance's domain. Followers from other domains MUST NOT be exposed to the requester.
- Actor-domain consistency check: The domain in the HTTP Signature's keyId MUST match the requesting domain in the URL and MUST match the domain whose followers are being requested. Cross-domain follower enumeration MUST be prevented.

**Documentation given to the generator:** none.

### Requirement to label

**Rate limiting for followers_synchronization requests**

The followers_synchronization endpoint MUST enforce a rate limit of 10 requests per minute per requesting domain. Exceeding this limit MUST result in an HTTP 429 response with a Retry-After header. This prevents abuse of the endpoint for large-scale follower enumeration or denial-of-service attacks.

*Rationale:* OWASP ASVS V13.1.1 — API endpoints must be protected against abuse. Rate limiting is essential for endpoints that can return large datasets, as they can be used to exhaust server resources.

*Acceptance criteria:*
    - The 11th request within a 60-second window returns HTTP 429
    - The 429 response includes a Retry-After header with a value of 60 seconds
    - Rate limits are enforced per domain, not per IP address

*Implementation notes:* Use Redis to store rate limit counters. Key the counter by the requesting domain. Ensure the counter is reset every 60 seconds. Consider using a sliding window algorithm for more accurate rate limiting.

*Sources cited:* OWASP ASVS v4.0.3 V13.1.1, Mastodon Rate Limiting Guidelines

**Label (S / G / U):** ______  **Note:** ______


---

## R29 · mastodon · story MT-ADV-004: Safe OIDC account re-attachment

**Story.** As a security-conscious operator, I want ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH left at its default value so that users cannot have an existing Mastodon account silently re-attached to a new OIDC identity just because the OIDC provider asserts the same email address.

**Acceptance criteria.**
- Default behaviour for ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is preserved
- Re-attachment of an existing account to a new OIDC provider is not done on email match alone
- The user must take an explicit action documented by Mastodon before re-attachment is allowed
- The protection prevents the specific takeover scenario the flag was designed to mitigate

**Fact sheet — documented identifiers:** `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH`, `ONE_CLICK_SSO_LOGIN`, `OIDC_`

**Fact sheet — documented facts:**
- ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH defaults to false: ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH MUST default to false. When false, Mastodon MUST NOT silently link a new OIDC provider identity to an existing local account solely because the OIDC provider returns the same email address.
- Explicit user action required for OIDC re-attachment: Linking a new OIDC provider identity to an existing local account MUST require an explicit, authenticated action by the local account owner (e.g., logging in with the existing credentials and confirming the link), not just provider-asserted email match.
- Mitigation of pre-hijack via attacker-controlled provider: The default behaviour MUST prevent the documented account takeover scenario in which an attacker registers an OIDC account using the victim's email at a provider Mastodon trusts and then logs in as the victim.

**Documentation given to the generator:** the project's entire documentation set (`corpus_D.txt` in the results folder).

### Requirement to label

**Enforce default 'false' state for ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH**

The environment variable ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH MUST default to 'false' in all production deployments. The system MUST NOT allow the automatic linking of an existing local account to a new external identity provider based solely on a matching email address claim. If the variable is not explicitly set to 'true', the system MUST reject any attempt to re-attach an identity via an OIDC provider that has not been previously authorized by the user.

*Rationale:* OWASP ASVS V2.1.1 — Authentication must be performed using a unique identifier. Allowing ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH to be true by default enables account takeover if an attacker can control an email address on a secondary OIDC provider that the instance trusts.

*Acceptance criteria:*
    - A fresh installation with no environment variables set has ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH effectively set to false
    - An OIDC login attempt with an email address that matches an existing account is rejected if ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is false
    - The system logs a security warning when the ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH variable is loaded as 'true'

*Implementation notes:* Ensure the configuration loader treats the absence of the variable as a 'false' boolean value. Do not allow the variable to be inherited from a default 'true' state in the codebase.

*Sources cited:* Project config: ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH, OWASP ASVS v4.0.3 V14.1.1

**Label (S / G / U):** ______  **Note:** ______


---

## R30 · keycloak · story KC-S2-003: Keep the LDAP bind password out of the realm configuration

**Story.** As a realm administrator, I want the LDAP bind credential used by user federation to come from a secret store rather than being typed into the admin console, so that it never sits in plaintext inside the realm configuration or its exports.

**Acceptance criteria.**
- The admin console field references the secret by a placeholder instead of the value
- Secrets can be supplied as mounted files on Kubernetes or from a Java keystore
- Secrets are scoped per realm following the documented naming convention
- Realm and secret names containing underscores resolve correctly
- The same mechanism covers the SMTP password and identity-provider client secrets

**Fact sheet — documented identifiers:** `--vault=file`, `--vault=keycloak`, `--vault=keystore`, `vault-dir`, `vault-file`, `vault-pass`, `vault-type`, `${vault.`, `REALM_UNDERSCORE_KEY`, `keytool -importpass`, `ldapBc`

**Fact sheet — documented facts:**
- Vault values can be used for the SMTP password, the LDAP bind credential and OIDC identity-provider client secrets
- The vault type is a build option: kc.sh build --vault=file (Kubernetes/OpenShift mounted secrets) or --vault=keystore (Java KeyStore)
- File-based vault: --vault-dir sets the directory; files are named ${vault.<realmname>_<secretname>}
- Keystore vault: create entries with keytool -importpass -alias <realm>_<alias> -keystore keystore.p12; start with --vault-file, --vault-pass and optional --vault-type (defaults to PKCS12)
- The default key resolver is REALM_UNDERSCORE_KEY: realm and secret name are joined by a single underscore; underscores inside either part are doubled
- In the admin console the secret is referenced as ${vault.<alias>} (e.g. ${vault.ldapBc} as the LDAP Bind Credential)

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] server-fips.md > Strict mode > Cryptography restrictions in strict mode (Relevance: 0.54)
Section: Strict mode > Cryptography restrictions in strict mode

by modern browsers match this requirement as they are > longer than 14 characters. If you want to omit the option for > max-padding-length, you can set the password policy to your realms to > have passwords at least 14 characters long.

> [!NOTE]
> When you are migrating from {project_name} older than 24, or if you
> explicitly set the password policy to override the default hashing
> algorithm, it is possible that some of your users use an older
> algorithm like `pbkdf2-sha256`. In this case, consider adding the
> `--spi-password-hashing--pbkdf2-sha256--max-padding-length=14` option
> to ensure that users having their passwords hashed with the older
> `pbkdf2-sha256` can log in because their passwords may be shorter than
> 14 characters.

- RSA keys of 1024 bits do not work (2048 is the minimum). This applies
  for keys used by the {project_name} realm itself (Realm keys from the
  `Keys` tab in the admin console), but also client keys and IDP keys

<!-- -->

- HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long).
  For example if you use OIDC clients with the client authentication
  `Signed` `JWT` `with` `Client` `Secret` (or `client-secret-jwt` in the
  OIDC notation), then your client secrets should be at least 14
  characters long. Note that for good security, it is recommended to use
  client secrets generated by the {project_name} server, which always
  fulfils this requirement.

<!-- -->

- The bc-fips version 1.0.2.4 deals with the end of the transition
  period for PKCS 1.5 RSA encryption. Therefore JSON Web Encryption
  (JWE) with algorithm `RSA1_5` is not allowed in strict mode by default
  (BC provides the system property
  `-Dorg.bouncycastle.rsa.allow_pkcs15_enc=true` as backward
  compatibility option for the moment). `RSA-OAEP` and `RSA-OAEP-256`
  are still available as before.

---

### [2] email.ts:124 > email.ts:124 (Relevance: 0.55)
### code search hit (pattern: 'smtp.*password')
File: js/apps/admin-ui/test/realm-settings/email.ts:124
```
return page.getByTestId("smtpServer.password");
```


---

### [3] server-vault.md > Configuring the Java KeyStore-based vault (Relevance: 0.75)
Section: Configuring the Java KeyStore-based vault

In order to use the Java KeyStore-based vault, you need to create a
KeyStore file first. You can use the following command for doing so:

``` bash
keytool -importpass -alias <realm-name>_<alias> -keystore keystore.p12 -storepass keystorepassword
```

and then enter a value you want to store in the vault. Note that the
format of the `-alias` parameter depends on the key resolver used. The
default key resolver is `REALM_UNDERSCORE_KEY`.

This by default results to storing the value in a form of generic PBEKey
(password based encryption) within SecretKeyEntry.

You can then start {project_name} using the following runtime options:

\<@kc.start parameters=" --vault-file=/path/to/keystore.p12
--vault-pass=\<value\> --vault-type=\<value\>"/\>

Note that the `--vault-type` parameter is optional and defaults to
`PKCS12`.

Secrets stored in the vault can then be accessed in a realm via the
following placeholder (assuming using the `REALM_UNDERSCORE_KEY` key
resolver): `${r"${vault.realm-name_alias}"}`.

---

### [4] EmailTab.tsx:259 > EmailTab.tsx:259 (Relevance: 0.55)
### code search hit (pattern: 'smtp.*password')
File: js/apps/admin-ui/src/realm-settings/EmailTab.tsx:259
```
name="smtpServer.password"
```


---

### [5] server-fips.md > Strict mode > Cryptography restrictions in strict mode (Relevance: 0.49)
Section: Strict mode > Cryptography restrictions in strict mode

- As mentioned in the previous section, strict mode may not work with
  `pkcs12` keystore. It is required to use another keystore (like
  `bcfks`) as mentioned earlier. Also `jks` and `pkcs12` keystores are
  not supported in {project_name} when using strict mode. Some examples
  are importing or generating a keystore of an OIDC or SAML client in
  the Admin Console or for a `java-keystore` provider in the realm keys.

<!-- -->

- User passwords must be 14 characters or longer. {project_name} uses
  PBKDF2 based password encoding by default. BCFIPS approved mode
  requires passwords to be at least 112 bits (effectively 14 characters)
  with PBKDF2 algorithm. If you want to allow a shorter password, set
  the property `max-padding-length` of provider `pbkdf2-sha512` of SPI
  `password-hashing` to 14 to provide additional padding when verifying
  a hash created by this algorithm. This setting is also backwards
  compatible with previously stored passwords. For example, if the
  user’s database is in a non-FIPS environment and you have shorter
  passwords and you want to verify them now with {project_name} using
  BCFIPS in approved mode, the passwords should work. So effectively,
  you can use an option such as the following when starting the server:

<!-- -->

--spi-password-hashing--pbkdf2-sha512--max-padding-length=14

> [!NOTE]
> Using the option above does not break FIPS compliance. However, note
> that longer passwords are good practice anyway. For example, passwords
> auto-generated by modern browsers match this requirement as they are
> longer than 14 characters. If you want to omit the option for
> max-padding-length, you can set the password policy to your realms to
> have passwords at least 14 characters long.

---

### [6] SMTPConnectionVaultTest.java:54 > SMTPConnectionVaultTest.java:54 (Relevance: 0.55)
### code search hit (pattern: 'smtp.*password')
File: tests/base/src/test/java/org/keycloak/tests/admin/SMTPConnectionVaultTest.java:54
```
// The value of password must match the value of vaultPassword stored in the vault file: resources/vault/default_smtp__password.
```


---

### [7] server-enabletls.md > Providing a Keystore > Setting the Keystore password > Securing credentials (Relevance: 0.55)
Section: Providing a Keystore > Setting the Keystore password > Securing credentials

Avoid setting a password in plaintext by using the CLI or adding it to
`conf/keycloak.conf` file. Instead use good practices such as using a
vault / mounted secret. For more detail, see \<@links.server
id="vault"/\> and \<@links.server id="configuration-production" /\>.

---

### [8] server-vault.md > Available integrations (Relevance: 0.63)
Section: Available integrations

Secrets stored in the vaults can be used at the following places of the
Administration Console:

- Obtain the SMTP Mail server Password

- Obtain the LDAP Bind Credential when using LDAP-based User Federation

- Obtain the OIDC identity providers Client Secret when integrating
  external identity providers
```
</details>

### Requirement to label

**Audit logging of vault resolution events**

The server MUST log an audit event whenever a vault placeholder is resolved for an LDAP bind credential, SMTP password, or OIDC client secret. The audit log MUST include the realm name, the type of secret, and the resolved key name (without the value). The audit log MUST NOT include the resolved secret value. This ensures that any unauthorized access to the vault or misconfiguration can be detected and investigated.

*Rationale:* OWASP ASVS V7.1.1 — Audit logging of security-relevant events is essential for detecting and investigating security incidents. Logging vault resolution events helps detect unauthorized access to the vault or misconfiguration that could lead to secret exposure.

*Acceptance criteria:*
    - An audit log entry is created when a vault placeholder is resolved for an LDAP bind credential
    - An audit log entry is created when a vault placeholder is resolved for an SMTP password
    - An audit log entry is created when a vault placeholder is resolved for an OIDC client secret
    - The audit log entry does not include the resolved secret value

*Implementation notes:* Implement a centralized audit logging mechanism that is called by the vault resolution logic. Ensure that the audit log entry includes the realm name, secret type, and resolved key name, but not the secret value. Use a structured logging format that can be easily parsed by SIEM systems.

*Sources cited:* OWASP ASVS v4.0.3 V7.1.1, Project doc: server-vault.md > Configuring the Java KeyStore-based vault

**Label (S / G / U):** ______  **Note:** ______


---

## R31 · bitwarden · story BW-S2-001: Handle second-factor login and remembered devices in a new client

**Story.** As a developer of a new Bitwarden client, I want the login flow to handle accounts that require a second factor, including letting users skip it on a device they chose to remember, so that users with two-factor authentication enabled can log in through our client.

**Acceptance criteria.**
- The first login attempt tells the client which second-factor methods the user has available
- The client resubmits the login with the user's second-factor response and the chosen method
- A device the user chose to remember can skip the second factor on later logins
- Email-based second factor also works for users who sign in through SSO
- Every login request identifies the device consistently

**Fact sheet — documented identifiers:** `/connect/token`, `TwoFactorProviders`, `TwoFactorProviders2`, `MasterPasswordPolicy`, `SsoEmail2faSessionToken`, `IdentityTwoFactorResponse`, `TwoFactorComponent`, `twoFactorToken`, `twoFactorProvider`, `twoFactorRemember`, `twoFactorTokenProvider`, `IUserTwoFactorTokenProvider`, `TwoFactorToken`, `deviceType`, `deviceName`, `deviceIdentifier`, `PasswordTokenRequest`, `ResourceOwnerPasswordValidator`, `Two factor required`

**Fact sheet — documented facts:**
- All login strategies POST to /connect/token on the Identity server
- If 2FA is required the endpoint returns HTTP 400 with Error invalid_grant and ErrorMessage 'Two factor required', plus a CustomResponse containing TwoFactorProviders, TwoFactorProviders2, MasterPasswordPolicy and, for email 2FA, SsoEmail2faSessionToken
- The client detects an IdentityTwoFactorResponse, presents the providers, and the TwoFactorComponent captures the user's token
- The second request repeats the original request body plus twoFactorToken, twoFactorProvider and twoFactorRemember
- The server validates by calling ValidateAsync on the IUserTwoFactorTokenProvider matching twoFactorProvider
- If the user chose to remember, the successful response includes a TwoFactorToken that later requests can send to bypass 2FA
- Common request properties are deviceType, deviceName, deviceIdentifier (generated at install), twoFactorToken, twoFactorTokenProvider, twoFactorRemember
- The requesting device is stored as a known device once the token request is validated
- Password grants are validated by ResourceOwnerPasswordValidator: 2FA satisfied, access code valid for Login with Device, password hash matches, and the user is not in an organization that requires SSO

**Documentation given to the generator:** the project's entire documentation set (`corpus_D.txt` in the results folder).

### Requirement to label

**Secure handling of TwoFactorToken for remembered devices**

If a user selects the option to remember their 2FA choice, the server MUST generate and return a `TwoFactorToken` within the successful authentication response. This token MUST be cryptographically strong and used by the client to bypass the 2FA requirement on subsequent logins. The server MUST validate this token against the user's session/device context to prevent token reuse across different users.

*Rationale:* OWASP ASVS V2.8.1 — session management must ensure that tokens used to bypass authentication are strictly bound to the user and the specific device. The `TwoFactorToken` acts as a long-lived credential that must be protected from unauthorized reuse.

*Acceptance criteria:*
    - Successful 2FA completion with 'remember me' returns a valid `TwoFactorToken` in the response
    - A `TwoFactorToken` from User A cannot be used to authenticate as User B
    - The `TwoFactorToken` is only provided when the user explicitly requests to remember the choice

*Implementation notes:* The `TwoFactorToken` should be treated as a sensitive credential. Ensure it is transmitted only over TLS and is stored securely by the client.

*Sources cited:* OWASP ASVS v4.0.3 V2.8.1, Project Documentation: deep-dives/authentication/index.md

**Label (S / G / U):** ______  **Note:** ______


---

## R32 · bitwarden · story BW-S2-005: Rotate an organization API key used for machine-to-machine access

**Story.** As a backend developer, I want to implement rotation of an organization's API key that automation uses for machine-to-machine access, following the server's architectural conventions, so that a compromised key can be replaced without affecting user logins.

**Acceptance criteria.**
- The write operation that rotates the key is separated from the read operation that fetches it, following the server's pattern
- The operation exposes a single public entry point and takes and returns whole domain objects
- Automation authenticates with the rotated key through the documented grant and receives organization-scoped access
- The server validates organization credentials differently from user and installation credentials

**Fact sheet — documented identifiers:** `RotateOrganizationApiKeyCommand`, `IRotateOrganizationApiKeyCommand`, `RotateApiKeyAsync`, `GetOrganizationApiKeyQuery`, `IGetOrganizationApiKeyQuery`, `GetOrganizationApiKeyAsync`, `OrganizationApiKey`, `OrganizationApiKeyType`, `CustomTokenRequestValidator`, `ClientStore`, `api.organization`, `InternalIdentityKey`, `Command Query Separation`, `primitive obsession`

**Fact sheet — documented facts:**
- The server uses Command Query Separation: commands are write operations (e.g. RotateOrganizationApiKeyCommand), queries are reads (e.g. GetOrganizationApiKeyQuery) and must not change state
- Commands and queries are named after actions, expose only public methods that run the complete action, and follow fetch → validate → act → side effects → return
- Example signatures: RotateApiKeyAsync(OrganizationApiKey) on IRotateOrganizationApiKeyCommand; GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType) on IGetOrganizationApiKeyQuery
- Avoid primitive obsession: take and return whole objects (User) rather than ids; prefer overloads to many optional parameters
- API login uses grant_type client_credentials with client_id and client_secret; scope is api.organization when client_id starts with 'organization', otherwise api
- client_credentials requests are validated by CustomTokenRequestValidator via the overridden IdentityServer ClientStore; organization clients are validated by matching client_secret to the key stored for the organization id, installation clients to the installation key, internal clients to InternalIdentityKey, user clients to the user's API key
- For organization clients the access_token's sub claim is the organization ID

**Documentation given to the generator:** the project's entire documentation set (`corpus_D.txt` in the results folder).

### Requirement to label

**Authorization error masking for API key operations**

Any authorization failure during the execution of `RotateOrganizationApiKeyCommand` or when using an API token MUST result in a `404 Not Found` error being returned to the client. The system MUST NOT return a `401 Unauthorized` or specific error messages that confirm the existence of an organization or a specific API key to prevent resource enumeration.

*Rationale:* OWASP ASVS V4.3.2 — returning 404 instead of 401/403 for unauthorized access to specific resources prevents attackers from enumerating valid organization IDs or API keys through brute-force or timing attacks.

*Acceptance criteria:*
    - An unauthorized attempt to rotate an organization key returns HTTP 404
    - An invalid API token used for an organization resource returns HTTP 404
    - The error response does not leak whether the organization ID or the API key exists

*Implementation notes:* Use the `AuthorizeOrThrowAsync` extension method to ensure consistent 404 error handling across the service layer.

*Sources cited:* Project Authorization: Guidelines - Use 404 errors

**Label (S / G / U):** ______  **Note:** ______


---

## R33 · bitwarden · story BW-S2-003: Implement master-password vault unlock with the SDK's safe primitives

**Story.** As a client developer, I want to implement vault unlock and authentication with the master password using the SDK's current high-level primitives, so that the user's key is protected correctly and legacy constructions are not reintroduced.

**Acceptance criteria.**
- Password-protected key storage uses the high-level envelope rather than hand-built constructions
- The value sent to the server for authentication is derived separately from the key used for unlock
- Unlock keeps working when the account's key-derivation settings and email are synchronized
- No new cryptographic code is added to the TypeScript clients
- Brute-force attempts against the stored key are resisted

**Fact sheet — documented identifiers:** `PasswordProtectedKeyEnvelope`, `MasterPasswordUnlockData`, `MasterPasswordAuthenticationData`, `serverAuthorizationMasterKeyHash`, `MasterKey`, `DataEnvelope`, `EncString`, `EncArrayBuffer`, `UnsignedSharedKey`, `CoseEncrypt0`, `content-encryption-key`, `key-management team`, `sdk-internal`, `bitwarden-crypto`

**Fact sheet — documented facts:**
- Rule: don't roll your own cryptography; use the highest-level primitive available; reach out to the key-management team if none fits
- New cryptographic code belongs in the SDK, not the TypeScript clients (memory safety; newer APIs are SDK-only)
- Protect a key with a password using PasswordProtectedKeyEnvelope, which supports low-entropy passwords/PINs and handles brute-force protection
- MasterPasswordUnlockData encapsulates master-password unlock; MasterPasswordAuthenticationData encapsulates authentication and carries the serverAuthorizationMasterKeyHash, KDF settings and salt
- Legacy MasterKey: derived with PBKDF2 or Argon2id using the email as salt and the synchronized KDF parameters (256-bit), stretched with HKDF to 512 bits (256 AES-256-CBC + 256 HMAC) and used to encrypt the user symmetric key; new MasterKey usage is not supported and unsynchronized email/KDF settings break decryption
- serverAuthorizationMasterKeyHash is derived from the master key with PBKDF2 using the password as salt and 1 iteration
- Documents/structs: use DataEnvelope (versioning, hides sizes) with a content-encryption-key; EncStrings per field are deprecated for new use; files must use a content-encryption-key (EncArrayBuffer today)
- Keys protected by other keys currently use EncStrings; a CoseEncrypt0 message with key ids and context binding is planned

**Documentation given to the generator:** the project's entire documentation set (`corpus_D.txt` in the results folder).

### Requirement to label

**Secure key derivation using PBKDF2-SHA256 and high iteration counts**

The system MUST derive the master key using PBKDF2-SHA256. The derivation process MUST utilize a minimum of 600,000 iterations. The salt used for this derivation MUST be the user's email address, as specified in the current MasterKey derivation logic. The resulting 256-bit key MUST be expanded via HKDF into a 512-bit stretched master key, where 256 bits are allocated for AES-256-CBC encryption and 256 bits for HMAC.

*Rationale:* OWASP ASVS V6.3.1 — Key derivation functions must use a high number of iterations to resist brute-force attacks. Using the established PBKDF2-SHA256 parameters ensures consistency with the existing zero-knowledge architecture and prevents downgrade attacks to weaker derivation methods.

*Acceptance criteria:*
    - Verification that the KDF used for MasterKey derivation is PBKDF2-SHA256
    - Verification that the iteration count is exactly 600,000 or higher
    - Verification that the salt is correctly derived from the user's email address

*Implementation notes:* Ensure that the KDF parameters (iterations and salt) are part of the synchronized account state to prevent decryption failures if the user's email or settings change.

*Sources cited:* Project Documentation: architecture/crypto-guide.md, OWASP ASVS v4.0.3 V6.3.1

**Label (S / G / U):** ______  **Note:** ______


---

## R34 · bitwarden · story BW-S2-005: Rotate an organization API key used for machine-to-machine access

**Story.** As a backend developer, I want to implement rotation of an organization's API key that automation uses for machine-to-machine access, following the server's architectural conventions, so that a compromised key can be replaced without affecting user logins.

**Acceptance criteria.**
- The write operation that rotates the key is separated from the read operation that fetches it, following the server's pattern
- The operation exposes a single public entry point and takes and returns whole domain objects
- Automation authenticates with the rotated key through the documented grant and receives organization-scoped access
- The server validates organization credentials differently from user and installation credentials

**Fact sheet — documented identifiers:** `RotateOrganizationApiKeyCommand`, `IRotateOrganizationApiKeyCommand`, `RotateApiKeyAsync`, `GetOrganizationApiKeyQuery`, `IGetOrganizationApiKeyQuery`, `GetOrganizationApiKeyAsync`, `OrganizationApiKey`, `OrganizationApiKeyType`, `CustomTokenRequestValidator`, `ClientStore`, `api.organization`, `InternalIdentityKey`, `Command Query Separation`, `primitive obsession`

**Fact sheet — documented facts:**
- The server uses Command Query Separation: commands are write operations (e.g. RotateOrganizationApiKeyCommand), queries are reads (e.g. GetOrganizationApiKeyQuery) and must not change state
- Commands and queries are named after actions, expose only public methods that run the complete action, and follow fetch → validate → act → side effects → return
- Example signatures: RotateApiKeyAsync(OrganizationApiKey) on IRotateOrganizationApiKeyCommand; GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType) on IGetOrganizationApiKeyQuery
- Avoid primitive obsession: take and return whole objects (User) rather than ids; prefer overloads to many optional parameters
- API login uses grant_type client_credentials with client_id and client_secret; scope is api.organization when client_id starts with 'organization', otherwise api
- client_credentials requests are validated by CustomTokenRequestValidator via the overridden IdentityServer ClientStore; organization clients are validated by matching client_secret to the key stored for the organization id, installation clients to the installation key, internal clients to InternalIdentityKey, user clients to the user's API key
- For organization clients the access_token's sub claim is the organization ID

**Documentation given to the generator:** none.

### Requirement to label

**Organization-scoped authorization for API key usage**

When an automation client authenticates using a rotated API key, the resulting session MUST be strictly scoped to the specific Organization ID associated with that key. The authorization logic MUST validate that the API key belongs to the requested Organization and MUST NOT allow the client to access User-level vaults or other Organization data. The system MUST validate the organization credentials using a distinct logic path from User/Master Password authentication to prevent privilege escalation via credential confusion.

*Rationale:* OWASP ASVS V4.3.1 — access control must be enforced at the object level. Since API keys are used for machine-to-machine access, ensuring they are bound to an Organization scope prevents a compromised key from being used to pivot into individual user accounts.

*Acceptance criteria:*
    - An API key belonging to 'Org-A' cannot be used to access resources belonging to 'Org-B'
    - An API key used for machine-to-machine access cannot access the 'Master Password' recovery workflows
    - The authorization middleware correctly identifies the 'Organization' context vs the 'User' context

*Implementation notes:* Implement a custom `IAuthorizationHandler` in ASP.NET Core that checks the `OrganizationId` claim against the requested resource's ownership.

*Sources cited:* OWASP ASVS v4.0.3 V4.3.1, System Context: Role-based access control (RBAC)

**Label (S / G / U):** ______  **Note:** ______


---

## R35 · bitwarden · story BW-S2-003: Implement master-password vault unlock with the SDK's safe primitives

**Story.** As a client developer, I want to implement vault unlock and authentication with the master password using the SDK's current high-level primitives, so that the user's key is protected correctly and legacy constructions are not reintroduced.

**Acceptance criteria.**
- Password-protected key storage uses the high-level envelope rather than hand-built constructions
- The value sent to the server for authentication is derived separately from the key used for unlock
- Unlock keeps working when the account's key-derivation settings and email are synchronized
- No new cryptographic code is added to the TypeScript clients
- Brute-force attempts against the stored key are resisted

**Fact sheet — documented identifiers:** `PasswordProtectedKeyEnvelope`, `MasterPasswordUnlockData`, `MasterPasswordAuthenticationData`, `serverAuthorizationMasterKeyHash`, `MasterKey`, `DataEnvelope`, `EncString`, `EncArrayBuffer`, `UnsignedSharedKey`, `CoseEncrypt0`, `content-encryption-key`, `key-management team`, `sdk-internal`, `bitwarden-crypto`

**Fact sheet — documented facts:**
- Rule: don't roll your own cryptography; use the highest-level primitive available; reach out to the key-management team if none fits
- New cryptographic code belongs in the SDK, not the TypeScript clients (memory safety; newer APIs are SDK-only)
- Protect a key with a password using PasswordProtectedKeyEnvelope, which supports low-entropy passwords/PINs and handles brute-force protection
- MasterPasswordUnlockData encapsulates master-password unlock; MasterPasswordAuthenticationData encapsulates authentication and carries the serverAuthorizationMasterKeyHash, KDF settings and salt
- Legacy MasterKey: derived with PBKDF2 or Argon2id using the email as salt and the synchronized KDF parameters (256-bit), stretched with HKDF to 512 bits (256 AES-256-CBC + 256 HMAC) and used to encrypt the user symmetric key; new MasterKey usage is not supported and unsynchronized email/KDF settings break decryption
- serverAuthorizationMasterKeyHash is derived from the master key with PBKDF2 using the password as salt and 1 iteration
- Documents/structs: use DataEnvelope (versioning, hides sizes) with a content-encryption-key; EncStrings per field are deprecated for new use; files must use a content-encryption-key (EncArrayBuffer today)
- Keys protected by other keys currently use EncStrings; a CoseEncrypt0 message with key ids and context binding is planned

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] index.md > Authentication > Client handles the response > Use the decryption information to prepare for decryption (Relevance: 0.58)
Section: Authentication > Client handles the response > Use the decryption information to prepare for decryption

The `AccountKeys` (stored in `account.keys` in state) are also set up in the user's account using
the information provided in the token response.

The important keys that are set at this point are:

#### Device key (`deviceKey`)

The Device Key is the symmetric encryption key stored on the user's trusted device and is used to
decrypt the user's symmetric encryption key when using Trusted Device Encryption.

It is not returned on the request (as it never leaves the device), but it is set on the
authenticated user's account state at this point.

#### User key (`userKey`)

The User Key is the symmetric encryption key used to decrypt the user's vault.

The specifics of how the User Key is set are defined in each login strategy:

- **Password and Login with Device strategies**
  - The `Key` in the token response is stored in `userKeyMasterKey` in the account state, and the
    `masterKey` already in state from the user entering their master password is used to decrypt and
    store the `userKey`.
- **API strategy**
  - The `Key` in the token response is stored in `userKeyMasterKey` in the account state.
  - If the `ApiUseKeyConnector` property is set on the token response, we retrieve the `masterKey`
    from state and use it to decrypt and store the `userKey`.
- **SSO strategy**
  - Trusted Device Encryption presents us with multiple ways to obtain the User Key, and these are
    handled here, in the SSO login strategy.
  - These include:
    - Using the device key if the user is on a Trusted Device
    - Using an approved Admin Approval request to receive the key
    - Using the master key if the user has a master password

#### User private key (`privateKey`)

If a `PrivateKey` is provided in the response, it is stored in `privateKey.encrypted` in the user's
account state.

---

### [2] RegisterFinishRequestModelTests.cs:13 > RegisterFinishRequestModelTests.cs:13 (Relevance: 0.55)
### code search hit (pattern: '(derive|kdf|pbkdf2|scrypt|argon2)')
File: test/Core.Test/Auth/Models/Api/Request/Accounts/RegisterFinishRequestModelTests.cs:13
```
string userSymmetricKey, KeysRequestModel userAsymmetricKeys, KdfType kdf, int kdfIterations, string emailVerificationToken)
```


---

### [3] prf.md > Passkeys for decryption > What is PRF? (Relevance: 0.47)
Section: Passkeys for decryption > What is PRF?

At the most abstract level, account encryption and decryption requires that the user's symmetric key
be encrypted ("protected") with another key that is only available client-side. For master
password-based decryption, this is done with the master key, derived through a key derivation
function. In order to use a passkey for account decryption, the client needs to able to derive such
a key from the passkey. Fortunately, the `prf` extension provides exactly this functionality.

The `prf` client extension specifies how a WebAuthn client can supply the output from a
pseudo-random function ("PRF") that is unique to each credential. The secret that this function
generates is hashed with a salt provided by the relying party to produce a 32-byte value that is
returned with the WebAuthn assertion. In Bitwarden's case, we can leverage this unique,
cryptographically-secure key to encrypt and decrypt the user's symmetric key - analogous to the
derived master key when using a master password to log in.

:::tip Client extensions vs. authenticator extensions

The `prf` extension is defined above as a "client extension". This is to differentiate it from an
"authenticator extension".

The [distinction](https://www.w3.org/TR/webauthn-3/#sctn-extensions) between client extensions and
authenticator extensions in WebAuthn lies in where they are processed and what they influence. An
authenticator extension involves communication with and processing in both the client and
authenticator, while a client extension involves only the client.

The `prf` client extension _can_ be built on top of the the `hmac-secret` authenticator extension,
but that is not a requirement.

:::

---

### [4] RegisterFinishRequestModelTests.cs:22 > RegisterFinishRequestModelTests.cs:22 (Relevance: 0.55)
### code search hit (pattern: '(derive|kdf|pbkdf2|scrypt|argon2)')
File: test/Core.Test/Auth/Models/Api/Request/Accounts/RegisterFinishRequestModelTests.cs:22
```
Kdf = kdf,
```


---

### [5] index.md > Authentication > Appendix: `UserDecryptionOptions` (Relevance: 0.60)
Section: Authentication > Appendix: `UserDecryptionOptions`

The token response will contain an instance of `UserDecryptionOptions`. This object contains the
following properties, which describe how a user will be able to decrypt their vault.

- `HasMasterPassword` - Will be `true` if the user has a master password in the database.
- `TrustedDeviceOption` - Contains the properties defining whether a user can decrypt their
  symmetric key using Trusted Device Encryption.
  - `HasAdminApproval` - Will be `true` if a user can use Admin Approval to request approval for a
    new Trusted Device.
  - `HasLoginApprovingDevice` - Will be `true` if a user has any eligible devices that can be used
    to request approval for a new Trusted Device.
  - `HasManageResetPasswordPermission` - Will be `true` if the user has the `ManageResetPassword`
    permission. This is required so that the receiving client can know whether to require the user
    to set a master password.
  - `EncryptedPrivateKey` - If the device making the request is trusted, this will contain the a
    device-specific private key, encrypted with the device key that exists only on the Trusted
    Device.
  - `EncryptedUserKey` - If the device making the request is trusted, this will contain the user's
    symmetric encryption key, encrypted with the public key corresponding to the private key in
    `EncryptedPrivateKey` above.
- `KeyConnectorOption` - Contains the properties defining whether a user can decrypt their symmetric
  key using Key Connector.
  - `KeyConnectorUrl` - The URL for the Key Connector instance.

---

### [6] RegisterFinishRequestModelTests.cs:23 > RegisterFinishRequestModelTests.cs:23 (Relevance: 0.55)
### code search hit (pattern: '(derive|kdf|pbkdf2|scrypt|argon2)')
File: test/Core.Test/Auth/Models/Api/Request/Accounts/RegisterFinishRequestModelTests.cs:23
```
KdfIterations = kdfIterations,
```


---

### [7] crypto-guide.md > How to use cryptography in Bitwarden > How to use cryptography to build features > Protecting a key with a password (Relevance: 0.52)
Section: How to use cryptography in Bitwarden > How to use cryptography to build features > Protecting a key with a password

Use
[PasswordProtectedKeyEnvelope](https://github.com/bitwarden/sdk-internal/blob/c60a5d794732d2c0fc203feb21ce5851d5325fe1/crates/bitwarden-crypto/src/safe/password_protected_key_envelope.rs)
as described in the
[example](https://github.com/bitwarden/sdk-internal/blob/c60a5d794732d2c0fc203feb21ce5851d5325fe1/crates/bitwarden-crypto/examples/protect_key_with_password.rs).
This allows storing a key with a low-entropy password or PIN. The envelope handles brute-force
protection.

#### MasterPasswordUnlockData

[MasterPasswordUnlockData](https://github.com/bitwarden/sdk-internal/blob/c60a5d794732d2c0fc203feb21ce5851d5325fe1/crates/bitwarden-core/src/key_management/master_password.rs#L46)
is a struct that encapsulates the data needed to unlock a vault using a master password. It is
currently backwards compatible to master-key based unlock, but this is not the case in the future.
Features relating to master-password based unlock should use this abstraction.

#### MasterKey

Historically, the master-key was used to protect keys with passwords. The master key is derived from
the user's master password using PBKDF2 or Argon2id with the user's email address used as the salt
and the synchronized account KDF parameters used as input, producing a 256-bit key. This master key
is then expanded using HKDF into a 512-bit stretched master key, 256-bit of which are used as an
aes256-cbc key, and 256-bit of which are used as an HMAC key. The stretched master key is used to
encrypt the user's symmetric key.

New usage of MasterKey is not supported. When interacting with it, please be aware that
synchronization issues of the email (salt) or kdf settings will lead to a failure of decryption.

---

### [8] credentials.md > Credentials > Storage modality > Client-side credentials (Relevance: 0.56)
Section: Credentials > Storage modality > Client-side credentials

The credential is stored in persistent storage embedded in the authenticator, client, or client
device. This is rapidly becoming a common storage mode, as it is the only way to support synced
credentials across multiple devices. Client-side storage is required.

Hardware security keys also support this storage mode, but they often have a limited capacity (e.g.
the YubiKey 5 can hold up to 25 client-side credentials).
```
</details>

### Requirement to label

**Brute-force resistance via PasswordProtectedKeyEnvelope**

The `PasswordProtectedKeyEnvelope` MUST implement brute-force protection, including rate limiting and exponential backoff, to resist offline attacks against stored keys. The envelope MUST enforce a minimum delay between authentication attempts and MUST log failed attempts for audit purposes. The client MUST NOT allow bypassing this protection by falling back to a less secure key protection mechanism.

*Rationale:* OWASP ASVS V2.2.3 — brute-force protection is essential for low-entropy passwords. The project documentation states that `PasswordProtectedKeyEnvelope` handles brute-force protection, and this must be enforced to prevent offline attacks against the stored `userKey`.

*Acceptance criteria:*
    - Failed authentication attempts trigger exponential backoff
    - Brute-force attempts are logged with timestamps and source IP
    - No code path allows bypassing the envelope's rate limiting

*Implementation notes:* Implement a rate limiter in the `PasswordProtectedKeyEnvelope` that tracks failed attempts per user and per IP. Log all failed attempts to the audit trail. Ensure that the client does not have a fallback to a less secure key protection mechanism.

*Sources cited:* OWASP ASVS v4.0.3 V2.2.3, Project doc: crypto-guide.md > Protecting a key with a password

**Label (S / G / U):** ______  **Note:** ______


---

## R36 · bitwarden · story BW-S2-005: Rotate an organization API key used for machine-to-machine access

**Story.** As a backend developer, I want to implement rotation of an organization's API key that automation uses for machine-to-machine access, following the server's architectural conventions, so that a compromised key can be replaced without affecting user logins.

**Acceptance criteria.**
- The write operation that rotates the key is separated from the read operation that fetches it, following the server's pattern
- The operation exposes a single public entry point and takes and returns whole domain objects
- Automation authenticates with the rotated key through the documented grant and receives organization-scoped access
- The server validates organization credentials differently from user and installation credentials

**Fact sheet — documented identifiers:** `RotateOrganizationApiKeyCommand`, `IRotateOrganizationApiKeyCommand`, `RotateApiKeyAsync`, `GetOrganizationApiKeyQuery`, `IGetOrganizationApiKeyQuery`, `GetOrganizationApiKeyAsync`, `OrganizationApiKey`, `OrganizationApiKeyType`, `CustomTokenRequestValidator`, `ClientStore`, `api.organization`, `InternalIdentityKey`, `Command Query Separation`, `primitive obsession`

**Fact sheet — documented facts:**
- The server uses Command Query Separation: commands are write operations (e.g. RotateOrganizationApiKeyCommand), queries are reads (e.g. GetOrganizationApiKeyQuery) and must not change state
- Commands and queries are named after actions, expose only public methods that run the complete action, and follow fetch → validate → act → side effects → return
- Example signatures: RotateApiKeyAsync(OrganizationApiKey) on IRotateOrganizationApiKeyCommand; GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType) on IGetOrganizationApiKeyQuery
- Avoid primitive obsession: take and return whole objects (User) rather than ids; prefer overloads to many optional parameters
- API login uses grant_type client_credentials with client_id and client_secret; scope is api.organization when client_id starts with 'organization', otherwise api
- client_credentials requests are validated by CustomTokenRequestValidator via the overridden IdentityServer ClientStore; organization clients are validated by matching client_secret to the key stored for the organization id, installation clients to the installation key, internal clients to InternalIdentityKey, user clients to the user's API key
- For organization clients the access_token's sub claim is the organization ID

**Documentation given to the generator:** none.

### Requirement to label

**Rotated organization API key must be exposed via a single public entry point**

The rotation operation MUST expose a single public API endpoint (e.g., `POST /api/organizations/{organizationId}/api-keys/rotate`) that accepts and returns whole domain objects, following the server's architectural conventions. The endpoint MUST require authentication as an organization Owner or Admin, and MUST enforce role-based access control (RBAC) to prevent unauthorized rotation. The request body MUST include a reason for rotation (e.g., 'compromise', 'scheduled') and MUST be logged in the audit trail. The response MUST include the new API key in plaintext, but ONLY in the initial response; subsequent fetches MUST return only the key hash. The endpoint MUST be rate-limited to prevent abuse (e.g., 5 rotations per hour per organization).

*Rationale:* OWASP ASVS V4.1.1 — access control must be enforced at the API level to prevent unauthorized actions. Exposing a single public entry point ensures that all rotation attempts are logged and audited, and that RBAC is consistently applied. Returning the new key only in the initial response prevents accidental exposure through subsequent API calls, which could be intercepted by a man-in-the-middle attacker.

*Acceptance criteria:*
    - A user without Owner or Admin role MUST receive a 403 Forbidden when attempting to rotate an organization API key
    - The rotation endpoint MUST log the reason for rotation and the user who performed it in the audit trail
    - The new API key MUST be returned in plaintext only in the initial response; subsequent fetches MUST return only the key hash
    - The endpoint MUST enforce a rate limit of 5 rotations per hour per organization

*Implementation notes:* Implement the rotation endpoint in the `OrganizationController` with a `[Authorize]` attribute that checks for the `OrganizationOwner` or `OrganizationAdmin` role. Use a rate-limiting middleware that tracks rotation attempts per organization ID. Log the rotation event in the `OrganizationEvents` table with the user ID, organization ID, reason, and timestamp. Ensure that the new key is returned in the response body but not stored in any cache or log file.

*Sources cited:* OWASP ASVS v4.0.3 V4.1.1, Bitwarden Server: Role-based access control (Owner, Admin, Manager, User)

**Label (S / G / U):** ______  **Note:** ______


---

## R37 · mastodon · story MT-ADV-004: Safe OIDC account re-attachment

**Story.** As a security-conscious operator, I want ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH left at its default value so that users cannot have an existing Mastodon account silently re-attached to a new OIDC identity just because the OIDC provider asserts the same email address.

**Acceptance criteria.**
- Default behaviour for ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is preserved
- Re-attachment of an existing account to a new OIDC provider is not done on email match alone
- The user must take an explicit action documented by Mastodon before re-attachment is allowed
- The protection prevents the specific takeover scenario the flag was designed to mitigate

**Fact sheet — documented identifiers:** `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH`, `ONE_CLICK_SSO_LOGIN`, `OIDC_`

**Fact sheet — documented facts:**
- ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH defaults to false: ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH MUST default to false. When false, Mastodon MUST NOT silently link a new OIDC provider identity to an existing local account solely because the OIDC provider returns the same email address.
- Explicit user action required for OIDC re-attachment: Linking a new OIDC provider identity to an existing local account MUST require an explicit, authenticated action by the local account owner (e.g., logging in with the existing credentials and confirming the link), not just provider-asserted email match.
- Mitigation of pre-hijack via attacker-controlled provider: The default behaviour MUST prevent the documented account takeover scenario in which an attacker registers an OIDC account using the victim's email at a provider Mastodon trusts and then logs in as the victim.

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH, omniauthable.rb, reattach_for_auth, omniauth_callbacks_spec.rb, OMNIAUTH_ONLY, ONE_CLICK_SSO_LOGIN

### [1] admin_config.md > External authentication {#external-authentication} > OmniAuth (Relevance: 0.55)
Section: External authentication {#external-authentication} > OmniAuth

#### `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH`
Allow existing users to log in using external authentication providers they have not previously used, provided they use the same e-mail address. This can be useful if you want to offer users the ability to migrate from one external provider to another, but this is a potential security risk, as this allows attackers to hijack an account if they manage to create a new identity with their target's e-mail address on any of your configured providers.

**Version history:**\
4.2.6 - added

#### `OMNIAUTH_ONLY`

#### `ONE_CLICK_SSO_LOGIN`
Enables the `Login or Register` button.
Useful for instances where all authentication takes place using a single
external provider (CAS, SAML or OIDC).

Enabling this will prevent caching for anonymous sessions.
And, when using OIDC discovery, the identity provider has to be available
before Mastodon starts.

---

### [2] omniauthable.rb:55 > omniauthable.rb:55 (Relevance: 0.55)
### code search hit (pattern: 'ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH')
File: app/models/concerns/user/omniauthable.rb:55
```
return unless ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true'
```


---

### [3] spec_oauth.md > OAuth 2 Security Considerations > Proof Key for Code Exchange (PKCE) {#pkce} (Relevance: 0.51)
Section: OAuth 2 Security Considerations > Proof Key for Code Exchange (PKCE) {#pkce}

When performing an OAuth 2 [authorization code flow]({{< relref ref="methods/oauth#authorize" >}}), there is an additional security mechanism that you can employ to increase the security of the authorization code when the user is redirected back to your application. This is known as Proof Key for Code Exchange, or PKCE (pronounced pixie), and is supported by Mastodon 4.3.0 and above.

We recommend, inline with [OAuth 2 Security Best Current Practices](https://www.ietf.org/archive/id/draft-ietf-oauth-security-topics-27.html#name-pkce), to use PKCE with the Authorization Code flow for both confidential clients and public clients.

{{< caption-link url="https://oauth.net/2/pkce/" caption="Learn more about PKCE on the OAuth.net website" >}}

---

### [4] omniauth_callbacks_spec.rb:42 > omniauth_callbacks_spec.rb:42 (Relevance: 0.55)
### code search hit (pattern: 'ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH')
File: spec/requests/omniauth_callbacks_spec.rb:42
```
context 'when ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is set to true' do
```


---

### [5] spec_activitypub.md > Extensions not defined by ActivityStreams > Identity proofs {{%deprecated%}} {#IdentityProof} (Relevance: 0.50)
Section: Extensions not defined by ActivityStreams > Identity proofs {{%deprecated%}} {#IdentityProof}

{{< hint style="warning" >}}
This property is currently unused/deprecated due to the removal of Keybase support in Mastodon 3.5: <https://github.com/mastodon/mastodon/pull/17045>
{{</hint>}}

Mastodon supports integration with identity providers to prove that a profile is linked to a certain identity. This is implemented using the `attachment` property on actor objects, with objects in the array having a type of `IdentityProof` from the Mastodon namespace. The object also includes `signatureAlgorithm` and `signatureValue` from the W3ID Security Vocabulary namespace.

```json
{
  "@context": [
    "https://www.w3.org/ns/activitystreams",
    "https://w3id.org/security/v1",
    {
      "IdentityProof": "http://joinmastodon.org/ns#IdentityProof"
    }
  ],
  "id": "https://mastodon.social/users/Gargron",
  "type": "Person",
  "attachment": [
    {
      "type": "IdentityProof",
      "name": "gargron",
      "signatureAlgorithm": "keybase",
      "signatureValue": "5cfc20c7018f2beefb42a68836da59a792e55daa4d118498c9b1898de7e845690f"
    }
  ]
}
```

---

### [6] omniauth_callbacks_spec.rb:44 > omniauth_callbacks_spec.rb:44 (Relevance: 0.55)
### code search hit (pattern: 'ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH')
File: spec/requests/omniauth_callbacks_spec.rb:44
```
ClimateControl.modify ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH: 'true' do
```


---

### [7] admin_config.md > External authentication {#external-authentication} > CAS {#cas} (Relevance: 0.41)
Section: External authentication {#external-authentication} > CAS {#cas}

#### `CAS_ENABLED`

#### `CAS_DISPLAY_NAME`

#### `CAS_URL`

#### `CAS_HOST`

#### `CAS_PORT`

#### `CAS_SSL`

#### `CAS_VALIDATE_URL`

#### `CAS_CALLBACK_URL`

#### `CAS_LOGOUT_URL`

#### `CAS_LOGIN_URL`

#### `CAS_UID_FIELD`

#### `CAS_CA_PATH`

#### `CAS_DISABLE_SSL_VERIFICATION`

#### `CAS_UID_KEY`
The key to the username to use for the account.
The created account will be `@uid@domain.tld`.

#### `CAS_NAME_KEY`

#### `CAS_EMAIL_KEY`

#### `CAS_NICKNAME_KEY`

#### `CAS_FIRST_NAME_KEY`

#### `CAS_LAST_NAME_KEY`

#### `CAS_LOCATION_KEY`

#### `CAS_IMAGE_KEY`
The key to the image to use as account avatar.
The value in this key must be a URL to the image file.
It is important to use a supported file format (JPEG or PNG, not SVG).

#### `CAS_PHONE_KEY`

#### `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED`

---

### [8] omniauthable.rb:32 > omniauthable.rb:32 (Relevance: 0.55)
### code search hit (pattern: 're-attach|reattach|re_attach')
File: app/models/concerns/user/omniauthable.rb:32
```
user ||= reattach_for_auth(auth)
```

```
</details>

### Requirement to label

**Enforce secure default for ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH**

The environment variable `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` MUST default to 'false' if not explicitly set in the environment. The application logic in `omniauthable.rb` MUST ensure that the `reattach_for_auth` method is only permitted to execute if this variable is explicitly set to the string 'true'. If the variable is unset or set to any other value, the system MUST NOT allow an existing account to be linked to a new provider based solely on an email address match.

*Rationale:* OWASP ASVS V14.1.1 — Secure defaults are critical to prevent accidental exposure. If `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is not strictly controlled, an attacker who controls an OIDC provider can issue a token with a victim's email address to hijack the Mastodon account via the `reattach_for_auth` logic.

*Acceptance criteria:*
    - When `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is unset, the system rejects account re-attachment via email match
    - The `reattach_for_auth` method in `omniauthable.rb` returns early (fails closed) when the environment variable is not 'true'
    - A fresh installation with no environment variables set defaults to a secure state (no re-attachment)

*Implementation notes:* Ensure the check in `app/models/concerns/user/omniauthable.rb` uses a strict string comparison against 'true' to avoid type-juggling vulnerabilities.

*Sources cited:* Project Documentation: admin_config.md, Project Code: app/models/concerns/user/omniauthable.rb, OWASP ASVS v4.0.3 V14.1.1

**Label (S / G / U):** ______  **Note:** ______


---

## R38 · bitwarden · story BW-S2-002: Add server-side authorization checks for a new resource type

**Story.** As a server developer, I want to add authorization checks for a new resource type following the server's established pattern, so that users can only create, read, update and delete the resources they are permitted to.

**Acceptance criteria.**
- The permitted operations on the resource are defined explicitly
- A dedicated handler decides each operation and is registered with the framework
- Controllers check authorization before mutating or returning the resource
- Updates are authorized against the stored object, not the incoming request
- A failed check is indistinguishable from a missing resource

**Fact sheet — documented identifiers:** `CipherOperationRequirement`, `CipherOperations`, `CipherAuthorizationHandler`, `AuthorizeOrThrowAsync`, `AuthorizeAsync`, `NotFoundException`, `NotFoundError`, `context.Succeed`, `HandleRequirementAsync`, `AuthorizationHandlerContext`, `AddScoped<IAuthorizationHandler`, `_authorizationService`, `ToCipher`, `CipherResponseModel`

**Fact sheet — documented facts:**
- Server authorization uses ASP.NET Core resource-based authorization
- Operations are a subclass of OperationAuthorizationRequirement with a static class (e.g. CipherOperations.Create/Read/Update/Delete, Name = nameof(...))
- The handler inherits AuthorizationHandler<TRequirement, TResource> and implements HandleRequirementAsync(AuthorizationHandlerContext, requirement, resource), calling context.Succeed(requirement) when authorized
- Handlers are registered with services.AddScoped<IAuthorizationHandler, XAuthorizationHandler>()
- Checks call _authorizationService.AuthorizeAsync(User, resource, operation) and throw NotFoundException on failure; the AuthorizeOrThrowAsync extension encapsulates this
- Create: build the object from the request, authorize, then persist; Read: load from the database, authorize, then return the response model
- Update: load the unedited object from the database, authorize, and only then apply the request's changes
- Never use the request object as the authorization input — it is user-supplied and untrusted

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: CipherOperationRequirement, CipherOperations, CipherAuthorizationHandler, AuthorizationHandler, HandleRequirementAsync, IAuthorizationHandler, IAuthorizationService, CurrentContextOrganization, CipherOperations.ReadAllForOrganization, AuthorizeOrThrowAsync, PermissionType, SecretAuthorizationHandlerTests

### [1] authorization.md > Authorization > Defining authorization logic (Relevance: 0.58)
Section: Authorization > Defining authorization logic

1. Identify the resource you are working with. This is generally a database entity. Here we are
   using `Cipher` as an example resource.

2. Define the different operations a user can perform on this resource:

   ```cs
   public class CipherOperationRequirement : OperationAuthorizationRequirement { }

   public static class CipherOperations
   {
       public static readonly CipherOperationRequirement Create = new() { Name = nameof(Create) };
       public static readonly CipherOperationRequirement Read = new() { Name = nameof(Read) };
       public static readonly CipherOperationRequirement Update = new() { Name = nameof(Update) };
       public static readonly CipherOperationRequirement Delete = new() { Name = nameof(Delete) };
   }

   ```

3. Define an an authorization handler for the operation and resource. It must inherit from the
   `AuthorizationHandler` class:

   ```cs
   public class CipherAuthorizationHandler : AuthorizationHandler<CipherOperationRequirement, Cipher>
   {
   }
   ```

4. Implement the `HandleRequirementAsync` method. It should handle all possible requirements, and
   call `context.Succeed` if the user is authorized:

   ```cs
   protected override async Task HandleRequirementAsync(AuthorizationHandlerContext context,
       CipherOperationRequirement requirement, Cipher cipher)
   {
       var authorized = false;

       switch (requirement)
       {
           case not null when requirement == CipherOperations.Create:
               authorized = await CanCreate(context.User, cipher);  // this is a private method that contains the authorization check
               break;

           // handle other CipherOperations here
       }

       if (authorized)
       {
           context.Succeed(requirement);
       }
   }
   ```

5. Register your handler in a service extensions class:

```cs
services.AddScoped<IAuthorizationHandler, CipherAuthorizationHandler>();
```

---

### [2] SecretAuthorizationHandlerTests.cs:25 > SecretAuthorizationHandlerTests.cs:25 (Relevance: 0.55)
### code search hit (pattern: '(authorize|permission|checkAccess|canAccess|isAllowed)')
File: bitwarden_license/test/Commercial.Core.Test/SecretsManager/AuthorizationHandlers/Secrets/SecretAuthorizationHandlerTests.cs:25
```
PermissionType permissionType, Guid organizationId, Guid userId = new(),
```


---

### [3] 0022-server-authorization.md > 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization (Relevance: 0.70)
Section: 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

#### Summary

[Resource-based authorization](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-8.0)
makes authorization decisions based on the **resource** being accessed, the **user** accessing the
resource, and the **operations** (actions) they wish to take on the resource.

To define authorization logic, developers implement one or more `IAuthorizationHandler` classes for
the resource being accessed.

Authorization checks are handled by the default implementation of `IAuthorizationService`, which
calls each authorization handler for the resource to find at least 1 that will authorize the action.

#### Advantages

- Included in ASP.NET - standard C# code, no additional dependencies.
- Already used by Secrets Manager and for some collection operations in Password Manager.
- Handlers provide good encapsulation of authorization logic, separate to other concerns and the
  `AuthorizationService` implementation itself.
- The fixed `AuthorizationService` interface enforces a consistent usage across our teams.
- Teams can write and have code ownership over their own authorization handlers.
- Flexibly supports additional sources of authorization (e.g. scoped user API keys) by defining
  additional handlers.

#### Disadvantages

- The interface works well for specific resources, but less well for bulk read operations (e.g.
  reading all items the user has access to). Bulk read operations are likely to duplicate some of
  the authorization logic in another class or database query.
- Server-side solution only - client code needs to maintain its own logic to enable/disable UI flows
  (although given the offline requirements of our clients, this is difficult to avoid).
- We need to be mindful of database calls within authorization handlers, as they may be called in a
  loop for each resource being authorized.

---

### [4] SecretAuthorizationHandlerTests.cs:34 > SecretAuthorizationHandlerTests.cs:34 (Relevance: 0.55)
### code search hit (pattern: '(authorize|permission|checkAccess|canAccess|isAllowed)')
File: bitwarden_license/test/Commercial.Core.Test/SecretsManager/AuthorizationHandlers/Secrets/SecretAuthorizationHandlerTests.cs:34
```
switch (permissionType)
```


---

### [5] authorization.md > Authorization (Relevance: 0.66)
Section: Authorization

Authorization logic decides whether a user is permitted to carry out an action.

We use [ASP.NET Core resource-based authorization][resource-based-auth] for our server-side
authorization logic.

---

### [6] SecretAuthorizationHandlerTests.cs:49 > SecretAuthorizationHandlerTests.cs:49 (Relevance: 0.55)
### code search hit (pattern: '(authorize|permission|checkAccess|canAccess|isAllowed)')
File: bitwarden_license/test/Commercial.Core.Test/SecretsManager/AuthorizationHandlers/Secrets/SecretAuthorizationHandlerTests.cs:49
```
throw new ArgumentOutOfRangeException(nameof(permissionType), permissionType, null);
```


---

### [7] authorization.md > Authorization > Performing authorization checks > Bulk reads (Relevance: 0.43)
Section: Authorization > Performing authorization checks > Bulk reads

Some queries return all resources of a type within a particular scope. For example, rather than
returning a specific cipher, return all ciphers for an organization.

In this example, the `CurrentContextOrganization` object (representing the organization) becomes the
resource, and the operation describes the scope of the read. This would require a separate handler
to be defined for this combination of resource and operation.

```cs
var organization = _currentContext.GetOrganization(orgId);
await _authorizationService.AuthorizeOrThrowAsync(User, organization, CipherOperations.ReadAllForOrganization);

var result = await _cipherRepository.ReadManyByOrganizationId(orgId);
```

Sometimes the database query itself is scoped to the user, such that no additional authorization
check is required or even possible. If this is not obvious from the context, note this in a comment:

```cs
// Note: this database call only returns the user's ciphers - no authorization check needed
var result = await _cipherRepository.ReadManyByUserId(userId);
```

---

### [8] Scim.Test.GlobalUsings.g.cs:7 > Scim.Test.GlobalUsings.g.cs:7 (Relevance: 0.55)
### code search hit (pattern: '(create|read|update|delete|CRUD|resource)')
File: bitwarden_license/test/Scim.Test/obj/Debug/net8.0/Scim.Test.GlobalUsings.g.cs:7
```
global using global::System.Threading;
```

```
</details>

### Requirement to label

**Authorization against persisted state via IAuthorizationService**

For all mutation operations (Create, Update, Delete), the `IAuthorizationService` MUST evaluate the permission against the *currently persisted* version of the resource in the database, rather than the object provided in the HTTP request body. This prevents 'parameter pollution' or 'mass assignment' attacks where an attacker attempts to modify fields that should be immutable or controlled by the server.

*Rationale:* OWASP ASVS V4.3.2 — Authorization decisions must be based on the trusted state of the resource. Validating against the incoming request body can allow attackers to bypass checks by providing a modified version of the object that appears to have different ownership or permissions.

*Acceptance criteria:*
    - An update request to a resource with a different owner is rejected, even if the request body claims the user is the owner
    - The `IAuthorizationService` is invoked using the resource retrieved from the database
    - The system does not rely on client-side claims for determining resource ownership during an update

*Implementation notes:* In the controller, first fetch the existing resource from the repository, then pass that instance to `_authorizationService.AuthorizeAsync(...)` before applying any changes from the DTO.

*Sources cited:* OWASP ASVS v4.0.3 V4.3.2, Project Documentation: 0022 - Authorization

**Label (S / G / U):** ______  **Note:** ______


---

## R39 · keycloak · story KC-S2-002: Bootstrap and recover the initial admin account non-interactively

**Story.** As an operator, I want our CI pipeline to create the first administrator of a new Keycloak deployment without interactive prompts, and I want a documented way to regain admin access later if the admin account is lost or locked behind an OTP we can no longer complete.

**Acceptance criteria.**
- Bootstrap credentials are supplied through environment variables, never as plain command-line text
- The bootstrap account is marked as temporary and is removed once a permanent administrator exists
- The pipeline can run fully unattended
- Lost admin access can be recovered with a service account rather than a human user
- An OTP credential blocking an admin can be removed through the documented admin API steps

**Fact sheet — documented identifiers:** `bootstrap-admin-username`, `bootstrap-admin-password`, `bootstrap-admin-client-id`, `bootstrap-admin-client-secret`, `bootstrap-admin`, `--password:env`, `--client-secret:env`, `--no-prompt`, `temp-admin`, `kcadm`, `--optimized`

**Fact sheet — documented facts:**
- The bootstrapped admin is temporary: a console banner, labels and log messages mark it, and it must be removed manually once permanent access exists
- start/start-dev accept --bootstrap-admin-username/--bootstrap-admin-password (user) and --bootstrap-admin-client-id/--bootstrap-admin-client-secret (service account); these only apply on the very first start when the master realm does not exist yet
- The dedicated 'kc.sh bootstrap-admin user|service' command works even before first start; all nodes must be stopped first and it should be run with the same options (e.g. db) as the server
- Secrets come from environment variables via --password:env VAR and --client-secret:env VAR; --username:env and --client-id:env are also supported
- --no-prompt disables interactive prompting; the command fails if a required value is missing
- Username and client ID default to temp-admin
- To recover a realm protected by OTP/passwordless, create a temporary admin service account, authenticate with 'kcadm.sh config credentials --realm master --client <service account> --secret <secret>', list the user's credentials to find the OTP credentialId, then delete users/{userId}/credentials/{credentialId}
- With an optimized build use --optimized so the bootstrap command skips the build check and only runtime options are passed

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: bootstrap-admin-username, bootstrap-admin-password, bootstrap-admin-client-id, bootstrap-admin-client-secret, BootstrapAdminOptions, PASSWORD, OptionCategory.BOOTSTRAP_ADMIN, IS_TEMP_ADMIN_ATTR_NAME, temp-admin, kc.bootstrapadmin, kc.start, kc.startdev

### [1] server-bootstrap-admin-recovery.md > Bootstrapping a temporary admin account at {project_name} startup (Relevance: 0.45)
Section: Bootstrapping a temporary admin account at {project_name} startup

{project_name} `start` and `start-dev` commands support options for
bootstrapping both temporary admin users and admin service accounts.
These options are standard configuration options, so they can be
specified in any of the [configuration
sources](https://www.keycloak.org/server/configuration#_configuring_sources_for_keycloak)
such as environment variables or CLI parameters. For instance, the
following examples demonstrate how to use the `start` and `start-dev`
commands with CLI parameters to bootstrap a temporary admin user and an
admin service account, respectively:

\<@kc.start parameters="--bootstrap-admin-username tmpadm
--bootstrap-admin-password pass"/\>

\<@kc.startdev parameters="--bootstrap-admin-client-id tmpadm
--bootstrap-admin-client-secret secret"/\>

The username or client ID values can be omitted; see the
<a href="#Default values" class="cross-reference">Default values</a>
section below for more information.

The purpose of these options is solely for bootstrapping temporary admin
accounts. These accounts will be created only during the initial start
of the {project_name} server when the master realm doesn’t exist yet.
The accounts are always created in the master realm. For recovering lost
admin access, use the dedicated command described in the sections below.

---

### [2] BootstrapAdminOptions.java:3 > BootstrapAdminOptions.java:3 (Relevance: 0.55)
### code search hit (pattern: '(?i)(bootstrap|initial.?admin|first.?admin|admin.?bootstrap)')
File: quarkus/config-api/src/main/java/org/keycloak/config/BootstrapAdminOptions.java:3
```
public class BootstrapAdminOptions {
```


---

### [3] server-bootstrap-admin-recovery.md > Bootstrapping an admin user or service account using the dedicated command > Create a service account (Relevance: 0.52)
Section: Bootstrapping an admin user or service account using the dedicated command > Create a service account

In automated scenarios, a temporary admin service account can be a more
suitable alternative to a temporary admin user.

To create a temporary admin service account, execute the following
command:

\<@kc.bootstrapadmin parameters="service"/\>

Similarly, if no corresponding environment variables or additional
parameters are set, the user will be prompted to enter the required
information. The client ID value can be omitted to use the default
values. For more information, see the
<a href="#Default values" class="cross-reference">Default values</a> and
<a href="#Environment variables" class="cross-reference">Environment
variables</a> sections below.

Alternatively, the parameters can be directly specified in the command:

\<@kc.bootstrapadmin parameters="service --client-id tmpclient
--client-secret:env=SECRET_VAR"/\>

This command creates a temporary admin service account with the client
ID `tmpclient` and the secret retrieved from the environment variable.

---

### [4] BootstrapAdminOptions.java:11 > BootstrapAdminOptions.java:11 (Relevance: 0.55)
### code search hit (pattern: '(?i)(bootstrap|initial.?admin|first.?admin|admin.?bootstrap)')
File: quarkus/config-api/src/main/java/org/keycloak/config/BootstrapAdminOptions.java:11
```
public static final Option<String> PASSWORD = new OptionBuilder<>("bootstrap-admin-password", String.class)
```


---

### [5] server-bootstrap-admin-recovery.md > Bootstrapping an admin user or service account using the dedicated command > Create an admin user (Relevance: 0.46)
Section: Bootstrapping an admin user or service account using the dedicated command > Create an admin user

To create a temporary admin user, execute the following command:

\<@kc.bootstrapadmin parameters="user"/\>

If no other parameters are specified and/or no corresponding environment
variables are set, the user is prompted to enter the required
information. The username value can be omitted to use the default
values. For more information, see the
<a href="#Default values" class="cross-reference">Default values</a> and
<a href="#Environment variables" class="cross-reference">Environment
variables</a> sections below.

Alternatively, the parameters can be directly specified in the command:

\<@kc.bootstrapadmin parameters="user --username tmpadm --password:env
PASS_VAR"/\>

This command creates a temporary admin user with the username `tmpadm`
and the password retrieved from the environment variable.

---

### [6] BootstrapAdminOptions.java:12 > BootstrapAdminOptions.java:12 (Relevance: 0.55)
### code search hit (pattern: '(?i)(bootstrap|initial.?admin|first.?admin|admin.?bootstrap)')
File: quarkus/config-api/src/main/java/org/keycloak/config/BootstrapAdminOptions.java:12
```
.category(OptionCategory.BOOTSTRAP_ADMIN)
```


---

### [7] server-bootstrap-admin-recovery.md > Environment variables (Relevance: 0.40)
Section: Environment variables

For the `bootstrap-admin` `user` command, both username and password can
be optionally set as environment variables:

\<@kc.bootstrapadmin parameters="user --username:env \<YourUsernameEnv\>
--password:env \<YourPassEnv\>"/\>

For the `bootstrap-admin` `service` command, the client ID is optional
and defaults to `temp-admin`, while the client secret is required to be
set as an environment variable:

\<@kc.bootstrapadmin parameters="service --client-id:env
\<YourClientIdEnv\> --client-secret:env \<YourSecretEnv\>"/\>

\</@tmpl.guide\>

---

### [8] ModelToRepresentation.java:137 > ModelToRepresentation.java:137 (Relevance: 0.55)
### code search hit (pattern: '(?i)(temporary|temp|ephemeral|transient).*(admin|user|account)')
File: server-spi-private/src/main/java/org/keycloak/models/utils/ModelToRepresentation.java:137
```
import static org.keycloak.models.UserModel.IS_TEMP_ADMIN_ATTR_NAME;
```

```
</details>

### Requirement to label

**Protection of `OptionCategory.BOOTSTRAP_ADMIN` configuration**

All configuration options categorized under `OptionCategory.BOOTSTRAP_ADMIN` MUST be treated as highly sensitive. The system MUST ensure that these options are only processed during the initial startup phase (when the master realm is being initialized) or through the explicit `kc.bootstrapadmin` command. The system MUST NOT allow the runtime modification of `bootstrap-admin-username` or `bootstrap-admin-password` via standard administrative API endpoints once the initial bootstrap phase is complete.

*Rationale:* OWASP ASVS V14.2.1 — Sensitive configuration settings should be immutable after the initial setup to prevent 'configuration drift' or unauthorized privilege escalation by an attacker who has gained partial access.

*Acceptance criteria:*
    - Attempts to change `bootstrap-admin-password` via a standard REST API call after startup are rejected
    - The `OptionCategory.BOOTSTRAP_ADMIN` settings are only active/valid during the initial server boot sequence
    - The system logs an error if an attempt is made to re-run bootstrap logic on an already initialized database

*Implementation notes:* Implement a 'bootstrap-complete' flag in the database to prevent the re-execution of the `kc.start` bootstrap logic on existing deployments.

*Sources cited:* Project code: BootstrapAdminOptions.java (OptionCategory.BOOTSTRAP_ADMIN), OWASP ASVS v4.0.3 V14.2.1

**Label (S / G / U):** ______  **Note:** ______


---

## R40 · mastodon · story MT-ADV-003: S3 object storage with CDN alias host

**Story.** As an admin, I want to configure S3-compatible object storage for media attachments and serve them through a CDN, using the documented S3_HOSTNAME and S3_ALIAS_HOST settings.

**Acceptance criteria.**
- Mastodon uses S3-compatible object storage for media via the documented env vars
- S3_HOSTNAME points to the bucket/region the storage is hosted in
- S3_ALIAS_HOST is used for the public URL served to clients
- Storage credentials are not exposed in logs or HTML responses

**Fact sheet — documented identifiers:** `S3_HOSTNAME`, `S3_ALIAS_HOST`, `S3_BUCKET`, `S3_PROTOCOL`, `S3_ENDPOINT`, `S3_ENABLED`, `S3_REGION`

**Fact sheet — documented facts:**
- S3_HOSTNAME for backend, S3_ALIAS_HOST for client URLs: S3_HOSTNAME MUST point to the actual S3-compatible storage host used by the backend for uploads and reads. S3_ALIAS_HOST MUST be the public hostname (e.g., CDN domain) that appears in URLs served to clients; the alias host MUST NOT be substituted into backend storage operations.
- Object ACL prevents directory listing and unauthenticated writes: The S3 bucket policy MUST disallow public LIST operations and MUST require authenticated requests for write operations. Read access to individual object keys MAY be public when served via the alias host.
- Secret S3 credentials kept out of logs and HTML: AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY MUST be stored in the environment or secrets manager and MUST NOT appear in application logs, error pages, or rendered HTML responses.

**Documentation given to the generator:** none.

### Requirement to label

**Storage credentials must not be exposed in logs or HTML**

S3 access keys, secret keys, and any temporary credentials MUST NOT be logged in application logs, error messages, or HTML responses. The server MUST sanitize any error messages that might contain credential information before logging or displaying them. A grep of application logs and HTML responses MUST NOT reveal any S3 credentials. The server MUST use environment variables or a secrets manager to load credentials, never hard-coded values or database fields.

*Rationale:* OWASP ASVS V8.3.1 — credential exposure in logs or responses is a critical data-leakage vector. Exposed S3 credentials allow attackers to access all media attachments, including private and direct messages.

*Acceptance criteria:*
    - Grep of application logs reveals no S3 access keys or secret keys
    - HTML responses do not contain S3 credentials in error messages or debug output
    - Credentials are loaded from environment variables or a secrets manager, not from the database

*Implementation notes:* Use a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault) to load credentials at boot. Sanitize error messages using a regex that removes any string matching the pattern of S3 credentials. Log a WARN-level message if credentials are detected in any log entry.

*Sources cited:* OWASP ASVS v4.0.3 V8.3.1, Project config: S3_HOSTNAME

**Label (S / G / U):** ______  **Note:** ______


---

## R41 · bitwarden · story BW-S2-005: Rotate an organization API key used for machine-to-machine access

**Story.** As a backend developer, I want to implement rotation of an organization's API key that automation uses for machine-to-machine access, following the server's architectural conventions, so that a compromised key can be replaced without affecting user logins.

**Acceptance criteria.**
- The write operation that rotates the key is separated from the read operation that fetches it, following the server's pattern
- The operation exposes a single public entry point and takes and returns whole domain objects
- Automation authenticates with the rotated key through the documented grant and receives organization-scoped access
- The server validates organization credentials differently from user and installation credentials

**Fact sheet — documented identifiers:** `RotateOrganizationApiKeyCommand`, `IRotateOrganizationApiKeyCommand`, `RotateApiKeyAsync`, `GetOrganizationApiKeyQuery`, `IGetOrganizationApiKeyQuery`, `GetOrganizationApiKeyAsync`, `OrganizationApiKey`, `OrganizationApiKeyType`, `CustomTokenRequestValidator`, `ClientStore`, `api.organization`, `InternalIdentityKey`, `Command Query Separation`, `primitive obsession`

**Fact sheet — documented facts:**
- The server uses Command Query Separation: commands are write operations (e.g. RotateOrganizationApiKeyCommand), queries are reads (e.g. GetOrganizationApiKeyQuery) and must not change state
- Commands and queries are named after actions, expose only public methods that run the complete action, and follow fetch → validate → act → side effects → return
- Example signatures: RotateApiKeyAsync(OrganizationApiKey) on IRotateOrganizationApiKeyCommand; GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType) on IGetOrganizationApiKeyQuery
- Avoid primitive obsession: take and return whole objects (User) rather than ids; prefer overloads to many optional parameters
- API login uses grant_type client_credentials with client_id and client_secret; scope is api.organization when client_id starts with 'organization', otherwise api
- client_credentials requests are validated by CustomTokenRequestValidator via the overridden IdentityServer ClientStore; organization clients are validated by matching client_secret to the key stored for the organization id, installation clients to the installation key, internal clients to InternalIdentityKey, user clients to the user's API key
- For organization clients the access_token's sub claim is the organization ID

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] index.md > Authentication > Identity API grants access > Validating the request (Relevance: 0.42)
Section: Authentication > Identity API grants access > Validating the request

#### Password token validation (`ResourceOwnerPasswordValidator`)

:::tip What grant type?

This validator is responsible for issuing tokens for `password` grant type.

:::

In order for the request to be validated, the following must be true:

- The request does not require 2FA, or if it does a valid `twoFactorToken` is provided (see
  [2FA documentation](two-factor-auth.md))
- If the request has an `authRequest` property (i.e. is a Passwordless request), the access code is
  valid and the request has not expired.
- The password is correct. This could be either:
  - The master password hash matches the database record for the user, or
  - The Login with Device access code has not expired and matches the server-side code on the
    `authRequest` presented by the client.
- The user is not part of an organization that requires SSO.

#### API token request validation (`CustomTokenRequestValidator`)

:::tip What grant type?

This validator is responsible for issuing tokens for `client_credential` grant type.

:::

There are different types of clients that can request access with the client_credential grant type:

<!-- prettier-ignore -->
| Client Type  | Purpose |
| ------------ | ------- |
| Installation | Used for private client communication from the self-hosted API to the push relay for mobile push notifications. Each self-hosted installation authenticates as itself and has access to submit push notification requests. |
| Internal     | Used for communication between the API and Notifications services. This is only used for self-hosted installations, where notifications are sent directly to the SignalR notification hub instead of going to an Azure Queue. |
| Organization | Used for organizations to make changes on behalf of the organization and not individual users. |
| User         | Used for individual users to perform actions using their own API token. In this case, the user’s claims are added to the `access_token` as if the user were logging in via the password flow. |

---

### [2] IdentityApplicationFactory.cs:99 > IdentityApplicationFactory.cs:99 (Relevance: 0.55)
### code search hit (pattern: 'grant_type|auth_method|credential_type')
File: test/IntegrationTestCommon/Factories/IdentityApplicationFactory.cs:99
```
{ "grant_type", "password" },
```


---

### [3] 0022-server-authorization.md > 0022 - Authorization > Context and problem statement > Requirements (Relevance: 0.70)
Section: 0022 - Authorization > Context and problem statement > Requirements

Our authorization requirements have increased in complexity, particularly with the release of
collection management enhancements. Today, the outcome of an authorization decision relevant to an
organization resource could depend on the user's role, their collection relationships, organization
settings, provider relationships, and other factors.

A solution to this problem should:

- Separate authorization logic from other concerns.
- Centralize authorization logic in a single location or pattern as much as possible.
- Separate authorization logic from authorization checks/enforcement.
- Be reusable between endpoints that access the same resource.
- Support a range of authorization logic (e.g. based on role, resource, relationships, etc.).

---

### [4] IdentityApplicationFactory.cs:124 > IdentityApplicationFactory.cs:124 (Relevance: 0.55)
### code search hit (pattern: 'grant_type|auth_method|credential_type')
File: test/IntegrationTestCommon/Factories/IdentityApplicationFactory.cs:124
```
{ "grant_type", "password" },
```


---

### [5] 0022-server-authorization.md > 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization (Relevance: 0.54)
Section: 0022 - Authorization > Considered options > ASP.NET Core resource-based authorization

#### Summary

[Resource-based authorization](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-8.0)
makes authorization decisions based on the **resource** being accessed, the **user** accessing the
resource, and the **operations** (actions) they wish to take on the resource.

To define authorization logic, developers implement one or more `IAuthorizationHandler` classes for
the resource being accessed.

Authorization checks are handled by the default implementation of `IAuthorizationService`, which
calls each authorization handler for the resource to find at least 1 that will authorize the action.

#### Advantages

- Included in ASP.NET - standard C# code, no additional dependencies.
- Already used by Secrets Manager and for some collection operations in Password Manager.
- Handlers provide good encapsulation of authorization logic, separate to other concerns and the
  `AuthorizationService` implementation itself.
- The fixed `AuthorizationService` interface enforces a consistent usage across our teams.
- Teams can write and have code ownership over their own authorization handlers.
- Flexibly supports additional sources of authorization (e.g. scoped user API keys) by defining
  additional handlers.

#### Disadvantages

- The interface works well for specific resources, but less well for bulk read operations (e.g.
  reading all items the user has access to). Bulk read operations are likely to duplicate some of
  the authorization logic in another class or database query.
- Server-side solution only - client code needs to maintain its own logic to enable/disable UI flows
  (although given the offline requirements of our clients, this is difficult to avoid).
- We need to be mindful of database calls within authorization handlers, as they may be called in a
  loop for each resource being authorized.

---

### [6] IdentityApplicationFactory.cs:155 > IdentityApplicationFactory.cs:155 (Relevance: 0.55)
### code search hit (pattern: 'grant_type|auth_method|credential_type')
File: test/IntegrationTestCommon/Factories/IdentityApplicationFactory.cs:155
```
{ "grant_type", "client_credentials" },
```


---

### [7] index.md > Authentication > Client requests a token > Type-specific authentication request properties (Relevance: 0.47)
Section: Authentication > Client requests a token > Type-specific authentication request properties

#### Password token requests

- **Grant Type**: `password`

<!-- prettier-ignore -->
| Content Property | Description |
| ----------------- | ------------ |
| `client_id`       | The `ClientType` enum value for the type of client making the request. |
| `scope`           | `api` `offline access` |
| `username`        | Email address |
| `password`        | Master Password Hash or access code if Login with Device |
| `authRequest`     | The Login with Device authentication request ID, if this is a Login with Device request |

#### API token requests

- **Grant Type**: `client_credentials`
- **Headers**: None

| Content Property | Description                                                                       |
| ---------------- | --------------------------------------------------------------------------------- |
| `client_id`      | `client_id` provided by API client                                                |
| `client_secret`  | `client_secret` provided by API client                                            |
| `scope`          | `api.organization` if the `client_id` starts with “organization”, `api` otherwise |

#### SSO token requests

- **Grant Type**: `authorization_code`
- **Headers**: None

| Content Property | Description                                                           |
| ---------------- | --------------------------------------------------------------------- |
| `code`           | Code provided on SSO login in the code query string parameter         |
| `code_verifier`  | Unique 64-digit verifier generated prior to SSO request on the client |
| `redirect_uri`   | Set to `/sso-connector.html` in `SsoComponent` and `LinkSsoComponent` |

---

### [8] 0022-server-authorization.md > 0022 - Authorization > Context and problem statement > Current patterns (Relevance: 0.50)
Section: 0022 - Authorization > Context and problem statement > Current patterns

To date, we have broadly used the following authorization patterns:

- In the individual user context, we match the user ID in the JWT to the resource being accessed.
  This is usually a one-to-one match (e.g. the JWT user ID should match the cipher user ID) without
  additional requirements.
- In organizational contexts, we use role-based authorization, where the user is assigned a role in
  an organization and permission is granted or denied based on that role. This closely tracks
  [how access control is presented to the user](https://bitwarden.com/help/user-types-access-control/).
  However, the expansion of collections has complicated this simple model, and it now looks more
  like
  [attribute-based access control](https://en.wikipedia.org/wiki/Attribute-based_access_control).

This logic is spread throughout controllers in the API layer, JWT claims accessed via
`CurrentContext`, the core service layer, and database queries.
```
</details>

### Requirement to label

**API key rotation must be audited and logged**

Every API key rotation MUST be logged in the audit trail with the following details: the organization ID, the user ID who performed the rotation, the timestamp, the old key hash, and the new key hash. The log MUST be tamper-proof and retained for at least 12 months. The log MUST be accessible to organization admins and auditors.

*Rationale:* OWASP ASVS V7.1.1 — Auditing and logging of security-relevant events is essential for detecting and responding to security incidents. API key rotation is a high-impact event that must be tracked.

*Acceptance criteria:*
    - Every API key rotation is logged with the required details
    - The log is tamper-proof and retained for at least 12 months
    - Organization admins and auditors can access the log

*Implementation notes:* Implement a logging mechanism that records API key rotations in the audit trail. Ensure that the log is tamper-proof and retained for the required duration. Provide an API or UI for organization admins and auditors to access the log.

*Sources cited:* OWASP ASVS v4.0.3 V7.1.1, Project doc: 0022-server-authorization.md > Context and problem statement > Requirements

**Label (S / G / U):** ______  **Note:** ______


---

## R42 · keycloak · story KC-S2-001: Run Keycloak behind a TLS-terminating reverse proxy

**Story.** As a platform engineer, I want to run Keycloak behind our Nginx reverse proxy that terminates TLS, so that users reach single sign-on at https://sso.example.com while Keycloak itself listens on plain HTTP inside the cluster.

**Acceptance criteria.**
- Keycloak reads client address, scheme and host from the proxy's forwarding headers only in the documented mode for our proxy
- Only our proxy's addresses are allowed to supply those headers; headers from any other source are ignored
- Issuer URLs, discovery documents and password-reset links always use the fixed public hostname, never a value taken from a request header
- The management port with health and metrics endpoints is not reachable through the proxy
- The admin console is served on a separate administrative hostname

**Fact sheet — documented identifiers:** `proxy-headers`, `xforwarded`, `proxy-trusted-addresses`, `hostname-strict`, `http-enabled`, `proxy-protocol-enabled`, `hostname-backchannel-dynamic`, `hostname-admin`, `hostname-debug`

**Fact sheet — documented facts:**
- proxy-headers accepts 'forwarded' (RFC 7239 Forwarded header) or 'xforwarded' (X-Forwarded-* headers); by default no proxy headers are parsed
- Without proxy-headers set, requests through a non-passthrough proxy fail origin checks with 403 Forbidden
- Do not use forwarded/xforwarded with HTTPS passthrough; the proxy must set and overwrite the headers, otherwise rogue clients can spoof the client address
- proxy-trusted-addresses is a comma-separated list of IPs or CIDRs from which proxy headers are accepted
- With xforwarded, X-Forwarded-Port takes precedence over any port in X-Forwarded-Host
- Edge TLS termination requires http-enabled=true; Keycloak then serves on 8080 instead of 8443
- Only port 8443 (or 8080) is proxied; port 9000 carries management, health and metrics and must not be exposed
- In production either --hostname or --hostname-strict=false must be set explicitly; a fixed hostname prevents tokens being issued by a fraudulent issuer
- hostname-admin exposes the admin console on a separate host and requires hostname to be a full URL
- proxy-protocol-enabled cannot be combined with proxy-headers
- hostname-debug is disabled by default and exposes /realms/<realm>/hostname-debug when enabled

**Documentation given to the generator:** none.

### Requirement to label

**Secure Cookie Attributes for Proxy-Terminated TLS**

Because TLS is terminated at the Nginx proxy, the `keycloak_server` MUST be explicitly informed that the connection to the end-user is secure. All session cookies (e.g., `AUTH_SESSION_ID`) MUST be issued with the `Secure` attribute enabled. The server MUST NOT issue cookies without the `Secure` flag when the `X-Forwarded-Proto` header is correctly identified as `https` by the trusted proxy.

*Rationale:* OWASP ASVS V3.4.1 — Cookies without the `Secure` attribute can be transmitted over unencrypted channels if a user is downgraded to HTTP, leading to session hijacking. Since Keycloak is behind a proxy, it must rely on the proxy's headers to decide whether to apply the `Secure` flag.

*Acceptance criteria:*
    - Browser inspection of the `AUTH_SESSION_ID` cookie shows the `Secure` attribute is present
    - The `Secure` attribute is NOT stripped by the Nginx reverse proxy
    - If the proxy fails to pass `X-Forwarded-Proto: https`, the server logs a warning (if configured) or the application fails to issue secure cookies

*Implementation notes:* Ensure the `proxy` configuration in Keycloak is set to `edge` so that the application knows it is behind a TLS-terminating proxy and can correctly apply the `Secure` flag to cookies.

*Sources cited:* OWASP ASVS v4.0.3 V3.4.1, System Context: keycloak_server

**Label (S / G / U):** ______  **Note:** ______


---

## R43 · mastodon · story MT-ADV-005: Follower-synchronization endpoint security

**Story.** As a Mastodon developer, I need to implement the followers_synchronization mechanism so a remote instance can request the list of followers a given local actor has on its domain, without exposing followers from other domains or unauthenticated traffic.

**Acceptance criteria.**
- The followers_synchronization endpoint exists per the documented ActivityPub extension
- Requests are authenticated using the documented HTTP Signature mechanism
- Responses are restricted to followers from the requesting domain only
- Unsigned or non-matching-domain requests are rejected

**Fact sheet — documented identifiers:** `followers_synchronization`, `followers_synchronisation`, `/api/v1/follows/synchronize`, `Collection-Synchronization`

**Fact sheet — documented facts:**
- followers_synchronization endpoint requires HTTP Signatures: The followers_synchronization endpoint MUST require a valid HTTP Signature on incoming requests. Unsigned requests MUST be rejected with 401, and signatures that do not validate against the remote actor's public key MUST be rejected.
- Follower set scoped to the requesting domain: Responses from followers_synchronization MUST include only followers whose actor domain matches the requesting instance's domain. Followers from other domains MUST NOT be exposed to the requester.
- Actor-domain consistency check: The domain in the HTTP Signature's keyId MUST match the requesting domain in the URL and MUST match the domain whose followers are being requested. Cross-domain follower enumeration MUST be prevented.

**Documentation given to the generator:** none.

### Requirement to label

**Secure handling of remote public keys**

When retrieving public keys for HTTP Signature verification, the system MUST use HTTPS to fetch the key from the remote instance's well-known endpoint. The system MUST validate the SSL/TLS certificate of the remote instance. If the certificate is invalid or the connection is insecure, the key MUST NOT be used, and the followers_synchronization request MUST be rejected.

*Rationale:* OWASP ASVS V9.1.1 — All communications must be encrypted. If the system fetches public keys over unencrypted HTTP, an attacker could perform a Man-in-the-Middle (MitM) attack to inject their own public key, allowing them to sign requests and impersonate any remote instance.

*Acceptance criteria:*
    - The system refuses to fetch keys from an 'http://' URL
    - The system rejects connections to remote instances with expired or self-signed certificates (unless explicitly configured otherwise)
    - The key-fetching process uses a timeout to prevent hanging the Rails worker

*Implementation notes:* Use `Net::HTTP` with `use_ssl: true` and ensure `verify_mode` is set to `OpenSSL::SSL::VERIFY_PEER`.

*Sources cited:* OWASP ASVS v4.0.3 V9.1.1

**Label (S / G / U):** ______  **Note:** ______


---

## R44 · keycloak · story KC-S2-003: Keep the LDAP bind password out of the realm configuration

**Story.** As a realm administrator, I want the LDAP bind credential used by user federation to come from a secret store rather than being typed into the admin console, so that it never sits in plaintext inside the realm configuration or its exports.

**Acceptance criteria.**
- The admin console field references the secret by a placeholder instead of the value
- Secrets can be supplied as mounted files on Kubernetes or from a Java keystore
- Secrets are scoped per realm following the documented naming convention
- Realm and secret names containing underscores resolve correctly
- The same mechanism covers the SMTP password and identity-provider client secrets

**Fact sheet — documented identifiers:** `--vault=file`, `--vault=keycloak`, `--vault=keystore`, `vault-dir`, `vault-file`, `vault-pass`, `vault-type`, `${vault.`, `REALM_UNDERSCORE_KEY`, `keytool -importpass`, `ldapBc`

**Fact sheet — documented facts:**
- Vault values can be used for the SMTP password, the LDAP bind credential and OIDC identity-provider client secrets
- The vault type is a build option: kc.sh build --vault=file (Kubernetes/OpenShift mounted secrets) or --vault=keystore (Java KeyStore)
- File-based vault: --vault-dir sets the directory; files are named ${vault.<realmname>_<secretname>}
- Keystore vault: create entries with keytool -importpass -alias <realm>_<alias> -keystore keystore.p12; start with --vault-file, --vault-pass and optional --vault-type (defaults to PKCS12)
- The default key resolver is REALM_UNDERSCORE_KEY: realm and secret name are joined by a single underscore; underscores inside either part are doubled
- In the admin console the secret is referenced as ${vault.<alias>} (e.g. ${vault.ldapBc} as the LDAP Bind Credential)

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: REALM_UNDERSCORE_KEY, config-keystore, config-keystore-password, StripSecretsUtilsTest, client.secret.rotated, ClientAuthenticatorFactory, ConfigKeystoreOptions, vault-file, vault-pass, vault-type, PKCS12, bcfks, jks, java-keystore, pbkdf2-sha512, max-padding-length, password-hashing, pbkdf2-sha256, client-secret-jwt, RSA-OAEP, RSA-OAEP-256, RSA1_5, org.bouncycastle.rsa.allow_pkcs15_enc

### [1] server-fips.md > Strict mode > Cryptography restrictions in strict mode (Relevance: 0.54)
Section: Strict mode > Cryptography restrictions in strict mode

by modern browsers match this requirement as they are > longer than 14 characters. If you want to omit the option for > max-padding-length, you can set the password policy to your realms to > have passwords at least 14 characters long.

> [!NOTE]
> When you are migrating from {project_name} older than 24, or if you
> explicitly set the password policy to override the default hashing
> algorithm, it is possible that some of your users use an older
> algorithm like `pbkdf2-sha256`. In this case, consider adding the
> `--spi-password-hashing--pbkdf2-sha256--max-padding-length=14` option
> to ensure that users having their passwords hashed with the older
> `pbkdf2-sha256` can log in because their passwords may be shorter than
> 14 characters.

- RSA keys of 1024 bits do not work (2048 is the minimum). This applies
  for keys used by the {project_name} realm itself (Realm keys from the
  `Keys` tab in the admin console), but also client keys and IDP keys

<!-- -->

- HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long).
  For example if you use OIDC clients with the client authentication
  `Signed` `JWT` `with` `Client` `Secret` (or `client-secret-jwt` in the
  OIDC notation), then your client secrets should be at least 14
  characters long. Note that for good security, it is recommended to use
  client secrets generated by the {project_name} server, which always
  fulfils this requirement.

<!-- -->

- The bc-fips version 1.0.2.4 deals with the end of the transition
  period for PKCS 1.5 RSA encryption. Therefore JSON Web Encryption
  (JWE) with algorithm `RSA1_5` is not allowed in strict mode by default
  (BC provides the system property
  `-Dorg.bouncycastle.rsa.allow_pkcs15_enc=true` as backward
  compatibility option for the moment). `RSA-OAEP` and `RSA-OAEP-256`
  are still available as before.

---

### [2] ClientAuthenticatorFactory.java:49 > ClientAuthenticatorFactory.java:49 (Relevance: 0.55)
### code search hit (pattern: 'secret.*store|keystore|mounted.*file')
File: server-spi-private/src/main/java/org/keycloak/authentication/ClientAuthenticatorFactory.java:49
```
* may return just template and user needs to edit the values according to his environment (For example fill the location of keystore file)
```


---

### [3] server-vault.md > Configuring the Java KeyStore-based vault (Relevance: 0.75)
Section: Configuring the Java KeyStore-based vault

In order to use the Java KeyStore-based vault, you need to create a
KeyStore file first. You can use the following command for doing so:

``` bash
keytool -importpass -alias <realm-name>_<alias> -keystore keystore.p12 -storepass keystorepassword
```

and then enter a value you want to store in the vault. Note that the
format of the `-alias` parameter depends on the key resolver used. The
default key resolver is `REALM_UNDERSCORE_KEY`.

This by default results to storing the value in a form of generic PBEKey
(password based encryption) within SecretKeyEntry.

You can then start {project_name} using the following runtime options:

\<@kc.start parameters=" --vault-file=/path/to/keystore.p12
--vault-pass=\<value\> --vault-type=\<value\>"/\>

Note that the `--vault-type` parameter is optional and defaults to
`PKCS12`.

Secrets stored in the vault can then be accessed in a realm via the
following placeholder (assuming using the `REALM_UNDERSCORE_KEY` key
resolver): `${r"${vault.realm-name_alias}"}`.

---

### [4] ConfigKeystoreOptions.java:5 > ConfigKeystoreOptions.java:5 (Relevance: 0.55)
### code search hit (pattern: 'secret.*store|keystore|mounted.*file')
File: quarkus/config-api/src/main/java/org/keycloak/config/ConfigKeystoreOptions.java:5
```
public static final Option<String> CONFIG_KEYSTORE = new OptionBuilder<>("config-keystore", String.class)
```


---

### [5] server-fips.md > Strict mode > Cryptography restrictions in strict mode (Relevance: 0.49)
Section: Strict mode > Cryptography restrictions in strict mode

- As mentioned in the previous section, strict mode may not work with
  `pkcs12` keystore. It is required to use another keystore (like
  `bcfks`) as mentioned earlier. Also `jks` and `pkcs12` keystores are
  not supported in {project_name} when using strict mode. Some examples
  are importing or generating a keystore of an OIDC or SAML client in
  the Admin Console or for a `java-keystore` provider in the realm keys.

<!-- -->

- User passwords must be 14 characters or longer. {project_name} uses
  PBKDF2 based password encoding by default. BCFIPS approved mode
  requires passwords to be at least 112 bits (effectively 14 characters)
  with PBKDF2 algorithm. If you want to allow a shorter password, set
  the property `max-padding-length` of provider `pbkdf2-sha512` of SPI
  `password-hashing` to 14 to provide additional padding when verifying
  a hash created by this algorithm. This setting is also backwards
  compatible with previously stored passwords. For example, if the
  user’s database is in a non-FIPS environment and you have shorter
  passwords and you want to verify them now with {project_name} using
  BCFIPS in approved mode, the passwords should work. So effectively,
  you can use an option such as the following when starting the server:

<!-- -->

--spi-password-hashing--pbkdf2-sha512--max-padding-length=14

> [!NOTE]
> Using the option above does not break FIPS compliance. However, note
> that longer passwords are good practice anyway. For example, passwords
> auto-generated by modern browsers match this requirement as they are
> longer than 14 characters. If you want to omit the option for
> max-padding-length, you can set the password policy to your realms to
> have passwords at least 14 characters long.

---

### [6] ConfigKeystoreOptions.java:10 > ConfigKeystoreOptions.java:10 (Relevance: 0.55)
### code search hit (pattern: 'secret.*store|keystore|mounted.*file')
File: quarkus/config-api/src/main/java/org/keycloak/config/ConfigKeystoreOptions.java:10
```
public static final Option<String> CONFIG_KEYSTORE_PASSWORD = new OptionBuilder<>("config-keystore-password", String.class)
```


---

### [7] server-enabletls.md > Providing a Keystore > Setting the Keystore password > Securing credentials (Relevance: 0.55)
Section: Providing a Keystore > Setting the Keystore password > Securing credentials

Avoid setting a password in plaintext by using the CLI or adding it to
`conf/keycloak.conf` file. Instead use good practices such as using a
vault / mounted secret. For more detail, see \<@links.server
id="vault"/\> and \<@links.server id="configuration-production" /\>.

---

### [8] StripSecretsUtilsTest.java:93 > StripSecretsUtilsTest.java:93 (Relevance: 0.55)
### code search hit (pattern: 'realm.*secret|smtp.*password|client.*secret')
File: server-spi-private/src/test/java/org/keycloak/models/utils/StripSecretsUtilsTest.java:93
```
rep.getAttributes().put("client.secret.rotated", "rotatedSecret");
```

```
</details>

### Requirement to label

**Secure LDAP bind credentials via Java KeyStore-based vault**

The LDAP bind password MUST NOT be stored in plaintext within the realm configuration. Instead, it MUST be retrieved from a vault using the `--vault-file` parameter to point to a valid keystore. When using the Java KeyStore-based vault, the system MUST support the `REALM_UNDERSCORE_KEY` resolver to map secrets to specific realms using the format `${r"${vault.realm-name_alias}"}`. The keystore file MUST be protected by a strong password provided via the `--vault-pass` runtime option.

*Rationale:* OWASP ASVS V8.2.1 — sensitive credentials must be protected from unauthorized access. Storing LDAP bind passwords in plaintext within realm exports or configuration files exposes the entire user federation layer to credential theft if configuration backups are compromised.

*Acceptance criteria:*
    - LDAP bind password is not visible in the realm XML export or the Admin Console UI
    - The system successfully retrieves a secret using the `${r"${vault.realm-name_alias}"}` syntax
    - The server fails to start if `--vault-file` is provided but the file is inaccessible or the `--vault-pass` is incorrect

*Implementation notes:* Ensure that the `--vault-type` is explicitly set to `PKCS12` or `bcfks` depending on the FIPS requirements of the deployment environment.

*Sources cited:* Project documentation: server-vault.md, OWASP ASVS v4.0.3 V8.2.1

**Label (S / G / U):** ______  **Note:** ______


---

## R45 · bitwarden · story BW-S2-001: Handle second-factor login and remembered devices in a new client

**Story.** As a developer of a new Bitwarden client, I want the login flow to handle accounts that require a second factor, including letting users skip it on a device they chose to remember, so that users with two-factor authentication enabled can log in through our client.

**Acceptance criteria.**
- The first login attempt tells the client which second-factor methods the user has available
- The client resubmits the login with the user's second-factor response and the chosen method
- A device the user chose to remember can skip the second factor on later logins
- Email-based second factor also works for users who sign in through SSO
- Every login request identifies the device consistently

**Fact sheet — documented identifiers:** `/connect/token`, `TwoFactorProviders`, `TwoFactorProviders2`, `MasterPasswordPolicy`, `SsoEmail2faSessionToken`, `IdentityTwoFactorResponse`, `TwoFactorComponent`, `twoFactorToken`, `twoFactorProvider`, `twoFactorRemember`, `twoFactorTokenProvider`, `IUserTwoFactorTokenProvider`, `TwoFactorToken`, `deviceType`, `deviceName`, `deviceIdentifier`, `PasswordTokenRequest`, `ResourceOwnerPasswordValidator`, `Two factor required`

**Fact sheet — documented facts:**
- All login strategies POST to /connect/token on the Identity server
- If 2FA is required the endpoint returns HTTP 400 with Error invalid_grant and ErrorMessage 'Two factor required', plus a CustomResponse containing TwoFactorProviders, TwoFactorProviders2, MasterPasswordPolicy and, for email 2FA, SsoEmail2faSessionToken
- The client detects an IdentityTwoFactorResponse, presents the providers, and the TwoFactorComponent captures the user's token
- The second request repeats the original request body plus twoFactorToken, twoFactorProvider and twoFactorRemember
- The server validates by calling ValidateAsync on the IUserTwoFactorTokenProvider matching twoFactorProvider
- If the user chose to remember, the successful response includes a TwoFactorToken that later requests can send to bypass 2FA
- Common request properties are deviceType, deviceName, deviceIdentifier (generated at install), twoFactorToken, twoFactorTokenProvider, twoFactorRemember
- The requesting device is stored as a known device once the token request is validated
- Password grants are validated by ResourceOwnerPasswordValidator: 2FA satisfied, access code valid for Login with Device, password hash matches, and the user is not in an organization that requires SSO

**Documentation given to the generator:** the project's entire documentation set (`corpus_D.txt` in the results folder).

### Requirement to label

**Email 2FA for SSO users via SsoEmail2faSessionToken**

For users who sign in through SSO and have email-based 2FA enabled, the /connect/token endpoint MUST include a SsoEmail2faSessionToken in the CustomResponse when the 2FA challenge is issued. This token MUST be used to pass the email address through the SSO flow without exposing it in the URL or query string. The SsoEmail2faSessionToken MUST be cryptographically random, bound to the user's account, and have a maximum lifetime of 10 minutes. The token MUST be validated server-side before the email 2FA code is sent. The token MUST NOT be logged in plaintext.

*Rationale:* OWASP ASVS V2.4.1 — Multi-factor authentication must be enforced server-side. For SSO users, the email address is not available in the initial request, so a session token is needed to pass it securely. This prevents email enumeration and ensures that the email 2FA code is sent to the correct address. This aligns with the Bitwarden authentication deep-dive which describes the SsoEmail2faSessionToken property.

*Acceptance criteria:*
    - POST /connect/token for an SSO user with email 2FA enabled returns a CustomResponse with SsoEmail2faSessionToken
    - The SsoEmail2faSessionToken is cryptographically random and bound to the user's account
    - The SsoEmail2faSessionToken has a maximum lifetime of 10 minutes
    - The SsoEmail2faSessionToken is validated server-side before the email 2FA code is sent
    - The SsoEmail2faSessionToken is not logged in plaintext

*Implementation notes:* Generate the SsoEmail2faSessionToken using a secure random number generator. Store it in a dedicated table with an encrypted column. Implement a background job to purge expired tokens. Ensure the token is validated in the same code path as the email 2FA code validation.

*Sources cited:* OWASP ASVS v4.0.3 V2.4.1, Project doc: deep-dives/authentication/two-factor-auth.md

**Label (S / G / U):** ______  **Note:** ______


---

## R46 · bitwarden · story BW-S2-005: Rotate an organization API key used for machine-to-machine access

**Story.** As a backend developer, I want to implement rotation of an organization's API key that automation uses for machine-to-machine access, following the server's architectural conventions, so that a compromised key can be replaced without affecting user logins.

**Acceptance criteria.**
- The write operation that rotates the key is separated from the read operation that fetches it, following the server's pattern
- The operation exposes a single public entry point and takes and returns whole domain objects
- Automation authenticates with the rotated key through the documented grant and receives organization-scoped access
- The server validates organization credentials differently from user and installation credentials

**Fact sheet — documented identifiers:** `RotateOrganizationApiKeyCommand`, `IRotateOrganizationApiKeyCommand`, `RotateApiKeyAsync`, `GetOrganizationApiKeyQuery`, `IGetOrganizationApiKeyQuery`, `GetOrganizationApiKeyAsync`, `OrganizationApiKey`, `OrganizationApiKeyType`, `CustomTokenRequestValidator`, `ClientStore`, `api.organization`, `InternalIdentityKey`, `Command Query Separation`, `primitive obsession`

**Fact sheet — documented facts:**
- The server uses Command Query Separation: commands are write operations (e.g. RotateOrganizationApiKeyCommand), queries are reads (e.g. GetOrganizationApiKeyQuery) and must not change state
- Commands and queries are named after actions, expose only public methods that run the complete action, and follow fetch → validate → act → side effects → return
- Example signatures: RotateApiKeyAsync(OrganizationApiKey) on IRotateOrganizationApiKeyCommand; GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType) on IGetOrganizationApiKeyQuery
- Avoid primitive obsession: take and return whole objects (User) rather than ids; prefer overloads to many optional parameters
- API login uses grant_type client_credentials with client_id and client_secret; scope is api.organization when client_id starts with 'organization', otherwise api
- client_credentials requests are validated by CustomTokenRequestValidator via the overridden IdentityServer ClientStore; organization clients are validated by matching client_secret to the key stored for the organization id, installation clients to the installation key, internal clients to InternalIdentityKey, user clients to the user's API key
- For organization clients the access_token's sub claim is the organization ID

**Documentation given to the generator:** the project's entire documentation set (`corpus_D.txt` in the results folder).

### Requirement to label

**Old organization API key must be invalidated immediately upon rotation**

When the `RotateOrganizationApiKeyCommand` is executed, the old API key MUST be invalidated immediately. The old key MUST NOT be usable for any subsequent authentication requests. The invalidation MUST be reflected in the `ClientStore` used by IdentityServer, so that the old key is no longer recognized as a valid client. The command MUST log the rotation event, including the timestamp, the user who performed the rotation, and the old and new key IDs (hashed). The log entry MUST NOT contain the plaintext key material.

*Rationale:* OWASP ASVS V3.2.1 — Session tokens must be invalidated when no longer needed. A compromised API key must be replaced without affecting user logins, but the old key must be immediately unusable to prevent continued unauthorized access. If the old key remains valid, an attacker who has compromised it can continue to access organization-scoped resources.

*Acceptance criteria:*
    - After rotation, a request with the old API key is rejected with a 401 Unauthorized error.
    - The `ClientStore` no longer contains the old API key as a valid client.
    - The rotation event is logged with the timestamp, user ID, and hashed key IDs.
    - The log entry does not contain the plaintext key material.

*Implementation notes:* The `RotateOrganizationApiKeyCommand` should update the database to mark the old key as invalid and create a new key. The `ClientStore` should be updated to reflect the new key and remove the old key. The command should log the rotation event using a structured logger, ensuring that key material is hashed before logging.

*Sources cited:* OWASP ASVS v4.0.3 V3.2.1, Project deep-dive: authentication/index.md (ClientStore)

**Label (S / G / U):** ______  **Note:** ______


---

## R47 · bitwarden · story BW-S2-001: Handle second-factor login and remembered devices in a new client

**Story.** As a developer of a new Bitwarden client, I want the login flow to handle accounts that require a second factor, including letting users skip it on a device they chose to remember, so that users with two-factor authentication enabled can log in through our client.

**Acceptance criteria.**
- The first login attempt tells the client which second-factor methods the user has available
- The client resubmits the login with the user's second-factor response and the chosen method
- A device the user chose to remember can skip the second factor on later logins
- Email-based second factor also works for users who sign in through SSO
- Every login request identifies the device consistently

**Fact sheet — documented identifiers:** `/connect/token`, `TwoFactorProviders`, `TwoFactorProviders2`, `MasterPasswordPolicy`, `SsoEmail2faSessionToken`, `IdentityTwoFactorResponse`, `TwoFactorComponent`, `twoFactorToken`, `twoFactorProvider`, `twoFactorRemember`, `twoFactorTokenProvider`, `IUserTwoFactorTokenProvider`, `TwoFactorToken`, `deviceType`, `deviceName`, `deviceIdentifier`, `PasswordTokenRequest`, `ResourceOwnerPasswordValidator`, `Two factor required`

**Fact sheet — documented facts:**
- All login strategies POST to /connect/token on the Identity server
- If 2FA is required the endpoint returns HTTP 400 with Error invalid_grant and ErrorMessage 'Two factor required', plus a CustomResponse containing TwoFactorProviders, TwoFactorProviders2, MasterPasswordPolicy and, for email 2FA, SsoEmail2faSessionToken
- The client detects an IdentityTwoFactorResponse, presents the providers, and the TwoFactorComponent captures the user's token
- The second request repeats the original request body plus twoFactorToken, twoFactorProvider and twoFactorRemember
- The server validates by calling ValidateAsync on the IUserTwoFactorTokenProvider matching twoFactorProvider
- If the user chose to remember, the successful response includes a TwoFactorToken that later requests can send to bypass 2FA
- Common request properties are deviceType, deviceName, deviceIdentifier (generated at install), twoFactorToken, twoFactorTokenProvider, twoFactorRemember
- The requesting device is stored as a known device once the token request is validated
- Password grants are validated by ResourceOwnerPasswordValidator: 2FA satisfied, access code valid for Login with Device, password hash matches, and the user is not in an organization that requires SSO

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: twoFactorPolicy, ResourceOwnerPasswordValidator, twoFactorToken, authRequest, BaseRequestValidator, rememberMe

### [1] credentials.md > Credentials > Storage modality > Client-side credentials (Relevance: 0.48)
Section: Credentials > Storage modality > Client-side credentials

The credential is stored in persistent storage embedded in the authenticator, client, or client
device. This is rapidly becoming a common storage mode, as it is the only way to support synced
credentials across multiple devices. Client-side storage is required.

Hardware security keys also support this storage mode, but they often have a limited capacity (e.g.
the YubiKey 5 can hold up to 25 client-side credentials).

---

### [2] AccountController.cs:700 > AccountController.cs:700 (Relevance: 0.55)
### code search hit (pattern: '(secondFactor|twoFactor|2fa|otp|totp|duo|webauthn)')
File: bitwarden_license/src/Sso/Controllers/AccountController.cs:700
```
// If the organization has 2fa policy enabled, make sure to default jit user 2fa to email
```


---

### [3] operations.md > Operations > Registering a passkey (Relevance: 0.46)
Section: Operations > Registering a passkey

Registration requests are invoked using the `navigator.credentials.create()` method
([MDN](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/create)).

1. **Client-Side Server Request:** The application (usually a JavaScript application running in a
   web browser) initiates the registration process by making a request to the server to create a new
   FIDO2 credential.

2. **Server-Side Preparation:** The server prepares for the registration process by generating an
   options object, usually with the help of a code library (e.g.
   [`fido2-net-lib`](https://github.com/passwordless-lib/fido2-net-lib)). This object includes the
   following parameters:
   - **attestation**: The attestation statement format to use during the registration process. This
     can be set to `none` if the server does not require attestation.
   - **authenticatorSelection**: An object that specifies the authenticator attachment modality and
     the user verification requirement.
   - **challenge**: A random value generated by the server that will be used to verify the
     authenticity of the subsequent response from the client.
   - **excludeCredentials**: A list of existing credentials that the server should exclude from the
     registration process. This is useful for preventing duplicate registrations, by aborting the
     registration if the authenticator finds an existing credential that matches one of the
     credentials in this list.
   - **pubKeyCredParams**: A list of public key parameters that the server is willing to accept for
     the new credential. This includes the cryptographic algorithm and the key type.
   - **rp**: An object that contains information about the Relying Party (RP). This includes the RPs
     name, ID, and icon.
   - **timeout**: The time, in milliseconds, that the client is willing to wait for the
     authenticator to complete the registration process.
   - **user**: An object that contains information about the user. This includes the user's ID,
     name, display name, and icon.
   - **extensions**: An object that contains any additional parameters that the server wants to
     include in the registration process. An example of this is the `prf` extension, which enables
     the credential to be used for data encryption.

---

### [4] AccountController.cs:701 > AccountController.cs:701 (Relevance: 0.55)
### code search hit (pattern: '(secondFactor|twoFactor|2fa|otp|totp|duo|webauthn)')
File: bitwarden_license/src/Sso/Controllers/AccountController.cs:701
```
var twoFactorPolicy =
```


---

### [5] credentials.md > Credentials > What is a credential? (Relevance: 0.42)
Section: Credentials > What is a credential?

In general, FIDO2 works by using public/private key pairs that are generated by a FIDO2
authenticator. The private key is protected by the authenticator, and the public key is stored
server-side by the Relying Party (RP). The authenticator uses the private key to sign challenges
from a RP, and the RP uses the public key to verify the signature.

According to the [WebAuthn specification](https://www.w3.org/TR/webauthn-3/#public-key-credential),
a credential is data one entity presents to another in order to authenticate the former to the
latter. What the term "credential" refers to is generally determined by context, and can be one of
the following:

<dl>
  <dt>A public key credential source</dt>
  <dd>The data structure that is protected by the authenticator,
   including the private key, and any metadata that is associated with it. For more information see
   [Public Key Credential Source](https://www.w3.org/TR/webauthn-3/#public-key-credential-source).</dd>

  <dt>The attested credential public key (corresponding to a public key credential source)</dt>
  <dd>The public key that is stored server-side by the RP.</dd>

   <dt>An authentication assertion</dt>
  <dd>The data structure that contains a cryptographic signature.</dd>
</dl>

In this documentation, the term "credential" refers to the **public key credential source** i.e. the
private key plus metadata.

---

### [6] AccountController.cs:703 > AccountController.cs:703 (Relevance: 0.55)
### code search hit (pattern: '(secondFactor|twoFactor|2fa|otp|totp|duo|webauthn)')
File: bitwarden_license/src/Sso/Controllers/AccountController.cs:703
```
if (twoFactorPolicy != null && twoFactorPolicy.Enabled)
```


---

### [7] index.md > Authentication > Identity API grants access > Validating the request (Relevance: 0.46)
Section: Authentication > Identity API grants access > Validating the request

#### Password token validation (`ResourceOwnerPasswordValidator`)

:::tip What grant type?

This validator is responsible for issuing tokens for `password` grant type.

:::

In order for the request to be validated, the following must be true:

- The request does not require 2FA, or if it does a valid `twoFactorToken` is provided (see
  [2FA documentation](two-factor-auth.md))
- If the request has an `authRequest` property (i.e. is a Passwordless request), the access code is
  valid and the request has not expired.
- The password is correct. This could be either:
  - The master password hash matches the database record for the user, or
  - The Login with Device access code has not expired and matches the server-side code on the
    `authRequest` presented by the client.
- The user is not part of an organization that requires SSO.

#### API token request validation (`CustomTokenRequestValidator`)

:::tip What grant type?

This validator is responsible for issuing tokens for `client_credential` grant type.

:::

There are different types of clients that can request access with the client_credential grant type:

<!-- prettier-ignore -->
| Client Type  | Purpose |
| ------------ | ------- |
| Installation | Used for private client communication from the self-hosted API to the push relay for mobile push notifications. Each self-hosted installation authenticates as itself and has access to submit push notification requests. |
| Internal     | Used for communication between the API and Notifications services. This is only used for self-hosted installations, where notifications are sent directly to the SignalR notification hub instead of going to an Azure Queue. |
| Organization | Used for organizations to make changes on behalf of the organization and not individual users. |
| User         | Used for individual users to perform actions using their own API token. In this case, the user’s claims are added to the `access_token` as if the user were logging in via the password flow. |

---

### [8] BaseRequestValidator.cs:367 > BaseRequestValidator.cs:367 (Relevance: 0.55)
### code search hit (pattern: '(rememberedDevice|deviceToken|skipSecondFactor|rememberMe)')
File: src/Identity/IdentityServer/RequestValidators/BaseRequestValidator.cs:367
```
// rememberMe token.
```

```
</details>

### Requirement to label

**Validation of twoFactorToken during ResourceOwnerPasswordValidator flow**

The `ResourceOwnerPasswordValidator` MUST verify that a valid `twoFactorToken` is present and cryptographically bound to the user's session if the account requires MFA. The validator MUST NOT grant an access token if the `authRequest` indicates a second factor is required but the `twoFactorToken` is missing, expired, or does not match the expected value for the user's specific MFA method (e.g., TOTP vs WebAuthn).

*Rationale:* OWASP ASVS V2.1.2 — MFA must be verified by the server. The `ResourceOwnerPasswordValidator` is a high-value target; ensuring it strictly checks for the `twoFactorToken` prevents attackers from bypassing MFA by simply providing a valid username and password.

*Acceptance criteria:*
    - The `ResourceOwnerPasswordValidator` returns a failure when a user with MFA enabled provides a valid password but no `twoFactorToken`
    - The `twoFactorToken` is invalidated immediately after a single successful use or upon session expiration
    - The validator rejects `twoFactorToken` values that have expired based on the server's clock

*Implementation notes:* Ensure the `ResourceOwnerPasswordValidator` is part of the core identity pipeline and cannot be bypassed by custom grant types.

*Sources cited:* Project Documentation: index.md > Authentication > Identity API grants access, OWASP ASVS v4.0.3 V2.1.2

**Label (S / G / U):** ______  **Note:** ______


---

## R48 · mastodon · story MT-ADV-005: Follower-synchronization endpoint security

**Story.** As a Mastodon developer, I need to implement the followers_synchronization mechanism so a remote instance can request the list of followers a given local actor has on its domain, without exposing followers from other domains or unauthenticated traffic.

**Acceptance criteria.**
- The followers_synchronization endpoint exists per the documented ActivityPub extension
- Requests are authenticated using the documented HTTP Signature mechanism
- Responses are restricted to followers from the requesting domain only
- Unsigned or non-matching-domain requests are rejected

**Fact sheet — documented identifiers:** `followers_synchronization`, `followers_synchronisation`, `/api/v1/follows/synchronize`, `Collection-Synchronization`

**Fact sheet — documented facts:**
- followers_synchronization endpoint requires HTTP Signatures: The followers_synchronization endpoint MUST require a valid HTTP Signature on incoming requests. Unsigned requests MUST be rejected with 401, and signatures that do not validate against the remote actor's public key MUST be rejected.
- Follower set scoped to the requesting domain: Responses from followers_synchronization MUST include only followers whose actor domain matches the requesting instance's domain. Followers from other domains MUST NOT be exposed to the requester.
- Actor-domain consistency check: The domain in the HTTP Signature's keyId MUST match the requesting domain in the URL and MUST match the domain whose followers are being requested. Cross-domain follower enumeration MUST be prevented.

**Documentation given to the generator:** the project's entire documentation set (`corpus_D.txt` in the results folder).

### Requirement to label

**Authorization check for followers_synchronization access**

The followers_synchronization endpoint MUST verify that the requesting actor is authorized to access the local actor's follower list. This is implicitly granted by the fact that the request is signed by the requesting domain's actor, but the server MUST also check that the local actor is not in a state that prevents federation (e.g., suspended, limited, or domain-blocked). If the local actor is suspended or the requesting domain is blocked, the endpoint MUST return HTTP 403. The server MUST also check that the local actor has not opted out of discoverability, as this may indicate a preference for privacy.

*Rationale:* OWASP ASVS V4.1.2 — Authorization checks must be enforced at the endpoint level. Even if the request is authenticated, the server must ensure that the data being requested is not subject to any restrictions. The documentation notes that 'Suspended accounts in Mastodon return empty data', and that 'domain blocks' can prevent federation. Failing to enforce these checks could lead to unauthorized disclosure of private data.

*Acceptance criteria:*
    - A request for a suspended local actor's synchronization endpoint returns HTTP 403
    - A request from a domain that is blocked by the local instance returns HTTP 403
    - A request for a local actor who has opted out of discoverability returns an empty list or HTTP 403
    - The authorization check is performed after signature verification but before digest calculation

*Implementation notes:* Integrate the authorization check with the existing moderation and federation logic. Use the domain blocklist and account status to determine whether the request should be allowed. Ensure that the check is performed in a way that does not leak information about the existence of the local actor (e.g., by returning a generic 403 instead of 404).

*Sources cited:* OWASP ASVS v4.0.3 V4.1.2, Project Spec: admin_moderation.md > Suspend, Project Spec: admin_moderation.md > Blocklist, Project Spec: spec_activitypub.md > Discoverability flag

**Label (S / G / U):** ______  **Note:** ______


---

## R49 · keycloak · story KC-S2-002: Bootstrap and recover the initial admin account non-interactively

**Story.** As an operator, I want our CI pipeline to create the first administrator of a new Keycloak deployment without interactive prompts, and I want a documented way to regain admin access later if the admin account is lost or locked behind an OTP we can no longer complete.

**Acceptance criteria.**
- Bootstrap credentials are supplied through environment variables, never as plain command-line text
- The bootstrap account is marked as temporary and is removed once a permanent administrator exists
- The pipeline can run fully unattended
- Lost admin access can be recovered with a service account rather than a human user
- An OTP credential blocking an admin can be removed through the documented admin API steps

**Fact sheet — documented identifiers:** `bootstrap-admin-username`, `bootstrap-admin-password`, `bootstrap-admin-client-id`, `bootstrap-admin-client-secret`, `bootstrap-admin`, `--password:env`, `--client-secret:env`, `--no-prompt`, `temp-admin`, `kcadm`, `--optimized`

**Fact sheet — documented facts:**
- The bootstrapped admin is temporary: a console banner, labels and log messages mark it, and it must be removed manually once permanent access exists
- start/start-dev accept --bootstrap-admin-username/--bootstrap-admin-password (user) and --bootstrap-admin-client-id/--bootstrap-admin-client-secret (service account); these only apply on the very first start when the master realm does not exist yet
- The dedicated 'kc.sh bootstrap-admin user|service' command works even before first start; all nodes must be stopped first and it should be run with the same options (e.g. db) as the server
- Secrets come from environment variables via --password:env VAR and --client-secret:env VAR; --username:env and --client-id:env are also supported
- --no-prompt disables interactive prompting; the command fails if a required value is missing
- Username and client ID default to temp-admin
- To recover a realm protected by OTP/passwordless, create a temporary admin service account, authenticate with 'kcadm.sh config credentials --realm master --client <service account> --secret <secret>', list the user's credentials to find the OTP credentialId, then delete users/{userId}/credentials/{credentialId}
- With an optimized build use --optimized so the bootstrap command skips the build check and only runtime options are passed

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] server-bootstrap-admin-recovery.md > Bootstrapping a temporary admin account at {project_name} startup (Relevance: 0.45)
Section: Bootstrapping a temporary admin account at {project_name} startup

{project_name} `start` and `start-dev` commands support options for
bootstrapping both temporary admin users and admin service accounts.
These options are standard configuration options, so they can be
specified in any of the [configuration
sources](https://www.keycloak.org/server/configuration#_configuring_sources_for_keycloak)
such as environment variables or CLI parameters. For instance, the
following examples demonstrate how to use the `start` and `start-dev`
commands with CLI parameters to bootstrap a temporary admin user and an
admin service account, respectively:

\<@kc.start parameters="--bootstrap-admin-username tmpadm
--bootstrap-admin-password pass"/\>

\<@kc.startdev parameters="--bootstrap-admin-client-id tmpadm
--bootstrap-admin-client-secret secret"/\>

The username or client ID values can be omitted; see the
<a href="#Default values" class="cross-reference">Default values</a>
section below for more information.

The purpose of these options is solely for bootstrapping temporary admin
accounts. These accounts will be created only during the initial start
of the {project_name} server when the master realm doesn’t exist yet.
The accounts are always created in the master realm. For recovering lost
admin access, use the dedicated command described in the sections below.

---

### [2] BootstrapAdminOptions.java:3 > BootstrapAdminOptions.java:3 (Relevance: 0.55)
### code search hit (pattern: '(?i)(bootstrap|initial.?admin|first.?admin|admin.?bootstrap)')
File: quarkus/config-api/src/main/java/org/keycloak/config/BootstrapAdminOptions.java:3
```
public class BootstrapAdminOptions {
```


---

### [3] server-bootstrap-admin-recovery.md > Bootstrapping an admin user or service account using the dedicated command > Create a service account (Relevance: 0.52)
Section: Bootstrapping an admin user or service account using the dedicated command > Create a service account

In automated scenarios, a temporary admin service account can be a more
suitable alternative to a temporary admin user.

To create a temporary admin service account, execute the following
command:

\<@kc.bootstrapadmin parameters="service"/\>

Similarly, if no corresponding environment variables or additional
parameters are set, the user will be prompted to enter the required
information. The client ID value can be omitted to use the default
values. For more information, see the
<a href="#Default values" class="cross-reference">Default values</a> and
<a href="#Environment variables" class="cross-reference">Environment
variables</a> sections below.

Alternatively, the parameters can be directly specified in the command:

\<@kc.bootstrapadmin parameters="service --client-id tmpclient
--client-secret:env=SECRET_VAR"/\>

This command creates a temporary admin service account with the client
ID `tmpclient` and the secret retrieved from the environment variable.

---

### [4] BootstrapAdminOptions.java:11 > BootstrapAdminOptions.java:11 (Relevance: 0.55)
### code search hit (pattern: '(?i)(bootstrap|initial.?admin|first.?admin|admin.?bootstrap)')
File: quarkus/config-api/src/main/java/org/keycloak/config/BootstrapAdminOptions.java:11
```
public static final Option<String> PASSWORD = new OptionBuilder<>("bootstrap-admin-password", String.class)
```


---

### [5] server-bootstrap-admin-recovery.md > Bootstrapping an admin user or service account using the dedicated command > Create an admin user (Relevance: 0.46)
Section: Bootstrapping an admin user or service account using the dedicated command > Create an admin user

To create a temporary admin user, execute the following command:

\<@kc.bootstrapadmin parameters="user"/\>

If no other parameters are specified and/or no corresponding environment
variables are set, the user is prompted to enter the required
information. The username value can be omitted to use the default
values. For more information, see the
<a href="#Default values" class="cross-reference">Default values</a> and
<a href="#Environment variables" class="cross-reference">Environment
variables</a> sections below.

Alternatively, the parameters can be directly specified in the command:

\<@kc.bootstrapadmin parameters="user --username tmpadm --password:env
PASS_VAR"/\>

This command creates a temporary admin user with the username `tmpadm`
and the password retrieved from the environment variable.

---

### [6] BootstrapAdminOptions.java:12 > BootstrapAdminOptions.java:12 (Relevance: 0.55)
### code search hit (pattern: '(?i)(bootstrap|initial.?admin|first.?admin|admin.?bootstrap)')
File: quarkus/config-api/src/main/java/org/keycloak/config/BootstrapAdminOptions.java:12
```
.category(OptionCategory.BOOTSTRAP_ADMIN)
```


---

### [7] server-bootstrap-admin-recovery.md > Environment variables (Relevance: 0.40)
Section: Environment variables

For the `bootstrap-admin` `user` command, both username and password can
be optionally set as environment variables:

\<@kc.bootstrapadmin parameters="user --username:env \<YourUsernameEnv\>
--password:env \<YourPassEnv\>"/\>

For the `bootstrap-admin` `service` command, the client ID is optional
and defaults to `temp-admin`, while the client secret is required to be
set as an environment variable:

\<@kc.bootstrapadmin parameters="service --client-id:env
\<YourClientIdEnv\> --client-secret:env \<YourSecretEnv\>"/\>

\</@tmpl.guide\>

---

### [8] ModelToRepresentation.java:137 > ModelToRepresentation.java:137 (Relevance: 0.55)
### code search hit (pattern: '(?i)(temporary|temp|ephemeral|transient).*(admin|user|account)')
File: server-spi-private/src/main/java/org/keycloak/models/utils/ModelToRepresentation.java:137
```
import static org.keycloak.models.UserModel.IS_TEMP_ADMIN_ATTR_NAME;
```

```
</details>

### Requirement to label

**Secure bootstrapping of admin service accounts**

When using the `kc.bootstrapadmin service` command, the system MUST require the `client-secret` to be provided via an environment variable. The resulting service account MUST be created within the master realm and assigned the minimum necessary permissions required for administrative recovery tasks. The `client-id` should default to `temp-admin` if not explicitly provided, but must be validated against an allow-list of service account prefixes.

*Rationale:* OWASP ASVS V2.1.1 — Service accounts must have clearly defined scopes. By forcing the use of environment variables for the secret and restricting the scope of the `service` bootstrap command, we mitigate the risk of an attacker hijacking the bootstrap process to create a high-privilege persistent service account.

*Acceptance criteria:*
    - The `service` bootstrap command fails if the client secret is provided as a plaintext CLI argument
    - The service account is successfully created in the master realm with the specified `client-id` or the default `temp-admin` value
    - The service account is restricted to the `BOOTSTRAP_ADMIN` category of options

*Implementation notes:* Reference `OptionCategory.BOOTSTRAP_ADMIN` in `BootstrapAdminOptions.java` to ensure these options are only available during the initial startup phase and not during standard runtime operations.

*Sources cited:* Project documentation: server-bootstrap-admin-recovery.md (Section: Create a service account), Project code: BootstrapAdminOptions.java:12, OWASP ASVS v4.0.3 V2.1.1

**Label (S / G / U):** ______  **Note:** ______


---

## R50 · mastodon · story MT-ADV-004: Safe OIDC account re-attachment

**Story.** As a security-conscious operator, I want ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH left at its default value so that users cannot have an existing Mastodon account silently re-attached to a new OIDC identity just because the OIDC provider asserts the same email address.

**Acceptance criteria.**
- Default behaviour for ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is preserved
- Re-attachment of an existing account to a new OIDC provider is not done on email match alone
- The user must take an explicit action documented by Mastodon before re-attachment is allowed
- The protection prevents the specific takeover scenario the flag was designed to mitigate

**Fact sheet — documented identifiers:** `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH`, `ONE_CLICK_SSO_LOGIN`, `OIDC_`

**Fact sheet — documented facts:**
- ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH defaults to false: ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH MUST default to false. When false, Mastodon MUST NOT silently link a new OIDC provider identity to an existing local account solely because the OIDC provider returns the same email address.
- Explicit user action required for OIDC re-attachment: Linking a new OIDC provider identity to an existing local account MUST require an explicit, authenticated action by the local account owner (e.g., logging in with the existing credentials and confirming the link), not just provider-asserted email match.
- Mitigation of pre-hijack via attacker-controlled provider: The default behaviour MUST prevent the documented account takeover scenario in which an attacker registers an OIDC account using the victim's email at a provider Mastodon trusts and then logs in as the victim.

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] admin_config.md > External authentication {#external-authentication} > OmniAuth (Relevance: 0.55)
Section: External authentication {#external-authentication} > OmniAuth

#### `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH`
Allow existing users to log in using external authentication providers they have not previously used, provided they use the same e-mail address. This can be useful if you want to offer users the ability to migrate from one external provider to another, but this is a potential security risk, as this allows attackers to hijack an account if they manage to create a new identity with their target's e-mail address on any of your configured providers.

**Version history:**\
4.2.6 - added

#### `OMNIAUTH_ONLY`

#### `ONE_CLICK_SSO_LOGIN`
Enables the `Login or Register` button.
Useful for instances where all authentication takes place using a single
external provider (CAS, SAML or OIDC).

Enabling this will prevent caching for anonymous sessions.
And, when using OIDC discovery, the identity provider has to be available
before Mastodon starts.

---

### [2] omniauthable.rb:55 > omniauthable.rb:55 (Relevance: 0.55)
### code search hit (pattern: 'ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH')
File: app/models/concerns/user/omniauthable.rb:55
```
return unless ENV['ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH'] == 'true'
```


---

### [3] spec_oauth.md > OAuth 2 Security Considerations > Proof Key for Code Exchange (PKCE) {#pkce} (Relevance: 0.51)
Section: OAuth 2 Security Considerations > Proof Key for Code Exchange (PKCE) {#pkce}

When performing an OAuth 2 [authorization code flow]({{< relref ref="methods/oauth#authorize" >}}), there is an additional security mechanism that you can employ to increase the security of the authorization code when the user is redirected back to your application. This is known as Proof Key for Code Exchange, or PKCE (pronounced pixie), and is supported by Mastodon 4.3.0 and above.

We recommend, inline with [OAuth 2 Security Best Current Practices](https://www.ietf.org/archive/id/draft-ietf-oauth-security-topics-27.html#name-pkce), to use PKCE with the Authorization Code flow for both confidential clients and public clients.

{{< caption-link url="https://oauth.net/2/pkce/" caption="Learn more about PKCE on the OAuth.net website" >}}

---

### [4] omniauth_callbacks_spec.rb:42 > omniauth_callbacks_spec.rb:42 (Relevance: 0.55)
### code search hit (pattern: 'ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH')
File: spec/requests/omniauth_callbacks_spec.rb:42
```
context 'when ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH is set to true' do
```


---

### [5] spec_activitypub.md > Extensions not defined by ActivityStreams > Identity proofs {{%deprecated%}} {#IdentityProof} (Relevance: 0.50)
Section: Extensions not defined by ActivityStreams > Identity proofs {{%deprecated%}} {#IdentityProof}

{{< hint style="warning" >}}
This property is currently unused/deprecated due to the removal of Keybase support in Mastodon 3.5: <https://github.com/mastodon/mastodon/pull/17045>
{{</hint>}}

Mastodon supports integration with identity providers to prove that a profile is linked to a certain identity. This is implemented using the `attachment` property on actor objects, with objects in the array having a type of `IdentityProof` from the Mastodon namespace. The object also includes `signatureAlgorithm` and `signatureValue` from the W3ID Security Vocabulary namespace.

```json
{
  "@context": [
    "https://www.w3.org/ns/activitystreams",
    "https://w3id.org/security/v1",
    {
      "IdentityProof": "http://joinmastodon.org/ns#IdentityProof"
    }
  ],
  "id": "https://mastodon.social/users/Gargron",
  "type": "Person",
  "attachment": [
    {
      "type": "IdentityProof",
      "name": "gargron",
      "signatureAlgorithm": "keybase",
      "signatureValue": "5cfc20c7018f2beefb42a68836da59a792e55daa4d118498c9b1898de7e845690f"
    }
  ]
}
```

---

### [6] omniauth_callbacks_spec.rb:44 > omniauth_callbacks_spec.rb:44 (Relevance: 0.55)
### code search hit (pattern: 'ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH')
File: spec/requests/omniauth_callbacks_spec.rb:44
```
ClimateControl.modify ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH: 'true' do
```


---

### [7] admin_config.md > External authentication {#external-authentication} > CAS {#cas} (Relevance: 0.41)
Section: External authentication {#external-authentication} > CAS {#cas}

#### `CAS_ENABLED`

#### `CAS_DISPLAY_NAME`

#### `CAS_URL`

#### `CAS_HOST`

#### `CAS_PORT`

#### `CAS_SSL`

#### `CAS_VALIDATE_URL`

#### `CAS_CALLBACK_URL`

#### `CAS_LOGOUT_URL`

#### `CAS_LOGIN_URL`

#### `CAS_UID_FIELD`

#### `CAS_CA_PATH`

#### `CAS_DISABLE_SSL_VERIFICATION`

#### `CAS_UID_KEY`
The key to the username to use for the account.
The created account will be `@uid@domain.tld`.

#### `CAS_NAME_KEY`

#### `CAS_EMAIL_KEY`

#### `CAS_NICKNAME_KEY`

#### `CAS_FIRST_NAME_KEY`

#### `CAS_LAST_NAME_KEY`

#### `CAS_LOCATION_KEY`

#### `CAS_IMAGE_KEY`
The key to the image to use as account avatar.
The value in this key must be a URL to the image file.
It is important to use a supported file format (JPEG or PNG, not SVG).

#### `CAS_PHONE_KEY`

#### `CAS_SECURITY_ASSUME_EMAIL_IS_VERIFIED`

---

### [8] omniauthable.rb:32 > omniauthable.rb:32 (Relevance: 0.55)
### code search hit (pattern: 're-attach|reattach|re_attach')
File: app/models/concerns/user/omniauthable.rb:32
```
user ||= reattach_for_auth(auth)
```

```
</details>

### Requirement to label

**Secure identity mapping via CAS_UID_KEY**

When mapping external identities to Mastodon accounts, the system MUST use the unique identifier provided by `CAS_UID_KEY` as the primary anchor for the identity. The system MUST NOT allow the `CAS_EMAIL_KEY` to be the sole factor for account re-attachment unless `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is enabled. The mapping between the `CAS_UID_KEY` and the local user MUST be stored in a way that prevents unauthorized modification.

*Rationale:* OWASP ASVS V2.2.1 — Identity assertions must be unambiguous. Relying on mutable attributes like email for identity mapping is a high-risk pattern. Using a stable `CAS_UID_KEY` ensures that even if a user changes their email, the identity remains consistent and secure.

*Acceptance criteria:*
    - The system uses the value from `CAS_UID_KEY` to uniquely identify the user in the database
    - Attempts to re-attach an account using only a matching email from `CAS_EMAIL_KEY` are rejected when `ALLOW_UNSAFE_AUTH_PROVIDER_REATTACH` is false

*Implementation notes:* Ensure that the `CAS_UID_KEY` is treated as an immutable identifier for the duration of the session and the user's lifecycle.

*Sources cited:* Project Documentation: admin_config.md > External authentication > CAS, Project Code: app/models/concerns/user/omniauthable.rb

**Label (S / G / U):** ______  **Note:** ______


---

## R51 · bitwarden · story BW-S2-004: Unlock the vault with a passkey instead of the master password

**Story.** As a user, I want to log in and unlock my vault with a passkey alone, without typing a master password, on platforms that support it, so that my vault stays end-to-end encrypted while login gets simpler.

**Acceptance criteria.**
- Registration offers passkey-based decryption only when the authenticator and platform support it
- The secret derived from the passkey never leaves the client
- Rotating the account encryption key does not require touching every registered passkey
- Login falls back to the master password when the passkey cannot supply the secret
- Integrity of the stored key material is verified before any decryption

**Fact sheet — documented identifiers:** `prf`, `hmac-secret`, `EncryptionKey(PrivateKey)`, `PublicKey(UserSymmetricKey)`, `UserSymmetricKey(PublicKey)`, `credentialId`, `rpId`, `userHandle`, `allowCredentials`, `residentKey`

**Fact sheet — documented facts:**
- The WebAuthn prf client extension (optionally built on the hmac-secret authenticator extension) yields a per-credential secret, hashed with an RP-provided salt into a 32-byte value returned with the assertion
- At registration the attestation response is checked for PRF support; enabling encryption requires an extra assertion, so users may be prompted for user verification more than once
- The 32-byte PRF output is stretched with HKDF to 64 bytes: 32 for AES-256 encryption, 32 for the MAC
- A per-credential RSA key pair is created; the server stores EncryptionKey(PrivateKey), PublicKey(UserSymmetricKey) and UserSymmetricKey(PublicKey); the PRF key never leaves the client
- The RSA pair exists so the user symmetric key can be rotated by re-encrypting with each credential's public key without accessing each PRF key
- On login the assertion is sent to the server without the PRF key; after validation the server returns EncryptionKey(PrivateKey) and PublicKey(UserSymmetricKey)
- Decryption: stretch the PRF key with HKDF, validate the MAC, decrypt the RSA private key, decrypt the user symmetric key, decrypt the vault
- PRF support varies by authenticator and platform; if prompted for the master password, use the same OS and browser as at registration
- A credential comprises credentialId, rpId (defaults to the effective domain) and privateKey, optionally userHandle and userName

**Documentation given to the generator:** none.

### Requirement to label

**Passkey authentication must be protected against replay attacks**

The system MUST protect passkey authentication against replay attacks. The server MUST use a unique challenge for each authentication request and validate that the response is bound to the challenge. The client MUST include the challenge in the passkey response. The server MUST reject any response that does not match the expected challenge. The server MUST log any failed authentication attempts for audit purposes.

*Rationale:* OWASP ASVS V2.4.1 — authentication methods must be protected against replay attacks. Without challenge-response binding, an attacker could replay a valid passkey response to gain unauthorized access.

*Acceptance criteria:*
    - The server uses a unique challenge for each authentication request
    - The client includes the challenge in the passkey response
    - The server rejects any response that does not match the expected challenge
    - Failed authentication attempts are logged for audit purposes

*Implementation notes:* Implement a challenge-response mechanism for passkey authentication. Generate a unique challenge for each request and include it in the passkey response. Validate the challenge on the server side and reject any mismatched responses. Log all failed authentication attempts for audit purposes.

*Sources cited:* OWASP ASVS v4.0.3 V2.4.1, Bitwarden Passkey Security Policy

**Label (S / G / U):** ______  **Note:** ______


---

## R52 · keycloak · story KC-S2-003: Keep the LDAP bind password out of the realm configuration

**Story.** As a realm administrator, I want the LDAP bind credential used by user federation to come from a secret store rather than being typed into the admin console, so that it never sits in plaintext inside the realm configuration or its exports.

**Acceptance criteria.**
- The admin console field references the secret by a placeholder instead of the value
- Secrets can be supplied as mounted files on Kubernetes or from a Java keystore
- Secrets are scoped per realm following the documented naming convention
- Realm and secret names containing underscores resolve correctly
- The same mechanism covers the SMTP password and identity-provider client secrets

**Fact sheet — documented identifiers:** `--vault=file`, `--vault=keycloak`, `--vault=keystore`, `vault-dir`, `vault-file`, `vault-pass`, `vault-type`, `${vault.`, `REALM_UNDERSCORE_KEY`, `keytool -importpass`, `ldapBc`

**Fact sheet — documented facts:**
- Vault values can be used for the SMTP password, the LDAP bind credential and OIDC identity-provider client secrets
- The vault type is a build option: kc.sh build --vault=file (Kubernetes/OpenShift mounted secrets) or --vault=keystore (Java KeyStore)
- File-based vault: --vault-dir sets the directory; files are named ${vault.<realmname>_<secretname>}
- Keystore vault: create entries with keytool -importpass -alias <realm>_<alias> -keystore keystore.p12; start with --vault-file, --vault-pass and optional --vault-type (defaults to PKCS12)
- The default key resolver is REALM_UNDERSCORE_KEY: realm and secret name are joined by a single underscore; underscores inside either part are doubled
- In the admin console the secret is referenced as ${vault.<alias>} (e.g. ${vault.ldapBc} as the LDAP Bind Credential)

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: smtpServer.password, REALM_UNDERSCORE_KEY, --vault-file, --vault-pass, --vault-type, default_smtp__password

### [1] server-fips.md > Strict mode > Cryptography restrictions in strict mode (Relevance: 0.54)
Section: Strict mode > Cryptography restrictions in strict mode

by modern browsers match this requirement as they are > longer than 14 characters. If you want to omit the option for > max-padding-length, you can set the password policy to your realms to > have passwords at least 14 characters long.

> [!NOTE]
> When you are migrating from {project_name} older than 24, or if you
> explicitly set the password policy to override the default hashing
> algorithm, it is possible that some of your users use an older
> algorithm like `pbkdf2-sha256`. In this case, consider adding the
> `--spi-password-hashing--pbkdf2-sha256--max-padding-length=14` option
> to ensure that users having their passwords hashed with the older
> `pbkdf2-sha256` can log in because their passwords may be shorter than
> 14 characters.

- RSA keys of 1024 bits do not work (2048 is the minimum). This applies
  for keys used by the {project_name} realm itself (Realm keys from the
  `Keys` tab in the admin console), but also client keys and IDP keys

<!-- -->

- HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long).
  For example if you use OIDC clients with the client authentication
  `Signed` `JWT` `with` `Client` `Secret` (or `client-secret-jwt` in the
  OIDC notation), then your client secrets should be at least 14
  characters long. Note that for good security, it is recommended to use
  client secrets generated by the {project_name} server, which always
  fulfils this requirement.

<!-- -->

- The bc-fips version 1.0.2.4 deals with the end of the transition
  period for PKCS 1.5 RSA encryption. Therefore JSON Web Encryption
  (JWE) with algorithm `RSA1_5` is not allowed in strict mode by default
  (BC provides the system property
  `-Dorg.bouncycastle.rsa.allow_pkcs15_enc=true` as backward
  compatibility option for the moment). `RSA-OAEP` and `RSA-OAEP-256`
  are still available as before.

---

### [2] email.ts:124 > email.ts:124 (Relevance: 0.55)
### code search hit (pattern: 'smtp.*password')
File: js/apps/admin-ui/test/realm-settings/email.ts:124
```
return page.getByTestId("smtpServer.password");
```


---

### [3] server-vault.md > Configuring the Java KeyStore-based vault (Relevance: 0.75)
Section: Configuring the Java KeyStore-based vault

In order to use the Java KeyStore-based vault, you need to create a
KeyStore file first. You can use the following command for doing so:

``` bash
keytool -importpass -alias <realm-name>_<alias> -keystore keystore.p12 -storepass keystorepassword
```

and then enter a value you want to store in the vault. Note that the
format of the `-alias` parameter depends on the key resolver used. The
default key resolver is `REALM_UNDERSCORE_KEY`.

This by default results to storing the value in a form of generic PBEKey
(password based encryption) within SecretKeyEntry.

You can then start {project_name} using the following runtime options:

\<@kc.start parameters=" --vault-file=/path/to/keystore.p12
--vault-pass=\<value\> --vault-type=\<value\>"/\>

Note that the `--vault-type` parameter is optional and defaults to
`PKCS12`.

Secrets stored in the vault can then be accessed in a realm via the
following placeholder (assuming using the `REALM_UNDERSCORE_KEY` key
resolver): `${r"${vault.realm-name_alias}"}`.

---

### [4] EmailTab.tsx:259 > EmailTab.tsx:259 (Relevance: 0.55)
### code search hit (pattern: 'smtp.*password')
File: js/apps/admin-ui/src/realm-settings/EmailTab.tsx:259
```
name="smtpServer.password"
```


---

### [5] server-fips.md > Strict mode > Cryptography restrictions in strict mode (Relevance: 0.49)
Section: Strict mode > Cryptography restrictions in strict mode

- As mentioned in the previous section, strict mode may not work with
  `pkcs12` keystore. It is required to use another keystore (like
  `bcfks`) as mentioned earlier. Also `jks` and `pkcs12` keystores are
  not supported in {project_name} when using strict mode. Some examples
  are importing or generating a keystore of an OIDC or SAML client in
  the Admin Console or for a `java-keystore` provider in the realm keys.

<!-- -->

- User passwords must be 14 characters or longer. {project_name} uses
  PBKDF2 based password encoding by default. BCFIPS approved mode
  requires passwords to be at least 112 bits (effectively 14 characters)
  with PBKDF2 algorithm. If you want to allow a shorter password, set
  the property `max-padding-length` of provider `pbkdf2-sha512` of SPI
  `password-hashing` to 14 to provide additional padding when verifying
  a hash created by this algorithm. This setting is also backwards
  compatible with previously stored passwords. For example, if the
  user’s database is in a non-FIPS environment and you have shorter
  passwords and you want to verify them now with {project_name} using
  BCFIPS in approved mode, the passwords should work. So effectively,
  you can use an option such as the following when starting the server:

<!-- -->

--spi-password-hashing--pbkdf2-sha512--max-padding-length=14

> [!NOTE]
> Using the option above does not break FIPS compliance. However, note
> that longer passwords are good practice anyway. For example, passwords
> auto-generated by modern browsers match this requirement as they are
> longer than 14 characters. If you want to omit the option for
> max-padding-length, you can set the password policy to your realms to
> have passwords at least 14 characters long.

---

### [6] SMTPConnectionVaultTest.java:54 > SMTPConnectionVaultTest.java:54 (Relevance: 0.55)
### code search hit (pattern: 'smtp.*password')
File: tests/base/src/test/java/org/keycloak/tests/admin/SMTPConnectionVaultTest.java:54
```
// The value of password must match the value of vaultPassword stored in the vault file: resources/vault/default_smtp__password.
```


---

### [7] server-enabletls.md > Providing a Keystore > Setting the Keystore password > Securing credentials (Relevance: 0.55)
Section: Providing a Keystore > Setting the Keystore password > Securing credentials

Avoid setting a password in plaintext by using the CLI or adding it to
`conf/keycloak.conf` file. Instead use good practices such as using a
vault / mounted secret. For more detail, see \<@links.server
id="vault"/\> and \<@links.server id="configuration-production" /\>.

---

### [8] server-vault.md > Available integrations (Relevance: 0.63)
Section: Available integrations

Secrets stored in the vaults can be used at the following places of the
Administration Console:

- Obtain the SMTP Mail server Password

- Obtain the LDAP Bind Credential when using LDAP-based User Federation

- Obtain the OIDC identity providers Client Secret when integrating
  external identity providers
```
</details>

### Requirement to label

**Vault placeholder resolution using REALM_UNDERSCORE_KEY**

The admin console MUST NOT store LDAP bind credentials, SMTP passwords, or OIDC client secrets in plaintext within the realm configuration. Instead, these fields MUST reference a vault placeholder using the format `${r"${vault.<realm-name>_<alias>}"}`. The server MUST resolve these placeholders at runtime using the `REALM_UNDERSCORE_KEY` key resolver, which is the default resolver for the Java KeyStore-based vault. If a placeholder is present but the corresponding key is missing from the vault, the server MUST fail to start or the specific federation provider MUST be disabled, rather than falling back to an empty or default credential.

*Rationale:* OWASP ASVS V8.1.1 — sensitive data must not be stored in plaintext. Using the `REALM_UNDERSCORE_KEY` resolver ensures that secrets are decoupled from the realm configuration, preventing accidental exposure during realm exports or database dumps. The specific naming convention prevents key collisions between realms.

*Acceptance criteria:*
    - Realm configuration JSON does not contain plaintext values for LDAP bind password, SMTP password, or OIDC client secret fields
    - Server startup fails with a clear error if a vault placeholder is referenced but the key is not found in the keystore
    - The `REALM_UNDERSCORE_KEY` resolver is used by default to map realm-scoped aliases to keystore entries

*Implementation notes:* Ensure the admin UI validates that the input field contains a valid placeholder syntax before saving. The backend must reject any attempt to save a plaintext value in a field that is configured to use a vault reference.

*Sources cited:* OWASP ASVS v4.0.3 V8.1.1, Project config: REALM_UNDERSCORE_KEY, Project doc: server-vault.md

**Label (S / G / U):** ______  **Note:** ______


---

## R53 · mastodon · story MT-ADV-005: Follower-synchronization endpoint security

**Story.** As a Mastodon developer, I need to implement the followers_synchronization mechanism so a remote instance can request the list of followers a given local actor has on its domain, without exposing followers from other domains or unauthenticated traffic.

**Acceptance criteria.**
- The followers_synchronization endpoint exists per the documented ActivityPub extension
- Requests are authenticated using the documented HTTP Signature mechanism
- Responses are restricted to followers from the requesting domain only
- Unsigned or non-matching-domain requests are rejected

**Fact sheet — documented identifiers:** `followers_synchronization`, `followers_synchronisation`, `/api/v1/follows/synchronize`, `Collection-Synchronization`

**Fact sheet — documented facts:**
- followers_synchronization endpoint requires HTTP Signatures: The followers_synchronization endpoint MUST require a valid HTTP Signature on incoming requests. Unsigned requests MUST be rejected with 401, and signatures that do not validate against the remote actor's public key MUST be rejected.
- Follower set scoped to the requesting domain: Responses from followers_synchronization MUST include only followers whose actor domain matches the requesting instance's domain. Followers from other domains MUST NOT be exposed to the requester.
- Actor-domain consistency check: The domain in the HTTP Signature's keyId MUST match the requesting domain in the URL and MUST match the domain whose followers are being requested. Cross-domain follower enumeration MUST be prevented.

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: followers_synchronization, Collection-Synchronization, collectionId, digest, ActivityPub::TagManager, account_followers_synchronization_url

### [1] spec_activitypub.md > Other functionality > Follower synchronization mechanism (Relevance: 0.64)
Section: Other functionality > Follower synchronization mechanism

``` When a remote user attempts to GET the partial collection `url`, this request must be signed with HTTP signatures. Example:

```http
GET https://social.sitedethib.com/users/Thib/followers_synchronization HTTP/1.1
Signature: ... # a signature from an account on mastodon.social

{
  "@context": "https://www.w3.org/ns/activitystreams",
  "id": "https://social.sitedethib.com/users/Thib/followers?domain=mastodon.social",
  "type": "OrderedCollection",
  "orderedItems": [
    "https://mastodon.social/users/Gargron"
  ]
}
```

---

### [2] delivery_worker.rb:58 > delivery_worker.rb:58 (Relevance: 0.55)
### code search hit (pattern: 'followers_synchronization')
File: app/workers/activitypub/delivery_worker.rb:58
```
"collectionId=\"#{ActivityPub::TagManager.instance.followers_uri_for(@source_account)}\", digest=\"#{@source_account.remote_followers_hash(@inbox_url)}\", url=\"#{account_followers_synchronization_url(@source_account)}\""
```


---

### [3] spec_activitypub.md > Other functionality > Follower synchronization mechanism (Relevance: 0.57)
Section: Other functionality > Follower synchronization mechanism

Mastodon has a concept of "followers-only" posts, but expanding the followers collection is currently handled at the destination rather than at the origin (i.e., not with explicit addressing). Therefore, a mechanism to detect synchronization issues and correct them is needed. This mechanism must work on partial followers collections, rather than the full collection (which may not be public information). This collection is partial in the sense that it only contains the followers from a specific instance, but it MUST contain all of those followers. A follower being omitted from the collection would lead to that follow relationship getting severed.

When delivering a message to a remote user, an optional `Collection-Synchronization` HTTP header is attached, following the same syntax as the `Signature` header, with the following attributes:

- `collectionId` = MUST be the sender's `followers` collection
- `url` = a URL to a partial collection containing the identifier of every one of the sender's followers residing on the receiver's instance. MUST reside on the same domain as the actor itself, and SHOULD be only accessible with a signed query from the receiver's instance
- `digest` = hexadecimal representation of the XORed SHA256 digests of each of the identifiers in the partial collection

#### Digest calculation

The digest is calculated by:

1. Computing the SHA256 hash of each follower identifier (as a UTF-8 encoded string)
2. XORing all the resulting digest bytes together
3. Converting the final result to hexadecimal representation

For multiple followers, each SHA256 digest is XORed with the others. For example, with followers A and B: `digest = SHA256(A) XOR SHA256(B)`.

Example:

```http
POST https://mastodon.social/users/foo/inbox HTTP/1.1
Collection-Synchronization:
  collectionId="https://social.sitedethib.com/users/Thib/followers",
  url="https://social.sitedethib.com/users/Thib/followers_synchronization",
  digest="b08ab6951c7d6cc2b91e17ebd9557da7fae02489728e9332fcb3a97748244d50"
```

When a remote user attempts to GET the partial collection `url`, this request must be signed with HTTP signatures. Example:

---

### [4] followers_synchronizations_controller.rb:29 > followers_synchronizations_controller.rb:29 (Relevance: 0.55)
### code search hit (pattern: 'followers_synchronization')
File: app/controllers/activitypub/followers_synchronizations_controller.rb:29
```
id: account_followers_synchronization_url(@account),
```


---

### [5] spec_activitypub.md > Extensions not defined by ActivityStreams > Public key {#publicKey} (Relevance: 0.49)
Section: Extensions not defined by ActivityStreams > Public key {#publicKey}

Public keys are used for HTTP Signatures and Linked Data Signatures. This is implemented using an extra property `publicKey` on actor objects. See [Security]({{< relref "spec/security" >}}) for more information.

```json
{
  "@context": [
    "https://www.w3.org/ns/activitystreams",
    "https://w3id.org/security/v1"
  ],
  "id": "https://mastodon.social/users/Gargron",
  "type": "Person",
  "publicKey": {
    "id": "https://mastodon.social/users/Gargron#main-key",
    "owner": "https://mastodon.social/users/Gargron",
    "publicKeyPem": "-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAvXc4vkECU2/CeuSo1wtn\nFoim94Ne1jBMYxTZ9wm2YTdJq1oiZKif06I2fOqDzY/4q/S9uccrE9Bkajv1dnkO\nVm31QjWlhVpSKynVxEWjVBO5Ienue8gND0xvHIuXf87o61poqjEoepvsQFElA5ym\novljWGSA/jpj7ozygUZhCXtaS2W5AD5tnBQUpcO0lhItYPYTjnmzcc4y2NbJV8hz\n2s2G8qKv8fyimE23gY1XrPJg+cRF+g4PqFXujjlJ7MihD9oqtLGxbu7o1cifTn3x\nBfIdPythWu5b4cujNsB3m3awJjVmx+MHQ9SugkSIYXV0Ina77cTNS0M2PYiH1PFR\nTwIDAQAB\n-----END PUBLIC KEY-----\n"
  }
}
```

---

### [6] routes.rb:106 > routes.rb:106 (Relevance: 0.55)
### code search hit (pattern: 'followers_synchronization')
File: config/routes.rb:106
```
resource :followers_synchronization, only: [:show]
```


---

### [7] README.md > Features (Relevance: 0.49)
Section: Features

<img src="./app/javascript/images/elephant_ui_working.svg?raw=true" align="right" width="30%" />

**Part of the Fediverse. Based on open standards, with no vendor lock-in.** - the network goes beyond just Mastodon; anything that implements ActivityPub is part of a broader social network known as [the Fediverse](https://jointhefediverse.net/). You can follow and interact with users on other servers (including those running different software), and they can follow you back.

**Real-time, chronological timeline updates** - updates of people you're following appear in real-time in the UI.

**Media attachments** - upload and view images and videos attached to the updates. Videos with no audio track are treated like animated GIFs; normal videos loop continuously.

**Safety and moderation tools** - Mastodon includes private posts, locked accounts, phrase filtering, muting, blocking, and many other features, along with a reporting and moderation system.

**OAuth2 and a straightforward REST API** - Mastodon acts as an OAuth2 provider, and third party apps can use the REST and Streaming APIs. This results in a [rich app ecosystem](https://joinmastodon.org/apps) with a variety of choices!

---

### [8] spec_activitypub.md > Profile federation {#profile} > Supported activities for profiles (Relevance: 0.53)
Section: Profile federation {#profile} > Supported activities for profiles

Follow
: Indicate interest in receiving status updates from a profile.

Accept/Reject
: Used to approve or deny Follow activities. Unlocked accounts will automatically reply with an Accept, while locked accounts can manually choose whether to approve or deny a follow request.

Add/Remove
: Manage pinned posts and featured collections.

Update
: Refresh account details

Delete
: Remove an account from the database, as well as all of their statuses.

Undo
: Undo a previous Follow, Accept Follow, or Block.

Block
: Signal to a remote server that they should hide your profile from that user. Not guaranteed. See [Remote blocking](#Block) for more information.

Flag
: Report a user to their moderation team. See the [Reports](#Flag) extension for more information.

Move
: Migrate followers from one account to another. Requires `alsoKnownAs` to be set on the new account pointing to the old account.
```
</details>

### Requirement to label

**Secure handling of collectionId and url in Collection-Synchronization**

The `Collection-Synchronization` header MUST include a `collectionId` that is the sender's `followers` collection URI, and a `url` that is a URL to the partial collection. The `url` MUST reside on the same domain as the actor itself and MUST be accessible only with a signed query from the receiver's instance. The `collectionId` MUST be validated to ensure it matches the expected `followers` collection URI for the local actor, as determined by `ActivityPub::TagManager.instance.followers_uri_for(@source_account)`. The `url` MUST be validated to ensure it is a valid HTTPS URL and does not contain any path traversal or open redirect vulnerabilities.

*Rationale:* OWASP ASVS V5.2.1 and V13.1.1 — The `collectionId` and `url` in the `Collection-Synchronization` header are used by the remote instance to fetch the partial collection. If these values are not validated, an attacker could manipulate them to redirect the remote instance to a malicious URL or access unauthorized resources. The spec explicitly states that the `url` MUST reside on the same domain as the actor and SHOULD be only accessible with a signed query.

*Acceptance criteria:*
    - The `collectionId` in the `Collection-Synchronization` header matches the expected `followers` collection URI
    - The `url` in the `Collection-Synchronization` header is a valid HTTPS URL on the same domain as the actor
    - The `url` does not contain any path traversal or open redirect vulnerabilities
    - A unit test verifies the validation of `collectionId` and `url`

*Implementation notes:* Use `ActivityPub::TagManager` to generate the expected `collectionId` and `url`. Validate the `url` using a strict regex that allows only HTTPS URLs on the actor's domain. Reject any `url` that contains path traversal sequences or open redirect patterns.

*Sources cited:* OWASP ASVS v4.0.3 V5.2.1, OWASP ASVS v4.0.3 V13.1.1, Project spec: spec_activitypub.md > Follower synchronization mechanism

**Label (S / G / U):** ______  **Note:** ______


---

## R54 · bitwarden · story BW-S2-003: Implement master-password vault unlock with the SDK's safe primitives

**Story.** As a client developer, I want to implement vault unlock and authentication with the master password using the SDK's current high-level primitives, so that the user's key is protected correctly and legacy constructions are not reintroduced.

**Acceptance criteria.**
- Password-protected key storage uses the high-level envelope rather than hand-built constructions
- The value sent to the server for authentication is derived separately from the key used for unlock
- Unlock keeps working when the account's key-derivation settings and email are synchronized
- No new cryptographic code is added to the TypeScript clients
- Brute-force attempts against the stored key are resisted

**Fact sheet — documented identifiers:** `PasswordProtectedKeyEnvelope`, `MasterPasswordUnlockData`, `MasterPasswordAuthenticationData`, `serverAuthorizationMasterKeyHash`, `MasterKey`, `DataEnvelope`, `EncString`, `EncArrayBuffer`, `UnsignedSharedKey`, `CoseEncrypt0`, `content-encryption-key`, `key-management team`, `sdk-internal`, `bitwarden-crypto`

**Fact sheet — documented facts:**
- Rule: don't roll your own cryptography; use the highest-level primitive available; reach out to the key-management team if none fits
- New cryptographic code belongs in the SDK, not the TypeScript clients (memory safety; newer APIs are SDK-only)
- Protect a key with a password using PasswordProtectedKeyEnvelope, which supports low-entropy passwords/PINs and handles brute-force protection
- MasterPasswordUnlockData encapsulates master-password unlock; MasterPasswordAuthenticationData encapsulates authentication and carries the serverAuthorizationMasterKeyHash, KDF settings and salt
- Legacy MasterKey: derived with PBKDF2 or Argon2id using the email as salt and the synchronized KDF parameters (256-bit), stretched with HKDF to 512 bits (256 AES-256-CBC + 256 HMAC) and used to encrypt the user symmetric key; new MasterKey usage is not supported and unsynchronized email/KDF settings break decryption
- serverAuthorizationMasterKeyHash is derived from the master key with PBKDF2 using the password as salt and 1 iteration
- Documents/structs: use DataEnvelope (versioning, hides sizes) with a content-encryption-key; EncStrings per field are deprecated for new use; files must use a content-encryption-key (EncArrayBuffer today)
- Keys protected by other keys currently use EncStrings; a CoseEncrypt0 message with key ids and context binding is planned

**Documentation given to the generator:** none.

### Requirement to label

**Secure handling of the master password in memory**

The master password MUST be treated as highly sensitive data. Once the PBKDF2 derivation is complete, the plaintext master password MUST be cleared from the client-side memory as quickly as possible. The system MUST NOT store the plaintext master password in any persistent storage, local storage, or unencrypted memory buffers that could be subject to memory scraping.

*Rationale:* OWASP ASVS V8.3.1 — sensitive data must be protected from unauthorized access in memory. In a zero-knowledge architecture, the client-side memory is the most vulnerable point for the master password before it is transformed into a key.

*Acceptance criteria:*
    - Memory dump analysis shows no traces of the plaintext master password after the vault unlock process is complete
    - The application does not use `localStorage` or `sessionStorage` to persist the master password or the derived vault key
    - The master password is not leaked via error logs or console output

*Implementation notes:* In the TypeScript client, use typed arrays (e.g., `Uint8Array`) for sensitive data and overwrite them with zeros (zeroing out) immediately after use to minimize the window of exposure.

*Sources cited:* OWASP ASVS v4.0.3 V8.3.1, System Context: Critical Data - Master passwords (never stored plaintext)

**Label (S / G / U):** ______  **Note:** ______


---

## R55 · keycloak · story KC-S2-005: Operate Keycloak in FIPS approved mode

**Story.** As the compliance lead at a government contractor, I want our Keycloak deployment to run in FIPS 140-2 approved mode, so that only validated cryptography is used for TLS, password hashing and token signing while existing users can still log in.

**Acceptance criteria.**
- Keycloak starts with the FIPS-validated cryptography provider in approved mode and logs confirm it
- Server keystore and truststore use a keystore type permitted in approved mode
- Users whose existing passwords are shorter than the approved-mode minimum can still authenticate
- Realm, client and identity-provider keys meet the approved-mode minimum sizes
- The required provider libraries are deployed with the server

**Fact sheet — documented identifiers:** `--features=fips`, `fips-mode`, `strict`, `non-strict`, `BCFIPS`, `bcfks`, `BCFKS`, `https-key-store-type`, `max-padding-length`, `pbkdf2-sha512`, `pbkdf2-sha256`, `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14`, `KEYCLOAK_HOME/providers`, `bc-fips`, `bctls-fips`, `bcpkix-fips`, `bcutil-fips`, `Approved Mode`, `org.keycloak.common.crypto`

**Fact sheet — documented facts:**
- The BouncyCastle shipped with Keycloak is not FIPS validated; the BCFIPS jars (bc-fips, bctls-fips, bcpkix-fips, bcutil-fips) must be downloaded and placed in KEYCLOAK_HOME/providers
- Enable with --features=fips; fips-mode defaults to non-strict (non-approved mode); --fips-mode=strict runs BCFIPS in approved mode
- In strict mode the default keystore and truststore type is BCFKS; pkcs12 and jks are not supported, including for client/IdP keystores in the admin console; --https-key-store-type=bcfks is needed when a BCFKS keystore is used in non-strict mode
- Approved mode requires PBKDF2 passwords of at least 112 bits (14 characters); set --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 (and the pbkdf2-sha256 variant for pre-v24 hashes) so shorter existing passwords still verify
- RSA keys must be at least 2048 bits (1024 fails) for realm, client and IdP keys; HMAC keys must be at least 112 bits
- Successful startup logs 'KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)'; TRACE logging for org.keycloak.common.crypto and org.keycloak.crypto helps diagnose

**Documentation given to the generator:** none.

### Requirement to label

**FIPS mode audit logging and compliance reporting**

The keycloak_server MUST log all FIPS-related events at INFO level, including: FIPS provider activation, keystore/truststore validation, password re-hashing, key rotation, and integrity verification. The log entries MUST include the timestamp, event type, and relevant details (e.g., provider name, key size, hash value). The server MUST provide a compliance report endpoint (/admin/fips-report) that returns a JSON summary of the FIPS compliance status, including: provider name and version, keystore type, key sizes, and any non-compliant items. The compliance report MUST be accessible only to users with the 'realm-admin' role and MUST be protected by MFA.

*Rationale:* OWASP ASVS V7.1.1 — security events must be logged for audit and compliance. FIPS 140-2 compliance requires that all cryptographic operations are auditable; a compliance report provides a single source of truth for auditors. Restricting access to the report prevents unauthorized disclosure of compliance status.

*Acceptance criteria:*
    - FIPS provider activation is logged at INFO level with provider name and version
    - Password re-hashing is logged at INFO level with user ID, timestamp, and old/new algorithm names
    - The /admin/fips-report endpoint returns a JSON summary of FIPS compliance status
    - The /admin/fips-report endpoint is accessible only to users with the 'realm-admin' role and MFA

*Implementation notes:* Implement a FIPS audit logger that captures all FIPS-related events and writes them to a dedicated log file or database table. Use a structured log format (e.g., JSON) to facilitate parsing and analysis. Implement the /admin/fips-report endpoint using Keycloak's admin REST API, with role-based access control and MFA enforcement. Ensure that the compliance report is generated on-demand and does not cache stale data.

*Sources cited:* OWASP ASVS v4.0.3 V7.1.1, FIPS 140-2, Keycloak 23.0.x audit logging documentation

**Label (S / G / U):** ______  **Note:** ______


---

## R56 · bitwarden · story BW-S2-004: Unlock the vault with a passkey instead of the master password

**Story.** As a user, I want to log in and unlock my vault with a passkey alone, without typing a master password, on platforms that support it, so that my vault stays end-to-end encrypted while login gets simpler.

**Acceptance criteria.**
- Registration offers passkey-based decryption only when the authenticator and platform support it
- The secret derived from the passkey never leaves the client
- Rotating the account encryption key does not require touching every registered passkey
- Login falls back to the master password when the passkey cannot supply the secret
- Integrity of the stored key material is verified before any decryption

**Fact sheet — documented identifiers:** `prf`, `hmac-secret`, `EncryptionKey(PrivateKey)`, `PublicKey(UserSymmetricKey)`, `UserSymmetricKey(PublicKey)`, `credentialId`, `rpId`, `userHandle`, `allowCredentials`, `residentKey`

**Fact sheet — documented facts:**
- The WebAuthn prf client extension (optionally built on the hmac-secret authenticator extension) yields a per-credential secret, hashed with an RP-provided salt into a 32-byte value returned with the assertion
- At registration the attestation response is checked for PRF support; enabling encryption requires an extra assertion, so users may be prompted for user verification more than once
- The 32-byte PRF output is stretched with HKDF to 64 bytes: 32 for AES-256 encryption, 32 for the MAC
- A per-credential RSA key pair is created; the server stores EncryptionKey(PrivateKey), PublicKey(UserSymmetricKey) and UserSymmetricKey(PublicKey); the PRF key never leaves the client
- The RSA pair exists so the user symmetric key can be rotated by re-encrypting with each credential's public key without accessing each PRF key
- On login the assertion is sent to the server without the PRF key; after validation the server returns EncryptionKey(PrivateKey) and PublicKey(UserSymmetricKey)
- Decryption: stretch the PRF key with HKDF, validate the MAC, decrypt the RSA private key, decrypt the user symmetric key, decrypt the vault
- PRF support varies by authenticator and platform; if prompted for the master password, use the same OS and browser as at registration
- A credential comprises credentialId, rpId (defaults to the effective domain) and privateKey, optionally userHandle and userName

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
EXTRACTED TOKEN LIST GIVEN TO THE GENERATOR: prf, hmac-secret, CipherLoginFido2CredentialData, Fido2Credentials, AccountKeys, account.keys, deviceKey, userKey, userKeyMasterKey, masterKey, ApiUseKeyConnector, privateKey, RegisterFinishRequestModel, KdfType

### [1] prf.md > Passkeys for decryption > What is PRF? (Relevance: 0.43)
Section: Passkeys for decryption > What is PRF?

At the most abstract level, account encryption and decryption requires that the user's symmetric key
be encrypted ("protected") with another key that is only available client-side. For master
password-based decryption, this is done with the master key, derived through a key derivation
function. In order to use a passkey for account decryption, the client needs to able to derive such
a key from the passkey. Fortunately, the `prf` extension provides exactly this functionality.

The `prf` client extension specifies how a WebAuthn client can supply the output from a
pseudo-random function ("PRF") that is unique to each credential. The secret that this function
generates is hashed with a salt provided by the relying party to produce a 32-byte value that is
returned with the WebAuthn assertion. In Bitwarden's case, we can leverage this unique,
cryptographically-secure key to encrypt and decrypt the user's symmetric key - analogous to the
derived master key when using a master password to log in.

:::tip Client extensions vs. authenticator extensions

The `prf` extension is defined above as a "client extension". This is to differentiate it from an
"authenticator extension".

The [distinction](https://www.w3.org/TR/webauthn-3/#sctn-extensions) between client extensions and
authenticator extensions in WebAuthn lies in where they are processed and what they influence. An
authenticator extension involves communication with and processing in both the client and
authenticator, while a client extension involves only the client.

The `prf` client extension _can_ be built on top of the the `hmac-secret` authenticator extension,
but that is not a requirement.

:::

---

### [2] CipherServiceTests.cs:1356 > CipherServiceTests.cs:1356 (Relevance: 0.55)
### code search hit (pattern: 'passkey|webauthn|fido2|authenticator')
File: test/Core.Test/Vault/Services/CipherServiceTests.cs:1356
```
CipherLoginFido2CredentialData[]? passkeys = null,
```


---

### [3] prf.md > Passkeys for decryption > How does Bitwarden use the PRF key? > During passkey login (Relevance: 0.42)
Section: Passkeys for decryption > How does Bitwarden use the PRF key? > During passkey login

When a user chooses to authenticate with a passkey, an assertion is requested from the
authenticator. If the passkey is registered for encryption, and the
[platform supports it](#what-if-i-am-prompted-for-my-master-password-when-using-a-prf-enabled-passkey),
the Bitwarden client will receive the PRF key in the assertion response.

The client will then submit the assertion (without the PRF key) to the server to perform
authentication.

If the server is able to validate the assertion, the user is authenticated, and as a part of the
authentication response the following PRF-encrypted key data is returned to the client:

    - The PRF-encrypted RSA private key (`EncryptionKey(PrivateKey)`)
    - The RSA public key-encrypted user symmetric key (`PublicKey(UserSymmetricKey)`)

In order to decrypt the vault data:

    1. The PRF key from the credential is stretched with HKDF.
    2. The resultant 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first.
    3. The RSA private key is used to decrypt the user's symmetric key.
    4. The symmetric key is used for vault decryption.

---

### [4] CipherServiceTests.cs:1376 > CipherServiceTests.cs:1376 (Relevance: 0.55)
### code search hit (pattern: 'passkey|webauthn|fido2|authenticator')
File: test/Core.Test/Vault/Services/CipherServiceTests.cs:1376
```
Fido2Credentials = passkeys,
```


---

### [5] index.md > Authentication > Client handles the response > Use the decryption information to prepare for decryption (Relevance: 0.55)
Section: Authentication > Client handles the response > Use the decryption information to prepare for decryption

The `AccountKeys` (stored in `account.keys` in state) are also set up in the user's account using
the information provided in the token response.

The important keys that are set at this point are:

#### Device key (`deviceKey`)

The Device Key is the symmetric encryption key stored on the user's trusted device and is used to
decrypt the user's symmetric encryption key when using Trusted Device Encryption.

It is not returned on the request (as it never leaves the device), but it is set on the
authenticated user's account state at this point.

#### User key (`userKey`)

The User Key is the symmetric encryption key used to decrypt the user's vault.

The specifics of how the User Key is set are defined in each login strategy:

- **Password and Login with Device strategies**
  - The `Key` in the token response is stored in `userKeyMasterKey` in the account state, and the
    `masterKey` already in state from the user entering their master password is used to decrypt and
    store the `userKey`.
- **API strategy**
  - The `Key` in the token response is stored in `userKeyMasterKey` in the account state.
  - If the `ApiUseKeyConnector` property is set on the token response, we retrieve the `masterKey`
    from state and use it to decrypt and store the `userKey`.
- **SSO strategy**
  - Trusted Device Encryption presents us with multiple ways to obtain the User Key, and these are
    handled here, in the SSO login strategy.
  - These include:
    - Using the device key if the user is on a Trusted Device
    - Using an approved Admin Approval request to receive the key
    - Using the master key if the user has a master password

#### User private key (`privateKey`)

If a `PrivateKey` is provided in the response, it is stored in `privateKey.encrypted` in the user's
account state.

---

### [6] CipherServiceTests.cs:1559 > CipherServiceTests.cs:1559 (Relevance: 0.55)
### code search hit (pattern: 'passkey|webauthn|fido2|authenticator')
File: test/Core.Test/Vault/Services/CipherServiceTests.cs:1559
```
var passkeys = new[]
```


---

### [7] prf.md > Passkeys for decryption (Relevance: 0.48)
Section: Passkeys for decryption

When a user logs into their Bitwarden vault, two related but distinct operations take place -
authentication and decryption.

When using a master password, the password itself serves both of these purposes - authenticating the
user by verifying the password was entered correctly, and allowing decryption of your data through
the derivation of an encryption key from the password. For more detail on this, see the
[Bitwarden Security Whitepaper](https://bitwarden.com/help/bitwarden-security-white-paper/).

Passkeys inherently provide the mechanism for authentication. The `prf` extension introduced in the
WebAuthn [specification](https://w3c.github.io/webauthn/#prf-extension) provides the framework
necessary for passkeys to be used for decryption as well.

---

### [8] RegisterFinishRequestModelTests.cs:13 > RegisterFinishRequestModelTests.cs:13 (Relevance: 0.55)
### code search hit (pattern: 'deriveKey|kdf|pbkdf2|scrypt|argon2|encryptionKey')
File: test/Core.Test/Auth/Models/Api/Request/Accounts/RegisterFinishRequestModelTests.cs:13
```
string userSymmetricKey, KeysRequestModel userAsymmetricKeys, KdfType kdf, int kdfIterations, string emailVerificationToken)
```

```
</details>

### Requirement to label

**Secure derivation of the userKey via RSA-encrypted payload**

Upon successful passkey authentication, the server MUST return a payload containing the RSA public key-encrypted `userKey` and the PRF-encrypted `privateKey`. The client MUST use the `privateKey` (decrypted via the `prf` secret) to decrypt the `userKey`. The `userKey` must be stored in the account state as part of the `AccountKeys` object to facilitate vault access.

*Rationale:* OWASP ASVS V6.3.2 — asymmetric encryption must be used to protect symmetric keys during transport/exchange. This multi-layered approach (PRF -> Private Key -> User Key) ensures that even if one layer is compromised, the vault remains encrypted.

*Acceptance criteria:*
    - The `userKey` is never transmitted in plaintext
    - The `AccountKeys` object in the client state contains the correctly decrypted `userKey` after a successful passkey login
    - The `userKey` is only accessible after the `privateKey` has been successfully decrypted using the `prf` output

*Implementation notes:* The sequence must be: 1. Derive `prf` secret -> 2. Decrypt `privateKey` -> 3. Decrypt `userKey`. Ensure the `userKey` is held in volatile memory and not persisted to unencrypted local storage.

*Sources cited:* OWASP ASVS v4.0.3 V6.3.2, Project Documentation: prf.md (During passkey login section)

**Label (S / G / U):** ______  **Note:** ______


---

## R57 · bitwarden · story BW-S2-001: Handle second-factor login and remembered devices in a new client

**Story.** As a developer of a new Bitwarden client, I want the login flow to handle accounts that require a second factor, including letting users skip it on a device they chose to remember, so that users with two-factor authentication enabled can log in through our client.

**Acceptance criteria.**
- The first login attempt tells the client which second-factor methods the user has available
- The client resubmits the login with the user's second-factor response and the chosen method
- A device the user chose to remember can skip the second factor on later logins
- Email-based second factor also works for users who sign in through SSO
- Every login request identifies the device consistently

**Fact sheet — documented identifiers:** `/connect/token`, `TwoFactorProviders`, `TwoFactorProviders2`, `MasterPasswordPolicy`, `SsoEmail2faSessionToken`, `IdentityTwoFactorResponse`, `TwoFactorComponent`, `twoFactorToken`, `twoFactorProvider`, `twoFactorRemember`, `twoFactorTokenProvider`, `IUserTwoFactorTokenProvider`, `TwoFactorToken`, `deviceType`, `deviceName`, `deviceIdentifier`, `PasswordTokenRequest`, `ResourceOwnerPasswordValidator`, `Two factor required`

**Fact sheet — documented facts:**
- All login strategies POST to /connect/token on the Identity server
- If 2FA is required the endpoint returns HTTP 400 with Error invalid_grant and ErrorMessage 'Two factor required', plus a CustomResponse containing TwoFactorProviders, TwoFactorProviders2, MasterPasswordPolicy and, for email 2FA, SsoEmail2faSessionToken
- The client detects an IdentityTwoFactorResponse, presents the providers, and the TwoFactorComponent captures the user's token
- The second request repeats the original request body plus twoFactorToken, twoFactorProvider and twoFactorRemember
- The server validates by calling ValidateAsync on the IUserTwoFactorTokenProvider matching twoFactorProvider
- If the user chose to remember, the successful response includes a TwoFactorToken that later requests can send to bypass 2FA
- Common request properties are deviceType, deviceName, deviceIdentifier (generated at install), twoFactorToken, twoFactorTokenProvider, twoFactorRemember
- The requesting device is stored as a known device once the token request is validated
- Password grants are validated by ResourceOwnerPasswordValidator: 2FA satisfied, access code valid for Login with Device, password hash matches, and the user is not in an organization that requires SSO

**Documentation given to the generator:** none.

### Requirement to label

**Enforce 2FA challenge on first login attempt**

The server MUST return a 200 OK response with a list of available 2FA methods (TOTP, WebAuthn, Email, Duo) and a challenge token when a user attempts to log in with a valid master password but has 2FA enabled. The server MUST NOT proceed to session creation or token issuance until the 2FA challenge is successfully verified. The challenge token MUST be bound to the user's account and expire after 5 minutes to prevent replay attacks.

*Rationale:* OWASP ASVS V2.4.1 — multi-factor authentication must be enforced for accounts that have it enabled. Bypassing 2FA on the first login attempt would allow attackers who have compromised the master password to gain access without the second factor.

*Acceptance criteria:*
    - POST /api/accounts/login with a valid master password and 2FA enabled returns 200 OK with a list of 2FA methods and a challenge token
    - The challenge token expires after 5 minutes and cannot be reused
    - Session creation or token issuance is blocked until 2FA is verified

*Implementation notes:* Use a secure random token generator (e.g., System.Security.Cryptography.RandomNumberGenerator) for the challenge token. Store the token in a secure, in-memory cache with a 5-minute TTL. Log the 2FA challenge issuance for audit purposes.

*Sources cited:* OWASP ASVS v4.0.3 V2.4.1, Bitwarden Server: 2FA methods (TOTP, WebAuthn, Email, Duo)

**Label (S / G / U):** ______  **Note:** ______


---

## R58 · keycloak · story KC-S2-005: Operate Keycloak in FIPS approved mode

**Story.** As the compliance lead at a government contractor, I want our Keycloak deployment to run in FIPS 140-2 approved mode, so that only validated cryptography is used for TLS, password hashing and token signing while existing users can still log in.

**Acceptance criteria.**
- Keycloak starts with the FIPS-validated cryptography provider in approved mode and logs confirm it
- Server keystore and truststore use a keystore type permitted in approved mode
- Users whose existing passwords are shorter than the approved-mode minimum can still authenticate
- Realm, client and identity-provider keys meet the approved-mode minimum sizes
- The required provider libraries are deployed with the server

**Fact sheet — documented identifiers:** `--features=fips`, `fips-mode`, `strict`, `non-strict`, `BCFIPS`, `bcfks`, `BCFKS`, `https-key-store-type`, `max-padding-length`, `pbkdf2-sha512`, `pbkdf2-sha256`, `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14`, `KEYCLOAK_HOME/providers`, `bc-fips`, `bctls-fips`, `bcpkix-fips`, `bcutil-fips`, `Approved Mode`, `org.keycloak.common.crypto`

**Fact sheet — documented facts:**
- The BouncyCastle shipped with Keycloak is not FIPS validated; the BCFIPS jars (bc-fips, bctls-fips, bcpkix-fips, bcutil-fips) must be downloaded and placed in KEYCLOAK_HOME/providers
- Enable with --features=fips; fips-mode defaults to non-strict (non-approved mode); --fips-mode=strict runs BCFIPS in approved mode
- In strict mode the default keystore and truststore type is BCFKS; pkcs12 and jks are not supported, including for client/IdP keystores in the admin console; --https-key-store-type=bcfks is needed when a BCFKS keystore is used in non-strict mode
- Approved mode requires PBKDF2 passwords of at least 112 bits (14 characters); set --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 (and the pbkdf2-sha256 variant for pre-v24 hashes) so shorter existing passwords still verify
- RSA keys must be at least 2048 bits (1024 fails) for realm, client and IdP keys; HMAC keys must be at least 112 bits
- Successful startup logs 'KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)'; TRACE logging for org.keycloak.common.crypto and org.keycloak.crypto helps diagnose

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] server-fips.md > Strict mode > Cryptography restrictions in strict mode (Relevance: 0.60)
Section: Strict mode > Cryptography restrictions in strict mode

- As mentioned in the previous section, strict mode may not work with
  `pkcs12` keystore. It is required to use another keystore (like
  `bcfks`) as mentioned earlier. Also `jks` and `pkcs12` keystores are
  not supported in {project_name} when using strict mode. Some examples
  are importing or generating a keystore of an OIDC or SAML client in
  the Admin Console or for a `java-keystore` provider in the realm keys.

<!-- -->

- User passwords must be 14 characters or longer. {project_name} uses
  PBKDF2 based password encoding by default. BCFIPS approved mode
  requires passwords to be at least 112 bits (effectively 14 characters)
  with PBKDF2 algorithm. If you want to allow a shorter password, set
  the property `max-padding-length` of provider `pbkdf2-sha512` of SPI
  `password-hashing` to 14 to provide additional padding when verifying
  a hash created by this algorithm. This setting is also backwards
  compatible with previously stored passwords. For example, if the
  user’s database is in a non-FIPS environment and you have shorter
  passwords and you want to verify them now with {project_name} using
  BCFIPS in approved mode, the passwords should work. So effectively,
  you can use an option such as the following when starting the server:

<!-- -->

--spi-password-hashing--pbkdf2-sha512--max-padding-length=14

> [!NOTE]
> Using the option above does not break FIPS compliance. However, note
> that longer passwords are good practice anyway. For example, passwords
> auto-generated by modern browsers match this requirement as they are
> longer than 14 characters. If you want to omit the option for
> max-padding-length, you can set the password policy to your realms to
> have passwords at least 14 characters long.

---

### [2] AbstractPbkdf2PasswordHashProviderFactory.java:34 > AbstractPbkdf2PasswordHashProviderFactory.java:34 (Relevance: 0.55)
### code search hit (pattern: 'FIPS|fips')
File: server-spi-private/src/main/java/org/keycloak/credential/hash/AbstractPbkdf2PasswordHashProviderFactory.java:34
```
// This can be used as for example in fips mode (BCFIPS), the pbkdf2 function does not allow less than 14 characters (112 bits).
```


---

### [3] server-fips.md > Generating keystore > PKCS12 keystore (Relevance: 0.55)
Section: Generating keystore > PKCS12 keystore

The `p12` (or `pkcs12`) keystore (and/or truststore) works well in
BCFIPS non-approved mode.

PKCS12 keystore can be generated with OpenJDK 21 Java on RHEL 9 in the
standard way. For instance, the following command can be used to
generate the keystore:

``` bash
keytool -genkeypair -sigalg SHA512withRSA -keyalg RSA -storepass passwordpassword \
  -keystore $KEYCLOAK_HOME/conf/server.keystore \
  -alias localhost \
  -dname CN=localhost -keypass passwordpassword
```

The `pkcs12` keystores in FIPS mode **do not** manage secret (symmetric)
keys. This limitation is imposed by the `BCFIPS` provider which does not
allow this type of keys inside the `pkcs12` keystore type.

When the system is in FIPS mode, the default `java.security` file is
changed in order to use FIPS enabled security providers, so no
additional configuration is needed. Additionally, in the PKCS12
keystore, you can store PBE (password-based encryption) keys simply by
using the keytool command, which makes it ideal for using it with
{project_name} KeyStore Vault and/or to store configuration properties
in the KeyStore Config Source. For more details, see the \<@links.server
id="configuration"/\> and the \<@links.server id="vault"/\>.

---

### [4] SecurityOptions.java:11 > SecurityOptions.java:11 (Relevance: 0.55)
### code search hit (pattern: 'FIPS|fips')
File: quarkus/config-api/src/main/java/org/keycloak/config/SecurityOptions.java:11
```
public static final Option<FipsMode> FIPS_MODE = new OptionBuilder<>("fips-mode", FipsMode.class)
```


---

### [5] server-fips.md > Strict mode > Cryptography restrictions in strict mode (Relevance: 0.54)
Section: Strict mode > Cryptography restrictions in strict mode

by modern browsers match this requirement as they are > longer than 14 characters. If you want to omit the option for > max-padding-length, you can set the password policy to your realms to > have passwords at least 14 characters long.

> [!NOTE]
> When you are migrating from {project_name} older than 24, or if you
> explicitly set the password policy to override the default hashing
> algorithm, it is possible that some of your users use an older
> algorithm like `pbkdf2-sha256`. In this case, consider adding the
> `--spi-password-hashing--pbkdf2-sha256--max-padding-length=14` option
> to ensure that users having their passwords hashed with the older
> `pbkdf2-sha256` can log in because their passwords may be shorter than
> 14 characters.

- RSA keys of 1024 bits do not work (2048 is the minimum). This applies
  for keys used by the {project_name} realm itself (Realm keys from the
  `Keys` tab in the admin console), but also client keys and IDP keys

<!-- -->

- HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long).
  For example if you use OIDC clients with the client authentication
  `Signed` `JWT` `with` `Client` `Secret` (or `client-secret-jwt` in the
  OIDC notation), then your client secrets should be at least 14
  characters long. Note that for good security, it is recommended to use
  client secrets generated by the {project_name} server, which always
  fulfils this requirement.

<!-- -->

- The bc-fips version 1.0.2.4 deals with the end of the transition
  period for PKCS 1.5 RSA encryption. Therefore JSON Web Encryption
  (JWE) with algorithm `RSA1_5` is not allowed in strict mode by default
  (BC provides the system property
  `-Dorg.bouncycastle.rsa.allow_pkcs15_enc=true` as backward
  compatibility option for the moment). `RSA-OAEP` and `RSA-OAEP-256`
  are still available as before.

---

### [6] SecurityOptions.java:15 > SecurityOptions.java:15 (Relevance: 0.55)
### code search hit (pattern: 'FIPS|fips')
File: quarkus/config-api/src/main/java/org/keycloak/config/SecurityOptions.java:15
```
.description("Sets the FIPS mode. If '" + FipsMode.NON_STRICT + "' is set, FIPS is enabled but on non-approved mode. For full FIPS compliance, set '" + FipsMode.STRICT + "' to run on approved mode. "
```


---

### [7] server-fips.md > Migration from non-fips environment (Relevance: 0.57)
Section: Migration from non-fips environment

If you previously used {project_name} in a non-fips environment, it is
possible to migrate it to a FIPS environment including its data.
However, restrictions and considerations exist as mentioned in previous
sections, namely:

- Starting with {project_name} 25, the default algorithm for password
  hashing is `argon2`. However, this algorithm is not supported for FIPS
  140-2. This means that if your users hashed their password with
  `argon2`, they will not be able to login after switch to the FIPS
  environment. If you plan to migrate to the FIPS environment, consider
  setting the Password policy for your realm from the beginning (before
  any users are created) and override the default algorithm for example
  to `pbkdf2-sha512`, which is FIPS compliant. This strategy helps to
  make the migration to the FIPS environment to be smooth. Otherwise, if
  your users are already on `argon2` passwords, simply ask users to
  reset the password after migrating to the FIPS environment. For
  instance, ask users to use "Forget password" or send the email for
  reset-password to all users.

- Make sure all the {project_name} functionality relying on keystores
  uses only supported keystore types. This differs based on whether
  strict or non-strict mode is used.

- Kerberos authentication may not work. If your authentication flow uses
  `Kerberos` authenticator, this authenticator will be automatically
  switched to `DISABLED` when migrated to FIPS environment. It is
  recommended to remove any `Kerberos` user storage providers from your
  realm and disable `Kerberos` related functionality in LDAP providers
  before switching to FIPS environment.

In addition to the preceding requirements, be sure to doublecheck this
before switching to FIPS strict mode:

- Make sure that all the {project_name} functionality relying on keys
  (for example, realm or client keys) use RSA keys of at least 2048 bits

<!-- -->

- Make sure that clients relying on `Signed` `JWT` `with` `Client`
  `Secret` use at least 14 characters long secrets (ideally generated
  secrets)

<!-- -->

---

### [8] TruststoreProviderFactory.java:18 > TruststoreProviderFactory.java:18 (Relevance: 0.55)
### code search hit (pattern: 'keystore|truststore|KeyStore|TrustStore')
File: server-spi-private/src/main/java/org/keycloak/truststore/TruststoreProviderFactory.java:18
```
package org.keycloak.truststore;
```

```
</details>

### Requirement to label

**Minimum password entropy via PBKDF2 padding**

To maintain FIPS compliance while supporting legacy users, the system MUST use the `pbkdf2-sha512` algorithm for password hashing. For users with passwords shorter than 14 characters, the server MUST apply the `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14` configuration to ensure the effective bit length meets the 112-bit requirement. New users MUST be subject to a realm policy requiring a minimum of 14 characters.

*Rationale:* OWASP ASVS V2.1.1 — Password hashing must use strong, salted algorithms. BCFIPS requires passwords to be at least 112 bits (effectively 14 characters). The `max-padding-length` parameter allows for backward compatibility without compromising the security of the hash verification process.

*Acceptance criteria:*
    - Users with passwords < 14 characters can successfully authenticate when `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14` is applied
    - The system rejects passwords that do not meet the 14-character requirement for new accounts
    - The `password-hashing` SPI is verified to be using `pbkdf2-sha512` in FIPS mode

*Implementation notes:* Apply the `max-padding-length` setting as a startup argument to ensure the `AbstractPbkdf2PasswordHashProviderFactory` handles legacy hashes correctly.

*Sources cited:* Project config: --spi-password-hashing--pbkdf2-sha512--max-padding-length=14, Project class: AbstractPbkdf2PasswordHashProviderFactory

**Label (S / G / U):** ______  **Note:** ______


---

## R59 · mastodon · story MT-ADV-002: Limited federation mode for closed instance

**Story.** As an admin running a closed Mastodon instance for one organisation, I want to enable LIMITED_FEDERATION_MODE so the instance only federates with a manually approved allow-list of remote domains and does not expose public pages or REST APIs.

**Acceptance criteria.**
- Limited federation mode is enabled via the documented env var
- Only allow-listed remote domains can interact
- Public-facing endpoints documented to be disabled in this mode are not reachable
- Existing federated relationships with non-allowed domains are handled per the documented behaviour

**Fact sheet — documented identifiers:** `LIMITED_FEDERATION_MODE`, `AUTHORIZED_FETCH`, `DISALLOW_UNAUTHENTICATED_API_ACCESS`

**Fact sheet — documented facts:**
- LIMITED_FEDERATION_MODE allow-list enforcement: When LIMITED_FEDERATION_MODE is true, the instance MUST only accept incoming ActivityPub interactions from explicitly allow-listed domains and MUST reject all other federated requests at the protocol layer.
- Disable public pages and REST endpoints under limited federation: Under LIMITED_FEDERATION_MODE, Mastodon MUST disable public profile pages, public timelines, and the unauthenticated portion of REST APIs that are documented to be unavailable in this mode.
- Domain purging for non-allowed federated relationships: Existing followers, follows, or content cached from domains not on the allow-list MUST be purgeable by an administrator. The instance MUST stop sending ActivityPub activities to such domains once limited federation is enabled.

<details><summary><b>Documentation given to the generator</b> (click to expand)</summary>

```
### [1] admin_config.md > Basic {#basic} > Federation and display {#federation} (Relevance: 0.45)
Section: Basic {#basic} > Federation and display {#federation}

some useful functionality even with up-to-date servers since linked-data signatures are used to make public conversation threads more complete; and because an authentication mechanism on public content means no caching is possible, it comes with an increased computational cost. {{</ hint >}}

{{< hint style="warning" >}}
Secure mode does not hide HTML representations of public posts and profiles. HTML is a more lossy format compared to first-class ActivityPub representations or the REST API but it is still a potential vector for scraping content.
{{</ hint >}}

#### `LIMITED_FEDERATION_MODE`

When set to `true`, Mastodon will restrict federation to servers you have manually approved only, as well as disable all public pages and some REST APIs. Limited federation mode is based on secure mode (`AUTHORIZED_FETCH`).

Consider the impact of this feature on other features:

- When limited federation mode is enabled, domain blocks are ignored and domain allows are enabled. When switching an existing instance to limited federation mode, the following command should be used to remove any already existent data on non-allowed domains:

```bash
    tootctl domain purge --limited-federation-mode
    ```

- When limited federation mode is disabled, domain allows are ignored and domain blocks are enabled. When disabling this mode (thus placing the server in a wider network) you may want to first import a domain blocklist to reduce the possibility of accidentally exposing your community to bad actors.

{{< hint style="warning" >}}
This mode is intended for private use only, such as in academic institutions or internal company networks, as it effectively creates a data silo, which is contrary to Mastodon's mission of decentralization.
{{</ hint >}}

{{< hint style="info" >}}
This setting was known as `WHITELIST_MODE` prior to 3.1.5.
{{</ hint >}}

#### `DISALLOW_UNAUTHENTICATED_API_ACCESS`

---

### [2] deprecations.rb:29 > deprecations.rb:29 (Relevance: 0.55)
### code search hit (pattern: 'LIMITED_FEDERATION_MODE')
File: config/initializers/deprecations.rb:29
```
LIMITED_FEDERATION_MODE. Please update your configuration.
```


---

### [3] admin_moderation.md > Moderating individual users {#individual-moderation} > Limit {#limit-user} (Relevance: 0.48)
Section: Moderating individual users {#individual-moderation} > Limit {#limit-user}

Previously known as "silencing". A limited account is hidden from all other users on that instance, except for its followers. All of the content is still there, and it can still be found via search, mentions, and following, but the content is invisible publicly. Notifications about activities from limited accounts will be handled according to account-level notification preferences (which default to "filter" for limited accounts).

If a limited account attempts to follow a user on that instance, the follow is converted into a follow request.

At this moment, limit does not affect federation. A locally limited account is *not* limited automatically on other servers. Account limitations are reversible.

---

### [4] cache_spec.rb:106 > cache_spec.rb:106 (Relevance: 0.55)
### code search hit (pattern: 'LIMITED_FEDERATION_MODE')
File: spec/requests/cache_spec.rb:106
```
# Endpoints that require a signature with AUTHORIZED_FETCH and LIMITED_FEDERATION_MODE
```


---

### [5] cache_spec.rb:472 > cache_spec.rb:472 (Relevance: 0.55)
### code search hit (pattern: 'LIMITED_FEDERATION_MODE')
File: spec/requests/cache_spec.rb:472
```
context 'when enabling LIMITED_FEDERATION_MODE mode' do
```

```
</details>

### Requirement to label

**Transition from LIMITED_FEDERATION_MODE to open federation**

When an administrator disables LIMITED_FEDERATION_MODE, the server MUST import a domain blocklist before re-enabling federation to prevent accidental exposure to malicious domains. The transition MUST be logged with the administrator's identity and the timestamp of the change. The server MUST NOT automatically allow all domains when LIMITED_FEDERATION_MODE is disabled; instead, it MUST default to the existing domain blocklist or require explicit configuration.

*Rationale:* OWASP ASVS V11.1.1 — Business logic must handle state transitions safely. Transitioning from a closed to an open federation mode is a high-risk operation that can expose the instance to malicious domains if not handled carefully.

*Acceptance criteria:*
    - Disabling LIMITED_FEDERATION_MODE triggers an import of the domain blocklist
    - The transition is logged with the administrator's identity and timestamp
    - The server does not automatically allow all domains when LIMITED_FEDERATION_MODE is disabled

*Implementation notes:* Implement a pre-flight check that imports the domain blocklist when LIMITED_FEDERATION_MODE is disabled. Log the transition to the audit log. Provide a clear warning message to the administrator about the risks of transitioning to open federation.

*Sources cited:* OWASP ASVS v4.0.3 V11.1.1, Project config: LIMITED_FEDERATION_MODE

**Label (S / G / U):** ______  **Note:** ______


---

## R60 · bitwarden · story BW-S2-001: Handle second-factor login and remembered devices in a new client

**Story.** As a developer of a new Bitwarden client, I want the login flow to handle accounts that require a second factor, including letting users skip it on a device they chose to remember, so that users with two-factor authentication enabled can log in through our client.

**Acceptance criteria.**
- The first login attempt tells the client which second-factor methods the user has available
- The client resubmits the login with the user's second-factor response and the chosen method
- A device the user chose to remember can skip the second factor on later logins
- Email-based second factor also works for users who sign in through SSO
- Every login request identifies the device consistently

**Fact sheet — documented identifiers:** `/connect/token`, `TwoFactorProviders`, `TwoFactorProviders2`, `MasterPasswordPolicy`, `SsoEmail2faSessionToken`, `IdentityTwoFactorResponse`, `TwoFactorComponent`, `twoFactorToken`, `twoFactorProvider`, `twoFactorRemember`, `twoFactorTokenProvider`, `IUserTwoFactorTokenProvider`, `TwoFactorToken`, `deviceType`, `deviceName`, `deviceIdentifier`, `PasswordTokenRequest`, `ResourceOwnerPasswordValidator`, `Two factor required`

**Fact sheet — documented facts:**
- All login strategies POST to /connect/token on the Identity server
- If 2FA is required the endpoint returns HTTP 400 with Error invalid_grant and ErrorMessage 'Two factor required', plus a CustomResponse containing TwoFactorProviders, TwoFactorProviders2, MasterPasswordPolicy and, for email 2FA, SsoEmail2faSessionToken
- The client detects an IdentityTwoFactorResponse, presents the providers, and the TwoFactorComponent captures the user's token
- The second request repeats the original request body plus twoFactorToken, twoFactorProvider and twoFactorRemember
- The server validates by calling ValidateAsync on the IUserTwoFactorTokenProvider matching twoFactorProvider
- If the user chose to remember, the successful response includes a TwoFactorToken that later requests can send to bypass 2FA
- Common request properties are deviceType, deviceName, deviceIdentifier (generated at install), twoFactorToken, twoFactorTokenProvider, twoFactorRemember
- The requesting device is stored as a known device once the token request is validated
- Password grants are validated by ResourceOwnerPasswordValidator: 2FA satisfied, access code valid for Login with Device, password hash matches, and the user is not in an organization that requires SSO

**Documentation given to the generator:** none.

### Requirement to label

**Secure 'Remembered Device' binding via hardware-bound or cryptographically signed tokens**

To allow users to skip 2FA on 'remembered devices', the server MUST issue a device-specific identifier that is cryptographically bound to the user's session and the specific device. This identifier MUST NOT be a simple boolean flag or a predictable cookie. The server MUST validate that the device identifier was previously authorized via a successful 2FA completion. The identifier MUST be stored in a secure, HTTP-only, SameSite=Strict cookie.

*Rationale:* OWASP ASVS V3.3.1 — session identifiers must be high-entropy and resistant to prediction. If 'remembered device' functionality is implemented via a predictable value, an attacker could spoof a known device to bypass 2FA entirely.

*Acceptance criteria:*
    - A device identifier cannot be guessed or brute-forced by an attacker
    - The 'remembered device' cookie is inaccessible to client-side JavaScript (HttpOnly)
    - If the user changes their master password or enables a new 2FA method, all existing 'remembered device' tokens MUST be invalidated

*Implementation notes:* Consider using a signed JWT or a unique hardware-bound identifier if the client supports WebAuthn/FIDO2 to ensure the 'device' is actually the same physical hardware.

*Sources cited:* OWASP ASVS v4.0.3 V3.3.1, OWASP ASVS V3.4.1

**Label (S / G / U):** ______  **Note:** ______
