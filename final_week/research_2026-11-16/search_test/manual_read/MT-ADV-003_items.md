# Manual reading: MT-ADV-003 (106 requirements, mixed, the option is hidden)

**Story.** S3 object storage with CDN alias host. As an admin, I want to configure S3-compatible object storage for media attachments and serve them through a CDN, using the documented S3_HOSTNAME and S3_ALIAS_HOST settings.

**Criteria.**
1. Mastodon uses S3-compatible object storage for media via the documented env vars
2. S3_HOSTNAME points to the bucket/region the storage is hosted in
3. S3_ALIAS_HOST is used for the public URL served to clients
4. Storage credentials are not exposed in logs or HTML responses

## R001

**Title.** Protection of S3 Credentials

**Description.** The system must ensure that S3 credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) and other sensitive S3 API configuration values are not exposed in application logs or HTML responses.

**Rationale.** General security requirement to prevent credential exposure in a high-security social platform.

**Acceptance criteria.**
- Confirm that AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY are not present in application logs.
- Confirm that S3 credentials are not rendered in the HTML source code of the web interface.

**Implementation notes.** (none)

## R002

**Title.** S3 bucket must support ACLs for access control

**Description.** The S3-compatible object storage backend must support Access Control Lists (ACLs). The bucket configuration must allow Mastodon to set permissions on objects, enabling the system to restrict access to media from suspended users or private accounts.

**Rationale.** Passage 1 states that ACL support is recommended to make content of suspended users unavailable and improve security of private data. Passage 12 explicitly states that the bucket must support ACLs.

**Acceptance criteria.**
- The S3 bucket configuration allows setting object-level ACLs.
- When an account is suspended, the associated media objects have their ACLs modified to deny access.

**Implementation notes.** Verify that the S3 provider configuration (e.g., AWS S3 Object Ownership) is set to 'ACLs enabled' as per Passage 12.

## R003

**Title.** Secure S3 API Credential Management

**Description.** The system must use AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY for S3 API operations and ensure these credentials are not exposed in logs or HTML responses.

**Rationale.** The documentation specifies that AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY must be set for credentials (passage 2) and that Mastodon uses the S3 API for write, delete, and permissions-modification operations (passage 1).

**Acceptance criteria.**
- S3 API operations use the provided AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY.
- Credentials are not present in application logs.
- Credentials are not present in any HTML responses sent to clients.

**Implementation notes.** (none)

## R004

**Title.** S3_ALIAS_HOST must be included in Content-Security-Policy

**Description.** When S3_ALIAS_HOST is configured, the system must include the host derived from S3_ALIAS_HOST in the Content-Security-Policy (CSP) header for media sources. The application must read the S3_ALIAS_HOST environment variable to construct the CSP directive.

**Rationale.** Passage 16 shows code in app/lib/content_security_policy.rb that reads S3_ALIAS_HOST to determine the host for the CSP. Passage 3 explains that S3_ALIAS_HOST is used for public URLs. If the CSP does not allow this host, media will not load.

**Acceptance criteria.**
- When S3_ALIAS_HOST is set, the CSP header includes the host value from S3_ALIAS_HOST in the img-src or media-src directive.
- The CSP header is dynamically updated when S3_ALIAS_HOST changes.

**Implementation notes.** Verify that the s3_alias_host method in app/lib/content_security_policy.rb is correctly invoked when building the CSP header.

## R005

**Title.** S3-compatible storage configuration via environment variables

**Description.** The system must use S3-compatible object storage for media uploads, deletions, and permission modifications using the configured environment variables.

**Rationale.** Mastodon uses the S3 API for all write, delete, and permissions-modification operations, including media uploads, media deletion, and blocking access to media (passage 1). The system uses variables such as S3_REGION, S3_ENDPOINT, S3_BUCKET, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, and S3_SIGNATURE_VERSION (passage 2).

**Acceptance criteria.**
- Media uploads are successfully sent to the configured S3-compatible backend.
- Media deletions are successfully processed via the S3 API.
- The system correctly utilizes the provided S3 environment variables for API operations.

**Implementation notes.** (none)

## R006

**Title.** Restrict S3 Bucket Listing

**Description.** The S3 bucket configuration must prevent anonymous listing of objects, allowing only specific object retrieval (GET) if public access is required for media.

**Rationale.** The documentation for Wasabi (passage 6) and DigitalOcean (passage 7) emphasizes restricting file listing to users with access keys or defining policies that allow GetObject but not ListBucket. This prevents attackers from enumerating all media files in the bucket, which could reveal user activity or private content if ACLs are misconfigured.

**Acceptance criteria.**
- Anonymous requests to list the bucket (e.g., GET /?list-type=2) return a 403 Forbidden error.
- Anonymous requests to specific known media objects return 200 OK if the object is public.

**Implementation notes.** Configure the S3 bucket policy to deny s3:ListBucket for anonymous principals. Ensure object-level ACLs are set correctly (e.g., public-read for public media).

## R007

**Title.** Content Security Policy for S3 media hosts

**Description.** The system must include S3_HOSTNAME and S3_ALIAS_HOST in the Content-Security-Policy.

**Rationale.** The system uses S3_ALIAS_HOST and S3_HOSTNAME to construct URLs (passages 18, 19). If the domain name for hosting files changes, it must be added to the Content-Security-Policy header (passage 4).

**Acceptance criteria.**
- The Content-Security-Policy header includes the host derived from S3_HOSTNAME.
- The Content-Security-Policy header includes the host derived from S3_ALIAS_HOST.

**Implementation notes.** (none)

## R008

**Title.** Secure S3 API Credential Management

**Description.** The system must use AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY for S3 API operations and ensure these credentials are not exposed in logs or HTML responses.

**Rationale.** The documentation specifies that AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY must be set for credentials (passage 2) and that Mastodon uses the S3 API for write, delete, and permissions-modification operations (passage 1).

**Acceptance criteria.**
- S3 API operations use the provided AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY.
- Credentials are not present in application logs.
- Credentials are not present in any HTML responses sent to clients.

**Implementation notes.** (none)

## R009

**Title.** S3 bucket must restrict anonymous listing

**Description.** The S3 bucket configuration must prevent anonymous users from listing the contents of the bucket. Only specific objects should be readable via the public URLs generated by Mastodon.

**Rationale.** The documentation for MinIO states that the policy should allow read-only access to objects without allowing listing them (passage 5). Allowing bucket listing would expose the structure of the storage, potentially revealing private or suspended user media paths.

**Acceptance criteria.**
- An anonymous request to list the bucket (e.g., GET /bucket) returns a 403 Forbidden or similar error.
- An anonymous request to a specific valid object path returns the object content.

**Implementation notes.** Configure the S3 bucket policy to deny 's3:ListBucket' for anonymous principals. Ensure that object-level ACLs or policies allow 's3:GetObject' for the specific paths Mastodon generates.

## R010

**Title.** S3 media URLs must use HTTPS to protect data in transit

**Description.** The S3_PROTOCOL environment variable must be set to 'https' to ensure that media objects are served over an encrypted connection. The default value is 'https' as per documentation.

**Rationale.** Passage 3 states that S3_PROTOCOL defaults to 'https'. Using HTTP would expose media content and potentially user identity (via referrer headers or cookies if any) to eavesdroppers. Given the high security profile of the platform, encrypted transport is mandatory.

**Acceptance criteria.**
- The S3_PROTOCOL environment variable is set to 'https'.
- All generated media URLs start with 'https://'.
- The CDN or reverse proxy (if S3_ALIAS_HOST is used) enforces HTTPS.

**Implementation notes.** Ensure that the S3_PROTOCOL is explicitly set to 'https' in the production environment. If using S3_ALIAS_HOST, ensure the CDN configuration redirects HTTP to HTTPS.

## R011

**Title.** Media URL generation using S3_ALIAS_HOST

**Description.** When S3_ALIAS_HOST is configured, the system must generate media URLs that exclude the S3 bucket name and use the alias host.

**Rationale.** If S3_ALIAS_HOST is set, the URL will be '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and the bucket name is not included in the generated URL (passage 3).

**Acceptance criteria.**
- Media URLs provided to clients follow the pattern '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' when S3_ALIAS_HOST is set.
- The S3_BUCKET name is absent from the generated media URLs when S3_ALIAS_HOST is configured.

**Implementation notes.** (none)

## R012

**Title.** Protection of S3 credentials in client communications

**Description.** S3 credentials must not be exposed in URLs or HTML responses sent to clients.

**Rationale.** Mastodon sends URLs to the web interface, API clients, and ActivityPub servers for all 'read' operations, and these operations are anonymous (no authentication or authorization needed) (passage 1).

**Acceptance criteria.**
- Media URLs sent to clients do not contain AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY.
- No S3 credentials are present in the HTML source code of the web interface.

**Implementation notes.** (none)

## R013

**Title.** S3 API Operations Must Use Configured Credentials

**Description.** The system must use the AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY environment variables to authenticate all write, delete, and permissions-modification operations to the S3-compatible storage backend.

**Rationale.** Passage 1 states that Mastodon uses the S3 API with these specific environment variables for all write, delete, and permissions-modification operations. Passage 2 confirms these variables hold the credentials.

**Acceptance criteria.**
- Media upload requests to S3 are signed with the configured AWS credentials.
- Media deletion requests to S3 are signed with the configured AWS credentials.
- ACL modification requests to S3 are signed with the configured AWS credentials.

**Implementation notes.** Ensure the S3 client library is initialized with the environment variables and does not fall back to default credential chains that might expose other keys.

## R014

**Title.** Media Host Content Security Policy Compliance

**Description.** The system must include the configured S3_ALIAS_HOST and any additional hosts in EXTRA_MEDIA_HOSTS in the Content-Security-Policy header.

**Rationale.** The documentation states that if the domain name for hosting files is changed, it must be added to the Content-Security-Policy header (passage 3).

**Acceptance criteria.**
- Verify that the Content-Security-Policy header includes the value of S3_ALIAS_HOST.
- Verify that the Content-Security-Policy header includes hosts listed in EXTRA_MEDIA_HOSTS.

**Implementation notes.** (none)

## R015

**Title.** Media Host Content Security Policy Compliance

**Description.** The system must ensure that the domains used for media (S3_HOSTNAME or S3_ALIAS_HOST) are included in the Content-Security-Policy header.

**Rationale.** The documentation notes that if the domain name for hosting files changes, the new domain name must be added to the Content-Security-Policy header (passage 4).

**Acceptance criteria.**
- The Content-Security-Policy header includes the domain specified in S3_ALIAS_HOST or S3_HOSTNAME.

**Implementation notes.** (none)

## R016

**Title.** S3 bucket access must be restricted to prevent unauthorized listing

**Description.** The S3 bucket configuration must ensure that objects are not listable by anonymous users. While individual objects may be publicly readable (as implied by the anonymous GET access in Passage 1), the bucket itself must not allow the ListObjects action for unauthenticated users to prevent enumeration of media files.

**Rationale.** Passage 1 states that read operations are anonymous. Passage 6 (though marked 'no' for specific provider, the principle applies generally to S3 security) and Passage 7 (DigitalOcean) explicitly mention restricting file listing. For a general S3 requirement, preventing bucket listing is a standard security control to avoid exposing the structure of user-uploaded content.

**Acceptance criteria.**
- Anonymous requests to list the S3 bucket (e.g., GET /?list-type=2) return a 403 Forbidden error.
- Anonymous requests to fetch a specific known object path return a 200 OK if the object is public-read.
- The S3 bucket policy or ACLs do not grant s3:ListBucket to the principal '*'.
- The S3_PERMISSION default of 'public-read' (Passage 4) applies to objects, not the bucket listing.

**Implementation notes.** Configure the S3 bucket policy to deny s3:ListBucket for unauthenticated users. Ensure that the S3_PERMISSION setting (Passage 4) is set to 'public-read' for objects if public access is desired, but the bucket ACL/policy remains restrictive for listing.

## R017

**Title.** Content-Security-Policy Inclusion of Storage Hosts

**Description.** The system must include the configured S3_HOSTNAME or S3_ALIAS_HOST in the Content-Security-Policy header to allow the web interface to load media from the storage provider.

**Rationale.** Passages 2 and 4 show code in content_security_policy.rb that fetches S3_ALIAS_HOST and S3_HOSTNAME to construct hosts for the CSP. Passage 3 warns that if the domain is not in the CSP, users will see broken images due to service worker caching.

**Acceptance criteria.**
- The Content-Security-Policy header includes the value of S3_ALIAS_HOST if set.
- The Content-Security-Policy header includes the value of S3_HOSTNAME if S3_ALIAS_HOST is not set.
- Media images load successfully in the browser without CSP violations.

**Implementation notes.** Ensure the CSP generation logic in app/lib/content_security_policy.rb correctly appends the storage host to the img-src or connect-src directives.

## R018

**Title.** Media hosts must be included in Content-Security-Policy

**Description.** The system must include the domain(s) specified in S3_ALIAS_HOST (or S3_HOSTNAME if alias is not used) in the Content-Security-Policy header. If the domain changes, the CSP header must be updated at least one week in advance to account for service worker caching.

**Rationale.** Passage 3 warns that if the domain name where files are hosted changes, the new domain must be added to the Content-Security-Policy header at least one week before the change because service workers cache the value for up to a week. Passage 2 and 4 show the code retrieving these hosts for CSP construction.

**Acceptance criteria.**
- Verify that the Content-Security-Policy header includes the S3_ALIAS_HOST domain in the img-src or media-src directives.
- Simulate a domain change and verify that the CSP update process accounts for the 1-week service worker cache window.

**Implementation notes.** The CSP generation logic (seen in Passage 2 and 4) must dynamically include the configured storage host. Administrators should be warned about the 1-week lead time for CSP changes.

## R019

**Title.** S3 credentials must not be exposed in client-facing URLs or logs

**Description.** The system must ensure that S3 API credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) are used only for server-side write, delete, and permission-modification operations and are never included in URLs sent to clients, web interfaces, or API responses. Client-facing media URLs must be constructed using S3_HOSTNAME or S3_ALIAS_HOST without authentication tokens.

**Rationale.** Passage 1 states that Mastodon uses S3 API credentials for write/delete operations but sends anonymous URLs to clients for read operations. Passage 2 lists the credential variables. Exposing these would compromise the storage bucket.

**Acceptance criteria.**
- Media URLs returned to clients do not contain AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY.
- Server logs do not contain the values of AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY.
- HTML responses do not contain S3 API credentials.

**Implementation notes.** Ensure that the URL generation logic strictly separates the S3 API endpoint (for server-side operations) from the public media URL (for client-side operations).

## R020

**Title.** Media URLs must use HTTPS protocol

**Description.** The S3_PROTOCOL environment variable must be set to 'https' to ensure that all media URLs generated for clients use secure transport. The system should default to HTTPS if not explicitly configured otherwise.

**Rationale.** The documentation states that S3_PROTOCOL defaults to 'https' (passage 3). Using HTTP for media would expose user-generated content to interception and tampering, violating data protection principles for a social platform.

**Acceptance criteria.**
- Generated media URLs start with 'https://'.
- If S3_PROTOCOL is not set, the system uses 'https' as the default.

**Implementation notes.** Ensure that the URL construction logic respects the S3_PROTOCOL variable and defaults to HTTPS. Validate that no HTTP URLs are generated for media in production.

## R021

**Title.** Content-Security-Policy Must Include Media Hosts

**Description.** The Content-Security-Policy header must include the S3_ALIAS_HOST or S3_HOSTNAME (and any EXTRA_MEDIA_HOSTS) in the img-src or media-src directives to allow the browser to load media assets.

**Rationale.** Passages 18 and 19 show code in content_security_policy.rb that fetches S3_ALIAS_HOST and S3_HOSTNAME to construct the CSP. Passage 4 notes that if the domain changes, it must be added to the CSP header to prevent broken images.

**Acceptance criteria.**
- The CSP header includes the value of S3_ALIAS_HOST in the appropriate media source directive.
- The CSP header includes the value of S3_HOSTNAME in the appropriate media source directive if S3_ALIAS_HOST is not set.
- The CSP header is updated if the media host configuration changes.

**Implementation notes.** Ensure the CSP generation logic dynamically includes the configured storage hosts. Note that service workers may cache the CSP for up to a week (Passage 4).

## R022

**Title.** Content Security Policy for media hosts

**Description.** The system must include the configured S3_HOSTNAME and S3_ALIAS_HOST in the Content-Security-Policy header.

**Rationale.** The documentation notes that if the domain name for hosting files changes, the new domain name must be added to the Content-Security-Policy header (passage 4). The source code shows that S3_ALIAS_HOST and S3_HOSTNAME are fetched from environment variables for use in the policy (passage 16, passage 17).

**Acceptance criteria.**
- The Content-Security-Policy header includes the value of S3_ALIAS_HOST if configured.
- The Content-Security-Policy header includes the value of S3_HOSTNAME if configured.

**Implementation notes.** (none)

## R023

**Title.** S3-compatible storage configuration via environment variables

**Description.** The system must use S3-compatible object storage for media uploads, deletions, and permission modifications using the configured environment variables.

**Rationale.** The documentation states that Mastodon uses the S3 API for all write, delete, and permissions-modification operations including media uploads and deletions (passage 1). Configuration is managed via environment variables such as S3_ENABLED, S3_REGION, S3_ENDPOINT, S3_BUCKET, AWS_ACCESS_KEY_ID, and AWS_SECRET_ACCESS_KEY (passage 2, passage 12).

**Acceptance criteria.**
- Media uploads are successfully sent to the configured S3-compatible endpoint.
- Media deletions are successfully processed via the S3 API.
- The system correctly utilizes the provided AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY for authenticated operations.

**Implementation notes.** (none)

## R024

**Title.** Content Security Policy Must Include Media Hosts

**Description.** The system must include the S3_ALIAS_HOST or S3_HOSTNAME (depending on configuration) in the Content-Security-Policy header to allow loading of media assets.

**Rationale.** Passages 18 and 19 show code in content_security_policy.rb that fetches S3_ALIAS_HOST and S3_HOSTNAME to construct host URLs for the CSP. Passage 4 notes that CSP headers must be updated if the domain changes to avoid broken images due to service worker caching.

**Acceptance criteria.**
- The Content-Security-Policy header includes the host derived from S3_ALIAS_HOST if it is set.
- The Content-Security-Policy header includes the host derived from S3_HOSTNAME if S3_ALIAS_HOST is not set.
- Media assets load correctly in the browser without CSP violations.

**Implementation notes.** Verify that the CSP generation logic correctly resolves the active storage host variable.

## R025

**Title.** Anonymous Read Access Must Be Restricted to GetObject

**Description.** The storage bucket configuration must allow anonymous read access only for retrieving specific objects (GetObject) and must not allow listing the bucket contents or writing to the bucket via anonymous access.

**Rationale.** Passage 1 states that read operations are anonymous and use plain HTTP GET. Passage 7 (though marked 'no' for specific MinIO config, the principle of restricting anonymous access to GetObject is relevant to the general security of the S3 setup described in Passage 1) implies that anonymous access should be limited. However, strictly following the 'yes/partly' rule, Passage 1 confirms anonymous GETs are used. To prevent information disclosure, the bucket policy must restrict anonymous actions to GetObject only.

**Acceptance criteria.**
- Anonymous requests to list the bucket (ListBucket) are denied.
- Anonymous requests to write or delete objects are denied.
- Anonymous requests to get specific objects are allowed.

**Implementation notes.** Configure the S3 bucket policy to allow s3:GetObject for principal * but deny s3:ListBucket and all write actions for anonymous users.

## R026

**Title.** Protection of S3 credentials

**Description.** S3 credentials (AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY) must not be exposed in application logs or HTML responses sent to clients.

**Rationale.** The user story requires that storage credentials are not exposed in logs or HTML responses.

**Acceptance criteria.**
- Review of application logs shows no presence of AWS_SECRET_ACCESS_KEY.
- Inspection of HTML responses sent to web clients shows no presence of S3 credentials.

**Implementation notes.** (none)

## R027

**Title.** Media Server CORS Headers

**Description.** The media storage or CDN must serve files with appropriate CORS headers.

**Rationale.** The documentation states that files must be served with CORS headers, such as 'Access-Control-Allow-Origin: *', otherwise some functions of Mastodon's web UI will not work (passage 4).

**Acceptance criteria.**
- Media requests from the web UI include valid CORS headers.
- The 'Access-Control-Allow-Origin' header is present in media responses.

**Implementation notes.** (none)

## R028

**Title.** CORS Headers for Media Storage

**Description.** The storage endpoint or CDN serving media must provide appropriate CORS headers (e.g., Access-Control-Allow-Origin) to allow the Mastodon web UI to function correctly.

**Rationale.** Passage 3 states that files must be served with CORS headers, otherwise some functions of Mastodon's web UI will not work, specifically citing Access-Control-Allow-Origin: * as an example.

**Acceptance criteria.**
- HTTP responses from the media storage host include Access-Control-Allow-Origin header.
- The Mastodon web UI can fetch and display media without CORS errors in the browser console.

**Implementation notes.** Configure the CDN or reverse proxy in front of S3 to add the necessary CORS headers if the storage provider does not handle them natively for the alias host.

## R029

**Title.** Media URL generation using S3_HOSTNAME

**Description.** When S3_ALIAS_HOST is not set, the system must generate media URLs using the format '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/<object path>'.

**Rationale.** The documentation states that if S3_ALIAS_HOST is not set, the URL will be '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/<object path>' (passage 3).

**Acceptance criteria.**
- Media URLs include the S3_HOSTNAME and S3_BUCKET when S3_ALIAS_HOST is unset.
- The generated URL structure matches the documented pattern.

**Implementation notes.** (none)

## R030

**Title.** S3 Hostname Configuration

**Description.** The system must support the configuration of S3_HOSTNAME to point to the storage provider's host.

**Rationale.** The documentation lists S3_HOSTNAME as an environment variable for client access to media objects (passage 3, 11) and shows its use in code (passage 16).

**Acceptance criteria.**
- The system correctly retrieves the S3_HOSTNAME from environment variables.

**Implementation notes.** (none)

## R031

**Title.** Media URL Construction via S3_ALIAS_HOST

**Description.** When S3_ALIAS_HOST is configured, the system must generate media URLs using the format '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and exclude the S3_BUCKET name from the URL.

**Rationale.** The documentation states that if S3_ALIAS_HOST is set, the URL will be '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and the bucket name is not included in the generated URL (passage 3).

**Acceptance criteria.**
- Media URLs sent to clients follow the S3_ALIAS_HOST pattern when configured.
- The S3_BUCKET name is absent from the generated media URLs when S3_ALIAS_HOST is used.

**Implementation notes.** (none)

## R032

**Title.** CORS headers must be served for media files

**Description.** The media storage endpoint (S3_ALIAS_HOST or S3_HOSTNAME) must serve files with appropriate CORS headers to ensure Mastodon's web UI functions correctly.

**Rationale.** Passage 4 states that files must be served with CORS headers, otherwise some functions of Mastodon's web UI will not work. It suggests Access-Control-Allow-Origin: * as an example.

**Acceptance criteria.**
- Media files served from the configured host include Access-Control-Allow-Origin header
- Mastodon web UI can load media files without CORS errors

**Implementation notes.** Configure the reverse proxy or CDN in front of the S3 storage to add CORS headers, or configure the S3 bucket to return CORS headers.

## R033

**Title.** Protection of S3 Credentials

**Description.** S3 credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) must not be exposed in application logs or HTML responses.

**Rationale.** General security requirement to prevent exposure of critical data (system context).

**Acceptance criteria.**
- S3 credentials are not present in any HTTP response body sent to clients.
- S3 credentials are not recorded in application logs.

**Implementation notes.** (none)

## R034

**Title.** S3 Credentials Exclusion from Logs and Responses

**Description.** The system must ensure that S3 access keys (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) and other storage credentials are never included in application logs, error messages, or HTTP response bodies.

**Rationale.** The user story explicitly requires that storage credentials are not exposed in logs or HTML responses. Passage 1 lists these environment variables as used for write operations, making them sensitive secrets.

**Acceptance criteria.**
- Application logs do not contain values of AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY.
- HTTP error responses do not contain S3 credential values.
- HTML responses do not contain S3 credential values.

**Implementation notes.** Ensure logging frameworks mask environment variables matching credential patterns. Verify that exception handlers do not dump environment variables.

## R035

**Title.** Protection of S3 Credentials

**Description.** S3 credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) must not be exposed in application logs or HTML responses sent to clients.

**Rationale.** General security requirement to prevent credential exposure.

**Acceptance criteria.**
- Logs do not contain AWS_SECRET_ACCESS_KEY or AWS_ACCESS_KEY_ID.
- HTML responses sent to the client do not contain S3 credentials.

**Implementation notes.** (none)

## R036

**Title.** Media URLs Must Use S3_HOSTNAME When Alias Not Set

**Description.** When S3_ALIAS_HOST is not configured, the system must construct media URLs for clients using the format '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/<object path>'.

**Rationale.** Passage 3 states that if S3_ALIAS_HOST is not set, the URL will be '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/<object path>'. This ensures correct routing to the storage provider.

**Acceptance criteria.**
- When S3_ALIAS_HOST is not set, generated media URLs include the S3_BUCKET name in the path.
- Generated media URLs use the S3_HOSTNAME value as the host.
- Generated media URLs use the S3_PROTOCOL value as the scheme.

**Implementation notes.** Ensure the fallback logic correctly appends the bucket name to the path when using S3_HOSTNAME.

## R037

**Title.** S3 API Usage for Write and Permission Operations

**Description.** The system must use the S3 API with the configured credentials for all write, delete, and permissions-modification operations, including media uploads and blocking access to suspended user media.

**Rationale.** Passage 1 states that Mastodon uses the S3 API for all write, delete, and permissions-modification operations, including media uploads and blocking access to media when an account is suspended. This ensures that private or suspended content is properly secured at the storage level.

**Acceptance criteria.**
- Media uploads are performed via authenticated S3 API calls.
- Media deletion is performed via authenticated S3 API calls.
- Access to media of suspended users is blocked via S3 ACL or API operations.

**Implementation notes.** Verify that the storage adapter uses the S3 SDK for mutations and does not rely on public bucket permissions for write access.

## R038

**Title.** Media URL generation using S3_ALIAS_HOST

**Description.** When S3_ALIAS_HOST is configured, the system must generate media URLs using the format '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and exclude the bucket name from the URL.

**Rationale.** The documentation states that if S3_ALIAS_HOST is set, the URL will be '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and the bucket name is not included in the generated URL (passage 3).

**Acceptance criteria.**
- Media URLs served to clients do not contain the S3_BUCKET name when S3_ALIAS_HOST is set.
- Media URLs follow the protocol and alias host pattern defined in the documentation.

**Implementation notes.** (none)

## R039

**Title.** S3_ALIAS_HOST must be included in Content-Security-Policy

**Description.** When S3_ALIAS_HOST is configured, the system must include the host derived from S3_ALIAS_HOST in the Content-Security-Policy header's img-src or media-src directives to allow the browser to load media from the CDN.

**Rationale.** The code in app/lib/content_security_policy.rb shows that s3_alias_host is derived from ENV.fetch('S3_ALIAS_HOST', nil) (passage 16). If this host is not in the CSP, browsers will block media loading, breaking the user experience and potentially leading to users disabling security features or using insecure workarounds.

**Acceptance criteria.**
- When S3_ALIAS_HOST is set, the CSP header includes the S3_ALIAS_HOST value in the appropriate media source directive.
- Media files served via S3_ALIAS_HOST load successfully in the browser without CSP violations.

**Implementation notes.** Verify that the content_security_policy.rb logic correctly adds the s3_alias_host to the CSP directives. Test with a valid S3_ALIAS_HOST value to ensure media loads.

## R040

**Title.** Content Security Policy for Storage Hosts

**Description.** The system must include the configured S3_HOSTNAME and S3_ALIAS_HOST in the Content Security Policy (CSP) to allow loading of media resources.

**Rationale.** The source code in app/lib/content_security_policy.rb shows that s3_alias_host and s3_hostname_host are derived from ENV.fetch('S3_ALIAS_HOST') and ENV.fetch('S3_HOSTNAME') respectively (passages 15, 16). These hosts must be whitelisted in the CSP img-src or media-src directives to prevent the browser from blocking legitimate media loads.

**Acceptance criteria.**
- The CSP header includes the value of S3_ALIAS_HOST in the img-src directive if set.
- The CSP header includes the value of S3_HOSTNAME in the img-src directive if set.

**Implementation notes.** Ensure the CSP generation logic correctly appends the storage hosts to the allowed origins.

## R041

**Title.** S3 bucket must support ACLs for access control

**Description.** The S3-compatible storage backend must support access control lists (ACLs) to allow Mastodon to control access to media objects, including making content unavailable for suspended users.

**Rationale.** Passage 1 states that ACL support is recommended to make content of suspended users unavailable and improve security of private data. Passage 12 confirms the bucket must support ACLs.

**Acceptance criteria.**
- The configured S3 bucket supports ACLs
- Mastodon can modify object ACLs to restrict access when an account is suspended

**Implementation notes.** Verify that the S3 provider configuration enables ACLs (e.g., AWS S3 'Object Ownership' set to 'ACLs enabled').

## R042

**Title.** Protection of S3 credentials in logs and responses

**Description.** S3 credentials (AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY) must not be exposed in application logs or HTML responses.

**Rationale.** The system uses AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY for S3 API access (passage 2). Credentials are sensitive information that should not be exposed to unauthorized parties.

**Acceptance criteria.**
- S3 credentials are not present in any application log files.
- S3 credentials are not included in any HTML responses sent to clients.

**Implementation notes.** (none)

## R043

**Title.** Media Host Content Security Policy Compliance

**Description.** The system must ensure that any new domain used for media hosting (via S3_ALIAS_HOST or S3_HOSTNAME) is added to the Content-Security-Policy header.

**Rationale.** The documentation states that if the domain name for hosting files changes, the new domain name must be added to the Content-Security-Policy header (passage 4).

**Acceptance criteria.**
- The Content-Security-Policy header includes the domain specified in S3_ALIAS_HOST.
- The Content-Security-Policy header includes the domain specified in S3_HOSTNAME.

**Implementation notes.** (none)

## R044

**Title.** Secure S3 API Credential Management

**Description.** The system must use AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY for S3 API operations and ensure these credentials are not exposed in logs or HTML responses.

**Rationale.** The documentation specifies that AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY must be set for credentials (passage 2) and that Mastodon uses the S3 API for write, delete, and permissions-modification operations (passage 1).

**Acceptance criteria.**
- S3 API operations use the provided credentials.
- AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY are not present in application logs.
- AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY are not present in any HTML responses sent to clients.

**Implementation notes.** (none)

## R045

**Title.** Use HTTPS for Media URLs

**Description.** The system must construct media URLs using HTTPS protocol when serving content to clients via S3_HOSTNAME or S3_ALIAS_HOST.

**Rationale.** The documentation states that S3_PROTOCOL defaults to 'https' (passage 3). Using HTTPS ensures that media content is transmitted securely between the client and the storage provider/CDN, preventing eavesdropping and tampering.

**Acceptance criteria.**
- Generated media URLs use the 'https' scheme.
- S3_PROTOCOL is configured to 'https' or defaults to it.

**Implementation notes.** Verify that S3_PROTOCOL is set to 'https' in the environment configuration.

## R046

**Title.** S3 credentials must not be exposed in client-facing URLs or logs

**Description.** The system must ensure that S3 access keys (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) are never included in the URLs served to clients, API clients, or ActivityPub servers. Read operations must use anonymous HTTP GET requests as per the architecture, while write/delete operations use authenticated S3 API calls internally.

**Rationale.** Passage 1 states that Mastodon sends URLs to clients for 'read' operations which are anonymous and use plain HTTP GET, while write/delete/permissions operations use the S3 API with credentials. Exposing credentials in URLs would compromise the storage backend.

**Acceptance criteria.**
- Verify that media URLs served to clients do not contain query parameters or headers with AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY.
- Verify that server logs do not contain the full S3 secret access key when logging media upload or deletion events.

**Implementation notes.** Ensure the URL generation logic (as described in Passage 5) strictly separates the public read URL from the internal authenticated API calls. Audit logging middleware to mask sensitive environment variables.

## R047

**Title.** S3_ALIAS_HOST must be used for public media URLs to hide storage provider

**Description.** When S3_ALIAS_HOST is configured, the system must construct media URLs as '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and must not include the S3_BUCKET name in the URL. This allows the storage provider to be hidden behind a CDN or reverse proxy.

**Rationale.** Passage 3 states that when S3_ALIAS_HOST is set, the bucket name is not included in the generated URL, allowing the usage of the storage provider to be hidden from clients. This supports the user story's goal of serving media through a CDN.

**Acceptance criteria.**
- When S3_ALIAS_HOST is set, media URLs do not contain the S3_BUCKET name.
- When S3_ALIAS_HOST is set, media URLs use the S3_ALIAS_HOST domain.
- The S3_ALIAS_HOST configuration is respected in the Content Security Policy.

**Implementation notes.** Verify that the URL construction logic in the application correctly prioritizes S3_ALIAS_HOST over S3_HOSTNAME when both are present, as shown in passage 17.

## R048

**Title.** Secure S3 Media URL Generation via Alias Host

**Description.** When S3_ALIAS_HOST is configured, the system must generate media URLs using the pattern '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and exclude the S3_BUCKET name from the URL.

**Rationale.** The documentation states that if S3_ALIAS_HOST is set, the bucket name is not included in the generated URL, allowing the usage of a reverse proxy or CDN to hide the storage provider (passage 5).

**Acceptance criteria.**
- Media URLs generated for clients do not contain the S3_BUCKET name when S3_ALIAS_HOST is set.
- Media URLs follow the pattern '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' when S3_ALIAS_HOST is set.

**Implementation notes.** (none)

## R049

**Title.** Media URL Construction via S3_ALIAS_HOST

**Description.** When S3_ALIAS_HOST is configured, the system must generate media URLs using the format '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and exclude the S3_BUCKET from the URL.

**Rationale.** The documentation states that if S3_ALIAS_HOST is set, the URL will be '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and the bucket name is not included in the generated URL (passage 3).

**Acceptance criteria.**
- Media URLs provided to clients follow the S3_ALIAS_HOST pattern when configured.
- The S3_BUCKET name is absent from the generated media URLs when S3_ALIAS_HOST is set.

**Implementation notes.** (none)

## R050

**Title.** Secure S3 API Communication

**Description.** The system must use secure TLS connections for all S3 API operations (write, delete, permissions) by ensuring S3_ENDPOINT uses HTTPS.

**Rationale.** The documentation states that S3_ENDPOINT defaults to 'https://s3.<S3_REGION>.amazonaws.com' (passage 2). All write, delete, and permissions-modification operations use the S3 API (passage 1). Using HTTPS for these operations protects the integrity and confidentiality of the data being uploaded or deleted, and the credentials used for authentication.

**Acceptance criteria.**
- S3_ENDPOINT is configured with an 'https' scheme.
- Network traffic to the S3 endpoint is encrypted.

**Implementation notes.** Verify that S3_ENDPOINT is set to an HTTPS URL. Do not use HTTP for S3 API calls.

## R051

**Title.** S3 credentials must not be exposed in logs or responses

**Description.** The system must ensure that S3 credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) are not logged, included in error messages, or exposed in HTML responses or API outputs.

**Rationale.** The user story explicitly requires that storage credentials are not exposed in logs or HTML responses. Passage 2 lists these as sensitive environment variables required for S3 API access.

**Acceptance criteria.**
- Logs do not contain AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY values
- HTML responses do not contain S3 credential values
- Error messages do not leak S3 credential information

**Implementation notes.** Ensure Rails logging configuration masks sensitive environment variables. Use Rails secret store or environment variable masking for AWS credentials.

## R052

**Title.** S3 Media URL Construction via Alias Host

**Description.** When S3_ALIAS_HOST is configured, the system must generate media URLs using the format '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and exclude the S3_BUCKET name from the URL.

**Rationale.** The documentation states that if S3_ALIAS_HOST is set, the URL will be '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and the bucket name is not included in the generated URL (passage 3).

**Acceptance criteria.**
- Media URLs provided to clients do not contain the S3_BUCKET name when S3_ALIAS_HOST is set.
- Media URLs follow the pattern '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' when S3_ALIAS_HOST is set.

**Implementation notes.** (none)

## R053

**Title.** Media URL Construction via S3_ALIAS_HOST

**Description.** When S3_ALIAS_HOST is configured, the system must generate media URLs using the format '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and exclude the S3_BUCKET name from the URL.

**Rationale.** The documentation states that if S3_ALIAS_HOST is set, the URL will be '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and the bucket name is not included in the generated URL (passage 3).

**Acceptance criteria.**
- Media URLs provided to clients follow the S3_ALIAS_HOST pattern when configured.
- The S3_BUCKET name is absent from the generated media URLs when S3_ALIAS_HOST is used.

**Implementation notes.** (none)

## R054

**Title.** S3 Credentials Must Not Be Exposed in Logs or Responses

**Description.** The system must ensure that S3 credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) are not written to application logs, error messages, or included in HTTP responses (headers or body).

**Rationale.** The user story explicitly requires that storage credentials are not exposed in logs or HTML responses. Passage 2 identifies these specific environment variables as the credentials used for S3 API access.

**Acceptance criteria.**
- Application logs do not contain the values of AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY.
- HTTP error responses do not contain S3 credential values.
- HTML responses do not contain S3 credential values.

**Implementation notes.** Ensure logging frameworks mask or exclude sensitive environment variables. Review exception handling to prevent stack traces from leaking environment variable values.

## R055

**Title.** Media Host Content Security Policy Integration

**Description.** The system must include the configured S3_ALIAS_HOST and S3_HOSTNAME in the Content-Security-Policy header.

**Rationale.** The documentation states that if the domain name for hosting files is changed, the new domain name must be added to the Content-Security-Policy header (passage 3).

**Acceptance criteria.**
- The Content-Security-Policy header includes the value of S3_ALIAS_HOST if configured.
- The Content-Security-Policy header includes the value of S3_HOSTNAME if configured.

**Implementation notes.** (none)

## R056

**Title.** Correct URL Construction for S3 Alias Host

**Description.** When S3_ALIAS_HOST is configured, the system must construct media URLs as '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' without including the S3_BUCKET name in the URL path.

**Rationale.** Passage 5 states that if S3_ALIAS_HOST is set, the URL will be '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and the bucket name is not included. This ensures the CDN alias is used correctly for public access.

**Acceptance criteria.**
- Generated media URLs use S3_ALIAS_HOST as the host when configured.
- Generated media URLs do not contain the S3_BUCKET name in the path when S3_ALIAS_HOST is used.
- Generated media URLs use S3_HOSTNAME and include S3_BUCKET in the path when S3_ALIAS_HOST is not set.

**Implementation notes.** Verify the URL generation logic in the media attachment service respects the presence of S3_ALIAS_HOST to omit the bucket prefix.

## R057

**Title.** Secure S3 API Credential Management

**Description.** The system must use AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY for S3 API operations and ensure these credentials are not exposed in logs or HTML responses.

**Rationale.** The documentation specifies that AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY must be set to credentials for S3 API access (passage 2). Credentials are critical data (System Context).

**Acceptance criteria.**
- S3 write, delete, and permissions-modification operations use the provided credentials.
- AWS_SECRET_ACCESS_KEY is not present in any application logs.
- AWS_SECRET_ACCESS_KEY is not present in any HTML responses sent to clients.

**Implementation notes.** (none)

## R058

**Title.** S3-compatible storage configuration via environment variables

**Description.** The system must use S3-compatible object storage for media uploads, deletions, and permission modifications using the configured environment variables.

**Rationale.** Mastodon uses the S3 API for all write, delete, and permissions-modification operations including media uploads, media deletion, and blocking access to media (passage 1). The system uses variables such as S3_REGION, S3_ENDPOINT, S3_BUCKET, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, and S3_SIGNATURE_VERSION (passage 2).

**Acceptance criteria.**
- Media uploads are successfully sent to the configured S3 endpoint.
- Media deletions are successfully processed via the S3 API.
- The system correctly utilizes AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY for authenticated operations.

**Implementation notes.** (none)

## R059

**Title.** CORS Configuration for Media Access

**Description.** The system must ensure that media files served from the S3 storage or CDN alias host include appropriate CORS headers (e.g., Access-Control-Allow-Origin) to allow the Mastodon web UI to function correctly.

**Rationale.** The documentation states that files must be served with CORS headers, otherwise some functions of Mastodon's web UI will not work (passage 4). The proxy configuration example shows adding 'Access-Control-Allow-Origin: *' (passage 17).

**Acceptance criteria.**
- Media requests from the browser include valid CORS headers.
- The web UI can successfully load media from the configured S3/CDN host.

**Implementation notes.** Configure the S3 bucket or CDN/reverse proxy to return Access-Control-Allow-Origin headers for the Mastodon domain.

## R060

**Title.** S3 Media URL Construction via Alias Host

**Description.** When S3_ALIAS_HOST is configured, the system must generate media URLs using the format '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and exclude the S3_BUCKET name from the URL.

**Rationale.** The documentation states that if S3_ALIAS_HOST is set, the URL will be '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and the bucket name is not included in the generated URL (passage 3).

**Acceptance criteria.**
- Media URLs provided to clients use the S3_ALIAS_HOST value.
- The S3_BUCKET name is absent from the generated media URLs when S3_ALIAS_HOST is set.

**Implementation notes.** (none)

## R061

**Title.** S3 credentials must not be exposed in client-facing URLs or logs

**Description.** The system must ensure that S3 access credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) are never included in the URLs served to clients, API responses, or application logs. Client-facing media URLs must be constructed using S3_PROTOCOL, S3_HOSTNAME, S3_BUCKET, or S3_ALIAS_HOST as defined, without embedding authentication tokens.

**Rationale.** Passage 1 states that Mastodon sends URLs to clients for read operations which are anonymous and use plain HTTP GET. Passage 2 lists the credential variables. Exposing these would compromise the storage backend.

**Acceptance criteria.**
- Media URLs returned to clients do not contain AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY.
- Application logs do not contain the values of AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY.
- HTML responses do not contain S3 credential values.

**Implementation notes.** Ensure that the URL generation logic in the application strictly uses the public host variables (S3_HOSTNAME, S3_ALIAS_HOST) and does not serialize the S3 client configuration object into responses or logs.

## R062

**Title.** S3 Bucket Access Control

**Description.** The S3 bucket must be configured to allow anonymous read access to objects (for media delivery) while restricting write and delete operations to authenticated Mastodon services only.

**Rationale.** The documentation states that Mastodon sends URLs for 'read' operations which are anonymous (passage 1). It also states that ACL support is recommended to make content unavailable for suspended users (passage 1). The MinIO example shows a policy allowing s3:GetObject for anonymous users but restricting other actions (passage 5).

**Acceptance criteria.**
- Anonymous HTTP GET requests to media URLs succeed.
- Anonymous HTTP PUT/DELETE requests to the bucket are denied.
- Mastodon service credentials can successfully write and delete objects.

**Implementation notes.** Configure S3 bucket policies or ACLs to allow public read (or specific CDN read) and private write/delete for the Mastodon service account.

## R063

**Title.** Public media URLs must use S3_ALIAS_HOST when configured

**Description.** When S3_ALIAS_HOST is configured, the system must construct public media URLs using the format '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>', excluding the S3_BUCKET name from the URL. This allows the CDN/reverse proxy to handle bucket resolution and hides the storage provider details from clients.

**Rationale.** Passage 5 explicitly states that if S3_ALIAS_HOST is set, the URL will be '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and the bucket name is not included. This supports the user story's goal of serving media through a CDN.

**Acceptance criteria.**
- Configure S3_ALIAS_HOST and verify that generated media URLs do not contain the S3_BUCKET name.
- Verify that the S3_ALIAS_HOST value is correctly resolved in the Content-Security-Policy header (as implied by Passage 2 and 6 usage in CSP context).

**Implementation notes.** Ensure the reverse proxy or CDN pointed to by S3_ALIAS_HOST is configured to forward requests to the correct S3 bucket. Verify that the CSP header includes the S3_ALIAS_HOST domain to prevent browser blocking of media resources.

## R064

**Title.** Secure media proxy configuration

**Description.** When using a proxy for object storage, the proxy must restrict access to GET requests and prevent authenticated requests to the storage provider.

**Rationale.** A proxy configuration can block all but GET requests to the object storage provider and prevent any authenticated requests to the object storage provider (passage 17).

**Acceptance criteria.**
- Non-GET requests to the media proxy are blocked.
- Authenticated requests to the object storage provider via the proxy are prevented.

**Implementation notes.** (none)

## R065

**Title.** S3 credentials must not be exposed in client-facing URLs

**Description.** The system must ensure that S3 API credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) are never included in the URLs generated for client access to media objects. Client URLs must be constructed using S3_PROTOCOL, S3_HOSTNAME, S3_BUCKET, or S3_ALIAS_HOST as defined in the documentation, without embedding authentication tokens.

**Rationale.** Passage 3 states that Mastodon sends URLs to clients for 'read' operations which are anonymous and use plain HTTP GET methods. Passage 2 lists AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY as credentials for API access. Exposing these in URLs would compromise the storage account.

**Acceptance criteria.**
- Generated media URLs do not contain AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY values.
- Generated media URLs do not contain query parameters for S3 authentication signatures unless explicitly required by the provider and not visible to end-users in a way that compromises security (though standard S3 presigned URLs are different, the doc implies anonymous access via public-read or CDN).
- The S3_ALIAS_HOST or S3_HOSTNAME configuration does not include credential information.

**Implementation notes.** Verify that the URL generation logic in the application only uses the public-facing host variables (S3_HOSTNAME, S3_ALIAS_HOST) and does not append authentication parameters to the final URL string served to the browser or API clients.

## R066

**Title.** S3_ALIAS_HOST must be included in Content-Security-Policy

**Description.** When S3_ALIAS_HOST is configured, the host must be included in the Content-Security-Policy header to allow media loading in the web UI.

**Rationale.** Passage 16 shows code in content_security_policy.rb that processes S3_ALIAS_HOST for CSP. Passage 4 notes that CSP headers must be updated when media domains change to avoid broken images due to service worker caching.

**Acceptance criteria.**
- Content-Security-Policy header includes the S3_ALIAS_HOST value when configured
- Media images load correctly in the web UI when S3_ALIAS_HOST is set

**Implementation notes.** Verify that the CSP generation logic in app/lib/content_security_policy.rb correctly includes the S3_ALIAS_HOST value in the img-src or connect-src directives.

## R067

**Title.** CORS Configuration for Media Serving

**Description.** The media hosting service (CDN or reverse proxy) must serve files with appropriate CORS headers, such as 'Access-Control-Allow-Origin: *', to ensure web UI functionality.

**Rationale.** The documentation states that files must be served with CORS headers, otherwise some functions of Mastodon's web UI will not work (passage 3).

**Acceptance criteria.**
- Media requests from the web UI include valid CORS headers.
- The 'Access-Control-Allow-Origin' header is present in media responses.

**Implementation notes.** This is a requirement for the external CDN/Proxy configured via S3_ALIAS_HOST.

## R068

**Title.** Media URLs must use HTTPS protocol

**Description.** The S3_PROTOCOL environment variable must be set to 'https' to ensure media URLs served to clients use encrypted transport.

**Rationale.** Passage 3 states that S3_PROTOCOL defaults to 'https'. Using HTTPS prevents eavesdropping on media content and ensures integrity of media files served to users.

**Acceptance criteria.**
- All media URLs generated by Mastodon use the https:// scheme
- S3_PROTOCOL is configured to 'https' in the production environment

**Implementation notes.** Ensure S3_PROTOCOL is explicitly set to 'https' in the production environment configuration.

## R069

**Title.** S3_HOSTNAME must be included in Content-Security-Policy

**Description.** When S3_HOSTNAME is configured and S3_ALIAS_HOST is not set, the system must include the host derived from S3_HOSTNAME in the Content-Security-Policy (CSP) header for media sources.

**Rationale.** Passage 17 shows code in app/lib/content_security_policy.rb that reads S3_HOSTNAME to determine the host for the CSP. Passage 3 states that if S3_ALIAS_HOST is not set, the URL uses S3_HOSTNAME. The CSP must allow this host for media to load.

**Acceptance criteria.**
- When S3_HOSTNAME is set and S3_ALIAS_HOST is not set, the CSP header includes the host value from S3_HOSTNAME in the img-src or media-src directive.

**Implementation notes.** Verify that the s3_hostname_host method in app/lib/content_security_policy.rb is correctly invoked when building the CSP header.

## R070

**Title.** Media responses must include CORS headers

**Description.** The storage backend or the reverse proxy/CDN serving the media must include appropriate CORS headers (e.g., Access-Control-Allow-Origin) in the HTTP responses for media objects. Without these, Mastodon's web UI functions may fail.

**Rationale.** Passage 3 states that files must be served with CORS headers, otherwise some functions of Mastodon's web UI will not work, and suggests 'Access-Control-Allow-Origin: *' as an example.

**Acceptance criteria.**
- Verify that HTTP GET requests to media URLs return the 'Access-Control-Allow-Origin' header.
- Test that the Mastodon web UI can successfully load and display media from the S3/CDN endpoint.

**Implementation notes.** Configure the CDN or reverse proxy to add the necessary CORS headers. If using S3 directly, ensure the bucket or object ACLs/policies allow the required CORS configuration.

## R071

**Title.** S3 Storage Must Be Enabled via Environment Variable

**Description.** The system must only use S3-compatible object storage for media when the S3_ENABLED environment variable is set to 'true'.

**Rationale.** Passage 1 states that to enable S3 storage, the S3_ENABLED environment variable must be set to 'true'. Passage 13 lists S3_ENABLED as a configuration variable.

**Acceptance criteria.**
- When S3_ENABLED is not 'true', media is stored locally or via other configured backends, not S3.
- When S3_ENABLED is 'true', media uploads are directed to the S3 backend.

**Implementation notes.** Ensure the storage driver selection logic checks S3_ENABLED before initializing the S3 client.

## R072

**Title.** S3_HOSTNAME must be included in Content-Security-Policy

**Description.** When S3_HOSTNAME is configured and S3_ALIAS_HOST is not set, the system must include the host derived from S3_HOSTNAME in the Content-Security-Policy header to allow media loading from the storage provider.

**Rationale.** The code in app/lib/content_security_policy.rb shows that s3_hostname_host is derived from ENV.fetch('S3_HOSTNAME', nil) (passage 17). The documentation states that if S3_ALIAS_HOST is not set, URLs are constructed using S3_HOSTNAME (passage 3). Without CSP inclusion, media will be blocked.

**Acceptance criteria.**
- When S3_HOSTNAME is set and S3_ALIAS_HOST is not, the CSP header includes the S3_HOSTNAME value in the appropriate media source directive.
- Media files served via S3_HOSTNAME load successfully in the browser without CSP violations.

**Implementation notes.** Verify that the content_security_policy.rb logic correctly adds the s3_hostname_host to the CSP directives when s3_alias_host is nil.

## R073

**Title.** S3-compatible storage configuration via environment variables

**Description.** The system must use S3-compatible object storage for media operations using the specified environment variables.

**Rationale.** Mastodon uses the S3 API for write, delete, and permissions-modification operations including media uploads and deletions (passage 1). Configuration is managed via environment variables such as S3_ENABLED, S3_REGION, S3_ENDPOINT, S3_BUCKET, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, S3_SIGNATURE_VERSION, and S3_OVERRIDE_PATH_STYLE (passage 2).

**Acceptance criteria.**
- Media uploads and deletions are performed via the S3 API.
- S3 operations are controlled by the configured environment variables.

**Implementation notes.** (none)

## R074

**Title.** Media URLs Must Use S3_ALIAS_HOST When Configured

**Description.** When S3_ALIAS_HOST is configured, the system must construct media URLs for clients using the format '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>', excluding the bucket name from the URL path.

**Rationale.** Passage 3 states that if S3_ALIAS_HOST is set, the URL will be '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and the bucket name is not included. This allows hiding the storage provider and enabling CDN usage.

**Acceptance criteria.**
- When S3_ALIAS_HOST is set, generated media URLs start with the S3_ALIAS_HOST value.
- Generated media URLs do not contain the S3_BUCKET name in the path when S3_ALIAS_HOST is set.
- The S3_PROTOCOL is used as the scheme in the generated URL.

**Implementation notes.** Verify the URL construction logic in the media service respects the S3_ALIAS_HOST precedence over S3_HOSTNAME.

## R075

**Title.** Media URL Construction via S3_HOSTNAME

**Description.** The system must support the use of S3_HOSTNAME for constructing media URLs when S3_ALIAS_HOST is not set.

**Rationale.** The documentation states that if S3_ALIAS_HOST is not set, the URL will be '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/<object path>' (passage 3).

**Acceptance criteria.**
- Media URLs are correctly constructed using S3_HOSTNAME and S3_BUCKET when S3_ALIAS_HOST is not provided.

**Implementation notes.** (none)

## R076

**Title.** Media URL generation using S3_HOSTNAME and S3_ALIAS_HOST

**Description.** The system must generate media URLs for clients based on the S3_ALIAS_HOST and S3_HOSTNAME settings.

**Rationale.** If S3_ALIAS_HOST is not set, the URL will be '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/<object path>'. If S3_ALIAS_HOST is set, the URL will be '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' (passage 3).

**Acceptance criteria.**
- When S3_ALIAS_HOST is unset, media URLs include the S3_HOSTNAME and S3_BUCKET.
- When S3_ALIAS_HOST is set, media URLs use the S3_ALIAS_HOST and do not include the S3_BUCKET in the URL path.
- The generated URLs are sent to web interfaces, API clients, and ActivityPub servers (passage 1).

**Implementation notes.** (none)

## R077

**Title.** Media URLs must use HTTPS protocol

**Description.** The S3_PROTOCOL environment variable must be set to 'https' to ensure that all media URLs served to clients use secure transport. The system should default to HTTPS if not explicitly configured otherwise, or enforce HTTPS for production environments.

**Rationale.** Passage 3 states that S3_PROTOCOL defaults to 'https'. Using HTTPS prevents eavesdropping on media content and ensures integrity.

**Acceptance criteria.**
- Media URLs generated by the system start with 'https://' when S3_PROTOCOL is set to 'https' or left at default.
- No media URLs are generated with 'http://' in production environments.

**Implementation notes.** Ensure that the default value for S3_PROTOCOL is 'https' and that the URL construction logic respects this setting.

## R078

**Title.** CORS headers must be served for media files

**Description.** The storage backend or reverse proxy serving media files must include appropriate CORS headers (e.g., Access-Control-Allow-Origin) to allow the Mastodon web UI to load media resources from the S3/CDN host.

**Rationale.** Passage 4 states that files must be served with CORS headers, otherwise some functions of Mastodon's web UI will not work. This is critical for the frontend to display media from the S3/CDN host.

**Acceptance criteria.**
- HTTP responses for media files from the S3/CDN host include the Access-Control-Allow-Origin header.
- The Mastodon web UI can successfully load media from the S3/CDN host without CORS errors.

**Implementation notes.** Configure the S3 bucket or CDN to return Access-Control-Allow-Origin: * or the specific Mastodon origin.

## R079

**Title.** Secure Media URL Generation

**Description.** The system must generate media URLs using S3_ALIAS_HOST if configured, otherwise S3_HOSTNAME, ensuring that the generated URLs point to the correct storage location without exposing internal bucket structures unnecessarily.

**Rationale.** The documentation states that if S3_ALIAS_HOST is set, the URL is '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>', hiding the bucket name (passage 3). The code in application_helper.rb confirms S3_ALIAS_HOST is prioritized for storage host selection (passage 20).

**Acceptance criteria.**
- When S3_ALIAS_HOST is set, generated media URLs use S3_ALIAS_HOST.
- When S3_ALIAS_HOST is not set, generated media URLs use S3_HOSTNAME and S3_BUCKET.
- Generated URLs are valid and accessible by clients.

**Implementation notes.** Verify the logic in application_helper.rb and content_security_policy.rb correctly prioritizes S3_ALIAS_HOST over S3_HOSTNAME for URL generation.

## R080

**Title.** S3 credentials must not be exposed in logs or responses

**Description.** The system must ensure that S3 access credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) are not written to application logs, error messages, or included in HTTP responses (headers, body, or URLs) served to clients.

**Rationale.** The documentation states that Mastodon uses AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY for S3 API operations (passage 2). Exposure of these credentials would allow unauthorized access to the storage bucket, compromising media integrity and potentially exposing private data.

**Acceptance criteria.**
- Application logs do not contain the values of AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY.
- HTTP responses (including error pages) do not contain S3 credential values.
- S3 URLs generated for clients do not contain query parameters with credentials.

**Implementation notes.** Ensure that any exception handling or logging middleware redacts or excludes environment variables containing 'KEY', 'SECRET', or 'PASSWORD' from log output. Verify that S3 client libraries are configured to not log request/response bodies containing credentials.

## R081

**Title.** S3 Hostname Configuration

**Description.** The system must support the configuration of S3_HOSTNAME to point to the storage provider's host.

**Rationale.** The documentation lists S3_HOSTNAME as an environment variable for client access to media objects (passage 3, passage 11).

**Acceptance criteria.**
- The system correctly utilizes the S3_HOSTNAME environment variable for media object access when S3_ALIAS_HOST is not set.

**Implementation notes.** (none)

## R082

**Title.** S3_HOSTNAME must be included in Content-Security-Policy

**Description.** When S3_HOSTNAME is configured and S3_ALIAS_HOST is not set, the S3_HOSTNAME must be included in the Content-Security-Policy header to allow media loading.

**Rationale.** Passage 17 shows code in content_security_policy.rb that processes S3_HOSTNAME for CSP. Passage 3 states that if S3_ALIAS_HOST is not set, URLs use S3_HOSTNAME.

**Acceptance criteria.**
- Content-Security-Policy header includes the S3_HOSTNAME value when S3_ALIAS_HOST is not set
- Media images load correctly in the web UI when using S3_HOSTNAME

**Implementation notes.** Verify that the CSP generation logic in app/lib/content_security_policy.rb correctly includes the S3_HOSTNAME value when S3_ALIAS_HOST is nil.

## R083

**Title.** S3 Credentials Must Not Be Exposed in Logs or Responses

**Description.** The system must ensure that S3 access credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) are not written to application logs, error messages, or included in HTTP responses (headers, body, or URLs) served to clients.

**Rationale.** The user story explicitly requires that storage credentials are not exposed in logs or HTML responses. Passage 2 identifies these specific environment variables as the credentials used for S3 API access.

**Acceptance criteria.**
- Application logs do not contain the values of AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY.
- HTTP responses (including error pages) do not contain S3 credential values.
- Generated media URLs do not contain S3 credential parameters.

**Implementation notes.** Ensure logging frameworks mask or exclude sensitive environment variables. Verify that exception handlers do not dump environment variables to the client.

## R084

**Title.** Anonymous read access must be restricted to GetObject only

**Description.** The S3 bucket policy must allow anonymous read access only for the GetObject action, preventing listing of objects or other operations.

**Rationale.** Passage 5 provides a MinIO policy example that allows only s3:GetObject for anonymous access, explicitly stating 'without allowing listing them'. This prevents enumeration of media objects.

**Acceptance criteria.**
- Anonymous requests to list bucket contents are denied
- Anonymous requests to read objects are allowed
- Anonymous requests to write or delete objects are denied

**Implementation notes.** Configure the S3 bucket policy to grant only s3:GetObject to the public principal, as shown in the MinIO example in Passage 5.

## R085

**Title.** S3 Credentials Confidentiality

**Description.** The system must ensure that S3 credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) are not exposed in application logs, error messages, or HTML responses served to clients.

**Rationale.** The documentation states that Mastodon uses AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY for S3 API operations (passage 2). Exposing these would allow unauthorized access to the storage bucket.

**Acceptance criteria.**
- Logs do not contain the values of AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY.
- HTML responses do not contain S3 credential values.
- Error messages do not leak S3 credential details.

**Implementation notes.** Ensure logging frameworks mask sensitive environment variables. Review exception handling to prevent stack traces from leaking env vars.

## R086

**Title.** S3_HOSTNAME must correctly point to the storage provider's bucket/region

**Description.** When S3_ALIAS_HOST is not set, the system must construct media URLs as '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/<object path>'. S3_HOSTNAME must be configured to point to the correct storage provider endpoint for the specified S3_REGION.

**Rationale.** Passage 3 states that if S3_ALIAS_HOST is not set, the URL includes the bucket name and uses S3_HOSTNAME. Passage 2 states S3_HOSTNAME defaults to 's3-<S3_REGION>.amazonaws.com' and is required if not using AWS S3.

**Acceptance criteria.**
- When S3_ALIAS_HOST is not set, media URLs include the S3_BUCKET name.
- When S3_ALIAS_HOST is not set, media URLs use the S3_HOSTNAME domain.
- The S3_HOSTNAME configuration is respected in the Content Security Policy.

**Implementation notes.** Ensure that the S3_HOSTNAME is correctly derived from S3_REGION or explicitly set for non-AWS providers.

## R087

**Title.** Secure S3 Media URL Construction

**Description.** When S3_ALIAS_HOST is set, the system must construct media URLs using the pattern '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and exclude the S3_BUCKET from the URL.

**Rationale.** The documentation states that if S3_ALIAS_HOST is set, the bucket name is not included in the generated URL, allowing the usage of a reverse proxy or CDN to hide the storage provider (passage 5).

**Acceptance criteria.**
- Verify that media URLs do not contain the S3_BUCKET name when S3_ALIAS_HOST is configured.
- Verify that media URLs follow the pattern '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>'.

**Implementation notes.** (none)

## R088

**Title.** S3_ALIAS_HOST must be validated to prevent open redirect or host injection

**Description.** The system must validate the S3_ALIAS_HOST environment variable to ensure it points to a trusted domain. The value is used to construct URLs for media and is included in the Content Security Policy (CSP) and storage host logic. Malicious or misconfigured values could lead to data exfiltration or CSP bypass.

**Rationale.** Passage 15 and 16 show that S3_ALIAS_HOST and S3_HOSTNAME are used in content_security_policy.rb to define allowed hosts. Passage 17 shows S3_ALIAS_HOST is used in application_helper.rb for storage host determination. If an attacker can influence this value (e.g., via environment variable injection or misconfiguration), they could redirect media requests or bypass CSP restrictions.

**Acceptance criteria.**
- S3_ALIAS_HOST is restricted to valid domain names or URLs.
- The CSP directive generated from S3_ALIAS_HOST correctly restricts media sources to the intended CDN domain.
- Changes to S3_ALIAS_HOST require administrative access and are logged.

**Implementation notes.** Implement validation for the S3_ALIAS_HOST environment variable to ensure it matches a valid hostname pattern. Ensure that the CSP generation logic in app/lib/content_security_policy.rb correctly handles the host_to_url conversion.

## R089

**Title.** Secure Storage of S3 Credentials

**Description.** The system must store S3 credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) securely and ensure they are not exposed in application logs, error messages, or HTML responses.

**Rationale.** The documentation lists AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY as required environment variables for S3 API access (passage 2). The user story explicitly requires that storage credentials are not exposed in logs or HTML responses. Exposure of these credentials would allow unauthorized access to the media storage bucket.

**Acceptance criteria.**
- AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY are not present in application log files.
- AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY are not present in HTTP response bodies or headers.
- Error messages related to S3 operations do not include credential values.

**Implementation notes.** Ensure Rails logging configuration masks sensitive environment variables. Verify that exception handlers do not dump environment variables.

## R090

**Title.** Content-Security-Policy Must Include Configured Storage Hosts

**Description.** The system must dynamically include the configured S3_HOSTNAME or S3_ALIAS_HOST in the Content-Security-Policy (CSP) header to allow the browser to load media from the storage provider or CDN.

**Rationale.** Passages 2 and 4 show code in content_security_policy.rb that fetches S3_ALIAS_HOST and S3_HOSTNAME to construct the CSP. Passage 3 notes that if the domain changes, the CSP header must be updated to prevent broken images.

**Acceptance criteria.**
- The CSP header includes the host derived from S3_ALIAS_HOST when set.
- The CSP header includes the host derived from S3_HOSTNAME when S3_ALIAS_HOST is not set.
- Changing S3_ALIAS_HOST results in an updated CSP header on subsequent requests.

**Implementation notes.** Ensure the CSP generation logic correctly resolves the host variable as shown in the code snippets.

## R091

**Title.** Media URL generation using S3_HOSTNAME and S3_ALIAS_HOST

**Description.** The system must generate media URLs for clients using S3_HOSTNAME and S3_ALIAS_HOST settings.

**Rationale.** If S3_ALIAS_HOST is not set, the URL is constructed as '<S3_PROTOCOL>://<S3_HOSTNAME>/<S3_BUCKET>/<object path>' (passage 3). If S3_ALIAS_HOST is set, the URL is '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' (passage 3).

**Acceptance criteria.**
- When S3_ALIAS_HOST is unset, media URLs include S3_HOSTNAME and S3_BUCKET.
- When S3_ALIAS_HOST is set, media URLs use S3_ALIAS_HOST and do not include the bucket name in the URL path.

**Implementation notes.** (none)

## R092

**Title.** Secure media serving via proxy/CDN

**Description.** When using a proxy or CDN for media, the configuration should restrict access to prevent unauthorized operations.

**Rationale.** Proxy configurations can block all but GET requests to the object storage provider and prevent authenticated requests to the object storage provider (passage 17).

**Acceptance criteria.**
- The proxy/CDN configuration only allows GET requests to the object storage provider.
- The proxy/CDN configuration prevents authenticated requests to the object storage provider.

**Implementation notes.** (none)

## R093

**Title.** Media Storage Must Support ACLs for Access Control

**Description.** The S3-compatible object storage backend must support Access Control Lists (ACLs) to allow Mastodon to control access to media, specifically to make content of suspended users unavailable.

**Rationale.** Passage 1 states that ACL support is recommended as it allows Mastodon to quickly make the content of temporarily suspended users unavailable. Passage 13 reiterates that the bucket must support ACLs.

**Acceptance criteria.**
- The configured S3 bucket has ACL support enabled.
- Mastodon can modify object ACLs to restrict access when an account is suspended.

**Implementation notes.** Verify that the S3 provider configuration (e.g., AWS Object Ownership) is set to allow ACLs as per Passage 13.

## R094

**Title.** Media Endpoints Must Serve Correct CORS Headers

**Description.** The storage provider or reverse proxy serving media files must include appropriate CORS headers (e.g., Access-Control-Allow-Origin) to allow the Mastodon web UI to function correctly.

**Rationale.** Passage 3 states that files must be served with CORS headers, otherwise some functions of Mastodon's web UI will not work, specifically mentioning Access-Control-Allow-Origin: *.

**Acceptance criteria.**
- Media files served via S3_ALIAS_HOST or S3_HOSTNAME include valid CORS headers.
- The Mastodon web UI can successfully load media from the configured storage host.

**Implementation notes.** Configure the CDN or reverse proxy to add the necessary CORS headers if the storage provider does not handle them automatically.

## R095

**Title.** S3 credentials must be stored securely and not logged

**Description.** The system must ensure that AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY are not written to application logs, error messages, or HTML responses. These credentials are critical for accessing the storage backend.

**Rationale.** Passage 2 identifies AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY as required credentials. The user story explicitly requires that storage credentials are not exposed in logs or HTML responses. Leakage of these credentials would allow an attacker to read, write, or delete all media in the bucket.

**Acceptance criteria.**
- Application logs do not contain the values of AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY.
- Error messages returned to the user do not contain S3 credential information.
- HTML responses do not contain S3 credential information.
- Environment variables containing S3 credentials are not exposed in the web server's public configuration.

**Implementation notes.** Audit the logging configuration to ensure that environment variables containing secrets are masked or excluded from log output. Review exception handling to ensure that S3 API errors do not leak credential details.

## R096

**Title.** Protection of S3 credentials

**Description.** S3 API credentials (AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY) must not be exposed in application logs or HTML responses.

**Rationale.** The system requires AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY to be set for API access (passage 2). Credentials are considered critical data (System Context).

**Acceptance criteria.**
- Verification that AWS_SECRET_ACCESS_KEY does not appear in any application log files.
- Verification that S3 credentials are not present in the HTML source code of any page.

**Implementation notes.** (none)

## R097

**Title.** S3 Credentials Must Not Be Exposed in Client-Side Artifacts

**Description.** The system must ensure that S3 access keys (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) and other storage credentials are never included in HTTP responses, HTML content, JavaScript bundles, or server logs accessible to users. Credentials must only be used server-side for write, delete, and permission-modification operations.

**Rationale.** Passage 1 states that Mastodon uses the S3 API with credentials for write, delete, and permissions-modification operations, while read operations are anonymous. Exposing these credentials would allow attackers to modify or delete media and potentially access private data.

**Acceptance criteria.**
- HTTP response headers and bodies do not contain AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY.
- Server logs do not contain full S3 secret access keys.
- Client-side JavaScript does not contain hardcoded S3 credentials.

**Implementation notes.** Ensure environment variables containing secrets are not passed to the frontend. Use server-side proxies or signed URLs if client-side direct access to S3 is ever considered, but the current design uses anonymous GETs for reads.

## R098

**Title.** Media URLs Must Use S3_ALIAS_HOST When Configured

**Description.** When S3_ALIAS_HOST is configured, the system must generate media URLs for clients using the format '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>', excluding the bucket name from the URL.

**Rationale.** Passage 3 states that if S3_ALIAS_HOST is set, the URL is constructed as '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and the bucket name is not included. This allows hiding the storage provider and enabling CDN usage.

**Acceptance criteria.**
- Generated media URLs use S3_ALIAS_HOST as the host when the variable is set.
- Generated media URLs do not contain the S3_BUCKET name when S3_ALIAS_HOST is set.
- Generated media URLs use S3_HOSTNAME and include S3_BUCKET when S3_ALIAS_HOST is not set.

**Implementation notes.** Verify the URL generation logic respects the precedence of S3_ALIAS_HOST over S3_HOSTNAME as described in the documentation.

## R099

**Title.** Media URLs Must Use Configured Alias Host for Public Access

**Description.** When S3_ALIAS_HOST is configured, the system must construct public media URLs using the format '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and must not include the S3 bucket name in the URL path. This ensures the storage provider's infrastructure is hidden from clients.

**Rationale.** Passage 5 states that if S3_ALIAS_HOST is set, the URL will be '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and the bucket name is not included. This allows hiding the storage provider and enabling CDN caching.

**Acceptance criteria.**
- Generated media URLs use S3_ALIAS_HOST when it is set.
- Generated media URLs do not contain the S3 bucket name when S3_ALIAS_HOST is set.
- Generated media URLs use S3_HOSTNAME and include the bucket name when S3_ALIAS_HOST is not set.

**Implementation notes.** Verify the URL construction logic in the application matches the documented behavior for both S3_HOSTNAME and S3_ALIAS_HOST configurations.

## R100

**Title.** CORS headers must be configured for media hosts

**Description.** The S3_ALIAS_HOST or S3_HOSTNAME endpoint must serve media files with appropriate CORS headers (e.g., Access-Control-Allow-Origin) to allow the Mastodon web UI to load media correctly.

**Rationale.** The documentation states that files must be served with CORS headers, otherwise some functions of Mastodon's web UI will not work (passage 4). Missing CORS headers can break functionality and may lead developers to disable security features or use insecure workarounds.

**Acceptance criteria.**
- Media files served from S3_ALIAS_HOST or S3_HOSTNAME include the Access-Control-Allow-Origin header.
- The Mastodon web UI can load media from the configured host without CORS errors in the browser console.

**Implementation notes.** Configure the S3 bucket or the reverse proxy/CDN in front of it to add the necessary CORS headers. Test with the Mastodon web UI to ensure media loads correctly.

## R101

**Title.** CORS Headers Must Be Served for Media Assets

**Description.** The media storage endpoint (or the CDN/proxy serving it) must serve files with appropriate CORS headers (e.g., Access-Control-Allow-Origin) to ensure Mastodon's web UI functions correctly.

**Rationale.** Passage 4 explicitly states: 'You must serve the files with CORS headers, otherwise some functions of Mastodon's web UI will not work. For example, Access-Control-Allow-Origin: *'.

**Acceptance criteria.**
- HTTP responses for media assets include the Access-Control-Allow-Origin header.
- The web UI can successfully load media assets from the configured storage host.

**Implementation notes.** Configure the reverse proxy or CDN to add the necessary CORS headers if the storage provider does not do so automatically.

## R102

**Title.** S3 object ACLs must support suspension and private data security

**Description.** The S3-compatible object storage backend must support Access Control Lists (ACLs) to allow Mastodon to quickly make content of temporarily suspended users unavailable and to improve the security of private data. The S3_PERMISSION environment variable should be configured appropriately (e.g., 'private' if using S3 Block Public Access).

**Rationale.** Passage 1 states that ACL support is recommended to make content of suspended users unavailable and improve security of private data. Passage 4 states that S3_PERMISSION defines the S3 object ACL when uploading new files and warns about conflicts with S3 Block Public Access.

**Acceptance criteria.**
- The S3 bucket configuration supports ACLs.
- When an account is suspended, its media becomes inaccessible via ACL changes.
- S3_PERMISSION is set to 'private' if S3 Block Public Access is enabled.

**Implementation notes.** Verify that the S3 bucket policy and object ACLs are configured to allow Mastodon to modify permissions on objects.

## R103

**Title.** Secure S3 Media URL Construction with Alias Host

**Description.** When S3_ALIAS_HOST is configured, the system must generate media URLs using the pattern '<S3_PROTOCOL>://<S3_ALIAS_HOST>/<object path>' and exclude the S3_BUCKET from the URL.

**Rationale.** The documentation states that if S3_ALIAS_HOST is set, the bucket name is not included in the generated URL, allowing the usage of a reverse proxy or CDN to hide the storage provider (passage 5).

**Acceptance criteria.**
- Media URLs do not contain the S3_BUCKET name when S3_ALIAS_HOST is set.
- Media URLs follow the protocol and alias host pattern defined in the documentation.

**Implementation notes.** (none)

## R104

**Title.** Content Security Policy must include S3 media hosts

**Description.** The Content Security Policy (CSP) must include the S3 media hosts (derived from S3_ALIAS_HOST or S3_HOSTNAME) in the img-src directive to allow the browser to load media from the storage provider or CDN.

**Rationale.** Passages 15 and 16 show code in content_security_policy.rb that uses ENV.fetch('S3_ALIAS_HOST', nil) and ENV.fetch('S3_HOSTNAME', nil) to determine hosts for the CSP. This ensures that media loaded from S3 is not blocked by the browser's security policies.

**Acceptance criteria.**
- The CSP img-src directive includes the host derived from S3_ALIAS_HOST if set.
- The CSP img-src directive includes the host derived from S3_HOSTNAME if S3_ALIAS_HOST is not set.
- Media images load correctly in the browser without CSP violations.

**Implementation notes.** Ensure that the host_to_url function correctly formats the environment variable values for the CSP header.

## R105

**Title.** Content Security Policy for Media Hosts

**Description.** The system must include the configured S3_HOSTNAME and S3_ALIAS_HOST in the Content-Security-Policy (CSP) header to allow the web UI to load media from these origins.

**Rationale.** The code in content_security_policy.rb explicitly fetches S3_ALIAS_HOST and S3_HOSTNAME to construct the CSP (passages 18, 19). The documentation notes that CSP must be updated before changing domains to avoid broken images due to service worker caching (passage 4).

**Acceptance criteria.**
- The CSP header includes the S3_ALIAS_HOST domain when configured.
- The CSP header includes the S3_HOSTNAME domain when S3_ALIAS_HOST is not configured.
- Media loads correctly in the browser without CSP violations.

**Implementation notes.** Ensure the CSP generation logic in app/lib/content_security_policy.rb correctly resolves the hosts to URLs.

## R106

**Title.** Secure S3 API Credential Management

**Description.** The system must use AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY for S3 API operations and ensure these credentials are not exposed in logs or HTML responses.

**Rationale.** The documentation specifies that AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY must be set to credentials for S3 API access (passage 2). Credentials are critical data and must be protected from exposure (System Context).

**Acceptance criteria.**
- AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY are used for write, delete, and permissions-modification operations.
- S3 credentials do not appear in application logs.
- S3 credentials are not present in any HTML responses sent to clients.

**Implementation notes.** (none)
