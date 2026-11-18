# Passages for story DC-RP-004

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: 03-code-internals/16-authentication-method.md > General

Continuing from https://meta.discourse.org/t/future-social-authentication-improvements/94691...

We are now in the process of moving all 'associated account' information into a single database table. This will help to significantly reduce duplicated logic, and allow quicker development in the future. For example, [migrating our core twitter logic](https://github.com/discourse/discourse/commit/160d29b18a0ff68f0cdc152b9d5f461869190b7e) to the new system reduced the number of lines of code from 136 to just 24 :tada:.

This post isn't designed to be a step-by-step instruction manual for adding a new authentication provider, but it will aim to provide an overview, pointing to the relevant source code where necessary.

## Source 2: 03-code-internals/16-authentication-method.md > `ManagedAuthenticator` in details

Section: `ManagedAuthenticator` in details

You might need to work on something special for authentication. And you would like to know more about `ManagedAuthenticator`. Basically, it has several operations, options, and controls how the data will be used.

Discourse manages user information with two controllers. `Users::OmniauthCallbacksController` manages the payload once OAuth2 authentication is done. `after_authenticate` is called here. `can_connect_existing_user?` is also used here.
There are some private methods you can read to understand how different data fields work.

```rb
if authenticator.can_connect_existing_user? && current_user
  @auth_result = authenticator.after_authenticate(auth, existing_account: current_user)
else
  @auth_result = authenticator.after_authenticate(auth)
end
```

`UsersController` has `revoke_account` which uses `can_revoke?` and `revoke`. But for the `revoke` method to work remotely, you need to build your own implementation.

`UserAuthenticator` is a service class helping authenticate (verifying email confirmation or OAuth2 path) users. `after_create_account` is called here.

The core logic remains at `after_authenticate` with `Auth::Result` data class. We follow data structure here. `extra_data` will be passed to `after_create_account` for creating related records.

```rb
result.extra_data = {
  provider: auth_token[:provider],
  uid: auth_token[:uid],
  info: auth_token[:info],
  extra: auth_token[:extra],
  credentials: auth_token[:credentials]
}
```

It will try to match and connects to an existing account.

You might wonder why automatic account creation is possible but there is no `User.create`. This is done in `UsersController#create`.

```rb
authentication = UserAuthenticator.new(user, session)
```

The user is a fresh instance will be populated by session data which is prepared by the auth provider. Trust me, it's just magic.
[/details]

---

## Source 3: 03-code-internals/16-authentication-method.md > `ManagedAuthenticator` in details > Migration to the new system

Section: `ManagedAuthenticator` in details > Migration to the new system

To provide a seamless switch to the new system, data should be migrated from the old storage location. For core authentication providers, this may be dedicated tables. For plugins, this may be `plugin_store_rows`, or `oauth2_user_infos`. The minimum data required in a `user_associated_accounts` row is `provider_name`, `provider_uid` and `user_id`. For an example migration see:

https://github.com/discourse/discourse/blob/master/db/migrate/20181207141900_migrate_twitter_user_info.rb

Once the `ManagedAuthenticator` system has been released to the stable branch with v2.2.0, we will begin migrating official authentication **plugins**. At this point, a `plugin_store_row` migration example will be added here.

## Source 4: 03-code-internals/22-app-events-triggers.md > AppEvents > List of AppEvent Triggers > calendar

Section: AppEvents > List of AppEvent Triggers > calendar

#### calendar:create-invitee-status [:link:](https://github.com/discourse/discourse/blob/main/plugins/discourse-calendar/assets/javascripts/discourse/components/discourse-post-event/status.gjs#L70)

| Position | Argument          | Type     | Always Present | Description |
| -------- | ----------------- | -------- | -------------- | ----------- |
| 1        | objectArg1        | object   | True           | -           |
| -        | objectArg1.status | variable | True           | -           |
| -        | objectArg1.postId | property | True           | -           |

#### calendar:invitee-left-event [:link:](https://github.com/discourse/discourse/blob/main/plugins/discourse-calendar/assets/javascripts/discourse/components/discourse-post-event/status.gjs#L42)

| Position | Argument           | Type     | Always Present | Description |
| -------- | ------------------ | -------- | -------------- | ----------- |
| 1        | objectArg1         | object   | True           | -           |
| -        | objectArg1.invitee | variable | True           | -           |
| -        | objectArg1.postId  | property | True           | -           |

#### calendar:update-invitee-status [:link:](https://github.com/discourse/discourse/blob/main/plugins/discourse-calendar/assets/javascripts/discourse/components/discourse-post-event/status.gjs#L56)

| Position | Argument          | Type     | Always Present | Description |
| -------- | ----------------- | -------- | -------------- | ----------- |
| 1        | objectArg1        | object   | True           | -           |
| -        | objectArg1.status | variable | True           | -           |
| -        | objectArg1.postId | property | True           | -           |

## Source 5: 03-code-internals/22-app-events-triggers.md > AppEvents > List of AppEvent Triggers > count-updated

Section: AppEvents > List of AppEvent Triggers > count-updated

#### count-updated:user.username_lower:key [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/routes/user.js#L102)

| Position | Argument | Type     | Always Present | Description |
| -------- | -------- | -------- | -------------- | ----------- |
| 1        | value    | variable | True           | -           |

## Source 6: 03-code-internals/22-app-events-triggers.md > AppEvents > List of AppEvent Triggers > d-editor

Section: AppEvents > List of AppEvent Triggers > d-editor

#### d-editor:preview-click-group-card [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/components/d-editor-preview.gjs#L23)

| Position | Argument      | Type     | Always Present | Description |
| -------- | ------------- | -------- | -------------- | ----------- |
| 1        | event1.target | property | True           | -           |
| 2        | event1        | variable | True           | -           |

#### d-editor:preview-click-user-card [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/components/d-editor-preview.gjs#L20)

| Position | Argument      | Type     | Always Present | Description |
| -------- | ------------- | -------- | -------------- | ----------- |
| 1        | event1.target | property | True           | -           |
| 2        | event1        | variable | True           | -           |

## Source 7: 03-code-internals/22-app-events-triggers.md > AppEvents > List of AppEvent Triggers > do-not-disturb

Section: AppEvents > List of AppEvent Triggers > do-not-disturb

#### do-not-disturb:changed [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/models/user.js#L1291)

| Position | Argument                  | Type     | Always Present | Description |
| -------- | ------------------------- | -------- | -------------- | ----------- |
| 1        | this.do_not_disturb_until | property | True           | -           |

## Source 8: 03-code-internals/22-app-events-triggers.md > AppEvents > List of AppEvent Triggers > notifications

Section: AppEvents > List of AppEvent Triggers > notifications

#### notifications:changed [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/instance-initializers/subscribe-user-notifications.js#L160)

No arguments passed to this event.

<details><summary>Detailed List</summary>

##### /frontend/discourse/app/instance-initializers/subscribe-user-notifications.js#160 [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/instance-initializers/subscribe-user-notifications.js#L160)

No arguments passed to this event.

##### /plugins/chat/assets/javascripts/discourse/services/chat-tracking-state-manager.js#110 [:link:](https://github.com/discourse/discourse/blob/main/plugins/chat/assets/javascripts/discourse/services/chat-tracking-state-manager.js#L110)

No arguments passed to this event.

</details>

## Source 9: 03-code-internals/22-app-events-triggers.md > AppEvents > List of AppEvent Triggers > topic

Section: AppEvents > List of AppEvent Triggers > topic

| 1 | this.get | called_function | - | ##### /frontend/discourse/app/controllers/topic.js#1478 [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/controllers/topic.js#L1478)

| Position | Argument | Type     | Description |
| -------- | -------- | -------- | ----------- |
| 1        | postId   | variable | -           |

</details>

#### topic:keyboard-trigger [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/services/keyboard-shortcuts.js#L527)

| Position | Argument        | Type   | Always Present | Description |
| -------- | --------------- | ------ | -------------- | ----------- |
| 1        | objectArg1      | object | True           | -           |
| -        | objectArg1.type | string | True           | -           |

#### topic:scrolled [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/components/discourse-topic.js#L102)

| Position | Argument | Type     | Always Present | Description |
| -------- | -------- | -------- | -------------- | ----------- |
| 1        | offset   | variable | True           | -           |

#### topic:timings-sent [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/services/screen-track.js#L208)

| Position | Argument | Type     | Always Present | Description |
| -------- | -------- | -------- | -------------- | ----------- |
| 1        | data     | variable | True           | -           |

## Source 10: 03-code-internals/22-app-events-triggers.md > AppEvents > List of AppEvent Triggers > user-card

Section: AppEvents > List of AppEvent Triggers > user-card

#### user-card:after-show [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/components/card-contents-base.js#L94)

| Position | Argument        | Type     | Always Present | Description |
| -------- | --------------- | -------- | -------------- | ----------- |
| 1        | objectArg1      | object   | True           | -           |
| -        | objectArg1.user | variable | True           | -           |

#### user-card:show [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/components/card-contents-base.js#L89)

| Position | Argument            | Type     | Always Present | Description |
| -------- | ------------------- | -------- | -------------- | ----------- |
| 1        | objectArg1          | object   | True           | -           |
| -        | objectArg1.username | variable | True           | -           |

## Source 11: 03-code-internals/22-app-events-triggers.md > AppEvents > List of AppEvent Triggers > user-drafts

Section: AppEvents > List of AppEvent Triggers > user-drafts

#### user-drafts:changed [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/models/user.js#L1297)

No arguments passed to this event.

## Source 12: 03-code-internals/22-app-events-triggers.md > AppEvents > List of AppEvent Triggers > user-menu

Section: AppEvents > List of AppEvent Triggers > user-menu

#### user-menu:notification-click [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/lib/user-menu/notification-item.js#L91)

| Position | Argument                | Type     | Always Present | Description |
| -------- | ----------------------- | -------- | -------------- | ----------- |
| 1        | objectArg1              | object   | True           | -           |
| -        | objectArg1.notification | property | True           | -           |
| -        | objectArg1.href         | property | True           | -           |

#### user-menu:rendered [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/components/user-menu/menu.gjs#L267)

No arguments passed to this event.

#### user-menu:tab-click [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/components/user-menu/menu.gjs#L262)

| Position | Argument | Type     | Always Present | Description |
| -------- | -------- | -------- | -------------- | ----------- |
| 1        | tab1.id  | property | True           | -           |

## Source 13: 03-code-internals/22-app-events-triggers.md > AppEvents > List of AppEvent Triggers > user-reviewable-count

Section: AppEvents > List of AppEvent Triggers > user-reviewable-count

#### user-reviewable-count:changed [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/models/user.js#L1302)

| Position | Argument | Type     | Always Present | Description |
| -------- | -------- | -------- | -------------- | ----------- |
| 1        | count    | variable | True           | -           |

## Source 14: 03-code-internals/22-app-events-triggers.md > AppEvents > List of AppEvent Triggers > user-status

Section: AppEvents > List of AppEvent Triggers > user-status

#### user-status:changed [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/instance-initializers/subscribe-user-notifications.js#L233)

| Position | Argument | Type     | Always Present | Description |
| -------- | -------- | -------- | -------------- | ----------- |
| 1        | data     | variable | True           | -           |

## Source 15: 07-theme-developer-tutorial/06-js-api.md > Common API methods > getCurrentUser()

Section: Common API methods > getCurrentUser()

`api.getCurrentUser()` will return information about the current user, or `null` if nobody is logged in. This can be used for all sorts of things, including per-group logic, or rendering a user's username into the UI.

```gjs
import { apiInitializer } from "discourse/lib/api";

export default apiInitializer((api) => {
  console.log("Current user is", api.getCurrentUser());
});
```

## Source 16: 07-theme-developer-tutorial/06-js-api.md > Common API methods > replaceIcon()

Section: Common API methods > replaceIcon()

```js
api.replaceIcon(source, destination);
```

With this method, you can easily replace any Discourse icon with another. For example, we have [a theme component](https://meta.discourse.org/t/change-the-like-icon/87748) that replaces the heart icon for like with a thumbs-up icon

## Source 17: 07-theme-developer-tutorial/06-js-api.md > General

In the last couple of chapters, we've explored how to use the JavaScript API to render content into outlets. `renderInOutlet` is the most commonly-used API, but there are a ton more! In this chapter we'll try out a few of them, and show you how to discover more.

## Source 18: 22-app-events-triggers.md > AppEvents > List of AppEvent Triggers > user-status

Section: AppEvents > List of AppEvent Triggers > user-status

#### user-status:changed [:link:](https://github.com/discourse/discourse/blob/main/frontend/discourse/app/instance-initializers/subscribe-user-notifications.js#L233)

| Position | Argument | Type     | Always Present | Description |
| -------- | -------- | -------- | -------------- | ----------- |
| 1        | data     | variable | True           | -           |

## Source 19: group.rb:852 > group.rb:852

### code search hit (pattern: '(deactivate|anonymize|logout|group|trust_level|moderator|admin|suspend|silence).*webhook')
File: app/models/group.rb:852
```
enqueue_user_removed_from_group_webhook_events(group_user)
```

## Source 20: group.rb:852 > group.rb:852

### code search hit (pattern: 'webhook_event')
File: app/models/group.rb:852
```
enqueue_user_removed_from_group_webhook_events(group_user)
```

## Source 21: group.rb:857 > group.rb:857

### code search hit (pattern: '(deactivate|anonymize|logout|group|trust_level|moderator|admin|suspend|silence).*webhook')
File: app/models/group.rb:857
```
def enqueue_user_removed_from_group_webhook_events(group_user)
```

## Source 22: group.rb:857 > group.rb:857

### code search hit (pattern: 'webhook_event')
File: app/models/group.rb:857
```
def enqueue_user_removed_from_group_webhook_events(group_user)
```

## Source 23: group.rb:943 > group.rb:943

### code search hit (pattern: '(deactivate|anonymize|logout|group|trust_level|moderator|admin|suspend|silence).*webhook')
File: app/models/group.rb:943
```
enqueue_user_removed_from_group_webhook_events(group_user)
```

## Source 24: index.md > General



## Source 25: web_hook_event.rb:9 > web_hook_event.rb:9

### code search hit (pattern: 'webhook_event')
File: app/models/web_hook_event.rb:9
```
has_one :redelivering_webhook_event, class_name: "RedeliveringWebhookEvent"
```
