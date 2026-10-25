\<#import "/templates/guide.adoc" as tmpl\> \<#import
"/templates/links.adoc" as links\>

\<@tmpl.guide title="Specifications implemented" priority=140
summary="List of specifications and standards implemented by
{project_name}."\>

This {section} presents a list of specifications and standards that
{project_name} currently implements. The standards are separated in
different sections and, in each one, a table is shown with the following
four columns:

- **Specification**: The standard or specification that {project_name}
  implements.

- **Status**: The current status of the implementation inside
  {project_name} (supported, preview, experimental,…). See
  \<@links.server id="features"/\> for more information.

- **Conformity**: Assurance of conformity of the implementation.

  - **Certified (version)**: The specification provides conformance
    tests that {project_name} executes periodically and for each new
    version. The version in brackets is the last version of
    {project_name} certified by the authority.

  - **Passed**: There are conformance tests provided by the authority
    that {project_name} passes, but no version is certified yet.

  - **Partial**: There are conformance tests but {project_name} is not
    yet fully passing them.

  - If this column is empty means that {project_name} does not pass any
    external conformance tests for the spec. Only common project
    integration tests are executed. Maybe the authority does not provide
    a conformance tests suite or {project_name} is not interested in
    passing them.

- **Comments**: A generic column that can contain details of the
  implementation or the status. For example parts that are not covered
  yet or specific behaviors out of the spec.

# OpenID Connect

<table>
<thead>
<tr>
<th><p>Specification</p></th>
<th><p>Statu</p></th>
<th><p><strong>Conformity</strong></p></th>
<th><p>Comments</p></th>
</tr>
</thead>
<tbody>
<tr>
<td><p><a
href="http://openid.net/specs/openid-connect-core-1_0.html">OpenID
Connect Core</a></p></td>
<td><p>Supporte</p></td>
<td><p>Certified (18.0.0)</p></td>
<td></td>
</tr>
<tr>
<td><p><a
href="https://openid.net/specs/openid-connect-discovery-1_0.html">OpenID
Connect Discovery</a></p></td>
<td><p>Supporte</p></td>
<td><p>Certified (18.0.0)</p></td>
<td></td>
</tr>
<tr>
<td><p><a
href="http://openid.net/specs/openid-connect-registration-1_0.html">OpenID
Connect Dynamic Client Registration</a></p></td>
<td><p>Supporte</p></td>
<td><p>Certified (18.0.0)</p></td>
<td></td>
</tr>
<tr>
<td><p><a
href="http://openid.net/specs/openid-connect-session-1_0.html">OpenID
Connect Session Management</a></p></td>
<td><p>Supporte</p></td>
<td><p>Certified (18.0.0)</p></td>
<td></td>
</tr>
<tr>
<td><p><a
href="https://openid.net/specs/openid-connect-rpinitiated-1_0.html">OpenID
Connect RP-Initiated Logout</a></p></td>
<td><p>Supporte</p></td>
<td><p>Certified (18.0.0)</p></td>
<td></td>
</tr>
<tr>
<td><p><a
href="http://openid.net/specs/openid-connect-backchannel-1_0.html">OpenID
Connect Back-Channel Logout</a></p></td>
<td><p>Supporte</p></td>
<td><p>Certified (18.0.0)</p></td>
<td></td>
</tr>
<tr>
<td><p><a
href="http://openid.net/specs/openid-connect-frontchannel-1_0.html">OpenID
Connect Front-Channel Logout</a></p></td>
<td><p>Supporte</p></td>
<td><p>Certified (18.0.0)</p></td>
<td></td>
</tr>
<tr>
<td><p><a
href="https://openid.net/specs/openid-client-initiated-backchannel-authentication-core-1_0.html">OpenID
Connect Client-Initiated Backchannel Authentication Flow</a></p></td>
<td><p>Supporte</p></td>
<td><p>Certified (18.0.0)</p></td>
<td></td>
</tr>
<tr>
<td><p><a
href="https://openid.net/specs/oauth-v2-multiple-response-types-1_0.html">OAuth
2.0 Multiple Response Type Encoding Practices</a></p></td>
<td><p>Supporte</p></td>
<td><p>Certified (18.0.0)</p></td>
<td></td>
</tr>
<tr>
<td><p><a
href="https://openid.net/specs/oauth-v2-form-post-response-mode-1_0.html">OAuth
2.0 Form Post Response Mode</a></p></td>
<td><p>Supporte</p></td>
<td><p>Certified (18.0.0)</p></td>
<td></td>
</tr>
<tr>
<td><p><a
href="https://openid.net/specs/openid-connect-prompt-create-1_0.html">Initiating
User Registration via OpenID Connect 1.0</a></p></td>
<td><p>Supporte</p></td>
<td></td>
<td></td>
</tr>
</tbody><tfoot>
<tr>
<td><p><a
href="https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0-16.html">OpenID
for Verifiable Credential Issuance</a> (OID4VCI)</p></td>
<td><p>Experimenta</p></td>
<td><pre><code></code></pre></td>
<td></td>
</tr>
</tfoot>
&#10;</table>

# OAuth

| Specification | Statu | **Conformity** | Comments |
|----|----|----|----|
| [The OAuth 2.0 Authorization Framework (RFC 6749)](https://datatracker.ietf.org/doc/html/rfc6749) | Supporte |  |  |
| [The OAuth 2.1 Authorization Framework](https://www.ietf.org/archive/id/draft-ietf-oauth-v2-1-13.html) (Draft) | Supporte |  |  |
| [The OAuth 2.0 Authorization Framework: Bearer Token Usage (RFC 6750)](https://tools.ietf.org/html/rfc6750) | Supporte |  |  |
| [OAuth 2.0 Token Introspection (RFC 7662)](https://tools.ietf.org/html/rfc7662) | Supporte |  |  |
| [OAuth 2.0 Token Revocation (RFC 7009)](https://tools.ietf.org/html/rfc7009) | Supporte |  |  |
| [Proof Key for Code Exchange by OAuth Public Clients (RFC 7636)](https://datatracker.ietf.org/doc/html/rfc7636) | Supporte |  |  |
| [OAuth 2.0 Dynamic Client Registration Protocol (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591) | Supporte |  |  |
| [OAuth 2.0 Dynamic Client Registration Management Protocol (RFC 7592)](https://datatracker.ietf.org/doc/html/rfc7592) | Supporte |  |  |
| [OAuth 2.0 Mutual-TLS Client Authentication and Certificate-Bound Access Tokens (RFC 8705)](https://datatracker.ietf.org/doc/html/rfc8705) | Supporte |  |  |
| [OAuth 2.0 Pushed Authorization Requests (RFC 9126)](https://datatracker.ietf.org/doc/html/rfc9126) | Supporte |  |  |
| [Assertion Framework for OAuth 2.0 Client Authentication and Authorization Grants (RFC 7521)](https://datatracker.ietf.org/doc/html/rfc7521) | Supporte |  |  |
| [JSON Web Token (JWT) Profile for OAuth 2.0 Client Authentication and Authorization Grants (RFC 7523)](https://datatracker.ietf.org/doc/html/rfc7523) | Supporte |  |  |
| [OAuth 2.0 Authorization Server Metadata (RFC 8414)](https://datatracker.ietf.org/doc/html/rfc8414) | Supporte |  |  |
| [OAuth 2.0 Device Authorization Grant (RFC 8628)](https://datatracker.ietf.org/doc/html/rfc8628) | Supporte |  |  |
| [OAuth 2.0 Token Exchange (RFC 8693)](https://datatracker.ietf.org/doc/html/rfc8693) | Supported (see comments) |  | Token exchange V2 only supports the internal to internal use-case, so the specification is only partially supported now. See \<@links.securingapps id="token-exchange" /\> for more information. |
| [The OAuth 2.0 Authorization Framework: JWT-Secured Authorization Request (JAR) (RFC 9101)](https://datatracker.ietf.org/doc/html/rfc9101) | Supporte |  |  |
| [OAuth 2.0 Authorization Server Issuer Identification (RFC 9207)](https://datatracker.ietf.org/doc/html/rfc9207) | Supporte |  |  |
| [OAuth 2.0 Demonstrating Proof of Possession (DPoP) (RFC 9449)](https://datatracker.ietf.org/doc/html/rfc9449) | Preview |  |  |

# Financial-grade API (FAPI)

| Specification | Statu | **Conformity** | Comments |
|----|----|----|----|
| [Financial-grade API Security Profile 1.0 - Part 1: Baseline](https://openid.net/specs/openid-financial-api-part-1-1_0-final.html) | Supporte | Certified (15.0.2) |  |
| [Financial-grade API Security Profile 1.0 - Part 2: Advanced](https://openid.net/specs/openid-financial-api-part-2-1_0.html) | Supporte | Certified (15.0.2) |  |
| [Financial-grade API: JWT Secured Authorization Response Mode for OAuth 2.0 (JARM)](https://openid.net/specs/oauth-v2-jarm.html) | Supporte | Certified (15.0.2) |  |
| [Financial-grade API: Client Initiated Backchannel Authentication Profile](https://openid.net/specs/openid-financial-api-ciba.html) (Draft) | Supporte | Certified (15.0.2) |  |
| [FAPI 2.0 Security Profile](https://openid.net/specs/fapi-security-profile-2_0-final.html) | Supporte | Passe |  |
| [FAPI 2.0 Message Signing](https://openid.net/specs/fapi-message-signing-2_0-final.html) | Supporte | Passe |  |

# Security Assertion Markup Language (SAML)

| Specification | Statu | **Conformity** | Comments |
|----|----|----|----|
| [Security Assertion Markup Language (SAML) v2.0](https://www.oasis-open.org/standard/saml/) | Supporte |  | This standard covers multiple bindings and contexts. {project_name} implements a full range of them but there are missing parts for sure. |

# User Managed Access (UMA)

| Specification | Statu | **Conformity** | Comments |
|----|----|----|----|
| [User-Managed Access (UMA) 2.0 Grant for OAuth 2.0 Authorization](https://docs.kantarainitiative.org/uma/wg/rec-oauth-uma-grant-2.0.html) | Supporte |  |  |
| [Federated Authorization for User-Managed Access (UMA) 2.0](https://docs.kantarainitiative.org/uma/wg/rec-oauth-uma-federated-authz-2.0.html) | Supporte |  |  |

# JSON Web

| Specification | Statu | **Conformity** | Comments |
|----|----|----|----|
| [JSON Web Signature (JWS) (RFC 7515)](https://datatracker.ietf.org/doc/html/rfc7515) | Supporte |  |  |
| [JSON Web Encryption (JWE) (RFC 7516)](https://datatracker.ietf.org/doc/html/rfc7516) | Supporte |  |  |
| [JSON Web Key (JWK) (RFC 7517)](https://datatracker.ietf.org/doc/html/rfc7517) | Supporte |  |  |
| [JSON Web Algorithms (JWA) (RFC 7518)](https://datatracker.ietf.org/doc/html/rfc7518) | Supporte |  |  |
| [JSON Web Token (RFC 7519)](https://tools.ietf.org/html/rfc7519) | Supporte |  |  |
| [CFRG Elliptic Curve Diffie-Hellman (ECDH) and Signatures in JSON Object Signing and Encryption (JOSE) (RFC 8037)](https://www.rfc-editor.org/rfc/rfc8037.html) | Supporte |  |  |

# Misc

| Specification | Statu | **Conformity** | Comments |
|----|----|----|----|
| [Security Requirements for Cryptographic Modules (FIPS 140-2)](https://csrc.nist.gov/pubs/fips/140-2/upd2/final) | Supporte | Certifie | {project_name} uses [Bouncy Castle (BC)](https://www.bouncycastle.org) FIPS libraries to provide FIPS 140-2. BC is indeed a certified FIPS 140-3 implementation, but also needs a certified stack (Operative system and Java VM). See \<@links.server id="fips" /\> for more information. |
| [Web Authentication: An API for accessing Public Key Credentials Level 2](https://www.w3.org/TR/webauthn-2/) | Supporte |  | This specification has conformance tests but {project_name} is not using them. {project_name} acts as a WebAuthn’s Relying Party (RP) for this specification. |

\</@tmpl.guide\>
