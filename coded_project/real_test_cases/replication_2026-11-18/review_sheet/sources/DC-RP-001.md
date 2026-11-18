# Passages for story DC-RP-001

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: 03-code-internals/24-customizing-topic-list.md > General

The topic-list is one of the most-used and most-customized user-interfaces in Discourse. There are many different tools available to theme and plugin developers to achieve this customization, each with their own advantages, disadvantages and maintenance considerations.

## Source 2: 04-plugins/09-chat-integration.md > Adding Notification Support :bell:

Section: Adding Notification Support :bell:

1. In the [`Provider` folder](https://github.com/discourse/discourse-chat-integration/tree/master/lib/discourse_chat/provider), create a new folder with the name of your chatroom system: e.g. `hipchat`
2. Create a new ruby file, following the format `hipchat_provider.rb`
3. Within that, define a new module inside `DiscourseChat::Provider`. The name of the module **must** end in `Provider` for it to be loaded correctly. Your module must define three constants:
   - `PROVIDER_NAME`: A string used to reference your provider internally. It shouldn't contain any whitespace. It will likely be the same as the folder name
   - `PROVIDER_ENABLED_SETTING`: A symbol referencing a site setting used to enable/disable this provider. Make sure you define it in the plugin's `settings.yml` file.
   - `CHANNEL_PARAMETERS`: An array of hashes defining what data your provider needs about each channel. This might be a URL, a username, or some kind of 'Channel ID'. Each hash should specify the parameters
     - `key`: the key you will use to reference the data later
     - `regex`: the regular expression used to validate the user-provided value. This is checked both on the client and the server. For example, to only allow non-whitespace characters, you could use `^\S+$`
     - `unique`: (optional) set this to true to stop users creating more than one channel with the same value for this parameter
     - `hidden`: (optional) set this to true to hide this parameter from the list of channels. It will always be shown in the "Edit Channel" modal.

[quote]
:information_source: If your channel parameters are not 'human-readable', you may want to add a "Name" parameter, for the user to enter a more useful channel identifier for their reference. See [the hipchat provider](https://github.com/discourse/discourse-chat-integration/blob/master/lib/discourse_chat/provider/hipchat/hipchat_provider.rb#L7) for an example of this.
[/quote]

## Source 3: 04-plugins/09-chat-integration.md > Adding Notification Support :bell:

Section: Adding Notification Support :bell:

parameters like this webhook_url = channel.data['webhook_url'] color = channel.data['color'] # The "post" object can be used to get the information to send
    title = post.topic.title
    link_url = post.full_url

# Post.excerpt has a number of options you can use to format nicely before sending to your chat system
    # Most of the time, you'll want remap_emojis to convert discourse emojis to unicode
    excerpt = post.excerpt(400, text_entities: true, strip_links: true, remap_emoji: true)

# Make an API request to your API provider
    # This might be useful: http://www.rubyinside.com/nethttp-cheat-sheet-2940.html

# Parse the response to your API request, and raise any errors using the DiscourseChat::ProviderError
    error_key = 'chat_integration.provider.hipchat.invalid_color'
    raise ::DiscourseChat::ProviderError.new info: {error_key: error_key}

end
end
```

## Source 4: 04-plugins/09-chat-integration.md > Adding Slash Command Support :speech_balloon:

Section: Adding Slash Command Support :speech_balloon:

actual logic of creating/editing rules. You simply pass it the channel object and an array of strings **Language Strings**
To use the `Helper.process_command` method, you need to define these language strings for your provider in `server.en.yml`:

```yaml
mattermost:
  status:
    header: |
      *Rules for this channel*
      (if multiple rules match a post, the topmost rule is executed)
    no_rules: "There are no rules set up for this channel. Run `/discourse help` for instructions."
    rule_string: "*%{index})* *%{filter}* posts in *%{category}*"
    rule_string_tags_suffix: " with tags: *%{tags}*"
  parse_error: "Sorry, I didn't understand that. Run `/discourse help` for instructions."
  create:
    created: "Rule created successfully"
    updated: "Rule updated successfully"
    error: "Sorry, an error occured while creating that rule."
  delete:
    success: "Rule deleted successfully"
    error: "Sorry, an error occured while deleting that rule. Run `/discourse status` for a list of rules."
  not_found:
    tag: "The *%{name}* tag cannot be found."
    category: "The *%{name}* category cannot be found. Available categories: *%{list}*"
  help: |
    *New rule:* `/discourse [watch|follow|mute] [category] [tag:name]`
    (you must specify a rule type and at least one category or tag)
    - *watch* – notify this channel for new topics and new replies
    - *follow* – notify this channel for new topics
    - *mute* – block notifications to this channel

*Remove rule:* `/discourse remove [rule number]`
    (`[rule number]` can be found by running `/discourse status`)

*List rules:* `/discourse status`

*Help:* `/discourse help`
```

## Source 5: 04-plugins/09-chat-integration.md > General

[**discourse-chat-integration**](https://meta.discourse.org/t/chatroom-integration-plugin-discourse-chat-integration/66522) abstracts away the boilerplate for integrating Discourse with external chatroom systems. There are three features which a provider implementation can support: **Notifications**, **Slash Commands** and **Transcripts**.

There are two ways you can add a provider: in your own plugin, or by submitting a pull request to **discourse-chat-integration**. This post will detail the latter, but most of the information will work in either scenario.

This post gives a general overview of how things work, but the best way to understand it is to read the code for existing providers. I have tried to document unusual bits with comments, and am happy to answer questions in this topic :slight_smile:

## Source 6: 07-theme-developer-tutorial/04-outlets.md > Choosing an outlet

Section: Choosing an outlet

In the earlier chapter of this tutorial, you used `api.renderInOutlet` to render a component into the `discovery-list-container-top` outlet. But how do we know what outlets are available, where they're located, and what outlet args are available?

Enter: the discourse developer toolbar. If you're running Discourse in a local development environment, you may have spotted this floating on the left-hand side of the screen. If you're developing a theme against a production Discourse environment, open the browser developer console and run `enableDevTools()` to make it appear.

To see the location of all outlets on the current page, click the 🔌 icon in the developer toolbar. You should now see a bunch of green & blue placeholders throughout the application. Green placeholders are for simple outlets where you can render new content. Blue placeholders appear at the beginning and end of each "wrapper outlet".

When you mouseover an outlet, a tooltip will show the available `outletArgs`, and a button to write each argument to the browser developer console to explore in more detail.

## Source 7: 07-theme-developer-tutorial/04-outlets.md > Class-based Components

Section: Class-based Components

For more advanced use-cases, we need a place to store state and JS logic inside a component definition. That can be done using a class-based Glimmer Component. Class based components can also inject application-wide Services to get global information like `currentUser`. A class-based version of our welcome banner would look like:

```gjs
import Component from "@glimmer/component";
import { service } from "@ember/service";

class CustomWelcomeBanner extends Component {
  @service currentUser;

  <template>
    <div class="custom-welcome-banner">
      {{#if this.currentUser}}
        Welcome back @{{this.currentUser.username}}.
      {{else}}
        Welcome to our community.
      {{/if}}
    </div>
  </template>
}
```

You can put this code anywhere that you can access from the initializer. That could mean simply adding it to the top of the file. But in general, once you reach the complexity of a class-based component, it's best to put it in its own file, export it, and then import from the initializer.

So, let's go ahead and create a new file: `javascripts/discourse/components/custom-welcome-banner.gjs`, and include this new component as the default export:

```gjs
import Component from "@glimmer/component";
import { service } from "@ember/service";

export default class CustomWelcomeBanner extends Component {
  @service currentUser;

  <template>
    <div class="custom-welcome-banner">
      {{#if this.currentUser}}
        Welcome back @{{this.currentUser.username}}.
      {{else}}
        Welcome to our community.
      {{/if}}
    </div>
  </template>
}
```

Then, back in the initializer, we can import it using a "relative import" at the top of the file, and then pass it through to the `renderInOutlet` function. The entire initializer should now look like:

```gjs
import { apiInitializer } from "discourse/lib/api";
import CustomWelcomeBanner from "../components/custom-welcome-banner";

export default apiInitializer((api) => {
  api.renderInOutlet("discovery-list-container-top", CustomWelcomeBanner);
});
```

## Source 8: 07-theme-developer-tutorial/04-outlets.md > Conclusion

Section: Conclusion

Now we know how to create and insert content across the whole of Discourse, we'll explore some more advanced concepts you can use in your components. See [the next chapter](https://meta.discourse.org/t/357800)

## Source 9: 07-theme-developer-tutorial/04-outlets.md > General

Discourse uses the [Ember JS Framework](https://emberjs.com/) for its user interface. On top of Ember, Discourse provides a number of APIs to allow themes to customize the user interface. The most commonly-used API is Plugin Outlets.

These outlets are positioned throughout Discourse core, and allow themes to render Ember Components inside them. Those components are given access to some contextual information called "outlet args".

Some outlets also "wrap" part of the core user interface, which allows themes to add their own wrapper HTML around that part of core, or even replace it entirely! These are called "Wrapper Outlets".

## Source 10: 07-theme-developer-tutorial/04-outlets.md > Rendering a simple component

Section: Rendering a simple component

Let's explore the `renderInOutlet` API in more detail.

```js
api.renderInOutlet(outletName, component);
```

The first argument is a string representing the name of the outlet you want to target. The second argument is an Ember Component class. Ember provides a few different options for authoring components, but for new developments in Discourse we recommend "Glimmer Components", authored using the "template tag" format (i.e. `.gjs` files).

The simplest component is a "template only component", and can be authored like this:

```gjs
const MyComponent = <template>Hello World</template>;
api.renderInOutlet("some-outlet", MyComponent);

// Or on one line
api.renderInOutlet("some-outlet", <template>Hello World</template>);
```

Inside the `<template>` you can use handlebars syntax to render simple HTML, dynamic content, and other components. We'll cover a few things here, but [The Ember Guides](https://guides.emberjs.com/release/components/) are the best place to learn more about the syntax and everything that's possible.

To access JavaScript variables from inside the template, you can wrap your variable name in double curly brackets. That's the technique we used in the earlier chapters:

```gjs
const currentUser = api.getCurrentUser();

api.renderInOutlet(
  "discovery-list-container-top",
  <template>
    <div class="custom-welcome-banner">
      {{#if currentUser}}
        Welcome back @{{currentUser.username}}
      {{else}}
        Welcome to our community
      {{/if}}
    </div>
  </template>
);
```

To access contextual arguments passed to Ember Components, you can use the syntax `{{@someArgument}}`. In the case of outlets, all the contextual "outlet arguments" are made available via the `@outletArgs` object.

If you use the developer tools to find the `discovery-list-container-top` outlet, you'll see there are two contextual `outletArgs` available: `category` and `tag`. Let's use the category information to add the category name to our welcome banner:

## Source 11: 07-theme-developer-tutorial/04-outlets.md > Rendering a simple component

Section: Rendering a simple component

tools to find the `discovery-list-container-top` outlet, you'll see there are two contextual `outletArgs` available: `category` and `tag`. Let's use the category information to add the category name to our welcome banner:

```gjs
api.renderInOutlet(
  "discovery-list-container-top",
  <template>
    <div class="custom-welcome-banner">
      {{#if currentUser}}
        Welcome back @{{currentUser.username}}.
      {{else}}
        Welcome to our community.
      {{/if}}
      You're viewing
      {{#if @outletArgs.category}}
        "{{@outletArgs.category.name}}" topics.
      {{else}}
        all topics.
      {{/if}}
    </div>
  </template>
);
```

Save that change, and check the preview in your browser. When you navigate between categories, the banner will update accordingly.

This is a great example of Ember's "autotracking" system. All we have to do is reference the `.category` property, and Ember will automatically take care of re-rendering that part of the HTML whenever the property changes. Magic!

## Source 12: 07-theme-developer-tutorial/04-outlets.md > Wrapper Outlets

Section: Wrapper Outlets

We won't explore them in this tutorial, but Wrapper Outlets work almost exactly the same as normal outlets. The only difference is that your component will replace any core content inside the wrapper. For example, rendering into the "home-logo-contents" outlet would replace the site logo with your own component.

If you want to re-render the wrapped core implementation inside your component, you can use Ember's `{{yield}}` keyword.

## Source 13: badge_name_finder.rb:4 > badge_name_finder.rb:4

### code search hit (pattern: 'class\\s+(Moderator|Moderation|StaffNotice|StaffColor|Ownership|Badge|PostLock|Wiki|ModerationHistory|SlowMode|BulkAction|Category|Topic|Tag)')
File: migrations/lib/importer/name_finder/badge_name_finder.rb:4
```
class BadgeNameFinder < UniqueNameFinderBase
```

## Source 14: category_name_finder.rb:4 > category_name_finder.rb:4

### code search hit (pattern: 'class\\s+(Moderator|Moderation|StaffNotice|StaffColor|Ownership|Badge|PostLock|Wiki|ModerationHistory|SlowMode|BulkAction|Category|Topic|Tag)')
File: migrations/lib/importer/name_finder/category_name_finder.rb:4
```
class CategoryNameFinder < UniqueNameFinderBase
```

## Source 15: composer.js:1069 > composer.js:1069

### code search hit (pattern: '(addStaffNotice|addStaffColor|changeOwnership|grantBadge|lockPost|makeWiki|setSlowMode|bulkAction|archiveTopic|unlistTopic)')
File: frontend/discourse/app/models/composer.js:1069
```
unlistTopic: false,
```

## Source 16: composer.js:218 > composer.js:218

### code search hit (pattern: '(addStaffNotice|addStaffColor|changeOwnership|grantBadge|lockPost|makeWiki|setSlowMode|bulkAction|archiveTopic|unlistTopic)')
File: frontend/discourse/app/models/composer.js:218
```
unlistTopic = false;
```

## Source 17: composer.js:62 > composer.js:62

### code search hit (pattern: '(addStaffNotice|addStaffColor|changeOwnership|grantBadge|lockPost|makeWiki|setSlowMode|bulkAction|archiveTopic|unlistTopic)')
File: frontend/discourse/app/models/composer.js:62
```
unlist_topic: "unlistTopic",
```

## Source 18: index.md > General



## Source 19: post.js:412 > post.js:412

### code search hit (pattern: '(isModerator|canModerate|hasModerationPermissions|checkCategoryAccess|isCategoryModerator)')
File: frontend/discourse/app/models/post.js:412
```
get isModeratorAction() {
```

## Source 20: tag_users.rb:4 > tag_users.rb:4

### code search hit (pattern: 'class\\s+(Moderator|Moderation|StaffNotice|StaffColor|Ownership|Badge|PostLock|Wiki|ModerationHistory|SlowMode|BulkAction|Category|Topic|Tag)')
File: migrations/lib/importer/steps/tags/tag_users.rb:4
```
class TagUsers < ::Migrations::Importer::CopyStep
```
