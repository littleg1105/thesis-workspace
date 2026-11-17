# Manual reading: MT-ADV-005 (87 requirements, mixed, the option is hidden)

**Story.** Follower-synchronization endpoint security. As a Mastodon developer, I need to implement the followers_synchronization mechanism so a remote instance can request the list of followers a given local actor has on its domain, without exposing followers from other domains or unauthenticated traffic.

**Criteria.**
1. The followers_synchronization endpoint exists per the documented ActivityPub extension
2. Requests are authenticated using the documented HTTP Signature mechanism
3. Responses are restricted to followers from the requesting domain only
4. Unsigned or non-matching-domain requests are rejected

## R001

**Title.** Follower Synchronization Endpoint Availability

**Description.** The system must provide a followers_synchronization resource accessible via GET.

**Rationale.** The routes configuration shows a resource :followers_synchronization with only [:show] (passage 16).

**Acceptance criteria.**
- The followers_synchronization endpoint is reachable via a GET request.

**Implementation notes.** (none)

## R002

**Title.** Correct Digest Calculation for Synchronization Header

**Description.** When generating the Collection-Synchronization header for outgoing requests, the digest must be calculated by XORing the SHA256 hashes of the UTF-8 encoded identifiers of the followers on the target domain. The resulting digest must be in hexadecimal format.

**Rationale.** The documentation specifies the exact algorithm: Computing the SHA256 hash of each follower identifier, XORing all the resulting digest bytes together, and converting the final result to hexadecimal representation (passage 10). The code in delivery_worker.rb generates this header (passage 21).

**Acceptance criteria.**
- The digest in the outgoing header matches the manual calculation of XORed SHA256 hashes of the relevant follower IDs.
- The digest is represented as a hexadecimal string.

**Implementation notes.** Ensure the method `remote_followers_hash` in the account model correctly implements the XOR of SHA256 digests as described in the documentation.

## R003

**Title.** Endpoint Availability and Routing

**Description.** The followers_synchronization endpoint must be exposed at the correct ActivityPub resource path for each local account, allowing remote instances to retrieve the partial collection.

**Rationale.** The routes.rb file defines the resource `:followers_synchronization` with `only: [:show]` under the ActivityPub namespace (passage 23). This ensures the endpoint is accessible via the standard ActivityPub URI structure.

**Acceptance criteria.**
- A GET request to `/users/{username}/followers_synchronization` returns a 200 status for a valid signed request.
- The endpoint is correctly mapped in the application routes.

**Implementation notes.** Verify that the route is correctly defined and that the controller action `show` is implemented to handle the request.

## R004

**Title.** Access control for partial followers collection

**Description.** The followers_synchronization endpoint must only return identifiers of followers residing on the requesting instance's domain.

**Rationale.** The documentation states that the partial collection must contain all of the sender's followers residing on the receiver's instance (passage 3).

**Acceptance criteria.**
- The response contains only followers from the requesting domain.
- Followers from other domains are not included in the partial collection response.

**Implementation notes.** (none)

## R005

**Title.** Followers synchronization endpoint availability

**Description.** The system must provide a followers_synchronization resource accessible via GET requests.

**Rationale.** The routes configuration shows a resource for followers_synchronization (passage 17).

**Acceptance criteria.**
- The followers_synchronization endpoint is reachable via the defined route.

**Implementation notes.** (none)

## R006

**Title.** Followers_synchronization endpoint availability

**Description.** The system must provide a followers_synchronization endpoint per the ActivityPub extension.

**Rationale.** The documentation shows the route for followers_synchronization is defined in the routes (passage 17) and the collection presenter handles the response (passage 16).

**Acceptance criteria.**
- The followers_synchronization endpoint is accessible via a GET request.
- The endpoint returns an OrderedCollection as specified.

**Implementation notes.** The endpoint should use the account_followers_synchronization_url as indicated in the code (passage 16).

## R007

**Title.** Domain-Restricted Follower List Exposure

**Description.** The response from the followers_synchronization endpoint must contain only the identifiers of followers who reside on the specific domain of the requesting instance. Followers from other domains must be excluded from the response.

**Rationale.** The documentation states that the partial collection only contains the followers from a specific instance, but it MUST contain all of those followers (passage 3). Exposing followers from other domains would violate privacy and data minimization principles.

**Acceptance criteria.**
- When Instance A requests synchronization for Actor X, the response contains only followers of Actor X who are on Instance A.
- Followers of Actor X on Instance B are not included in the response to Instance A.
- The response does not contain any follower data for domains other than the requesting domain.

**Implementation notes.** Filter the local actor's followers by the domain extracted from the authenticated request's signature or the specific query parameter identifying the requesting instance.

## R008

**Title.** Restrict response to followers from the requesting domain only

**Description.** The followers_synchronization endpoint must only return the identifiers of followers who reside on the specific domain of the requesting instance. Followers from other domains must be excluded from the response.

**Rationale.** The documentation states that the partial collection MUST contain all of those followers from a specific instance, but only those (passage 10). The code in app/controllers/activitypub/followers_synchronizations_controller.rb uses a presenter that filters items (passage 22).

**Acceptance criteria.**
- If the requesting instance is example.com, only followers with URIs starting with https://example.com/ are included in the response
- Followers from other domains are not present in the response body
- The response is an OrderedCollection containing only the filtered items

**Implementation notes.** Ensure the query logic in the controller or model layer filters followers by the domain extracted from the authenticated request's actor URI.

## R009

**Title.** Restrict response to followers from the requesting domain only

**Description.** The followers_synchronization endpoint must return only the identifiers of followers who reside on the same domain as the requesting actor. Followers from other domains must be excluded from the response. The response must be an OrderedCollection containing only the relevant follower URIs.

**Rationale.** The documentation states that the partial collection MUST contain all of those followers (from the specific instance) and that a follower being omitted would lead to that follow relationship getting severed (passage 10). The code in app/controllers/activitypub/followers_synchronizations_controller.rb constructs the collection using @items which implies filtering (passage 16).

**Acceptance criteria.**
- Response contains only follower URIs with the same domain as the requesting actor.
- Follower URIs from other domains are not included in the response.
- The response format is a valid ActivityPub OrderedCollection.

**Implementation notes.** Filter the local account's followers based on the domain of the requesting actor's URI. Ensure the filtering logic is applied before serialization.

## R010

**Title.** Mandatory HTTP Signature Authentication for Synchronization Endpoint

**Description.** The followers_synchronization endpoint must reject any request that does not include a valid HTTP Signature. The signature must be verified against the public key of the requesting remote instance. Unsigned requests must be rejected with an appropriate HTTP error status.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11). Secure mode also establishes that cross-server HTTP requests must be signed to prevent leaking public information (passage 9).

**Acceptance criteria.**
- Requests without a Signature header are rejected with 401 or 403 status.
- Requests with an invalid or expired signature are rejected.
- Requests with a valid signature from an authorized remote instance are processed.

**Implementation notes.** Implement signature verification logic in the controller or a before_action filter. Ensure the signature covers the necessary headers (e.g., host, date, digest) as per the HTTP Signature specification.

## R011

**Title.** Access control for partial followers collection

**Description.** The followers_synchronization endpoint must provide a partial collection containing only the identifiers of the sender's followers residing on the receiver's instance.

**Rationale.** The documentation states that this collection is partial in the sense that it only contains the followers from a specific instance (passage 3). It should be only accessible with a signed query from the receiver's instance (passage 3).

**Acceptance criteria.**
- The response contains only followers from the requesting domain.
- The response does not expose followers from other domains.

**Implementation notes.** (none)

## R012

**Title.** Access control for followers_synchronization endpoint

**Description.** The followers_synchronization endpoint must only return identifiers of followers residing on the requesting instance's domain.

**Rationale.** The documentation states that the partial collection must contain all of the sender's followers residing on the receiver's instance (passage 3).

**Acceptance criteria.**
- The response contains only identifiers for followers from the requesting domain.
- Followers from other domains are not included in the partial collection response.

**Implementation notes.** (none)

## R013

**Title.** Domain-Restricted Follower Synchronization Data

**Description.** The partial collection returned by the followers_synchronization endpoint must only contain identifiers of followers residing on the requesting instance.

**Rationale.** The documentation states that the partial collection must contain all of the sender's followers residing on the receiver's instance (passage 10).

**Acceptance criteria.**
- The response from the followers_synchronization endpoint does not contain identifiers of followers from domains other than the requesting instance.
- The collection contains all followers from the requesting instance for the target actor.

**Implementation notes.** (none)

## R014

**Title.** Data isolation in followers_synchronization responses

**Description.** The followers_synchronization endpoint must only return identifiers of followers residing on the requesting instance.

**Rationale.** The documentation states that the partial collection must contain all of those followers from a specific instance (passage 10).

**Acceptance criteria.**
- The response contains only identifiers of followers belonging to the requesting domain.
- Followers from other domains are not included in the partial collection response.

**Implementation notes.** (none)

## R015

**Title.** Integrity Verification via XORed SHA256 Digest

**Description.** The endpoint must calculate the digest for the partial follower collection by computing the SHA256 hash of each follower identifier, XORing all resulting digest bytes together, and converting the result to hexadecimal. This digest must match the one provided in the Collection-Synchronization header of the triggering message.

**Rationale.** The documentation states that the digest is the hexadecimal representation of the XORed SHA256 digests of each of the identifiers in the partial collection (passage 3). This ensures the integrity of the synchronization data.

**Acceptance criteria.**
- The calculated digest for the returned follower list matches the digest expected by the synchronization protocol.
- If the local follower list changes, the digest changes accordingly.
- The digest calculation follows the specific XOR of SHA256 hashes as defined in the spec.

**Implementation notes.** Implement the digest calculation exactly as specified: SHA256 of each UTF-8 encoded identifier, XOR all bytes, hex encode. Use this to verify or generate the synchronization header.

## R016

**Title.** Integrity Verification via XORed SHA256 Digest

**Description.** The system must calculate the digest for the Collection-Synchronization header by computing the SHA256 hash of each follower identifier in the partial collection, XORing all resulting digest bytes together, and converting the final result to a hexadecimal string.

**Rationale.** The documentation specifies the digest calculation method: computing SHA256 of each identifier, XORing the bytes, and converting to hex (passage 3). This allows the receiving instance to verify the integrity of the synchronization data.

**Acceptance criteria.**
- The digest value in the Collection-Synchronization header matches the calculated XORed SHA256 of the follower identifiers in the response.
- If a follower is added or removed, the digest value changes accordingly.
- The digest calculation handles the case of zero followers correctly (empty digest or defined null value).

**Implementation notes.** Implement the XOR operation on the byte arrays of the SHA256 hashes. Ensure UTF-8 encoding is used for the follower identifiers before hashing.

## R017

**Title.** Restrict response to followers from the requesting domain only

**Description.** The response from the followers_synchronization endpoint must only contain the identifiers of followers who reside on the specific domain of the requesting instance. Followers from other domains must be excluded from the response.

**Rationale.** The documentation states that the partial collection MUST contain all of the sender's followers residing on the receiver's instance, and is partial in the sense that it only contains the followers from a specific instance (passage 10).

**Acceptance criteria.**
- If the requesting instance is 'example.com', the response only includes followers whose URIs end with 'example.com'.
- Followers from 'other.com' are not included in the response when the request is from 'example.com'.
- The response is an OrderedCollection containing only the relevant follower URIs.

**Implementation notes.** Filter the local account's followers list by the domain extracted from the authenticated request's actor URI or the query parameter if applicable. The code in passage 15 shows the collection presenter taking items, implying filtering happens before presentation.

## R018

**Title.** Require HTTP Signature authentication for synchronization requests

**Description.** The followers_synchronization endpoint must reject any request that does not include a valid HTTP Signature. The signature must be verified against the public key of the requesting actor.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11). Secure mode also requires HTTP signature authentication on ActivityPub representations (passage 12).

**Acceptance criteria.**
- Requests without a Signature header are rejected with a 401 or 403 status.
- Requests with an invalid or expired signature are rejected.
- Requests with a valid signature from a known remote actor are processed.

**Implementation notes.** Use the existing ActivityPub HTTP signature verification middleware. Ensure the signature covers the necessary headers (e.g., host, date, digest).

## R019

**Title.** Authentication of followers_synchronization requests

**Description.** The followers_synchronization endpoint must require requests to be signed with HTTP signatures.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11).

**Acceptance criteria.**
- Requests to the followers_synchronization endpoint without an HTTP signature are rejected.
- Requests with invalid HTTP signatures are rejected.

**Implementation notes.** The implementation should follow the syntax used in the Signature header as described in the protocol.

## R020

**Title.** Require HTTP Signature authentication for followers_synchronization requests

**Description.** The followers_synchronization endpoint must reject any request that does not include a valid HTTP Signature header. The signature must be verified against the public key of the requesting actor. Requests without a signature or with an invalid signature must be rejected with an appropriate HTTP error status.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11). This prevents unauthenticated access to follower lists, which are considered high-sensitivity data.

**Acceptance criteria.**
- Requests to the followers_synchronization endpoint without a Signature header are rejected.
- Requests with an invalid or expired HTTP Signature are rejected.
- Valid HTTP Signatures from authorized remote instances are accepted.

**Implementation notes.** Use the existing ActivityPub HTTP signature verification middleware. Ensure the signature covers the necessary headers (e.g., host, date, digest) and that the key ID resolves to a valid public key for the requesting actor.

## R021

**Title.** Domain-Specific Follower Filtering

**Description.** The response from the followers_synchronization endpoint must only contain the identifiers of followers who reside on the specific domain of the requesting instance. Followers from other domains must be excluded from the response.

**Rationale.** The documentation states that the partial collection MUST contain all of those followers from a specific instance, but only those (passage 10). The code in the controller uses a presenter that likely filters based on the request context (passage 22).

**Acceptance criteria.**
- If the requesting instance is 'remote.example.com', the response JSON 'orderedItems' array contains only URIs starting with 'https://remote.example.com/'.
- Followers from 'other.example.com' are not present in the response when the request is from 'remote.example.com'.
- The response is an OrderedCollection type as defined in the ActivityPub spec.

**Implementation notes.** Ensure the query for followers filters by the domain extracted from the authenticated actor's URI or the request context. The 'url' attribute in the Collection-Synchronization header (passage 10) implies the domain is known to the sender.

## R022

**Title.** Data Isolation in Follower Synchronization

**Description.** The followers_synchronization endpoint must return a partial collection containing only the identifiers of the sender's followers residing on the receiver's instance.

**Rationale.** The documentation states that the partial collection must contain all of those followers from a specific instance (passage 10).

**Acceptance criteria.**
- The response contains only followers belonging to the requesting instance.
- Followers from other domains are not included in the partial collection response.

**Implementation notes.** (none)

## R023

**Title.** Prevent information leakage via error messages

**Description.** Error responses from the followers_synchronization endpoint must not reveal whether the account exists, whether the requester is a follower, or the number of followers. Generic error messages should be used for unauthorized or invalid requests.

**Rationale.** Leaking information about account existence or follower status can be used for reconnaissance. The system context indicates high sensitivity for follower relationships.

**Acceptance criteria.**
- Error messages for 401/403/404 do not distinguish between 'account not found' and 'not a follower'.
- No stack traces or internal details are exposed in error responses.

**Implementation notes.** Standardize error responses for authentication and authorization failures to be identical.

## R024

**Title.** Authentication of Follower Synchronization Requests

**Description.** The followers_synchronization endpoint must require requests to be signed with HTTP signatures.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11).

**Acceptance criteria.**
- Requests to the followers_synchronization endpoint without a valid HTTP signature are rejected.
- Requests with invalid HTTP signatures are rejected.

**Implementation notes.** (none)

## R025

**Title.** Validate domain match between requesting actor and follower list

**Description.** The system must verify that the domain of the requesting actor matches the domain for which the follower list is being requested. If the requesting actor is from a different domain than the one implied by the synchronization context or if the request attempts to access a follower list for a domain other than the requester's, the request must be rejected.

**Rationale.** The documentation states that the url MUST reside on the same domain as the actor itself (passage 10). This ensures that an instance cannot request follower lists for another instance's users, preventing information disclosure.

**Acceptance criteria.**
- Requests from an actor on domain A cannot retrieve follower lists for actors on domain B.
- The endpoint validates that the requesting actor's domain matches the context of the request.
- Mismatched domain requests are rejected with a 403 or 404 status.

**Implementation notes.** Extract the domain from the requesting actor's URI and compare it against the domain associated with the local account's followers being queried. Ensure the route parameter or actor context enforces this boundary.

## R026

**Title.** Domain-restricted follower synchronization data

**Description.** The followers_synchronization endpoint must return a partial collection containing only the identifiers of the sender's followers residing on the receiver's instance.

**Rationale.** The documentation states that the partial collection must contain all of those followers from a specific instance (passage 10).

**Acceptance criteria.**
- The response contains only followers belonging to the requesting instance.
- Followers from other domains are not included in the partial collection.

**Implementation notes.** (none)

## R027

**Title.** Prevention of Information Leakage via Synchronization

**Description.** The followers_synchronization endpoint must not expose follower information to unauthenticated or unauthorized parties. It must not leak the existence of followers on other domains or the total count of followers.

**Rationale.** The documentation notes that the full followers collection may not be public information (passage 10). Secure mode is designed to avoid leaking public information to blocked servers (passage 9).

**Acceptance criteria.**
- Unauthenticated requests do not reveal any follower data.
- The response does not include metadata about followers on other domains.
- The endpoint does not return a count of total followers, only the specific partial list.

**Implementation notes.** Ensure that error messages do not reveal whether a user exists or has followers. Strictly enforce the authentication check before any data processing.

## R028

**Title.** Domain restriction for synchronization URL

**Description.** The URL provided for the partial collection must reside on the same domain as the actor itself.

**Rationale.** The documentation states that the url MUST reside on the same domain as the actor itself (passage 3).

**Acceptance criteria.**
- The followers_synchronization URL belongs to the same domain as the actor.

**Implementation notes.** (none)

## R029

**Title.** Mandatory HTTP Signature Authentication for Synchronization Requests

**Description.** The followers_synchronization endpoint must reject any GET request that does not include a valid HTTP Signature header. The signature must be verifiable against the public key of the requesting remote instance.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 1). This prevents unauthenticated access to follower lists.

**Acceptance criteria.**
- A GET request to the followers_synchronization endpoint without a Signature header returns a 401 or 403 status code.
- A GET request with an invalid or expired HTTP Signature returns a 401 or 403 status code.
- A GET request with a valid HTTP Signature from a known remote instance is processed.

**Implementation notes.** Verify the HTTP Signature using the public key associated with the requesting actor. Ensure the signature covers the necessary request components (method, path, host, date).

## R030

**Title.** Domain-Specific Follower Filtering

**Description.** The response from the followers_synchronization endpoint must contain only the identifiers of followers who reside on the domain of the requesting actor. Followers from other domains must be excluded from the response.

**Rationale.** The documentation states that the partial collection MUST contain all of those followers (from the specific instance) and that a follower being omitted would lead to that follow relationship getting severed (passage 10). The mechanism is designed to work on partial followers collections from a specific instance (passage 10).

**Acceptance criteria.**
- The response JSON contains only follower URIs that match the domain of the requesting actor.
- Followers from other domains are not included in the response.
- If the local actor has no followers on the requesting domain, the response contains an empty orderedItems array.

**Implementation notes.** Filter the local actor's followers list by the domain extracted from the requesting actor's URI. Ensure the filtering logic is robust against subdomain variations if applicable.

## R031

**Title.** Domain Restriction for Follower List Disclosure

**Description.** The response from the followers_synchronization endpoint must only contain the identifiers of followers who reside on the specific domain of the requesting instance. Followers from other domains must be excluded from the response.

**Rationale.** The documentation states that the partial collection MUST contain all of those followers from a specific instance, but only those (passage 10). The code in the controller uses a presenter that likely filters items based on the request context (passage 22).

**Acceptance criteria.**
- If the requesting instance is domain A, the response contains only followers from domain A.
- Followers from domain B are not included in the response for a request from domain A.
- The response structure matches the OrderedCollection format defined in the documentation.

**Implementation notes.** Ensure the query logic in the controller or model layer filters followers by the domain extracted from the authenticated request's actor URL.

## R032

**Title.** Domain-Restricted Follower Data Exposure

**Description.** The response from the followers_synchronization endpoint must only contain the identifiers of followers who reside on the specific domain of the requesting instance. Followers from other domains must be excluded from the response.

**Rationale.** The documentation states that the partial collection only contains the followers from a specific instance, but it MUST contain all of those followers (passage 3). Exposing followers from other domains would violate privacy and data sensitivity rules.

**Acceptance criteria.**
- When Instance A requests synchronization for Actor X, the response contains only followers of Actor X who are on Instance A.
- Followers of Actor X on Instance B are not included in the response to Instance A.
- The response does not contain any follower data from domains other than the requesting domain.

**Implementation notes.** Filter the list of followers for the local actor based on the domain extracted from the authenticated request's signature or the specific query parameter identifying the requesting domain.

## R033

**Title.** Authentication of followers_synchronization requests

**Description.** All GET requests to the followers_synchronization URL must be authenticated using HTTP signatures.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 1, passage 3).

**Acceptance criteria.**
- Requests to the followers_synchronization endpoint without an HTTP signature are rejected.
- Requests with invalid HTTP signatures are rejected.

**Implementation notes.** Public keys are used for HTTP Signatures (passage 5).

## R034

**Title.** Endpoint Availability and Routing

**Description.** The followers_synchronization endpoint must be exposed at the correct ActivityPub resource path for the actor, allowing remote instances to retrieve the partial followers collection.

**Rationale.** The code search hit shows the route definition for followers_synchronization in config/routes.rb (passage 17). The controller logic in app/controllers/activitypub/followers_synchronizations_controller.rb handles the presentation of the collection (passage 16).

**Acceptance criteria.**
- The endpoint is accessible via GET request at the actor's followers_synchronization URL.
- The endpoint returns a valid ActivityPub OrderedCollection JSON-LD document.

**Implementation notes.** Ensure the route is correctly defined in the ActivityPub namespace. The controller should use ActivityPub::CollectionPresenter to format the response.

## R035

**Title.** Domain-restricted follower synchronization data

**Description.** The followers_synchronization endpoint must only return a partial collection containing identifiers of followers residing on the requesting instance.

**Rationale.** The documentation states that the partial collection must contain all of those followers from a specific instance (passage 10).

**Acceptance criteria.**
- The response from the followers_synchronization endpoint contains only identifiers of followers belonging to the requesting domain.
- The response does not contain identifiers of followers from any other domain.

**Implementation notes.** (none)

## R036

**Title.** Endpoint Availability and Routing

**Description.** The followers_synchronization endpoint must be exposed at the correct ActivityPub resource path for each local actor, allowing remote instances to retrieve the partial collection.

**Rationale.** The code search hit shows the route resource :followers_synchronization, only: [:show] defined in the ActivityPub routes (passage 6). The endpoint must exist to fulfill the synchronization mechanism.

**Acceptance criteria.**
- A GET request to /users/:username/followers_synchronization returns a valid ActivityPub OrderedCollection.
- The endpoint is accessible only via the ActivityPub namespace.
- The endpoint returns a 404 for non-existent local actors.

**Implementation notes.** Ensure the route is correctly mapped to the FollowersSynchronizationsController and that the controller action handles the show method.

## R037

**Title.** Follower synchronization header integrity

**Description.** The Collection-Synchronization header must include a digest that is the hexadecimal representation of the XORed SHA256 digests of each identifier in the partial collection.

**Rationale.** The documentation states that the digest is the hexadecimal representation of the XORed SHA256 digests of each of the identifiers in the partial collection (passage 10).

**Acceptance criteria.**
- The Collection-Synchronization header contains a digest attribute.
- The digest value matches the XORed SHA256 digests of the identifiers in the returned collection.

**Implementation notes.** The digest calculation involves computing the SHA256 hash of each follower identifier as a UTF-8 encoded string, XORing all resulting digest bytes, and converting to hexadecimal (passage 10).

## R038

**Title.** Require HTTP Signature authentication for followers_synchronization requests

**Description.** The followers_synchronization endpoint must reject any request that does not include a valid HTTP Signature header. The signature must be verifiable against the public key of the requesting remote instance.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11). This prevents unauthenticated access to follower lists.

**Acceptance criteria.**
- Requests without a Signature header return a 401 or 403 status code
- Requests with an invalid or unverifiable signature return a 401 or 403 status code
- Requests with a valid signature from a known remote instance are processed

**Implementation notes.** Use the existing ActivityPub signature verification middleware. Ensure the signature covers the method, path, and host as per HTTP Signature specification.

## R039

**Title.** Endpoint Availability and Routing

**Description.** The followers_synchronization endpoint must be exposed at the correct ActivityPub route for each account, allowing remote instances to retrieve the partial collection. The route must be accessible via GET.

**Rationale.** The route is defined in config/routes.rb as a resource with only [:show] (passage 23). The documentation describes the URL structure for this partial collection (passage 10).

**Acceptance criteria.**
- A GET request to /users/:username/followers_synchronization returns a 200 OK for a valid, authenticated request.
- The response Content-Type is application/activity+json or similar ActivityPub media type.
- The endpoint is not accessible via POST or other methods.

**Implementation notes.** Ensure the route is correctly scoped under the ActivityPub namespace. The controller action should handle the presentation of the OrderedCollection (passage 22).

## R040

**Title.** Correct Digest Calculation for Synchronization Header

**Description.** When generating the Collection-Synchronization header for outgoing requests, the digest must be calculated by computing the SHA256 hash of each follower identifier (UTF-8 encoded), XORing all resulting digest bytes together, and converting the final result to a hexadecimal string.

**Rationale.** The documentation explicitly defines the digest calculation method: SHA256 of each identifier, XORed together, then hex-encoded (passage 10). The code in delivery_worker.rb generates this header (passage 21).

**Acceptance criteria.**
- For a single follower 'A', the digest is the hex representation of SHA256('A').
- For two followers 'A' and 'B', the digest is the hex representation of (SHA256('A') XOR SHA256('B')).
- The digest in the header matches the calculated value for the current set of followers on the requesting domain.

**Implementation notes.** Ensure the XOR operation is performed on the binary digest bytes, not the hex strings. The method `remote_followers_hash` in the account model (referenced in passage 21) should implement this logic.

## R041

**Title.** Follower Synchronization Endpoint Availability

**Description.** The system must provide a followers_synchronization resource accessible via GET.

**Rationale.** The routes configuration shows a resource :followers_synchronization with only [:show] (passage 16).

**Acceptance criteria.**
- The followers_synchronization endpoint is reachable via a GET request.

**Implementation notes.** (none)

## R042

**Title.** Validate domain match between signature and request

**Description.** The system must verify that the domain of the actor providing the HTTP Signature matches the domain of the requesting instance. If the signature is from an actor on a different domain than the one implied by the request context or if the signature is not from the expected remote instance, the request must be rejected.

**Rationale.** The documentation states that the url SHOULD be only accessible with a signed query from the receiver's instance (passage 10). This prevents a malicious instance from using a valid signature from another instance to access data, or from spoofing the origin of the request.

**Acceptance criteria.**
- A request signed by an actor from domain A is rejected if the system expects the request to be from domain B.
- The signature verification process includes a check that the signing key belongs to the actor associated with the requesting domain.

**Implementation notes.** Ensure that the HTTP Signature verification logic ties the signing key to the specific remote instance making the request. Do not accept signatures from local actors for this endpoint.

## R043

**Title.** Require HTTP Signature authentication for followers_synchronization requests

**Description.** The followers_synchronization endpoint must reject any request that does not include a valid HTTP Signature. The signature must be verified against the public key of the requesting actor to ensure the request originates from the claimed remote instance.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection URL, this request must be signed with HTTP signatures (passage 11). Secure mode also requires all cross-server HTTP requests to be signed to prevent leaking public information (passage 9).

**Acceptance criteria.**
- Requests without a Signature header are rejected with a 401 or 403 status.
- Requests with an invalid or expired signature are rejected.
- Requests with a valid signature from a known remote instance are processed.

**Implementation notes.** Use the existing ActivityPub signature verification logic. Ensure the signature covers the necessary HTTP headers (e.g., Host, Date, Digest) as per the HTTP Signature specification.

## R044

**Title.** Authenticated access to follower synchronization endpoint

**Description.** The GET request to the partial collection URL for follower synchronization must be signed with HTTP signatures.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11).

**Acceptance criteria.**
- Requests to the followers_synchronization endpoint without a valid HTTP signature are rejected.
- Requests with valid HTTP signatures are accepted.

**Implementation notes.** (none)

## R045

**Title.** Restrict follower list response to requesting domain only

**Description.** The response from the followers_synchronization endpoint must only contain the identifiers of followers who reside on the same domain as the requesting actor. Followers from other domains must be excluded from the response payload.

**Rationale.** The documentation states that the partial collection MUST contain all of those followers (from the specific instance) and that a follower being omitted would lead to that follow relationship getting severed (passage 10). It implies the collection is partial per instance. Excluding other domains prevents leaking cross-domain follower relationships.

**Acceptance criteria.**
- Response contains only follower URIs with the same domain as the requesting actor.
- Follower URIs from other domains are not present in the response.
- The response structure matches the OrderedCollection format defined in the documentation.

**Implementation notes.** Filter the local account's followers based on the domain of the requesting actor's URI. The controller logic in app/controllers/activitypub/followers_synchronizations_controller.rb should ensure @items is filtered correctly before passing to the presenter (passage 15).

## R046

**Title.** Ensure endpoint is not accessible without valid federation context

**Description.** The followers_synchronization endpoint must not be accessible via unauthenticated REST API calls or from local users without a valid federation context. It must strictly adhere to the ActivityPub federation protocol requirements for access.

**Rationale.** The documentation states that the URL SHOULD be only accessible with a signed query from the receiver's instance (passage 10). Passage 12 notes that in secure mode, public content requires authentication, and this endpoint is part of the federation mechanism which relies on signed requests.

**Acceptance criteria.**
- Unauthenticated GET requests to the followers_synchronization endpoint are rejected.
- Requests from local users without a valid remote instance signature are rejected.

**Implementation notes.** Ensure the route in config/routes.rb (passage 16) is protected by the ActivityPub authentication middleware that enforces HTTP signatures for this specific resource type.

## R047

**Title.** Correct Digest Calculation for Synchronization

**Description.** The digest value in the Collection-Synchronization header (when sent) or the verification of the synchronization state must use the specified algorithm: SHA256 hash of each follower identifier (UTF-8), XORed together, and converted to hexadecimal.

**Rationale.** The documentation specifies the digest calculation method: Computing the SHA256 hash of each follower identifier, XORing all the resulting digest bytes together, and converting the final result to hexadecimal representation (passage 10).

**Acceptance criteria.**
- The digest calculation matches the documented algorithm for a known set of followers.
- The digest is correctly formatted as a hexadecimal string.

**Implementation notes.** Implement the XOR operation on the byte arrays of the SHA256 digests. Ensure UTF-8 encoding is used for the follower identifiers before hashing.

## R048

**Title.** Mandatory HTTP Signature Authentication for Follower Synchronization

**Description.** The followers_synchronization endpoint must reject any request that does not include a valid HTTP Signature. The signature must be verified against the public key of the requesting actor. Requests without a signature or with an invalid signature must be rejected with an appropriate HTTP error status.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11). Secure mode relies on HTTP signatures to authenticate cross-server requests (passage 9).

**Acceptance criteria.**
- Requests to the followers_synchronization endpoint without an HTTP Signature header are rejected.
- Requests with an invalid or expired HTTP Signature are rejected.
- Requests with a valid HTTP Signature from a known remote actor are processed.

**Implementation notes.** Use the existing ActivityPub signature verification logic to validate the HTTP Signature header. Ensure the signature covers the necessary headers (e.g., host, date, digest).

## R049

**Title.** Endpoint Availability and Routing

**Description.** The followers_synchronization endpoint must be exposed at the correct URL path for each local account, allowing remote instances to retrieve the partial collection as defined in the ActivityPub extension.

**Rationale.** The code search hit shows the route resource :followers_synchronization, only: [:show] defined in config/routes.rb (passage 6). The documentation specifies the URL structure for this endpoint (passage 1).

**Acceptance criteria.**
- The endpoint is accessible via GET at the URL pattern /users/:username/followers_synchronization.
- The endpoint returns a valid JSON-LD OrderedCollection object.
- The endpoint is not accessible via POST, PUT, or DELETE methods.

**Implementation notes.** Ensure the route is correctly mapped to the FollowersSynchronizationsController#show action. Verify that the controller action handles the specific domain filtering logic.

## R050

**Title.** Authenticated access to follower synchronization endpoint

**Description.** The followers_synchronization endpoint must require requests to be signed with HTTP signatures.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11).

**Acceptance criteria.**
- Requests to the followers_synchronization endpoint without an HTTP signature are rejected.
- Requests with invalid HTTP signatures are rejected.

**Implementation notes.** (none)

## R051

**Title.** Ensure endpoint is only accessible via authenticated ActivityPub routes

**Description.** The followers_synchronization endpoint must be routed under the ActivityPub namespace and protected by the same authentication and authorization controls as other ActivityPub inbox/outbox endpoints.

**Rationale.** The code search hit shows the route is defined within the ActivityPub resources block (passage 16). The documentation implies this is part of the ActivityPub protocol extension (passage 10).

**Acceptance criteria.**
- The endpoint is accessible at the documented ActivityPub path.
- The endpoint is not accessible via unauthenticated REST API routes.
- The endpoint respects the instance's federation blocklists.

**Implementation notes.** Ensure the route in config/routes.rb is nested under the ActivityPub controller scope and inherits its before_actions for authentication.

## R052

**Title.** Validate domain match between signature and requested resource

**Description.** The system must verify that the domain of the actor performing the signature matches the domain of the instance requesting the synchronization data. Requests where the signature domain does not match the expected requester domain must be rejected.

**Rationale.** The documentation implies the mechanism works between specific instances (passage 10). Preventing domain mismatch ensures that an instance cannot request synchronization data for another instance's followers using a stolen or forged signature from a different domain.

**Acceptance criteria.**
- A request signed by an actor on domain A requesting data for an account on domain B is rejected if the request is not intended for domain A's followers
- The system extracts the domain from the authenticated actor's URI and compares it against the domain context of the request

**Implementation notes.** Extract the domain from the verified signature's key ID or actor URI and compare it against the domain parameter or context of the synchronization request.

## R053

**Title.** Data isolation in follower synchronization responses

**Description.** The followers_synchronization endpoint must only return identifiers of followers residing on the requesting instance.

**Rationale.** The partial collection must contain all of those followers from a specific instance (passage 10).

**Acceptance criteria.**
- The response contains only identifiers of followers from the requesting domain.
- Followers from other domains are not included in the partial collection response.

**Implementation notes.** (none)

## R054

**Title.** Domain restriction for synchronization URL

**Description.** The URL provided for the partial collection must reside on the same domain as the actor itself.

**Rationale.** The documentation states that the url attribute MUST reside on the same domain as the actor itself (passage 3).

**Acceptance criteria.**
- The followers_synchronization URL is hosted on the same domain as the actor.

**Implementation notes.** (none)

## R055

**Title.** Follower synchronization endpoint availability

**Description.** The system must provide a followers_synchronization resource accessible via GET.

**Rationale.** The routes configuration shows a resource :followers_synchronization with only [:show] (passage 23).

**Acceptance criteria.**
- The followers_synchronization endpoint is reachable via a GET request.

**Implementation notes.** (none)

## R056

**Title.** Validate that the requesting actor is a follower of the local account

**Description.** The endpoint must verify that the actor identified in the HTTP Signature is actually a follower of the local account for which the synchronization is requested. If the requesting actor is not a follower, the request must be rejected.

**Rationale.** The mechanism is designed to detect synchronization issues for existing follow relationships (passage 10). Allowing non-followers to query the list would expose follower relationships to unauthorized parties.

**Acceptance criteria.**
- Requests from actors who are not followers of the target account are rejected.
- Requests from valid followers are processed.

**Implementation notes.** Check the Follow relationship in the database between the requesting actor and the local account before generating the response.

## R057

**Title.** Integrity Verification via XORed SHA256 Digest

**Description.** The endpoint must calculate the digest for the partial collection by computing the SHA256 hash of each follower identifier, XORing all resulting digest bytes together, and converting the final result to hexadecimal. This digest must match the one provided in the Collection-Synchronization header if present, or be generated correctly for the response.

**Rationale.** The documentation specifies the digest calculation method: computing SHA256 of each identifier, XORing the bytes, and converting to hex (passage 3). This ensures the integrity of the synchronization data.

**Acceptance criteria.**
- The digest in the response or verification logic matches the calculated XORed SHA256 of the returned follower identifiers.
- If a digest is provided in the request header, it is verified against the calculated digest of the local data for that domain.
- The digest calculation handles multiple followers by XORing their individual SHA256 hashes.

**Implementation notes.** Implement the digest calculation exactly as described: SHA256 each UTF-8 encoded identifier, XOR the byte arrays, and hex-encode the result. Use the existing remote_followers_hash method if it implements this logic.

## R058

**Title.** Require HTTP Signature authentication for followers_synchronization requests

**Description.** The followers_synchronization endpoint must reject any request that does not include a valid HTTP Signature. The signature must be verified against the public key of the requesting actor. Requests without a signature or with an invalid signature must be rejected with an appropriate error status.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11). This ensures that only authenticated remote instances can access the follower list, preventing unauthenticated enumeration of followers.

**Acceptance criteria.**
- A GET request to the followers_synchronization endpoint without a Signature header returns a 401 or 403 status.
- A GET request with an invalid or expired HTTP Signature returns a 401 or 403 status.
- A GET request with a valid HTTP Signature from a known remote instance is processed.

**Implementation notes.** Use the existing HTTP Signature verification middleware or logic used for other ActivityPub endpoints. Ensure the signature covers the necessary headers (e.g., host, date, digest) as per the HTTP Signature specification.

## R059

**Title.** Mandatory HTTP Signature Authentication for Synchronization Requests

**Description.** The followers_synchronization endpoint must reject any GET request that does not include a valid HTTP Signature header. The signature must be verified against the public key of the requesting remote instance.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 1). This prevents unauthenticated access to follower data.

**Acceptance criteria.**
- A GET request to the followers_synchronization endpoint without a Signature header returns a 401 or 403 status code.
- A GET request with an invalid or expired HTTP Signature returns a 401 or 403 status code.
- A GET request with a valid HTTP Signature from a known remote instance is processed.

**Implementation notes.** Use the existing ActivityPub signature verification logic to validate the HTTP Signature header before processing the request body or returning data.

## R060

**Title.** Endpoint Availability and Routing

**Description.** The followers_synchronization endpoint must be exposed at the correct ActivityPub resource path for each local actor, allowing remote instances to retrieve the partial collection.

**Rationale.** The code search hit shows the route resource :followers_synchronization, only: [:show] defined in the ActivityPub namespace (passage 6). The endpoint must exist to support the synchronization mechanism.

**Acceptance criteria.**
- A GET request to /users/:username/followers_synchronization returns a 200 status for a valid local user.
- A GET request to /users/:username/followers_synchronization returns a 404 status for a non-existent local user.
- The endpoint is accessible via the ActivityPub API namespace.

**Implementation notes.** Ensure the route is correctly mapped to the FollowersSynchronizationsController and that the controller handles the show action appropriately.

## R061

**Title.** Restrict follower list to requesting domain only

**Description.** The response from the followers_synchronization endpoint must only contain the identifiers of followers who reside on the same domain as the requesting actor. Followers from other domains must be excluded from the response.

**Rationale.** The documentation states that the partial collection MUST contain all of those followers (from the specific instance) and that the url SHOULD be only accessible with a signed query from the receiver's instance (passage 10). The code in app/controllers/activitypub/followers_synchronizations_controller.rb implies filtering based on the account context (passage 16). Exposing followers from other domains would leak social graph information across instances.

**Acceptance criteria.**
- If the requesting actor is from domain A, the response only contains followers whose URIs end with domain A.
- Followers from domain B are not included in the response when the request is from domain A.
- The response is an OrderedCollection containing only the filtered follower URIs.

**Implementation notes.** Filter the list of followers for the local actor based on the domain of the requesting actor's URI. Ensure that the filtering logic is applied before serialization.

## R062

**Title.** Authentication of Follower Synchronization Requests

**Description.** The followers_synchronization endpoint must require requests to be signed with HTTP signatures.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11).

**Acceptance criteria.**
- Requests to the followers_synchronization endpoint without a valid HTTP signature are rejected.
- Requests with invalid HTTP signatures are rejected.

**Implementation notes.** (none)

## R063

**Title.** Ensure the synchronization URL resides on the same domain as the actor

**Description.** The URL provided in the Collection-Synchronization header (or the endpoint itself) must reside on the same domain as the actor. The endpoint should not be accessible via cross-domain redirects or proxies that obscure the origin.

**Rationale.** The documentation states that the url attribute MUST reside on the same domain as the actor itself (passage 10).

**Acceptance criteria.**
- The endpoint is only accessible via the canonical domain of the Mastodon instance.
- Requests via different domains or subdomains not configured for the instance are rejected or redirected appropriately.

**Implementation notes.** Ensure the route is bound to the correct host and that the application verifies the Host header matches the expected domain.

## R064

**Title.** Validate the requesting actor's domain matches the target account's context

**Description.** The system must verify that the domain of the requesting actor matches the domain for which the synchronization data is being requested. Requests from domains that do not match the expected context for the target account's followers should be rejected or return an empty set.

**Rationale.** The documentation states that the partial collection contains followers from a specific instance and that omitting a follower leads to severed relationships (passage 10). The mechanism is designed to work on partial followers collections for a specific instance.

**Acceptance criteria.**
- A request from domain A for an account's followers on domain B is rejected or returns empty.
- The system correctly identifies the requesting domain from the HTTP Signature actor URI.

**Implementation notes.** Extract the domain from the verified actor URI in the HTTP Signature and compare it against the domain parameter or context of the request.

## R065

**Title.** Verify domain match between signature and requested resource

**Description.** The system must verify that the domain of the authenticated actor (from the HTTP Signature) matches the domain for which the follower list is being requested. If the signature is from 'instance-a.com' but the request is for followers on 'instance-b.com', the request must be rejected.

**Rationale.** The documentation states that the partial collection URL SHOULD be only accessible with a signed query from the receiver's instance (passage 10). This implies the signature must come from the specific instance whose followers are being queried.

**Acceptance criteria.**
- A request signed by an actor on 'instance-a.com' for the synchronization endpoint of an account, where the query or context implies 'instance-b.com', is rejected.
- A request signed by an actor on 'instance-a.com' for followers on 'instance-a.com' is accepted.

**Implementation notes.** Extract the domain from the authenticated actor's URI and compare it against the domain parameter or the expected domain for the synchronization request. Reject if they do not match.

## R066

**Title.** Authentication of followers_synchronization requests

**Description.** All GET requests to the followers_synchronization URL must be authenticated using HTTP signatures.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 1, passage 3).

**Acceptance criteria.**
- Requests to the followers_synchronization endpoint without an HTTP signature are rejected.
- Requests with invalid HTTP signatures are rejected.

**Implementation notes.** (none)

## R067

**Title.** Mandatory HTTP Signature Authentication for Synchronization Requests

**Description.** The followers_synchronization endpoint must reject all requests that do not include a valid HTTP Signature. The signature must be verified against the public key of the requesting actor. Requests without a signature or with an invalid signature must be rejected with an appropriate HTTP error status.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11). Secure mode also establishes that cross-server requests must be signed to prevent leaking public information (passage 9).

**Acceptance criteria.**
- A GET request to the followers_synchronization endpoint without a Signature header returns a 401 or 403 status.
- A GET request with an invalid or tampered Signature header returns a 401 or 403 status.
- A GET request with a valid Signature header from a known remote actor proceeds to authorization checks.

**Implementation notes.** Use the existing ActivityPub signature verification logic. Ensure the signature covers the necessary headers (e.g., Host, Date, Digest) as per the HTTP Signatures specification used by Mastodon.

## R068

**Title.** Authentication of followers_synchronization requests

**Description.** All GET requests to the followers_synchronization URL must be authenticated using HTTP signatures.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 1, passage 3).

**Acceptance criteria.**
- Requests to the followers_synchronization endpoint without an HTTP signature are rejected.
- Requests with invalid HTTP signatures are rejected.

**Implementation notes.** Public keys are used for HTTP Signatures (passage 5).

## R069

**Title.** Mandatory HTTP Signature Authentication for Synchronization Endpoint

**Description.** The followers_synchronization endpoint must reject any GET request that does not include a valid HTTP Signature header. The signature must be verifiable against the public key of the requesting remote instance.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 1). This prevents unauthenticated access to follower lists.

**Acceptance criteria.**
- A GET request to the followers_synchronization endpoint without a Signature header returns a 401 or 403 status code.
- A GET request with an invalid or expired signature returns a 401 or 403 status code.
- A GET request with a valid signature from a known remote instance is processed.

**Implementation notes.** Verify the HTTP Signature using the public key associated with the requesting actor. Ensure the signature covers the necessary request components (method, path, host, date).

## R070

**Title.** Data Isolation in Follower Synchronization

**Description.** The followers_synchronization endpoint must only return identifiers of followers residing on the requesting instance.

**Rationale.** The documentation states that the partial collection must contain all of those followers from a specific instance (passage 10).

**Acceptance criteria.**
- The response contains only identifiers of followers belonging to the requesting domain.
- Followers from other domains are not included in the partial collection response.

**Implementation notes.** (none)

## R071

**Title.** Restrict response to followers from the requesting domain only

**Description.** The response from the followers_synchronization endpoint must only contain the identifiers of followers who reside on the same domain as the requesting actor. Followers from other domains must be excluded.

**Rationale.** The documentation states that the partial collection MUST contain all of those followers (from the receiver's instance) and that the collection is partial in the sense that it only contains the followers from a specific instance (passage 10).

**Acceptance criteria.**
- If the requesting actor is from domain A, the response contains only followers from domain A.
- Followers from domain B are not included in the response for a request from domain A.
- The response is an OrderedCollection containing only the relevant follower URIs.

**Implementation notes.** Filter the local account's followers list by the domain of the requesting actor's URI before constructing the response.

## R072

**Title.** Follower Synchronization Header Integrity

**Description.** The synchronization mechanism must use a digest to verify the integrity of the partial collection.

**Rationale.** The documentation states that the Collection-Synchronization header includes a digest which is a hexadecimal representation of the XORed SHA256 digests of each of the identifiers in the partial collection (passage 10).

**Acceptance criteria.**
- The digest provided in the Collection-Synchronization header matches the XORed SHA256 digests of the identifiers in the returned collection.

**Implementation notes.** (none)

## R073

**Title.** Authentication of follower synchronization requests

**Description.** The followers_synchronization endpoint must require requests to be signed with HTTP signatures.

**Rationale.** When a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 10, 11).

**Acceptance criteria.**
- Requests to the followers_synchronization endpoint without a valid HTTP signature are rejected.
- Requests with invalid HTTP signatures are rejected.

**Implementation notes.** (none)

## R074

**Title.** Data isolation in followers synchronization responses

**Description.** The followers_synchronization endpoint must only return identifiers of followers residing on the requesting instance.

**Rationale.** The documentation states that the partial collection must contain all of those followers from a specific instance (passage 10).

**Acceptance criteria.**
- The response contains only identifiers of followers belonging to the requesting domain.
- Followers from other domains are not included in the partial collection response.

**Implementation notes.** (none)

## R075

**Title.** Ensure endpoint is only accessible via signed ActivityPub requests

**Description.** The followers_synchronization endpoint must not be accessible via standard unauthenticated HTTP GET requests. It must be protected such that only requests originating from the ActivityPub delivery mechanism with valid signatures are processed.

**Rationale.** The documentation states that the url SHOULD be only accessible with a signed query from the receiver's instance (passage 10). This aligns with the secure mode concept where public resources require signatures to prevent leaking information to blocked servers (passage 9).

**Acceptance criteria.**
- Direct browser access to the followers_synchronization URL without a signature returns an error.
- The endpoint is not exposed in public API documentation as an unauthenticated resource.
- Access logs show that only signed requests are successfully processed.

**Implementation notes.** Ensure the route in config/routes.rb (passage 16) is protected by the ActivityPub authentication middleware. Do not add this endpoint to any public-facing API controllers that bypass signature verification.

## R076

**Title.** Rejection of Non-Matching Domain Requests

**Description.** If the domain of the authenticated actor does not match the domain for which the synchronization data is being requested (or if the request implies a domain mismatch), the request must be rejected. The endpoint should only serve data for the domain of the authenticated requester.

**Rationale.** The mechanism is designed for a specific instance to sync its followers (passage 10). Allowing an actor from Domain A to request the follower list for Domain B would be a data leak. The documentation implies the collection is specific to the sender's followers on the receiver's instance (passage 10).

**Acceptance criteria.**
- A request signed by an actor from 'domainA.com' cannot retrieve the follower list for 'domainB.com' if the endpoint logic allows specifying a target domain (though typically it's implicit).
- The endpoint logic strictly ties the returned data to the domain of the authenticated actor.

**Implementation notes.** Verify that the domain derived from the authenticated actor's URI matches the domain context of the request or the local domain configuration if applicable. In Mastodon, this is usually implicit as the endpoint is per-account, but the filtering must be strict.

## R077

**Title.** Authenticated access to followers synchronization endpoint

**Description.** The followers_synchronization endpoint must require requests to be signed with HTTP signatures.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11).

**Acceptance criteria.**
- Requests to the followers_synchronization endpoint without an HTTP signature are rejected.
- Requests to the followers_synchronization endpoint with a valid HTTP signature are accepted.

**Implementation notes.** (none)

## R078

**Title.** Domain-Restricted Follower List Exposure

**Description.** The response from the followers_synchronization endpoint must contain only the identifiers of followers who reside on the specific domain of the requesting instance. Followers from other domains must be excluded from the response.

**Rationale.** The documentation states that the partial collection only contains the followers from a specific instance, but it MUST contain all of those followers (passage 3). Exposing followers from other domains would violate privacy and data sensitivity rules.

**Acceptance criteria.**
- If the requesting instance is 'example.com', the response contains only followers whose URIs end in 'example.com'.
- Followers from 'other-domain.org' are not included in the response for a request from 'example.com'.
- The response is an OrderedCollection containing only the relevant follower URIs.

**Implementation notes.** Filter the local account's followers list based on the domain extracted from the authenticated request's actor URI or the specific query parameter identifying the requesting domain.

## R079

**Title.** Verification of Requesting Actor Identity

**Description.** The system must verify that the HTTP Signature is provided by an actor belonging to the domain specified in the request context. The endpoint must not serve data if the signature key does not match the expected public key for the requesting domain.

**Rationale.** The documentation implies that the signature is from an account on the requesting instance (passage 11). To prevent spoofing, the system must ensure the signer is actually from the domain claiming to request the data.

**Acceptance criteria.**
- A request signed by a key from domain A cannot retrieve data for domain B.
- The system validates the relationship between the signature key and the requesting domain.

**Implementation notes.** Cross-reference the public key used in the signature with the domain of the requester. If the key belongs to a different domain, reject the request.

## R080

**Title.** Authenticated access to followers synchronization endpoint

**Description.** The followers_synchronization endpoint must require requests to be signed with HTTP signatures.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11).

**Acceptance criteria.**
- Requests to the followers_synchronization endpoint without an HTTP signature are rejected.
- Requests with valid HTTP signatures are accepted.

**Implementation notes.** (none)

## R081

**Title.** Domain-restricted follower synchronization data

**Description.** The followers_synchronization endpoint must return a partial collection containing only the identifiers of the sender's followers residing on the receiver's instance.

**Rationale.** The documentation states that the partial collection must contain all of those followers from a specific instance (passage 10).

**Acceptance criteria.**
- The response contains only followers belonging to the requesting instance.
- Followers from other domains are not included in the partial collection.

**Implementation notes.** (none)

## R082

**Title.** Ensure endpoint is only accessible via the defined ActivityPub route

**Description.** The followers_synchronization endpoint must be exposed only at the specific ActivityPub resource path defined in the routing configuration and must not be accessible via other paths or methods.

**Rationale.** The code in config/routes.rb defines the resource :followers_synchronization with only [:show] (passage 23). This limits the attack surface to a single, known endpoint.

**Acceptance criteria.**
- GET requests to the defined followers_synchronization path are processed
- POST, PUT, DELETE, or other methods to the followers_synchronization path return 404 or 405
- The endpoint is not accessible via the main web UI or REST API paths

**Implementation notes.** Verify that the route in config/routes.rb is correctly scoped under the ActivityPub namespace and that no other routes alias this controller action.

## R083

**Title.** Authentication of Follower Synchronization Requests

**Description.** The followers_synchronization endpoint must require requests to be signed with HTTP signatures.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11).

**Acceptance criteria.**
- Requests to the followers_synchronization endpoint without a valid HTTP signature are rejected.
- Requests with invalid HTTP signatures are rejected.

**Implementation notes.** (none)

## R084

**Title.** Ensure endpoint is not accessible via unauthenticated public routes

**Description.** The followers_synchronization endpoint must not be accessible via unauthenticated public routes or without the specific ActivityPub context. It should only be reachable through the ActivityPub namespace and require the specific authentication described in SR-001.

**Rationale.** The route is defined in config/routes.rb under the ActivityPub namespace (passage 17). The documentation emphasizes that this mechanism is for server-to-server communication (passage 10). Preventing access via other routes ensures that the endpoint is not exposed to general web traffic or unauthenticated users.

**Acceptance criteria.**
- The endpoint is only accessible via the /users/:username/followers_synchronization path within the ActivityPub namespace.
- Accessing the endpoint via any other route or without the ActivityPub context results in a 404 or 403 error.

**Implementation notes.** Verify that the route in config/routes.rb is correctly scoped and that no other routes alias this controller action. Ensure that the controller action checks for the ActivityPub request context.

## R085

**Title.** Require HTTP Signature authentication for followers_synchronization requests

**Description.** The followers_synchronization endpoint must reject any request that does not include a valid HTTP Signature. The signature must be verified against the public key of the requesting actor. Unsigned requests must be rejected with an appropriate HTTP error status.

**Rationale.** The documentation states that when a remote user attempts to GET the partial collection url, this request must be signed with HTTP signatures (passage 11). Secure mode requires all cross-server HTTP requests to be signed (passage 9).

**Acceptance criteria.**
- Requests without a Signature header are rejected with 401 or 403 status.
- Requests with an invalid or expired signature are rejected.
- Requests with a valid signature from a known remote actor are processed.

**Implementation notes.** Use the existing ActivityPub signature verification logic to validate the HTTP Signature header. Ensure the signature covers the necessary headers (e.g., host, date, digest) as per the HTTP Signature specification.

## R086

**Title.** Follower synchronization endpoint availability

**Description.** The system must provide a followers_synchronization resource accessible via GET.

**Rationale.** The routes configuration shows a resource :followers_synchronization with only [:show] (passage 16).

**Acceptance criteria.**
- The followers_synchronization endpoint is reachable via a GET request.

**Implementation notes.** (none)

## R087

**Title.** Follower synchronization endpoint availability

**Description.** The system must provide a followers_synchronization resource accessible via GET.

**Rationale.** The followers_synchronization resource is defined in the routes (passage 23).

**Acceptance criteria.**
- The followers_synchronization endpoint is reachable via a GET request.

**Implementation notes.** (none)
