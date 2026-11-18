# Passages for story DC-RP-005

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: 03-code-internals/20-system-specs.md > Background

Section: Background

Rails system specs are used to simulate the actions of a real user using the app in a browser. We use the `Playwright ruby driver` which is becoming an industry standard. The tests run locally and in CI out of the box. Capybara is the test framework used on top of `rspec` to interact with the web browser, and it sends commands to `Playwright`.

We currently only support running system specs in Chrome, make sure you have Chrome installed before proceeding. Run `pnpm i` to ensure Playwright is correctly set up.

Since the Discourse app is an Ember Single Page Application, there are some unique constraints and challenges to writing system specs. It's important to keep in mind that you should always be observing for changes in the DOM in your tests, not manually waiting for things to happen or adding artificial sleep time. Also, the JavaScript build is separate from the Rails server, which means you must be running Ember CLI when writing system specs.

## Source 2: 03-code-internals/20-system-specs.md > Running system specs

Section: Running system specs

Any system spec can be run with the `bin/rspec FILENAME.rb` command. By default the specs are run in a headless version of Chrome, meaning no browser window will open while the spec is running.

> :warning: If you do not already have the Discourse rails server running with `bin/ember-cli -u`, you will need to run `bin/ember-cli --build` after every JavaScript change to see these reflected in the headless browser. **It is recommended you just keep your local server running while writing system specs.**
>
> Also, ensure you run rails migrations any time you make modifications to your local database schema.

There are various environment flags that can be used to change how the spec is run.

## Source 3: 03-code-internals/20-system-specs.md > Running system specs > Commonly Used

Section: Running system specs > Commonly Used

- `PLAYWRIGHT_HEADLESS` - Set to `0` to open a browser while the spec is running. This will allow you to observe what is going on while the browser is being driven by the test harness. Combine with debugging tools and Chrome devtools to help write and debug specs.

## Source 4: 03-code-internals/20-system-specs.md > Running system specs > Rarely Used

Section: Running system specs > Rarely Used

[details="These environment variables aren't often used but provide greater control over Playwright and Capybara"]

- `CAPYBARA_REMOTE_DRIVER_URL` - Allows Capybara to control a remote Chrome browser instead of a local one.
- `PLAYWRIGHT_DISABLE_VERBOSE_JS_LOGS` - By default JS logs are verbose, so errors from JS are shown when running system tests, you can disable this by setting it to `1`.
- `CAPYBARA_SERVER_HOST` - The hostname of the server that Playwright Webdriver is running on.
- `CAPYBARA_SERVER_PORT` - The port of the server that Playwright Webdriver is running on.
- `CAPYBARA_DEFAULT_MAX_WAIT_TIME` - Overrides the default wait time when looking for DOM elements in Capybara.
  [/details]

## Source 5: 03-code-internals/20-system-specs.md > User-generated strings > Advanced Chrome Interaction > Network example:

Section: User-generated strings > Advanced Chrome Interaction > Network example:

```rb
it "allows cancelling uploads" do
  visit("/new-topic")
  expect(composer).to be_opened

  file_path_1 = file_from_fixtures("huge.jpg", "images").path
  cdp.with_slow_upload do
    attach_file(file_path_1) { composer.click_toolbar_button("upload") }
    expect(composer).to have_in_progress_uploads
    find("#cancel-file-upload").click

    expect(composer).to have_no_in_progress_uploads
    expect(composer.preview).to have_no_css(".image-wrapper")
  end
end
```

## Source 6: 03-code-internals/20-system-specs.md > Writing system specs > Basics

Section: Writing system specs > Basics

The bare minimum needed for a system spec is adding `type: :system` to the top level `describe` block of the spec. This makes sure RSpec uses Capybara et. al. via `rails_helper`.

```rb

## Source 7: 03-code-internals/20-system-specs.md > frozen_string_literal: true

Section: frozen_string_literal: true

describe "Bookmarking posts and topics", type: :system do
  fab!(:current_user) { Fabricate(:user) }

  before do
    sign_in(current_user)
  end

  it "allows logged in user to create bookmarks with and without reminders" do
    # browser controls and rspec assertions go here
  end
end
```

If you want to simulate a mobile device, you need only add `mobile: true` to the `it` block:

```rb
context "when mobile"
  it "allows logged in user to create bookmarks with and without reminders", mobile: true do
    # browser controls and rspec assertions go here
  end
end
```

This will change the screen size with Capybara and `this.site.isMobileDevice` will be true in the Ember app, meaning some components will appear or behave differently.

## Source 8: 03-code-internals/20-system-specs.md > frozen_string_literal: true

Section: frozen_string_literal: true

describe "Bookmarking posts and topics", type: :system do
  it "allows logged in user to create bookmarks with and without reminders" do
    # browser controls and rspec assertions go here
  end
end
```

If you need a logged in user you will need to fabricate one and sign them in. Our convention is to call the variable for the currently logged in user `current_user`:

```rb

## Source 9: 03-code-internals/20-system-specs.md > frozen_string_literal: true > Avoiding direct assertions against database records

Section: frozen_string_literal: true > Avoiding direct assertions against database records

Asserting directly against database records within system specs may lead to inconsistent test results if you don't appropriately wait for the backend updates to synchronize with the frontend.

For example, directly checking database states like this in system tests can be problematic:

```ruby
expect(Topic.count).to eq(2)
```

This assertion assumes that the backend update has already occurred, ignoring any asynchronous behavior.

To avoid such issues:

1. **Observe Changes in the UI**
   System specs should focus on what the user can observe via the user interface. Use Capybara's built-in matchers to wait for DOM updates. For example:

   ```ruby
   expect(page).to have_selector(".success-message")
   ```

   or

   ```ruby
   expect(topic_page).to have_topic(topic)
   ```

2. **Wait for Backend Synchronization**
   If necessary, use a helper like `try_until_success` to check database state explicitly but sparingly:

   ```ruby
   try_until_success do
     expect(Topic.count).to eq(1)
   end
   ```

## Source 10: 03-code-internals/20-system-specs.md > frozen_string_literal: true > Best Practices

Section: frozen_string_literal: true > Best Practices

Many of these will be further expanded throughout this document, but this is a quick reference to come back to.

1. Remember that you should never manually sleep or wait for things in system specs, see the Gotchas section below
1. Do not store references to elements on the page in variables, they can quickly go "stale" in Playwright. Always `find` them again when you need them
1. Refactor system spec code into Page Objects once a repetitive pattern is apparent
1. RSpec expectations should be used very sparingly in Page Objects and preferably not at all, most expectations should be in the spec file
1. Use high specificity CSS classes with BEM, these will aid in finding unique elements when writing system specs
1. Make sure you are testing the happy path only, no complicated `context` blocks and branching conditionals
1. Keep speed in mind, if a system test you have written is running quite slow investigate why and see if there are some things you can improve
1. Keep direct execution of JavaScript with things like `page.execute_script` to a minimum
1. Use `skip` or `xit` for tests that are known to be flaky in CI environments
1. Use Capybara and RSpec matchers effectively to avoid waiting too long or checking for an element too early, see Gotchas section below

## Source 11: 03-code-internals/20-system-specs.md > frozen_string_literal: true > Capybara DSL and RSpec Matchers

Section: frozen_string_literal: true > Capybara DSL and RSpec Matchers

Capybara has its own DSL which is accessible in every system spec and in every Page Object class, reference for this can be found at https://rubydoc.info/github/teamcapybara/capybara/master#the-dsl . A good cheat sheet can be found at https://devhints.io/capybara .

For example if you are looking for an element on the page you can use `find` with a CSS class:

```rb
expect(find(".my-class")).to have_content(I18n.t("some.key"))
```

Most Capybara DSL supports passing in an optional `wait` parameter to override the default time that Capybara waits for an element or selector to be found in the DOM. This should be used rather than using things like sleep. This can be useful in cases where the backend takes a longer time to update the UI. For example:

```rb
find(".some-element", wait: 10)
```

It's good practice to add CSS classes to elements as identifiers that have good specificity so your system specs are not finding other elements on the page by mistake. We use BEM for this.

This DSL is automatically included in all of our Page Objects, see the Page Object section below for more information.

## Source 12: 03-code-internals/20-system-specs.md > frozen_string_literal: true > Discourse Secret Sauce :hamburger:

Section: frozen_string_literal: true > Discourse Secret Sauce :hamburger:

There are many Discourse-specific things to remember when writing system specs, whether they are commonly used helpers or general knowledge about the app and commonly used components. More may be added to this section over time.

## Source 13: 03-code-internals/20-system-specs.md > frozen_string_literal: true > Page Objects

Section: frozen_string_literal: true > Page Objects

To make querying and inspecting parts of the page easier and reusable in between system specs, we are using the concept of Page Objects. A basic Page Object looks like this:

```rb

## Source 14: 03-code-internals/21-form-kit.md > Javascript assertions > Field > isEnabled()

Section: Javascript assertions > Field > isEnabled()

Asserts that the `field` is enabled.

**Parameters**

- `message` (string) [optional]: The description of the test.

**Example**

```js
assert.form().field("foo").isEnabled("the field is enabled");
```

## Source 15: 03-code-internals/21-form-kit.md > System specs page object > Field > enabled?

Section: System specs page object > Field > enabled?

Returns if the field is enabled or not.

**Example**

```rb
field.enabled?
```

```rb
expect(field).to be_enabled
```

## Source 16: 03-code-internals/21-form-kit.md > System specs page object > Field > upload_image

Section: System specs page object > Field > upload_image

Takes an image path on the filesystem and uploads it for the field. Only available for the `Image` control.

**Example**

```rb
field.upload_image(image_file_path)
```

## Source 17: 05-themes-components/18-include-assets.md > Additional Information

Section: Additional Information

- https://meta.discourse.org/t/create-and-share-a-font-theme-component/62462

## Source 18: 05-themes-components/18-include-assets.md > General

Themes and theme components allow you to handle uploaded assets such as images and fonts. You can control what assets your theme accepts using the site setting: `theme authorized extensions`

## Source 19: 05-themes-components/18-include-assets.md > How to make use of the assets > Accessing theme uploads as settings

Section: How to make use of the assets > Accessing theme uploads as settings

You may also treat `theme_uploads` as settings in JavaScript ([related commit](https://github.com/discourse/discourse/commit/719a93c312b9caa6c71de22d67f1ce1a78c1c8b2)).

This allows themes and components access to theme assets.

Inside theme js you can now get the URL for an asset with:

```
settings.theme_uploads.name
```

## Source 20: 05-themes-components/18-include-assets.md > How to make use of the assets > HTML

Section: How to make use of the assets > HTML

You can't directly add a theme asset to vanilla HTML (like in the header or after header sections of the customize admin panel). You have to use a handlebars template or the plugin API (more about those in https://meta.discourse.org/t/developer-s-guide-to-discourse-themes/93648).

One workaround is to load your asset as a background image using SCSS (like the example above). So in the header section of your theme you might add:

```html
<div class="my-custom-div">
  <a href="/"></a>
</div>
```

and then in your CSS:

```scss
.my-custom-div a {
  height: 50px;
  width: 100px;
  background-image: url($asset-name);
}
```

## Source 21: 05-themes-components/18-include-assets.md > How to make use of the assets > Javascript

Section: How to make use of the assets > Javascript

```gjs
// {theme}/javascripts/discourse/api-initializers/init-theme.gjs

import { apiInitializer } from "discourse/lib/api";

export default apiInitializer((api) => {
  console.log(settings.theme_uploads.balloons);
});
```

## Source 22: 05-themes-components/18-include-assets.md > How to make use of the assets > SCSS

Section: How to make use of the assets > SCSS

```scss
@font-face {
  font-family: Amazing;
  src: url($Comic-Sans) format("woff2");
}

body {
  font-family: Amazing;
  font-size: 15px;
}

.d-header {
  background-image: url($texture);
}
```

> :information*source: \_When using `ttf` or `otf` fonts, be sure to use a format of `opentype`.*

## Source 23: 05-themes-components/18-include-assets.md > Including assets in themes and components > For remote themes

Section: Including assets in themes and components > For remote themes

Remote themes include:

- Themes and components installed from the <kbd>Popular</kbd> list of themes
- Themes and components installed using the <kbd>From a git repository</kbd> method

To upload assets to a remote theme or theme component, see https://meta.discourse.org/t/create-and-share-a-font-theme-component/62462 for a detailed example.

## Source 24: 05-themes-components/18-include-assets.md > Including assets in themes and components > Uploading assets to local themes and components

Section: Including assets in themes and components > Uploading assets to local themes and components

Local themes include:

- The default Light and Dark themes that ship with every Discourse instance
- Themes and components created using the <kbd>+ Create New</kbd> installation method
- Themes and components that were uploaded from your local computer using the <kbd>From your device</kbd> installation method.

To upload assets to a local theme or theme component, navigate to your theme or component and select <kbd>+ Add</kbd> in the Uploads section:

![uploads|690x143,50%](/assets/include-assets-1.png)

In the Add Upload modal, choose a file and enter a SCSS variable name to use with with your CSS, javascript, and/or handlebars customizations

![upload-modal|683x500,40%](/assets/include-assets-2.png)

Once uploaded, the asset will pop up in the Uploads list:

![uploaded-font|556x230,50%](/assets/include-assets-3.png)

> :warning: **Important Note**: _Do not add uploads to themes and components through the admin interface if the component was installed remotely from a git repository. Updates to the component will clear out any uploads that were not included in the git repository._

## Source 25: index.md > General



## Source 26: s3_store_spec.rb:671 > s3_store_spec.rb:671

### code search hit (pattern: 'private.*acl|acl.*private')
File: spec/lib/file_store/s3_store_spec.rb:671
```
it "sets acl to private when upload is marked secure" do
```

## Source 27: s3_store_spec.rb:855 > s3_store_spec.rb:855

### code search hit (pattern: 'private.*acl|acl.*private')
File: spec/lib/file_store/s3_store_spec.rb:855
```
it "should create a multipart upload with the ACL parameter set to private canned ACL when `s3_use_acls` site setting is enabled" do
```

## Source 28: site_settings.rb:15 > site_settings.rb:15

### code search hit (pattern: 's3.*upload|upload.*s3')
File: migrations/lib/uploader/site_settings.rb:15
```
configure_s3 if @options[:enable_s3_uploads]
```

## Source 29: site_settings.rb:51 > site_settings.rb:51

### code search hit (pattern: 's3.*upload|upload.*s3')
File: migrations/lib/uploader/site_settings.rb:51
```
SiteSetting.s3_upload_bucket = @options[:s3_upload_bucket]
```
