# Passages for story ST-RP-002

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: admin-panel.md > Admin panel configuration > Authentication > Session management

Section: Admin panel configuration > Authentication > Session management

tokens (typically 30 minutes) for API requests - Refresh tokens for obtaining new access tokens - Device-specific sessions for targeted logout - Configurable token lifespans for different security requirements To configure session lifespans and behavior, use the following parameters:

| Parameter                                 | Description                                                                                                                                                                                        | Type          | Default                                                                                                                             |
|-------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------------------------------------------------------------------------------------|
| `auth.sessions`                           | Session management configuration                                                                                                                                                                   | object        | `{}`                                                                                                                                |
| `auth.sessions.accessTokenLifespan`       | Access token lifespan in seconds                                                                                                                                                                   | number        | `1800` (30 minutes)                                                                                                                 |
| `auth.sessions.maxRefreshTokenLifespan`   | Maximum refresh token lifespan in seconds                                                                                                                                                          | number        | `2592000` (30 days, or legacy `expiresIn` value)                                                                                   |
| `auth.sessions.idleRefreshTokenLifespan`  | Idle refresh token timeout in seconds                                                                                                                                                              | number        | `604800` (7 days)                                                                                                                   |
| `auth.sessions.maxSessionLifespan`        | Maximum session duration in seconds                                                                                                                                                                | number        | `2592000` (30 days, or legacy `expiresIn` value)                                                                                   |
| `auth.sessions.idleSessionLifespan`       | Session idle timeout in seconds                                                                                                                                                                    | number        | `3600` (1 hour)                                                                                                                     |

## Source 2: auth-refresh.test.api.js:132 > auth-refresh.test.api.js:132

### code search hit (pattern: '(password|passwd|pwd).*(change|update|reset|modify)')
File: tests/api/plugins/users-permissions/content-api/auth-refresh.test.api.js:132
```
test('Returns jwt and refreshToken after successful password change', async () => {
```

## Source 3: auth.ts:27 > auth.ts:27

### code search hit (pattern: '(password|passwd|pwd).*(change|update|reset|modify)')
File: packages/core/admin/ee/server/src/services/auth.ts:27
```
)}/auth/reset-password?code=${resetPasswordToken}`;
```

## Source 4: authentication.md > Examples cookbook: Authentication flow with JWT > Enhanced Authentication with Session Management

Section: Examples cookbook: Authentication flow with JWT > Enhanced Authentication with Session Management

The above example uses the traditional JWT approach. For enhanced security, you can enable session management mode in your Users & Permissions configuration, which provides shorter-lived access tokens and refresh token functionality.

## Source 5: configurations/users-and-permissions-providers/new-provider-guide.md > Creating and adding a custom Users & Permissions provider

Section: Creating and adding a custom Users & Permissions provider

Strapi provides a list of [built-in providers](/cms/configurations/users-and-permissions-providers#setting-up-the-provider---examples) for the [Users & Permissions feature](/cms/features/users-permissions). You can also create your own provider following this guide.

:::prerequisites
You have read the [Users & Permissions providers documentation](/cms/configurations/users-and-permissions-providers) and understood the login flow.
:::

## Source 6: configurations/users-and-permissions-providers/new-provider-guide.md > Creating and adding a custom Users & Permissions provider > Adding a new provider to your Strapi application > Retrieve your user's information

Section: Creating and adding a custom Users & Permissions provider > Adding a new provider to your Strapi application > Retrieve your user's information

For our Discord provider it will look like the following:

```js
  discord.query().get('users/@me').auth(access_token).request((err, res, body) => {
    if (err) {
      callback(err);
    } else {
      // Combine username and discriminator because discord username is not unique
      const username = `${body.username}#${body.discriminator}`;
      callback(null, {
        username,
        email: body.email
      });
    }
  });
  break;
}
```

Here is the next part of our switch. Now that we have properly configured our provider, we want to use it to retrieve
user information.

Here you see the real power of `purest`, you can simply make a get request on the desired URL, using the `access_token`
from the `query` parameter to authenticate.

That way, you should be able to retrieve the user info you need.

Now, you can simply call the `callback` function with the username and email of your user. That way, Strapi will be able
to retrieve your user from the database and log you in.

## Source 7: configurations/users-and-permissions-providers/new-provider-guide.md > Creating and adding a custom Users & Permissions provider > Creating a custom provider

Section: Creating and adding a custom Users & Permissions provider > Creating a custom provider

You can use [the `register` lifecycle function](/cms/configurations/functions#register) to create your own custom provider in the `src/index.js|ts` file of your Strapi application. Use the following code example adjusted to your needs:

```js title="/src/index.js"
module.exports = {
  register({ strapi }) {
    strapi
      .plugin("users-permissions")
      .service("providers-registry")
      .add("example-provider-name", {
        icon: "",
        enabled: true,
        grantConfig: {
          key: "",
          secret: "",
          callback: `${strapi.config.server.url}/auth/example-provider-name/callback`,
          scope: ["email"],
          authorize_url: "https://awesome.com/authorize",
          access_url: "https://awesome.com/token",
          oauth: 2,
        },
        async authCallback({ accessToken, providers, purest }) {
          // use whatever you want here to get the user info
          return {
            username: "test",
            email: "test",
          };
        },
      });
  },
};
```

For additional information on parameters passed to `grantConfig`, please refer to the  <ExternalLink to="https://github.com/simov/grant" text="`grant` documentation"/>. For additional information about `purest` please refer to <ExternalLink to="https://github.com/simov/purest" text="`purest` documentation"/>.

## Source 8: configurations/users-and-permissions-providers/new-provider-guide.md > Creating and adding a custom Users & Permissions provider > Creating a custom provider > Frontend setup

Section: Creating and adding a custom Users & Permissions provider > Creating a custom provider > Frontend setup

Once you have configured Strapi and the provider, in your frontend application you must:

- Create a button that links to `GET STRAPI_BACKEND_URL/api/connect/${provider}` (e.g., `https://strapi.mywebsite/api/connect/github`).
- Create a frontend route like `FRONTEND_URL/connect/${provider}/redirect` that have to handle the `access_token` param and that have to request `STRAPI_BACKEND_URL/api/auth/${provider}/callback` with the `access_token` parameter.<br/>
  The JSON request response will be `{ "jwt": "...", "user": {...} }`.

Now you can make authenticated requests, as described in [token usage](/cms/features/users-permissions#token-usage).

:::caution Troubleshooting

- **Error 429**: It's most likely because your login flow fell into a loop. To make new requests to the backend, you need to wait a few minutes or restart the backend.
- **Grant: missing session or misconfigured provider**: It may be due to many things.
  - **The redirect url can't be built**: Make sure you have set the backend url in `config/server.js`: [Setting up the server url](/cms/configurations/users-and-permissions-providers#setting-up-the-server-url)
  - **A session/cookie/cache problem**: You can try again in a private tab.
  - **The incorrect use of a domain with ngrok**: Check your urls and make sure that you use the ngrok url instead of `http://localhost:1337`. Don't forget to check the backend url set in the example app at `src/config.js`.
- **You can't access your admin panel**: It's most likely because you built it with the backend url set with a ngrok url and you stopped/restarted ngrok. You need to replace the backend url with the new ngrok url and run `yarn build` or `npm run build` again.
:::

## Source 9: configurations/users-and-permissions-providers/new-provider-guide.md > Creating and adding a custom Users & Permissions provider > Creating a custom provider > Reset password

Section: Creating and adding a custom Users & Permissions provider > Creating a custom provider > Reset password

**Can only be used for users registered using the email provider.**

<Tabs>

<TabItem value="Forgot & Reset flow">

The assumed general flow:

1. The user goes to your **forgotten password page**.
2. The user enters their email address.
3. Your forgotten password page sends a request to the backend to send an email with the reset password link to the user.
4. The user receives the email and clicks on the special link.
5. The link redirects the user to your **reset password page**.
6. The user enters their new password.
7. The **reset password page** sends a request to the backend with the new password.
8. If the request contains the code contained in the link at step 3, the password is updated.
9. The user can log in with the new password.

The following section details steps 3 and 7.

#### Forgotten password: ask for the reset password link

This action sends an email to a user with the link to your reset password page. The link will be enriched with the url param `code` that is needed for the [reset password](#reset-password) at step 7.

First, you must specify the following:

- In the admin panel: _Settings > USERS & PERMISSIONS PLUGIN > Advanced Settings > Reset Password_ page, the `url` to your reset password page.
- In the admin panel: _Settings > USERS & PERMISSIONS PLUGIN > Email Template_ page, the _Shipper email_.

Then, your **forgotten password page** has to make the following request to your backend:

```js
import axios from 'axios';

// Request API.
axios
  .post('http://localhost:1337/api/auth/forgot-password', {
    email: 'user@strapi.io', // user's email
  })
  .then(response => {
    console.log('Your user received an email');
  })
  .catch(error => {
    console.log('An error occurred:', error.response);
  });
```

#### Reset Password: Send the new password

This action will update the user password.
This also works with the [GraphQL Plugin](/cms/plugins/graphql), with the `resetPassword` mutation.

Your **reset password page** has to make the following request to your backend:

```js
import axios from 'axios';

## Source 10: configurations/users-and-permissions-providers/new-provider-guide.md > Creating and adding a custom Users & Permissions provider > Creating a custom provider > Reset password

Section: Creating and adding a custom Users & Permissions provider > Creating a custom provider > Reset password

user password. This also works with the [GraphQL Plugin](/cms/plugins/graphql), with the `resetPassword` mutation. Your **reset password page** has to make the following request to your backend: ```js
import axios from 'axios';

// Request API.
axios
  .post('http://localhost:1337/api/auth/reset-password', {
    code: 'privateCode', // code contained in the reset link of step 3.
    password: 'userNewPassword',
    passwordConfirmation: 'userNewPassword',
  })
  .then(response => {
    console.log("Your user's password has been reset.");
  })
  .catch(error => {
    console.log('An error occurred:', error.response);
  });
```

</TabItem>

<TabItem title="Change the password flow" value="Change the password flow">

You can also update an authenticated user password through the `/change-password` API endpoint:

```js
import axios from 'axios';

// Request API.
axios.post(
  'http://localhost:1337/api/auth/change-password',
  {
    currentPassword: 'currentPassword',
    password: 'userNewPassword',
    passwordConfirmation: 'userNewPassword',
  },
  {
    headers: {
      Authorization: 'Bearer <user jwt>',
    },
  }
);
```

</TabItem>

</Tabs>

## Source 11: environment.md > Users & Permissions session management

Section: Users & Permissions session management

UP_JWT_MANAGEMENT=refresh  # or 'legacy-support'
UP_SESSIONS_ACCESS_TTL=604800  # 1 week in seconds
UP_SESSIONS_MAX_REFRESH_TTL=2592000  # 30 days in seconds
UP_SESSIONS_IDLE_REFRESH_TTL=604800  # 7 days in seconds
UP_SESSIONS_HTTPONLY=false  # true for HTTP-only cookies
UP_SESSIONS_COOKIE_NAME=strapi_up_refresh
UP_SESSIONS_COOKIE_SAMESITE=lax
UP_SESSIONS_COOKIE_PATH=/
UP_SESSIONS_COOKIE_SECURE=false  # true in production
```

## Source 12: features/rbac.md > General

import ScreenshotNumberReference from '/src/components/ScreenshotNumberReference.jsx';

## Source 13: features/rbac.md > Role-Based Access Control (RBAC) > Usage

Section: Role-Based Access Control (RBAC) > Usage

**Path to use the feature:** <Icon name="gear-six" /> *Settings > Administration panel > Users*

The *Users* interface displays a table listing all the administrators of your Strapi application. More specifically, for each administrator listed in the table, their main account information are displayed, including name, email and attributed role. The status of their account is also indicated: active or inactive, depending on whether the administrator has already logged in to activate the account or not.

<ThemedImage
  alt="Users interface"
  sources={{
    light: '/img/assets/users-permissions/usage-interface.png',
    dark: '/img/assets/users-permissions/usage-interface_DARK.png',
  }}
/>

From this interface, it is possible to:

- make a textual search <ScreenshotNumberReference number="1" /> to find specific administrators,
- set filters <ScreenshotNumberReference number="2" /> to find specific administrators,
- create a new administrator account (see [Creating a new account](#creating-a-new-account)) <ScreenshotNumberReference number="3" />,
- delete an administrator account <ScreenshotNumberReference number="4" /> (see [Deleting an account](#deleting-an-account)),
- or access information regarding an administrator account, and edit it <ScreenshotNumberReference number="5" /> (see [Editing an account](#editing-an-account)).


:::tip
Sorting can be enabled for most fields displayed in the table. Click on a field name, in the header of the table, to sort on that field.
:::

## Source 14: features/rbac.md > Role-Based Access Control (RBAC) > Usage > Creating a new account

Section: Role-Based Access Control (RBAC) > Usage > Creating a new account

<ThemedImage
  alt="User invitation"
  sources={{
    light: '/img/assets/users-permissions/invite-new-user.png',
    dark: '/img/assets/users-permissions/invite-new-user_DARK.png',
  }}
/>

1. Click on the <Icon name="envelope" /> **Invite new user** button.
2. In the *Invite new user* window, fill in the Details information about the new administrator:

  | User information | Instructions                                                                 |
  | ---------------- | ---------------------------------------------------------------------------- |
  | First name       | (mandatory) Write the administrator's first name in the textbox.             |
  | Last name        | (mandatory) Write the administrator's last name in the textbox.              |
  | Email            | (mandatory) Write the administrator's complete email address in the textbox. |

3. Fill in the Login settings about the new administrator:

  | Setting          | Instructions                                                                                                    |
  | ---------------- | --------------------------------------------------------------------------------------------------------------- |
  | User's roles     | (mandatory) Choose from the drop-down list the role to attribute to the new administrator.                      |
  | Connect with SSO | (optional) Click **TRUE** or **FALSE** to connect the new administrator account with SSO.                       |

4. Click on the **Invite user** button in the bottom right corner of the *Add new user* window.
5. A URL appears at the top of the window: it is the URL to send the new administrator for them to log in for the first time to your Strapi application. Click the copy button <Icon name="copy" /> to copy the URL.
6. Click on the **Finish** button in the bottom right corner to finish the new administrator account creation. The new administrator should now be listed in the table.

:::note
The administrator invitation URL is accessible from the administrator's account until it has been activated.
:::

## Source 15: features/rbac.md > Role-Based Access Control (RBAC) > Usage > Editing an account

Section: Role-Based Access Control (RBAC) > Usage > Editing an account

<ThemedImage
  alt="Edit an administrator account"
  sources={{
    light: '/img/assets/users-permissions/administrator_edit-info.png',
    dark: '/img/assets/users-permissions/administrator_edit-info_DARK.png',
  }}
/>

1. Click on the name of the administrator whose account you want to edit.
2. In the *Details* area, edit your chosen account details:

| User information      | Instructions  |
| --------------------- | ----------------------- |
| First name            | Write the administrator's first name in the textbox.                                        |
| Last name             | Write the administrator's last name in the textbox.                                         |
| Email                 | Write the administrator's complete email address in the textbox.                            |
| Username              | Write the administrator's username in the textbox.                                          |
| Password              | Write the new administrator account's password in the textbox.                              |
| Confirm password      | Write the new password in the textbox for confirmation.                                     |
| Active                | Click on **TRUE** to activate the administrator's account.                                  |

3. (optional) In the *Roles* area, edit the role of the administrator:
  - Click on the drop-down list to choose a new role, and/or add it to the already attributed one.
  - Click on the delete button <Icon name="x" classes="ph-bold" /> to delete an already attributed role.
4. Click on the **Save** button in the top right corner.

## Source 16: rbac.md > How to create custom conditions for Role-Based Access Control (RBAC)

Section: How to create custom conditions for Role-Based Access Control (RBAC)

Role-Based Access Control (RBAC) is an approach to restricting access to some users. In a Strapi application, users of the admin panel are administrators. Their roles and permissions are [configured in the admin panel](/cms/features/rbac).

## Source 17: rbac.md > Role-Based Access Control (RBAC)

Section: Role-Based Access Control (RBAC)

<Tldr>
Role-Based Access Control (RBAC) manages administrator roles and granular permissions in the admin panel. This documentation covers creating roles, assigning rights, and securing administrative workflows.
</Tldr>

The Role-Based Access Control (RBAC) feature allows the management of the administrators, who are the users of the admin panel. More specifically, RBAC manages the administrators' accounts and roles.

<IdentityCard>
  <IdentityCardItem icon="credit-card" title="Plan">Free feature</IdentityCardItem>
  <IdentityCardItem icon="user" title="Role & permission">CRUD permissions in Roles > Settings - Users & Roles</IdentityCardItem>
  <IdentityCardItem icon="toggle-right" title="Activation">Available and activated by default</IdentityCardItem>
  <IdentityCardItem icon="desktop" title="Environment">Available in both Development & Production environment</IdentityCardItem>
</IdentityCard>

<Guideflow lightId="gky9n4mtdp" darkId="zkjloxzaep"/>

## Source 18: session-manager.test.api.ts:45 > session-manager.test.api.ts:45

### code search hit (pattern: '(session|token|auth).*(revoke|invalidate|destroy|logout|expire)')
File: tests/api/core/admin/session-manager.test.api.ts:45
```
expect(typeof strapi.sessionManager('admin').invalidateRefreshToken).toBe('function');
```

## Source 19: user.ts:228 > user.ts:228

### code search hit (pattern: '(password|passwd|pwd).*(change|update|reset|modify)')
File: packages/core/admin/ee/server/src/services/user.ts:228
```
..._.omit(user, ['password', 'resetPasswordToken', 'registrationToken', 'roles']),
```
