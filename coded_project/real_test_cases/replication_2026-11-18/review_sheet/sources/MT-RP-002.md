# Passages for story MT-RP-002

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: admin_moderation.md > Add 1.2.3.4 to the blacklist

Section: Add 1.2.3.4 to the blacklist

sudo ipset add spambots 1.2.3.4

## Source 2: admin_moderation.md > Add firewall rule based on the blacklist

Section: Add firewall rule based on the blacklist

sudo iptables -I INPUT 1 -m set --match-set spambots src -j DROP
```

Be careful not to lock yourself out of your machine.

## Source 3: admin_moderation.md > Add firewall rule based on the blacklist > Webhooks for moderation-level events {#report-events-webhook}

Section: Add firewall rule based on the blacklist > Webhooks for moderation-level events {#report-events-webhook}

[Webhooks](../webhooks) can be created to facilitate automation through the
moderation API by notifying applications about system events in real-time. This
also enables integrations with chat apps like Discord, IRC and Slack, helping
moderator coordination.

## Source 4: admin_moderation.md > Announcements

Section: Announcements

To communicate server-related events or notices to your users, you can use the "Announcements" feature from within the admin/moderation area.

To send an announcement, navigate to "Administration -> Announcements", and select "New announcement". On the form, fill in at least the text of the announcement, and optionally any related date information. Announcements can be published immediately, or scheduled for later publication. Once an announcement is published it will show up in the announcements feed of users within the application.

If you'd like to also email users about the announcement, choose "Notify users" from the announcements listing, check the preview, and click "Send" (you can optionally send yourself a preview email first). These emails cannot be opted out of by users, so use the feature for important notices only.

## Source 5: admin_moderation.md > Create blacklist named "spambots"

Section: Create blacklist named "spambots"

sudo ipset create spambots nethash

## Source 6: admin_moderation.md > Install ipset

Section: Install ipset

sudo apt install ipset

## Source 7: admin_moderation.md > Moderating entire websites {#server-wide-moderation}

Section: Moderating entire websites {#server-wide-moderation}

Because individually moderating a large volume of users from a misbehaving server can be exhausting, it is possible to pre-emptively moderate against all users from that particular server using a so-called **domain block**, which comes with several different levels of severity. Go to **Preferences** &gt; **Moderation** &gt; **Federation**, then click "Add new domain block" to block a server.

## Source 8: admin_moderation.md > Moderating entire websites {#server-wide-moderation} > Blocklist {#blocklist}

Section: Moderating entire websites {#server-wide-moderation} > Blocklist {#blocklist}

A "blocklist" is a file that contains a list of servers that have been identified as problematic by other administrators, and may include comments describing the problematic content. You can import blocklists to block those servers from interacting with your Mastodon server.

After you have downloaded a blocklist, go to **Preferences** &gt; **Moderation** &gt; **Federation**, then click "Import". Select the blocklist's `.csv` file, then click "Upload". Mastodon will give you the chance to review the list, and you can de-select individual servers if desired. When you have finished, click "Import" to block the selected servers.

You can also click "Export" to backup your Mastodon server's blocklist or share it with other administrators.

Note that by default, users of a suspended server will still be able to view posts from the suspending server. To change this default behavior, server admins can set the `AUTHORIZED_FETCH` environment variable - see the documentation for [configuring your environment](../config/).

## Source 9: admin_moderation.md > Moderating entire websites {#server-wide-moderation} > Limit {#limit-server}

Section: Moderating entire websites {#server-wide-moderation} > Limit {#limit-server}

Equivalent to [limiting](#limit-user) all past and future accounts from the server. Previously known as "silencing". Notably, this will automatically turn all follows from the limited server into follow requests, even if the followed account does not require approving followers.

## Source 10: admin_moderation.md > Moderating entire websites {#server-wide-moderation} > Reject media {#reject-media}

Section: Moderating entire websites {#server-wide-moderation} > Reject media {#reject-media}

With this option active, no files from the server will be processed locally. That includes avatars, headers, emojis and media attachments.

## Source 11: admin_moderation.md > Moderating entire websites {#server-wide-moderation} > Suspend {#suspend-server}

Section: Moderating entire websites {#server-wide-moderation} > Suspend {#suspend-server}

Equivalent to [suspending](#suspend-user) all past and future accounts from the server. No content from the server will be stored locally except for usernames.

Suspending a server will remove all existing follow relationships between local accounts and accounts on the suspended server. They will not be restored in case the remote server is un-suspended later.

## Source 12: admin_moderation.md > Moderating individual users {#individual-moderation}

Section: Moderating individual users {#individual-moderation}

Moderation in Mastodon is always applied locally, i.e. as seen from the particular server. An admin or moderator on one server cannot affect a user on another server, they can only affect the local copy on their own server.

As of v3.5.0, all default user moderation decisions will notify the affected user by email. The user can access an appeal page, where they can submit one appeal within 20 days of the decision. Moderators can approve or reject the appeal.

## Source 13: admin_moderation.md > Moderating individual users {#individual-moderation} > Freeze {#freeze-user}

Section: Moderating individual users {#individual-moderation} > Freeze {#freeze-user}

A Mastodon account can be frozen. This prevents the user from doing anything with the account, but all of the content is still there untouched. This limitation is reversible; the account can be unfrozen at any time. This limitation is only available for local users on your server.

When a user's account is frozen, they are redirected to their **Account Settings** page, where the following message is displayed:

> You can no longer login to your account or use it in any other way, but your profile and other data remains intact.

When the user's account is unfrozen, normal functionality resumes.

## Source 14: admin_moderation.md > Moderating individual users {#individual-moderation} > Limit {#limit-user}

Section: Moderating individual users {#individual-moderation} > Limit {#limit-user}

Previously known as "silencing". A limited account is hidden from all other users on that instance, except for its followers. All of the content is still there, and it can still be found via search, mentions, and following, but the content is invisible publicly. Notifications about activities from limited accounts will be handled according to account-level notification preferences (which default to "filter" for limited accounts).

If a limited account attempts to follow a user on that instance, the follow is converted into a follow request.

At this moment, limit does not affect federation. A locally limited account is *not* limited automatically on other servers. Account limitations are reversible.

## Source 15: admin_moderation.md > Moderating individual users {#individual-moderation} > Sensitive {#sensitive-user}

Section: Moderating individual users {#individual-moderation} > Sensitive {#sensitive-user}

When an account is marked as sensitive, all media that the user posts will be automatically [marked as sensitive](https://docs.joinmastodon.org/user/posting/#cw).

## Source 16: admin_moderation.md > Moderating individual users {#individual-moderation} > Suspend {#suspend-user}

Section: Moderating individual users {#individual-moderation} > Suspend {#suspend-user}

A Mastodon suspension means the account is effectively deleted. The account no longer appears in search, the profile page is gone, and all of the posts, uploads, followers, and all other data are removed publicly. However, all the data is available in the admin back-end for a period of 30 days from suspension. This is to give the user an opportunity to work with instance admins to resolve any potential issues and have the account re-instated.

If the account is reinstated within the 30-day period, the user's profile and all posts become publicly accessible again. However, cross-server follow relationships may be broken upon suspension and will not be automatically restored when the account is reinstated. If the 30-day period lapses, **all** of the user's data is permanently purged from the instance. Admins also have the option to immediately delete the user's account data at any point during the 30-day period.

Once the data has been deleted, whether that is after the 30-day period, or if an admin has force deleted it, the account can still be un-suspended. However, the account will have no data (statuses, profile information, avatar or header image) associated with it.

For remote accounts, suspending will make them unfollow any local account. Those relationships are not restored in case the remote account is unsuspended, even within the 30-day time window.

Note that by default, users suspended by a server will still be able to view posts from that server. To change this default behavior, server admins can set the `AUTHORIZED_FETCH` environment variable - see the documentation for [configuring your environment](../config/).

## Source 17: admin_moderation.md > Spam-fighting measures {#spam-fighting-measures}

Section: Spam-fighting measures {#spam-fighting-measures}

There are a few baseline measures for preventing spam in Mastodon:

* Signing up requires confirming an e-mail address
* Signing up is rate-limited by IP

However, dedicated spammers will get through that. The other measure you can employ is **e-mail domain blacklisting**. During sign-up, Mastodon resolves the given e-mail address for an A or MX record, i.e. the IP address of the e-mail server, and checks that IP address against a dynamically stored blacklist.

## Source 18: admin_moderation.md > Spam-fighting measures {#spam-fighting-measures} > Blocking by e-mail server {#blocking-by-e-mail-server}

Section: Spam-fighting measures {#spam-fighting-measures} > Blocking by e-mail server {#blocking-by-e-mail-server}

Spammers will often use different e-mail domains so it looks like they are using a lot of different e-mail servers that would all be difficult to blacklist separately. However, sometimes all of those domains resolve to a single e-mail server IP. If you see a lot of spammers signing up at the same time, you can check for this, either using an online DNS lookup tool, or the Linux `dig` utility, e.g. `dig example.com` will return all DNS A records for that Domain. If you notice the IP is the same for all domains, you can add it to the e-mail domain blacklist.

## Source 19: announcement.rb:34 > announcement.rb:34

### code search hit (pattern: 'before.*publish|pre_publish|pre_publish_status')
File: app/models/announcement.rb:34
```
before_validation :set_published, on: :create
```

## Source 20: terms_of_service_spec.rb:94 > terms_of_service_spec.rb:94

### code search hit (pattern: 'before.*publish|pre_publish|pre_publish_status')
File: spec/models/terms_of_service_spec.rb:94
```
let(:user_before) { Fabricate(:user, created_at: published_at - 2.days) }
```

## Source 21: terms_of_service_spec.rb:95 > terms_of_service_spec.rb:95

### code search hit (pattern: 'before.*publish|pre_publish|pre_publish_status')
File: spec/models/terms_of_service_spec.rb:95
```
let(:user_before_unconfirmed) { Fabricate(:user, created_at: published_at - 2.days, confirmed_at: nil) }
```

## Source 22: user.rb:124 > user.rb:124

### code search hit (pattern: 'trigger_webhook')
File: app/models/user.rb:124
```
after_create_commit :trigger_webhooks
```

## Source 23: user.rb:529 > user.rb:529

### code search hit (pattern: 'trigger_webhook')
File: app/models/user.rb:529
```
def trigger_webhooks
```

## Source 24: user_posting.md > Attachments {#attachments}

Section: Attachments {#attachments}

You can attach either files or a poll to your status.

## Source 25: user_posting.md > Attachments {#attachments} > Files {#media}

Section: Attachments {#attachments} > Files {#media}

file can be attached, per post. #### Editing media {#edit} {{< figure src="assets/edit-media.png" caption="Edit media to add a media description (ALT text) or choose a focal point for the preview thumbnail" >}}

By clicking the "Edit" link on the attachment thumbnail, you can load a modal which will allow adding a media description or changing the focal point. Although optional, it is a good idea to add media descriptions that briefly describe what is in contained in the media. These descriptions will be shown when the media fails to load for any reason, or when accessed by screen readers and other assistive technology. Setting the focal point is also optional, but can make preview thumbnails looks better when they are not shown in a 16:9 aspect ratio.

## Source 26: user_posting.md > Attachments {#attachments} > Files {#media}

Section: Attachments {#attachments} > Files {#media}

{{< figure src="assets/compose-media-attachment.png" width="50%" caption="New post with a thumbnail for attached media, with an Edit button for additional options" >}}

Click the photo stack to attach a file to your post. You can attach the following:

* **Images** (PNG, JPG, HEIF, WEBP, AVIF) **up to 16MB**. Images will be downscaled to 8.3 megapixels (enough for a 3840x2160 image). Up to 4 images can be attached, per post.
* **Animated GIFs** (GIFV) **up to 16MB** are converted to soundless MP4s. GIF dimensions must be less than 1MP (1280x720). You can also upload soundless MP4 and WebM files, which will be looped in clients the same way as an animated GIF. Only one animated GIF can be attached, per post.
  * Static GIF files have the same limits applied to them as animated GIF files. If you are having issues uploading these images, you will need to convert it to another supported image format.
* **Videos** (MP4, M4V, MOV, WebM) **up to 99MB**. Video will be transcoded to H.264 MP4 with a maximum bitrate of 1300kbps and framerate of 120fps. Only one video can be attached, per post.
* **Audio** (MP3, OGG, WAV, FLAC, OPUS, AAC, M4A, 3GP) **up to 99MB**. Audio will be transcoded to MP3 using V2 VBR (roughly 192kbps). Only one audio file can be attached, per post.

#### Editing media {#edit}

{{< figure src="assets/edit-media.png" caption="Edit media to add a media description (ALT text) or choose a focal point for the preview thumbnail" >}}

## Source 27: user_posting.md > Attachments {#attachments} > Polls {#polls}

Section: Attachments {#attachments} > Polls {#polls}

{{< figure src="assets/compose-polls.png" width="50%" caption="New post with a poll in a 'pick one' style, that expires after one day" >}}

Click the bar graph icon to attach a poll to your post.

* You can add up to 4 choices. Each choice can be up to 25 characters.
* Polls default to pick-one/single-choice. Click on the radio button to switch your poll to any-of/multiple-choice checkboxes.
* Polls can be set to expire in 5 minutes, 30 minutes, 1 hour, 6 hours, 1 day, 3 days, or 7 days.

## Source 28: user_posting.md > Content Warnings {#cw}

Section: Content Warnings {#cw}

{{< figure src="assets/status-cw.png" width="50%" caption="Expanded post with a content warning that also has attached images obscured" >}}

One feature that Mastodon provides that you may not have seen on other social networks is the option to attach a content warning to your posts. When a content warning is included, the status content will be collapsed by default, and only the Content Warning will be shown, similarly to an email subject line or a "read more" break. This can be used to add a summary or subject for your post, to collapse long posts, or to otherwise provide context or setup for the body of the post.

When media is attached, a checkbox appears to allow you to "mark media as sensitive". This hides the full media behind a blurred thumbnail by default. Adding a CW to a post automatically marks the media as sensitive as well.

## Source 29: user_posting.md > General

{{< figure src="assets/compose-with-cw.png" width="50%" caption="Compose form with optional Content Warning enabled" >}}

## Source 30: user_posting.md > Text {#text}

Section: Text {#text}

The main body of each status update can be composed using the text field. The default character limit is 500 characters.
