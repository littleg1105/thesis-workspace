# Manual reading: KC-S2-001 (121 requirements, mixed, the option is hidden)

**Story.** Run Keycloak behind a TLS-terminating reverse proxy. As a platform engineer, I want to run Keycloak behind our Nginx reverse proxy that terminates TLS, so that users reach single sign-on at https://sso.example.com while Keycloak itself listens on plain HTTP inside the cluster.

**Criteria.**
1. Keycloak reads client address, scheme and host from the proxy's forwarding headers only in the documented mode for our proxy
2. Only our proxy's addresses are allowed to supply those headers; headers from any other source are ignored
3. Issuer URLs, discovery documents and password-reset links always use the fixed public hostname, never a value taken from a request header
4. The management port with health and metrics endpoints is not reachable through the proxy
5. The admin console is served on a separate administrative hostname

## R001

**Title.** Enforce Static Hostname for Public URLs

**Description.** Keycloak must use a fixed hostname for all public-facing URLs, including OIDC discovery endpoints and password reset links, rather than dynamically resolving them from request headers.

**Rationale.** The documentation states that Keycloak mandates the configuration of the 'hostname' option to avoid attackers manipulating URLs in emails or discovery endpoints to steal sensitive data (passage 9).

**Acceptance criteria.**
- OIDC discovery documents contain the fixed public hostname.
- Password reset links in emails use the fixed public hostname.
- The 'hostname-strict' setting is not set to false for production-like environments (passage 14).

**Implementation notes.** Use the 'hostname' option to specify the full URL (passage 10).

## R002

**Title.** Restrict proxy header parsing to trusted addresses

**Description.** Keycloak must only accept proxy headers from a defined list of trusted IP addresses or CIDR notations.

**Rationale.** The documentation states that to ensure proxy headers are used only from trusted proxies, the 'proxy-trusted-addresses' option should be set to a comma separated list of IP addresses or CIDR notations (passage 5).

**Acceptance criteria.**
- Headers from IP addresses not in the 'proxy-trusted-addresses' list are ignored.
- The 'proxy-trusted-addresses' option is configured with the Nginx proxy's IP/CIDR.

**Implementation notes.** (none)

## R003

**Title.** Use fixed hostname for issuer and discovery URLs

**Description.** Keycloak must be configured with a fixed `hostname` option (e.g., `https://sso.example.com`) so that issuer URLs, OpenID Connect discovery documents, and password-reset links always use this public hostname. The system must not derive these URLs dynamically from request headers like `Host` or `X-Forwarded-Host`.

**Rationale.** The documentation states that when a reverse proxy exposes Keycloak at default ports, it is desirable to specify the full URL in the `hostname` option rather than keeping parts dynamic (passage 3). It also notes that while `proxy-headers` are used to determine the origin of the request, the `hostname` setting defines the public-facing URL (passage 2). This prevents open redirect vulnerabilities and ensures consistent token validation.

**Acceptance criteria.**
- The `hostname` configuration is set to `https://sso.example.com`.
- The OpenID Connect discovery document (`/.well-known/openid-configuration`) returns `https://sso.example.com` as the issuer.
- Password reset emails contain links pointing to `https://sso.example.com`.

**Implementation notes.** Set `--hostname https://sso.example.com` in the Keycloak startup command. Ensure `--proxy-headers xforwarded` is also set if the proxy provides the correct scheme/host for internal routing, but the public URL remains fixed by the `hostname` property.

## R004

**Title.** Serve admin console on separate hostname

**Description.** Keycloak must be configured with the `hostname-admin` option set to a separate administrative hostname (e.g., `https://admin.sso.example.com`). The Nginx proxy must route this hostname to Keycloak and expose the admin paths for this specific hostname only.

**Rationale.** The documentation states that you can expose the Admin Console on a different host using the `hostname-admin` option (passage 17). It also states that this separation ensures Administration interfaces are not exposed to the public internet, reducing the attack surface (passage 21).

**Acceptance criteria.**
- Keycloak is started with `--hostname-admin https://admin.sso.example.com` (or similar separate hostname).
- The admin console is accessible at the separate administrative hostname.
- The admin console is not accessible at the public frontend hostname `https://sso.example.com`.

**Implementation notes.** Configure Nginx to route requests for the administrative hostname to Keycloak and allow access to `/admin/` paths for this hostname. Ensure the administrative hostname is not publicly resolvable or is protected by additional access controls (e.g., IP allow-listing, VPN).

## R005

**Title.** Use fixed hostname for public URLs and discovery

**Description.** Keycloak must be configured with a fixed `hostname` option (e.g., `https://sso.example.com`) so that issuer URLs, OIDC discovery documents, and password reset links always use this public hostname. The server must not dynamically resolve the hostname from request headers for these outputs.

**Rationale.** The documentation states that when a reverse proxy exposes Keycloak at default ports, it is desirable to specify the full URL in the `hostname` option rather than keeping parts dynamic (passage 3). This ensures consistent and secure URLs for clients and users.

**Acceptance criteria.**
- The OIDC discovery document at `/.well-known/openid-configuration` contains the fixed public hostname in the `issuer` field.
- Password reset emails contain links using the fixed public hostname.
- The `hostname` configuration is set to the full public URL.

**Implementation notes.** Start Keycloak with `--hostname https://sso.example.com`.

## R006

**Title.** Serve admin console on separate administrative hostname

**Description.** The Keycloak admin console must be served on a separate administrative hostname (e.g., `admin.sso.example.com`) using the `hostname-admin` option. This separates administrative access from user-facing SSO traffic.

**Rationale.** The documentation states that it is possible to configure Keycloak to reflect a different context path or hostname for the admin console via the `hostname-admin` option (passage 3). Separating admin and user traffic reduces the risk of accidental exposure and allows for stricter access controls on the admin interface.

**Acceptance criteria.**
- The admin console is accessible at `https://admin.sso.example.com`.
- The admin console is not accessible at `https://sso.example.com/admin`.
- The `hostname-admin` configuration is set to the administrative hostname.

**Implementation notes.** Start Keycloak with `--hostname-admin https://admin.sso.example.com`.

## R007

**Title.** Restrict access to management endpoints

**Description.** The management paths, specifically /metrics and /health, must not be exposed through the reverse proxy.

**Rationale.** The documentation recommends not exposing `/metrics` and `/health` because they lead to an unnecessary attack vector (passage 4).

**Acceptance criteria.**
- The reverse proxy configuration does not route requests to `/metrics` or `/health` to the Keycloak instance.
- Attempts to access these paths via the public proxy URL result in a 404 or 403 error.

**Implementation notes.** Configure the Nginx reverse proxy to only expose /realms/, /resources/, and /.well-known/ (passage 4).

## R008

**Title.** Fix public hostname for issuer and discovery URLs

**Description.** Keycloak must be configured with the `hostname` option set to the fixed public URL `https://sso.example.com` to ensure that issuer URLs, discovery documents, and password-reset links use this static value rather than values derived from request headers.

**Rationale.** The documentation states that the `hostname` option can be used to specify the full URL for the reverse proxy, and that hostname options change the ports and URLs of static resources, OIDC well-known endpoints, and redirect URIs (passage 9, 12). This prevents open redirect or token manipulation attacks where an attacker could manipulate the Host header.

**Acceptance criteria.**
- Keycloak is started with `--hostname https://sso.example.com`.
- The OIDC discovery document at `/.well-known/openid-configuration` lists `https://sso.example.com` as the issuer.
- Password reset emails contain links to `https://sso.example.com`.
- Redirect URIs in tokens and responses use `https://sso.example.com`.

**Implementation notes.** Ensure the `hostname` option is set to the exact public URL. Do not rely on dynamic host header values for these critical URLs.

## R009

**Title.** Hide management and admin paths from public proxy

**Description.** The Nginx reverse proxy must be configured to not expose the `/admin/`, `/metrics`, and `/health` paths to the public internet. Only the `/realms/`, `/resources/`, and `/.well-known/` paths should be exposed for the public SSO service.

**Rationale.** The documentation states that exposing admin paths, metrics, and health checks leads to unnecessary attack vectors and recommends hiding them when using a reverse proxy (passage 4). This reduces the attack surface for the public-facing SSO endpoint.

**Acceptance criteria.**
- HTTP requests to `https://sso.example.com/admin/` return 404 or are blocked by the proxy.
- HTTP requests to `https://sso.example.com/metrics` return 404 or are blocked by the proxy.
- HTTP requests to `https://sso.example.com/health` return 404 or are blocked by the proxy.
- HTTP requests to `https://sso.example.com/realms/` and `https://sso.example.com/.well-known/` are successfully proxied to Keycloak.

**Implementation notes.** Configure Nginx location blocks to deny access to `/admin/`, `/metrics`, and `/health` for the public server block.

## R010

**Title.** Configure proxy headers for origin determination

**Description.** The Keycloak server must be configured with the `proxy-headers` option set to the appropriate value (e.g., `xforwarded` or `forwarded`) to correctly determine the origin of requests from the reverse proxy, ensuring that client address, scheme, and host are read from the proxy's forwarding headers.

**Rationale.** The documentation states that when a proxy is forwarding requests, the `proxy-headers` option should be set, and even when the `hostname` is fixed, these headers are used to determine the correct origin of the request (passage 8). It also warns that misconfiguration of these headers can leave Keycloak exposed to security vulnerabilities (passage 5).

**Acceptance criteria.**
- The `proxy-headers` option is set to `xforwarded` or `forwarded`.
- Keycloak correctly identifies the client IP address from the proxy headers.
- Requests without valid proxy headers are handled according to security policies.

**Implementation notes.** Ensure the Nginx reverse proxy is configured to set and overwrite the `X-Forwarded-*` or `Forwarded` headers correctly.

## R011

**Title.** Isolate management port from reverse proxy

**Description.** The Keycloak management port (default 9000) must not be exposed through the Nginx reverse proxy. It should be bound to localhost or a private network interface accessible only by internal monitoring tools, ensuring health and metrics endpoints are not reachable by external users.

**Rationale.** Exposing management endpoints (health, metrics, admin) to the public internet via the reverse proxy increases the attack surface. These endpoints should be restricted to internal infrastructure.

**Acceptance criteria.**
- The management port is not accessible via the public hostname `https://sso.example.com`.
- The management port is accessible only from internal network addresses.
- Nginx configuration does not proxy requests to the management port.

**Implementation notes.** Ensure the Nginx server block for `sso.example.com` does not include a location block proxying to the Keycloak management port. Bind the management port to `127.0.0.1` or a private IP.

## R012

**Title.** Enable HTTP listener for edge TLS termination

**Description.** The Keycloak server must be configured to listen on plain HTTP internally to accommodate the Nginx reverse proxy that terminates TLS. This is achieved by enabling the HTTP listener while maintaining the public HTTPS hostname configuration.

**Rationale.** The documentation states that with an edge TLS-termination proxy, the server can be started with `--http-enabled true` to allow the proxy to interact with the instance using HTTP while users access it via HTTPS (passage 4).

**Acceptance criteria.**
- The `http-enabled` configuration option is set to `true`.
- Keycloak accepts HTTP requests on the internal port (default 8080).
- External users access Keycloak exclusively via HTTPS through the reverse proxy.

**Implementation notes.** Start Keycloak with `bin/kc.sh start --hostname https://sso.example.com --http-enabled true`.

## R013

**Title.** Separate Administrative Hostname

**Description.** The Administration Console and Administration REST API must be served on a separate hostname from the public frontend URLs.

**Rationale.** The documentation states that exposing the Administration REST API and Console on a different hostname reduces the attack surface (passage 21) and can be achieved via the 'hostname-admin' option (passage 17, 19).

**Acceptance criteria.**
- The 'hostname-admin' option is configured with a separate administrative URL.
- The Administration Console is accessible via the administrative hostname.

**Implementation notes.** Access to REST APIs must still be blocked on the reverse proxy level if they are not intended to be publicly exposed (passage 21).

## R014

**Title.** Restrict exposed paths on reverse proxy

**Description.** The Nginx reverse proxy must be configured to expose only the necessary Keycloak paths (`/realms/`, `/resources/`, `/.well-known/`) and must not expose the `/admin/`, `/metrics`, or `/health` paths to the public internet.

**Rationale.** The documentation states that exposing admin paths, metrics, and health checks leads to unnecessary attack vectors (passage 4). Only specific paths are required for Keycloak to function correctly via a reverse proxy.

**Acceptance criteria.**
- The Nginx configuration allows requests to `/realms/`, `/resources/`, and `/.well-known/`.
- The Nginx configuration blocks or does not route requests to `/admin/`, `/metrics`, and `/health`.
- Public access to `/metrics` and `/health` endpoints is denied.

**Implementation notes.** Configure Nginx location blocks to only proxy the required paths. Use `deny all` or similar directives for sensitive paths.

## R015

**Title.** Enforce fixed public hostname for sensitive URLs

**Description.** Keycloak must use a statically configured hostname for issuing URLs such as OIDC Discovery endpoints and password reset links to prevent URL manipulation and token theft.

**Rationale.** The documentation states that by explicitly setting the hostname option, Keycloak avoids situations where tokens could be issued by a fraudulent issuer and prevents attackers from manipulating URLs in emails to steal sensitive data (passage 1).

**Acceptance criteria.**
- OIDC Discovery endpoints use the configured hostname.
- Password reset links in emails use the configured hostname.
- Issuer URLs in tokens match the configured hostname.

**Implementation notes.** Use the hostname option to define the public URL.

## R016

**Title.** Fixed Hostname Configuration

**Description.** The system must use a fixed hostname for generating URLs to prevent reliance on request headers for origin determination.

**Rationale.** The documentation states that the hostname option can be set to a full URL, such as https://my.keycloak.org, and that proxy-headers are used to determine the origin of the request (passage 2, passage 3).

**Acceptance criteria.**
- Issuer URLs, discovery documents, and password-reset links use the value defined in the hostname option.
- The system does not dynamically resolve the hostname from X-Forwarded-* headers for critical URL generation.

**Implementation notes.** Use the --hostname option with the full URL (e.g., https://sso.example.com) to ensure consistency.

## R017

**Title.** Block management port access through proxy

**Description.** The reverse proxy must not forward requests to the Keycloak management port (which serves health and metrics endpoints) to the public internet. Access to these endpoints must be restricted to internal network addresses only.

**Rationale.** The user story requires that the management port with health and metrics endpoints is not reachable through the proxy. While the documentation does not explicitly detail the management port configuration, it is a standard security practice to isolate management interfaces from public-facing traffic.

**Acceptance criteria.**
- The Nginx reverse proxy does not have a location block or upstream configuration that forwards traffic to the Keycloak management port.
- External requests to the management port are rejected or unreachable.
- Internal monitoring tools can access the management port directly.

**Implementation notes.** Ensure the Nginx configuration only proxies the main HTTP port (e.g., 8080) and not the management port (e.g., 9000).

## R018

**Title.** Hide management and admin paths from public proxy

**Description.** The Nginx reverse proxy must be configured to not expose the `/admin/`, `/metrics`, and `/health` paths to the public internet. Only `/realms/`, `/resources/`, and `/.well-known/` should be exposed for the public SSO frontend.

**Rationale.** The documentation states that exposing admin paths, metrics, and health checks leads to unnecessary attack vectors and recommends not exposing them (passage 4). It also states that it is a best practice to expose Administration REST API and Console on a different hostname or context-path to reduce attack surface (passage 21).

**Acceptance criteria.**
- Requests to `https://sso.example.com/admin/` return 404 or are blocked by the proxy.
- Requests to `https://sso.example.com/metrics` return 404 or are blocked by the proxy.
- Requests to `https://sso.example.com/health` return 404 or are blocked by the proxy.
- Requests to `https://sso.example.com/realms/` and `https://sso.example.com/.well-known/` are successfully proxied to Keycloak.

**Implementation notes.** Configure Nginx location blocks to deny or not proxy `/admin/`, `/metrics`, and `/health`. Ensure the Keycloak server itself is not directly accessible on these paths from the public network.

## R019

**Title.** Restrict Access to Management Endpoints

**Description.** The management paths, specifically /metrics and /health, must not be exposed through the reverse proxy.

**Rationale.** The documentation recommends not exposing /metrics and /health as they lead to an unnecessary attack vector (passage 4).

**Acceptance criteria.**
- Requests to /metrics via the reverse proxy return a 403 or 404 error.
- Requests to /health via the reverse proxy return a 403 or 404 error.

**Implementation notes.** (none)

## R020

**Title.** Secure Hostname Configuration for TLS Termination

**Description.** Keycloak must be configured with a fixed hostname to prevent URL manipulation and ensure sensitive links (e.g., password reset) use the correct domain.

**Rationale.** The documentation states that by explicitly setting the hostname option, Keycloak avoids situations where tokens could be issued by a fraudulent issuer or where attackers could manipulate URLs in emails to steal sensitive data (passage 1).

**Acceptance criteria.**
- Issuer URLs in OIDC discovery documents match the configured hostname.
- Password reset links in emails use the configured hostname.
- The hostname is not dynamically resolved from request headers for these sensitive links.

**Implementation notes.** Use the --hostname option to set the public URL.

## R021

**Title.** Serve Admin Console on separate hostname

**Description.** Keycloak must be configured with the `hostname-admin` option to serve the Administration Console on a separate administrative hostname, distinct from the public SSO hostname.

**Rationale.** The documentation states that the Admin Console can be exposed on a different host using the `hostname-admin` option (passage 12). This allows for separate access controls and reduces the attack surface for the public-facing SSO endpoint.

**Acceptance criteria.**
- Keycloak is started with `--hostname-admin` set to the administrative hostname.
- The Admin Console is accessible via the administrative hostname.
- The public SSO hostname does not serve the Admin Console UI.

**Implementation notes.** Note that `hostname-admin` does not prevent access to the Administration REST API via the frontend URL. Access to the REST API must be restricted at the reverse proxy level if necessary.

## R022

**Title.** Management Endpoint Isolation

**Description.** The management port, including health and metrics endpoints, must not be exposed through the reverse proxy.

**Rationale.** General security requirement to prevent exposure of internal management interfaces to the public internet.

**Acceptance criteria.**
- Attempts to access health or metrics endpoints via the Nginx proxy are rejected or not routed.
- Management endpoints are only reachable via internal network paths.

**Implementation notes.** (none)

## R023

**Title.** Configure proxy header parsing for Nginx

**Description.** Keycloak must be configured to parse reverse proxy headers using the `proxy-headers` option set to either `forwarded` or `xforwarded` to correctly identify the client address, scheme, and host when running behind an Nginx reverse proxy that terminates TLS.

**Rationale.** The documentation states that Keycloak parses reverse proxy headers based on the `proxy-headers` option, which accepts `forwarded` or `xforwarded` values. It warns that misconfiguration will leave Keycloak exposed to security vulnerabilities (passage 2).

**Acceptance criteria.**
- Keycloak is started with `--proxy-headers forwarded` or `--proxy-headers xforwarded`.
- Keycloak correctly identifies the client IP address from the proxy headers.
- Keycloak correctly identifies the scheme (https) from the proxy headers.

**Implementation notes.** Ensure the Nginx configuration properly sets and overwrites the `Forwarded` or `X-Forwarded-*` headers as required by the chosen `proxy-headers` mode.

## R024

**Title.** Secure Client Certificate Lookup via Proxy

**Description.** When using a proxy for TLS termination and client certificate lookup, the system must ensure that the client certificate information is trusted and cannot be forged.

**Rationale.** The documentation states that client certificate lookup via a proxy header for X.509 authentication is security-sensitive and if misconfigured, a forged client certificate header can be used for authentication (passage 1).

**Acceptance criteria.**
- The network is configured so Keycloak is isolated and accepts connections only from the proxy.
- The proxy overwrites the header configured in the spi-x509cert-lookup--<provider>--ssl-client-cert option.
- The spi-x509cert-lookup--<provider>--trust-proxy-verification setting is enabled only if the proxy is trusted to verify the client certificate chain.

**Implementation notes.** Consider TLS passthrough as a more secure option if X.509 authentication is desired.

## R025

**Title.** Reverse Proxy Header Parsing Configuration

**Description.** Keycloak must be configured to parse specific reverse proxy headers to correctly identify the client's scheme, host, and port when running behind a TLS-terminating proxy.

**Rationale.** The documentation states that the proxy-headers option can be used to resolve the URL partially dynamically (scheme, port) or to determine the origin of the request (passages 7, 8). The proxy-headers option accepts 'forwarded' for RFC 7239 or 'xforwarded' for X-Forwarded-* headers (passage 13).

**Acceptance criteria.**
- Keycloak correctly identifies the HTTPS scheme from the proxy headers.
- Keycloak correctly identifies the host and port from the proxy headers.
- The proxy-headers option is set to either 'forwarded' or 'xforwarded' as required by the proxy type.

**Implementation notes.** Set --proxy-headers to 'forwarded' or 'xforwarded' depending on the Nginx configuration.

## R026

**Title.** Administrative Interface Isolation

**Description.** The administration console must be served on a separate administrative hostname from the main user-facing application.

**Rationale.** The user story requires the admin console to be served on a separate administrative hostname.

**Acceptance criteria.**
- The admin console is accessible via a different hostname than the primary SSO hostname.

**Implementation notes.** Use the hostname-admin option to define the administrative hostname.

## R027

**Title.** Restrict proxy header trust to specific proxy addresses

**Description.** The Keycloak server must be configured to accept forwarding headers (such as X-Forwarded-For, X-Forwarded-Proto, X-Forwarded-Host) only from the specific IP addresses or CIDR ranges of the trusted reverse proxy. Headers originating from any other source must be ignored to prevent spoofing of client IP, scheme, or host.

**Rationale.** The documentation states that proxy headers are used to determine the origin of the request (passage 2). If these headers are not restricted to the trusted proxy, an external attacker could spoof the client IP or scheme, potentially bypassing IP-based restrictions or forcing HTTP instead of HTTPS.

**Acceptance criteria.**
- Keycloak configuration explicitly lists the trusted proxy IP addresses.
- Requests with valid forwarding headers from an untrusted IP are processed as if the headers were absent.
- Requests with valid forwarding headers from the trusted proxy are processed correctly.

**Implementation notes.** Configure the `proxy-headers` option to `xforwarded` and ensure the `proxy-headers-allowed` or equivalent network-level restriction limits the source of these headers to the Nginx proxy IPs.

## R028

**Title.** Configure static hostname for public URL

**Description.** The Keycloak server must be configured with the `hostname` option set to the full public URL `https://sso.example.com`. This ensures that all generated URLs, including OIDC discovery endpoints and password reset links, use this fixed value rather than dynamically resolving from request headers.

**Rationale.** The documentation states that by default, Keycloak mandates the configuration of the `hostname` option and does not dynamically resolve URLs as a security measure to prevent attackers from manipulating URLs in emails or redirecting users to fake domains (passage 1). It also notes that specifying the full URL is desirable when a reverse proxy exposes Keycloak at default ports (passage 2).

**Acceptance criteria.**
- The `hostname` configuration parameter is set to `https://sso.example.com`.
- The OIDC discovery document at `/.well-known/openid-configuration` returns `https://sso.example.com` as the issuer.
- Password reset emails contain links starting with `https://sso.example.com`.

**Implementation notes.** Use `bin/kc.sh start --hostname https://sso.example.com`.

## R029

**Title.** Restrict proxy header trust to trusted proxy addresses

**Description.** Keycloak must only accept forwarding headers (such as `Forwarded` or `X-Forwarded-For`) from the specific IP addresses of the Nginx reverse proxy. Headers from any other source must be ignored to prevent IP spoofing and origin manipulation.

**Rationale.** The documentation warns that if the client address is incorrectly configured, rogue clients can set this header and trick Keycloak into thinking the client is connected from a different IP address (passage 13). While Keycloak relies on the proxy to set these headers, the network layer or proxy configuration must ensure only trusted proxies can inject these headers.

**Acceptance criteria.**
- Nginx is configured to overwrite or strip `Forwarded`/`X-Forwarded-*` headers from incoming client requests before forwarding to Keycloak.
- Keycloak only processes these headers from the known IP addresses of the Nginx proxy.
- Direct requests to Keycloak's internal HTTP port from untrusted sources do not result in spoofed client IPs.

**Implementation notes.** Configure Nginx to set `proxy_set_header Forwarded ...` and ensure it strips any incoming `Forwarded` headers from clients. Use firewall rules to restrict access to Keycloak's internal HTTP port to only the Nginx proxy IPs.

## R030

**Title.** Secure Reverse Proxy Header Parsing

**Description.** Keycloak must be configured to parse reverse proxy headers using either the 'forwarded' or 'xforwarded' option to correctly identify the client address, scheme, and host.

**Rationale.** The documentation states that 'forwarded' enables parsing of the 'Forwarded' header and 'xforwarded' enables parsing of non-standard 'X-Forwarded-*' headers (passage 2).

**Acceptance criteria.**
- Keycloak correctly identifies the client IP, protocol, and host using the configured proxy-headers option.
- The 'proxy-headers' option is set to either 'forwarded' or 'xforwarded'.

**Implementation notes.** Do not use 'forwarded' or 'xforwarded' with https passthrough (passage 2).

## R031

**Title.** Configure proxy-headers for Nginx forwarding

**Description.** The Keycloak server must be configured to parse reverse proxy headers using the `proxy-headers` option set to either `forwarded` or `xforwarded` to correctly interpret client address, scheme, and host from the Nginx reverse proxy.

**Rationale.** The documentation states that Keycloak parses reverse proxy headers based on the `proxy-headers` option, which accepts `forwarded` for RFC 7239 or `xforwarded` for non-standard headers like X-Forwarded-For (passage 2). Without this, Keycloak may see the proxy's IP instead of the client's, or fail origin checks.

**Acceptance criteria.**
- Keycloak is started with `--proxy-headers forwarded` or `--proxy-headers xforwarded`.
- Requests via the proxy correctly reflect the client's IP address in logs and security checks.
- Requests via the proxy correctly reflect the `https` scheme.

**Implementation notes.** Ensure the Nginx configuration properly sets and overwrites the `Forwarded` or `X-Forwarded-*` headers. Do not use these options with HTTPS passthrough.

## R032

**Title.** Enforce fixed public hostname for URLs

**Description.** Keycloak must use a fixed hostname for issuer URLs, discovery documents, and other generated links, rather than dynamic values from request headers.

**Rationale.** The documentation states that the 'hostname' option can be used to specify the full URL, such as 'https://my.keycloak.org' (passage 9).

**Acceptance criteria.**
- The 'hostname' option is configured with the public URL 'https://sso.example.com'.
- OIDC discovery endpoints and issuer fields return the configured hostname, not values from headers.

**Implementation notes.** (none)

## R033

**Title.** Serve Admin Console on separate hostname

**Description.** The Keycloak Administration Console must be served on a separate administrative hostname (e.g., `https://admin.sso.example.com`) using the `hostname-admin` option, distinct from the public SSO hostname.

**Rationale.** The documentation states that the Admin Console can be exposed on a different host using the `hostname-admin` option, allowing access to Keycloak at the public URL and the Admin Console at the administrative URL (passage 9).

**Acceptance criteria.**
- The `hostname-admin` option is set to `https://admin.sso.example.com`.
- The Admin Console is accessible at `https://admin.sso.example.com`.
- The public SSO endpoint at `https://sso.example.com` does not serve the Admin Console UI.

**Implementation notes.** Note that the Administration REST API endpoints may still be accessible via the frontend URL unless restricted at the reverse proxy level (passage 9).

## R034

**Title.** Secure Proxy Header Parsing

**Description.** Keycloak must be configured to parse reverse proxy headers using either 'forwarded' or 'xforwarded' modes to resolve client address, scheme, and host.

**Rationale.** The documentation states that 'forwarded' enables parsing of the 'Forwarded' header and 'xforwarded' enables parsing of non-standard 'X-Forwarded-*' headers (passage 2).

**Acceptance criteria.**
- Keycloak correctly identifies the client IP, protocol, and host from the configured header type.
- The 'proxy-headers' option is explicitly set to either 'forwarded' or 'xforwarded'.

**Implementation notes.** Do not use these options with https passthrough (passage 2).

## R035

**Title.** Configure static hostname for public-facing URLs

**Description.** The Keycloak server must be configured with the `hostname` option set to the fixed public URL `https://sso.example.com`. This ensures that all issuer URLs, OIDC discovery documents, and password reset links use this static value rather than dynamically resolving from request headers.

**Rationale.** The documentation states that by default, Keycloak mandates the configuration of the `hostname` option and does not dynamically resolve URLs as a security measure to prevent attackers from manipulating URLs in emails or redirecting users to fake domains (passage 1). It also notes that specifying the full URL is desirable when a reverse proxy exposes Keycloak at default ports (passage 2).

**Acceptance criteria.**
- The `hostname` configuration option is set to `https://sso.example.com`.
- The OIDC Discovery endpoint returns `https://sso.example.com` as the issuer.
- Password reset emails contain links starting with `https://sso.example.com`.
- No request header (e.g., Host, Forwarded) influences the issuer URL in tokens or discovery documents.

**Implementation notes.** Start Keycloak with `bin/kc.sh start --hostname https://sso.example.com`.

## R036

**Title.** Management Endpoint Protection

**Description.** The management port containing health and metrics endpoints must not be exposed through the reverse proxy.

**Rationale.** The user story requires that the management port is not reachable through the proxy.

**Acceptance criteria.**
- Attempts to access health or metrics endpoints via the Nginx reverse proxy are denied or not routed.

**Implementation notes.** (none)

## R037

**Title.** Restrict proxy header parsing to trusted addresses

**Description.** Keycloak must only accept proxy headers from the specific IP addresses or CIDR notations of the Nginx proxy.

**Rationale.** The documentation states that the `proxy-trusted-addresses` option should be set to a list of IP addresses or CIDR notations to ensure headers are used only from trusted proxies (passage 5).

**Acceptance criteria.**
- The `proxy-trusted-addresses` option is configured with the Nginx proxy's IP/CIDR.
- Headers from non-listed IP addresses are ignored for determining client address/scheme/host.

**Implementation notes.** Set `proxy-trusted-addresses` to the Nginx proxy's IP or CIDR.

## R038

**Title.** Enable HTTP listener for edge TLS termination

**Description.** The Keycloak server must be started with the `http-enabled` option set to `true` to allow communication over plain HTTP with the reverse proxy, while the public-facing URL remains HTTPS.

**Rationale.** The documentation states that with an edge TLS-termination proxy, the server can be started with `--http-enabled true` to allow the proxy to interact with the instance using HTTP while users access it via HTTPS (passage 4).

**Acceptance criteria.**
- The Keycloak server listens on the HTTP port (default 8080) for internal traffic.
- The `http-enabled` configuration parameter is set to `true`.

**Implementation notes.** Use `bin/kc.sh start --http-enabled true`.

## R039

**Title.** Enforce static hostname for public URLs

**Description.** The `hostname` option must be explicitly set to the fixed public URL `https://sso.example.com`. The `hostname-strict` option must remain at its default (true) or be explicitly set to true to prevent dynamic resolution of URLs from request headers.

**Rationale.** The documentation states that by default, Keycloak mandates the configuration of the `hostname` option and does not dynamically resolve URLs as a security measure to prevent attackers from manipulating URLs in emails or redirecting users to fake domains (passage 9). It also states that `hostname-strict false` allows dynamic resolution, which should be avoided for this requirement (passage 14).

**Acceptance criteria.**
- Keycloak is started with `--hostname https://sso.example.com`.
- OIDC Discovery endpoints return `https://sso.example.com` as the issuer.
- Password reset emails contain links starting with `https://sso.example.com`.
- Requests with manipulated `Host` or `Forwarded` headers do not change the issuer URL in responses.

**Implementation notes.** Do not set `hostname-strict false`. Ensure the hostname matches the public DNS record for the SSO service.

## R040

**Title.** Serve Admin Console on separate administrative hostname

**Description.** Keycloak must be configured with the `hostname-admin` option to serve the Administration Console on a separate administrative hostname, distinct from the public SSO hostname.

**Rationale.** The documentation states that the `hostname-admin` option allows exposing the Admin Console on a different host, which helps separate administrative access from user-facing services (passage 12).

**Acceptance criteria.**
- Keycloak is started with `--hostname-admin` set to a separate administrative URL.
- The Admin Console is accessible via the administrative hostname.
- The public SSO hostname does not serve the Admin Console UI.

**Implementation notes.** Note that `hostname-admin` does not restrict API access; additional reverse proxy rules are needed to restrict the Administration REST API if required.

## R041

**Title.** Separate Administrative Hostname

**Description.** The Administration Console must be configured to be served on a separate administrative hostname.

**Rationale.** The documentation provides the hostname-admin option to allow the Administration Console to be accessed on a different host (passage 9).

**Acceptance criteria.**
- The Administration Console is accessible via the URL specified in the hostname-admin configuration.
- The Administration Console uses the hostname-admin URL for its static resources and OIDC endpoints.

**Implementation notes.** Use the --hostname-admin option.

## R042

**Title.** Isolate management port from public proxy

**Description.** The Keycloak management port, which serves health and metrics endpoints, must not be reachable through the reverse proxy. It should be accessible only from internal monitoring tools or the local network.

**Rationale.** The user story requires that the management port is not reachable through the proxy. While the documentation does not explicitly detail the management port configuration in the provided passages, general security best practices and the system context imply that sensitive operational endpoints should be isolated from public-facing traffic.

**Acceptance criteria.**
- The management port (default 9000) is not routed by the reverse proxy.
- Health and metrics endpoints are not accessible via `https://sso.example.com` or `https://admin.sso.example.com`.
- The management port is bound to an internal interface or protected by network ACLs.

**Implementation notes.** Ensure the reverse proxy does not forward traffic to the management port. Use firewall rules to restrict access to the management port to internal monitoring IPs only.

## R043

**Title.** Restrict proxy header trust to specific proxy addresses

**Description.** Keycloak must be configured to accept forwarding headers (such as X-Forwarded-For, X-Forwarded-Proto, X-Forwarded-Host) only from the specific IP addresses or network ranges of the authorized Nginx reverse proxy. Headers originating from any other source must be ignored to prevent spoofing.

**Rationale.** The documentation warns that client certificate lookup via proxy headers is security-sensitive and that forged headers can be used for authentication if misconfigured. It explicitly states to 'Configure your network so that Keycloak is isolated and can accept connections only from the proxy' and to ensure the proxy overwrites the configured header (passage 1). While passage 1 focuses on X.509, the principle of trusting only the proxy for header-based information applies to general proxy header handling to prevent IP spoofing and protocol confusion.

**Acceptance criteria.**
- Keycloak configuration restricts trusted proxy sources to the Nginx proxy IP addresses.
- Requests with forwarding headers from non-proxy IPs are processed as if the headers were not present.
- Network firewall rules or Keycloak configuration prevent direct access to Keycloak from clients bypassing the proxy.

**Implementation notes.** Use the `--proxy-headers` option in combination with network isolation or specific trusted proxy IP configurations if supported by the version. Ensure the Nginx proxy is configured to overwrite incoming X-Forwarded-* headers.

## R044

**Title.** Restrict proxy header parsing to trusted addresses

**Description.** Keycloak must be configured with the `proxy-trusted-addresses` option to a comma-separated list of IP addresses or CIDR notations representing only the Nginx reverse proxy instances. Proxy headers from any other source must be ignored.

**Rationale.** The documentation states that to ensure proxy headers are used only from trusted proxies, the `proxy-trusted-addresses` option should be set to a list of IP addresses or CIDR notations (passage 5). It also warns that if client address headers are incorrectly configured, rogue clients can trick Keycloak (passage 2).

**Acceptance criteria.**
- Keycloak is started with `--proxy-trusted-addresses` containing only the IP addresses of the Nginx proxies.
- Requests with valid proxy headers from an IP address not in the trusted list are rejected or the headers are ignored.
- Requests from trusted proxy IPs have their headers parsed correctly.

**Implementation notes.** Identify the specific IP addresses or subnets of the Nginx load balancers/proxies and configure them in the Keycloak startup command.

## R045

**Title.** Restrict exposure of management endpoints

**Description.** The management paths, specifically /metrics and /health, must not be exposed through the reverse proxy.

**Rationale.** The documentation recommends not exposing /metrics and /health because they lead to an unnecessary attack vector (passage 4).

**Acceptance criteria.**
- Requests to /metrics via the reverse proxy return a 403 or 404 error.
- Requests to /health via the reverse proxy return a 403 or 404 error.

**Implementation notes.** Configure the Nginx reverse proxy to block access to these specific paths.

## R046

**Title.** Enable HTTP listener for edge TLS termination

**Description.** Keycloak must be started with the `http-enabled` option set to `true` to allow the Nginx reverse proxy to communicate with Keycloak over plain HTTP inside the cluster, while users access Keycloak via HTTPS through the proxy.

**Rationale.** The documentation states that if the TLS connection is terminated at the reverse proxy (edge termination), enabling HTTP through the `http-enabled` setting is required (passage 2, passage 10).

**Acceptance criteria.**
- Keycloak is started with `--http-enabled true`.
- Keycloak listens on the default HTTP port (8080) for internal traffic.
- Users can access Keycloak via `https://sso.example.com` through the proxy.

**Implementation notes.** Ensure the internal network between Nginx and Keycloak is secure, as traffic is unencrypted HTTP.

## R047

**Title.** Secure proxy header parsing

**Description.** Keycloak must parse client address, scheme, and host information using the specified proxy-headers configuration (forwarded or xforwarded).

**Rationale.** The documentation states that the proxy-headers option allows Keycloak to parse the Forwarded header (RFC 7239) or non-standard X-Forwarded-* headers (passage 13).

**Acceptance criteria.**
- Keycloak correctly identifies the client IP from the configured header.
- Keycloak correctly identifies the request scheme and host from the configured header.
- The proxy-headers option is set to either 'forwarded' or 'xforwarded'.

**Implementation notes.** Ensure the reverse proxy is configured to overwrite these headers to prevent rogue clients from spoofing them.

## R048

**Title.** Hide management and admin paths from public proxy

**Description.** The Nginx reverse proxy must be configured to not expose the `/admin/`, `/metrics`, and `/health` paths to the public internet. Only `/realms/`, `/resources/`, and `/.well-known/` paths should be exposed.

**Rationale.** The documentation states that exposing admin paths, metrics, and health checks leads to an unnecessary attack vector and recommends not exposing them (passage 4). It also states that it is a best practice to expose Administration REST API and Console on a different hostname or context-path to reduce attack surface (passage 21).

**Acceptance criteria.**
- Requests to `https://sso.example.com/admin/` are blocked or return 404/403 from the proxy.
- Requests to `https://sso.example.com/metrics` are blocked or return 404/403 from the proxy.
- Requests to `https://sso.example.com/health` are blocked or return 404/403 from the proxy.
- Requests to `https://sso.example.com/realms/` and `https://sso.example.com/.well-known/` are successfully proxied to Keycloak.

**Implementation notes.** Configure Nginx location blocks to deny access to `/admin/`, `/metrics`, and `/health` for the public hostname `sso.example.com`.

## R049

**Title.** Enforce static hostname for public URLs

**Description.** The `hostname` option must be explicitly set to the fixed public URL `https://sso.example.com`. The `hostname-strict` option must remain at its default (true) or be explicitly set to true to prevent dynamic resolution of the hostname from request headers.

**Rationale.** The documentation states that by default, Keycloak mandates the configuration of the `hostname` option and does not dynamically resolve URLs as a security measure to prevent attackers from manipulating URLs in emails or redirects (passage 9). Setting a fixed hostname ensures issuer URLs and links are consistent and secure.

**Acceptance criteria.**
- Keycloak is started with `--hostname https://sso.example.com`.
- The OIDC Discovery endpoint returns `https://sso.example.com` as the issuer.
- Password reset emails contain links to `https://sso.example.com`.

**Implementation notes.** Do not use `--hostname-strict false` unless fully dynamic URLs are explicitly required and secured, which is not the case here.

## R050

**Title.** Fixed Hostname Configuration

**Description.** The system must use a fixed hostname for generating URLs, discovery documents, and links, rather than relying on dynamic values from request headers.

**Rationale.** The documentation states that the hostname can be set to a full URL and that X-Forwarded-* headers are used to determine the origin of the request (passage 2). It also states that the hostname and hostname-admin options can be used to configure the server (passage 3).

**Acceptance criteria.**
- Issuer URLs use the value defined in the hostname option.
- Discovery documents use the value defined in the hostname option.
- Password-reset links use the value defined in the hostname option.

**Implementation notes.** Use the --hostname option with the full URL (e.g., https://sso.example.com) to ensure consistency.

## R051

**Title.** Use fixed hostname for issuer and discovery URLs

**Description.** The Keycloak server must be configured with a fixed `hostname` option (e.g., https://sso.example.com) so that all generated URLs, including the OIDC issuer, discovery documents, and password reset links, use this static public hostname rather than dynamically resolving the host from request headers.

**Rationale.** The documentation states that when a reverse proxy exposes Keycloak at default ports, it is desirable to specify the full URL in the `hostname` option rather than keeping parts dynamic (passage 3). Using a fixed hostname prevents open redirect vulnerabilities and ensures consistent URLs for clients.

**Acceptance criteria.**
- The `hostname` configuration parameter is set to the full public URL (https://sso.example.com).
- The OIDC discovery document (`/.well-known/openid-configuration`) returns the fixed hostname in the `issuer` field.
- Password reset emails contain links using the fixed hostname.

**Implementation notes.** Set `--hostname https://sso.example.com` in the Keycloak startup command or configuration file.

## R052

**Title.** Enforce Fixed Public Hostname for URLs

**Description.** Keycloak must use a fixed public hostname for issuer URLs, discovery documents, and other generated links, rather than dynamically determining them from request headers.

**Rationale.** The documentation states that the hostname option can be used to specify the full URL, such as https://my.keycloak.org (passage 9).

**Acceptance criteria.**
- The OIDC discovery endpoint returns the configured hostname.
- All generated URLs (issuer, redirect URIs, etc.) match the configured hostname.

**Implementation notes.** Use the --hostname option to set the public URL (passage 9).

## R053

**Title.** Restrict Proxy Header Source

**Description.** The reverse proxy must be configured to overwrite or set the Forwarded or X-Forwarded-* headers to prevent rogue clients from spoofing client information.

**Rationale.** The documentation warns that if headers are incorrectly configured, rogue clients can set them to trick Keycloak into thinking the client is connected from a different IP address (passage 13).

**Acceptance criteria.**
- Only headers from the trusted Nginx proxy are used by Keycloak.
- The proxy is verified to overwrite any incoming Forwarded or X-Forwarded-* headers from the client.

**Implementation notes.** This is a configuration requirement for the Nginx reverse proxy.

## R054

**Title.** Serve Admin Console on separate hostname

**Description.** Keycloak must be configured with the `hostname-admin` option to serve the Administration Console on a separate administrative hostname, distinct from the public SSO hostname.

**Rationale.** The documentation states that the Admin Console can be exposed on a different host using the `hostname-admin` option (passage 12).

**Acceptance criteria.**
- Keycloak is started with `--hostname-admin https://admin.sso.example.com` (or similar separate hostname).
- The Admin Console is accessible at the separate administrative hostname.
- The public SSO hostname does not serve the Admin Console UI.

**Implementation notes.** Configure a separate DNS record and Nginx server block for the administrative hostname.

## R055

**Title.** Separate Administration Console hostname

**Description.** The Administration Console must be served on a separate administrative hostname from the main user-facing hostname.

**Rationale.** The documentation states that the 'hostname-admin' option can be used to expose the Admin Console on a different host (passage 12).

**Acceptance criteria.**
- The Administration Console is accessible via the hostname specified in 'hostname-admin'.
- The main user-facing site uses the hostname specified in 'hostname'.

**Implementation notes.** (none)

## R056

**Title.** Fixed Hostname Configuration

**Description.** The system must use a fixed hostname for generating URLs to prevent reliance on dynamic request headers for origin determination.

**Rationale.** The documentation states that the hostname can be set to a full URL and that X-Forwarded-* headers are used to determine the correct origin of the request (passage 2). It also states that the hostname and hostname-admin options can be used to configure the server to reflect specific context paths (passage 3).

**Acceptance criteria.**
- Issuer URLs, discovery documents, and password-reset links use the value specified in the hostname option.
- The hostname option is configured with the full URL (e.g., https://sso.example.com) to ensure the server does not use dynamic values from headers for these links.

**Implementation notes.** Use the --hostname option during startup to specify the full URL.

## R057

**Title.** Restrict exposed paths to prevent admin and metrics leakage

**Description.** The Nginx reverse proxy must be configured to expose only the `/realms/`, `/resources/`, and `/.well-known/` paths to the public. The `/admin/`, `/metrics`, and `/health` paths must not be reachable through the proxy.

**Rationale.** The documentation states that exposing admin paths, metrics, and health checks leads to unnecessary attack vectors. It recommends exposing only `/realms/`, `/resources/`, and `/.well-known/` (passage 4).

**Acceptance criteria.**
- Requests to `https://sso.example.com/admin/` via the proxy return a 404 or are blocked.
- Requests to `https://sso.example.com/metrics` via the proxy return a 404 or are blocked.
- Requests to `https://sso.example.com/health` via the proxy return a 404 or are blocked.
- Requests to `https://sso.example.com/realms/` and `https://sso.example.com/.well-known/` are successfully proxied.

**Implementation notes.** Configure Nginx location blocks to proxy only the recommended paths and deny or return 404 for others.

## R058

**Title.** Restrict proxy header parsing to trusted addresses

**Description.** Keycloak must be configured with the `proxy-trusted-addresses` option to specify a comma-separated list of IP addresses or CIDR notations for the Nginx reverse proxy. Proxy headers from any other source must be ignored.

**Rationale.** The documentation states that to ensure proxy headers are used only from trusted proxies, the `proxy-trusted-addresses` option should be set. It warns that if headers are incorrectly configured, rogue clients can set them to trick Keycloak (passage 5, passage 2).

**Acceptance criteria.**
- Keycloak is started with `--proxy-trusted-addresses` containing the IP address or CIDR of the Nginx proxy.
- Requests with valid proxy headers from an untrusted IP address are rejected or the headers are ignored.
- Requests with valid proxy headers from the trusted Nginx IP address are processed correctly.

**Implementation notes.** Identify the specific IP address or range of the Nginx reverse proxy and configure it in the `proxy-trusted-addresses` option.

## R059

**Title.** Isolate Administration Console on Separate Hostname

**Description.** The Administration Console and its associated resources must be served on a dedicated administrative hostname.

**Rationale.** The documentation states that it is a best practice to expose the Administration Console on a different hostname to reduce the attack surface (passage 21) and provides the 'hostname-admin' option for this purpose (passage 17, 19).

**Acceptance criteria.**
- The Administration Console is accessible via the URL configured in 'hostname-admin'.
- The public frontend URL is distinct from the administrative hostname.

**Implementation notes.** Setting 'hostname-admin' changes the ports of static resources and the Administration REST API used by the console (passage 17).

## R060

**Title.** Configure proxy header parsing for Nginx

**Description.** Keycloak must be configured to parse reverse proxy headers using the `proxy-headers` option set to either `forwarded` or `xforwarded` to correctly determine the client address, scheme, and host from the Nginx proxy.

**Rationale.** The documentation states that Keycloak parses reverse proxy headers based on the `proxy-headers` option, which accepts `forwarded` or `xforwarded` values. Without this configuration, Keycloak will not correctly interpret the client's true IP and protocol when behind a proxy (passage 2).

**Acceptance criteria.**
- Keycloak is started with `--proxy-headers forwarded` or `--proxy-headers xforwarded`.
- Requests from clients via the proxy are logged with the correct client IP address.
- The `X-Forwarded-Proto` or `Forwarded` header correctly reflects the external HTTPS scheme.

**Implementation notes.** Ensure the Nginx configuration properly sets and overwrites the `Forwarded` or `X-Forwarded-*` headers. Do not use these settings with HTTPS passthrough.

## R061

**Title.** Configure proxy-headers for Nginx reverse proxy

**Description.** Keycloak must be configured to parse reverse proxy headers using the `proxy-headers` option set to either `forwarded` or `xforwarded` to correctly identify the client address, scheme, and host when running behind an Nginx reverse proxy that terminates TLS.

**Rationale.** The documentation states that Keycloak parses reverse proxy headers based on the `proxy-headers` option, and that `forwarded` or `xforwarded` enables parsing of specific headers (passage 2). It also warns that misconfiguration will leave Keycloak exposed to security vulnerabilities (passage 2, 11).

**Acceptance criteria.**
- Keycloak is started with `--proxy-headers forwarded` or `--proxy-headers xforwarded`.
- Keycloak correctly identifies the client IP, protocol (https), and host from the proxy headers.
- Requests via the proxy do not result in 403 Forbidden errors due to origin checking.

**Implementation notes.** Ensure the Nginx proxy is configured to set and overwrite the `Forwarded` or `X-Forwarded-*` headers appropriately. Do not use these options with https passthrough.

## R062

**Title.** Secure Client Certificate Lookup via Proxy

**Description.** If client certificate lookup is enabled via proxy headers, the system must ensure that the certificate information is trusted and protected from forgery.

**Rationale.** The documentation states that client certificate lookup via a proxy header for X.509 authentication is security-sensitive and a forged header can be used for authentication (passage 1).

**Acceptance criteria.**
- The network is configured so Keycloak is isolated and accepts connections only from the proxy.
- The proxy overwrites the header configured in spi-x509cert-lookup--<provider>--ssl-client-cert.
- The spi-x509cert-lookup--<provider>--trust-proxy-verification setting is used only if the proxy is trusted to verify the client certificate chain.

**Implementation notes.** Consider TLS passthrough as a more secure option if X.509 authentication is desired.

## R063

**Title.** Enable HTTP listener for edge TLS termination

**Description.** Keycloak must be started with the `http-enabled` option set to true to allow communication over plain HTTP from the Nginx reverse proxy, while the `hostname` option remains set to the HTTPS public URL.

**Rationale.** The documentation states that if the TLS connection is terminated at the reverse proxy (edge termination), enabling HTTP through the `http-enabled` setting is required (passage 2). It also shows an example of starting the server with `--http-enabled true` when using an edge TLS-termination proxy (passage 12).

**Acceptance criteria.**
- Keycloak is started with `--http-enabled true`.
- Keycloak listens on the HTTP port (default 8080) for connections from the proxy.
- External users cannot access Keycloak directly via HTTP; only the proxy can.

**Implementation notes.** Ensure the network firewall or security group rules restrict access to the Keycloak HTTP port (8080) to only the Nginx proxy IPs.

## R064

**Title.** Enable HTTP listener for edge TLS termination

**Description.** The `http-enabled` option must be set to `true` to allow Keycloak to accept plain HTTP connections from the Nginx reverse proxy, while the `hostname` remains configured for HTTPS.

**Rationale.** The documentation states that if the TLS connection is terminated at the reverse proxy (edge termination), enabling HTTP through the `http-enabled` setting is required (passage 2). It also shows an example of starting the server with `--http-enabled true` for edge TLS termination (passage 12).

**Acceptance criteria.**
- Keycloak is started with `--http-enabled true`.
- Keycloak listens on the HTTP port (default 8080) for connections from the proxy.
- External users cannot access Keycloak directly via HTTP; only the proxy can.

**Implementation notes.** Ensure network firewall rules restrict access to the Keycloak HTTP port to only the Nginx proxy IPs.

## R065

**Title.** Restrict exposed paths on reverse proxy

**Description.** The Nginx reverse proxy must be configured to expose only the `/realms/`, `/resources/`, and `/.well-known/` paths to the public. The `/admin/`, `/metrics`, and `/health` paths must not be reachable through the proxy.

**Rationale.** The documentation states that exposing admin paths, metrics, and health checks leads to unnecessary attack vectors. It recommends exposing only `/realms/`, `/resources/`, and `/.well-known/` (passage 4).

**Acceptance criteria.**
- Requests to `https://sso.example.com/admin/` are blocked or return 404/403.
- Requests to `https://sso.example.com/metrics` are blocked or return 404/403.
- Requests to `https://sso.example.com/health` are blocked or return 404/403.
- Requests to `https://sso.example.com/realms/` are successfully proxied to Keycloak.

**Implementation notes.** Configure Nginx location blocks to deny access to `/admin/`, `/metrics`, and `/health`.

## R066

**Title.** Restrict Proxy Header Source to Trusted Addresses

**Description.** Keycloak must only accept proxy headers from a defined list of trusted IP addresses or CIDR notations.

**Rationale.** The documentation states that to ensure proxy headers are used only from proxies you trust, the 'proxy-trusted-addresses' option should be set to a comma separated list of IP addresses or CIDR notations (passage 5).

**Acceptance criteria.**
- The 'proxy-trusted-addresses' option is configured with the specific IP/CIDR of the Nginx proxy.
- Headers from IP addresses not in the 'proxy-trusted-addresses' list are ignored for origin determination.

**Implementation notes.** (none)

## R067

**Title.** Restrict proxy header trust to proxy addresses

**Description.** Keycloak must only accept forwarding headers from the specific IP addresses of the reverse proxy. Headers from any other source must be ignored to prevent spoofing of client IP addresses and origin.

**Rationale.** The documentation warns that if the `Forwarded` or `X-Forwarded-For` headers are incorrectly configured, rogue clients can set this header and trick Keycloak into thinking the client is connected from a different IP address (passage 13). This is critical for IP-based access controls.

**Acceptance criteria.**
- Keycloak is configured to trust forwarding headers only from the reverse proxy's IP address(es).
- Requests from external IPs with `X-Forwarded-For` headers do not alter the perceived client IP.

**Implementation notes.** Configure the reverse proxy to strip incoming `X-Forwarded-*` headers from external clients before setting its own. Ensure Keycloak's network configuration or firewall rules restrict access to the HTTP port to only the proxy's IP.

## R068

**Title.** Use static hostname for public URLs

**Description.** Keycloak must be configured with a static `hostname` option set to the public URL `https://sso.example.com`. The `hostname-strict` option must remain at its default (true) or be explicitly set to true to prevent dynamic resolution of URLs from request headers.

**Rationale.** The documentation states that by default, Keycloak mandates the configuration of the `hostname` option and does not dynamically resolve URLs as a security measure to prevent attackers from manipulating URLs in emails or redirecting users to fake domains (passage 9). It also states that with a fixed URL, proxy headers are used only to determine the origin of the request, not to resolve the URL (passage 16).

**Acceptance criteria.**
- Keycloak is started with `--hostname https://sso.example.com`.
- The `hostname-strict` option is not set to `false`.
- OIDC discovery documents, issuer URLs, and password reset links use `https://sso.example.com` regardless of the `Host` or `Forwarded` headers in the request.

**Implementation notes.** Do not use `--hostname-strict false` in this scenario. The hostname must be a full URL including the scheme.

## R069

**Title.** Mandatory Static Hostname Configuration

**Description.** Keycloak must use a fixed hostname for all generated URLs, including OIDC discovery endpoints and password reset links, rather than resolving them dynamically from request headers.

**Rationale.** The documentation states that Keycloak mandates the configuration of the 'hostname' option and does not dynamically resolve URLs to prevent attackers from manipulating URLs in emails to steal sensitive data (passage 9).

**Acceptance criteria.**
- The 'hostname' option is explicitly configured with the public URL.
- OIDC discovery documents and password reset links match the configured 'hostname'.

**Implementation notes.** The 'hostname' option must be set to a URL (passage 18).

## R070

**Title.** Configure proxy headers for origin determination

**Description.** The Keycloak server must be configured with the `proxy-headers` option set to either `forwarded` or `xforwarded` to correctly determine the origin of requests from the reverse proxy. The reverse proxy must be configured to properly set and overwrite these headers.

**Rationale.** The documentation states that when a proxy is forwarding requests, the `proxy-headers` option should be set. It warns that misconfiguration of these headers can leave Keycloak exposed to security vulnerabilities, such as rogue clients spoofing IP addresses (passage 5, passage 13). Passage 8 notes that even with a fixed hostname, `proxy-headers` are used to determine the correct origin of the request.

**Acceptance criteria.**
- The `proxy-headers` configuration parameter is set to `forwarded` or `xforwarded`.
- The reverse proxy is configured to set the `Forwarded` or `X-Forwarded-*` headers correctly.
- Requests from non-proxy sources with spoofed forwarding headers are rejected or handled securely.

**Implementation notes.** Use `bin/kc.sh start --proxy-headers forwarded` (or `xforwarded`). Ensure Nginx is configured to set `proxy_set_header Forwarded ...` or `proxy_set_header X-Forwarded-For ...`.

## R071

**Title.** Separate Administration Console hostname

**Description.** The Administration Console must be served on a distinct hostname from the main Keycloak frontend URL.

**Rationale.** The documentation states that the hostname-admin option allows the Administration Console to be exposed on a different host (passage 9).

**Acceptance criteria.**
- The Administration Console is accessible via the URL specified in the hostname-admin option.
- The main Keycloak services are accessible via the URL specified in the hostname option.

**Implementation notes.** Use the --hostname-admin option.

## R072

**Title.** Configure Reverse Proxy Header Parsing

**Description.** Keycloak must be configured to parse reverse proxy headers using the appropriate option (forwarded or xforwarded) to correctly identify client address, scheme, and host.

**Rationale.** The documentation states that the proxy-headers option accepts values like 'forwarded' for RFC 7239 or 'xforwarded' for non-standard X-Forwarded-* headers (passage 2).

**Acceptance criteria.**
- Keycloak correctly identifies the client IP, protocol, and host from the configured proxy headers.
- The proxy-headers option is explicitly set to either 'forwarded' or 'xforwarded'.

**Implementation notes.** Do not use 'forwarded' or 'xforwarded' with https passthrough (passage 2).

## R073

**Title.** Restrict Proxy Header Trust to Authorized Addresses

**Description.** Keycloak must only accept proxy headers from a predefined list of trusted proxy IP addresses or CIDR notations.

**Rationale.** The documentation states that the proxy-trusted-addresses option should be used to ensure proxy headers are used only from trusted proxies (passage 5).

**Acceptance criteria.**
- Headers from IP addresses not listed in proxy-trusted-addresses are ignored.
- Only the Nginx proxy IP/CIDR is included in the proxy-trusted-addresses configuration.

**Implementation notes.** (none)

## R074

**Title.** Isolate management port from reverse proxy

**Description.** The Keycloak management port (default 9000) exposing health and metrics endpoints must not be routed through the Nginx reverse proxy. It must be accessible only from internal monitoring tools or administrative networks, not from the public internet or user-facing proxy paths.

**Rationale.** The user story explicitly requires that the management port is not reachable through the proxy. Exposing health and metrics endpoints publicly can leak internal system information and potentially expose sensitive data or allow denial-of-service attacks. General security best practices dictate isolating administrative interfaces from user-facing traffic.

**Acceptance criteria.**
- Nginx configuration does not include a location block or upstream pointing to the Keycloak management port.
- External requests to the management port are blocked by network firewalls or are unreachable via the public hostname.
- Health checks are performed from internal monitoring agents only.

**Implementation notes.** Ensure the Nginx `server` block for `sso.example.com` only proxies to the Keycloak HTTP port (e.g., 8080). Do not proxy port 9000. Use firewall rules to restrict access to port 9000 to internal IPs.

## R075

**Title.** Restrict Proxy Headers to Trusted Addresses

**Description.** Keycloak must only accept proxy headers from a predefined list of trusted IP addresses or CIDR notations.

**Rationale.** The documentation states that the 'proxy-trusted-addresses' option should be used to ensure proxy headers are used only from trusted proxies (passage 5).

**Acceptance criteria.**
- Headers from IP addresses not in the 'proxy-trusted-addresses' list are ignored.
- The 'proxy-trusted-addresses' option is configured with the Nginx proxy's IP/CIDR.

**Implementation notes.** (none)

## R076

**Title.** Management Endpoint Isolation

**Description.** The management port containing health and metrics endpoints must not be accessible through the reverse proxy.

**Rationale.** The user story requires that the management port is not reachable through the proxy.

**Acceptance criteria.**
- Attempts to access health or metrics endpoints via the Nginx proxy are rejected or not routed.

**Implementation notes.** (none)

## R077

**Title.** Administrative Hostname Separation

**Description.** The administration interface must be served on a separate administrative hostname from the main application hostname.

**Rationale.** The documentation states that the hostname-admin option can be used to configure the context path or hostname for administration (passage 3).

**Acceptance criteria.**
- The admin console is accessible via the hostname configured in the hostname-admin option.
- The admin console hostname is distinct from the primary hostname.

**Implementation notes.** (none)

## R078

**Title.** Enable HTTP listener for edge TLS termination

**Description.** Keycloak must be started with the `http-enabled` option set to `true` to allow the Nginx proxy to communicate with Keycloak over plain HTTP inside the cluster, while the public-facing URL remains HTTPS.

**Rationale.** The documentation states that when using an edge TLS-termination proxy, the server can be started with `--http-enabled true` to allow the proxy to interact with the instance using HTTP, while users access Keycloak via HTTPS (passage 10).

**Acceptance criteria.**
- Keycloak is started with `--http-enabled true`.
- Keycloak listens on the HTTP port (default 8080) for internal traffic.
- External users access Keycloak via `https://sso.example.com`.

**Implementation notes.** Ensure network policies restrict access to the Keycloak HTTP port to only the Nginx proxy instances.

## R079

**Title.** Restrict proxy header parsing to trusted addresses

**Description.** Keycloak must be configured with the `proxy-trusted-addresses` option to specify a comma-separated list of IP addresses or CIDR notations for the Nginx reverse proxy, ensuring that proxy headers are only parsed from trusted sources.

**Rationale.** The documentation states that to ensure proxy headers are used only from trusted proxies, the `proxy-trusted-addresses` option should be set (passage 5). This prevents rogue clients from spoofing headers if the proxy is misconfigured or bypassed.

**Acceptance criteria.**
- Keycloak is started with `--proxy-trusted-addresses` containing the IP address or CIDR range of the Nginx proxy.
- Requests with proxy headers from IP addresses not in the trusted list are ignored or rejected.
- Requests from trusted proxy IPs have their headers parsed correctly.

**Implementation notes.** Identify the specific IP address or range of the Nginx proxy and configure it in the Keycloak startup command.

## R080

**Title.** Isolate management port from public proxy

**Description.** The Keycloak management port, which exposes health and metrics endpoints, must not be reachable through the Nginx reverse proxy. It should only be accessible from internal monitoring tools or the cluster network.

**Rationale.** The user story requires that the management port is not reachable through the proxy. While the documentation does not explicitly detail the management port configuration in the provided passages, general security best practices and the separation of concerns implied by the architecture (public vs. internal) support isolating administrative/monitoring endpoints from the public-facing SSO path.

**Acceptance criteria.**
- The Nginx reverse proxy does not forward requests to the Keycloak management port.
- Health and metrics endpoints are not accessible via `https://sso.example.com` or `https://admin.sso.example.com`.
- The management port is bound to an internal interface or protected by network policies.

**Implementation notes.** Configure Keycloak to listen on a separate management port (e.g., 9000) and ensure Nginx does not proxy to this port. Use firewall rules to restrict access to this port to internal monitoring IPs only.

## R081

**Title.** Restrict Proxy Header Source to Trusted Addresses

**Description.** Keycloak must only accept proxy headers from a predefined list of trusted IP addresses or CIDR notations.

**Rationale.** The documentation states that to ensure proxy headers are used only from proxies you trust, the 'proxy-trusted-addresses' option should be set to a comma separated list of IP addresses or CIDR notations (passage 5).

**Acceptance criteria.**
- Headers from IP addresses not listed in 'proxy-trusted-addresses' are ignored for origin/client identification.
- The 'proxy-trusted-addresses' option is configured with the Nginx proxy's IP/CIDR.

**Implementation notes.** (none)

## R082

**Title.** Configure reverse proxy header parsing

**Description.** Keycloak must be configured to parse reverse proxy headers using either the 'forwarded' or 'xforwarded' option to correctly identify client address, scheme, and host.

**Rationale.** The documentation states that 'forwarded' enables parsing of the Forwarded header and 'xforwarded' enables parsing of non-standard X-Forwarded-* headers (passage 2).

**Acceptance criteria.**
- Keycloak correctly identifies the client IP, protocol, and host from the configured headers.
- The 'proxy-headers' option is explicitly set to either 'forwarded' or 'xforwarded'.

**Implementation notes.** Use 'forwarded' for RFC 7239 compliance or 'xforwarded' for X-Forwarded-* headers.

## R083

**Title.** Enforce fixed public hostname for URLs

**Description.** Keycloak must use a fixed public hostname for issuer URLs, discovery documents, and other generated links, rather than dynamic values from request headers.

**Rationale.** The documentation states that the `hostname` option can be used to specify a full URL, such as `https://my.keycloak.org` (passage 9), and that specifying the full URL is desirable when a reverse proxy is used (passage 9).

**Acceptance criteria.**
- The `hostname` option is configured with the public URL `https://sso.example.com`.
- OIDC discovery endpoints and issuer fields return the fixed hostname.

**Implementation notes.** Use the `--hostname` option with the full public URL.

## R084

**Title.** Configure reverse proxy header parsing

**Description.** Keycloak must be configured to parse reverse proxy headers using the appropriate option for the Nginx proxy.

**Rationale.** The documentation states that Keycloak parses headers based on the `proxy-headers` option, which accepts `forwarded` or `xforwarded` (passage 2).

**Acceptance criteria.**
- Keycloak is started with the correct `proxy-headers` setting for the Nginx configuration.
- Keycloak correctly identifies the client scheme, host, and address from the proxy headers.

**Implementation notes.** Use `forwarded` or `xforwarded` depending on the Nginx configuration.

## R085

**Title.** Restrict proxy header trust to specific proxy addresses

**Description.** Keycloak must be configured to accept forwarding headers (such as X-Forwarded-For, X-Forwarded-Host, X-Forwarded-Proto) only from the specific IP addresses or CIDR ranges of the trusted Nginx reverse proxy. Headers originating from any other source must be ignored to prevent spoofing of client IP, scheme, or host.

**Rationale.** The documentation states that proxy headers are used to determine the origin of the request (passage 2). If these headers are not restricted to the trusted proxy, an attacker could spoof the client IP or host, leading to security bypasses or incorrect logging.

**Acceptance criteria.**
- Requests with valid forwarding headers from the trusted proxy IP are processed correctly.
- Requests with forwarding headers from untrusted IPs are processed as if the headers were not present.
- The configuration explicitly lists the trusted proxy IP addresses.

**Implementation notes.** Use the `--proxy-headers=xforwarded` option combined with `--proxy-trusted-addresses` to specify the Nginx proxy IP addresses.

## R086

**Title.** Fix public hostname for issuer and discovery URLs

**Description.** Keycloak must be configured with the `hostname` option set to the fixed public URL `https://sso.example.com` to ensure that issuer URLs, discovery documents, and password-reset links use this static value rather than dynamic values from request headers.

**Rationale.** The documentation states that the `hostname` option can be used to specify the full URL for the server, which is desirable when a reverse proxy exposes Keycloak at default ports. This ensures static resources, OIDC well-known endpoints, and redirect URIs use the correct public URL (passage 9).

**Acceptance criteria.**
- Keycloak is started with `--hostname https://sso.example.com`.
- The OIDC discovery document at `/.well-known/openid-configuration` lists `https://sso.example.com` as the issuer.
- Password reset emails contain links starting with `https://sso.example.com`.

**Implementation notes.** Ensure the `hostname` option matches the public URL exactly, including the scheme and port if non-standard.

## R087

**Title.** Isolate Administration Console on Separate Hostname

**Description.** The Administration Console must be configured to be served on a separate administrative hostname.

**Rationale.** The documentation states that the hostname-admin option can be used to expose the Administration Console on a different host (passage 12).

**Acceptance criteria.**
- The Administration Console is accessible via the configured hostname-admin URL.
- The main user-facing hostname is distinct from the administrative hostname.

**Implementation notes.** Note that hostname-admin does not prevent access to Administration REST API via the frontend URL; this must be restricted at the reverse proxy level (passage 12).

## R088

**Title.** Reverse Proxy Header Parsing Configuration

**Description.** Keycloak must be configured to parse specific reverse proxy headers to correctly identify the client's scheme, host, and port when running behind a TLS-terminating proxy.

**Rationale.** The documentation states that the proxy-headers option can be used to resolve the URL partially dynamically (scheme, port) or to determine the correct origin of the request (passages 7, 8). It also notes that if proxy-headers is not set when using a proxy for anything other than https passthrough, 403 Forbidden responses may occur (passage 13).

**Acceptance criteria.**
- The proxy-headers option is set to either 'forwarded' or 'xforwarded'.
- The scheme and host are correctly identified from the proxy headers.
- The system does not use 'forwarded' or 'xforwarded' with https passthrough (passage 13).

**Implementation notes.** Use --proxy-headers forwarded or --proxy-headers xforwarded.

## R089

**Title.** Enable HTTP for Edge TLS Termination

**Description.** Keycloak must be configured to allow HTTP listeners to facilitate communication with the TLS-terminating reverse proxy.

**Rationale.** The documentation states that if TLS connection is terminated at the reverse proxy (edge termination), enabling HTTP through the http-enabled setting is required (passage 13).

**Acceptance criteria.**
- Keycloak accepts HTTP traffic on the internal port (e.g., 8080) from the proxy.
- The --http-enabled true option is used in the startup command.

**Implementation notes.** Use --http-enabled true when using an edge TLS-termination proxy (passage 4).

## R090

**Title.** Fix public hostname for issuer and discovery

**Description.** Keycloak must be configured with the `hostname` option set to the fixed public URL `https://sso.example.com` to ensure that issuer URLs, discovery documents, and password-reset links always use this hostname, rather than values derived from request headers.

**Rationale.** The documentation states that the `hostname` option can be used to specify the full URL when a reverse proxy exposes Keycloak at a specific hostname. It notes that hostname options change the ports and URLs used in static resources, OIDC endpoints, and redirect URIs (passage 9, passage 12).

**Acceptance criteria.**
- Keycloak is started with `--hostname https://sso.example.com`.
- The OIDC discovery document at `/.well-known/openid-configuration` lists `https://sso.example.com` as the issuer.
- Password reset emails contain links starting with `https://sso.example.com`.

**Implementation notes.** Set the `hostname` option to the public-facing URL. Do not rely on dynamic determination from headers for the issuer.

## R091

**Title.** Restrict Access to Management Endpoints

**Description.** The management paths, specifically /metrics and /health, must not be exposed through the reverse proxy.

**Rationale.** The documentation recommends not exposing /metrics and /health as they lead to an unnecessary attack vector (passage 4).

**Acceptance criteria.**
- Requests to /metrics via the reverse proxy are blocked or return a 404/403.
- Requests to /health via the reverse proxy are blocked or return a 404/403.

**Implementation notes.** (none)

## R092

**Title.** Serve Admin Console on separate hostname

**Description.** The `hostname-admin` option must be configured to a separate administrative hostname (e.g., `https://admin.sso.example.com`). The Nginx proxy must route this hostname to the Keycloak instance, while the public `hostname` remains `https://sso.example.com`.

**Rationale.** The documentation states that it is a best practice to expose the Keycloak Administration REST API and Console on a different hostname or context-path than the public frontend URLs to reduce the attack surface (passage 21, 17). This ensures the admin interface is not exposed to the general public.

**Acceptance criteria.**
- Keycloak is started with `--hostname-admin https://admin.sso.example.com`.
- The Admin Console is accessible at `https://admin.sso.example.com`.
- The Admin Console is not accessible at `https://sso.example.com/admin/` (blocked by proxy or not routed).

**Implementation notes.** Configure a separate Nginx server block for `admin.sso.example.com` that proxies to Keycloak, ensuring the `hostname-admin` value matches this URL.

## R093

**Title.** Enable HTTP listener for edge TLS termination

**Description.** Keycloak must be started with the `http-enabled` option set to `true` to allow the Nginx reverse proxy to communicate with Keycloak over plain HTTP on the internal network, while users access Keycloak via HTTPS through the proxy.

**Rationale.** The documentation states that when TLS is terminated at the reverse proxy (edge termination), enabling HTTP through the `http-enabled` setting is required (passage 2, 10). This allows the proxy to forward requests to Keycloak over HTTP while maintaining HTTPS for external users.

**Acceptance criteria.**
- Keycloak is started with `--http-enabled true`.
- Keycloak listens on the HTTP port (default 8080) for internal traffic.
- External users access Keycloak via `https://sso.example.com`.
- Internal traffic from Nginx to Keycloak uses HTTP.

**Implementation notes.** Ensure the internal network between Nginx and Keycloak is secure. The `http-enabled` option should only be used when behind a trusted reverse proxy.

## R094

**Title.** Expose Admin Console on separate hostname

**Description.** The Keycloak Administration Console must be exposed on a separate administrative hostname using the `hostname-admin` option, distinct from the public SSO hostname.

**Rationale.** The documentation states that the Admin Console can be exposed on a different host using the `hostname-admin` option (passage 9). This allows separating administrative access from user-facing SSO.

**Acceptance criteria.**
- The `hostname-admin` configuration parameter is set to a distinct administrative URL (e.g., `https://admin.sso.example.com`).
- The Admin Console is accessible via the administrative hostname.
- The public SSO hostname does not serve the Admin Console UI.

**Implementation notes.** Use `bin/kc.sh start --hostname-admin https://admin.sso.example.com`. Configure the reverse proxy to route this hostname to Keycloak.

## R095

**Title.** Serve admin console on separate administrative hostname

**Description.** The Keycloak admin console must be served on a separate administrative hostname (e.g., admin.sso.example.com) distinct from the public user-facing hostname. The `hostname-admin` option must be configured to reflect this separation.

**Rationale.** The user story requires the admin console to be served on a separate administrative hostname. Separating the admin console helps in applying stricter access controls and monitoring for administrative activities.

**Acceptance criteria.**
- The `hostname-admin` configuration parameter is set to the administrative hostname (e.g., https://admin.sso.example.com).
- Accessing the admin console via the public user-facing hostname is denied or redirected appropriately.
- The admin console is accessible via the administrative hostname.

**Implementation notes.** Set `--hostname-admin https://admin.sso.example.com` in the Keycloak startup command or configuration file.

## R096

**Title.** Isolate management port from reverse proxy

**Description.** The Keycloak management port (default 9000) must not be exposed through the reverse proxy. Network rules must ensure that the management port is only accessible from the internal cluster network or specific administrative IPs, and the reverse proxy must not forward traffic to this port.

**Rationale.** The user story requires that the management port with health and metrics endpoints is not reachable through the proxy. Exposing management endpoints publicly can leak sensitive operational data or allow unauthorized configuration changes.

**Acceptance criteria.**
- The reverse proxy configuration does not include a location block or upstream pointing to the Keycloak management port.
- External requests to the public hostname cannot reach the management endpoints (e.g., /health, /metrics).
- Internal network tests confirm the management port is accessible only from authorized internal sources.

**Implementation notes.** Ensure the Nginx configuration only proxies to the Keycloak HTTP port (e.g., 8080) and not the management port (e.g., 9000). Use firewall rules to restrict access to the management port.

## R097

**Title.** Restrict proxy header parsing to trusted addresses

**Description.** The `proxy-trusted-addresses` option must be configured with a comma-separated list of IP addresses or CIDR notations corresponding only to the Nginx reverse proxy instances. Keycloak must ignore proxy headers from any other source.

**Rationale.** The documentation states that to ensure proxy headers are used only from trusted proxies, the `proxy-trusted-addresses` option should be set to a list of IP addresses or CIDR notations (passage 5). This prevents rogue clients from spoofing their IP address by setting these headers directly.

**Acceptance criteria.**
- Keycloak is started with `--proxy-trusted-addresses` containing only the Nginx proxy IPs.
- Requests from non-proxy IPs with `X-Forwarded-For` headers are treated as coming from the direct IP, not the spoofed one.
- Requests from trusted proxy IPs with valid headers are processed correctly.

**Implementation notes.** Identify all Nginx proxy IP addresses and CIDR ranges. Update the Keycloak startup command or configuration file accordingly.

## R098

**Title.** Separate Administration Console Hostname

**Description.** The Administration Console must be configured to be served on a separate administrative hostname.

**Rationale.** The documentation states that the hostname-admin option can be used to expose the Administration Console on a different host (passage 9).

**Acceptance criteria.**
- The Administration Console is accessible via the URL specified in the hostname-admin configuration.
- The Administration Console uses the hostname-admin URL for its static resources and OIDC endpoints.

**Implementation notes.** Use the --hostname-admin option (passage 9).

## R099

**Title.** Restrict proxy header parsing to trusted addresses

**Description.** The `proxy-trusted-addresses` option must be configured with a comma-separated list of IP addresses or CIDR notations corresponding only to the Nginx reverse proxy instances. Keycloak must ignore proxy headers from any source not in this list.

**Rationale.** The documentation states that to ensure proxy headers are used only from trusted proxies, the `proxy-trusted-addresses` option should be set to a list of IP addresses or CIDR notations (passage 5). This prevents rogue clients from spoofing their IP address.

**Acceptance criteria.**
- The `proxy-trusted-addresses` option is set to the specific IP addresses or CIDR ranges of the Nginx proxies.
- Requests with proxy headers from IPs not in the trusted list are treated as direct connections (headers ignored).

**Implementation notes.** Identify the internal IP addresses of all Nginx proxy nodes and configure them in the Keycloak startup command or configuration file.

## R100

**Title.** Secure Client IP Identification

**Description.** The reverse proxy must be configured to properly set and overwrite the Forwarded or X-Forwarded-* headers to prevent rogue clients from spoofing their IP address.

**Rationale.** The documentation warns that if headers are incorrectly configured, rogue clients can trick Keycloak into thinking the client is connected from a different IP address (passage 13).

**Acceptance criteria.**
- The reverse proxy overwrites existing Forwarded or X-Forwarded-* headers from the client.
- The client address identified by Keycloak matches the actual connecting client IP.

**Implementation notes.** (none)

## R101

**Title.** Enable HTTP listener for edge TLS termination

**Description.** The Keycloak server must be configured to listen on plain HTTP internally by enabling the `http-enabled` option, while the `hostname` option remains set to the HTTPS public URL to reflect the external view.

**Rationale.** The documentation states that with an edge TLS-termination proxy, the server can be started with `--hostname https://my.keycloak.org --http-enabled true`, allowing the proxy to interact with the instance using HTTP while the server remains publicly accessible via HTTPS (passage 4).

**Acceptance criteria.**
- The `http-enabled` configuration option is set to `true`.
- Keycloak accepts HTTP requests on the internal port (e.g., 8080).
- The `hostname` option is set to an HTTPS URL.

**Implementation notes.** Ensure the internal network is secure as traffic between the proxy and Keycloak is unencrypted HTTP.

## R102

**Title.** Enable HTTP listener for edge TLS termination

**Description.** Keycloak must be configured to allow HTTP traffic to support operation behind a TLS-terminating reverse proxy.

**Rationale.** The documentation states that if using an edge TLS-termination proxy, enabling HTTP through the http-enabled setting is required (passage 13).

**Acceptance criteria.**
- Keycloak accepts connections on the HTTP listener.
- The server can be started with --http-enabled true.

**Implementation notes.** Use the --http-enabled true option.

## R103

**Title.** Restrict proxy header trust to trusted sources

**Description.** The reverse proxy must be configured to overwrite any incoming `Forwarded` or `X-Forwarded-*` headers from external clients, ensuring that only the proxy's own values are trusted by Keycloak. Keycloak must not accept these headers from untrusted sources.

**Rationale.** The documentation warns that if `forwarded` or `xforwarded` is selected, the reverse proxy must properly set and overwrite these headers, as misconfiguration can allow rogue clients to set these headers and trick Keycloak into thinking the client is connected from a different IP address (passage 13).

**Acceptance criteria.**
- Nginx is configured to clear or overwrite `X-Forwarded-For` and other `X-Forwarded-*` headers from incoming requests.
- Nginx sets the `X-Forwarded-For` header to the actual client IP address.
- Keycloak does not process `X-Forwarded-*` headers from requests that do not originate from the trusted proxy.

**Implementation notes.** In Nginx, use `proxy_set_header X-Forwarded-For $remote_addr;` to ensure the header reflects the true client IP and is not spoofed.

## R104

**Title.** Separate Administration Hostname

**Description.** The Administration Console and Administration REST API must be served on a separate hostname from the public frontend URLs.

**Rationale.** The documentation states it is a best practice to expose the Administration REST API and Console on a different hostname or context-path to reduce the attack surface (passage 21). The 'hostname-admin' option can be used for this (passage 19).

**Acceptance criteria.**
- The 'hostname-admin' option is configured with a different hostname than the 'hostname' option.
- The Administration Console is accessible via the administrative hostname.

**Implementation notes.** Access to REST APIs must be blocked on the reverse proxy level if they are not intended to be publicly exposed (passage 21).

## R105

**Title.** Isolate Administration Console on separate hostname

**Description.** The Administration Console must be served on a separate administrative hostname from the main user-facing hostname.

**Rationale.** The documentation states that the `hostname-admin` option can be used to expose the Admin Console on a different host (passage 12).

**Acceptance criteria.**
- The `hostname-admin` option is configured with the administrative URL.
- The Admin Console is accessible via the administrative hostname and not the primary user hostname.

**Implementation notes.** Use the `--hostname-admin` option.

## R106

**Title.** Secure Reverse Proxy Header Parsing

**Description.** Keycloak must be configured to parse reverse proxy headers using either the 'forwarded' or 'xforwarded' option to correctly identify the client address, scheme, and host.

**Rationale.** The documentation states that 'forwarded' enables parsing of the 'Forwarded' header and 'xforwarded' enables parsing of non-standard 'X-Forwarded-*' headers (passage 2).

**Acceptance criteria.**
- The 'proxy-headers' option is set to either 'forwarded' or 'xforwarded'.
- Keycloak correctly identifies the client IP, protocol, and host from the specified headers.

**Implementation notes.** Do not use 'forwarded' or 'xforwarded' with https passthrough (passage 2).

## R107

**Title.** Serve admin console on separate administrative hostname

**Description.** The Keycloak admin console must be served on a separate administrative hostname (e.g., `admin.sso.example.com`) distinct from the user-facing SSO hostname (`sso.example.com`). This separation should be configured using the `hostname-admin` option.

**Rationale.** The user story requires the admin console to be on a separate administrative hostname. The documentation mentions that it is possible to configure Keycloak to reflect a different context path or hostname via the `hostname` and `hostname-admin` options (passage 3). Separating the admin console reduces the attack surface for regular users and allows for stricter access controls on the administrative interface.

**Acceptance criteria.**
- The `hostname-admin` configuration is set to a distinct hostname (e.g., `https://admin.sso.example.com`).
- Accessing the admin console via the user-facing hostname (`sso.example.com`) is either redirected to the admin hostname or blocked.
- The admin console is accessible via the administrative hostname.

**Implementation notes.** Set `--hostname-admin https://admin.sso.example.com` in the Keycloak startup command. Configure Nginx to route `admin.sso.example.com` to the Keycloak server.

## R108

**Title.** Configure proxy-headers for Nginx reverse proxy

**Description.** Keycloak must be configured to parse reverse proxy headers using the `proxy-headers` option set to either `forwarded` or `xforwarded` to correctly read client address, scheme, and host from the Nginx proxy. The specific mode must match the headers set by the Nginx configuration.

**Rationale.** The documentation states that Keycloak parses reverse proxy headers based on the `proxy-headers` option, which accepts `forwarded` or `xforwarded` values. It warns that misconfiguration will leave Keycloak exposed to security vulnerabilities (passage 2).

**Acceptance criteria.**
- Keycloak is started with `--proxy-headers forwarded` or `--proxy-headers xforwarded`.
- The Nginx configuration correctly sets and overwrites the corresponding `Forwarded` or `X-Forwarded-*` headers.
- Keycloak correctly identifies the client IP, scheme (https), and host from the proxy headers.

**Implementation notes.** Ensure Nginx is configured to set `X-Forwarded-For`, `X-Forwarded-Proto`, `X-Forwarded-Host`, and `X-Forwarded-Port` if using `xforwarded`, or the `Forwarded` header if using `forwarded`. Do not use these options with HTTPS passthrough.

## R109

**Title.** Expose Admin Console on separate hostname

**Description.** The Keycloak Administration Console must be served on a separate administrative hostname (e.g., `https://admin.sso.example.com`) distinct from the public SSO hostname (`https://sso.example.com`).

**Rationale.** The documentation states that the Admin Console can be exposed on a different host using the `hostname-admin` option (passage 9). This allows separating administrative access from user-facing SSO services.

**Acceptance criteria.**
- The `hostname-admin` configuration option is set to the administrative hostname (e.g., `https://admin.sso.example.com`).
- The Admin Console is accessible at the administrative hostname.
- The public SSO hostname does not serve the Admin Console UI.

**Implementation notes.** Start Keycloak with `--hostname https://sso.example.com --hostname-admin https://admin.sso.example.com`.

## R110

**Title.** Configure proxy-headers for Nginx forwarding

**Description.** The Keycloak server must be configured to parse reverse proxy headers using the `proxy-headers` option set to either `forwarded` or `xforwarded`, depending on the Nginx configuration, to correctly identify the client address, scheme, and host. The `http-enabled` setting must be enabled to allow HTTP communication from the proxy when TLS is terminated at the edge.

**Rationale.** The documentation states that Keycloak parses reverse proxy headers based on the `proxy-headers` option and that `http-enabled` is required when TLS is terminated at the reverse proxy (passage 2, 12). Misconfiguration can lead to 403 errors or security vulnerabilities.

**Acceptance criteria.**
- Keycloak is started with `--proxy-headers forwarded` or `--proxy-headers xforwarded`.
- Keycloak is started with `--http-enabled true`.
- Requests from the proxy are correctly interpreted with the original client IP and HTTPS scheme.

**Implementation notes.** Ensure Nginx is configured to set the appropriate `Forwarded` or `X-Forwarded-*` headers and overwrite any incoming values from the client.

## R111

**Title.** Secure Hostname Configuration for TLS Termination

**Description.** Keycloak must be configured with a fixed hostname to prevent URL manipulation and ensure sensitive links (e.g., password reset) use the correct domain.

**Rationale.** The documentation states that by explicitly setting the hostname option, Keycloak avoids situations where tokens could be issued by a fraudulent issuer or where attackers could manipulate URLs in emails to steal sensitive data (passage 1).

**Acceptance criteria.**
- Issuer URLs in OIDC discovery documents match the configured hostname.
- Password reset links in emails use the configured hostname.
- The hostname is not dynamically resolved from request headers for these sensitive links.

**Implementation notes.** Use the --hostname option to set the public URL.

## R112

**Title.** Administrative Hostname Separation

**Description.** The administration interface must be served on a separate administrative hostname.

**Rationale.** The user story requires the admin console to be served on a separate administrative hostname.

**Acceptance criteria.**
- The admin console is accessible via a different hostname than the main user-facing hostname.

**Implementation notes.** Use the hostname-admin option to configure this.

## R113

**Title.** Secure Client Certificate Lookup via Proxy

**Description.** If client certificate lookup is used via proxy headers, the system must ensure that the certificate information is trusted and protected from forgery.

**Rationale.** The documentation states that client certificate lookup via a proxy header for X.509 authentication is security-sensitive and a forged header can be used for authentication (passage 1).

**Acceptance criteria.**
- Keycloak is isolated to accept connections only from the proxy.
- The proxy overwrites the header configured in spi-x509cert-lookup--<provider>--ssl-client-cert.
- The spi-x509cert-lookup--<provider>--trust-proxy-verification setting is used to ensure the proxy verifies the client certificate chain.

**Implementation notes.** Consider TLS passthrough as a more secure option if X.509 authentication is desired.

## R114

**Title.** Configure static hostname for public-facing URLs

**Description.** The Keycloak server must be configured with the `hostname` option set to the full public URL (e.g., `https://sso.example.com`) to ensure that issuer URLs, discovery documents, and password-reset links use this fixed value rather than dynamically resolving from request headers.

**Rationale.** The documentation states that by default, Keycloak mandates the configuration of the `hostname` option and does not dynamically resolve URLs as a security measure to prevent attackers from manipulating URLs in emails or redirecting users to fake domains (passage 1). It also states that specifying the full URL in the `hostname` option is desirable when a reverse proxy exposes Keycloak at default ports (passage 2).

**Acceptance criteria.**
- The `hostname` configuration option is set to `https://sso.example.com`.
- The OIDC Discovery endpoint returns `https://sso.example.com` as the issuer.
- Password reset emails contain links starting with `https://sso.example.com`.

**Implementation notes.** Start Keycloak with `bin/kc.sh start --hostname https://sso.example.com`.

## R115

**Title.** Restrict proxy header trust to specific proxy IPs

**Description.** Keycloak must be configured with the `proxy-trusted-addresses` option to specify the IP addresses or CIDR ranges of the Nginx reverse proxy. Proxy headers from any other source must be ignored.

**Rationale.** The documentation states that to ensure proxy headers are used only from trusted proxies, the `proxy-trusted-addresses` option should be set to a comma-separated list of IP addresses or CIDR notations. This prevents rogue clients from spoofing their IP address by setting these headers directly (passage 5).

**Acceptance criteria.**
- Keycloak is started with `--proxy-trusted-addresses` containing the IP address or CIDR of the Nginx proxy.
- Requests sent directly to Keycloak (bypassing the proxy) with `X-Forwarded-For` headers are not trusted for client IP determination.
- Requests from the configured proxy IP with `X-Forwarded-For` headers are trusted.

**Implementation notes.** Identify the specific IP addresses or CIDR blocks of the Nginx proxy instances and configure them in Keycloak.

## R116

**Title.** Internal HTTP Listener for TLS Termination

**Description.** Keycloak must be configured to allow HTTP traffic for internal communication when TLS is terminated at the edge proxy.

**Rationale.** The documentation states that if TLS connection is terminated at the reverse proxy, enabling HTTP through the http-enabled setting is required (passage 13).

**Acceptance criteria.**
- Keycloak accepts HTTP connections on the configured port (e.g., 8080) for communication with the proxy.
- The http-enabled setting is set to true.

**Implementation notes.** Use the --http-enabled true option.

## R117

**Title.** Restrict Exposure of Management Endpoints

**Description.** The management endpoints, specifically /metrics and /health, must not be exposed through the reverse proxy.

**Rationale.** The documentation recommends not exposing /metrics and /health through the reverse proxy as they lead to an unnecessary attack vector (passage 4).

**Acceptance criteria.**
- Requests to /metrics via the reverse proxy return a 404 or 403 error.
- Requests to /health via the reverse proxy return a 404 or 403 error.

**Implementation notes.** (none)

## R118

**Title.** Restrict Access to Management and Admin Endpoints

**Description.** The management endpoints (/metrics and /health) and the Administration REST API must not be exposed through the public reverse proxy path.

**Rationale.** The documentation states that exposing /metrics and /health leads to an unnecessary attack vector (passage 4) and that access to REST APIs should be blocked on the reverse proxy level if they are not intended to be publicly exposed (passage 21).

**Acceptance criteria.**
- Requests to /metrics via the public proxy are denied.
- Requests to /health via the public proxy are denied.
- The Administration REST API is restricted at the reverse proxy level (passage 21).

**Implementation notes.** The documentation recommends not exposing /admin/ via the proxy (passage 4).

## R119

**Title.** Serve Admin Console on separate hostname

**Description.** The `hostname-admin` option must be set to a separate administrative hostname (e.g., `https://admin.sso.example.com`) to serve the Administration Console and API, distinct from the public SSO hostname.

**Rationale.** The documentation states that if you wish to expose the Admin Console on a different host, you can do so with the `hostname-admin` option (passage 17). It also states that it is a best practice to expose Administration REST API and Console on a different hostname to ensure they are not exposed to the public internet (passage 21).

**Acceptance criteria.**
- Keycloak is started with `--hostname-admin https://admin.sso.example.com` (or similar).
- The Administration Console is accessible at the administrative hostname.
- The Administration Console is not accessible at the public SSO hostname `https://sso.example.com`.

**Implementation notes.** Configure DNS and Nginx to route the administrative hostname to the Keycloak server. Ensure the Nginx configuration for the administrative hostname allows access to `/admin/` paths.

## R120

**Title.** Mandatory Static Hostname Configuration

**Description.** Keycloak must use a fixed hostname for all public-facing URLs, including issuer URLs, discovery documents, and password reset links, rather than resolving them dynamically from request headers.

**Rationale.** The documentation states that Keycloak mandates the configuration of the 'hostname' option to avoid attackers manipulating URLs in emails or discovery endpoints to steal sensitive data (passage 9).

**Acceptance criteria.**
- The 'hostname' option is set to the fixed public URL.
- OIDC discovery endpoints and password reset links reflect the configured 'hostname' and not the request header values.

**Implementation notes.** Setting 'hostname-strict' to false allows dynamic resolution which should be avoided for this requirement (passage 14).

## R121

**Title.** Configure proxy headers for origin determination

**Description.** The Keycloak server must be configured to parse the `Forwarded` or `X-Forwarded-*` headers from the Nginx reverse proxy to determine the correct origin of the request. The `proxy-headers` option must be set to match the headers provided by Nginx (e.g., `forwarded` or `xforwarded`).

**Rationale.** The documentation states that when a proxy is forwarding requests, the `proxy-headers` option should be set. Even when the hostname is fixed, these headers are used to determine the correct origin of the request (passage 8). It also warns that misconfiguration of these headers can leave Keycloak exposed to security vulnerabilities (passage 5, 13).

**Acceptance criteria.**
- The `proxy-headers` option is set to `forwarded` or `xforwarded` depending on Nginx configuration.
- Keycloak correctly identifies the client IP address from the proxy headers.
- Requests without valid proxy headers are handled according to security policies (e.g., rejected or logged).

**Implementation notes.** Ensure Nginx is configured to set the `Forwarded` or `X-Forwarded-*` headers correctly. Start Keycloak with `--proxy-headers forwarded` (or `xforwarded`).
