# Passages for story DC-RP-002

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: 03-code-internals/16-authentication-method.md > General

Continuing from https://meta.discourse.org/t/future-social-authentication-improvements/94691...

We are now in the process of moving all 'associated account' information into a single database table. This will help to significantly reduce duplicated logic, and allow quicker development in the future. For example, [migrating our core twitter logic](https://github.com/discourse/discourse/commit/160d29b18a0ff68f0cdc152b9d5f461869190b7e) to the new system reduced the number of lines of code from 136 to just 24 :tada:.

This post isn't designed to be a step-by-step instruction manual for adding a new authentication provider, but it will aim to provide an overview, pointing to the relevant source code where necessary.

## Source 2: 03-code-internals/16-authentication-method.md > Implementing an authenticator

Section: Implementing an authenticator

and can **not** happen within a plugin's `after_initialize` method. The minimum registration can simply contain a reference to the authenticator. In a plugin, registration can be done using the `auth_provider` function. For example:

```rb
auth_provider authenticator: OpenIDConnectAuthenticator.new()
```

In core, registration takes place in [`discourse.rb`](https://github.com/discourse/discourse/blob/b46b6e72d1906ca31e29855bda71f3498c8e203f/lib/discourse.rb#L215-L222). A full list of possible `AuthProvider` options can be found [here](https://github.com/discourse/discourse/blob/master/lib/auth/auth_provider.rb#L8-L12). Text content **can** be defined using these options, but it is better to provide localisable strings in `client.en.yml` following the standard keys. For example:

https://github.com/discourse/discourse-openid-connect/blob/88fdf7b5ab624aba7c207e403665e0393334794a/config/locales/client.en.yml#L1-L7

[details=Additional ManagedAuthenticator notes by @fantasticfears]

## Source 3: 03-code-internals/16-authentication-method.md > `ManagedAuthenticator` in details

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

## Source 4: 04-plugins/04-git-setup.md > authors: Robin Ward

Section: authors: Robin Ward

```

## Source 5: 05-themes-components/03-designers-guide.md > First Steps

Section: First Steps

The Discourse Theme CLI has created a theme scaffolding for us inside of the folder name we specified in the command we ran earlier. A lot of files are generated that we will not be using, so we will go ahead and delete everything but the following:

`common/common.scss`

`desktop/desktop.scss`

`mobile/mobile.scss`

`about.json`

Inside of the directory, go ahead and run `rm -rf .git` as well to remove git version tracking, it will not be needed for this guide.

Your theme directory should now look like this:

![image|284x210](/assets/designers-guide-1.png)

It is worth noting that the styles we add to these files will render in their respective use case. Styles in `common.scss` will be applied to desktop + mobile, while styles in `desktop.scss` will only be applied to desktop browsing, and those in `mobile.scss` will only apply to mobile views.

## Source 6: 05-themes-components/03-designers-guide.md > First Steps > Hello World (in color)

Section: First Steps > Hello World (in color)

Discourse uses `SCSS` for its styling, so in order to best utilize styles, you may want to familiarize yourself with [SASS](https://sass-lang.com/guide), but if not, you will still be able to follow along with this guide.

Ok, now to get what to what we've all been waiting for... THEMING!

Right now, our `about.json` currently does not have any color_schemes defined, so paste in the following code into that section then save.

```json
{
  "name": "my theme",
  "about_url": null,
  "license_url": null,
  "assets": {},
  "color_schemes": {
    "Default": {
      "primary": "222222",
      "secondary": "ffffff",
      "tertiary": "0088cc",
      "quaternary": "e45735",
      "header_background": "ffffff",
      "header_primary": "333333",
      "highlight": "ffff4d",
      "danger": "e45735",
      "success": "009900",
      "love": "fa6c8d"
    }
  }
}
```

If you have your browser open, you wouldn't have seen any changes take effect, because this is the default color scheme used when no scheme is present.

## Source 7: 05-themes-components/03-designers-guide.md > General

So you're interested in in designing your own theme for Discourse? You've arrived at the right topic :smile:

This guide will be more focused on the SCSS/CSS aspects of working with themes in Discourse. If you are also knowledgeable in JS/EmberJs/Handlebars you can go even deeper by looking into this guide.

https://meta.discourse.org/t/developer-s-guide-to-discourse-themes/93648

I will describe to you my personal method's of designing and theming in Discourse. As with most things, there are LOTS of ways to go about implementing your own designs. I enjoy using the inspector tools heavily when creating themes, and will show you a couple times how I do that in this post.

## Source 8: 05-themes-components/03-designers-guide.md > Getting Setup for Theming

Section: Getting Setup for Theming

Please read through [Beginners Guide to Using Discourse Themes](https://meta.discourse.org/t/beginners-guide-to-using-discourse-themes/91966), as well as the [Structure of Themes...](https://meta.discourse.org/t/structure-of-themes-and-theme-components/60848) before continuing. A deep knowledge isn't necessary at this point, but these articles will give you a little more familiarity before beginning.

In order to best work with theming in Discourse, I suggest getting setup with the following to offer yourself the quickest and most streamlined design process. These steps will enable you to see your changes as you make them, without having to 'save' and refresh from a discourse site admin panel.

_It is totally possible to work through this guide using the admin console (provided you have admin level access to a discourse forum.)_

- Install [Discourse Theme CLI](https://meta.discourse.org/t/discourse-theme-cli-console-app-to-help-you-build-themes/82950) and read through that topic for an understanding of what it can do.
- Retrieve an API Key from [https://discourse.theme-creator.io/](https://discourse.theme-creator.io/)
  - Sign in with your Meta Account
  - Click on <kbd>My Themes</kbd>
  - Click on the <kbd>API Key</kbd>
  - In the popup modal, click <kbd>Generate API Key</kbd> & copy the key generated for you (we will use this in a bit)

## Source 9: 05-themes-components/03-designers-guide.md > Getting Setup for Theming > Running the Discourse Theme CLI

Section: Getting Setup for Theming > Running the Discourse Theme CLI

With the Discourse Theme CLI installed, and your API Key ready, open your preferred text editor or terminal window and change your working directory to where you would like your theme folder to be setup.

Once there, run the following command `discourse_theme new your_theme_name` fill out the prompts like so:

1. **What would you like to call your theme?** Choose your theme name

2. **Would you like to start watching this theme?** Yes

3. **What is the root URL of your Discourse Site?** `https://discourse.theme-creator.io/`

4. **Would you like this site name stored in...?** Yes

5. **What is your API Key?** enter the API key you retrieved from theme creator

6. **Would you like this API key stored...?** Yes

7. Choose **Create and Sync with a new theme** when prompted

8. Choose **Do Nothing** when prompted about child theme components

If everything worked correctly, you should now be able to navigate to `My Themes` on the [https://discourse.theme-creator.io/](https://discourse.theme-creator.io/) and see your new theme in the themes list on the left.

To view these changes in real time, click on your theme name, then at the bottom of the info area, click on <kbd>Preview</kbd>

The Theme CLI is also now watching for any changes in the newly created directory, and will save, as well as update the theme on theme-creator with every change.

## Source 10: 05-themes-components/03-designers-guide.md > Going Deeper

Section: Going Deeper

With the previous section under our belt, I think it's time for us to go a bit deeper as to what can be done in Discourse with only SCSS. (Hint: A LOT!)

## Source 11: 05-themes-components/03-designers-guide.md > Theme Overview

Section: Theme Overview

In order to have something to actually implement in this guide, I will walk you through on creating a simple theme based on this color palette.

![image|440x59](/assets/designers-guide-2.png)

## Source 12: 05-themes-components/03-designers-guide.md > Theme Overview > Changing BG Color + Primary Text Color

Section: Theme Overview > Changing BG Color + Primary Text Color

Let's do something very simple. We will go ahead and change the `"Secondary"` value of our current color scheme. Let's change it to `"secondary": "EEF4F7"` (this changes the background color.) Let's also change the `"primary"` value to `"203243"`.

![image|690x427](/assets/designers-guide-3.png)
With just that line, we have already changed the look and feel of our forum. A lot of customization can be done by just editing the color's in the color scheme alone.

## Source 13: 05-themes-components/03-designers-guide.md > Theme Overview > Color Scheme Use

Section: Theme Overview > Color Scheme Use

All of the following keys are defined in the `about.json` file under the corresponding color scheme name. These descriptions are a good reference to help you understand what the main purpose of each variable name is for:

| Color                 | Description                                                                        |
| --------------------- | ---------------------------------------------------------------------------------- |
| **primary**           | Most text, icons, and borders                                                      |
| **secondary**         | The main background color, and text color of some buttons                          |
| **tertiary**          | Links, some buttons, notifications, and accent color                               |
| **quaternary**        | Navigation links                                                                   |
| **header_background** | Background color of the site's header                                              |
| **header_primary**    | Text and icons in the site's header                                                |
| **highlight**         | The background color of highlighted elements on the page, such as posts and topics |
| **danger**            | Highlight color for actions like deleting posts and topics                         |
| **success**           | Used to indicate an action was successful                                          |
| **love**              | The like button's color                                                            |

Each of these variables are available to us to use inside of our SCSS files like so.

```scss
body {
  background-color: var(--primary);
}
```

Other versions of each color are also created for us to use as well. Things like `var(--primary-medium)` , or `var(--primary-very-low)` can be used to get different tones of the same color.

Lets change the other colors in our "Default" color scheme to match this:

```json
"Default": {
      "primary": "203243",
      "secondary": "EEF4F7",
      "tertiary": "416376",
      "quaternary": "5E99B9",
      "header_background": "FaFaFa",
      "header_primary": "EEF4F7",
      "highlight": "86BDDB",
      "danger": "8F393E",
      "success": "70DB82",
      "love": "FC94CB"
    }
```

## Source 14: 06-general-guides/03-public-data-dump.md > General

Given the advent of AI and the need for large datasets on local development machines, we have pulled together a quick pattern for getting a "workable" copy of all **public** (visible by anon) data from a Discourse forum.

Keeping the documentation up to date at:

https://github.com/SamSaffron/discourse_public_import/blob/main/README.md

https://github.com/SamSaffron/discourse_public_import/

## Source 15: 06-general-guides/03-public-data-dump.md > Why you care?

Section: Why you care?

- You want a local database with LOTS of topics
- You don't want ANY personal data on your system

This is still in a very rough shape, but it is workable for initial experiments and gives you a very populous local setup.

## Source 16: 16-authentication-method.md > General

Continuing from https://meta.discourse.org/t/future-social-authentication-improvements/94691...

We are now in the process of moving all 'associated account' information into a single database table. This will help to significantly reduce duplicated logic, and allow quicker development in the future. For example, [migrating our core twitter logic](https://github.com/discourse/discourse/commit/160d29b18a0ff68f0cdc152b9d5f461869190b7e) to the new system reduced the number of lines of code from 136 to just 24 :tada:.

This post isn't designed to be a step-by-step instruction manual for adding a new authentication provider, but it will aim to provide an overview, pointing to the relevant source code where necessary.

## Source 17: 16-authentication-method.md > Implementing an authenticator

Section: Implementing an authenticator

Each authenticator **must** implement a subclass of [Auth::Authenticator](https://github.com/discourse/discourse/blob/master/lib/auth/authenticator.rb). To use the new shared logic, the authenticator **can** instead extend [Auth::ManagedAuthenticator](https://github.com/discourse/discourse/blob/master/lib/auth/managed_authenticator.rb). An example of a bare-bones implementation can be found in the core Facebook authenticator:

https://github.com/discourse/discourse/blob/master/lib/auth/facebook_authenticator.rb

`name`, `enabled?` and `register_middleware` must be overridden by implementing classes.

> :information_source: **Aside:** for multisite compatibility, it is important that any site-specific information is supplied to omniauth in a `setup` lambda, rather than being fixed at the time of definition. See all core authenticators for examples of this.

All logic to link external accounts to Discourse accounts is handled by `Auth::ManagedAuthenticator`. This relies on the omniauth provider returning data in the format defined in [their documentation](https://github.com/omniauth/omniauth/wiki/Auth-Hash-Schema). If any manipulation of this data is required, Authenticators can override the `after_authenticate` method, and manipulate the auth_token as required. For example, the core Twitter authenticator removes all the `extra` information from the token:

https://github.com/discourse/discourse/blob/b46b6e72d1906ca31e29855bda71f3498c8e203f/lib/auth/twitter_authenticator.rb#L10-L14

Data is stored in the `user_associated_accounts` database table. `provider_uid`, `info`, `credentials` and `extra` are all taken directly from the data returned by omniauth.

https://github.com/discourse/discourse/blob/b46b6e72d1906ca31e29855bda71f3498c8e203f/app/models/user_associated_account.rb#L13-L24

Once an `Authenticator` class has been defined, it needs to be registered. This must happen early in the application's lifecycle, and can **not** happen within a plugin's `after_initialize` method. The minimum registration can simply contain a reference to the authenticator. In a plugin, registration can be done using the `auth_provider` function. For example:

## Source 18: 16-authentication-method.md > `ManagedAuthenticator` in details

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

## Source 19: index.md > General



## Source 20: user_api_key_client.rb:30 > user_api_key_client.rb:30

### code search hit (pattern: 'public_key|publicKey|pubkey')
File: app/models/user_api_key_client.rb:30
```
#  public_key       :string
```

## Source 21: user_second_factor.rb:3 > user_second_factor.rb:3

### code search hit (pattern: 'TOTP|TwoFactor|SecondFactor|OTPSecret')
File: app/models/user_second_factor.rb:3
```
class UserSecondFactor < ActiveRecord::Base
```

## Source 22: user_second_factor.rb:6 > user_second_factor.rb:6

### code search hit (pattern: 'TOTP|totp|two_factor|2fa')
File: app/models/user_second_factor.rb:6
```
MAX_TOTPS_PER_USER = 50
```

## Source 23: user_security_key.rb:38 > user_security_key.rb:38

### code search hit (pattern: 'public_key|publicKey|pubkey')
File: app/models/user_security_key.rb:38
```
#  public_key    :string           not null
```

## Source 24: user_security_key.rb:52 > user_security_key.rb:52

### code search hit (pattern: 'public_key|publicKey|pubkey')
File: app/models/user_security_key.rb:52
```
#  index_user_security_keys_on_public_key               (public_key)
```

## Source 25: webauthn.js:129 > webauthn.js:129

### code search hit (pattern: 'PublicKey|PublicKeyAuth|PublicKeySign')
File: frontend/discourse/app/lib/webauthn.js:129
```
// but they do not support the PublicKeyCredential.isConditionalMediationAvailable() method
```

## Source 26: webauthn.js:18 > webauthn.js:18

### code search hit (pattern: 'PublicKey|PublicKeyAuth|PublicKeySign')
File: frontend/discourse/app/lib/webauthn.js:18
```
return typeof PublicKeyCredential !== "undefined";
```

## Source 27: webauthn.js:61 > webauthn.js:61

### code search hit (pattern: 'PublicKey|PublicKeyAuth|PublicKeySign')
File: frontend/discourse/app/lib/webauthn.js:61
```
// 1. Let options be a new PublicKeyCredentialRequestOptions structure configured to the Relying Party's needs
```
