# Passages for story ST-RP-004

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: AuthResponse.tsx:22 > AuthResponse.tsx:22

### code search hit (pattern: '(login|authenticate|auth).*(provider|custom|external)')
File: packages/core/admin/ee/admin/src/pages/AuthResponse.tsx:22
```
id: 'Auth.form.button.login.providers.error',
```

## Source 2: admin-panel-rbac-store-updated.md > The admin panel RBAC system has been updated > Migration > Notes

Section: The admin panel RBAC system has been updated > Migration > Notes

<!-- TODO v5: update links when v5.contributor.strapi.io is hosted at contributor.strapi.io -->
* A new RBAC API is available and users can utilise a middleware system to interact with calls (see <ExternalLink to="https://contributor.strapi.io/exports/classes/StrapiApp#addrbacmiddleware" text="contributors documentation"/>).
* Additional information can be found in the Contributors Documentation, in the <ExternalLink to="https://contributor.strapi.io/docs/core/admin/permissions/frontend/fetching-permissions" text="Fetching permissions"/> and <ExternalLink to="https://contributor.strapi.io/docs/core/admin/features/authentication" text="Authentication"/> sections.

## Source 3: admin-panel.md > Admin panel configuration > Authentication > Session management

Section: Admin panel configuration > Authentication > Session management

Admin authentication uses session management by default for enhanced security.

Session management provides enhanced security for authentication in Strapi applications by using short-lived access tokens paired with longer-lived refresh tokens. This approach reduces the risk of token theft and allows for more granular control over user sessions.

:::caution Serve the admin panel over HTTPS
Since v5.24.0, Strapi stores admin authentication data in secure, HTTP-only cookies. Browsers only accept and send these cookies over HTTPS connections, so attempting to access the admin panel via plain HTTP prevents the session cookie from being set and results in failed logins. Always expose the admin panel through HTTPS in production (for example, by placing Strapi behind a TLS-terminating proxy or load balancer). Local development continues to work with the default configuration because cookies are not marked as secure in that environment.
:::

Strapi's session management system supports both admin panel authentication and Content API authentication through the [Users & Permissions feature](/cms/features/users-permissions). The system provides:

- Short-lived access tokens (typically 30 minutes) for API requests
- Refresh tokens for obtaining new access tokens
- Device-specific sessions for targeted logout
- Configurable token lifespans for different security requirements

To configure session lifespans and behavior, use the following parameters:

## Source 4: admin-permissions-for-plugins.md > How to create admin permissions from plugins

Section: How to create admin permissions from plugins

When [developing a Strapi plugin](/cms/plugins-development/developing-plugins), you might want to create admin permissions for your plugin. By doing that you can hook in to the [RBAC system](/cms/features/rbac) of Strapi to selectively grant permissions to certain pieces of your plugin.

To create admin permissions for your Strapi plugin, you'll need to register them on the server side before implementing them on the admin side.

## Source 5: configurations/users-and-permissions-providers/new-provider-guide.md > Creating and adding a custom Users & Permissions provider > Adding a new provider to your Strapi application > Configure your provider request

Section: Creating and adding a custom Users & Permissions provider > Adding a new provider to your Strapi application > Configure your provider request

Configure the new provider in the `Provider.js` file at the `getProfile` function.

The `getProfile` takes three params:

- **provider**: The name of the used provider as a string.
- **query**: The query is the result of the provider callback.
- **callback**: The callback function who will continue the internal Strapi login logic.

Here is an example that uses the `discord` provider.

## Source 6: features/admin-panel.md > Administration panel

Section: Administration panel

<Tldr>
The admin panel acts as Strapi’s back office for managing content types, entries, and both administrator and end‑user accounts. This documentation gives an overview of the admin panel before focusing on profile settings that manage interface language and mode, login and personal information, and logo for branding.
</Tldr>

The admin panel is the back office of your Strapi application. From the admin panel, you will be able to manage content-types and write their actual content, but also manage users, both administrators and end users of your Strapi application.

<ThemedImage
alt="Homepage of the Admin Panel"
sources={{
    light: '/img/assets/admin-homepage/admin-panel-homepage-with-tour.png',
    dark: '/img/assets/admin-homepage/admin-panel-homepage-with-tour_DARK.png',
  }}
/>

:::tip
You can [create your own widgets](/cms/admin-panel-customization/homepage) to customize the admin panel's homepage.

You can also customize the layout (widget controls appear when you hover over a widget or between widgets):
- **Resize**: Drag the divider in a two-widget row left or right.
- **Reorder**: Drag the <Icon name="dots-six-vertical" classes="ph-bold" /> button to move a widget.
- **Delete**: Click the <Icon name="trash"/> button.
- **Restore**: Use the "Add widget" button at the top of the page to bring back a deleted widget.
:::

## Source 7: features/admin-panel.md > Administration panel > Configuration

Section: Administration panel > Configuration

**Path to configure the admin panel:** Account name or initials (bottom left hand corner) > Profile

If you are a new administrator, we recommend making sure your profile is all set, before diving into your Strapi application. From your administrator profile, you are able to modify your user information (name, username, email, password). You can also choose the language and mode of the interface for your Strapi application.

<ThemedImage
alt="Homepage of the Admin Panel"
sources={{
    light: '/img/assets/getting-started/user-information-profile.png',
    dark: '/img/assets/getting-started/user-information-profile_DARK.png',
  }}
/>

There are many more configuration and customization options available. See the following pages for more details:

<CustomDocCardsWrapper>
  <CustomDocCard icon="panorama" title="Code-based configuration" description="Configure the appearance, security, and features of the Strapi admin panel via the /config/admin file." link="/cms/configurations/admin-panel" />
  <CustomDocCard icon="wrench" title="Customization" description="Match your branding, replace the WYSIWYG editor, configure the bundler, extend features, and more." link="/cms/admin-panel-customization" />
</CustomDocCardsWrapper>

## Source 8: features/admin-panel.md > Administration panel > Configuration > Changing account password

Section: Administration panel > Configuration > Changing account password

1. Go to the *Change password* section of your profile.
2. Fill in the following options:

| Password modification | Instructions                                |
| --------------------- | ------------------------------------------- |
| Current password      | Write your current password in the textbox. |
| Password              | Write the new password in the textbox.      |
| Password confirmation | Write the same new password in the textbox. |

3. Click on the **Save** button.

:::tip
You can click on the <Icon name="eye" /> icon for the passwords to be shown.
:::

## Source 9: features/admin-panel.md > Administration panel > Configuration > Choosing interface language

Section: Administration panel > Configuration > Choosing interface language

In the *Experience* section of your profile, select your preferred language using the *Interface language* dropdown.

:::note
Keep in mind that choosing an interface language only applies to your account on the admin panel. Other users of the same application's admin panel can use a different language.
:::

## Source 10: features/admin-panel.md > Administration panel > Configuration > Choosing interface mode (light, dark)

Section: Administration panel > Configuration > Choosing interface mode (light, dark)

By default, the chosen interface mode is based on your browser's mode. You can however, in the *Experience* section of your profile, manually choose either the Light Mode or Dark Mode using the *Interface mode* dropdown.

:::note
Keep in mind that choosing an interface mode only applies to your account on the admin panel.
:::

## Source 11: features/admin-panel.md > Administration panel > Configuration > Customizing the logo

Section: Administration panel > Configuration > Customizing the logo

**Path to configure the admin panel:** <Icon name="gear-six" /> *Settings > Global settings > Overview*

The default Strapi logos, displayed in the main navigation of a Strapi application and the authentication pages, can be modified.

1. Click on the upload area for *Menu logo* or *Auth logo*.
2. Upload your chosen logo, either by browsing files, drag & dropping the file in the right area, or by using a URL. The logo shouldn't be more than 750x750px. 
3. Click on the **Upload logo** button in the upload window.
4. Click on the **Save** button in the top right corner.

Once uploaded, the new logo can be replaced with another one <Icon name="plus" classes="ph-bold"/>, or reset <Icon name="arrow-clockwise" classes="ph-bold"/> with the default Strapi logo or the logo set in the configuration files.

:::note
Both logos can also be customized programmatically via the Strapi application's configuration files (see [Admin panel customization](/cms/admin-panel-customization/logos)). However, the logos uploaded via the admin panel supersedes any logo set through the configuration files.
:::

<ThemedImage
  alt="Custom logo settings"
  sources={{
    light: '/img/assets/settings/settings_custom-logo.png',
    dark: '/img/assets/settings/settings_custom-logo_DARK.png',
  }}
/>

## Source 12: features/admin-panel.md > Administration panel > Configuration > Modifying profile information (name, email, username)

Section: Administration panel > Configuration > Modifying profile information (name, email, username)

1. Go to the *Profile* section of your profile.
2. Fill in the following options:

| Profile & Experience | Instructions                                      |
| -------------------- | ------------------------------------------------- |
| First name           | Write your first name in the textbox.             |
| Last name            | Write your last name in the textbox.              |
| Email                | Write your complete email address in the textbox. |
| Username             | (optional) Write a username in the textbox.       |

3. Click on the **Save** button.

## Source 13: features/admin-panel.md > Administration panel > Configuration > Resetting guided tour

Section: Administration panel > Configuration > Resetting guided tour

In the *Guided tour* section of your profile, you can click the **Reset guided tour** button to reset the guided tour which is available in the homepage of the admin panel. It allows you to see again the guided tour of the admin panel if you closed it beforehand, and to follow again its various steps.

## Source 14: features/admin-panel.md > Administration panel > Overview

Section: Administration panel > Overview

:::prerequisites
There are a few factors that you should keep in mind when using the admin panel, as they could modify the interface and your experience with it.

- **Development, Staging or Production Environment** <br/> Your content structure and application configuration change status: from development environment to production or staging environment once deployed. Some features are only available in development. Check the Identity Cards to know when features are usable.

- **License and Pricing Plans** <br/> Some features's availability or limits depend on whether your application is using the free Community Edition, the <ExternalLink to="https://strapi.io/pricing-self-hosted" text="Growth plan"/>, or the <ExternalLink to="https://strapi.io/pricing-self-hosted" text="Enterprise plan"/>. Look for the <GrowthBadge /> and <EnterpriseBadge /> badges in the docs.

- **Roles and Permissions** <br/> Some features and the content itself are ruled by a system of permissions that can be defined at a detailed level. Depending on your role and permissions, you may not be able to access all the features and options. Read the [RBAC feature documentation](/cms/features/rbac) for more information.

- **Future flags** <br/> Some incoming Strapi features are not yet ready to be shipped to all users, but Strapi still offers community users the opportunity to provide early feedback. These experimental features require enabling the corresponding future flags. Look for the <FeatureFlagBadge /> badge in the docs and read the [Feature flags documentation](/cms/configurations/features#enabling-a-future-flag) for more information.
:::

<Guideflow lightId="dkd2m1lsgr" darkId="dkd2mjlugr"/>

## Source 15: features/admin-panel.md > Administration panel > Usage

Section: Administration panel > Usage

:::caution
In order to access the admin panel, your Strapi application must be launched, and you must be aware of the URL to its admin panel (e.g. `api.example.com/admin`).
:::

To access the admin panel:

1. Go to the URL of your Strapi application's admin panel.
2. Enter your credentials to log in.
3. Click on the **Login** button. You should be redirected to the homepage of the admin panel.

:::note
If you prefer or are required to log in via an SSO provider, please refer to the [Single Sign-On documentation](/cms/features/sso).
:::

<ThemedImage
alt="Login page"
sources={{
    light: '/img/assets/getting-started/login-page-sso.png',
    dark: '/img/assets/getting-started/login-page_DARK.png',
  }}
/>

## Source 16: getting-started/setting-up-admin-panel.md > Accessing the admin panel

Section: Accessing the admin panel

The admin panel is the back office of your Strapi application. From the admin panel, you will be able to manage content-types, and write their actual content. It is also from the admin panel that you will manage users, both administrators and end users of your Strapi application.

:::caution
In order to access the admin panel, your Strapi application must be launched, and you must be aware of the URL to its admin panel (e.g. `api.example.com/admin`).
:::

<ThemedImage
alt="Login page"
sources={{
    light: '/img/assets/getting-started/login-page-sso.png',
    dark: '/img/assets/getting-started/login-page_DARK.png',
  }}
/>

To access the admin panel:

1. Go to the URL of your Strapi application's admin panel.
2. Enter your credentials to log in.
3. Click on the **Login** button. You should be redirected to the homepage of the admin panel.

## Source 17: getting-started/setting-up-admin-panel.md > Accessing the admin panel > Using SSO for authentication {#using-sso}

Section: Accessing the admin panel > Using SSO for authentication {#using-sso}

<EnterpriseBadge /> <SsoBadge />

If your Strapi application was configured to allow authentication through SSO (see [Configuring Single Sign-On](/cms/features/sso)), you can access the admin panel using a specific provider instead of logging in with a regular Strapi administrator account.

To do so, in the login page of your Strapi application, click on a chosen provider. If you cannot see your provider, click the <Icon name="dots-three-outline" /> button to access the full list of all available providers. You will be redirected to your provider's own login page where you will be able to authenticate.

## Source 18: getting-started/setting-up-admin-panel.md > General

Before going over individual features, we recommend the following steps to set up and configure your Strapi admin panel correctly. Once you complete the setup, you can access the admin panel through the provided URL.

## Source 19: getting-started/setting-up-admin-panel.md > Setting up your administrator profile

Section: Setting up your administrator profile

If you are a new administrator, we recommend making sure your profile is all set, before diving into your Strapi application. From your administrator profile, you are able to modify your user information, such as name, username, email or password. You can also choose the language of the interface for your Strapi application.

<ThemedImage
alt="Homepage of the Admin Panel"
sources={{
    light: '/img/assets/getting-started/user-information-profile.png',
    dark: '/img/assets/getting-started/user-information-profile_DARK.png',
  }}
/>

To modify your user information:

1. Click on your account name or initials in the bottom left hand corner of the main navigation of your Strapi application.
2. In the drop-down menu, click on **Profile**.
3. Modify the information of your choice:

| Profile & Experience | Instructions                                                                                                                                                                                                      |
| -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| First name           | Write your first name in the textbox.                                                                                                                                                                             |
| Last name            | Write your last name in the textbox.                                                                                                                                                                              |
| Email                | Write your complete email address in the textbox.                                                                                                                                                                 |
| Username             | (optional) Write a username in the textbox.                                                                                                                                                                       |
| Interface language   | Among the drop-down list, choose a language for your Strapi application interface.                                                                                                                                |
| Interface mode       | Among the drop-down list, choose a mode for your Strapi application interface: either "Light mode" or "Dark mode". Note that by default, the chosen mode for a Strapi application is based on the browser's mode. |

4. Click on the **Save** button.

## Source 20: getting-started/setting-up-admin-panel.md > Setting up your administrator profile > Changing your password

Section: Setting up your administrator profile > Changing your password

To change the password of your account:

1. Go to your administrator profile.
2. Fill in the password-related options:

| Password modification |                                                                                                                  |
| --------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Current password      | Write your current password in the textbox. <br/> 💡 You can click on the <Icon name="eye" /> icon for the password to be shown. |
| Password              | Write the new password in the textbox. <br/> 💡 You can click on the <Icon name="eye" /> icon for the password to be shown.      |
| Password confirmation | Write the same new password in the textbox. <br/> 💡 You can click on the <Icon name="eye" /> icon for the password to be shown. |

3. Click on the **Save** button.

---

Congratulations on being a new Strapi user! You're now ready to discover all the features and options that Strapi has to offer!

## Source 21: openapi-generate.test.cli.ts:55 > openapi-generate.test.cli.ts:55

### code search hit (pattern: '(login|authenticate|auth).*(provider|custom|external)')
File: tests/cli/tests/strapi/strapi/openapi-generate.test.cli.ts:55
```
expect(hasPathEndingWith('/auth/{provider}/callback')).toBe(true);
```

## Source 22: rbac.md > How to create custom conditions for Role-Based Access Control (RBAC)

Section: How to create custom conditions for Role-Based Access Control (RBAC)

Role-Based Access Control (RBAC) is an approach to restricting access to some users. In a Strapi application, users of the admin panel are administrators. Their roles and permissions are [configured in the admin panel](/cms/features/rbac).

## Source 23: routes-list.test.cli.js:108 > routes-list.test.cli.js:108

### code search hit (pattern: '(login|authenticate|auth).*(provider|custom|external)')
File: tests/cli/tests/strapi/strapi/routes-list.test.cli.js:108
```
│ HEAD|GET           │ /api/auth/:provider/callback                                                    │
```

## Source 24: routes-list.test.cli.js:178 > routes-list.test.cli.js:178

### code search hit (pattern: '(role|permission|access).*(restrict|check|validate|authorize)')
File: tests/cli/tests/strapi/strapi/routes-list.test.cli.js:178
```
│ POST               │ /admin/permissions/check                                                        │
```

## Source 25: sso.md > Single Sign-On (SSO) > Configuration > Admin panel settings

Section: Single Sign-On (SSO) > Configuration > Admin panel settings

**Path to configure the feature:** <Icon name="gear-six" /> *Global settings > Single Sign-On*

1. In the *Single Sign-On* interface, define your chosen new settings:

| Setting name      | Instructions      |
| ----------------- | ---------------------|
| Auto-registration | Click on **True** to allow the automatic creation of a new Strapi administrator when an SSO login does not match an existing Strapi administrator account. If this setting is set on **False**, new Strapi administrators accounts must be created manually beforehand. |
| Default role      | Choose among the drop-down list the role to attribute by default to auto-registered Strapi administrators through SSO login.           |
| Local authentication lock-out | Choose among the drop-down list the roles for which the local authentication capabilities are disabled (see [Users & Permissions feature](/cms/features/users-permissions#advanced-settings) documentation).<br />Users locked out of local authentication will be forced to use SSO to login and will not be able to change or reset their password. |

2. Click the **Save** button.

:::danger
Don't select _Super Admin_ in the roles list for the _Local authentication lock-out_. If _Super Admin_ is selected, it becomes possible to accidentally lock oneself out of the Strapi admin panel entirely. A fix will be provided soon.

In the meantime, the only way to get in if the Super Admin can't log in is to temporarily disable the SSO feature entirely, log in with username and password to remove the _Super Admin_ role from the _Local authentication lock-out_ list, and then re-enable SSO.
:::

<ThemedImage
  alt="SSO settings"
  sources={{
    light: '/img/assets/settings/settings-sso.png',
    dark: '/img/assets/settings/settings-sso_DARK.png',
  }}
/>
