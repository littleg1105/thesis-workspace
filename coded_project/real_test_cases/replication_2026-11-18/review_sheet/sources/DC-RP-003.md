# Passages for story DC-RP-003

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: 03-code-internals/16-authentication-method.md > General

Continuing from https://meta.discourse.org/t/future-social-authentication-improvements/94691...

We are now in the process of moving all 'associated account' information into a single database table. This will help to significantly reduce duplicated logic, and allow quicker development in the future. For example, [migrating our core twitter logic](https://github.com/discourse/discourse/commit/160d29b18a0ff68f0cdc152b9d5f461869190b7e) to the new system reduced the number of lines of code from 136 to just 24 :tada:.

This post isn't designed to be a step-by-step instruction manual for adding a new authentication provider, but it will aim to provide an overview, pointing to the relevant source code where necessary.

## Source 2: 03-code-internals/16-authentication-method.md > Implementing an authenticator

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

## Source 4: 03-code-internals/20-system-specs.md > frozen_string_literal: true > Page Objects

Section: frozen_string_literal: true > Page Objects

To make querying and inspecting parts of the page easier and reusable in between system specs, we are using the concept of Page Objects. A basic Page Object looks like this:

```rb

## Source 5: 05-themes-components/15-e2e-testing.md > General

<div data-theme-toc="true"> </div>

Writing automated tests for themes is an important part of the theme development process which can help ensure that the features being introduced by a theme continues to work well overtime with core Discourse features.

Currently, Discourse supports two ways of writing regression tests for themes. The first mainly follows [EmberJS's way](https://guides.emberjs.com/release/testing/testing-tools/) and only involves testing the client side code. The second way is to write [Rails system tests](https://guides.rubyonrails.org/v5.1/testing.html#system-testing) which allows you to test both the server side code and client side code at the same time. This document will focus on writing Rails system tests for themes and is what we recommend theme authors focus on when writing tests for their themes as well.

## Source 6: 05-themes-components/15-e2e-testing.md > Rails System tests for themes

Section: Rails System tests for themes

Under the hood, Discourse uses the [RSpec](https://rspec.info/) and [Capybara](https://github.com/teamcapybara/capybara) testing frameworks to run [Rails system tests](https://guides.rubyonrails.org/testing.html#system-testing). Basic knowledge about RSpec and Capybara is required to get started and we recommend reading through the following links first before you get started:

- https://github.com/rspec/rspec-core#basic-structure
- https://github.com/teamcapybara/capybara#the-dsl

## Source 7: 05-themes-components/15-e2e-testing.md > Rails System tests for themes > Guidelines and tips for writing theme system tests

Section: Rails System tests for themes > Guidelines and tips for writing theme system tests

These are some guidelines to follow when writing system tests:

- System tests are expected to be located in the `spec/system` directory in the theme's directory.
- Each file in the `spec/system` directory is expected to follow the `<description_of_system_test>_spec.rb` format.
- The top level RSpec `describe` block needs the `system: true` metadata to be present. Example:
  ```rb
  RSpec.describe "Testing A Theme or Theme Component", system: true do
    it "displays the component" do
      ...
    end
  end
  ```
- `upload_theme` and `upload_theme_component` helper methods are available and needs to be called before the tests are ran. Example:

```rb
  RSpec.describe "Testing A Theme or Theme Component", system: true do
    let!(:theme) do
      upload_theme
    end

# or `upload_theme_component` if your theme is a component
    #
    # let!(:theme_component) do
    #   upload_theme_component
    # end

it "displays the component" do
      ...
    end
  end
  ```

- A theme's setting can be changed in the system test by calling the `update_setting` method on the `theme` object and then saving the theme.

Example:

```rb
  RSpec.describe "Testing A Theme", system: true do
    let!(:theme) do
      upload_theme
    end

it "does not display the theme when `should_render` theme setting is false" do
      theme.update_setting(:should_render, false)
      theme.save!

expect(page).not_to have_css("#some-identifier")
    end
  end
  ```

- Discourse uses the [fabrication gem](https://fabricationgem.org/) which allows us to easily setup the test data which we need for each test. The [full list of fabricators](https://github.com/discourse/discourse/blob/main/spec/fabricators) available in Discourse core can be used in the theme's system test as well.

Example:

```rb
  RSpec.describe "Testing A Theme", system: true do
    let!(:theme) do
      upload_theme
    end

## Source 8: 05-themes-components/15-e2e-testing.md > Rails System tests for themes > Guidelines and tips for writing theme system tests

Section: Rails System tests for themes > Guidelines and tips for writing theme system tests

available in Discourse core can be used in the theme's system test as well. Example: ```rb
  RSpec.describe "Testing A Theme", system: true do
    let!(:theme) do
      upload_theme
    end

it "displays the theme" do
      user = Fabricate(:user)
      category = Fabricate(:category)
      topic = Fabricate(:topic)
      topic_2 = Fabricate(:topic, title: "This is topic number 2")

...
    end
  end
  ```

- Use the `sign_in` helper method to test against different user profiles.

Example:

```rb
  RSpec.describe "Testing A Theme", system: true do
    let!(:theme) do
      upload_theme
    end

it "does not display the theme for a regular user" do
      user = Fabricate(:user)
      sign_in(user)

...
    end

it "displays the theme for a staff user" do
      admin = Fabricate(:admin)
      sign_in(admin)

...
    end
  end
  ```

- Sometimes you'll want to make querying and inspecting parts of the page easier and more reusable for your system tests. To do that you can use the concept of PageObjects, which you'll see done often in [core](https://github.com/discourse/discourse/tree/main/spec/system/page_objects).

Example:

```rb
  # frozen_string_literal: true

module PageObjects
    module Components
      class MyCustomComponent < PageObjects::Components::Base
        COMPONENT_SELECTOR = ".my-custom-component"

def click_action_button
          find("#{COMPONENT_SELECTOR} .action-button").click
        end

def has_content?(content)
          has_css?("#{COMPONENT_SELECTOR} .content", text: content)
        end
      end
    end
  end
  ```

and you can then use it by importing it with Ruby's built-in `require_relative` at the top of your system test file.

```rb
  require_relative "page_objects/components/my_custom_component"
  ```

## Source 9: 05-themes-components/15-e2e-testing.md > Rails System tests for themes > Running theme system tests

Section: Rails System tests for themes > Running theme system tests

Theme system tests can be run using the [discourse_theme CLI rubygem](https://github.com/discourse/discourse_theme) and can be installed with [these instructions](https://meta.discourse.org/t/install-the-discourse-theme-cli-console-app-to-help-you-build-themes/82950).

Once the `discourse_theme` CLI has been installed, you can run all the system tests in your theme directory by running the following command:

```sh
discourse_theme rspec .
```

On the first run of the `rspec` command for a new theme, you will be prompted on whether you would like to run the system tests using a [local Discourse development environment](https://meta.discourse.org/t/install-discourse-on-ubuntu-or-debian-for-development/14727) or a [Docker](https://docs.docker.com/engine/install/) container which will have the development environment configured for you. Unless you are a seasoned Discourse plugin or theme developer, we recommend selecting `n` and run the tests using a Docker container since everything will just work out of the box.

The `discourse_theme rspec` command also supports running a single spec directory, file and file with line numbers.

```sh
discourse_theme rspec /path/to/theme/spec/system
discourse_theme rspec /path/to/theme/spec/system/my_system_spec.rb
discourse_theme rspec /path/to/theme/spec/system/my_system_spec.rb:12
```

#### Headful mode

By default, the theme system tests are ran using Google Chrome in the [headless mode](https://developer.chrome.com/blog/headless-chrome/). This is a mode where the browser does not render anything on screen allowing test runs to complete faster. However, it is often useful to be able to see what the system test you have written is doing by using Google Chrome in the headful mode. You can enable this mode by passing the `--headful` option to the `discourse_theme rspec` command.

```sh
discourse_theme rspec . --headful
```

The above command will run the system tests in headful mode where the running of the tests can be seen visually.

You can also pause the execution of the test in your test case by using the `pause_test` helper method, allowing you to inspect the current state of the application in the browser.

Example:

## Source 10: 05-themes-components/15-e2e-testing.md > Rails System tests for themes > Running theme system tests

Section: Rails System tests for themes > Running theme system tests

where the running of the tests can be seen visually. You can also pause the execution of the test in your test case by using the `pause_test` helper method, allowing you to inspect the current state of the application in the browser. Example:

```rb
RSpec.describe "Testing A Theme", system: true do
  let!(:theme) do
    upload_theme
  end

it "displays the theme" do
    visit("/")
    click("#some-button")
    pause_test
    # ...
  end
end
```

## Source 11: 16-authentication-method.md > Implementing an authenticator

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

## Source 12: email_token_spec.rb:116 > email_token_spec.rb:116

### code search hit (pattern: 'invite.*sign.?up|sign.?up.*invite')
File: spec/models/email_token_spec.rb:116
```
Fabricate(:email_token, user: invited_user, scope: EmailToken.scopes[:signup])
```

## Source 13: facebook_config.rb:7 > facebook_config.rb:7

### code search hit (pattern: '(social|oauth|google|facebook|linkedin|auth0|okta).*login')
File: app/services/problem_check/facebook_config.rb:7
```
return no_problem if !SiteSetting.enable_facebook_logins
```

## Source 14: google_oauth2_config.rb:7 > google_oauth2_config.rb:7

### code search hit (pattern: '(social|oauth|google|facebook|linkedin|auth0|okta).*login')
File: app/services/problem_check/google_oauth2_config.rb:7
```
return no_problem if !SiteSetting.enable_google_oauth2_logins
```

## Source 15: index.md > General



## Source 16: preferences-second-factor-test.js:9 > preferences-second-factor-test.js:9

### code search hit (pattern: '(social|oauth|google|facebook|linkedin|auth0|okta).*login')
File: frontend/discourse/tests/unit/controllers/preferences-second-factor-test.js:9
```
siteSettings.enable_google_oauth2_logins = true;
```

## Source 17: static_controller.rb:34 > static_controller.rb:34

### code search hit (pattern: 'callback_url|redirect_uri|state_parameter')
File: app/controllers/static_controller.rb:34
```
return "/" unless valid_redirect_uri?(uri)
```

## Source 18: user_associated_account.rb:11 > user_associated_account.rb:11

### code search hit (pattern: 'social_login|oauth|google_auth|provider')
File: migrations/lib/database/intermediate_db/user_associated_account.rb:11
```
provider_name,
```

## Source 19: user_associated_account.rb:16 > user_associated_account.rb:16

### code search hit (pattern: 'social_login|oauth|google_auth|provider')
File: migrations/lib/database/intermediate_db/user_associated_account.rb:16
```
provider_uid
```

## Source 20: user_associated_account.rb:26 > user_associated_account.rb:26

### code search hit (pattern: 'social_login|oauth|google_auth|provider')
File: migrations/lib/database/intermediate_db/user_associated_account.rb:26
```
# @param provider_name   [String]
```
