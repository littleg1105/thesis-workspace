# Story check: Keycloak and Bitwarden (Study 2)

*Made by `final_week/tools/make_story_checklist.py` on 14 November 2026. It shows only inputs: the stories, the fact sheets and the documentation. It shows no result.*

*Documentation check completed by Codex and audited/expanded by Gemini 4 Argon (High) on 14 November 2026 at George's request. This is an AI-assisted review of the frozen inputs, with primary external sources used for clarification; it is not an independent human review.*

## What to do

For each of the 10 stories:

1. Read the story and its acceptance criteria.
2. Look at the identifier table. An identifier must be a name that the documentation uses for this story. The table shows the lines where a script found it. Open a line if you have a doubt.
3. Read each fact. The table shows the best matching documentation lines. Decide if the documentation says what the fact says.
4. Write each error as one line in the block **Your corrections**. If the story is correct, leave the word `none`.
5. Change `Checked: no` to `Checked: yes`.

Rules:

- Do not edit the two `stories.json` files. They are the scoring key of a study that is complete.
- Do not open the `results` folders or the old `review` folder.
- The script only matches text. It does not understand the text. The decision is yours.
- Stop after 15 minutes for one story. Write what is open and continue.

The types of error to look for:

| Code | Error | Example of a correction line |
|---|---|---|
| E1 | An identifier is not in the documentation, or it is not a name of this project. | `E1 identifier foo-bar: not in the documents` |
| E2 | An identifier is a standard name that a model knows without the documents (it must be a generic term). | `E2 identifier TOTP: generic, not specific to the project` |
| E3 | A generic term is a name of this project (it must be an identifier). | `E3 generic term kc.sh: specific to Keycloak` |
| E4 | A fact says something that the documentation does not say, or says the opposite. | `E4 fact 6: the documents say port 8080 only for HTTP` |
| E5 | The story text or a criterion contains an identifier, so the model gets the answer for free. | `E5 criterion 2 contains hostname-strict` |
| E6 | The story does not need the documentation: a good answer is possible without it. | `E6 story is generic` |

## What the script flagged

Look at these lines first. A flag is not always an error.

- KC-S2-002: identifier `kcadm` has 0 lines in the source files (but it is in 3 other files)
- KC-S2-003: identifier `--vault=keycloak` has 0 lines in the source files and 0 lines in all other files


---

# Project: keycloak (70 documentation files in `extracted_docs_md/keycloak`)


---

## KC-S2-001: Run Keycloak behind a TLS-terminating reverse proxy

Source files: [server-reverseproxy.md](../../extracted_docs_md/keycloak/server-reverseproxy.md) (374 lines), [server-hostname.md](../../extracted_docs_md/keycloak/server-hostname.md) (338 lines)

**Story.** As a platform engineer, I want to run Keycloak behind our Nginx reverse proxy that terminates TLS, so that users reach single sign-on at https://sso.example.com while Keycloak itself listens on plain HTTP inside the cluster.

**Acceptance criteria.**

1. Keycloak reads client address, scheme and host from the proxy's forwarding headers only in the documented mode for our proxy
2. Only our proxy's addresses are allowed to supply those headers; headers from any other source are ignored
3. Issuer URLs, discovery documents and password-reset links always use the fixed public hostname, never a value taken from a request header
4. The management port with health and metrics endpoints is not reachable through the proxy
5. The admin console is served on a separate administrative hostname

### Identifiers (9)

| # | Identifier | Lines in the source files | Other documentation files with it | In the story text |
|---|---|---|---|---|
| 1 | `proxy-headers` | server-reverseproxy.md: [42](../../extracted_docs_md/keycloak/server-reverseproxy.md#L42), [57](../../extracted_docs_md/keycloak/server-reverseproxy.md#L57), [63](../../extracted_docs_md/keycloak/server-reverseproxy.md#L63), [230](../../extracted_docs_md/keycloak/server-reverseproxy.md#L230), [239](../../extracted_docs_md/keycloak/server-reverseproxy.md#L239); server-hostname.md: [94](../../extracted_docs_md/keycloak/server-hostname.md#L94), [110](../../extracted_docs_md/keycloak/server-hostname.md#L110), [119](../../extracted_docs_md/keycloak/server-hostname.md#L119), [123](../../extracted_docs_md/keycloak/server-hostname.md#L123), [132](../../extracted_docs_md/keycloak/server-hostname.md#L132) +1 | 0 | no |
| 2 | `xforwarded` | server-reverseproxy.md: [51](../../extracted_docs_md/keycloak/server-reverseproxy.md#L51), [66](../../extracted_docs_md/keycloak/server-reverseproxy.md#L66), [70](../../extracted_docs_md/keycloak/server-reverseproxy.md#L70), [81](../../extracted_docs_md/keycloak/server-reverseproxy.md#L81); server-hostname.md: [98](../../extracted_docs_md/keycloak/server-hostname.md#L98), [124](../../extracted_docs_md/keycloak/server-hostname.md#L124), [137](../../extracted_docs_md/keycloak/server-hostname.md#L137) | 0 | no |
| 3 | `proxy-trusted-addresses` | server-reverseproxy.md: [224](../../extracted_docs_md/keycloak/server-reverseproxy.md#L224), [231](../../extracted_docs_md/keycloak/server-reverseproxy.md#L231) | 0 | no |
| 4 | `hostname-strict` | server-hostname.md: [110](../../extracted_docs_md/keycloak/server-hostname.md#L110), [285](../../extracted_docs_md/keycloak/server-hostname.md#L285), [288](../../extracted_docs_md/keycloak/server-hostname.md#L288), [294](../../extracted_docs_md/keycloak/server-hostname.md#L294), [306](../../extracted_docs_md/keycloak/server-hostname.md#L306) | 0 | no |
| 5 | `http-enabled` | server-reverseproxy.md: [18](../../extracted_docs_md/keycloak/server-reverseproxy.md#L18), [86](../../extracted_docs_md/keycloak/server-reverseproxy.md#L86); server-hostname.md: [84](../../extracted_docs_md/keycloak/server-hostname.md#L84) | 2 | no |
| 6 | `proxy-protocol-enabled` | server-reverseproxy.md: [235](../../extracted_docs_md/keycloak/server-reverseproxy.md#L235), [246](../../extracted_docs_md/keycloak/server-reverseproxy.md#L246) | 0 | no |
| 7 | `hostname-backchannel-dynamic` | server-hostname.md: [67](../../extracted_docs_md/keycloak/server-hostname.md#L67), [229](../../extracted_docs_md/keycloak/server-hostname.md#L229), [235](../../extracted_docs_md/keycloak/server-hostname.md#L235), [292](../../extracted_docs_md/keycloak/server-hostname.md#L292), [301](../../extracted_docs_md/keycloak/server-hostname.md#L301) | 0 | no |
| 8 | `hostname-admin` | server-reverseproxy.md: [7](../../extracted_docs_md/keycloak/server-reverseproxy.md#L7); server-hostname.md: [52](../../extracted_docs_md/keycloak/server-hostname.md#L52), [149](../../extracted_docs_md/keycloak/server-hostname.md#L149), [169](../../extracted_docs_md/keycloak/server-hostname.md#L169), [174](../../extracted_docs_md/keycloak/server-hostname.md#L174), [249](../../extracted_docs_md/keycloak/server-hostname.md#L249) +4 | 0 | no |
| 9 | `hostname-debug` | server-hostname.md: [321](../../extracted_docs_md/keycloak/server-hostname.md#L321), [326](../../extracted_docs_md/keycloak/server-hostname.md#L326), [332](../../extracted_docs_md/keycloak/server-hostname.md#L332) | 0 | no |

### Generic terms (9)

These are standard names. They do not count in the automated score.

| # | Term | Lines in the source files |
|---|---|---|
| 1 | `X-Forwarded-For` | server-reverseproxy.md: [52](../../extracted_docs_md/keycloak/server-reverseproxy.md#L52), [74](../../extracted_docs_md/keycloak/server-reverseproxy.md#L74) |
| 2 | `X-Forwarded-Proto` | server-reverseproxy.md: [52](../../extracted_docs_md/keycloak/server-reverseproxy.md#L52) |
| 3 | `X-Forwarded-Host` | server-reverseproxy.md: [52](../../extracted_docs_md/keycloak/server-reverseproxy.md#L52), [82](../../extracted_docs_md/keycloak/server-reverseproxy.md#L82) |
| 4 | `X-Forwarded-Port` | server-reverseproxy.md: [53](../../extracted_docs_md/keycloak/server-reverseproxy.md#L53), [81](../../extracted_docs_md/keycloak/server-reverseproxy.md#L81) |
| 5 | `Forwarded` | server-reverseproxy.md: [48](../../extracted_docs_md/keycloak/server-reverseproxy.md#L48), [51](../../extracted_docs_md/keycloak/server-reverseproxy.md#L51), [52](../../extracted_docs_md/keycloak/server-reverseproxy.md#L52) +6; server-hostname.md: [99](../../extracted_docs_md/keycloak/server-hostname.md#L99), [100](../../extracted_docs_md/keycloak/server-hostname.md#L100), [106](../../extracted_docs_md/keycloak/server-hostname.md#L106) +4 |
| 6 | `RFC 7239` | 0 lines |
| 7 | `8443` | server-reverseproxy.md: [17](../../extracted_docs_md/keycloak/server-reverseproxy.md#L17), [24](../../extracted_docs_md/keycloak/server-reverseproxy.md#L24), [32](../../extracted_docs_md/keycloak/server-reverseproxy.md#L32); server-hostname.md: [40](../../extracted_docs_md/keycloak/server-hostname.md#L40), [150](../../extracted_docs_md/keycloak/server-hostname.md#L150), [155](../../extracted_docs_md/keycloak/server-hostname.md#L155) +2 |
| 8 | `8080` | server-reverseproxy.md: [17](../../extracted_docs_md/keycloak/server-reverseproxy.md#L17), [24](../../extracted_docs_md/keycloak/server-reverseproxy.md#L24), [32](../../extracted_docs_md/keycloak/server-reverseproxy.md#L32); server-hostname.md: [89](../../extracted_docs_md/keycloak/server-hostname.md#L89), [326](../../extracted_docs_md/keycloak/server-hostname.md#L326) |
| 9 | `9000` | server-reverseproxy.md: [22](../../extracted_docs_md/keycloak/server-reverseproxy.md#L22), [28](../../extracted_docs_md/keycloak/server-reverseproxy.md#L28), [35](../../extracted_docs_md/keycloak/server-reverseproxy.md#L35) |

### Facts (11)

**Fact 1.** proxy-headers accepts 'forwarded' (RFC 7239 Forwarded header) or 'xforwarded' (X-Forwarded-* headers); by default no proxy headers are parsed

- [server-hostname.md:123](../../extracted_docs_md/keycloak/server-hostname.md#L123): "\<@kc.start parameters="--hostname my.keycloak.org --proxy-headers xforwarded"/\>"
- [server-hostname.md:136](../../extracted_docs_md/keycloak/server-hostname.md#L136): "\<@kc.start parameters="--hostname <https://my.keycloak.org> --proxy-headers xforwarded"/\>"
- [server-reverseproxy.md:49](../../extracted_docs_md/keycloak/server-reverseproxy.md#L49): "7239](https://www.rfc-editor.org/rfc/rfc7239.html). - `xforwarded` enables parsing of non-standard `X-Forwarded-*` headers,"

**Fact 2.** Without proxy-headers set, requests through a non-passthrough proxy fail origin checks with 403 Forbidden

- [server-hostname.md:93](../../extracted_docs_md/keycloak/server-hostname.md#L93): "When a proxy is forwarding http or reencrypted TLS requests, the `proxy-headers` option should be set. Depending on the hostname settings, some or all of the URL, may be dynamically determined."
- [server-hostname.md:132](../../extracted_docs_md/keycloak/server-hostname.md#L132): "The `proxy-headers` is still relevant even when the `hostname` is set to a full URL as the headers are used to determine the origin of the request. For example:"
- [server-reverseproxy.md:57](../../extracted_docs_md/keycloak/server-reverseproxy.md#L57): "> passthrough and do not set the `proxy-headers` option, then by default > you will see 403 Forbidden responses to requests via the proxy that > perform origin checking."

**Fact 3.** Do not use forwarded/xforwarded with HTTPS passthrough; the proxy must set and overwrite the headers, otherwise rogue clients can spoof the client address

- [server-hostname.md:98](../../extracted_docs_md/keycloak/server-hostname.md#L98): "> If either `forwarded` or `xforwarded` is selected, make sure your > reverse proxy properly sets and overwrites the `Forwarded` or > `X-Forwarded-*` headers respectively. To set these headers, consult"
- [server-reverseproxy.md:65](../../extracted_docs_md/keycloak/server-reverseproxy.md#L65): "> [!WARNING] > If either `forwarded` or `xforwarded` is selected, make sure your > reverse proxy properly sets and overwrites the `Forwarded` or"
- [server-reverseproxy.md:68](../../extracted_docs_md/keycloak/server-reverseproxy.md#L68): "> `X-Forwarded-*` headers respectively. To set these headers, consult > the documentation for your reverse proxy. Do not use `forwarded` or > `xforwarded` with https passthrough. Misconfiguration will leave"

**Fact 4.** proxy-trusted-addresses is a comma-separated list of IPs or CIDRs from which proxy headers are accepted

- [server-hostname.md:132](../../extracted_docs_md/keycloak/server-hostname.md#L132): "The `proxy-headers` is still relevant even when the `hostname` is set to a full URL as the headers are used to determine the origin of the request. For example:"
- [server-reverseproxy.md:223](../../extracted_docs_md/keycloak/server-reverseproxy.md#L223): "To ensure that proxy headers are used only from proxies you trust, set the `proxy-trusted-addresses` option to a comma separated list of IP addresses (IPv4 or IPv6) or Classless Inter-Domain Routing (CIDR)"
- [server-reverseproxy.md:230](../../extracted_docs_md/keycloak/server-reverseproxy.md#L230): "\<@kc.start parameters="--proxy-headers forwarded --proxy-trusted-addresses=192.168.0.32,127.0.0.0/8"/\>"

**Fact 5.** With xforwarded, X-Forwarded-Port takes precedence over any port in X-Forwarded-Host

- [server-hostname.md:97](../../extracted_docs_md/keycloak/server-hostname.md#L97): "> [!WARNING] > If either `forwarded` or `xforwarded` is selected, make sure your > reverse proxy properly sets and overwrites the `Forwarded` or"
- [server-reverseproxy.md:51](../../extracted_docs_md/keycloak/server-reverseproxy.md#L51): "- `xforwarded` enables parsing of non-standard `X-Forwarded-*` headers, such as `X-Forwarded-For`, `X-Forwarded-Proto`, `X-Forwarded-Host`, and `X-Forwarded-Port`."
- [server-reverseproxy.md:80](../../extracted_docs_md/keycloak/server-reverseproxy.md#L80): "> [!NOTE] > When using the `xforwarded` setting, the `X-Forwarded-Port` takes > precedence over any port included in the `X-Forwarded-Host`."

**Fact 6.** Edge TLS termination requires http-enabled=true; Keycloak then serves on 8080 instead of 8443

- [server-hostname.md:83](../../extracted_docs_md/keycloak/server-hostname.md#L83): "\<@kc.start parameters="--hostname <https://my.keycloak.org> --http-enabled true"/\>"
- [server-reverseproxy.md:17](../../extracted_docs_md/keycloak/server-reverseproxy.md#L17): "- `8443` (`8080` when you enable HTTP explicitly by `--http-enabled=true`)"
- [server-reverseproxy.md:84](../../extracted_docs_md/keycloak/server-reverseproxy.md#L84): "> [!NOTE] > If the TLS connection is terminated at the reverse proxy (edge > termination), enabling HTTP through the `http-enabled` setting is"

**Fact 7.** Only port 8443 (or 8080) is proxied; port 9000 carries management, health and metrics and must not be exposed

- [server-reverseproxy.md:15](../../extracted_docs_md/keycloak/server-reverseproxy.md#L15): "{project_name} runs on the following ports by default: - `8443` (`8080` when you enable HTTP explicitly by"
- [server-reverseproxy.md:22](../../extracted_docs_md/keycloak/server-reverseproxy.md#L22): "- `9000` The port `8443` (or `8080` if HTTP is enabled) is used for the Admin UI,"
- [server-reverseproxy.md:30](../../extracted_docs_md/keycloak/server-reverseproxy.md#L30): "id="management-interface"/\> {section}. You only need to proxy port `8443` (or `8080`) even when you use"

**Fact 8.** In production either --hostname or --hostname-strict=false must be set explicitly; a fixed hostname prevents tokens being issued by a fraudulent issuer

- [server-hostname.md:108](../../extracted_docs_md/keycloak/server-hostname.md#L108): "accommodate this. You simply need to initiate the server as follows: \<@kc.start parameters="--hostname-strict false --proxy-headers"
- [server-hostname.md:284](../../extracted_docs_md/keycloak/server-hostname.md#L284): "- In production profile (`kc.sh\|bat` `start`), either `--hostname` or `--hostname-strict` `false` must be explicitly configured."
- [server-hostname.md:292](../../extracted_docs_md/keycloak/server-hostname.md#L292): "- `hostname-backchannel-dynamic` must be set to false. - `hostname-strict` must be set to false."

**Fact 9.** hostname-admin exposes the admin console on a separate host and requires hostname to be a full URL

- [server-hostname.md:50](../../extracted_docs_md/keycloak/server-hostname.md#L50): "Similarly, your reverse proxy might expose {project_name} at a different context path. It is possible to configure {project_name} to reflect that via the `hostname` and `hostname-admin` options. See the following"
- [server-hostname.md:172](../../extracted_docs_md/keycloak/server-hostname.md#L172): "> Administration REST API, you need to do it on the reverse proxy level. > Administration Console implicitly accesses the API using the URL as > specified by the `hostname-admin` option."
- [server-hostname.md:280](../../extracted_docs_md/keycloak/server-hostname.md#L280): "- `hostname` URL and `hostname-admin` URL are verified that full URL is used, incl. scheme and hostname. Port is validated only if present, otherwise default port for given protocol is assumed (80 or 443)."

**Fact 10.** proxy-protocol-enabled cannot be combined with proxy-headers

- [server-hostname.md:93](../../extracted_docs_md/keycloak/server-hostname.md#L93): "When a proxy is forwarding http or reencrypted TLS requests, the `proxy-headers` option should be set. Depending on the hostname settings, some or all of the URL, may be dynamically determined."
- [server-hostname.md:108](../../extracted_docs_md/keycloak/server-hostname.md#L108): "accommodate this. You simply need to initiate the server as follows: \<@kc.start parameters="--hostname-strict false --proxy-headers"
- [server-reverseproxy.md:237](../../extracted_docs_md/keycloak/server-reverseproxy.md#L237): "When set to true, the remote address returned will be the one from the actual connecting client. The value cannot be `true` when using the `proxy-headers` option."

**Fact 11.** hostname-debug is disabled by default and exposes /realms/<realm>/hostname-debug when enabled

- [server-hostname.md:319](../../extracted_docs_md/keycloak/server-hostname.md#L319): "</div> \<@kc.start parameters="--hostname=mykeycloak --hostname-debug=true"/\>"
- [server-hostname.md:325](../../extracted_docs_md/keycloak/server-hostname.md#L325): "After {project_name} starts properly, open your browser and go to: [`http://mykeycloak:8080/realms/<your-realm`](http://mykeycloak:8080/realms/<your-realm)`>/hostname-debug`"
- [server-hostname.md:330](../../extracted_docs_md/keycloak/server-hostname.md#L330): "<div class="title"> By default, this endpoint is disabled (`--hostname-debug=false`)"

### Your corrections for KC-S2-001

- none

Checked: yes


---

## KC-S2-002: Bootstrap and recover the initial admin account non-interactively

Source files: [server-bootstrap-admin-recovery.md](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md) (190 lines)

**Story.** As an operator, I want our CI pipeline to create the first administrator of a new Keycloak deployment without interactive prompts, and I want a documented way to regain admin access later if the admin account is lost or locked behind an OTP we can no longer complete.

**Acceptance criteria.**

1. Bootstrap credentials are supplied through environment variables, never as plain command-line text
2. The bootstrap account is marked as temporary and is removed once a permanent administrator exists
3. The pipeline can run fully unattended
4. Lost admin access can be recovered with a service account rather than a human user
5. An OTP credential blocking an admin can be removed through the documented admin API steps

### Identifiers (11)

| # | Identifier | Lines in the source files | Other documentation files with it | In the story text |
|---|---|---|---|---|
| 1 | `bootstrap-admin-username` | server-bootstrap-admin-recovery.md: [31](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L31) | 0 | no |
| 2 | `bootstrap-admin-password` | server-bootstrap-admin-recovery.md: [32](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L32) | 0 | no |
| 3 | `bootstrap-admin-client-id` | server-bootstrap-admin-recovery.md: [34](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L34) | 0 | no |
| 4 | `bootstrap-admin-client-secret` | server-bootstrap-admin-recovery.md: [35](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L35) | 0 | no |
| 5 | `bootstrap-admin` | server-bootstrap-admin-recovery.md: [31](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L31), [32](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L32), [34](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L34), [35](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L35), [49](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L49) +3 | 1 | no |
| 6 | `--password:env` | server-bootstrap-admin-recovery.md: [89](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L89), [167](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L167), [181](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L181) | 0 | no |
| 7 | `--client-secret:env` | server-bootstrap-admin-recovery.md: [116](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L116), [188](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L188) | 0 | no |
| 8 | `--no-prompt` | server-bootstrap-admin-recovery.md: [155](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L155), [158](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L158), [164](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L164), [168](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L168) | 0 | no |
| 9 | `temp-admin` | server-bootstrap-admin-recovery.md: [150](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L150), [184](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L184) | 0 | no |
| 10 | `kcadm` | **0 lines** | 3 | no |
| 11 | `--optimized` | server-bootstrap-admin-recovery.md: [62](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L62), [68](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L68) | 6 | no |

### Generic terms (3)

These are standard names. They do not count in the automated score.

| # | Term | Lines in the source files |
|---|---|---|
| 1 | `OTP` | server-bootstrap-admin-recovery.md: [123](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L123), [133](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L133), [142](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L142) |
| 2 | `master realm` | server-bootstrap-admin-recovery.md: [43](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L43), [44](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L44), [52](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L52) |
| 3 | `credentialId` | server-bootstrap-admin-recovery.md: [133](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L133), [144](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L144) |

### Facts (8)

**Fact 1.** The bootstrapped admin is temporary: a console banner, labels and log messages mark it, and it must be removed manually once permanent access exists

- [server-bootstrap-admin-recovery.md:5](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L5): "\<@tmpl.guide title="Bootstrapping and recovering an admin account" summary="Bootstrap {project_name} and recover access by creating a temporary admin account."\>"
- [server-bootstrap-admin-recovery.md:14](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L14): "permanent and more secure admin access. After that, the account needs to be removed manually. Various UI/UX elements, such as the Administration Console warning banner, labels, and log messages, will indicate to a"
- [server-bootstrap-admin-recovery.md:21](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L21): "{project_name} `start` and `start-dev` commands support options for bootstrapping both temporary admin users and admin service accounts. These options are standard configuration options, so they can be"

**Fact 2.** start/start-dev accept --bootstrap-admin-username/--bootstrap-admin-password (user) and --bootstrap-admin-client-id/--bootstrap-admin-client-secret (service account); these only apply on the very first start when the master realm does not exist yet

- [server-bootstrap-admin-recovery.md:31](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L31): "\<@kc.start parameters="--bootstrap-admin-username tmpadm --bootstrap-admin-password pass"/\>"
- [server-bootstrap-admin-recovery.md:34](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L34): "\<@kc.startdev parameters="--bootstrap-admin-client-id tmpadm --bootstrap-admin-client-secret secret"/\>"
- [server-bootstrap-admin-recovery.md:52](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L52): "trigger the creation of the initial master realm, and as a result, the startup options to bootstrap the admin user and service account will be ignored later when the server is started for the first time."

**Fact 3.** The dedicated 'kc.sh bootstrap-admin user|service' command works even before first start; all nodes must be stopped first and it should be run with the same options (e.g. db) as the server

- [server-bootstrap-admin-recovery.md:49](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L49): "The `bootstrap-admin` command can be executed even before the first-ever start of {project_name}. Bear in mind that all the {project_name} nodes need to be stopped prior to using this command. Its execution will"
- [server-bootstrap-admin-recovery.md:68](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L68): "> if you do not use `--optimized` keep in mind that an `bootstrap-admin` > command may implicitly create or update an optimized build for you - > if you are running the command from the same machine as a server"
- [server-bootstrap-admin-recovery.md:177](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L177): "For the `bootstrap-admin` `user` command, both username and password can be optionally set as environment variables:"

**Fact 4.** Secrets come from environment variables via --password:env VAR and --client-secret:env VAR; --username:env and --client-id:env are also supported

- [server-bootstrap-admin-recovery.md:87](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L87): "Alternatively, the parameters can be directly specified in the command: \<@kc.bootstrapadmin parameters="user --username tmpadm --password:env"
- [server-bootstrap-admin-recovery.md:115](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L115): "\<@kc.bootstrapadmin parameters="service --client-id tmpclient --client-secret:env=SECRET_VAR"/\>"
- [server-bootstrap-admin-recovery.md:165](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L165): "should be omitted. For example: \<@kc.bootstrapadmin parameters="user --password:env PASS_VAR"

**Fact 5.** --no-prompt disables interactive prompting; the command fails if a required value is missing

- [server-bootstrap-admin-recovery.md:153](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L153): "# Disable the parameters prompt To disable the prompt for the parameters, the `--no-prompt` parameter"
- [server-bootstrap-admin-recovery.md:158](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L158): "\<@kc.bootstrapadmin parameters="user --username tmpadm --no-prompt"/\> If no corresponding environment variable is set, the command will fail"
- [server-bootstrap-admin-recovery.md:162](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L162): "missing. The `--no-prompt` parameter can be useful if the username or client ID"

**Fact 6.** Username and client ID default to temp-admin

- [server-bootstrap-admin-recovery.md:149](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L149): "For both the startup and dedicated command scenarios, the username and client ID are optional and default to `temp-admin` for both the user and service account, respectively."
- [server-bootstrap-admin-recovery.md:183](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L183): "For the `bootstrap-admin` `service` command, the client ID is optional and defaults to `temp-admin`, while the client secret is required to be set as an environment variable:"

**Fact 7.** To recover a realm protected by OTP/passwordless, create a temporary admin service account, authenticate with 'kcadm.sh config credentials --realm master --client <service account> --secret <secret>', list the user's credentials to find the OTP credentialId, then delete users/{userId}/credentials/{credentialId}

- [server-bootstrap-admin-recovery.md:123](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L123): "Passwordless, OTP, or other advanced authentication methods can be enforced for a realm with lost admin access. In such a case, the admin service account needs to be created to recover lost admin access to the"
- [server-bootstrap-admin-recovery.md:131](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L131): "\<service_account_client_name\> --secret \<service_account_secret\>"/\> Next, retrieve the `credentialId`. For this example, the OTP credential"
- [server-bootstrap-admin-recovery.md:142](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L142): "authentication method (in our case, OTP): \<@kc.admin parameters="delete users/{userId}/credentials/{credentialId}"

**Fact 8.** With an optimized build use --optimized so the bootstrap command skips the build check and only runtime options are passed

- [server-bootstrap-admin-recovery.md:21](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L21): "{project_name} `start` and `start-dev` commands support options for bootstrapping both temporary admin users and admin service accounts. These options are standard configuration options, so they can be"
- [server-bootstrap-admin-recovery.md:62](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L62): "use the command line option `--optimized` to have {project_name} skip the build check for a faster startup time. When doing this, remove the build time options from the command line and keep only the runtime"
- [server-bootstrap-admin-recovery.md:68](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L68): "> if you do not use `--optimized` keep in mind that an `bootstrap-admin` > command may implicitly create or update an optimized build for you - > if you are running the command from the same machine as a server"

### Your corrections for KC-S2-002

- E1 identifier `kcadm`: has 0 lines in `server-bootstrap-admin-recovery.md` because the source file leaves the FreeMarker macro `<@kc.admin parameters="..."/>` unexpanded at lines 129, 138 and 144 (`kcadm` only appears in 3 other Keycloak docs: `server-directory-structure.md`, `server-configuration.md`, `server-fips.md`) ([server-bootstrap-admin-recovery.md:129](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L129)).
- E3 generic term `master realm`: this denotes Keycloak's specifically named administrative realm `master`, not a protocol-standard term; classify it as project-specific ([server-bootstrap-admin-recovery.md:41](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L41); [official definition](https://www.keycloak.org/docs/latest/server_admin/index.html#the-master-realm)).
- E4 fact 7: `server-bootstrap-admin-recovery.md` writes the recovery commands with the unexpanded macro `<@kc.admin parameters="config credentials --server <http://localhost:8080> --realm master --client <service_account_client_name> --secret <service_account_secret>"/>` rather than the literal string `kcadm.sh` ([server-bootstrap-admin-recovery.md:129](../../extracted_docs_md/keycloak/server-bootstrap-admin-recovery.md#L129)).

Checked: yes


---

## KC-S2-003: Keep the LDAP bind password out of the realm configuration

Source files: [server-vault.md](../../extracted_docs_md/keycloak/server-vault.md) (155 lines)

**Story.** As a realm administrator, I want the LDAP bind credential used by user federation to come from a secret store rather than being typed into the admin console, so that it never sits in plaintext inside the realm configuration or its exports.

**Acceptance criteria.**

1. The admin console field references the secret by a placeholder instead of the value
2. Secrets can be supplied as mounted files on Kubernetes or from a Java keystore
3. Secrets are scoped per realm following the documented naming convention
4. Realm and secret names containing underscores resolve correctly
5. The same mechanism covers the SMTP password and identity-provider client secrets

### Identifiers (11)

| # | Identifier | Lines in the source files | Other documentation files with it | In the story text |
|---|---|---|---|---|
| 1 | `--vault=file` | server-vault.md: [36](../../extracted_docs_md/keycloak/server-vault.md#L36) | 0 | no |
| 2 | `--vault=keycloak` | **0 lines** | 0 | no |
| 3 | `--vault=keystore` | server-vault.md: [41](../../extracted_docs_md/keycloak/server-vault.md#L41) | 0 | no |
| 4 | `vault-dir` | server-vault.md: [50](../../extracted_docs_md/keycloak/server-vault.md#L50) | 0 | no |
| 5 | `vault-file` | server-vault.md: [80](../../extracted_docs_md/keycloak/server-vault.md#L80) | 0 | no |
| 6 | `vault-pass` | server-vault.md: [81](../../extracted_docs_md/keycloak/server-vault.md#L81) | 0 | no |
| 7 | `vault-type` | server-vault.md: [81](../../extracted_docs_md/keycloak/server-vault.md#L81), [83](../../extracted_docs_md/keycloak/server-vault.md#L83) | 0 | no |
| 8 | `${vault.` | server-vault.md: [59](../../extracted_docs_md/keycloak/server-vault.md#L59), [88](../../extracted_docs_md/keycloak/server-vault.md#L88), [150](../../extracted_docs_md/keycloak/server-vault.md#L150) | 0 | no |
| 9 | `REALM_UNDERSCORE_KEY` | server-vault.md: [73](../../extracted_docs_md/keycloak/server-vault.md#L73), [87](../../extracted_docs_md/keycloak/server-vault.md#L87), [93](../../extracted_docs_md/keycloak/server-vault.md#L93) | 0 | no |
| 10 | `keytool -importpass` | server-vault.md: [68](../../extracted_docs_md/keycloak/server-vault.md#L68) | 1 | no |
| 11 | `ldapBc` | server-vault.md: [135](../../extracted_docs_md/keycloak/server-vault.md#L135), [137](../../extracted_docs_md/keycloak/server-vault.md#L137), [150](../../extracted_docs_md/keycloak/server-vault.md#L150) | 0 | no |

### Generic terms (3)

These are standard names. They do not count in the automated score.

| # | Term | Lines in the source files |
|---|---|---|
| 1 | `PKCS12` | server-vault.md: [84](../../extracted_docs_md/keycloak/server-vault.md#L84) |
| 2 | `SecretKeyEntry` | server-vault.md: [76](../../extracted_docs_md/keycloak/server-vault.md#L76) |
| 3 | `PBEKey` | server-vault.md: [75](../../extracted_docs_md/keycloak/server-vault.md#L75) |

### Facts (6)

**Fact 1.** Vault values can be used for the SMTP password, the LDAP bind credential and OIDC identity-provider client secrets

- [server-vault.md:10](../../extracted_docs_md/keycloak/server-vault.md#L10): "The file-based vault implementation is especially useful for Kubernetes/OpenShift secrets. You can mount Kubernetes secrets into the {project_name} Container, and the data fields will be available in the"
- [server-vault.md:15](../../extracted_docs_md/keycloak/server-vault.md#L15): "The Java KeyStore-based vault implementation is useful for storing secrets in bare metal installations. You can use the KeyStore vault, which is encrypted using a password."
- [server-vault.md:149](../../extracted_docs_md/keycloak/server-vault.md#L149): "You can then use this secret from the Admin Console by using `${r"${vault.ldapBc}"}` as the value for the `Bind` `Credential` when configuring your LDAP User federation."

**Fact 2.** The vault type is a build option: kc.sh build --vault=file (Kubernetes/OpenShift mounted secrets) or --vault=keystore (Java KeyStore)

- [server-vault.md:10](../../extracted_docs_md/keycloak/server-vault.md#L10): "The file-based vault implementation is especially useful for Kubernetes/OpenShift secrets. You can mount Kubernetes secrets into the {project_name} Container, and the data fields will be available in the"
- [server-vault.md:36](../../extracted_docs_md/keycloak/server-vault.md#L36): "\<@kc.build parameters="--vault=file"/\> Analogically, for the Java KeyStore-based you need to specify the"
- [server-vault.md:41](../../extracted_docs_md/keycloak/server-vault.md#L41): "\<@kc.build parameters="--vault=keystore"/\> # Configuring the file-based vault"

**Fact 3.** File-based vault: --vault-dir sets the directory; files are named ${vault.<realmname>_<secretname>}

- [server-vault.md:48](../../extracted_docs_md/keycloak/server-vault.md#L48): "directory where these files should be mounted, enter this command: \<@kc.start parameters="--vault-dir=/my/path"/\>"
- [server-vault.md:58](../../extracted_docs_md/keycloak/server-vault.md#L58): "``` bash ${r"${vault.<realmname>_<secretname>}"} ```"
- [server-vault.md:86](../../extracted_docs_md/keycloak/server-vault.md#L86): "Secrets stored in the vault can then be accessed in a realm via the following placeholder (assuming using the `REALM_UNDERSCORE_KEY` key resolver): `${r"${vault.realm-name_alias}"}`."

**Fact 4.** Keystore vault: create entries with keytool -importpass -alias <realm>_<alias> -keystore keystore.p12; start with --vault-file, --vault-pass and optional --vault-type (defaults to PKCS12)

- [server-vault.md:67](../../extracted_docs_md/keycloak/server-vault.md#L67): "``` bash keytool -importpass -alias <realm-name>_<alias> -keystore keystore.p12 -storepass keystorepassword ```"
- [server-vault.md:80](../../extracted_docs_md/keycloak/server-vault.md#L80): "\<@kc.start parameters=" --vault-file=/path/to/keystore.p12 --vault-pass=\<value\> --vault-type=\<value\>"/\>"
- [server-vault.md:83](../../extracted_docs_md/keycloak/server-vault.md#L83): "Note that the `--vault-type` parameter is optional and defaults to `PKCS12`."

**Fact 5.** The default key resolver is REALM_UNDERSCORE_KEY: realm and secret name are joined by a single underscore; underscores inside either part are doubled

- [server-vault.md:71](../../extracted_docs_md/keycloak/server-vault.md#L71): "and then enter a value you want to store in the vault. Note that the format of the `-alias` parameter depends on the key resolver used. The default key resolver is `REALM_UNDERSCORE_KEY`."
- [server-vault.md:86](../../extracted_docs_md/keycloak/server-vault.md#L86): "Secrets stored in the vault can then be accessed in a realm via the following placeholder (assuming using the `REALM_UNDERSCORE_KEY` key resolver): `${r"${vault.realm-name_alias}"}`."
- [server-vault.md:92](../../extracted_docs_md/keycloak/server-vault.md#L92): "To process the secret correctly, you double all underscores in the \<secretname\>. When `REALM_UNDERSCORE_KEY` key resolver is used, underscores in \<realmname\> are also doubled and \<secretname\> and"

**Fact 6.** In the admin console the secret is referenced as ${vault.<alias>} (e.g. ${vault.ldapBc} as the LDAP Bind Credential)

- [server-vault.md:86](../../extracted_docs_md/keycloak/server-vault.md#L86): "Secrets stored in the vault can then be accessed in a realm via the following placeholder (assuming using the `REALM_UNDERSCORE_KEY` key resolver): `${r"${vault.realm-name_alias}"}`."
- [server-vault.md:133](../../extracted_docs_md/keycloak/server-vault.md#L133): "- A realm named `secrettest` - A desired Name `ldapBc` for the bind Credential"
- [server-vault.md:149](../../extracted_docs_md/keycloak/server-vault.md#L149): "You can then use this secret from the Admin Console by using `${r"${vault.ldapBc}"}` as the value for the `Bind` `Credential` when configuring your LDAP User federation."

### Your corrections for KC-S2-003

- E1 identifier `--vault=keycloak`: absent from the documentation; the documented built-in providers are `--vault=file` and `--vault=keystore` ([server-vault.md:7](../../extracted_docs_md/keycloak/server-vault.md#L7), [server-vault.md:33](../../extracted_docs_md/keycloak/server-vault.md#L33)).
- E2 identifier `keytool -importpass`: a standard Java JDK command, not a Keycloak-specific identifier; classify it as generic ([server-vault.md:68](../../extracted_docs_md/keycloak/server-vault.md#L68); [Oracle keytool documentation](https://docs.oracle.com/en/java/javase/21/docs/specs/man/keytool.html#commands-and-options)).
- E4 fact 3: the physical filename is `<escaped-realm>_<escaped-secret>`, not `${vault.<realmname>_<secretname>}`; the source's shorthand at line 59 conflicts with its worked filenames `sso__realm_ldap__credential` and `secrettest_ldapBc`, while `${vault.ldapBc}` is the admin-console reference ([server-vault.md:59](../../extracted_docs_md/keycloak/server-vault.md#L59), [server-vault.md:92](../../extracted_docs_md/keycloak/server-vault.md#L92), [server-vault.md:133](../../extracted_docs_md/keycloak/server-vault.md#L133)).

Checked: yes


---

## KC-S2-004: Serve HTTPS with our certificate and require client certificates from internal services

Source files: [server-enabletls.md](../../extracted_docs_md/keycloak/server-enabletls.md) (110 lines), [server-mutual-tls.md](../../extracted_docs_md/keycloak/server-mutual-tls.md) (85 lines), [server-keycloak-truststore.md](../../extracted_docs_md/keycloak/server-keycloak-truststore.md) (72 lines)

**Story.** As a security engineer, I want Keycloak to serve HTTPS with our PEM certificate, to require client certificates from the internal services that call it, and to trust our internal certificate authority, so that only certificate-bearing clients can reach the token endpoints and outgoing calls to internal systems validate correctly.

**Acceptance criteria.**

1. The server certificate and key are loaded from our PEM files
2. Requests without a valid client certificate are rejected on the main HTTP listener
3. Our internal CA is trusted for both incoming client certificates and outgoing connections
4. Deprecated TLS protocol versions stay disabled
5. Keystore and truststore passwords are not placed on the command line in plaintext
6. Rotated certificates are picked up without a restart

### Identifiers (16)

| # | Identifier | Lines in the source files | Other documentation files with it | In the story text |
|---|---|---|---|---|
| 1 | `https-certificate-file` | server-enabletls.md: [27](../../extracted_docs_md/keycloak/server-enabletls.md#L27) | 1 | no |
| 2 | `https-certificate-key-file` | server-enabletls.md: [28](../../extracted_docs_md/keycloak/server-enabletls.md#L28) | 0 | no |
| 3 | `https-key-store-file` | server-enabletls.md: [40](../../extracted_docs_md/keycloak/server-enabletls.md#L40) | 1 | no |
| 4 | `https-key-store-password` | server-enabletls.md: [56](../../extracted_docs_md/keycloak/server-enabletls.md#L56), [57](../../extracted_docs_md/keycloak/server-enabletls.md#L57) | 2 | no |
| 5 | `https-key-store-type` | server-enabletls.md: [51](../../extracted_docs_md/keycloak/server-enabletls.md#L51); server-mutual-tls.md: [65](../../extracted_docs_md/keycloak/server-mutual-tls.md#L65) | 1 | no |
| 6 | `https-protocols` | server-enabletls.md: [76](../../extracted_docs_md/keycloak/server-enabletls.md#L76), [79](../../extracted_docs_md/keycloak/server-enabletls.md#L79) | 2 | no |
| 7 | `https-port` | server-enabletls.md: [85](../../extracted_docs_md/keycloak/server-enabletls.md#L85) | 0 | no |
| 8 | `https-certificates-reload-period` | server-enabletls.md: [93](../../extracted_docs_md/keycloak/server-enabletls.md#L93) | 0 | no |
| 9 | `https-client-auth` | server-enabletls.md: [100](../../extracted_docs_md/keycloak/server-enabletls.md#L100); server-mutual-tls.md: [7](../../extracted_docs_md/keycloak/server-mutual-tls.md#L7), [26](../../extracted_docs_md/keycloak/server-mutual-tls.md#L26) | 0 | no |
| 10 | `https-trust-store-file` | server-mutual-tls.md: [53](../../extracted_docs_md/keycloak/server-mutual-tls.md#L53) | 0 | no |
| 11 | `https-trust-store-password` | server-mutual-tls.md: [54](../../extracted_docs_md/keycloak/server-mutual-tls.md#L54) | 0 | no |
| 12 | `https-management-client-auth` | server-enabletls.md: [101](../../extracted_docs_md/keycloak/server-enabletls.md#L101), [106](../../extracted_docs_md/keycloak/server-enabletls.md#L106); server-mutual-tls.md: [8](../../extracted_docs_md/keycloak/server-mutual-tls.md#L8), [43](../../extracted_docs_md/keycloak/server-mutual-tls.md#L43) | 0 | no |
| 13 | `truststore-paths` | server-keycloak-truststore.md: [6](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L6), [27](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L27), [40](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L40), [44](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L44) | 1 | no |
| 14 | `conf/truststores` | server-keycloak-truststore.md: [22](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L22) | 0 | no |
| 15 | `conf/server.keystore` | server-enabletls.md: [36](../../extracted_docs_md/keycloak/server-enabletls.md#L36) | 2 | no |
| 16 | `tls-hostname-verifier` | server-keycloak-truststore.md: [6](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L6), [50](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L50) | 0 | no |

### Generic terms (6)

These are standard names. They do not count in the automated score.

| # | Term | Lines in the source files |
|---|---|---|
| 1 | `TLSv1.3` | server-enabletls.md: [78](../../extracted_docs_md/keycloak/server-enabletls.md#L78), [79](../../extracted_docs_md/keycloak/server-enabletls.md#L79) |
| 2 | `PKCS12` | server-keycloak-truststore.md: [23](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L23), [24](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L24), [28](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L28) |
| 3 | `JKS` | 0 lines |
| 4 | `PEM` | server-enabletls.md: [17](../../extracted_docs_md/keycloak/server-enabletls.md#L17), [18](../../extracted_docs_md/keycloak/server-enabletls.md#L18), [21](../../extracted_docs_md/keycloak/server-enabletls.md#L21) +1; server-keycloak-truststore.md: [23](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L23), [28](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L28) |
| 5 | `mTLS` | server-mutual-tls.md: [5](../../extracted_docs_md/keycloak/server-mutual-tls.md#L5), [11](../../extracted_docs_md/keycloak/server-mutual-tls.md#L11), [17](../../extracted_docs_md/keycloak/server-mutual-tls.md#L17) +10 |
| 6 | `8443` | server-enabletls.md: [83](../../extracted_docs_md/keycloak/server-enabletls.md#L83) |

### Facts (10)

**Fact 1.** PEM certificate and key are configured with --https-certificate-file and --https-certificate-key-file; PEM takes precedence over a keystore

- [server-enabletls.md:16](../../extracted_docs_md/keycloak/server-enabletls.md#L16): "{project_name} can be configured to load the required certificate infrastructure using files in PEM format or from a Java Keystore. When both alternatives are configured, the PEM files takes precedence over"
- [server-enabletls.md:19](../../extracted_docs_md/keycloak/server-enabletls.md#L19): "the Java Keystores. # Providing certificates in PEM format"
- [server-enabletls.md:27](../../extracted_docs_md/keycloak/server-enabletls.md#L27): "\<@kc.start parameters="--https-certificate-file=/path/to/certfile.pem --https-certificate-key-file=/path/to/keyfile.pem"/\>"

**Fact 2.** If no keystore is configured and http-enabled is false, Keycloak looks for conf/server.keystore; --https-key-store-file points at an existing keystore and --https-key-store-type is needed when the extension is unrecognised

- [server-enabletls.md:35](../../extracted_docs_md/keycloak/server-enabletls.md#L35): "When no keystore file is explicitly configured, but `http-enabled` is set to false, {project_name} looks for a `conf/server.keystore` file."
- [server-enabletls.md:38](../../extracted_docs_md/keycloak/server-enabletls.md#L38): "As an alternative, you can use an existing keystore by running the following command: \<@kc.start parameters="--https-key-store-file=/path/to/existing-keystore-file"/\>"
- [server-enabletls.md:50](../../extracted_docs_md/keycloak/server-enabletls.md#L50): "If your keystore does not have an extension matching its file type, you will also need to set the `https-key-store-type` option."

**Fact 3.** If no keystore password is set the default password 'password' is used; passwords should come from a vault or mounted secret, not the CLI or conf/keycloak.conf

- [server-enabletls.md:36](../../extracted_docs_md/keycloak/server-enabletls.md#L36): "set to false, {project_name} looks for a `conf/server.keystore` file. As an alternative, you can use an existing keystore by running the"
- [server-enabletls.md:63](../../extracted_docs_md/keycloak/server-enabletls.md#L63): "Avoid setting a password in plaintext by using the CLI or adding it to `conf/keycloak.conf` file. Instead use good practices such as using a vault / mounted secret. For more detail, see \<@links.server"
- [server-mutual-tls.md:74](../../extracted_docs_md/keycloak/server-mutual-tls.md#L74): "token endpoint of a brokered identity provider that is secured by mTLS, you need to set up the HttpClient to provide the right certificates in the keystore for the outgoing request. To configure mTLS in these"

**Fact 4.** Deprecated TLS protocols are disabled by default; --https-protocols restricts versions, e.g. --https-protocols=TLSv1.3

- [server-enabletls.md:68](../../extracted_docs_md/keycloak/server-enabletls.md#L68): "# Configuring TLS protocols By default, {project_name} does not enable deprecated TLS protocols. If"
- [server-enabletls.md:76](../../extracted_docs_md/keycloak/server-enabletls.md#L76): "parameters="--https-protocols=\<protocol\>\[,\<protocol\>\]"/\> For example to only enable TLSv1.3, use a command such as the following:"
- [server-enabletls.md:79](../../extracted_docs_md/keycloak/server-enabletls.md#L79): "`kc.sh` `start` `--https-protocols=TLSv1.3`. # Switching the HTTPS port"

**Fact 5.** HTTPS listens on 8443 by default (--https-port); certificates, keys and keystores referenced by https-* options reload hourly, configurable via https-certificates-reload-period (minimum 30 seconds, -1 disables)

- [server-enabletls.md:83](../../extracted_docs_md/keycloak/server-enabletls.md#L83): "{project_name} listens for HTTPS traffic on port `8443`. To change this port, use the following command: \<@kc.start parameters="--https-port=\<port\>"/\>"
- [server-enabletls.md:89](../../extracted_docs_md/keycloak/server-enabletls.md#L89): "By default {project_name} will reload the certificates, keys, and keystores specified in `https-*` options every hour. For environments where your server keys may need frequent rotation, this allows that to"
- [server-enabletls.md:92](../../extracted_docs_md/keycloak/server-enabletls.md#L92): "happen without a server restart. You may override the default via the `https-certificates-reload-period` option. Interval on which to reload key store, trust store, and certificate files referenced by `https-*`"

**Fact 6.** mTLS is disabled by default; --https-client-auth=none|request|required, where required rejects requests without a certificate and request validates one only if present

- [server-mutual-tls.md:5](../../extracted_docs_md/keycloak/server-mutual-tls.md#L5): "\<@tmpl.guide title="Configuring trusted certificates for mTLS" summary="Configure Mutual TLS to verify clients that are connecting to {project_name}." includedOptions="https-trust-store-\* https-client-auth"
- [server-mutual-tls.md:19](../../extracted_docs_md/keycloak/server-mutual-tls.md#L19): "Authentication using mTLS is disabled by default. To enable mTLS certificate handling when {project_name} is the server and needs to validate certificates from requests made to {project_name} endpoints,"
- [server-mutual-tls.md:25](../../extracted_docs_md/keycloak/server-mutual-tls.md#L25): "\<@kc.start parameters="--https-client-auth=\<none\\|request\\|required\>"/\>"

**Fact 7.** The mTLS truststore is shared by all realms; the management interface inherits mTLS unless https-management-client-auth overrides it

- [server-enabletls.md:99](../../extracted_docs_md/keycloak/server-enabletls.md#L99): "\<@opts.printRelevantOptions includedOptions="https-\* http-enabled" excludedOptions="https-trust-store-\* https-client-auth https-management-\* https-management-client-auth"\>"
- [server-mutual-tls.md:34](../../extracted_docs_md/keycloak/server-mutual-tls.md#L34): "> [!WARNING] > The mTLS configuration and the truststore is shared by all Realms. It > is not possible to configure different truststores for different"
- [server-mutual-tls.md:41](../../extracted_docs_md/keycloak/server-mutual-tls.md#L41): "> server, including mTLS settings. It means when mTLS is set, it is also > enabled for the management interface. To override the behavior, use > the `https-management-client-auth` property."

**Fact 8.** A dedicated mTLS truststore is set with --https-trust-store-file and --https-trust-store-password

- [server-mutual-tls.md:10](../../extracted_docs_md/keycloak/server-mutual-tls.md#L10): "In order to properly validate client certificates and enable certain authentication methods like two-way TLS or mTLS, you can set a trust store with all the certificates (and certificate chain) the server"
- [server-mutual-tls.md:21](../../extracted_docs_md/keycloak/server-mutual-tls.md#L21): "validate certificates from requests made to {project_name} endpoints, put the appropriate certificates in a truststore and use the following command to enable mTLS:"
- [server-mutual-tls.md:52](../../extracted_docs_md/keycloak/server-mutual-tls.md#L52): "the location of this truststore by running the following command: \<@kc.start parameters="--https-trust-store-file=/path/to/file --https-trust-store-password=\<value\>"/\>"

**Fact 9.** Additional CAs go into conf/truststores (PEM, or unencrypted PKCS12) or paths given by --truststore-paths; these become the system truststore via javax.net.ssl

- [server-keycloak-truststore.md:21](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L21): "self-signed or internal certificate authorities that are not recognized by the JRE, they can be included in the `conf/truststores` directory or subdirectories. The certs may be in PEM files, or PKCS12 files with"
- [server-keycloak-truststore.md:27](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L27): "If you need an alternative path, use the `--truststore-paths` option to specify additional files or directories where PEM or PKCS12 files are located. Paths are relative to where you launched {project_name}, so"
- [server-keycloak-truststore.md:43](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L43): "It is still possible to directly set your own `javax.net.ssl` truststore System properties, but it’s recommended to use the `--truststore-paths` instead."

**Fact 10.** tls-hostname-verifier: DEFAULT (recommended), ANY (no verification, never in production), WILDCARD and STRICT deprecated; LDAP connections always use strict checking

- [server-keycloak-truststore.md:4](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L4): "\<@tmpl.guide title="Configuring trusted certificates" summary="Configure the {project_name} Truststore to communicate through TLS." includedOptions="truststore-paths tls-hostname-verifier"\>"
- [server-keycloak-truststore.md:49](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L49): "You may refine how hostnames are verified by TLS connections with the `tls-hostname-verifier` property."
- [server-keycloak-truststore.md:58](../../extracted_docs_md/keycloak/server-keycloak-truststore.md#L58): "be used in production. - `WILDCARD` (deprecated) allows wildcards in subdomain names (e.g."

### Your corrections for KC-S2-004

- E4 fact 5: the certificate reload interval must be greater than 30 seconds, not a minimum of 30 seconds; exactly 30 seconds is excluded ([server-enabletls.md:93](../../extracted_docs_md/keycloak/server-enabletls.md#L93)).

Checked: yes


---

## KC-S2-005: Operate Keycloak in FIPS approved mode

Source files: [server-fips.md](../../extracted_docs_md/keycloak/server-fips.md) (456 lines)

**Story.** As the compliance lead at a government contractor, I want our Keycloak deployment to run in FIPS 140-2 approved mode, so that only validated cryptography is used for TLS, password hashing and token signing while existing users can still log in.

**Acceptance criteria.**

1. Keycloak starts with the FIPS-validated cryptography provider in approved mode and logs confirm it
2. Server keystore and truststore use a keystore type permitted in approved mode
3. Users whose existing passwords are shorter than the approved-mode minimum can still authenticate
4. Realm, client and identity-provider keys meet the approved-mode minimum sizes
5. The required provider libraries are deployed with the server

### Identifiers (19)

| # | Identifier | Lines in the source files | Other documentation files with it | In the story text |
|---|---|---|---|---|
| 1 | `--features=fips` | server-fips.md: [143](../../extracted_docs_md/keycloak/server-fips.md#L143), [162](../../extracted_docs_md/keycloak/server-fips.md#L162), [367](../../extracted_docs_md/keycloak/server-fips.md#L367) | 0 | no |
| 2 | `fips-mode` | server-fips.md: [17](../../extracted_docs_md/keycloak/server-fips.md#L17), [27](../../extracted_docs_md/keycloak/server-fips.md#L27), [35](../../extracted_docs_md/keycloak/server-fips.md#L35), [159](../../extracted_docs_md/keycloak/server-fips.md#L159), [162](../../extracted_docs_md/keycloak/server-fips.md#L162) +2 | 0 | no |
| 3 | `strict` | server-fips.md: [160](../../extracted_docs_md/keycloak/server-fips.md#L160), [162](../../extracted_docs_md/keycloak/server-fips.md#L162), [163](../../extracted_docs_md/keycloak/server-fips.md#L163), [167](../../extracted_docs_md/keycloak/server-fips.md#L167), [179](../../extracted_docs_md/keycloak/server-fips.md#L179) +11 | 11 | no |
| 4 | `non-strict` | server-fips.md: [160](../../extracted_docs_md/keycloak/server-fips.md#L160), [404](../../extracted_docs_md/keycloak/server-fips.md#L404) | 0 | no |
| 5 | `BCFIPS` | server-fips.md: [48](../../extracted_docs_md/keycloak/server-fips.md#L48), [58](../../extracted_docs_md/keycloak/server-fips.md#L58), [79](../../extracted_docs_md/keycloak/server-fips.md#L79), [93](../../extracted_docs_md/keycloak/server-fips.md#L93), [121](../../extracted_docs_md/keycloak/server-fips.md#L121) +9 | 0 | no |
| 6 | `bcfks` | server-fips.md: [73](../../extracted_docs_md/keycloak/server-fips.md#L73), [120](../../extracted_docs_md/keycloak/server-fips.md#L120), [137](../../extracted_docs_md/keycloak/server-fips.md#L137), [151](../../extracted_docs_md/keycloak/server-fips.md#L151), [183](../../extracted_docs_md/keycloak/server-fips.md#L183) +3 | 0 | no |
| 7 | `BCFKS` | server-fips.md: [105](../../extracted_docs_md/keycloak/server-fips.md#L105), [107](../../extracted_docs_md/keycloak/server-fips.md#L107), [149](../../extracted_docs_md/keycloak/server-fips.md#L149), [168](../../extracted_docs_md/keycloak/server-fips.md#L168), [309](../../extracted_docs_md/keycloak/server-fips.md#L309) | 0 | no |
| 8 | `https-key-store-type` | server-fips.md: [151](../../extracted_docs_md/keycloak/server-fips.md#L151), [169](../../extracted_docs_md/keycloak/server-fips.md#L169) | 2 | no |
| 9 | `max-padding-length` | server-fips.md: [194](../../extracted_docs_md/keycloak/server-fips.md#L194), [205](../../extracted_docs_md/keycloak/server-fips.md#L205), [212](../../extracted_docs_md/keycloak/server-fips.md#L212), [220](../../extracted_docs_md/keycloak/server-fips.md#L220) | 0 | no |
| 10 | `pbkdf2-sha512` | server-fips.md: [194](../../extracted_docs_md/keycloak/server-fips.md#L194), [205](../../extracted_docs_md/keycloak/server-fips.md#L205), [395](../../extracted_docs_md/keycloak/server-fips.md#L395) | 0 | no |
| 11 | `pbkdf2-sha256` | server-fips.md: [219](../../extracted_docs_md/keycloak/server-fips.md#L219), [220](../../extracted_docs_md/keycloak/server-fips.md#L220), [222](../../extracted_docs_md/keycloak/server-fips.md#L222) | 0 | no |
| 12 | `--spi-password-hashing--pbkdf2-sha512--max-padding-length=14` | server-fips.md: [205](../../extracted_docs_md/keycloak/server-fips.md#L205) | 0 | no |
| 13 | `KEYCLOAK_HOME/providers` | server-fips.md: [56](../../extracted_docs_md/keycloak/server-fips.md#L56), [124](../../extracted_docs_md/keycloak/server-fips.md#L124), [304](../../extracted_docs_md/keycloak/server-fips.md#L304), [305](../../extracted_docs_md/keycloak/server-fips.md#L305), [306](../../extracted_docs_md/keycloak/server-fips.md#L306) | 0 | no |
| 14 | `bc-fips` | server-fips.md: [61](../../extracted_docs_md/keycloak/server-fips.md#L61), [124](../../extracted_docs_md/keycloak/server-fips.md#L124), [241](../../extracted_docs_md/keycloak/server-fips.md#L241), [304](../../extracted_docs_md/keycloak/server-fips.md#L304) | 0 | no |
| 15 | `bctls-fips` | server-fips.md: [63](../../extracted_docs_md/keycloak/server-fips.md#L63), [64](../../extracted_docs_md/keycloak/server-fips.md#L64), [305](../../extracted_docs_md/keycloak/server-fips.md#L305) | 0 | no |
| 16 | `bcpkix-fips` | server-fips.md: [66](../../extracted_docs_md/keycloak/server-fips.md#L66) | 0 | no |
| 17 | `bcutil-fips` | server-fips.md: [68](../../extracted_docs_md/keycloak/server-fips.md#L68), [306](../../extracted_docs_md/keycloak/server-fips.md#L306) | 0 | no |
| 18 | `Approved Mode` | server-fips.md: [177](../../extracted_docs_md/keycloak/server-fips.md#L177) | 0 | no |
| 19 | `org.keycloak.common.crypto` | server-fips.md: [145](../../extracted_docs_md/keycloak/server-fips.md#L145) | 0 | no |

### Generic terms (6)

These are standard names. They do not count in the automated score.

| # | Term | Lines in the source files |
|---|---|---|
| 1 | `FIPS 140-2` | server-fips.md: [5](../../extracted_docs_md/keycloak/server-fips.md#L5), [10](../../extracted_docs_md/keycloak/server-fips.md#L10), [14](../../extracted_docs_md/keycloak/server-fips.md#L14) |
| 2 | `BouncyCastle` | server-fips.md: [38](../../extracted_docs_md/keycloak/server-fips.md#L38), [40](../../extracted_docs_md/keycloak/server-fips.md#L40), [42](../../extracted_docs_md/keycloak/server-fips.md#L42) +12 |
| 3 | `PBKDF2` | server-fips.md: [191](../../extracted_docs_md/keycloak/server-fips.md#L191), [193](../../extracted_docs_md/keycloak/server-fips.md#L193), [429](../../extracted_docs_md/keycloak/server-fips.md#L429) |
| 4 | `PKCS12` | server-fips.md: [76](../../extracted_docs_md/keycloak/server-fips.md#L76), [81](../../extracted_docs_md/keycloak/server-fips.md#L81), [98](../../extracted_docs_md/keycloak/server-fips.md#L98) +1 |
| 5 | `RSA 2048` | 0 lines |
| 6 | `HMAC` | server-fips.md: [231](../../extracted_docs_md/keycloak/server-fips.md#L231) |

### Facts (6)

**Fact 1.** The BouncyCastle shipped with Keycloak is not FIPS validated; the BCFIPS jars (bc-fips, bctls-fips, bcpkix-fips, bcutil-fips) must be downloaded and placed in KEYCLOAK_HOME/providers

- [server-fips.md:56](../../extracted_docs_md/keycloak/server-fips.md#L56): "Then you can add them to the directory `KEYCLOAK_HOME/providers` of your distribution. Make sure to use proper versions compatible with BouncyCastle {project_name} dependencies. The supported BCFIPS bits"
- [server-fips.md:122](../../extracted_docs_md/keycloak/server-fips.md#L122): "-providerclass org.bouncycastle.jcajce.provider.BouncyCastleFipsProvider \ -provider org.bouncycastle.jcajce.provider.BouncyCastleFipsProvider \ -providerpath $KEYCLOAK_HOME/providers/bc-fips-*.jar \"
- [server-fips.md:304](../../extracted_docs_md/keycloak/server-fips.md#L304): "cp $KEYCLOAK_HOME/providers/bc-fips-*.jar $KEYCLOAK_HOME/bin/client/lib/ cp $KEYCLOAK_HOME/providers/bctls-fips-*.jar $KEYCLOAK_HOME/bin/client/lib/ cp $KEYCLOAK_HOME/providers/bcutil-fips-*.jar $KEYCLOAK_HOME/bin/client/lib/"

**Fact 2.** Enable with --features=fips; fips-mode defaults to non-strict (non-approved mode); --fips-mode=strict runs BCFIPS in approved mode

- [server-fips.md:141](../../extracted_docs_md/keycloak/server-fips.md#L141): "To run the server with BCFIPS in non-approved mode, enter the following command \<@kc.start parameters="--features=fips --hostname=localhost"
- [server-fips.md:160](../../extracted_docs_md/keycloak/server-fips.md#L160): "`non-strict` when the `fips` feature is enabled. This means to run BCFIPS in the "non-approved mode". The more secure alternative is to use `--features=fips` `--fips-mode=strict` in which case BouncyCastle FIPS"
- [server-fips.md:365](../../extracted_docs_md/keycloak/server-fips.md#L365): "RUN cp /tmp/files/kc.java.security /opt/keycloak/conf/ RUN /opt/keycloak/bin/kc.sh build --features=fips --fips-mode=strict"

**Fact 3.** In strict mode the default keystore and truststore type is BCFKS; pkcs12 and jks are not supported, including for client/IdP keystores in the admin console; --https-key-store-type=bcfks is needed when a BCFKS keystore is used in non-strict mode

- [server-fips.md:149](../../extracted_docs_md/keycloak/server-fips.md#L149): "> truststore type) is PKCS12. Hence if you generated a BCFKS keystore as > described above, it is also required to use the command > `--https-key-store-type=bcfks`. A similar command might be needed for"
- [server-fips.md:167](../../extracted_docs_md/keycloak/server-fips.md#L167): "> In strict mode, the default keystore type (as well as default > truststore type) is BCFKS. If you want to use a different keystore > type it is required to use the option `--https-key-store-type` with"
- [server-fips.md:182](../../extracted_docs_md/keycloak/server-fips.md#L182): "`pkcs12` keystore. It is required to use another keystore (like `bcfks`) as mentioned earlier. Also `jks` and `pkcs12` keystores are not supported in {project_name} when using strict mode. Some examples"

**Fact 4.** Approved mode requires PBKDF2 passwords of at least 112 bits (14 characters); set --spi-password-hashing--pbkdf2-sha512--max-padding-length=14 (and the pbkdf2-sha256 variant for pre-v24 hashes) so shorter existing passwords still verify

- [server-fips.md:192](../../extracted_docs_md/keycloak/server-fips.md#L192): "requires passwords to be at least 112 bits (effectively 14 characters) with PBKDF2 algorithm. If you want to allow a shorter password, set the property `max-padding-length` of provider `pbkdf2-sha512` of SPI"
- [server-fips.md:203](../../extracted_docs_md/keycloak/server-fips.md#L203): "<!-- --> --spi-password-hashing--pbkdf2-sha512--max-padding-length=14"
- [server-fips.md:220](../../extracted_docs_md/keycloak/server-fips.md#L220): "> `--spi-password-hashing--pbkdf2-sha256--max-padding-length=14` option > to ensure that users having their passwords hashed with the older > `pbkdf2-sha256` can log in because their passwords may be shorter than"

**Fact 5.** RSA keys must be at least 2048 bits (1024 fails) for realm, client and IdP keys; HMAC keys must be at least 112 bits

- [server-fips.md:225](../../extracted_docs_md/keycloak/server-fips.md#L225): "- RSA keys of 1024 bits do not work (2048 is the minimum). This applies for keys used by the {project_name} realm itself (Realm keys from the `Keys` tab in the admin console), but also client keys and IDP keys"
- [server-fips.md:231](../../extracted_docs_md/keycloak/server-fips.md#L231): "- HMAC SHA-XXX keys must be at least 112 bits (or 14 characters long). For example if you use OIDC clients with the client authentication `Signed` `JWT` `with` `Client` `Secret` (or `client-secret-jwt` in the"
- [server-fips.md:416](../../extracted_docs_md/keycloak/server-fips.md#L416): "- Make sure that all the {project_name} functionality relying on keys (for example, realm or client keys) use RSA keys of at least 2048 bits"

**Fact 6.** Successful startup logs 'KC(BCFIPS version ... Approved Mode, FIPS-JVM: enabled)'; TRACE logging for org.keycloak.common.crypto and org.keycloak.crypto helps diagnose

- [server-fips.md:46](../../extracted_docs_md/keycloak/server-fips.md#L46): "it. Therefore, to run in FIPS compliant mode, you need to download BouncyCastle-FIPS bits and add them to the {project_name} distribution. When {project_name} executes in fips mode, it will use the BCFIPS bits"
- [server-fips.md:143](../../extracted_docs_md/keycloak/server-fips.md#L143): "\<@kc.start parameters="--features=fips --hostname=localhost --https-key-store-password=passwordpassword --log-level=INFO,org.keycloak.common.crypto:TRACE,org.keycloak.crypto:TRACE"/\>"
- [server-fips.md:177](../../extracted_docs_md/keycloak/server-fips.md#L177): "FIPS1402Provider created: KC(BCFIPS version 2.0102 Approved Mode, FIPS-JVM: enabled) ## Cryptography restrictions in strict mode"

### Your corrections for KC-S2-005

- E2 identifier `strict`: a generic mode label, not a standalone Keycloak-specific identifier; use qualified settings such as `--fips-mode=strict` for project-specific matching ([server-fips.md:159](../../extracted_docs_md/keycloak/server-fips.md#L159)).
- E2 identifier `non-strict`: a generic mode label, not a standalone Keycloak-specific identifier; use qualified settings such as `--fips-mode=strict` for project-specific matching ([server-fips.md:159](../../extracted_docs_md/keycloak/server-fips.md#L159)).
- E2 identifier `Approved Mode`: a generic mode label, not a standalone Keycloak-specific identifier; use qualified settings such as `--fips-mode=strict` for project-specific matching ([server-fips.md:159](../../extracted_docs_md/keycloak/server-fips.md#L159)).
- E2 identifier `BCFIPS`: a reusable Bouncy Castle provider, keystore-format or library name, not a Keycloak-specific identifier; classify it as a generic dependency term ([server-fips.md:38](../../extracted_docs_md/keycloak/server-fips.md#L38), [server-fips.md:105](../../extracted_docs_md/keycloak/server-fips.md#L105); [Bouncy Castle FIPS documentation and downloads](https://www.bouncycastle.org/download/bouncy-castle-java-fips/)).
- E2 identifier `bcfks`: a reusable Bouncy Castle provider, keystore-format or library name, not a Keycloak-specific identifier; classify it as a generic dependency term ([server-fips.md:38](../../extracted_docs_md/keycloak/server-fips.md#L38), [server-fips.md:105](../../extracted_docs_md/keycloak/server-fips.md#L105); [Bouncy Castle FIPS documentation and downloads](https://www.bouncycastle.org/download/bouncy-castle-java-fips/)).
- E2 identifier `BCFKS`: a reusable Bouncy Castle provider, keystore-format or library name, not a Keycloak-specific identifier; classify it as a generic dependency term ([server-fips.md:38](../../extracted_docs_md/keycloak/server-fips.md#L38), [server-fips.md:105](../../extracted_docs_md/keycloak/server-fips.md#L105); [Bouncy Castle FIPS documentation and downloads](https://www.bouncycastle.org/download/bouncy-castle-java-fips/)).
- E2 identifier `bc-fips`: a reusable Bouncy Castle provider, keystore-format or library name, not a Keycloak-specific identifier; classify it as a generic dependency term ([server-fips.md:38](../../extracted_docs_md/keycloak/server-fips.md#L38), [server-fips.md:105](../../extracted_docs_md/keycloak/server-fips.md#L105); [Bouncy Castle FIPS documentation and downloads](https://www.bouncycastle.org/download/bouncy-castle-java-fips/)).
- E2 identifier `bctls-fips`: a reusable Bouncy Castle provider, keystore-format or library name, not a Keycloak-specific identifier; classify it as a generic dependency term ([server-fips.md:38](../../extracted_docs_md/keycloak/server-fips.md#L38), [server-fips.md:105](../../extracted_docs_md/keycloak/server-fips.md#L105); [Bouncy Castle FIPS documentation and downloads](https://www.bouncycastle.org/download/bouncy-castle-java-fips/)).
- E2 identifier `bcpkix-fips`: a reusable Bouncy Castle provider, keystore-format or library name, not a Keycloak-specific identifier; classify it as a generic dependency term ([server-fips.md:38](../../extracted_docs_md/keycloak/server-fips.md#L38), [server-fips.md:105](../../extracted_docs_md/keycloak/server-fips.md#L105); [Bouncy Castle FIPS documentation and downloads](https://www.bouncycastle.org/download/bouncy-castle-java-fips/)).
- E2 identifier `bcutil-fips`: a reusable Bouncy Castle provider, keystore-format or library name, not a Keycloak-specific identifier; classify it as a generic dependency term ([server-fips.md:38](../../extracted_docs_md/keycloak/server-fips.md#L38), [server-fips.md:105](../../extracted_docs_md/keycloak/server-fips.md#L105); [Bouncy Castle FIPS documentation and downloads](https://www.bouncycastle.org/download/bouncy-castle-java-fips/)).
- E2 identifier `pbkdf2-sha512`: a portable password-hashing algorithm name, also used outside Keycloak; classify it as generic and retain the qualified `--spi-password-hashing--...--max-padding-length` setting as project-specific ([server-fips.md:190](../../extracted_docs_md/keycloak/server-fips.md#L190); [Passlib format documentation](https://passlib.readthedocs.io/en/stable/modular_crypt_format.html)).
- E2 identifier `pbkdf2-sha256`: a portable password-hashing algorithm name, also used outside Keycloak; classify it as generic and retain the qualified `--spi-password-hashing--...--max-padding-length` setting as project-specific ([server-fips.md:190](../../extracted_docs_md/keycloak/server-fips.md#L190); [Passlib format documentation](https://passlib.readthedocs.io/en/stable/modular_crypt_format.html)).
- E4 story / criterion 3: preserving existing short passwords requires a supported PBKDF2 hash; existing Argon2 hashes cannot authenticate after switching to FIPS and require a password reset, so uninterrupted login cannot be promised for all existing users ([server-fips.md:190](../../extracted_docs_md/keycloak/server-fips.md#L190), [server-fips.md:388](../../extracted_docs_md/keycloak/server-fips.md#L388)).
- E5 story / criterion 1, 2 contains `approved mode` (case-insensitively matching identifier `Approved Mode`).

Checked: yes


---

# Project: bitwarden (17 documentation files in `bitwarden-test-data`)


---

## BW-S2-001: Handle second-factor login and remembered devices in a new client

Source files: [deep-dives/authentication/two-factor-auth.md](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md) (59 lines), [deep-dives/authentication/index.md](../../bitwarden-test-data/deep-dives/authentication/index.md) (320 lines)

**Story.** As a developer of a new Bitwarden client, I want the login flow to handle accounts that require a second factor, including letting users skip it on a device they chose to remember, so that users with two-factor authentication enabled can log in through our client.

**Acceptance criteria.**

1. The first login attempt tells the client which second-factor methods the user has available
2. The client resubmits the login with the user's second-factor response and the chosen method
3. A device the user chose to remember can skip the second factor on later logins
4. Email-based second factor also works for users who sign in through SSO
5. Every login request identifies the device consistently

### Identifiers (19)

| # | Identifier | Lines in the source files | Other documentation files with it | In the story text |
|---|---|---|---|---|
| 1 | `/connect/token` | two-factor-auth.md: [12](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L12), [40](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L40); index.md: [14](../../bitwarden-test-data/deep-dives/authentication/index.md#L14), [32](../../bitwarden-test-data/deep-dives/authentication/index.md#L32), [88](../../bitwarden-test-data/deep-dives/authentication/index.md#L88) | 0 | no |
| 2 | `TwoFactorProviders` | two-factor-auth.md: [19](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L19), [20](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L20) | 0 | no |
| 3 | `TwoFactorProviders2` | two-factor-auth.md: [20](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L20) | 0 | no |
| 4 | `MasterPasswordPolicy` | two-factor-auth.md: [21](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L21); index.md: [225](../../bitwarden-test-data/deep-dives/authentication/index.md#L225) | 0 | no |
| 5 | `SsoEmail2faSessionToken` | two-factor-auth.md: [23](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L23) | 0 | no |
| 6 | `IdentityTwoFactorResponse` | two-factor-auth.md: [30](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L30) | 0 | no |
| 7 | `TwoFactorComponent` | two-factor-auth.md: [36](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L36) | 0 | no |
| 8 | `twoFactorToken` | two-factor-auth.md: [43](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L43); index.md: [45](../../bitwarden-test-data/deep-dives/authentication/index.md#L45), [46](../../bitwarden-test-data/deep-dives/authentication/index.md#L46), [106](../../bitwarden-test-data/deep-dives/authentication/index.md#L106) | 0 | no |
| 9 | `twoFactorProvider` | two-factor-auth.md: [44](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L44), [53](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L53) | 0 | no |
| 10 | `twoFactorRemember` | two-factor-auth.md: [45](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L45); index.md: [47](../../bitwarden-test-data/deep-dives/authentication/index.md#L47) | 0 | no |
| 11 | `twoFactorTokenProvider` | index.md: [46](../../bitwarden-test-data/deep-dives/authentication/index.md#L46) | 0 | no |
| 12 | `IUserTwoFactorTokenProvider` | two-factor-auth.md: [53](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L53) | 0 | no |
| 13 | `TwoFactorToken` | two-factor-auth.md: [53](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L53), [58](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L58); index.md: [226](../../bitwarden-test-data/deep-dives/authentication/index.md#L226) | 0 | no |
| 14 | `deviceType` | index.md: [42](../../bitwarden-test-data/deep-dives/authentication/index.md#L42) | 0 | no |
| 15 | `deviceName` | index.md: [43](../../bitwarden-test-data/deep-dives/authentication/index.md#L43) | 0 | no |
| 16 | `deviceIdentifier` | index.md: [44](../../bitwarden-test-data/deep-dives/authentication/index.md#L44) | 0 | no |
| 17 | `PasswordTokenRequest` | index.md: [23](../../bitwarden-test-data/deep-dives/authentication/index.md#L23) | 0 | no |
| 18 | `ResourceOwnerPasswordValidator` | index.md: [96](../../bitwarden-test-data/deep-dives/authentication/index.md#L96) | 0 | no |
| 19 | `Two factor required` | two-factor-auth.md: [14](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L14) | 0 | no |

### Generic terms (5)

These are standard names. They do not count in the automated score.

| # | Term | Lines in the source files |
|---|---|---|
| 1 | `invalid_grant` | two-factor-auth.md: [13](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L13) |
| 2 | `HTTP 400` | 0 lines |
| 3 | `access_token` | index.md: [132](../../bitwarden-test-data/deep-dives/authentication/index.md#L132), [160](../../bitwarden-test-data/deep-dives/authentication/index.md#L160), [165](../../bitwarden-test-data/deep-dives/authentication/index.md#L165) +5 |
| 4 | `refresh_token` | index.md: [248](../../bitwarden-test-data/deep-dives/authentication/index.md#L248), [252](../../bitwarden-test-data/deep-dives/authentication/index.md#L252) |
| 5 | `grant_type=password` | 0 lines |

### Facts (9)

**Fact 1.** All login strategies POST to /connect/token on the Identity server

- [index.md:13](../../bitwarden-test-data/deep-dives/authentication/index.md#L13): "Regardless of the strategy, “logging in” to Bitwarden requires `POST`ing a request to the `/connect/token` endpoint on our Identity server. The contents of this request vary by several factors, but the most important is the login strategy."
- [index.md:32](../../bitwarden-test-data/deep-dives/authentication/index.md#L32): "`/connect/token` endpoint on our Identity server. ### Common properties of all authentication requests"
- [index.md:86](../../bitwarden-test-data/deep-dives/authentication/index.md#L86): "## Identity API grants access When the Identity service receives the token request at the `/connect/token` endpoint, one of two"

**Fact 2.** If 2FA is required the endpoint returns HTTP 400 with Error invalid_grant and ErrorMessage 'Two factor required', plus a CustomResponse containing TwoFactorProviders, TwoFactorProviders2, MasterPasswordPolicy and, for email 2FA, SsoEmail2faSessionToken

- [index.md:224](../../bitwarden-test-data/deep-dives/authentication/index.md#L224): "\| `ForcePasswordReset` \| A boolean indicating whether the user must immediately reset their password. \| \| `MasterPasswordPolicy` \| The master password policy for any organizations of which the user is a member. \| \| `TwoFactorToken` \| A token that can be used to bypass 2FA. Generated when a user chooses to "remember" their 2FA response. \|"
- [two-factor-auth.md:12](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L12): "If the account (or the user's organization) requires 2FA, the `/connect/token` endpoint returns a response with an HTTP status code `400`, an `Error` value of `invalid_grant`, and an `ErrorMessage` of "_Two factor required_". The response will also include a `CustomResponse` with the following"
- [two-factor-auth.md:20](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L20): "{ "TwoFactorProviders2", [2FA provider data] }, { "MasterPasswordPolicy", [Master password policy] }, // Only if the user has email 2FA"

**Fact 3.** The client detects an IdentityTwoFactorResponse, presents the providers, and the TwoFactorComponent captures the user's token

- [index.md:199](../../bitwarden-test-data/deep-dives/authentication/index.md#L199): "- `providerserviceuser` - The `ID` of the provider(s) for which the user is a user. For API token requests (grant type of `client_credentials`), the response differs based on the"
- [two-factor-auth.md:30](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L30): "[`IdentityTwoFactorResponse`](https://github.com/bitwarden/clients/blob/main/libs/common/src/auth/models/response/identity-two-factor.response.ts) when attempting to log in, it extracts the available 2FA providers from the `CustomResponse` and presents those to the user."
- [two-factor-auth.md:34](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L34): "Each 2FA method has its own UI, but in all cases the user will generate a "token" of some sort to capture the user's response. This token is captured on the [`TwoFactorComponent`](https://github.com/bitwarden/clients/blob/main/apps/desktop/src/auth/two-factor.component.ts)"

**Fact 4.** The second request repeats the original request body plus twoFactorToken, twoFactorProvider and twoFactorRemember

- [index.md:45](../../bitwarden-test-data/deep-dives/authentication/index.md#L45): "\| `twoFactorToken` \| For users who have two-factor authentication enabled, contains the token generated by the 2FA provider. Empty otherwise. See [Two-Factor Authentication](./two-factor-auth.md) for details. \| \| `twoFactorTokenProvider` \| The 2FA provider that generated the token in `twoFactorToken`. Empty otherwise. \| \| `twoFactorRemember` \| Indic…"
- [two-factor-auth.md:43](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L43): "- `twoFactorToken` is set to the token generated by the user's 2FA response - `twoFactorProvider` is set to the provider used for 2FA - `twoFactorRemember` is set based on whether the user chose to "remember" their 2FA response"
- [two-factor-auth.md:52](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L52): "This time, the server is able to validate the 2FA response. To do this, it calls `ValidateAsync` on the relevant `IUserTwoFactorTokenProvider` implementation for the `twoFactorProvider` sent by the client in the request."

**Fact 5.** The server validates by calling ValidateAsync on the IUserTwoFactorTokenProvider matching twoFactorProvider

- [index.md:224](../../bitwarden-test-data/deep-dives/authentication/index.md#L224): "\| `ForcePasswordReset` \| A boolean indicating whether the user must immediately reset their password. \| \| `MasterPasswordPolicy` \| The master password policy for any organizations of which the user is a member. \| \| `TwoFactorToken` \| A token that can be used to bypass 2FA. Generated when a user chooses to "remember" their 2FA response. \|"
- [two-factor-auth.md:43](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L43): "- `twoFactorToken` is set to the token generated by the user's 2FA response - `twoFactorProvider` is set to the provider used for 2FA - `twoFactorRemember` is set based on whether the user chose to "remember" their 2FA response"
- [two-factor-auth.md:52](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L52): "This time, the server is able to validate the 2FA response. To do this, it calls `ValidateAsync` on the relevant `IUserTwoFactorTokenProvider` implementation for the `twoFactorProvider` sent by the client in the request."

**Fact 6.** If the user chose to remember, the successful response includes a TwoFactorToken that later requests can send to bypass 2FA

- [index.md:224](../../bitwarden-test-data/deep-dives/authentication/index.md#L224): "\| `ForcePasswordReset` \| A boolean indicating whether the user must immediately reset their password. \| \| `MasterPasswordPolicy` \| The master password policy for any organizations of which the user is a member. \| \| `TwoFactorToken` \| A token that can be used to bypass 2FA. Generated when a user chooses to "remember" their 2FA response. \|"
- [two-factor-auth.md:52](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L52): "This time, the server is able to validate the 2FA response. To do this, it calls `ValidateAsync` on the relevant `IUserTwoFactorTokenProvider` implementation for the `twoFactorProvider` sent by the client in the request."
- [two-factor-auth.md:57](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L57): "[generated and returned to the client](./index.md#generating-a-response). If the user chose to remember their 2FA entry, this response includes a token in the `TwoFactorToken` property that can be included on subsequent requests to bypass 2FA."

**Fact 7.** Common request properties are deviceType, deviceName, deviceIdentifier (generated at install), twoFactorToken, twoFactorTokenProvider, twoFactorRemember

- [index.md:43](../../bitwarden-test-data/deep-dives/authentication/index.md#L43): "\| `deviceName` \| The string representation of the [`DeviceType`](https://github.com/bitwarden/clients/blob/main/libs/common/src/enums/device-type.enum.ts) for the requesting device. \| \| `deviceIdentifier` \| The unique identifier for the device, generated on the device when the application is installed. \| `twoFactorToken` \| For users who have two-fact…"
- [index.md:46](../../bitwarden-test-data/deep-dives/authentication/index.md#L46): "\| `twoFactorTokenProvider` \| The 2FA provider that generated the token in `twoFactorToken`. Empty otherwise. \| \| `twoFactorRemember` \| Indicates whether the user has requested to remember their 2FA choice. \|"
- [two-factor-auth.md:43](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L43): "- `twoFactorToken` is set to the token generated by the user's 2FA response - `twoFactorProvider` is set to the provider used for 2FA - `twoFactorRemember` is set based on whether the user chose to "remember" their 2FA response"

**Fact 8.** The requesting device is stored as a known device once the token request is validated

- [index.md:43](../../bitwarden-test-data/deep-dives/authentication/index.md#L43): "\| `deviceName` \| The string representation of the [`DeviceType`](https://github.com/bitwarden/clients/blob/main/libs/common/src/enums/device-type.enum.ts) for the requesting device. \| \| `deviceIdentifier` \| The unique identifier for the device, generated on the device when the application is installed. \| `twoFactorToken` \| For users who have two-fact…"
- [index.md:164](../../bitwarden-test-data/deep-dives/authentication/index.md#L164): "Once the request has been validated through the appropriate logic for the given grant type, the Identity API will generate a response. At Bitwarden, this response contains an `access_token` with claims and also a custom JSON object that contains essential information to start the vault"
- [index.md:169](../../bitwarden-test-data/deep-dives/authentication/index.md#L169): ":::info Known Device It is at this point, when the token request has been validated, that the requesting device is stored"

**Fact 9.** Password grants are validated by ResourceOwnerPasswordValidator: 2FA satisfied, access code valid for Login with Device, password hash matches, and the user is not in an organization that requires SSO

- [index.md:94](../../bitwarden-test-data/deep-dives/authentication/index.md#L94): "### Validating the request #### Password token validation (`ResourceOwnerPasswordValidator`)"
- [index.md:110](../../bitwarden-test-data/deep-dives/authentication/index.md#L110): "- The password is correct. This could be either: - The master password hash matches the database record for the user, or - The Login with Device access code has not expired and matches the server-side code on the"
- [index.md:130](../../bitwarden-test-data/deep-dives/authentication/index.md#L130): "\| Internal \| Used for communication between the API and Notifications services. This is only used for self-hosted installations, where notifications are sent directly to the SignalR notification hub instead of going to an Azure Queue. \| \| Organization \| Used for organizations to make changes on behalf of the organization and not individual users. \| \|…"

### Your corrections for BW-S2-001

- E2 identifier `/connect/token`: the shared IdentityServer token endpoint, not a Bitwarden-specific route; classify it as a generic framework term ([deep-dives/authentication/index.md:13](../../bitwarden-test-data/deep-dives/authentication/index.md#L13); [Duende token endpoint](https://docs.duendesoftware.com/identityserver/reference/v8/endpoints/token/)).
- E2 identifier `IUserTwoFactorTokenProvider`: an ASP.NET Core Identity interface, not a Bitwarden-specific name; classify it as a generic framework term ([deep-dives/authentication/two-factor-auth.md:52](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L52); [Microsoft interface reference](https://learn.microsoft.com/dotnet/api/microsoft.aspnetcore.identity.iusertwofactortokenprovider-1)).
- E4 fact 7 / identifier `twoFactorTokenProvider`: the sources conflict: the authentication overview lists `twoFactorTokenProvider`, while the dedicated 2FA guide specifies `twoFactorProvider`; do not treat both as verified wire-field names ([deep-dives/authentication/index.md:46](../../bitwarden-test-data/deep-dives/authentication/index.md#L46), [deep-dives/authentication/two-factor-auth.md:43](../../bitwarden-test-data/deep-dives/authentication/two-factor-auth.md#L43); [upstream request serialization](https://raw.githubusercontent.com/bitwarden/clients/main/libs/common/src/auth/models/request/identity-token/token.request.ts) corroborates `twoFactorProvider`).
- E4 fact 9: password validation requires either a matching master-password hash or a valid, unexpired Login-with-Device access code; the access-code check applies only when `authRequest` is present, not to every password login ([deep-dives/authentication/index.md:104](../../bitwarden-test-data/deep-dives/authentication/index.md#L104)).

Checked: yes


---

## BW-S2-002: Add server-side authorization checks for a new resource type

Source files: [deep-dives/authorization.md](../../bitwarden-test-data/deep-dives/authorization.md) (247 lines)

**Story.** As a server developer, I want to add authorization checks for a new resource type following the server's established pattern, so that users can only create, read, update and delete the resources they are permitted to.

**Acceptance criteria.**

1. The permitted operations on the resource are defined explicitly
2. A dedicated handler decides each operation and is registered with the framework
3. Controllers check authorization before mutating or returning the resource
4. Updates are authorized against the stored object, not the incoming request
5. A failed check is indistinguishable from a missing resource

### Identifiers (14)

| # | Identifier | Lines in the source files | Other documentation files with it | In the story text |
|---|---|---|---|---|
| 1 | `CipherOperationRequirement` | authorization.md: [16](../../bitwarden-test-data/deep-dives/authorization.md#L16), [20](../../bitwarden-test-data/deep-dives/authorization.md#L20), [21](../../bitwarden-test-data/deep-dives/authorization.md#L21), [22](../../bitwarden-test-data/deep-dives/authorization.md#L22), [23](../../bitwarden-test-data/deep-dives/authorization.md#L23) +2 | 0 | no |
| 2 | `CipherOperations` | authorization.md: [18](../../bitwarden-test-data/deep-dives/authorization.md#L18), [48](../../bitwarden-test-data/deep-dives/authorization.md#L48), [52](../../bitwarden-test-data/deep-dives/authorization.md#L52), [89](../../bitwarden-test-data/deep-dives/authorization.md#L89), [100](../../bitwarden-test-data/deep-dives/authorization.md#L100) +3 | 0 | no |
| 3 | `CipherAuthorizationHandler` | authorization.md: [32](../../bitwarden-test-data/deep-dives/authorization.md#L32), [65](../../bitwarden-test-data/deep-dives/authorization.md#L65) | 0 | no |
| 4 | `AuthorizeOrThrowAsync` | authorization.md: [80](../../bitwarden-test-data/deep-dives/authorization.md#L80), [89](../../bitwarden-test-data/deep-dives/authorization.md#L89), [100](../../bitwarden-test-data/deep-dives/authorization.md#L100), [111](../../bitwarden-test-data/deep-dives/authorization.md#L111), [131](../../bitwarden-test-data/deep-dives/authorization.md#L131) +2 | 0 | no |
| 5 | `AuthorizeAsync` | authorization.md: [73](../../bitwarden-test-data/deep-dives/authorization.md#L73) | 0 | no |
| 6 | `NotFoundException` | authorization.md: [76](../../bitwarden-test-data/deep-dives/authorization.md#L76) | 0 | no |
| 7 | `NotFoundError` | authorization.md: [81](../../bitwarden-test-data/deep-dives/authorization.md#L81) | 0 | no |
| 8 | `context.Succeed` | authorization.md: [38](../../bitwarden-test-data/deep-dives/authorization.md#L38), [57](../../bitwarden-test-data/deep-dives/authorization.md#L57) | 0 | no |
| 9 | `HandleRequirementAsync` | authorization.md: [37](../../bitwarden-test-data/deep-dives/authorization.md#L37), [41](../../bitwarden-test-data/deep-dives/authorization.md#L41) | 0 | no |
| 10 | `AuthorizationHandlerContext` | authorization.md: [41](../../bitwarden-test-data/deep-dives/authorization.md#L41) | 0 | no |
| 11 | `AddScoped<IAuthorizationHandler` | authorization.md: [65](../../bitwarden-test-data/deep-dives/authorization.md#L65) | 0 | no |
| 12 | `_authorizationService` | authorization.md: [73](../../bitwarden-test-data/deep-dives/authorization.md#L73), [89](../../bitwarden-test-data/deep-dives/authorization.md#L89), [100](../../bitwarden-test-data/deep-dives/authorization.md#L100), [111](../../bitwarden-test-data/deep-dives/authorization.md#L111), [131](../../bitwarden-test-data/deep-dives/authorization.md#L131) +2 | 0 | no |
| 13 | `ToCipher` | authorization.md: [88](../../bitwarden-test-data/deep-dives/authorization.md#L88) | 0 | no |
| 14 | `CipherResponseModel` | authorization.md: [102](../../bitwarden-test-data/deep-dives/authorization.md#L102) | 0 | no |

### Generic terms (4)

These are standard names. They do not count in the automated score.

| # | Term | Lines in the source files |
|---|---|---|
| 1 | `OperationAuthorizationRequirement` | authorization.md: [16](../../bitwarden-test-data/deep-dives/authorization.md#L16) |
| 2 | `AuthorizationHandler` | authorization.md: [29](../../bitwarden-test-data/deep-dives/authorization.md#L29), [32](../../bitwarden-test-data/deep-dives/authorization.md#L32), [41](../../bitwarden-test-data/deep-dives/authorization.md#L41) +1 |
| 3 | `IAuthorizationHandler` | authorization.md: [65](../../bitwarden-test-data/deep-dives/authorization.md#L65) |
| 4 | `ASP.NET Core resource-based authorization` | authorization.md: [5](../../bitwarden-test-data/deep-dives/authorization.md#L5) |

### Facts (8)

**Fact 1.** Server authorization uses ASP.NET Core resource-based authorization

- [authorization.md:3](../../bitwarden-test-data/deep-dives/authorization.md#L3): "Authorization logic decides whether a user is permitted to carry out an action. We use [ASP.NET Core resource-based authorization][resource-based-auth] for our server-side"
- [authorization.md:245](../../bitwarden-test-data/deep-dives/authorization.md#L245): "[adr]: ../adr/0022-server-authorization.md [resource-based-auth]: https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-8.0"

**Fact 2.** Operations are a subclass of OperationAuthorizationRequirement with a static class (e.g. CipherOperations.Create/Read/Update/Delete, Name = nameof(...))

- [authorization.md:16](../../bitwarden-test-data/deep-dives/authorization.md#L16): "public class CipherOperationRequirement : OperationAuthorizationRequirement { } public static class CipherOperations"
- [authorization.md:46](../../bitwarden-test-data/deep-dives/authorization.md#L46): "switch (requirement) { case not null when requirement == CipherOperations.Create:"
- [authorization.md:87](../../bitwarden-test-data/deep-dives/authorization.md#L87): "```cs var cipher = cipherRequestModel.ToCipher(); await _authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Create);"

**Fact 3.** The handler inherits AuthorizationHandler<TRequirement, TResource> and implements HandleRequirementAsync(AuthorizationHandlerContext, requirement, resource), calling context.Succeed(requirement) when authorized

- [authorization.md:37](../../bitwarden-test-data/deep-dives/authorization.md#L37): "4. Implement the `HandleRequirementAsync` method. It should handle all possible requirements, and call `context.Succeed` if the user is authorized:"
- [authorization.md:40](../../bitwarden-test-data/deep-dives/authorization.md#L40): "```cs protected override async Task HandleRequirementAsync(AuthorizationHandlerContext context, CipherOperationRequirement requirement, Cipher cipher)"
- [authorization.md:55](../../bitwarden-test-data/deep-dives/authorization.md#L55): "if (authorized) { context.Succeed(requirement);"

**Fact 4.** Handlers are registered with services.AddScoped<IAuthorizationHandler, XAuthorizationHandler>()

- [authorization.md:28](../../bitwarden-test-data/deep-dives/authorization.md#L28): "3. Define an an authorization handler for the operation and resource. It must inherit from the `AuthorizationHandler` class:"
- [authorization.md:31](../../bitwarden-test-data/deep-dives/authorization.md#L31): "```cs public class CipherAuthorizationHandler : AuthorizationHandler<CipherOperationRequirement, Cipher> {"
- [authorization.md:64](../../bitwarden-test-data/deep-dives/authorization.md#L64): "```cs services.AddScoped<IAuthorizationHandler, CipherAuthorizationHandler>(); ```"

**Fact 5.** Checks call _authorizationService.AuthorizeAsync(User, resource, operation) and throw NotFoundException on failure; the AuthorizeOrThrowAsync extension encapsulates this

- [authorization.md:72](../../bitwarden-test-data/deep-dives/authorization.md#L72): "```cs var authorizationResult = await _authorizationService.AuthorizeAsync(User, resource, operation); if (!authorizationResult.Succeeded)"
- [authorization.md:87](../../bitwarden-test-data/deep-dives/authorization.md#L87): "```cs var cipher = cipherRequestModel.ToCipher(); await _authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Create);"
- [authorization.md:111](../../bitwarden-test-data/deep-dives/authorization.md#L111): "await _authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Update); // Only update the cipher after the authorization check has passed"

**Fact 6.** Create: build the object from the request, authorize, then persist; Read: load from the database, authorize, then return the response model

- [authorization.md:87](../../bitwarden-test-data/deep-dives/authorization.md#L87): "```cs var cipher = cipherRequestModel.ToCipher(); await _authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Create);"
- [authorization.md:100](../../bitwarden-test-data/deep-dives/authorization.md#L100): "await _authorizationService.AuthorizeOrThrowAsync(User, cipher, CipherOperations.Read); return new CipherResponseModel(cipher);"
- [authorization.md:236](../../bitwarden-test-data/deep-dives/authorization.md#L236): "- caching the results of the first database read in the handler for subsequent use - note that handlers are scoped to the lifetime of the HTTP request - constructing a composite object (a DTO) as the resource that is passed into the handler, which"

**Fact 7.** Update: load the unedited object from the database, authorize, and only then apply the request's changes

- [authorization.md:105](../../bitwarden-test-data/deep-dives/authorization.md#L105): "### Update Read the **unedited** object from the database, then pass it to `AuthorizationService`."
- [authorization.md:118](../../bitwarden-test-data/deep-dives/authorization.md#L118): ":::danger Do **not** use the request object as the authorization input. It has been provided by the user and"
- [authorization.md:236](../../bitwarden-test-data/deep-dives/authorization.md#L236): "- caching the results of the first database read in the handler for subsequent use - note that handlers are scoped to the lifetime of the HTTP request - constructing a composite object (a DTO) as the resource that is passed into the handler, which"

**Fact 8.** Never use the request object as the authorization input — it is user-supplied and untrusted

- [authorization.md:118](../../bitwarden-test-data/deep-dives/authorization.md#L118): ":::danger Do **not** use the request object as the authorization input. It has been provided by the user and"
- [authorization.md:181](../../bitwarden-test-data/deep-dives/authorization.md#L181): "### Do not put validation logic in handlers Authorization determines whether the user is permitted to carry out the action, not whether the"
- [authorization.md:236](../../bitwarden-test-data/deep-dives/authorization.md#L236): "- caching the results of the first database read in the handler for subsequent use - note that handlers are scoped to the lifetime of the HTTP request - constructing a composite object (a DTO) as the resource that is passed into the handler, which"

### Your corrections for BW-S2-002

- E2 identifier `AuthorizeAsync`: a standard ASP.NET Core authorization API, not a Bitwarden-specific identifier; classify it as generic ([deep-dives/authorization.md:73](../../bitwarden-test-data/deep-dives/authorization.md#L73); [Microsoft resource-based authorization](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resource-based?view=aspnetcore-8.0)).
- E2 identifier `context.Succeed`: a standard ASP.NET Core authorization-handler call, not a Bitwarden-specific identifier; classify it as generic ([deep-dives/authorization.md:57](../../bitwarden-test-data/deep-dives/authorization.md#L57); [Microsoft resource-based authorization](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resource-based?view=aspnetcore-8.0)).
- E2 identifier `HandleRequirementAsync`: a standard ASP.NET Core authorization-handler override, not a Bitwarden-specific identifier; classify it as generic ([deep-dives/authorization.md:37](../../bitwarden-test-data/deep-dives/authorization.md#L37); [Microsoft resource-based authorization](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resource-based?view=aspnetcore-8.0)).
- E2 identifier `AuthorizationHandlerContext`: an ASP.NET Core framework type, not a Bitwarden-specific identifier; classify it as generic ([deep-dives/authorization.md:41](../../bitwarden-test-data/deep-dives/authorization.md#L41); [Microsoft resource-based authorization](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resource-based?view=aspnetcore-8.0)).
- E2 identifier `AddScoped<IAuthorizationHandler`: standard .NET dependency-injection and authorization APIs without a Bitwarden-specific handler name; classify it as generic ([deep-dives/authorization.md:65](../../bitwarden-test-data/deep-dives/authorization.md#L65); [Microsoft AddScoped reference](https://learn.microsoft.com/en-us/dotnet/api/microsoft.extensions.dependencyinjection.servicecollectionserviceextensions.addscoped)).
- E2 identifier `_authorizationService`: a conventional variable name also used in Microsoft's authorization example, not a Bitwarden-specific identifier; classify it as generic ([deep-dives/authorization.md:73](../../bitwarden-test-data/deep-dives/authorization.md#L73); [Microsoft MVC authorization example](https://learn.microsoft.com/en-us/aspnet/core/mvc/security/authorization/resource-based?view=aspnetcore-8.0)).
- E1 identifier `NotFoundError`: the source prose names it, but the adjacent code throws `NotFoundException`; this is a documentation inconsistency, so do not treat `NotFoundError` as a verified exception name for this authorization-failure path ([deep-dives/authorization.md:73](../../bitwarden-test-data/deep-dives/authorization.md#L73), [deep-dives/authorization.md:80](../../bitwarden-test-data/deep-dives/authorization.md#L80)).
- E4 criterion 3: the documentation states that authorization can be checked either in the controller endpoint or in the query/command class itself and that this remains an open topic, not exclusively in controllers ([deep-dives/authorization.md:164](../../bitwarden-test-data/deep-dives/authorization.md#L164)).

Checked: yes


---

## BW-S2-003: Implement master-password vault unlock with the SDK's safe primitives

Source files: [architecture/crypto-guide.md](../../bitwarden-test-data/architecture/crypto-guide.md) (186 lines)

**Story.** As a client developer, I want to implement vault unlock and authentication with the master password using the SDK's current high-level primitives, so that the user's key is protected correctly and legacy constructions are not reintroduced.

**Acceptance criteria.**

1. Password-protected key storage uses the high-level envelope rather than hand-built constructions
2. The value sent to the server for authentication is derived separately from the key used for unlock
3. Unlock keeps working when the account's key-derivation settings and email are synchronized
4. No new cryptographic code is added to the TypeScript clients
5. Brute-force attempts against the stored key are resisted

### Identifiers (14)

| # | Identifier | Lines in the source files | Other documentation files with it | In the story text |
|---|---|---|---|---|
| 1 | `PasswordProtectedKeyEnvelope` | crypto-guide.md: [146](../../bitwarden-test-data/architecture/crypto-guide.md#L146) | 0 | no |
| 2 | `MasterPasswordUnlockData` | crypto-guide.md: [152](../../bitwarden-test-data/architecture/crypto-guide.md#L152), [154](../../bitwarden-test-data/architecture/crypto-guide.md#L154) | 0 | no |
| 3 | `MasterPasswordAuthenticationData` | crypto-guide.md: [174](../../bitwarden-test-data/architecture/crypto-guide.md#L174) | 0 | no |
| 4 | `serverAuthorizationMasterKeyHash` | crypto-guide.md: [176](../../bitwarden-test-data/architecture/crypto-guide.md#L176), [183](../../bitwarden-test-data/architecture/crypto-guide.md#L183) | 0 | no |
| 5 | `MasterKey` | crypto-guide.md: [18](../../bitwarden-test-data/architecture/crypto-guide.md#L18), [159](../../bitwarden-test-data/architecture/crypto-guide.md#L159), [168](../../bitwarden-test-data/architecture/crypto-guide.md#L168), [176](../../bitwarden-test-data/architecture/crypto-guide.md#L176), [177](../../bitwarden-test-data/architecture/crypto-guide.md#L177) +1 | 1 | no |
| 6 | `DataEnvelope` | crypto-guide.md: [89](../../bitwarden-test-data/architecture/crypto-guide.md#L89) | 0 | no |
| 7 | `EncString` | crypto-guide.md: [16](../../bitwarden-test-data/architecture/crypto-guide.md#L16), [99](../../bitwarden-test-data/architecture/crypto-guide.md#L99), [106](../../bitwarden-test-data/architecture/crypto-guide.md#L106), [109](../../bitwarden-test-data/architecture/crypto-guide.md#L109), [115](../../bitwarden-test-data/architecture/crypto-guide.md#L115) +1 | 0 | no |
| 8 | `EncArrayBuffer` | crypto-guide.md: [115](../../bitwarden-test-data/architecture/crypto-guide.md#L115) | 0 | no |
| 9 | `UnsignedSharedKey` | crypto-guide.md: [17](../../bitwarden-test-data/architecture/crypto-guide.md#L17) | 0 | no |
| 10 | `CoseEncrypt0` | crypto-guide.md: [137](../../bitwarden-test-data/architecture/crypto-guide.md#L137) | 0 | no |
| 11 | `content-encryption-key` | crypto-guide.md: [57](../../bitwarden-test-data/architecture/crypto-guide.md#L57), [63](../../bitwarden-test-data/architecture/crypto-guide.md#L63), [64](../../bitwarden-test-data/architecture/crypto-guide.md#L64), [75](../../bitwarden-test-data/architecture/crypto-guide.md#L75), [94](../../bitwarden-test-data/architecture/crypto-guide.md#L94) +3 | 0 | no |
| 12 | `key-management team` | crypto-guide.md: [22](../../bitwarden-test-data/architecture/crypto-guide.md#L22) | 0 | no |
| 13 | `sdk-internal` | crypto-guide.md: [16](../../bitwarden-test-data/architecture/crypto-guide.md#L16), [17](../../bitwarden-test-data/architecture/crypto-guide.md#L17), [18](../../bitwarden-test-data/architecture/crypto-guide.md#L18), [89](../../bitwarden-test-data/architecture/crypto-guide.md#L89), [91](../../bitwarden-test-data/architecture/crypto-guide.md#L91) +5 | 0 | no |
| 14 | `bitwarden-crypto` | crypto-guide.md: [16](../../bitwarden-test-data/architecture/crypto-guide.md#L16), [17](../../bitwarden-test-data/architecture/crypto-guide.md#L17), [18](../../bitwarden-test-data/architecture/crypto-guide.md#L18), [89](../../bitwarden-test-data/architecture/crypto-guide.md#L89), [91](../../bitwarden-test-data/architecture/crypto-guide.md#L91) +3 | 0 | no |

### Generic terms (5)

These are standard names. They do not count in the automated score.

| # | Term | Lines in the source files |
|---|---|---|
| 1 | `PBKDF2` | crypto-guide.md: [162](../../bitwarden-test-data/architecture/crypto-guide.md#L162) |
| 2 | `Argon2id` | crypto-guide.md: [162](../../bitwarden-test-data/architecture/crypto-guide.md#L162) |
| 3 | `HKDF` | crypto-guide.md: [164](../../bitwarden-test-data/architecture/crypto-guide.md#L164) |
| 4 | `AES-256-CBC` | 0 lines |
| 5 | `HMAC` | crypto-guide.md: [165](../../bitwarden-test-data/architecture/crypto-guide.md#L165) |

### Facts (8)

**Fact 1.** Rule: don't roll your own cryptography; use the highest-level primitive available; reach out to the key-management team if none fits

- [crypto-guide.md:20](../../bitwarden-test-data/architecture/crypto-guide.md#L20): "created. Recently, high-level safe primitives were introduced that will move the complexity out of each team's ownership. These are not yet complete, and if a particular use-case is not covered by them, teams should reach out to the key-management team! The goal of these is to have most teams"
- [crypto-guide.md:23](../../bitwarden-test-data/architecture/crypto-guide.md#L23): "never have to think about cryptography, or having to do safety analysis, or to own any cryptographic construct or protocol. These high-level primitives abstract away all complex details and give teams a low-complexity, easy to use and hard to misuse interface to work with."
- [crypto-guide.md:32](../../bitwarden-test-data/architecture/crypto-guide.md#L32): "The primary rule here is: don't roll your own cryptography. Where possible, high level, safe tested and analyzed protocols and primitives need to be used. The higher level the primitive, the less likely that security bugs get introduced, and the less complexity to maintain and keep track of."

**Fact 2.** New cryptographic code belongs in the SDK, not the TypeScript clients (memory safety; newer APIs are SDK-only)

- [crypto-guide.md:21](../../bitwarden-test-data/architecture/crypto-guide.md#L21): "each team's ownership. These are not yet complete, and if a particular use-case is not covered by them, teams should reach out to the key-management team! The goal of these is to have most teams never have to think about cryptography, or having to do safety analysis, or to own any cryptographic"
- [crypto-guide.md:36](../../bitwarden-test-data/architecture/crypto-guide.md#L36): "extreme caution and oversight. Encryption in the TypeScript clients for new cases is deprecated. Any new cryptographic code should"
- [crypto-guide.md:39](../../bitwarden-test-data/architecture/crypto-guide.md#L39): "be written in the SDK, if possible. Existing use-cases can be continued in the TypeScript clients for now, but eventually will be migrated too. First, the SDK has better memory safety guarantees and prevents key material from being left behind in memory. Second, newer, safer APIs are not exposed"

**Fact 3.** Protect a key with a password using PasswordProtectedKeyEnvelope, which supports low-entropy passwords/PINs and handles brute-force protection

- [crypto-guide.md:145](../../bitwarden-test-data/architecture/crypto-guide.md#L145): "Use [PasswordProtectedKeyEnvelope](https://github.com/bitwarden/sdk-internal/blob/c60a5d794732d2c0fc203feb21ce5851d5325fe1/crates/bitwarden-crypto/src/safe/password_protected_key_envelope.rs) as described in the"
- [crypto-guide.md:148](../../bitwarden-test-data/architecture/crypto-guide.md#L148): "[example](https://github.com/bitwarden/sdk-internal/blob/c60a5d794732d2c0fc203feb21ce5851d5325fe1/crates/bitwarden-crypto/examples/protect_key_with_password.rs). This allows storing a key with a low-entropy password or PIN. The envelope handles brute-force protection."
- [crypto-guide.md:161](../../bitwarden-test-data/architecture/crypto-guide.md#L161): "Historically, the master-key was used to protect keys with passwords. The master key is derived from the user's master password using PBKDF2 or Argon2id with the user's email address used as the salt and the synchronized account KDF parameters used as input, producing a 256-bit key. This master key"

**Fact 4.** MasterPasswordUnlockData encapsulates master-password unlock; MasterPasswordAuthenticationData encapsulates authentication and carries the serverAuthorizationMasterKeyHash, KDF settings and salt

- [crypto-guide.md:154](../../bitwarden-test-data/architecture/crypto-guide.md#L154): "[MasterPasswordUnlockData](https://github.com/bitwarden/sdk-internal/blob/c60a5d794732d2c0fc203feb21ce5851d5325fe1/crates/bitwarden-core/src/key_management/master_password.rs#L46) is a struct that encapsulates the data needed to unlock a vault using a master password. It is currently backwards compatible to master-key based unlock, but this is not the case …"
- [crypto-guide.md:174](../../bitwarden-test-data/architecture/crypto-guide.md#L174): "[MasterPasswordAuthenticationData](https://github.com/bitwarden/sdk-internal/blob/c60a5d794732d2c0fc203feb21ce5851d5325fe1/crates/bitwarden-core/src/key_management/master_password.rs#L122). It encapsulates the data needed to authenticate using a master password. It contains the serverAuthorizationMasterKeyHash, the KDF settings and salt used. The cryptograp…"
- [crypto-guide.md:182](../../bitwarden-test-data/architecture/crypto-guide.md#L182): "The master-key used for unlock is also re-used for authentication. The serverAuthorizationMasterKeyHash is derived from the master-key using pbkdf2, with the password as a salt and 1 iteration applied. This hash is then sent to the server for authentication."

**Fact 5.** Legacy MasterKey: derived with PBKDF2 or Argon2id using the email as salt and the synchronized KDF parameters (256-bit), stretched with HKDF to 512 bits (256 AES-256-CBC + 256 HMAC) and used to encrypt the user symmetric key; new MasterKey usage is not supported and unsynchronized email/KDF settings break decryption

- [crypto-guide.md:162](../../bitwarden-test-data/architecture/crypto-guide.md#L162): "the user's master password using PBKDF2 or Argon2id with the user's email address used as the salt and the synchronized account KDF parameters used as input, producing a 256-bit key. This master key is then expanded using HKDF into a 512-bit stretched master key, 256-bit of which are used as an"
- [crypto-guide.md:168](../../bitwarden-test-data/architecture/crypto-guide.md#L168): "New usage of MasterKey is not supported. When interacting with it, please be aware that synchronization issues of the email (salt) or kdf settings will lead to a failure of decryption."
- [crypto-guide.md:176](../../bitwarden-test-data/architecture/crypto-guide.md#L176): "serverAuthorizationMasterKeyHash, the KDF settings and salt used. The cryptography is the same as for MasterKey based authentication, but the abstraction prevents authentication issues resulting from unsynchronized state."

**Fact 6.** serverAuthorizationMasterKeyHash is derived from the master key with PBKDF2 using the password as salt and 1 iteration

- [crypto-guide.md:161](../../bitwarden-test-data/architecture/crypto-guide.md#L161): "Historically, the master-key was used to protect keys with passwords. The master key is derived from the user's master password using PBKDF2 or Argon2id with the user's email address used as the salt and the synchronized account KDF parameters used as input, producing a 256-bit key. This master key"
- [crypto-guide.md:174](../../bitwarden-test-data/architecture/crypto-guide.md#L174): "[MasterPasswordAuthenticationData](https://github.com/bitwarden/sdk-internal/blob/c60a5d794732d2c0fc203feb21ce5851d5325fe1/crates/bitwarden-core/src/key_management/master_password.rs#L122). It encapsulates the data needed to authenticate using a master password. It contains the serverAuthorizationMasterKeyHash, the KDF settings and salt used. The cryptograp…"
- [crypto-guide.md:182](../../bitwarden-test-data/architecture/crypto-guide.md#L182): "The master-key used for unlock is also re-used for authentication. The serverAuthorizationMasterKeyHash is derived from the master-key using pbkdf2, with the password as a salt and 1 iteration applied. This hash is then sent to the server for authentication."

**Fact 7.** Documents/structs: use DataEnvelope (versioning, hides sizes) with a content-encryption-key; EncStrings per field are deprecated for new use; files must use a content-encryption-key (EncArrayBuffer today)

- [crypto-guide.md:57](../../bitwarden-test-data/architecture/crypto-guide.md#L57): "A content-encryption-key is a per-item key that encrypts a single piece of data. It is created with said data, and re-created (a new, randomly sampled key is created) when the data changes. The purpose is to decouple the data from any upstream keys used to protect or share it."
- [crypto-guide.md:99](../../bitwarden-test-data/architecture/crypto-guide.md#L99): "EncStrings have been used for this process. Instead of protecting the document as a whole, they protected individual fields on the document. These are no longer recommended for new use-cases. There are a few reasons, such as performance impact of many small decrypt operations, overhead of"
- [crypto-guide.md:115](../../bitwarden-test-data/architecture/crypto-guide.md#L115): "Existing attachments are protected using an EncArrayBuffer. This is just an EncString, but encoded slightly differently. Again, a content-encryption-key is usually used, but not enforced. When encrypting files for new purposes, a content-encryption-key **MUST** be used. Consider that with the"

**Fact 8.** Keys protected by other keys currently use EncStrings; a CoseEncrypt0 message with key ids and context binding is planned

- [crypto-guide.md:99](../../bitwarden-test-data/architecture/crypto-guide.md#L99): "EncStrings have been used for this process. Instead of protecting the document as a whole, they protected individual fields on the document. These are no longer recommended for new use-cases. There are a few reasons, such as performance impact of many small decrypt operations, overhead of"
- [crypto-guide.md:131](../../bitwarden-test-data/architecture/crypto-guide.md#L131): "Currently EncStrings are used to protect keys with other symmetric keys. The SDK contains high-level functions for doing this as shown in this [example](https://github.com/bitwarden/sdk-internal/blob/95e329ada87369bb984040b03024ef298f95e5e2/crates/bitwarden-crypto/src/store/context.rs#L210)."
- [crypto-guide.md:137](../../bitwarden-test-data/architecture/crypto-guide.md#L137): "In the future, a CoseEncrypt0 message with more context will be provided that supports advertising the contained key id, so that the server can validate key relationships, along with an abstraction around this. Further, strong context binding / separation into namespaces will be provided."

### Your corrections for BW-S2-003

- E2 identifier `CoseEncrypt0`: a standard COSE structure represented by a public library type, not a Bitwarden-specific identifier; classify it as generic ([architecture/crypto-guide.md:137](../../bitwarden-test-data/architecture/crypto-guide.md#L137); [coset type reference](https://google.github.io/coset/rust/coset/struct.CoseEncrypt0.html); [RFC 9052 section 5.2](https://www.rfc-editor.org/rfc/rfc9052.html#section-5.2)).
- E2 identifier `content-encryption-key`: standard cryptographic terminology, not a Bitwarden-specific identifier; classify it as generic ([architecture/crypto-guide.md:55](../../bitwarden-test-data/architecture/crypto-guide.md#L55); [RFC 7516 section 2](https://www.rfc-editor.org/rfc/rfc7516.html#section-2)).
- E2 identifier `key-management team`: a generic organizational role description, not a project-specific technical identifier; do not count it as a project-specific identifier ([architecture/crypto-guide.md:21](../../bitwarden-test-data/architecture/crypto-guide.md#L21)).
- E4 criterion 2: the documentation states that the `master-key` used for unlock is re-used for authentication and that `serverAuthorizationMasterKeyHash` is derived from that `master-key` (with PBKDF2, password as salt, 1 iteration), not derived separately from the unlock key ([architecture/crypto-guide.md:182](../../bitwarden-test-data/architecture/crypto-guide.md#L182)).
- E4 fact 2: preserve the source's qualifier that new cryptographic code should be written in the SDK if possible; existing TypeScript use cases are explicitly allowed to continue temporarily ([architecture/crypto-guide.md:38](../../bitwarden-test-data/architecture/crypto-guide.md#L38)).
- E4 fact 7: the mandatory content-encryption-key rule applies to files encrypted for new purposes; existing EncArrayBuffer attachments usually use such a key, but the source explicitly says this is not enforced ([architecture/crypto-guide.md:115](../../bitwarden-test-data/architecture/crypto-guide.md#L115)).

Checked: yes


---

## BW-S2-004: Unlock the vault with a passkey instead of the master password

Source files: [deep-dives/passkeys/implementations/relying-party/prf.md](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md) (116 lines), [deep-dives/passkeys/credentials.md](../../bitwarden-test-data/deep-dives/passkeys/credentials.md) (113 lines)

**Story.** As a user, I want to log in and unlock my vault with a passkey alone, without typing a master password, on platforms that support it, so that my vault stays end-to-end encrypted while login gets simpler.

**Acceptance criteria.**

1. Registration offers passkey-based decryption only when the authenticator and platform support it
2. The secret derived from the passkey never leaves the client
3. Rotating the account encryption key does not require touching every registered passkey
4. Login falls back to the master password when the passkey cannot supply the secret
5. Integrity of the stored key material is verified before any decryption

### Identifiers (10)

| # | Identifier | Lines in the source files | Other documentation files with it | In the story text |
|---|---|---|---|---|
| 1 | `prf` | prf.md: [11](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L11), [12](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L12), [21](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L21), [23](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L23), [32](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L32) +2 | 2 | no |
| 2 | `hmac-secret` | prf.md: [40](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L40) | 1 | no |
| 3 | `EncryptionKey(PrivateKey)` | prf.md: [65](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L65), [69](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L69), [99](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L99) | 0 | no |
| 4 | `PublicKey(UserSymmetricKey)` | prf.md: [66](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L66), [69](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L69), [100](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L100) | 0 | no |
| 5 | `UserSymmetricKey(PublicKey)` | prf.md: [67](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L67), [69](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L69) | 0 | no |
| 6 | `credentialId` | credentials.md: [41](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L41), [78](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L78), [81](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L81), [96](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L96) | 2 | no |
| 7 | `rpId` | credentials.md: [43](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L43), [99](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L99) | 2 | no |
| 8 | `userHandle` | credentials.md: [49](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L49) | 2 | no |
| 9 | `allowCredentials` | credentials.md: [78](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L78) | 0 | no |
| 10 | `residentKey` | credentials.md: [88](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L88) | 0 | no |

### Generic terms (6)

These are standard names. They do not count in the automated score.

| # | Term | Lines in the source files |
|---|---|---|
| 1 | `WebAuthn` | prf.md: [12](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L12), [23](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L23), [26](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L26) +2; credentials.md: [14](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L14), [88](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L88) |
| 2 | `HKDF` | prf.md: [59](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L59), [104](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L104) |
| 3 | `AES-256` | prf.md: [59](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L59) |
| 4 | `RSA` | prf.md: [64](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L64), [65](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L65), [66](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L66) +6 |
| 5 | `MAC` | prf.md: [60](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L60), [105](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L105) |
| 6 | `user verification` | prf.md: [55](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L55) |

### Facts (9)

**Fact 1.** The WebAuthn prf client extension (optionally built on the hmac-secret authenticator extension) yields a per-credential secret, hashed with an RP-provided salt into a 32-byte value returned with the assertion

- [prf.md:11](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L11): "Passkeys inherently provide the mechanism for authentication. The `prf` extension introduced in the WebAuthn [specification](https://w3c.github.io/webauthn/#prf-extension) provides the framework necessary for passkeys to be used for decryption as well."
- [prf.md:23](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L23): "The `prf` client extension specifies how a WebAuthn client can supply the output from a pseudo-random function ("PRF") that is unique to each credential. The secret that this function generates is hashed with a salt provided by the relying party to produce a 32-byte value that is"
- [prf.md:38](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L38): "authenticator, while a client extension involves only the client. The `prf` client extension _can_ be built on top of the the `hmac-secret` authenticator extension,"

**Fact 2.** At registration the attestation response is checked for PRF support; enabling encryption requires an extra assertion, so users may be prompted for user verification more than once

- [prf.md:49](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L49): "When a passkey is registered for use with Bitwarden, we interrogate the attestation response to see if PRF is supported. If so, we allow the user to choose to enable encryption."
- [prf.md:54](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L54): "If the user chooses to enable encryption, we request an assertion from the authenticator, which will provide the key. (This is why you may be prompted multiple times to provide user verification when registering a PRF-capable passkey.)"
- [prf.md:88](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L88): "When a user chooses to authenticate with a passkey, an assertion is requested from the authenticator. If the passkey is registered for encryption, and the [platform supports it](#what-if-i-am-prompted-for-my-master-password-when-using-a-prf-enabled-passkey),"

**Fact 3.** The 32-byte PRF output is stretched with HKDF to 64 bytes: 32 for AES-256 encryption, 32 for the MAC

- [prf.md:21](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L21): "a key from the passkey. Fortunately, the `prf` extension provides exactly this functionality. The `prf` client extension specifies how a WebAuthn client can supply the output from a"
- [prf.md:58](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L58): "The 32-byte key returned from the authenticator is then stretched to a 64-byte two-part key using HKDF. The first 32 bytes will serve as the AES-256 encryption key and the second 32 bytes will serve as a message authentication code (MAC)."
- [prf.md:104](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L104): "1. The PRF key from the credential is stretched with HKDF. 2. The resultant 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first. 3. The RSA private key is used to decrypt the user's symmetric key."

**Fact 4.** A per-credential RSA key pair is created; the server stores EncryptionKey(PrivateKey), PublicKey(UserSymmetricKey) and UserSymmetricKey(PublicKey); the PRF key never leaves the client

- [prf.md:64](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L64): "1. Create an RSA public/private key pair, specific to this credential. 2. Encrypt the RSA private key with the encryption key, producing `EncryptionKey(PrivateKey)` 3. Encrypt the user's symmetric key with the RSA public key, producing `PublicKey(UserSymmetricKey)`"
- [prf.md:67](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L67): "4. Encrypt the RSA public key with the user's symmetric key, producing `UserSymmetricKey(PublicKey)` `EncryptionKey(PrivateKey)`, `PublicKey(UserSymmetricKey)`, and `UserSymmetricKey(PublicKey)` are"
- [prf.md:99](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L99): "- The PRF-encrypted RSA private key (`EncryptionKey(PrivateKey)`) - The RSA public key-encrypted user symmetric key (`PublicKey(UserSymmetricKey)`)"

**Fact 5.** The RSA pair exists so the user symmetric key can be rotated by re-encrypting with each credential's public key without accessing each PRF key

- [prf.md:62](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L62): "Once we have this encryption key, we can encrypt the user's symmetric key as follows: 1. Create an RSA public/private key pair, specific to this credential."
- [prf.md:79](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L79): "to the PRF keys for each registered credential. The use of a public/private key pair allows the user to re-encrypt the new symmetric key with the public key, with the assurance that only the holder of the private key can decrypt it, and without having to provide access to the PRF key for each"
- [prf.md:99](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L99): "- The PRF-encrypted RSA private key (`EncryptionKey(PrivateKey)`) - The RSA public key-encrypted user symmetric key (`PublicKey(UserSymmetricKey)`)"

**Fact 6.** On login the assertion is sent to the server without the PRF key; after validation the server returns EncryptionKey(PrivateKey) and PublicKey(UserSymmetricKey)

- [prf.md:64](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L64): "1. Create an RSA public/private key pair, specific to this credential. 2. Encrypt the RSA private key with the encryption key, producing `EncryptionKey(PrivateKey)` 3. Encrypt the user's symmetric key with the RSA public key, producing `PublicKey(UserSymmetricKey)`"
- [prf.md:69](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L69): "`EncryptionKey(PrivateKey)`, `PublicKey(UserSymmetricKey)`, and `UserSymmetricKey(PublicKey)` are persisted on the server and associated with the registered passkey. Note that the PRF key does **not** leave the client at any point, to ensure zero-knowledge encryption."
- [prf.md:99](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L99): "- The PRF-encrypted RSA private key (`EncryptionKey(PrivateKey)`) - The RSA public key-encrypted user symmetric key (`PublicKey(UserSymmetricKey)`)"

**Fact 7.** Decryption: stretch the PRF key with HKDF, validate the MAC, decrypt the RSA private key, decrypt the user symmetric key, decrypt the vault

- [prf.md:58](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L58): "The 32-byte key returned from the authenticator is then stretched to a 64-byte two-part key using HKDF. The first 32 bytes will serve as the AES-256 encryption key and the second 32 bytes will serve as a message authentication code (MAC)."
- [prf.md:99](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L99): "- The PRF-encrypted RSA private key (`EncryptionKey(PrivateKey)`) - The RSA public key-encrypted user symmetric key (`PublicKey(UserSymmetricKey)`)"
- [prf.md:104](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L104): "1. The PRF key from the credential is stretched with HKDF. 2. The resultant 32-bit encryption key is used to decrypt the RSA private key, with MAC validation taking place first. 3. The RSA private key is used to decrypt the user's symmetric key."

**Fact 8.** PRF support varies by authenticator and platform; if prompted for the master password, use the same OS and browser as at registration

- [prf.md:88](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L88): "When a user chooses to authenticate with a passkey, an assertion is requested from the authenticator. If the passkey is registered for encryption, and the [platform supports it](#what-if-i-am-prompted-for-my-master-password-when-using-a-prf-enabled-passkey),"
- [prf.md:111](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L111): "### What if I am prompted for my master password when using a PRF-enabled passkey? Support for PRF varies greatly across authenticators and platforms. Only when all members of the"
- [prf.md:114](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L114): "WebAuthn assertion ceremony support PRF can Bitwarden obtain the key necessary for decryption. If you registered a passkey with PRF support, but you are prompted for your master password on login, make sure you are using the same operating system and browser that you used during registration."

**Fact 9.** A credential comprises credentialId, rpId (defaults to the effective domain) and privateKey, optionally userHandle and userName

- [credentials.md:41](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L41): "- `credentialId` - Binary data sequence that uniquely identifies the credential. It is either a random value, or an encrypted version of the credential (see [Storage Modes](#storage-modality)). - `rpId` - The identifier of the RP for which the credential was created. By default assigned the"
- [credentials.md:49](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L49): "- `userHandle` - Binary data sequence that uniquely identifies the user account. This data is opaque for anyone other than the RP. It is used to associate a credential with a specific user account. - `userName` - A human-readable name for the user account. This can be used to display the user"
- [credentials.md:96](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L96): "`credentialId`, meaning that the RP does not need to identify the user first. As a result, an authenticator that can handle discoverable credentials can create assertion"

### Your corrections for BW-S2-004

- E2 identifier `prf`: a WebAuthn/FIDO extension name, not a Bitwarden-specific identifier; classify it as generic ([deep-dives/passkeys/implementations/relying-party/prf.md:11](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L11), [deep-dives/passkeys/implementations/relying-party/prf.md:40](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L40); [W3C WebAuthn specification](https://www.w3.org/TR/webauthn-3/)).
- E2 identifier `hmac-secret`: a WebAuthn/FIDO extension name, not a Bitwarden-specific identifier; classify it as generic ([deep-dives/passkeys/implementations/relying-party/prf.md:11](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L11), [deep-dives/passkeys/implementations/relying-party/prf.md:40](../../bitwarden-test-data/deep-dives/passkeys/implementations/relying-party/prf.md#L40); [W3C WebAuthn specification](https://www.w3.org/TR/webauthn-3/)).
- E2 identifier `credentialId`: a standard WebAuthn/FIDO credential or API name, not a Bitwarden-specific identifier; classify it as generic ([deep-dives/passkeys/credentials.md:39](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L39), [deep-dives/passkeys/credentials.md:78](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L78); [W3C WebAuthn specification](https://www.w3.org/TR/webauthn-3/)).
- E2 identifier `rpId`: a standard WebAuthn/FIDO credential or API name, not a Bitwarden-specific identifier; classify it as generic ([deep-dives/passkeys/credentials.md:39](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L39), [deep-dives/passkeys/credentials.md:78](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L78); [W3C WebAuthn specification](https://www.w3.org/TR/webauthn-3/)).
- E2 identifier `userHandle`: a standard WebAuthn/FIDO credential or API name, not a Bitwarden-specific identifier; classify it as generic ([deep-dives/passkeys/credentials.md:39](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L39), [deep-dives/passkeys/credentials.md:78](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L78); [W3C WebAuthn specification](https://www.w3.org/TR/webauthn-3/)).
- E2 identifier `allowCredentials`: a standard WebAuthn/FIDO credential or API name, not a Bitwarden-specific identifier; classify it as generic ([deep-dives/passkeys/credentials.md:39](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L39), [deep-dives/passkeys/credentials.md:78](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L78); [W3C WebAuthn specification](https://www.w3.org/TR/webauthn-3/)).
- E2 identifier `residentKey`: a standard WebAuthn/FIDO credential or API name, not a Bitwarden-specific identifier; classify it as generic ([deep-dives/passkeys/credentials.md:39](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L39), [deep-dives/passkeys/credentials.md:78](../../bitwarden-test-data/deep-dives/passkeys/credentials.md#L78); [W3C WebAuthn specification](https://www.w3.org/TR/webauthn-3/)).

Checked: yes


---

## BW-S2-005: Rotate an organization API key used for machine-to-machine access

Source files: [architecture/server.md](../../bitwarden-test-data/architecture/server.md) (99 lines), [deep-dives/authentication/index.md](../../bitwarden-test-data/deep-dives/authentication/index.md) (320 lines)

**Story.** As a backend developer, I want to implement rotation of an organization's API key that automation uses for machine-to-machine access, following the server's architectural conventions, so that a compromised key can be replaced without affecting user logins.

**Acceptance criteria.**

1. The write operation that rotates the key is separated from the read operation that fetches it, following the server's pattern
2. The operation exposes a single public entry point and takes and returns whole domain objects
3. Automation authenticates with the rotated key through the documented grant and receives organization-scoped access
4. The server validates organization credentials differently from user and installation credentials

### Identifiers (14)

| # | Identifier | Lines in the source files | Other documentation files with it | In the story text |
|---|---|---|---|---|
| 1 | `RotateOrganizationApiKeyCommand` | server.md: [17](../../bitwarden-test-data/architecture/server.md#L17), [29](../../bitwarden-test-data/architecture/server.md#L29), [40](../../bitwarden-test-data/architecture/server.md#L40) | 0 | no |
| 2 | `IRotateOrganizationApiKeyCommand` | server.md: [40](../../bitwarden-test-data/architecture/server.md#L40) | 0 | no |
| 3 | `RotateApiKeyAsync` | server.md: [42](../../bitwarden-test-data/architecture/server.md#L42) | 0 | no |
| 4 | `GetOrganizationApiKeyQuery` | server.md: [21](../../bitwarden-test-data/architecture/server.md#L21), [80](../../bitwarden-test-data/architecture/server.md#L80) | 0 | no |
| 5 | `IGetOrganizationApiKeyQuery` | server.md: [80](../../bitwarden-test-data/architecture/server.md#L80) | 0 | no |
| 6 | `GetOrganizationApiKeyAsync` | server.md: [82](../../bitwarden-test-data/architecture/server.md#L82) | 0 | no |
| 7 | `OrganizationApiKey` | server.md: [17](../../bitwarden-test-data/architecture/server.md#L17), [21](../../bitwarden-test-data/architecture/server.md#L21), [29](../../bitwarden-test-data/architecture/server.md#L29), [40](../../bitwarden-test-data/architecture/server.md#L40), [42](../../bitwarden-test-data/architecture/server.md#L42) +2 | 0 | no |
| 8 | `OrganizationApiKeyType` | server.md: [82](../../bitwarden-test-data/architecture/server.md#L82) | 0 | no |
| 9 | `CustomTokenRequestValidator` | index.md: [116](../../bitwarden-test-data/deep-dives/authentication/index.md#L116), [148](../../bitwarden-test-data/deep-dives/authentication/index.md#L148) | 0 | no |
| 10 | `ClientStore` | index.md: [135](../../bitwarden-test-data/deep-dives/authentication/index.md#L135), [136](../../bitwarden-test-data/deep-dives/authentication/index.md#L136), [137](../../bitwarden-test-data/deep-dives/authentication/index.md#L137) | 0 | no |
| 11 | `api.organization` | index.md: [73](../../bitwarden-test-data/deep-dives/authentication/index.md#L73) | 0 | no |
| 12 | `InternalIdentityKey` | index.md: [144](../../bitwarden-test-data/deep-dives/authentication/index.md#L144) | 0 | no |
| 13 | `Command Query Separation` | server.md: [7](../../bitwarden-test-data/architecture/server.md#L7), [9](../../bitwarden-test-data/architecture/server.md#L9) | 0 | no |
| 14 | `primitive obsession` | server.md: [65](../../bitwarden-test-data/architecture/server.md#L65), [86](../../bitwarden-test-data/architecture/server.md#L86) | 0 | no |

### Generic terms (6)

These are standard names. They do not count in the automated score.

| # | Term | Lines in the source files |
|---|---|---|
| 1 | `client_credentials` | index.md: [66](../../bitwarden-test-data/deep-dives/authentication/index.md#L66), [134](../../bitwarden-test-data/deep-dives/authentication/index.md#L134), [201](../../bitwarden-test-data/deep-dives/authentication/index.md#L201) |
| 2 | `client_id` | index.md: [58](../../bitwarden-test-data/deep-dives/authentication/index.md#L58), [71](../../bitwarden-test-data/deep-dives/authentication/index.md#L71), [73](../../bitwarden-test-data/deep-dives/authentication/index.md#L73) +4 |
| 3 | `client_secret` | index.md: [72](../../bitwarden-test-data/deep-dives/authentication/index.md#L72), [143](../../bitwarden-test-data/deep-dives/authentication/index.md#L143), [144](../../bitwarden-test-data/deep-dives/authentication/index.md#L144) +2 |
| 4 | `CQS` | server.md: [7](../../bitwarden-test-data/architecture/server.md#L7), [9](../../bitwarden-test-data/architecture/server.md#L9), [98](../../bitwarden-test-data/architecture/server.md#L98) +1 |
| 5 | `access_token` | index.md: [132](../../bitwarden-test-data/deep-dives/authentication/index.md#L132), [160](../../bitwarden-test-data/deep-dives/authentication/index.md#L160), [165](../../bitwarden-test-data/deep-dives/authentication/index.md#L165) +5 |
| 6 | `sub` | index.md: [21](../../bitwarden-test-data/deep-dives/authentication/index.md#L21), [129](../../bitwarden-test-data/deep-dives/authentication/index.md#L129), [207](../../bitwarden-test-data/deep-dives/authentication/index.md#L207) +5 |

### Facts (7)

**Fact 1.** The server uses Command Query Separation: commands are write operations (e.g. RotateOrganizationApiKeyCommand), queries are reads (e.g. GetOrganizationApiKeyQuery) and must not change state

- [server.md:15](../../bitwarden-test-data/architecture/server.md#L15): "### Commands vs. queries **Commands** are write operations, e.g. `RotateOrganizationApiKeyCommand`. They change the state of"
- [server.md:21](../../bitwarden-test-data/architecture/server.md#L21): "**Queries** are read operations, e.g. `GetOrganizationApiKeyQuery`. They should only return a value and should never change the state of the system."
- [server.md:27](../../bitwarden-test-data/architecture/server.md#L27): "Each query or command should have a single responsibility. For example: delete a user, get a license file, rotate an API key. They are designed around verbs or actions (e.g. `RotateOrganizationApiKeyCommand`), not domains or entities (e.g. `ApiKeyService`)."

**Fact 2.** Commands and queries are named after actions, expose only public methods that run the complete action, and follow fetch → validate → act → side effects → return

- [server.md:27](../../bitwarden-test-data/architecture/server.md#L27): "Each query or command should have a single responsibility. For example: delete a user, get a license file, rotate an API key. They are designed around verbs or actions (e.g. `RotateOrganizationApiKeyCommand`), not domains or entities (e.g. `ApiKeyService`)."
- [server.md:34](../../bitwarden-test-data/architecture/server.md#L34): "### Structure of a command A command is just a class. The class, interface and public method should be named after the action."
- [server.md:47](../../bitwarden-test-data/architecture/server.md#L47): "``` The command should only expose public methods that run the complete action. It should not have"

**Fact 3.** Example signatures: RotateApiKeyAsync(OrganizationApiKey) on IRotateOrganizationApiKeyCommand; GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType) on IGetOrganizationApiKeyQuery

- [server.md:27](../../bitwarden-test-data/architecture/server.md#L27): "Each query or command should have a single responsibility. For example: delete a user, get a license file, rotate an API key. They are designed around verbs or actions (e.g. `RotateOrganizationApiKeyCommand`), not domains or entities (e.g. `ApiKeyService`)."
- [server.md:40](../../bitwarden-test-data/architecture/server.md#L40): "public class RotateOrganizationApiKeyCommand : IRotateOrganizationApiKeyCommand { public async Task<OrganizationApiKey> RotateApiKeyAsync(OrganizationApiKey organizationApiKey)"
- [server.md:80](../../bitwarden-test-data/architecture/server.md#L80): "public interface IGetOrganizationApiKeyQuery { Task<OrganizationApiKey> GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType organizationApiKeyType);"

**Fact 4.** Avoid primitive obsession: take and return whole objects (User) rather than ids; prefer overloads to many optional parameters

- [server.md:64](../../bitwarden-test-data/architecture/server.md#L64): "Some teams have defined their own request and result objects to pass data to and from commands and validators. This is optional but can be useful to avoid primitive obsession and have strongly typed interfaces."
- [server.md:86](../../bitwarden-test-data/architecture/server.md#L86): "### Avoid [primitive obsession](https://refactoring.guru/smells/primitive-obsession) Where practical, your commands and queries should take and return whole objects (e.g. `User`) rather"
- [server.md:89](../../bitwarden-test-data/architecture/server.md#L89): "than individual properties (e.g. `userId`). ### Avoid excessive optional parameters"

**Fact 5.** API login uses grant_type client_credentials with client_id and client_secret; scope is api.organization when client_id starts with 'organization', otherwise api

- [index.md:71](../../bitwarden-test-data/deep-dives/authentication/index.md#L71): "\| `client_id` \| `client_id` provided by API client \| \| `client_secret` \| `client_secret` provided by API client \| \| `scope` \| `api.organization` if the `client_id` starts with “organization”, `api` otherwise \|"
- [index.md:134](../../bitwarden-test-data/deep-dives/authentication/index.md#L134): "The different API client types all have different validation. The key to `client_credentials` grant type validation is the `ClientStore` that is built in to IdentityServer (and [overridden](https://github.com/bitwarden/server/blob/main/src/Identity/IdentityServer/ClientStore.cs)"
- [index.md:143](../../bitwarden-test-data/deep-dives/authentication/index.md#L143): "\| Installation \| Ensure that the provided `client_secret` matches the installation key for the installation ID provided in `client_id`. \| \| Internal \| Ensure that the provided `client_secret` matches the `InternalIdentityKey` configured in Global Settings. If Identity and API are sharing the same configuration, these will match by definition. \| \| Org…"

**Fact 6.** client_credentials requests are validated by CustomTokenRequestValidator via the overridden IdentityServer ClientStore; organization clients are validated by matching client_secret to the key stored for the organization id, installation clients to the installation key, internal clients to InternalIdentityKey, user clients to the user's API key

- [index.md:134](../../bitwarden-test-data/deep-dives/authentication/index.md#L134): "The different API client types all have different validation. The key to `client_credentials` grant type validation is the `ClientStore` that is built in to IdentityServer (and [overridden](https://github.com/bitwarden/server/blob/main/src/Identity/IdentityServer/ClientStore.cs)"
- [index.md:137](../../bitwarden-test-data/deep-dives/authentication/index.md#L137): "in our code). The `ClientStore` is queried on each request in the .NET request middleware pipeline to find the client for a given `client_id` from the request."
- [index.md:144](../../bitwarden-test-data/deep-dives/authentication/index.md#L144): "\| Internal \| Ensure that the provided `client_secret` matches the `InternalIdentityKey` configured in Global Settings. If Identity and API are sharing the same configuration, these will match by definition. \| \| Organization \| Ensure that the provided `client_secret` matches the installation key for the organization ID provided in `client_id`. \| \| Use…"

**Fact 7.** For organization clients the access_token's sub claim is the organization ID

- [index.md:130](../../bitwarden-test-data/deep-dives/authentication/index.md#L130): "\| Internal \| Used for communication between the API and Notifications services. This is only used for self-hosted installations, where notifications are sent directly to the SignalR notification hub instead of going to an Azure Queue. \| \| Organization \| Used for organizations to make changes on behalf of the organization and not individual users. \| \|…"
- [index.md:247](../../bitwarden-test-data/deep-dives/authentication/index.md#L247): "The response contains a JWT `access_token` that contains user claims and that can be provided on subsequent API requests to authenticate the user, as well as a `refresh_token` that can be used to request a new `access_token` without prompting the user to authenticate again."
- [index.md:251](../../bitwarden-test-data/deep-dives/authentication/index.md#L251): "The claims on the `access_token` are used to initialize the user's `AccountProfile` in state, and the `access_token` and `refresh_token` are stored on the `AccountTokens` in state for use on subsequent API requests."

### Your corrections for BW-S2-005

- E2 identifier `ClientStore`: an IdentityServer framework store name reused by Bitwarden's implementation, not a Bitwarden-specific identifier; classify the unqualified name as generic ([deep-dives/authentication/index.md:134](../../bitwarden-test-data/deep-dives/authentication/index.md#L134); [Duende example](https://docs.duendesoftware.com/identityserver/troubleshooting/#identityserveroptionsemitstaticaudienceclaim-and-token-validation)).
- E2 identifier `Command Query Separation`: a general software-design pattern, not a Bitwarden-specific identifier; classify it as generic consistently with `CQS` ([architecture/server.md:7](../../bitwarden-test-data/architecture/server.md#L7); [Martin Fowler on CQS](https://martinfowler.com/bliki/CommandQuerySeparation.html)).
- E2 identifier `primitive obsession`: a general code-smell name, not a Bitwarden-specific identifier; classify it as generic ([architecture/server.md:86](../../bitwarden-test-data/architecture/server.md#L86); [Fowler and Beck's definition](https://www.informit.com/articles/article.aspx?p=2952392&seqNum=11)).
- E4 fact 2: fetch, validate, state change, side effects and return is the usual command workflow, not a query workflow; queries must not change state, and their classes and methods are named after the data queried ([architecture/server.md:21](../../bitwarden-test-data/architecture/server.md#L21), [architecture/server.md:49](../../bitwarden-test-data/architecture/server.md#L49), [architecture/server.md:68](../../bitwarden-test-data/architecture/server.md#L68)).
- E4 criterion 2 / fact 3: the documentation states that commands and queries should take and return whole objects "where practical" and recommends method overloading for multiple entry points; the documented query example `GetOrganizationApiKeyAsync(Guid organizationId, OrganizationApiKeyType organizationApiKeyType)` itself takes a primitive `Guid` and enum rather than a whole domain object ([architecture/server.md:82](../../bitwarden-test-data/architecture/server.md#L82), [architecture/server.md:88](../../bitwarden-test-data/architecture/server.md#L88), [architecture/server.md:93](../../bitwarden-test-data/architecture/server.md#L93)).
- E4 fact 6: the documentation table at `index.md:145` actually says `Ensure that the provided client_secret matches the installation key for the organization ID provided in client_id` (an upstream documentation copy-paste typo saying "installation key" instead of organization API key) ([deep-dives/authentication/index.md:145](../../bitwarden-test-data/deep-dives/authentication/index.md#L145)).

Checked: yes

