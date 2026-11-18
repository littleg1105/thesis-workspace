# Passages for story JM-RP-001

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: AdministratorApplication.php:345 > AdministratorApplication.php:345

### code search hit (pattern: 'function\\s+login')
File: libraries/src/Application/AdministratorApplication.php:345
```
public function login($credentials, $options = [])
```

## Source 2: AjaxHandlerLogin.php:144 > AjaxHandlerLogin.php:144

### code search hit (pattern: 'function\\s+login')
File: plugins/system/webauthn/src/PluginTraits/AjaxHandlerLogin.php:144
```
private function loginUser(int $userId): void
```

## Source 3: CMSApplication.php:889 > CMSApplication.php:889

### code search hit (pattern: 'function\\s+login')
File: libraries/src/Application/CMSApplication.php:889
```
public function login($credentials, $options = [])
```

## Source 4: default.php:5 > default.php:5

### code search hit (pattern: 'passkey|webauthn|fido2')
File: plugins/multifactorauth/webauthn/tmpl/default.php:5
```
* @subpackage  Multifactorauth.webauthn
```

## Source 5: general-concepts/user.md > Determining Status

Section: Determining Status

Frequently, you will just want to make sure the user is logged in before continuing. The `guest` property will be set to '1' when the current user is not logged in. When the user is authenticated, `guest` will be set to '0'.

```php
$user = \Joomla\CMS\Factory::getApplication()->getIdentity();
if ($user->guest) {
	echo "<p>You must login to see this content.</p>";
} else {
	echo "<p>You are logged in, you can see the content.</p>";
}
```

(If you've used `loadUserById` or `loadUserByUsername` to find the user object of another user on the system, then note that `guest` does not indicate whether this user is "logged on" or not (in the sense of there being a current session cookie for that user); `guest` set to 0 is more an indication that a valid user record has been loaded.)

## Source 6: general-concepts/user.md > Overview

Section: Overview

This page describes the functionality associated with the Joomla `User` class, accessible via the [User API](cms-api://classes/Joomla-CMS-User-User.html). At the bottom of the page there is also the code of a module that you can install to demonstrate some of this functionality.

In general, the `user` represents the identity of someone who can log on to a Joomla instance, whether that be the front-end, back-end (Administrator functionality) or both. Associated with the `user` is

- static information such as username and email address, as well as user preferences regarding language, preferred editor, etc.
- dynamic information such as the last logon date/time
- privileges data, specifying the privileges that each user has, which allow him/her to perform actions on items within the Joomla instance.

The Joomla User APIs allow you to view the user account attributes, modify those attributes, check user privileges, delete user accounts and perform user account management functions such as block an account.

Setting some of the user attributes impacts the user's ability to log on – e.g. blocking the account or changing the password. However, the User API code won't include other actions that you may need to take in conjunction with that – e.g. sending users an email to warn them that they're blocked.

## Source 7: general-concepts/user.md > Privileges > getAuthorisedGroups()

Section: Privileges > getAuthorisedGroups()

`$user->getAuthorisedGroups()` returns an array of User Group ids which this user is within. You can see the User Group ids by navigating to the admin Users / Groups page.

## Source 8: general-concepts/user.md > User Object Properties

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

## Source 9: index.md > To know before start

Section: To know before start

One of the current authentication the Joomla API use is a token based one. (It also has one for credentials, username and password, but you should always avoid using this one).

As a result, **the core was though and was develop for administration functionality and the idea for the application to interact with itself**. So the Authentication has been designed around that.

Although, if your content is designed to just outright be public (e.g. blog posts in your app) you can just use the public flag in your webservice plugin (more on this below).

## Source 10: logging-on.md > Logging on using hard-coded credentials

Section: Logging on using hard-coded credentials

You can do this by

```php
$username = "myuser";
$password = "mypassword";
$credentials = ['username' => $username, 'password' => $password];
$logged_in = $app->login($credentials, []);
```

As you can see from the basic script in the previous section, you don't need to be logged on to perform operations such as database queries. But if you are using Joomla code (eg a `com_content` ArticleModel) then you are likely to find that that code checks permissions before permitting an action, and so you need to be logged-on as an authorised user for the functionality to work. 

Of course, if you're using hard-coded credentials then there's no check that the person running the script is a valid user of the Joomla site, so either the functionality has to be open to anyone, or you have to define some other mechanism to restrict access to the PHP script.

Also a major danger of this approach is that you can leave someone logged onto your Joomla site with your hard-coded credentials. Someone can run your PHP script, and immediately afterwards access the Joomla site, and find themselves logged on as the username you hard-coded in your script. This is because the Joomla startup routines set up PHP register shutdown functions which receive control when your script finishes. These routines then store the session data which includes your hard-coded username, and the HTTP response to the script includes the session cookie being sent down to the browser. If the user then access the Joomla site the browser sends the session cookie to the server, Joomla reads it and accesses the session data, and treats as logged-on any user found there.

For this reason it's recommended that you specifically logout the user in your script:

```php
$app->logout();
```

Even then, if the code you're running causes an exception, and you haven't enclosed it within a try/catch block, then the general Joomla exception handler will gain control, which will cause your script to terminate abruptly before your `logout()` call, and also store the user details in the session data.

## Source 11: technical-requirements.md > Requirements for Supported Software > Requirements for older Versions

Section: Requirements for Supported Software > Requirements for older Versions

If you need the requirements for older Joomla versions please use the Current Releases version switcher in the top right corner to select the [4.4 (Security)](/versioned_docs/version-4.4/get-started/technical-requirements.md) version.

## Source 12: user-interface-text/words2watch.md > General

Component within Joomla!, and always two words. If referring to a news feed and not the component then still two words but not capitalised                                                                      |
| necessary and necessity                     | neccessary                                             | Spelled with one c and a double s.

|
| OK                                          | Ok, ok                                                 | Capitalise both letters                                                                                                                                                                                                                                 |
| online                                      | on-line on line                                        | One word  lower case                                                                                                                                                                                                                                    |
| Open Source (OS)                            | Open source                                            | Capitalise the O and S.

|                                                                                               |
| overwrite                                   | over write over-write                                  | One word                                                                                                                                                                                                                                                |
| page break                                  | pagebreak                                              | two words not one                                                                                                                                                                                                                                       |
| password                                    | pass word                                              | One word                                                                                                                                                                                                                                                |
| passkey                                     | Passkey, PassKey                                       | Passkey is a common noun (capitalise as you would do for password)                                                                                                                                                                                      |
| pdf                                         | PDF                                                    | lower case                                                                                                                                                                                                                                              |
| PHP                                         | php                                                    | Always capitalise except when used as a file extension or in code                                                                                                                                                                                       |
| phpass                                      | PHPass                                                 | Always lowercase even when at the start of the sentence or in a title                                                                                                                                                                                   |
| Plugin(s)                                   | plug-in                                                | One word                                                                                                                                                                                                                                                |
| PostScript                                  | Post Script post-script                                | One word.

Capitalise P and S.

|
| practice and practise                       |                                                        | Use practice as a noun when describing actually doing something rather than just discussing it or theories about it.

|
| program and programme                       |                                                        | program when referring to code; otherwise programme                                                                                                                                                                                                     |
| proofread                                   | proof-read                                             | proofed                                                                                                                                                                                                                                                 |
| reCAPTCHA                                   | recaptcha Recaptcha ReCaptcha ReCAPTCHA                | This is the name of a specific product/service from google so should be spelt exactly this way.

It is never capitalised even at the beginning of a sentence.

|
| receive                                     | recieve                                                | Use i before e except after c.

|
| RSS                                         | rss                                                    | Always capitalise except when used as a file extension or in code                                                                                                                                                                                       |
| SEF                                         | Sef sef                                                | Always capitalise                                                                                                                                                                                                                                       |
| semicolon                                   | semi colon semi-colon                                  | One Word                                                                                                                                                                                                                                                |
| separate                                    | seperate                                               | Spell with -par- in the middle.

|
| shall                                       |                                                        | Do not use.

A better word is will.

## Source 13: user-interface-text/words2watch.md > General

Words to Watch
==============

**This is a 'living document' that can be updated as needed over time.**

Words to Watch (W2W) are words commonly misspelled or which may have variations that depend on the Joomla! style guide choices.

| Accepted Word                               | Unacceptable Word                                      | Detail                                                                                                                                                                                                                                                  |
|---------------------------------------------|--------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Administrator                               | administrator                                          | Always capitalise when referring to the Joomla!

User level or the Backend Administrator.

When referring to the site administrator then it is lowercase                                                                                                  |
| address                                     |                                                        | Spell with a double d.

|
| adapter                                     | adaptor                                                | someone who adapts; adaptor plug                                                                                                                                                                                                                        |
| a lot                                       | alot                                                   | Use as two words, not one.

|
| allowed list                                | allowlist                                              | Use as two words, not one.

|
| amend and amendment                         |                                                        | Spell with a single m at the beginning.

|
| Article                                     |                                                        | Capitalise the word Article when referring to the element of Joomla!

content.

|
| AutoCorrect                                 |                                                        | One word with capitalisation as shown                                                                                                                                                                                                                   |
| Backend                                     | back end back-end                                      | One word not hyphenated or two words.

|                                                                                                                                                                          |
| backup and back up                          |                                                        | Use backup when used as an adjective,  as in "he had a backup disk in his bag" and use back up when using it as a verb,  as in "don’t forget to back up your hard drive".

|
| Banner                                      |                                                        | Always capitalise when referring to the Component element or Manager function.

|
| bitmap                                      | bit map or bit-map                                     | One word not hyphenated or two words.

|
| ~~blacklist~~                               | ~~black list~~                                         | Use forbidden list                                                                                                                                                                                                                                      |
| cacheable                                   | cachable                                               | The 'e' should not be dropped.

|
| CAPTCHA                                     | captcha Captcha                                        | Captcha is an acronym that stands for Completely Automated Public Turing test to tell Computers and Humans Apart.

It is pronounced as a real word and not spelled out then it should be written as captcha according to our style guide (see acronyms).

|
| Category (Manager)                          |                                                        | Always capitalise when referring to the Component element or Manager function.

## Source 14: user-interface-text/words2watch.md > General

licence and license | | Use licence as a noun for the permit you obtain to do something like hunt or drive, but use license when you mean it as a verb, to give permission to or allow someone to do something or for something to occur.

|
| login, logon, logoff, and logout            |                                                        | Noun always one word one “g” the act of logging into or out of a computer or website.

NOT the name of the field - that is Username                                                                                                                      |
| log in, log on, and log off log out         |                                                        | Verb to go through the procedure of logging in to or out of a website for example.

|
| maintenance                                 | maintainence                                           | Spell with -ten- in the middle and end with -ance.

|
| Manager                                     | manager                                                | When referring to either the User level or a Manager screen (Poll Manager) it is capitalised.

|
| Media Manager                               | media manager                                          | Capitalise when referring to the Joomla!

function.

|
| Menu                                        | menu                                                   | When referring to a specific menu in Joomla!

always capitalise.

|
| Menu Item                                   | menu item                                              | Two words and capitalise both when referring to the specific element within Joomla!

but not when generally discussing any old menu items                                                                                                                |
| metadata                                    | meta data                                              | One word lower case                                                                                                                                                                                                                                     |
| meta [attribute]                            | meta-description                                       | Always two words and [attribute] is always lowercase                                                                                                                                                                                                    |
| misspell                                    | mispell                                                | Spell with a double s.

|
| Module                                      | module                                                 | Always capitalise when used for a Joomla!

Extension.

|
| Multi-factor Authentication                 | multifactor authentication multi factor authentication | Multi-factor must always be a single hyphenated word and only the complete word should be capitalised.

|
| multilingual                                | multi-lingual multi lingual                            | one word                                                                                                                                                                                                                                                |
| multitasking                                | multi-tasking multi tasking                            | one word                                                                                                                                                                                                                                                |
| MySQL                                       | mysql MYSQL                                            |                                                                                                                                                                                                                                                         |
| News Feed                                   | newsfeed Newsfeed                                      | Always capitalise when referring to the Component within Joomla!, and always two words.

If referring to a news feed and not the component then still two words but not capitalised                                                                      |
| necessary and necessity                     | neccessary                                             | Spelled with one c and a double s.

## Source 15: user-interface-text/words2watch.md > General

| Always capitalise | | semicolon | semi colon semi-colon | One Word | | separate | seperate | Spell with -par- in the middle. |
| shall                                       |                                                        | Do not use. A better word is will.

This will be displayed not this shall be displayed                                                                                                                                                                   |
| software                                    | soft ware soft-ware                                    | One word                                                                                                                                                                                                                                                |
| source code                                 | sourcecode                                             | Two words                                                                                                                                                                                                                                               |
| style sheet                                 | stylesheet style-sheet                                 | Two words no hyphen                                                                                                                                                                                                                                     |
| subdirectory                                | sub-directory sub directory                            | One word                                                                                                                                                                                                                                                |
| success and successful                      | sucess                                                 | Spell with a double c and a double s.

|
| Super User                                  | Super Administrator super administrator                | Always capitalise when referring to the Joomla!

User.

There is no such thing as a Super Administrator                                                                                                                                                   |
| surprise                                    |                                                        | Spell with an r before and after the p.

|
| text area                                   | text-area textarea                                     | When referring to the area that you enter content then it is two words.

When referring to the HTML tag then it is one word                                                                                                                              |
| toolbar                                     | tool bar tool-bar                                      | One word                                                                                                                                                                                                                                                |
| twelfth                                     | twelth                                                 | Spell with an f in the middle.

|
| Twitter                                     | twitter                                                | Twitter is a trademark so should always be with a capital                                                                                                                                                                                               |
| unfortunately                               |                                                        | Spell with -ately at the end.

|
| URL                                         | Url url                                                | Capitalise except when used in code.

|
| User                                        | user                                                   | When referring to a specific Joomla!

User always capitalise first letter                                                                                                                                                                                |
| user group                                  | usergroup User Group                                   | Two words lower case                                                                                                                                                                                                                                    |
| Username                                    | user name                                              | One word.

You login with the Username NOT the login name                                                                                                                                                                                                |
| UTF-8                                       | utf-8 utf8                                             | Always uppercase and hyphenated                                                                                                                                                                                                                         |
| vCard                                       | VCard vcard Vcard                                      | Always spelt vCard even at the beginning of a sentence or in a label.

|
| web                                         | Web                                                    | Lower case                                                                                                                                                                                                                                              |
| Web link Web Link                           | weblink web-link                                       | Two words unhyphenated.

Capitalise the words when discussing the Component variant - Web Link Manager.

|
| Web services                                | webservices                                            | Two words with the first word capitalised.

## Source 16: user.md > Overview

Section: Overview

This page describes the functionality associated with the Joomla `User` class, accessible via the [User API](cms-api://classes/Joomla-CMS-User-User.html). At the bottom of the page there is also the code of a module that you can install to demonstrate some of this functionality.

In general, the `user` represents the identity of someone who can log on to a Joomla instance, whether that be the front-end, back-end (Administrator functionality) or both. Associated with the `user` is

- static information such as username and email address, as well as user preferences regarding language, preferred editor, etc.
- dynamic information such as the last logon date/time
- privileges data, specifying the privileges that each user has, which allow him/her to perform actions on items within the Joomla instance.

The Joomla User APIs allow you to view the user account attributes, modify those attributes, check user privileges, delete user accounts and perform user account management functions such as block an account.

Setting some of the user attributes impacts the user's ability to log on – e.g. blocking the account or changing the password. However, the User API code won't include other actions that you may need to take in conjunction with that – e.g. sending users an email to warn them that they're blocked.

## Source 17: user.md > User Object Properties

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
