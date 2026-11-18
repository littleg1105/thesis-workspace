# Passages for story ST-RP-003

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: admin-role.test.api.js:87 > admin-role.test.api.js:87

### code search hit (pattern: '(role|permission|access|authz|authorization).*(condition|filter|scope|limit|restrict)')
File: tests/api/core/admin/admin-role.test.api.js:87
```
expect(permission.conditions).toEqual(['admin::is-creator']);
```

## Source 2: content-types.ts:369 > content-types.ts:369

### code search hit (pattern: '(tag|article|content).*(link|relation|association|join|query|filter)')
File: tests/utils/content-types.ts:369
```
if (options?.contentTypeName && hasInverse(relation)) {
```

## Source 3: features/content-manager.md > Content Manager

Section: Content Manager

<Tldr>
The Content Manager is Strapi’s interface for browsing and editing entries. This documentation gives an overview of the Content Manager and explains the views and how to write content in fields, components, dynamic zones and relational fields.
</Tldr>

From the <Icon name="feather" /> Content Manager, accessible via the main navigation of the admin panel, users can write and manage their content.

<IdentityCard>
  <IdentityCardItem icon="user" title="Role & permission">Minimum "Configure view" permissions in Roles > Plugins - Content Manager.</IdentityCardItem>
  <IdentityCardItem icon="desktop" title="Environment">Available in both Development & Production environment.</IdentityCardItem>
</IdentityCard>

## Source 4: features/content-manager.md > Content Manager > Configuration

Section: Content Manager > Configuration

Both the list view and the edit view can be configured, and the former can either be configured temporarily or permanently.

## Source 5: features/content-manager.md > Content Manager > Overview

Section: Content Manager > Overview

(see <ExternalLink to="../content-manager/configuring-view-of-content-type.md" text="Configuring the views of a content-type"/>). Click on a field name, in the header of the table, to sort on that field. ::: -->

<!-- WON'T BE INTEGRATED - TO BE VALIDATED

#### Filtering entries {#filtering-entries}

Right above the list view table, on the left side of the interface, a <Icon name="funnel-simple" classes="ph-bold" /> **Filters** button is displayed. It allows to set one or more condition-based filters, which add to one another (i.e. if you set several conditions, only the entries that match all the conditions will be displayed).

<ThemedImage
  alt="Filters in the Content Manager"
  sources={{
    light: '/img/assets/content-manager/content-manager_filters2.png',
    dark: '/img/assets/content-manager/content-manager_filters2_DARK.png',
  }}
/>

To set a new filter:

1. Click on the <Icon name="funnel-simple" classes="ph-bold" /> **Filters** button.
2. Click on the 1st drop-down list to choose the field on which the condition will be applied.
3. Click on the 2nd drop-down list to choose the type of condition to apply.
4. Enter the value(s) of the condition in the remaining textbox.
5. Click on the **Add filter** button.

:::note
When active, filters are displayed next to the <Icon name="funnel-simple" classes="ph-bold" /> **Filters** button. They can be removed by clicking on the delete icon <Icon name="x" />.
:::
-->

## Source 6: features/content-manager.md > Content Manager > Overview

Section: Content Manager > Overview

<!--
<ThemedImage
alt="Content Manager"
sources={{
    light: '/img/assets/content-manager-guideflow2.gif',
    dark: '/img/assets/content-manager-guideflow2.gif',
  }}
/>
-->

<!-- TODO: create dark mode version and replace the darkId value -->
<Guideflow lightId="zpen5g4t8p" darkId="9r22q12szr" />

The <Icon name="feather" /> Content Manager contains the available collection and single content-types which were created beforehand using the [Content-type Builder](/cms/features/content-type-builder).

Content can be created, managed and published from the 2 categories displayed in the sub navigation of the <Icon name="feather" /> Content Manager:

- *Collection types*, which lists available content-types managing several entries. For each available collection type, multiple entries can be created, which is why each collection type is divided into 2 interfaces:
  - the list view, which displays a table with all entries created for that collection type.
  - the edit view, which focuses on a chosen entry of your collection type, and from where you can actually manage the content.

- *Single types*, which lists available content-types with only one entry. Unlike collection types, which have multiple entries, single types are not created for multiple uses. In other words, there can only be one default entry per available single type. There is therefore no list view in the Single types category.

:::tip
Click the search icons <Icon name="magnifying-glass" classes="ph-bold" /> to use a text search and find one of your content-types and/or entries more quickly!

Specifically for your collection types' entries, you can also use the <Icon name="funnel-simple" classes="ph-bold" /> **Filters** button to set condition-based filters, which add to one another (i.e., if you set several conditions, only the entries that match all the conditions will be displayed).
:::

<!-- TO INTEGRATE IN THE PAGE? USE A GUIDEFLOW?

From the list view, it is possible to:

## Source 7: features/content-manager.md > Content Manager > Usage

Section: Content Manager > Usage

<br/>

## Source 8: features/content-manager.md > Content Manager > Usage > Creating & Writing content

Section: Content Manager > Usage > Creating & Writing content

<ThemedImage alt="Writing content for a dynamic zone" sources={{ light: '/img/assets/content-manager/edit-view_dynamic-zone-2.png', dark: '/img/assets/content-manager/edit-view_dynamic-zone-2_DARK.png', }} />

1. Click on the <Icon name="plus-circle" /> **Add a component to [dynamic zone name]** button.
2. Choose a component available for the dynamic zone.
3. Fill in the fields of the component.

Dynamic zones' components can also be reordered or deleted directly in the edit view, using buttons displayed in the top right corner of the component area.

- Use the drag & drop button <Icon name="dots-six-vertical" classes="ph-bold" /> to reorder components in your dynamic zone.
- Use the delete button <Icon name="trash"/> to delete a component from your dynamic zone.

:::tip
You can also use the keyboard to reorder components: focus the component using Tab, press Space on the drag & drop button <Icon name="dots-six-vertical" classes="ph-bold" /> and use the arrow keys to then re-order, pressing Space again to drop the item.
:::

:::note
Unlike regular fields, the order of the fields and components inside a dynamic field is important. It should correspond exactly to how end users will read/see the content.
:::

#### Relational fields

Relation-type fields added to a content-type allow establishing a relation with another collection type. These fields are called "relational fields".

The content of relational fields is written from the edit view of the content-type they belong to. However, relational fields can point to one or several entries of the other collection type, this is why in the Content Manager it is possible to manage a content-type's relational fields to choose which entries are relevant.

<details>
<summary>Example of relational fields</summary>

In my Strapi admin panel I have created 2 collection types:

- Restaurant, where each entry is a restaurant
- Category, where each entry is a type of restaurant

I want to assign a category to each of my restaurants, therefore I have established a relation between my 2 collection types: restaurants can have one category.

In the Content Manager, from the edit view of my Restaurant entries, I can manage the Category relational field, and choose which entry of Category is relevant for my restaurant.
<br/>

</details>

<!-- MAY BE REMOVED - FEELS LIKE REPETITION

## Source 9: features/content-manager.md > Content Manager > Usage > Creating & Writing content

Section: Content Manager > Usage > Creating & Writing content

In Strapi, writing content consists in filling up fields, which are meant to contain specific content (e.g. text, numbers, media, etc.). These fields were configured for the collection or single type beforehand, through the [Content-type Builder](/cms/features/content-type-builder).

<ThemedImage
  alt="Edit view to write content"
  sources={{
    light: '/img/assets/content-manager/edit-view3.png',
    dark: '/img/assets/content-manager/edit-view3_DARK.png',
  }}
/>

To write or edit content:

1. In the <Icon name="feather" /> Content Manager:
    - Either click on the **Create new entry** button in the top right corner of the collection type of your choice to create a new entry,
    - Or access the edit view of your already created collection type's entry or single type.
2. Write your content, following the available field schema. You can refer to the table below for more information and instructions on how to fill up each field type.

:::note
New entries are only considered created once some of their content has been written and saved once. Only then will the new entry be listed in the list view.
:::

<!-- MAY BE REMOVED - NOT SURE ABOUT RELEVANCE

:::info
If Draft & Publish is enabled for your content-type (it's enabled by default), the fields work the same way whether you are editing the draft or published version.
:::
-->

| Field name  | Instructions                                                                                                                                                                                                                                                                                                                                                              |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Text        | Write your content in the textbox.

|
| Rich text (Markdown) | Write your textual content in the editor, in Markdown.

Some basic formatting options (titles, bold, italics, underline) are available in the top bar of the editor to apply to selected text.

A **Preview mode/Markdown mode** button to switch between modes is also available.

<br /><br /> 💡 The box can be expanded by clicking on **Expand** in the bottom bar.

It displays side by side, at the same time, the textbox that you can edit and the preview.

|
| Rich text (Blocks) | Write and manage your content in the editor, which automatically renders live all additions/updates.

## Source 10: features/content-manager.md > General

import ScreenshotNumberReference from '/src/components/ScreenshotNumberReference.jsx';

## Source 11: features/users-permissions.md > Users & Permissions > Admin panel configuration

Section: Users & Permissions > Admin panel configuration

The Users & Permissions feature is configured from both the admin panel settings, and via the code base.

## Source 12: features/users-permissions.md > Users & Permissions > Admin panel configuration > Roles

Section: Users & Permissions > Admin panel configuration > Roles

| Instructions | | ------------- | ---------------------------------------- | | Name | Write the new name of the role in the textbox. | | Description | Write the description of the role in the textbox. It should help administrators understand what the role gives access to. |

3. Configure the end-user role's *Permissions* by:
    1. Clicking on the name of the permission category to configure (e.g. Application, Content-Manager, Email etc.).
    2. Ticking the boxes of the actions and permissions to grant for the role.
4. Click on the **Save** button.

:::tip
When ticking an action or permission box, related bound routes of the API are displayed in the right side of the interface.
:::

<ThemedImage
  alt="Configuring a role for end users"
  sources={{
    light: '/img/assets/users-permissions/end-user_roles-config.png',
    dark: '/img/assets/users-permissions/end-user_roles-config_DARK.png',
  }}
/>

#### Deleting a role

**Path:** <Icon name="gear-six" /> *Users & Permissions plugin > Roles*

Although the 2 default end-user roles cannot be deleted, the other ones can, as long as no end user still has this role attributed to their account.

1. Click on the delete button <Icon name="trash" /> on the right side of the role's record.
2. In the deletion window, click on the <Icon name="trash" /> **Confirm** button to confirm the deletion.

## Source 13: features/users-permissions.md > Users & Permissions > Code-based configuration

Section: Users & Permissions > Code-based configuration

While most of the Users & Permissions settings are handled via the admin panel, some more specific settings can be fine-tuned by configuring and customizing your Strapi project's code.

## Source 14: features/users-permissions.md > Users & Permissions > Code-based configuration > Security configuration

Section: Users & Permissions > Code-based configuration > Security configuration

should always include the trailing slash // although in real-world usage you should also include the full paths if (cbUrl.startsWith('https://myproxy.mysite.com/') || cbUrl.startsWith('https://mysite.com/')) { return; }

// Note that you MUST throw an error to fail validation
          // return values are not checked
          throw new Error('Invalid callback url');
        },
      },
    },
  },
```

## Source 15: features/users-permissions.md > Users & Permissions > Usage

Section: Users & Permissions > Usage

The Users & Permissions feature can be used both via the admin panel, to create new end-user accounts, and via the APIs.

## Source 16: features/users-permissions.md > Users & Permissions > Usage > Admin panel usage

Section: Users & Permissions > Usage > Admin panel usage

**Path to use the feature:** <Icon name="feather" /> Content Manager

With the Users & Permissions feature, the end users and their account information are managed as a content-type. When Users & Permissions is installed on a Strapi application, 3 collection types are automatically created, including "User" which is the only one available directly in the Content Manager.

<ThemedImage
  alt="Managing end users via the Content Manager"
  sources={{
    light: '/img/assets/users-permissions/end-user_content-manager.png',
    dark: '/img/assets/users-permissions/end-user_content-manager_DARK.png',
  }}
/>

Registering new end users in a front-end application with the Users & Permissions plugin consists in adding a new entry to the User collection type.

1. Go to the User collection type in the <Icon name="feather" /> Content Manager.
2. Click on the **Create new entry** button in the top right corner.
3. Fill in the default fields of the entry. Additional fields added specifically for your Strapi application by your administrators may be displayed as well.
    | Field     | Instructions    |
    | --------- | ---------------------------- |
    | Username  | Write the username of the end user.    |
    | Email     | Write the complete email address of the end user in the textbox.   |
    | Password  | (optional) Write a new password in the textbox. You can click on the <Icon name="eye" /> icon for the password to be shown. |
    | Confirmed | (optional) Click **ON** for the end-user account to be confirmed.                                           |
    | Blocked   | (optional) Click **ON** to block the account of the end user, to prevent them to access content.            |
    | Role      | (optional) Indicate the role that should be granted to the new end user. If this field is not filled in, the end user will be attributed the role set as default (see "Default role" option in [advanced settings](#advanced-settings)). |
4. Click on the **Save** button.

## Source 17: provider-login.test.api.js:33 > provider-login.test.api.js:33

### code search hit (pattern: '(role|permission|access|authz|authorization).*(condition|filter|scope|limit|restrict)')
File: tests/api/core/admin/ee/provider-login.test.api.js:33
```
const role = await utils.createRole(restrictedRole);
```

## Source 18: provider-options.test.api.js:33 > provider-options.test.api.js:33

### code search hit (pattern: '(role|permission|access|authz|authorization).*(condition|filter|scope|limit|restrict)')
File: tests/api/core/admin/ee/provider-options.test.api.js:33
```
const role = await utils.createRole(restrictedRole);
```

## Source 19: rbac.md > How to create custom conditions for Role-Based Access Control (RBAC)

Section: How to create custom conditions for Role-Based Access Control (RBAC)

Role-Based Access Control (RBAC) is an approach to restricting access to some users. In a Strapi application, users of the admin panel are administrators. Their roles and permissions are [configured in the admin panel](/cms/features/rbac).

## Source 20: rbac.md > How to create custom conditions for Role-Based Access Control (RBAC) > Declaring new conditions

Section: How to create custom conditions for Role-Based Access Control (RBAC) > Declaring new conditions

Declare a single condition as an object, and multiple conditions as an array of objects. Each condition object can have 5 possible properties:

- `displayName` (string): the condition name as shown in the admin panel,
- `name` (string): the condition name, kebab-cased,
- `category` (string, _optional_): conditions can be grouped into categories available [in the admin panel](/cms/features/rbac#setting-custom-conditions-for-permissions); if undefined, the condition will appear under the "Default" category,
- `plugin` (string, _optional_): if the condition is created by a plugin, should be the plugin's name, kebab-cased (e.g `content-manager`),
- `handler`: a function used to verify the condition (see [using the condition handler](#using-the-condition-handler))

Declare and register conditions in the global [`bootstrap` function](/cms/configurations/functions#bootstrap) found in `/src/index.js` (see [Registering conditions](#registering-conditions)).

:::note
The condition `name` property acts as a unique id within its namespace, that is either the plugin if the `plugin` property is defined, or the root namespace.
:::

## Source 21: rbac.md > Role-Based Access Control (RBAC) > Configuration > Editing a role

Section: Role-Based Access Control (RBAC) > Configuration > Editing a role

<ThemedImage alt="Custom conditions" sources={{ light: '/img/assets/users-permissions/administrator_custom-conditions.png', dark: '/img/assets/users-permissions/administrator_custom-conditions_DARK.png', }} />

1. Click on the <Icon name="gear-six" /> **Settings** button of the permission already granted for the role.
2. In the *Define conditions* window, each available permission can be customized with a specific condition. Click on the drop-down list related to the permission you want to customize.
3. Define the custom condition for the chosen permission. You can either:
   - Tick the Default option for all available additional conditions to be applied.
   - Click on the arrow button <Icon name="caret-down" /> to see the available additional conditions and tick only the chosen one(s).
4. Click on the **Apply** button.

:::tip
Once a custom condition is set for a permission, a dot is displayed next to the permission's name and the <Icon name="gear-six" /> **Settings** button.
:::

:::caution
Custom conditions can only be set for permissions that have been ticked to be granted for the role. If not, when clicking the <Icon name="gear-six" /> **Settings** button, the window that opens will remain empty, as no custom condition option will be available.
:::

Other custom conditions can be available if they have been created beforehand for your Strapi application. The following dedicated guide helps you create additional custom conditions:

<CustomDocCardsWrapper>
<CustomDocCard icon="" title="Creating custom RBAC conditions" description="Learn how to create custom RBAC conditions from scratch by customizing the code of your Strapi application." link="/cms/configurations/guides/rbac" />
</CustomDocCardsWrapper>

## Source 22: rbac.md > Role-Based Access Control (RBAC) > Configuration > Editing a role

Section: Role-Based Access Control (RBAC) > Configuration > Editing a role

Single types The Collection types and Single types categories respectively list all available collection and single types for the Strapi application. For each content-type, the administrators can have the permission to perform the following actions: create, read, update, delete and publish.

1. Go to the Collection types or Single types category of the permissions table.
2. Tick the box on the left of the name of the content-type to give access to. By default, all actions can be performed for all fields of the content-type.
3. (optional) Untick the action-related boxes to prevent actions of your choice.
4. (optional) Click the name of the content-type to display its full list of fields. Untick the field and action-related boxes to prevent access and/or action for the fields of your choice. If the [Internationalization feature](/cms/features/internationalization) is installed, define also what permissions should be granted for each available locale.
5. Repeat steps 2 to 4 for each content-type available to which the role should give access.
6. Click on the **Save** button on the top right corner.

##### Plugins and Settings

The Plugins and Settings categories both display a sub-category per available plugin or setting of the Strapi application. Each sub-category contains its own specific set of permissions.

1. Go to the Plugins or Settings category of the permissions table.
2. Click on the name of the sub-category which permissions to configure, to display all available permissions.
3. Tick the boxes of the permissions the role should give access to. You can refer to the table below for more information and instructions.

<Tabs>

<TabItem value="plugins" label="Plugins">

By default, packages permissions can be configured for the [Content-type Builder](/cms/features/content-type-builder), [Upload (i.e. Media Library)](/cms/features/media-library), the [Content Manager](/cms/features/content-manager), and [Users & Permissions](/cms/features/users-permissions) (i.e. the Users & Permissions feature allowing to manage end users). Each package has its own specific set of permissions.

## Source 23: rbac.md > Role-Based Access Control (RBAC) > Configuration > Editing a role

Section: Role-Based Access Control (RBAC) > Configuration > Editing a role

the [Content Manager](/cms/features/content-manager), and [Users & Permissions](/cms/features/users-permissions) (i.e. the Users & Permissions feature allowing to manage end users). Each package has its own specific set of permissions.

| Package name | Permissions | | -------------------- | ----------- | | Content-Releases <br /> *(Releases)* | <ul><li>General</li><ul><li>"Read" - gives access to the Releases feature</li><li>"Create" - allows to create releases</li><li>"Edit" - allows to edit releases</li><li>"Delete" - allows to delete releases</li><li>"Publish" - allows to publish releases</li><li>"Remove an entry from a release"</li><li>"Add an entry to a release"</li></ul></ul> | | Content-Manager | <ul><li>Single types</li><ul><li>"Configure view" - allows to configure the edit view of a single type</li></ul></ul><ul><li>Collection types</li><ul><li>"Configure view" - allows to configure the edit view of a collection type</li></ul></ul><ul><li>Components</li><ul><li>"Configure Layout" - allows to configure the layout of a component</li></ul></ul> | | Content-Type-Builder | <ul><li>General</li><ul><li>"Read" - gives access to the Content-type Builder plugin in read-only mode</li></ul></ul> | | Upload <br /> *(Media Library)* | <ul><li>General</li><ul><li>"Access the Media Library" - gives access to the Media Library plugin</li><li>"Configure view" - allows to configure the view of the Media Library</li></ul></ul> <ul><li>Assets</li><ul><li>"Create (upload)" - allows to upload media files</li> <li>"Update (crop, details, replace) + delete" - allows to edit uploaded media files</li><li>"Download" - allows to download uploaded media files</li><li>"Copy link" - allows to copy the link of an uploaded media file</li></ul></ul> | | Users-Permissions | <ul><li>Roles</li><ul><li>"Create" - allows to create end-user roles</li><li>"Read" - allows to see created end-user roles</li><li>"Update" - allows to edit end-user roles</li><li>"Delete" - allows to delete end-user roles</li></ul></ul><ul><li>Providers</li><ul><li>"Read" - allows to see providers</li><li>"Edit" - allows to edit providers</li></ul></ul><ul><li>Email Templates</li><ul><li>"Read" - allows to access the email templates</li><li>"Edit" - allows to edit email templates</li></ul></ul><ul><li>Advanced settings</li><ul><li>"Read" - allows to access the advanced settings of the Users & Permissions plugin</li><li>"Edit" - allows to edit advanced
