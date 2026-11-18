# Passages for story ST-RP-005

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: Stages.tsx:355 > Stages.tsx:355

### code search hit (pattern: 'permission.*view|view.*permission|can_view|has_permission')
File: packages/core/review-workflows/admin/src/routes/settings/components/Stages.tsx:355
```
id: 'Settings.review-workflows.stage.permissions.label',
```

## Source 2: api/rest/populate-select.md > General

import QsIntroFull from '/docs/snippets/qs-intro-full.md'
import QsForQueryTitle from '/docs/snippets/qs-for-query-title.md'
import QsForQueryBody from '/docs/snippets/qs-for-query-body.md'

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

## Source 5: features/content-manager.md > Content Manager > Configuration > Configuring the list view {#list-view-settings}

Section: Content Manager > Configuration > Configuring the list view {#list-view-settings}

to be used for the field in the list view table. | | Enable sort on this field | Click on **TRUE** or **FALSE** to able or disable the sort on the field. | 4. Click on the **Save** button.

:::note
Relational fields can also be displayed in the list view. There are however some specificities to keep in mind:

- Only one field can be displayed per relational field.
- Only first-level fields can be displayed (i.e. fields from the relation of a relation can't be displayed).
- If the displayed field contains more than one value, not all its values will be displayed, but a counter indicating the number of values. You can hover this counter to see a tooltip indicating the first 10 values of the relational field.

Note also that relational fields have a couple limitations when it comes to sorting options:

- Sorting cannot be enabled for relational fields which display several fields.
- Relational fields cannot be set as default sort.
:::

</TabItem>

</Tabs>

## Source 6: features/content-manager.md > Content Manager > Usage

Section: Content Manager > Usage

<br/>

## Source 7: features/content-manager.md > Content Manager > Usage > Creating & Writing content

Section: Content Manager > Usage > Creating & Writing content

Manager, from the edit view of my Restaurant entries, I can manage the Category relational field, and choose which entry of Category is relevant for my restaurant. <br/> </details> <!-- MAY BE REMOVED - FEELS LIKE REPETITION

The relational fields of a content-type are displayed among regular fields. For each relational field is displayed a drop-down list containing all available entry titles. It allows to choose which entry the relational fields should point to. You can either choose one or several entries depending on the type of relation that was established.-->

<ThemedImage
  alt="Relational fields in the edit view"
  sources={{
    light: '/img/assets/content-manager/edit-view_relational-fields2.png',
    dark: '/img/assets/content-manager/edit-view_relational-fields2_DARK.png',
  }}
/>

<Tabs groupId="RelationalFields">

<TabItem value="OneChoice" label="One-choice relational fields">

Many-to-one, one-to-one, and one-way types of relation only allow to choose one entry per relational field.

<ThemedImage
  alt="One-choice relational fields"
  width="40%"
  sources={{
    light: '/img/assets/content-manager/RF_one-choice2.png',
    dark: '/img/assets/content-manager/RF_one-choice2_DARK.png',
  }}
/>

To select the only relevant relational field's entry:

1. In the content-type's edit view, click on the drop-down list of the relational field.
2. Among the list of entries, choose one.

To remove the entry selected in the drop-down list, click on the delete button <Icon name="x" />.

</TabItem>

<TabItem value="MultipleChoice" label="Multiple-choice relational fields">

Many-to-many, one-to-many, and many-ways types of relation allow to choose several entries per relational field.

<ThemedImage
  alt="Multiple choices relational fields"
  width="40%"
  sources={{
    light: '/img/assets/content-manager/RF_multiple-choices2.png',
    dark: '/img/assets/content-manager/RF_multiple-choices2_DARK.png',
  }}
/>

To select the relevant relational field's entries:

1. In the content-type's edit view, click on the drop-down list of the relational field.
2. Among the list of entries, choose one.
3. Repeat step 2 until all relevant entries have been chosen.

## Source 8: features/content-manager.md > General

import ScreenshotNumberReference from '/src/components/ScreenshotNumberReference.jsx';

## Source 9: features/users-permissions.md > Users & Permissions > Admin panel configuration

Section: Users & Permissions > Admin panel configuration

The Users & Permissions feature is configured from both the admin panel settings, and via the code base.

## Source 10: features/users-permissions.md > Users & Permissions > Admin panel configuration > Roles

Section: Users & Permissions > Admin panel configuration > Roles

The Users & Permissions feature allows to create and manage roles for end users, to configure what they can have access to.

#### Creating a new role

**Path:** <Icon name="gear-six" /> *Users & Permissions plugin > Roles*

On the top right side of the *Roles* interface, an **Add new role** button is displayed. It allows to create a new role for end users of your Strapi application.

Click on the **Add new role** button to be redirected to the roles edition interface, where you will be able to name your new role and define its details and permissions (see [Editing a role](#editing-a-role)).

<ThemedImage
  alt="End-users roles interface"
  sources={{
    light: '/img/assets/users-permissions/end-user_roles.png',
    dark: '/img/assets/users-permissions/end-user_roles_DARK.png',
  }}
/>

:::note
The end-user role attributed by default to all new end users can be defined in the *Advanced settings* sub-section of *Users & Permissions plugin* (see [Advanced settings](#advanced-settings)).
:::

#### Editing a role

**Path:** <Icon name="gear-six" /> *Users & Permissions plugin > Roles*

The *Roles* interface displays all created roles for the end users of your Strapi application.

By default, 2 end-user roles are defined for any Strapi application:

- Authenticated: for end users to access content only if they are logged in to a front-end application.
- Public: for end users to access content without being logged in to a front-end application.

More roles can however be created (see [Creating a new role](#creating-a-new-role)), and all can be edited through the role edition interface.

1. Click on the edit button <Icon name="pencil-simple" /> of the role to edit — except if you directly landed on the role edition interface from creating a new role.
2. Fill in the *Role details*, following the instructions from the table below:

| Role details  | Instructions |
| ------------- | ---------------------------------------- |
| Name          | Write the new name of the role in the textbox. |
| Description   | Write the description of the role in the textbox. It should help administrators understand what the role gives access to. |

## Source 11: features/users-permissions.md > Users & Permissions > Admin panel configuration > Roles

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

## Source 12: features/users-permissions.md > Users & Permissions > Code-based configuration

Section: Users & Permissions > Code-based configuration

While most of the Users & Permissions settings are handled via the admin panel, some more specific settings can be fine-tuned by configuring and customizing your Strapi project's code.

## Source 13: features/users-permissions.md > Users & Permissions > Code-based configuration > Security configuration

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

## Source 14: features/users-permissions.md > Users & Permissions > Usage

Section: Users & Permissions > Usage

The Users & Permissions feature can be used both via the admin panel, to create new end-user accounts, and via the APIs.

## Source 15: features/users-permissions.md > Users & Permissions > Usage > API usage

Section: Users & Permissions > Usage > API usage

"user": { "id": 1, "username": "user", ... } } ```

**Session management mode response:**
```json
{
    "jwt": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...", // Short-lived access token
    "refreshToken": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...", // Long-lived refresh token
    "user": {
        "id": 1,
        "username": "user",
        ...
    }
}
```

</TabItem>
</Tabs>

#### Token usage

The `jwt` may then be used for making permission-restricted API requests. To make an API request as a user place the JWT into an `Authorization` header of the `GET` request.

Any request without a token will assume the `public` role permissions by default. Modify the permissions of each user's role in the admin dashboard.

Authentication failures return a `401 (unauthorized)` error.

The `token` variable is the `data.jwt` received when logging in or registering.

```js
import axios from 'axios';

const token = 'YOUR_TOKEN_HERE';

// Request API.
axios
  .get('http://localhost:1337/posts', {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })
  .then(response => {
    // Handle success.
    console.log('Data: ', response.data);
  })
  .catch(error => {
    // Handle error.
    console.log('An error occurred:', error.response);
  });
```

#### User registration

Creating a new user in the database with a default role as 'registered' can be done like in the following example:

```js
import axios from 'axios';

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

## Source 17: features/users-permissions.md > Users & Permissions > Usage > Admin panel usage

Section: Users & Permissions > Usage > Admin panel usage

end user. If this field is not filled in, the end user will be attributed the role set as default (see "Default role" option in [advanced settings](#advanced-settings)). | 4. Click on the **Save** button.

:::note
If end users can register themselves on your front-end application (see "Enable signups" option in [advanced settings](#advanced-settings)), a new entry will automatically be created and the fields of that entry will be filled up with the information indicated by the end user. All fields can however be edited by an administrator of the Strapi application.
:::

## Source 18: index.tsx:289 > index.tsx:289

### code search hit (pattern: 'permission.*view|view.*permission|can_view|has_permission')
File: packages/core/review-workflows/admin/src/routes/settings/index.tsx:289
```
(state) => state.admin_app.permissions.settings?.['review-workflows']?.main
```

## Source 19: index.tsx:30 > index.tsx:30

### code search hit (pattern: 'permission.*view|view.*permission|can_view|has_permission')
File: packages/core/review-workflows/admin/src/routes/settings/index.tsx:30
```
(state) => state.admin_app.permissions.settings?.['review-workflows']
```

## Source 20: models.md > Models > Model schema > Model attributes

Section: Models > Model schema > Model attributes

is enabled on the content-type_|<ul><li>`locale`</li><li>`localizations`</li></ul> | #### Validations Basic validations can be applied to attributes using the following parameters:

| Parameter | Type    | Description                                                                                               | Default |
| -------------- | ------- | --------------------------------------------------------------------------------------------------------- | ------- |
| `required`     | Boolean | If `true`, adds a required validator for this property                                                     | `false` |
| `max`          | Integer | Checks if the value is greater than or equal to the given maximum                                        | -       |
| `min`          | Integer | Checks if the value is less than or equal to the given minimum                                           | -       |
| `minLength`    | Integer | Minimum number of characters for a field input value                                                      | -       |
| `maxLength`    | Integer | Maximum number of characters for a field input value                                                      | -       |
| `private`      | Boolean | If `true`, the attribute will be removed from the server response.<br/><br/>💡 This is useful to hide sensitive data. | `false` |
| `configurable` | Boolean | If `false`, the attribute isn't configurable from the Content-type Builder plugin.                         | `true`  |

```json title="./src/api/[api-name]/content-types/restaurant/schema.json"

{
  // ...
  "attributes": {
    "title": {
      "type": "string",
      "minLength": 3,
      "maxLength": 99,
      "unique": true
    },
    "description": {
      "default": "My description",
      "type": "text",
      "required": true
    },
    "slug": {
      "type": "uid",
      "targetField": "title"
    }
    // ...
  }
}
```

#### Database validations and settings

:::caution 🚧 This API is considered experimental.
These settings should be reserved to an advanced usage, as they might break some features. There are no plans to make these settings stable.
:::

Database validations and settings are custom options passed directly onto the `tableBuilder` Knex.js function during schema migrations. Database validations allow for an advanced degree of control for setting custom column settings. The following options are set in a `column: {}` object per attribute:

## Source 21: non-visible.test.api.js:2 > non-visible.test.api.js:2

### code search hit (pattern: 'field.*hidden|hidden.*field|is_visible|visible.*field')
File: tests/api/core/content-manager/fields/non-visible.test.api.js:2
```
* This test will use non visible fields and validate they can be filtered and sorted by
```

## Source 22: non-visible.test.api.js:48 > non-visible.test.api.js:48

### code search hit (pattern: 'field.*hidden|hidden.*field|is_visible|visible.*field')
File: tests/api/core/content-manager/fields/non-visible.test.api.js:48
```
* 1.  Filters by non visible field (successfully)
```

## Source 23: rbac.md > How to create custom conditions for Role-Based Access Control (RBAC) > Declaring new conditions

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
