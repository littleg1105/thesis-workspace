# Passages for story MT-RP-005

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: account_conversation.rb:102 > account_conversation.rb:102

### code search hit (pattern: 'wait|retry|cooldown|duration')
File: app/models/account_conversation.rb:102
```
retry
```

## Source 2: account_conversation.rb:84 > account_conversation.rb:84

### code search hit (pattern: 'wait|retry|cooldown|duration')
File: app/models/account_conversation.rb:84
```
retry
```

## Source 3: admin_config.md > External authentication {#external-authentication} > PAM {#pam}

Section: External authentication {#external-authentication} > PAM {#pam}

#### `PAM_ENABLED`

#### `PAM_EMAIL_DOMAIN`

#### `PAM_DEFAULT_SERVICE`

#### `PAM_CONTROLLED_SERVICE`

## Source 4: admin_config.md > Limits {#limits} > Sessions

Section: Limits {#limits} > Sessions

#### `MAX_SESSION_ACTIVATIONS`

Defines the maximum number of browser sessions allowed per user, which defaults to 10. If a new browser session is created and the limit is exceeded, the oldest session is deleted, resulting in the user being logged out of that session.

## Source 5: admin_moderation.md > Add firewall rule based on the blacklist > Webhooks for moderation-level events {#report-events-webhook}

Section: Add firewall rule based on the blacklist > Webhooks for moderation-level events {#report-events-webhook}

[Webhooks](../webhooks) can be created to facilitate automation through the
moderation API by notifying applications about system events in real-time. This
also enables integrations with chat apps like Discord, IRC and Slack, helping
moderator coordination.

## Source 6: admin_moderation.md > Announcements

Section: Announcements

To communicate server-related events or notices to your users, you can use the "Announcements" feature from within the admin/moderation area.

To send an announcement, navigate to "Administration -> Announcements", and select "New announcement". On the form, fill in at least the text of the announcement, and optionally any related date information. Announcements can be published immediately, or scheduled for later publication. Once an announcement is published it will show up in the announcements feed of users within the application.

If you'd like to also email users about the announcement, choose "Notify users" from the announcements listing, check the preview, and click "Send" (you can optionally send yourself a preview email first). These emails cannot be opted out of by users, so use the feature for important notices only.

## Source 7: admin_moderation.md > Create blacklist named "spambots"

Section: Create blacklist named "spambots"

sudo ipset create spambots nethash

## Source 8: admin_moderation.md > Install ipset

Section: Install ipset

sudo apt install ipset

## Source 9: admin_moderation.md > Moderating individual users {#individual-moderation}

Section: Moderating individual users {#individual-moderation}

Moderation in Mastodon is always applied locally, i.e. as seen from the particular server. An admin or moderator on one server cannot affect a user on another server, they can only affect the local copy on their own server.

As of v3.5.0, all default user moderation decisions will notify the affected user by email. The user can access an appeal page, where they can submit one appeal within 20 days of the decision. Moderators can approve or reject the appeal.

## Source 10: admin_moderation.md > Moderating individual users {#individual-moderation} > Freeze {#freeze-user}

Section: Moderating individual users {#individual-moderation} > Freeze {#freeze-user}

A Mastodon account can be frozen. This prevents the user from doing anything with the account, but all of the content is still there untouched. This limitation is reversible; the account can be unfrozen at any time. This limitation is only available for local users on your server.

When a user's account is frozen, they are redirected to their **Account Settings** page, where the following message is displayed:

> You can no longer login to your account or use it in any other way, but your profile and other data remains intact.

When the user's account is unfrozen, normal functionality resumes.

## Source 11: admin_moderation.md > Moderating individual users {#individual-moderation} > Limit {#limit-user}

Section: Moderating individual users {#individual-moderation} > Limit {#limit-user}

Previously known as "silencing". A limited account is hidden from all other users on that instance, except for its followers. All of the content is still there, and it can still be found via search, mentions, and following, but the content is invisible publicly. Notifications about activities from limited accounts will be handled according to account-level notification preferences (which default to "filter" for limited accounts).

If a limited account attempts to follow a user on that instance, the follow is converted into a follow request.

At this moment, limit does not affect federation. A locally limited account is *not* limited automatically on other servers. Account limitations are reversible.

## Source 12: admin_moderation.md > Moderating individual users {#individual-moderation} > Sensitive {#sensitive-user}

Section: Moderating individual users {#individual-moderation} > Sensitive {#sensitive-user}

When an account is marked as sensitive, all media that the user posts will be automatically [marked as sensitive](https://docs.joinmastodon.org/user/posting/#cw).

## Source 13: admin_moderation.md > Moderating individual users {#individual-moderation} > Suspend {#suspend-user}

Section: Moderating individual users {#individual-moderation} > Suspend {#suspend-user}

A Mastodon suspension means the account is effectively deleted. The account no longer appears in search, the profile page is gone, and all of the posts, uploads, followers, and all other data are removed publicly. However, all the data is available in the admin back-end for a period of 30 days from suspension. This is to give the user an opportunity to work with instance admins to resolve any potential issues and have the account re-instated.

If the account is reinstated within the 30-day period, the user's profile and all posts become publicly accessible again. However, cross-server follow relationships may be broken upon suspension and will not be automatically restored when the account is reinstated. If the 30-day period lapses, **all** of the user's data is permanently purged from the instance. Admins also have the option to immediately delete the user's account data at any point during the 30-day period.

Once the data has been deleted, whether that is after the 30-day period, or if an admin has force deleted it, the account can still be un-suspended. However, the account will have no data (statuses, profile information, avatar or header image) associated with it.

For remote accounts, suspending will make them unfollow any local account. Those relationships are not restored in case the remote account is unsuspended, even within the 30-day time window.

Note that by default, users suspended by a server will still be able to view posts from that server. To change this default behavior, server admins can set the `AUTHORIZED_FETCH` environment variable - see the documentation for [configuring your environment](../config/).

## Source 14: spec_security.md > Signed HTTP requests {#http}

Section: Signed HTTP requests {#http}

{{< caption-link url="https://github.com/mastodon/mastodon/blob/main/app/lib/request.rb" caption="app/lib/request.rb" >}}

HTTP signature headers are a way to cryptographically sign HTTP messages. Mastodon requires the use of HTTP signatures in order to validate that any activity received was authored by the actor generating it. When secure mode is enabled, all GET requests require HTTP signatures as well.

## Source 15: spec_security.md > Signed HTTP requests {#http} > HTTP Message Signatures (RFC9421) {#http-message-signatures}

Section: Signed HTTP requests {#http} > HTTP Message Signatures (RFC9421) {#http-message-signatures}

**Version history:**\
4.4.0 - added support for validating signatures, but not enabled by default\
4.5.0 - enabled support for validating signatures by default

Since Mastodon implemented HTTP Signatures this draft specification has been overhauled, released as [RFC9421](https://www.rfc-editor.org/rfc/rfc9421.html) and renamed to "HTTP Message Signatures".

Mastodon 4.4.0 added support for incoming HTTP requests to be signed with RFC9421-compatible signatures, but required the `http_message_signatures` feature flag to be enabled. Mastodon 4.5.0 removes the feature flag and enables this support by default.

The biggest difference to the HTTP Signatures standard described above is that HTTP Message Signatures use *two* separate HTTP headers, `Signature` and `Signature-Input`:

```http
Signature-Input: sig1=("@method" "@target-uri" "content-digest");created=1748341414;keyid="https://my.example.com/actor#main-key" 
Signature: sig1=:Y2FiYW...IxNGRiZDk4ZA==:
```

`Signature-Input` includes parameters, like the `keyid` and a `created` timestamp, and the different components that need to be signed. These can be HTTP headers and so-called "derived components" like the HTTP method (`@method`) or URL (`@target-uri`) used for the request.

`Signature` only includes the actual signature(s).

Mastodon has the following requirements for RFC9421-compatible signatures:

* Only a single signature is supported 
* The `created` parameter MUST be present
* The `@method` and `@target-uri` "derived components" MUST be signed
* A `Content-Digest` header ([RFC9530](https://datatracker.ietf.org/doc/html/rfc9530)) MUST be present and signed
* The only supported algorithm is still [RSASSA-PKCS1-v1_5 Using SHA-256](https://www.rfc-editor.org/rfc/rfc9421.html#name-rsassa-pkcs1-v1_5-using-sha)

To learn more about HTTP Message Signatures please refer to:

## Source 16: spec_security.md > Signed HTTP requests {#http} > HTTP Message Signatures (RFC9421) {#http-message-signatures}

Section: Signed HTTP requests {#http} > HTTP Message Signatures (RFC9421) {#http-message-signatures}

Using SHA-256](https://www.rfc-editor.org/rfc/rfc9421.html#name-rsassa-pkcs1-v1_5-using-sha) To learn more about HTTP Message Signatures please refer to:

* [RFC9421](https://www.rfc-editor.org/rfc/rfc9421.html) for all the details
* [HTTP Message Signatures Sandbox](https://httpsig.org/) for an interactive playground and a list of libraries implementing RFC9421

## Source 17: spec_security.md > Signed HTTP requests {#http} > HTTP Signatures {#http-signatures}

Section: Signed HTTP requests {#http} > HTTP Signatures {#http-signatures}

Historically, Mastodon uses a proposed draft standard called [HTTP Signatures](https://datatracker.ietf.org/doc/html/draft-cavage-http-signatures). This is a specification for signing HTTP messages by using a `Signature:` header with your HTTP request.

For any HTTP request incoming to Mastodon, the Signature header should be attached:

```http
Signature: keyId="https://my.example.com/actor#main-key",headers="(request-target) host date",signature="Y2FiYW...IxNGRiZDk4ZA=="
```

The three parts of the `Signature:` header can be broken down like so:

```http
Signature:
  keyId="https://my.example.com/actor#main-key",
  headers="(request-target) host date",
  signature="Y2FiYW...IxNGRiZDk4ZA=="
```

The `keyId` should correspond to the actor and the key being used to generate the `signature`, whose value is equal to all parameters in `headers` concatenated together and signed by the key, then Base64-encoded. See [ActivityPub > Public key]({{< relref "activitypub#publicKey" >}}) for more information on actor keys. An example key looks like this:

## Source 18: spec_security.md > Signed HTTP requests {#http} > HTTP Signatures {#http-signatures}

Section: Signed HTTP requests {#http} > HTTP Signatures {#http-signatures}

that they sent this request by signing `(request-target)`, `Host:`, and `Date:` with their private key linked at `keyId`, resulting in the provided `signature`. ##### Signing POST requests and the Digest header {#digest}

When making a POST request to Mastodon, you must calculate the RSA-SHA256 digest hash of your request's body and include this hash (in base64 encoding) within the `Digest:` header. The `Digest:` header must also be included within the `headers` parameter of the `Signature:` header. For example:

```http
POST /users/username/inbox HTTP/1.1
HOST: mastodon.example
Date: 18 Dec 2019 10:08:46 GMT
Digest: sha-256=hcK0GZB1BM4R0eenYrj9clYBuyXs/lemt5iWRYmIX0A=
Signature: keyId="https://my.example.com/actor#main-key",headers="(request-target) host date digest",signature="Y2FiYW...IxNGRiZDk4ZA=="
Content-Type: application/ld+json; profile="https://www.w3.org/ns/activitystreams"

{
  "@context": "https://www.w3.org/ns/activitystreams",
  "actor": "https://my.example.com/actor",
  "type": "Create",
  "object": {
    "type": "Note",
    "content": "Hello!"
  },
  "to": "https://mastodon.example/users/username"
}
```

#### Verifying HTTP signatures {#http-verify}

{{< caption-link url="https://github.com/mastodon/mastodon/blob/main/app/controllers/concerns/signature_verification.rb" caption="app/controllers/concerns/signature_verification.rb" >}}

Consider the following request:

## Source 19: spec_security.md > Signed HTTP requests {#http} > HTTP Signatures {#http-signatures}

Section: Signed HTTP requests {#http} > HTTP Signatures {#http-signatures}

together and signed by the key, then Base64-encoded. See [ActivityPub > Public key]({{< relref "activitypub#publicKey" >}}) for more information on actor keys. An example key looks like this:

```json
"publicKey": {
    "id": "https://my.example.com/actor#main-key",
    "owner": "https://my.example.com/actor",
    "publicKeyPem": "-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAvXc4vkECU2/CeuSo1wtn\nFoim94Ne1jBMYxTZ9wm2YTdJq1oiZKif06I2fOqDzY/4q/S9uccrE9Bkajv1dnkO\nVm31QjWlhVpSKynVxEWjVBO5Ienue8gND0xvHIuXf87o61poqjEoepvsQFElA5ym\novljWGSA/jpj7ozygUZhCXtaS2W5AD5tnBQUpcO0lhItYPYTjnmzcc4y2NbJV8hz\n2s2G8qKv8fyimE23gY1XrPJg+cRF+g4PqFXujjlJ7MihD9oqtLGxbu7o1cifTn3x\nBfIdPythWu5b4cujNsB3m3awJjVmx+MHQ9SugkSIYXV0Ina77cTNS0M2PYiH1PFR\nTwIDAQAB\n-----END PUBLIC KEY-----\n"
 },
```

See also: [https://blog.joinmastodon.org/2018/07/how-to-make-friends-and-verify-requests/](https://blog.joinmastodon.org/2018/07/how-to-make-friends-and-verify-requests/)

#### Creating HTTP signatures {#http-sign}

To create an HTTP signature, you will have to define which headers are being hashed and signed. For example, consider the following GET request:

## Source 20: tag.rb:105 > tag.rb:105

### code search hit (pattern: 'wait|retry|cooldown|duration')
File: app/models/tag.rb:105
```
max_score_at && max_score_at >= Trends.tags.options[:max_score_cooldown].ago && max_score_at < 1.day.ago
```

## Source 21: user_mailer.rb:25 > user_mailer.rb:25

### code search hit (pattern: 'login|auth|authenticate|signin')
File: app/mailers/user_mailer.rb:25
```
return unless @resource.active_for_authentication?
```

## Source 22: user_mailer.rb:38 > user_mailer.rb:38

### code search hit (pattern: 'login|auth|authenticate|signin')
File: app/mailers/user_mailer.rb:38
```
return unless @resource.active_for_authentication?
```
