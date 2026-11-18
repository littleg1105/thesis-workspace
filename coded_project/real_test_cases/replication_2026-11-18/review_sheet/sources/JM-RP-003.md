# Passages for story JM-RP-003

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: ChainedHandler.php:105 > ChainedHandler.php:105

### code search hit (pattern: 'validatePassword|passwordValidation')
File: libraries/src/Authentication/Password/ChainedHandler.php:105
```
public function validatePassword($plaintext, $hashed)
```

## Source 2: ChainedHandler.php:108 > ChainedHandler.php:108

### code search hit (pattern: 'validatePassword|passwordValidation')
File: libraries/src/Authentication/Password/ChainedHandler.php:108
```
if ($handler::isSupported() && $handler->validatePassword($plaintext, $hashed)) {
```

## Source 3: LanguageFilter.php:615 > LanguageFilter.php:615

### code search hit (pattern: 'edit.*profile')
File: plugins/system/languagefilter/src/Extension/LanguageFilter.php:615
```
$app->setUserState('com_users.edit.profile.redirect', null);
```

## Source 4: LanguageFilter.php:619 > LanguageFilter.php:619

### code search hit (pattern: 'edit.*profile')
File: plugins/system/languagefilter/src/Extension/LanguageFilter.php:619
```
$app->setUserState('com_users.edit.profile.redirect', 'index.php?Itemid='
```

## Source 5: PasswordField.php:47 > PasswordField.php:47

### code search hit (pattern: 'minimum.*length')
File: libraries/src/Form/Field/PasswordField.php:47
```
* The allowable minimum length of password.
```

## Source 6: PrivacyConsent.php:296 > PrivacyConsent.php:296

### code search hit (pattern: 'edit.*profile')
File: plugins/system/privacyconsent/src/Extension/PrivacyConsent.php:296
```
* If user is already on edit profile screen or view privacy article
```

## Source 7: UserHelper.php:492 > UserHelper.php:492

### code search hit (pattern: 'validatePassword|passwordValidation')
File: libraries/src/User/UserHelper.php:492
```
$match  = $handler->validatePassword($password, $hash);
```

## Source 8: backward-compatibility-policy.md > Minimum technical requirements

Section: Minimum technical requirements

The minimum technical requirements, such as PHP version, database version, etc., can only be increased for the first release of a new major version.

## Source 9: building-extensions/install-update/update-server.md > General

Update Servers
==============

## Source 10: building-extensions/install-update/update-server.md > What you have to do

Section: What you have to do

To provide an update server you have to do 3 things.

## Source 11: building-extensions/install-update/update-server.md > What you have to do > 2 Extension Update

Section: What you have to do > 2 Extension Update

You store on your update server the zip file of the update for your extension.
The filename must match the `<downloadurl>` element in your XML file.

## Source 12: development-strategy/backward-compatibility-policy.md > Applicability

Section: Applicability

The backward compatibility policy can only apply to certain aspects of the software and it is important that these are defined so that everyone is clear and can understand the limits of that promise. In general, backward compatibility applies to, where applicable:

## Source 13: development-strategy/backward-compatibility-policy.md > Applicability > CSS

Section: Applicability > CSS

CSS rules can be updated but not deleted.

## Source 14: development-strategy/backward-compatibility-policy.md > Applicability > Database schemata

Section: Applicability > Database schemata

All database schema changes must be accompanied by a conversion script that can be executed to losslessly convert from the old schema to the new one.

## Source 15: development-strategy/backward-compatibility-policy.md > Applicability > JSON schemata

Section: Applicability > JSON schemata

Adding new entities is generally acceptable; changing or deleting them is not.

## Source 16: development-strategy/backward-compatibility-policy.md > Applicability > JavaScript

Section: Applicability > JavaScript

All JavaScript functions and classes that are not flagged as private/internal and which are not directly associated with an extension.

For example, Javascript found in build/media\_source/com\_content is not part of this policy. Code in build/media\_source/system is part of this policy.

## Source 17: development-strategy/backward-compatibility-policy.md > Applicability > Language keys

Section: Applicability > Language keys

Changing or deleting a language key is considered a backwards compatibility break. Adding new ones is not. Substantially changing the meaning associated with a language key is a compatibility break. Rephrasing something for a more accurate description or proper en-GB grammar is not.

## Source 18: development-strategy/backward-compatibility-policy.md > Applicability > PHP

Section: Applicability > PHP

All PHP code in the /libraries folder which is not flagged as private/internal and is not in the vendor folder is considered to be part of the Joomla API and subject to backwards compatibility constraints.

Additionally extensions are not intended to be extended. For example: plugin classes will be marked as final and are not allowed to be used as base for 3rd party plugins. Extending ArticleModel from com\_content is not intended.

## Source 19: development-strategy/backward-compatibility-policy.md > Applicability > Rendered markup

Section: Applicability > Rendered markup

For the time being, rendered markup is not subject to our backwards compatibility promise. We will try not to change markup in such a way that a site might render differently, but we can't promise not to break anything at the present time. We will work on defining ways in which we might make a backwards compatibility promise for markup in the future, but we do not currently have a satisfactory consensus on a workable standard.

## Source 20: development-strategy/backward-compatibility-policy.md > Applicability > URLs

Section: Applicability > URLs

Any change to a URL that will give a 404 (or some other error) where it previously gave a 200 is a break in backwards compatibility. However, if the change results in a redirect to a new URL (which gives a 200\) then that is acceptable.

In general, if a URL is changed then provided the new URL delivers the exact same resource rendered in the same way then that is not considered to be a break in backwards compatibility. For example, changing the order of the arguments in the query part of a URL is not considered to be a break.

## Source 21: development-strategy/backward-compatibility-policy.md > Applicability > XML schemata

Section: Applicability > XML schemata

Adding new entities and attributes is generally acceptable; changing or deleting them is not.

## Source 22: development-strategy/backward-compatibility-policy.md > Compatibility Plugin

Section: Compatibility Plugin

Deprecated code CAN be moved to a compatibility plugin. The plugin allows a smoother update between major versions. It holds the code from the previous version that might break a site after an update, because an extension is using deprecated code. An extension is only fully compatible when it runs without problems with a disabled compatibility plugin.

The compatibility plugin will be enabled after a major update.

## Source 23: development-strategy/backward-compatibility-policy.md > Deprecation

Section: Deprecation

An element can be marked as being deprecated at any time in the software life cycle but it can only be removed in the 2nd major version following the current major version. Advice on how to amend code that is currently using an element that is marked as deprecated MUST be added to the documentation.

Deprecated elements should be removed as soon as possible from the core product.

For example, code that is deprecated in version 4.3.5 will be scheduled for removal in version 7.0.0. Code that is deprecated in 7.0.0 cannot be removed until the release of version 9.0.0.

Code that is deprecated will have a @deprecated tag added to the appropriate docblock which include the version of the deprecation and the earliest removal version. Also it will be documented in the migration guide on manual.joomla.org. and it will be noted in the release notes. The tag MUST explain a replacement or add a notice that it is removed without replacement.

For example a deprecation block could look like:
@deprecated  4.3 will be removed in 6.0
Use the class \\Joomla\\Component\\Content\\Administrator\\Service\\HTML\\Icon instead

Classes, functions, variables or other items which are marked as **internal**, **final**, **private** are not covered by the deprecation policy and can be removed at any time.

The Production Department Leadership may elect to defer the removal of deprecated elements if deemed appropriate.

## Source 24: development-strategy/backward-compatibility-policy.md > Downgrading

Section: Downgrading

Downgrading a Joomla product is not supported. Changes brought about during an upgrade may be irreversible. So if you experience an issue following an upgrade, you should restore from a backup copy made immediately prior to the upgrade.

Downgrading an element that a Joomla product depends on is also not supported. For example, whilst moving the product to a new host with a lower version of the web server, the database engine, or PHP would normally be expected to work, provided the dependent element is still within the minimum requirements for the product, this cannot be guaranteed because in some cases data used by the product may depend on some property of the dependent element that cannot be reversed. For example, downgrading an encryption library would tend to be problematic.

Similarly, migrating across dependent element types is also not supported. For example, moving from Postgres to MySQL or vice versa, is not supported. There may be third-party tools available which are able to perform such a migration, but these are outside the scope of our support policy.

## Source 25: development-strategy/backward-compatibility-policy.md > General

Backward Compatibility Policy
=============================

The Joomla project seeks to maintain backward compatibility as long as possible and full backward compatibility is guaranteed within a major series. Backward compatibility may only be broken when a new major series is started or in the case of a security release that can’t be made without breaking backward compatibility.

Clean, maintainable code is important, but as time progresses the need to maintain backward compatibility makes software more complex and less maintainable. This [technical debt](http://martinfowler.com/bliki/TechnicalDebt.html) can only be relieved in the first release of a new major series.

Sometimes the best way to continue development is to drop support for some element. This process of deprecation must be handled carefully as it can lead to backward compatibility issues.

## Source 26: development-strategy/backward-compatibility-policy.md > Minimum technical requirements

Section: Minimum technical requirements

The minimum technical requirements, such as PHP version, database version, etc., can only be increased for the first release of a new major version.

## Source 27: development-strategy/backward-compatibility-policy.md > Regressions

Section: Regressions

There will no doubt be occasions when a release unintentionally breaks backward compatibility. If one or more such backward compatibility regressions are found within a major series they will be fixed by making a patch release as soon as possible after their discovery.

## Source 28: development-strategy/backward-compatibility-policy.md > Used libraries

Section: Used libraries

Modern software development often uses libraries from other software providers. They can be updated in minor and patch releases when this is needed to fix a bug or to increase security.  This should not change the technical requirements of the product. In such cases when an update MUST applied the project can fork the library and use the forked version of the library. This is a case to case decision, but we are trying to use a solution with the lowest impact.

Libraries can be upgraded within their major version (if they follow a SemVer like strategy) on a first minor or major Joomla version. We also update libraries in the pre release candidate  phase of the development process of minor and major releases.

Transcendent dependencies of a used library are not part of the b/c policy.

No longer used libraries will be removed in the next major version. We keep files as long as possible to not break sites who have used a library even if we don’t use the library in the core product.

## Source 29: email.md > General

The **email** form field type provides an input field for an email address.

- **type** (mandatory) must be *email*.
- **name** (mandatory) is the unique name of the field.
- **label** (mandatory) (translatable) is the field html label.
- **description** (optional) (translatable) is the [field description](../standard-form-field-attributes.md#description).
- **size** (optional) determines the size of the field on the screen.
- **required** (optional) "true" to enforce a value.
- **class** (optional) for styling.
- **validate** (optional) makes sure it is an email address.

Implemented by: libraries/src/Form/Field/EmailField.php

## Source 30: general-concepts/forms-fields/standard-fields/password.md > Example XML parameter definition

Section: Example XML parameter definition

```xml
<field
        name="mypassword" 
        type="password" 
        default="secret" 
        label="Enter a password" 
        description="" 
        size="5"
/>
```

## Source 31: general-concepts/forms-fields/standard-fields/password.md > See also

Section: See also

* [Text form field type](./text.md)

## Source 32: get-started/technical-requirements.md > Additional Information

Section: Additional Information

- [PHP](https://www.php.net) A popular general-purpose scripting language that is especially suited to web development.
- [MySQL](https://www.mysql.com) is available in several editions. It is normal to install a GPL Community Edition for your software platform.
- [MariaDB](https://mariadb.com) is also available in several editions. It is normal to install a free Community Edition for your software platform.
- [PostgreSQL](https://www.postgresql.org/) is open source and available in numerous editions.
- [Apache](https://httpd.apache.org) HTTP Server Project is an effort to develop and maintain an open-source HTTP server for modern operating systems including UNIX and Windows.
- [Nginx](https://nginx.org) is an HTTP web server, reverse proxy, content cache and load balancer.
- [Microsoft IIS](https://www.iis.net) (Internet Information Services) for Windows® Server is a flexible, secure and manageable Web server for hosting anything on the Web.

## Source 33: get-started/technical-requirements.md > General

Technical Requirements
======================

## Source 34: get-started/technical-requirements.md > Requirements for Supported Software

Section: Requirements for Supported Software

In the following tables the *Recommended* versions of supporting software are known to work with the specified Joomla! version. The *Minimum* versions are guaranteed to work. Older versions may work but are not supported.

## Source 35: get-started/technical-requirements.md > Requirements for Supported Software > Requirements for Joomla! 4.x

Section: Requirements for Supported Software > Requirements for Joomla! 4.x

| Software           | Recommended     | Minimum     |
|--------------------|-----------------|-------------|
| PHP                | 8.2             | 7.2.5       |
| **Databases**      |                 |             |
| MySQL              | 8.0             | 5.6         |
| PostgreSQL         | 11.0            | 11.0        |
| **Web Servers**    |                 |             |
| Apache             | 2.4             | 2.4         |
| Nginx              | 1.18            | 1.10        |
| Microsoft IIS      | 10              | 8           |

**Required PHP Modules:** json, simplexml, dom, zlib, gd, mysqlnd or pdo_mysql or pdo_pgsql  
**Optional Apache Modules:** _mod_rewrite_ extension to use SEO URLs  
**Optional Microsoft IIS Modules:** [URL Rewrite Module](https://learn.iis.net/page.aspx/460/using-url-rewrite-module/) to use SEO URLs

## Source 36: get-started/technical-requirements.md > Requirements for Supported Software > Requirements for Joomla! 5.x

Section: Requirements for Supported Software > Requirements for Joomla! 5.x

| Software           | Recommended     | Minimum     |
|--------------------|-----------------|-------------|
| PHP                | 8.3             | 8.1.0       |
| **Databases**      |                 |             |
| MySQL              | 8.1             | 8.0.13      |
| MariaDB            | 11.1.0          | 10.4.0      |
| PostgreSQL         | 16.0            | 12.0        |
| **Web Servers**    |                 |             |
| Apache             | 2.4             | 2.4         |
| Nginx              | 1.25            | 1.21        |
| Microsoft IIS      | 10              | 10          |

**Required PHP Modules:** json, simplexml, dom, zlib, gd, mysqlnd or pdo_mysql or pdo_pgsql  
**Optional Apache Modules:** _mod_rewrite_ extension to use SEO URLs  
**Optional Microsoft IIS Modules:** [URL Rewrite Module](https://learn.iis.net/page.aspx/460/using-url-rewrite-module/) to use SEO URLs

## Source 37: get-started/technical-requirements.md > Requirements for Supported Software > Requirements for older Versions

Section: Requirements for Supported Software > Requirements for older Versions

If you need the requirements for older Joomla versions please use the Current Releases version switcher in the top right corner to select the [4.4 (Security)](/versioned_docs/version-4.4/get-started/technical-requirements.md) version.

## Source 38: password.md > General

The **password** form field type provides a text box for entry of a password. The password characters will be obscured as they are entered. If the field has a saved value this is entered (in obscured form) into the text box. If not, the default value (if any) is entered.

- **type** (mandatory) must be *password*.
- **name** (mandatory) is the unique name of the field.
- **label** (mandatory) (translatable) is the field html label.
- **description** (optional) (translatable) is the [field description](../standard-form-field-attributes.md#description).
- **default** (optional) is the default password.
- **size** (optional) is the width of the text box in characters. If omitted the width is determined by the browser. The value of size does not limit the number of characters that may be entered.
- **class** (optional) is a CSS class name for the HTML form field. If omitted this will default to 'text_area'.
- **lock** (optional) is a boolean value, if active it removes the password from the output and adds a Modify button to the password field. It only transmits data if the field is in modify mode.

Implemented by: libraries/src/Form/Field/PasswordField.php

## Source 39: security/secure-db-queries.md > General

Secure DB Queries
======================
A SQL injection attack is a type of vulnerability where an attacker is able to manipulate a SQL query by injecting user controlled content.

Consider the following code snippet:

```php
$query = $this->db->createQuery();
$username = $user->username;
$newPassword = password_hash($newPassword, PASSWORD_DEFAULT);

$query->update('#__users')->set('password = "' . $newPassword . '"')->where('username = "' . $username . '"');

$this->db->setQuery($query)->execute();
```

The code is supposed to update the password of the currently logged-in user who's identified by his username and the resulting query for the user "foobar" will look like this:

```sql
UPDATE jos_users SET password = "{HASH}" WHERE username = "foobar";
```

Now let's assume that the user chose `foobar" OR username="admin` as his username of choice. That would result in a very different query:

```sql
UPDATE jos_users SET password = "{HASH}" WHERE username = "foobar" OR username="admin";
```

So, the attacker has injected his user controlled commands in the query, resetting not only his password but also the password of the admin user.

## Source 40: security/secure-db-queries.md > Prevention

Section: Prevention

from "escaping" from the double-quote-prison that you have built in a query: ```php
$query = $this->db->createQuery();
$username = $user->username;
$newPassword = password_hash($newPassword, PASSWORD_DEFAULT);

$query->update('#__users')->set('password = "' . $this->db->escape($newPassword) . '"')->where('username = "' . $this->db->escape($username) . '"');

$this->db->setQuery($query)->execute();
```

You can also remove the manually added double quotes in the query and use the ```quote()``` and ```quoteName()``` methods as these will by default also escape the provided input.

## Source 41: text.md > General

The **text** form field type provides a text box for data entry. If the field has a value saved, this value is displayed when the page is first loaded. If not, the default value (if any) is selected.

- **type** (mandatory) must be *text*.
- **name** (mandatory) is the unique name of the field.
- **label** (mandatory) (translatable) is the field html label.
- **description** (optional) (translatable) is the [field description](../standard-form-field-attributes.md#description).
- **default** (optional) (not translatable) is the default value.
- **size** (optional) is the width of the text box in characters. If omitted the width is determined by the browser. The value of size does not limit the number of characters that may be entered.
- **maxlength** (optional) limits the number of characters that may be entered.
- **class** (optional) is a CSS class name for the HTML form field. If omitted this will default to 'text_area'.
- **readonly** (optional) The field cannot be changed and will automatically inherit the default value. (Possible values: "true", "1", "readonly" to set to true)
- **disabled** (optional) The field cannot be changed and will automatically inherit the default value - it will also not submit. (Possible values: "true", "1", "readonly" to set to true)
- **required** (optional) The field must be filled before submitting the form. (Possible values: "true", "1", "readonly" to set to true)
- **filter** (optional) is the [filter](../standard-form-field-attributes.md#filter) to apply.
- **message** (optional) The error message that will be displayed instead of the default message.
- **hint** (optional) The text displayed in the html placeholder element, usually a lighter coloured hint displayed inside an blank field.
- **inputtype** (optional) Set the HTML5 input type
- **pattern** (optional) A regular expression pattern to use for validation.
- **charcounter** (optional) (from Joomla 4.3) Show a character counter (true or false). Use in conjunction with `maxlength`. Default: false.

The Text field can also take an array of option sub elements in order to show suggestions to user in the text field.

## Source 42: user.md > User Object Properties

Section: User Object Properties

(currently named "Account Details"), and the attributes stored in the params are visible in a subsidiary tab (currently named "Basic Settings"). These are the properties automatically generated on a call to `getIdentity()`, in the order defined in the API documentation

- id - The unique, numerical user id. (In other Joomla database tables this id is used as the foreign key to point to the associated user record).
- name - The name of the user. (e.g. Vint Cerf)
- username - The login/screen name of the user. (e.g. shmuffin1979)
- email - The email address of the user. (e.g. crashoverride@hackers.com)
- password - The encrypted version of the user's password
- password_clear - Set to the user's password only when it is being changed. Otherwise, remains blank.
- block - Set to '1' when the user is set to 'blocked' in Joomla (i.e. prevented from logging on)
- sendEmail - Specifies whether this user should receive system emails or not
- registerDate - Set to the date when the user was first registered.
- lastvisitDate - Set to the date the user last visited the site.
- activation - an activation token. This is used when the site allows users to self-register. To complete account setup, an email is sent to the person who has self-registered, and the link embedded in the email contains this activation token.
- params - a json string of name/value pairs for the subsidiary user attributes (see below).
- groups - an associative array of group id => (string) group id for the user groups that this user is a member of
- guest - If the user is not logged in, this variable will be set to '1'. The other variables will be unset or default values.
- lastResetTime - Set to the last time the password was reset.
- resetCount - Counts the number of password resets.
- requireReset - indicates that this user will be forced to reset the password the next time they log in.

The user attributes that are stored in the `params` field in the database, and that are available via `$user->getParam()` are the following.
