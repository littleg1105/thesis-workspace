# Passages for story JM-RP-005

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: A-Z.md > Two Factor Authentication

Section: Two Factor Authentication

This should not be used. See Multi-factor Authentication.

## Source 2: Credentials.php:82 > Credentials.php:82

### code search hit (pattern: '(verify|validate|check).*(2fa|otp|totp|authenticator)')
File: plugins/multifactorauth/webauthn/src/Helper/Credentials.php:82
```
* Authenticator registration step 2: verify the credentials attestation by the authenticator
```

## Source 3: Date.php:29 > Date.php:29

### code search hit (pattern: '(30|60|90).*(day|days|period|duration)')
File: libraries/src/Date/Date.php:29
```
* @property-read  string   $dayofweek     N - ISO-8601 numeric representation of the day of the week.
```

## Source 4: Date.php:39 > Date.php:39

### code search hit (pattern: '(30|60|90).*(day|days|period|duration)')
File: libraries/src/Date/Date.php:39
```
* @property-read  string   $week          W - ISO-8601 week number of year, weeks starting on Monday.
```

## Source 5: Yubikey.php:347 > Yubikey.php:347

### code search hit (pattern: '(verify|validate|check).*(2fa|otp|totp|authenticator)')
File: plugins/multifactorauth/yubikey/src/Extension/Yubikey.php:347
```
private function validateYubikeyOtp(string $otp): bool
```

## Source 6: building-extensions/custom-script/logging-on.md > Check if user is logged on

Section: Check if user is logged on

How Joomla knows if a user is logged on is through the use of cookies, as shown in the diagram.

```mermaid
sequenceDiagram
    Client->>+Server: Request
    Server-->>Session Store: Create new session
    Server->>+Client: Response + Cookie
    Note over Client,Server: Cookie includes session information
    Client->>+Server: Request + Cookie
    Server-->>Session Store: Request session data
    Session Store-->>Server: Session data
```

When Joomla responds to an HTTP request it sends down cookies to the browser, and these include a session cookie which is like a pointer to session data stored on the server. If a user logs onto the Joomla site, then that session data includes the username with which they logged on.

When the user next views a page on the site, or submits a form on the site, then the browser sends to the Joomla server all the cookies which the Joomla site previously sent down. Joomla finds the session cookie, and via it the session data, and checks in it to see if there is a logged-on user, and if so, what the associated username is.

When users are accessing the Joomla site they're actually accessing the script index.php in the top level Joomla directory. However, the browser sends these cookies for all scripts on the same domain. So that if a user navigates to `<your domain>/cli/myscript.php` then the browser will send in the HTTP request all the cookies stored for that domain.

So within your script you can get Joomla to find the session cookie, and via it the session data, and can find out the username of the logged-on user. To do this you generally use:

```php
$user = \Joomla\CMS\Factory::getApplication()->getSession()->get('user');
```

but in this case there is already a variable `$app` pointing to the Application instance, so you can use:

```php
$user = $app->getSession()->get('user');
```

You'll get back a `Joomla\CMS\User\User` object with 
- the id set to 0 if the user isn't logged on, or 
- an id > 0 for a logged on user.

The other properties of this User object you can find at [User API](cms-api://classes/Joomla-CMS-User-User.html).

If your script uses other Joomla library or extension code then that code may try to access the User object via

## Source 7: building-extensions/custom-script/logging-on.md > Check if user is logged on

Section: Check if user is logged on

The other properties of this User object you can find at [User API](cms-api://classes/Joomla-CMS-User-User.html). If your script uses other Joomla library or extension code then that code may try to access the User object via

```
$app->getIdentity();
```

So to enable this to work you need to call

```
$app->loadIdentity($user);
```

so that a pointer to the User instance is stored in the Application instance.

## Source 8: building-extensions/custom-script/logging-on.md > General

To Logon or not to Logon
========================

:::danger[Developer Notice]

Creating a script which directly includes loads and boots the CMS framework is not recommended and only needed in
rare cases. Depending on the usecase you should create a [console plugin](../plugins/plugin-examples/basic-console-plugin-helloworld.md)
and extend the Joomla! console application. If you need to create a simple entry point for webrequests write an
[ajax plugin](../plugins/plugin-examples/ajax-plugin.md).

:::

## Source 9: building-extensions/custom-script/logging-on.md > Summary

Section: Summary

In deciding which logon option to choose here are some factors you may want to consider:
 
- is it ok for absolutely anyone to run this script?
- is access to the script adequately restricted by some other means?
- does the Joomla functionality run within the script need to have a logged-on user in order to work correctly?
- if I do hard-code credentials are there fullproof mechanisms in place to ensure that users who run the script don't get logged on accidentally using those credentials?

## Source 10: building-extensions/custom-script/logging-on.md > The "remember me" cookie

Section: The "remember me" cookie

The session cookie is valid only for a configurable period of time (set in Global Configuration / System tab, Session lifetime), and if the session cookie has expired then it won't result in the session data yielding any logged-on user. The session lifetime is usually fairly short to reduce the risk of someone else using the same device later and gaining logged-on access to the Joomla site.

If the user is the sole user of the device, then when they logon they can click the Remember Me checkbox. This results in Joomla issuing a "remember me" cookie, which is a lot longer-lasting than the session cookie. If the user subsequently accesses the Joomla site, then even if the session cookie has expired, the "remember me" cookie will result in the user being treated as logged onto the site.

In Joomla the "remember me" cookie is implemented using a system plugin (in plugins/system/remember) which listens for the onAfterInitialisation event. If the user is a "guest" and not logged on, then the plugin looks for the presence of the "remember me" cookie, and if it finds it then the associated user is found and treated as logged-on (actually performed by the authentication cookie plugin).

However, the actual name of the "remember me" cookie incorporates the directory name of the php script where it was issued, which is by default the top level directory containing the site index.php file. So to use the "remember me" cookie you must put your script in the same top-level directory as the site index.php file.

To use the "remember me" cookie all you have to do is trigger the `onAfterInitialise` event. Then you can check if the session now has the user details. Here's the full code

```php
// Instantiate the application.
$app = $container->get(\Joomla\CMS\Application\SiteApplication::class);
// Set the application as global app
\Joomla\CMS\Factory::$application = $app;
$user = $app->getSession()->get('user'); 
if ($user->id > 0){
    echo "<h3>logged on as {$user->name}</h3>";
} else {
    echo "<h3>not logged on</h3>";
}

// Trigger the onAfterInitialise event after ensuring that system plugins are loaded
\Joomla\CMS\Plugin\PluginHelper::importPlugin('system');
$app->triggerEvent('onAfterInitialise');

## Source 11: building-extensions/custom-script/logging-on.md > The "remember me" cookie

Section: The "remember me" cookie

logged on</h3>"; } // Trigger the onAfterInitialise event after ensuring that system plugins are loaded
\Joomla\CMS\Plugin\PluginHelper::importPlugin('system');
$app->triggerEvent('onAfterInitialise');

if ($user->id == 0) {
    // check if the remember me plugin has now logged the user in 
    $user = $app->getSession()->get('user'); 
    if ($user->id > 0) {
       echo "<h3>logged on as {$user->name} via remember me cookie</h3>";
    } else {
        echo "<h3>still not logged on</h3>";
    }
}
```

Just to repeat, you have to have your custom PHP script in the same top-level folder as the site index.php file, and of course you have to have the "Remember Me" and "Authentication - Cookie" plugins enabled.

(Incidentally, if you're testing this with a very short session lifetime and wondering why the session cookie isn't expiring, it's maybe because Joomla incorporates "keep alive" functionality, which involves javascript code sending HTTP "keep alive" HTTP requests to the server, which keeps the session cookie being updated and not expiring.)

## Source 12: building-extensions/custom-script/logging-on.md > To logon or not to logon

Section: To logon or not to logon

As you can see from the script in the previous section, it's not necessary to logon to Joomla to perform a query on the database and output the result. But should you logon to Joomla or not? You've got 3 options:
 
- Don't logon
- Logon using credentials that you hard-code into the script
- Check if the user is already logged on.

Let's consider these options in reverse order.

## Source 13: general-concepts/forms-fields/standard-fields/modalselect.md > Creating and Editing items

Section: Creating and Editing items

datastore, then it immediately passes the data in a postMessage to the main window. The message listener in the main window receives the message and sets the passed id and title in the modal select field. It then closes the Joomla Dialog.

If you get stuck you can follow the example of com_content:
- administrator/components/com_content/src/Controller/ArticleController.php - com_content uses
the save() method of the MVC library FormController class,
so the relevant code is in the postSaveHook() method,
which gets called at the end of FormController::save().
- administrator/components/com_content/tmpl/article/modalreturn.php - this also displays the title
of the selected article which appears momentarily before the Joomla Dialog is closed.

## Source 14: general-concepts/icons.md > General

Icons
=====

Joomla uses free [FontAwesome](https://fontawesome.com/search) icons,
which are implemented as [CSS pseudo-elements](https://docs.fontawesome.com/v5/web/advanced/css-pseudo-elements)

The list of icons which are available can be found in media/templates/administrator/atum/css/vendor/fontawesome-free.css

The subset of FontAwesome icons which are used internally within Joomla are designated as "icon-something",
for example, "icon-file" is used to display a file icon.

To display such an icon you can use:

```php
?>
<span class="icon-cancel" aria-hidden="true"></span> <?php echo Text::_('JCANCEL') ?> 
```
The attribute aria-hidden="true" hides the icon from screen readers and improves accessibility. 

You can also display FontAwesome icons which aren't used in Joomla, but you have to include an additional CSS class.
According to [fa style names](https://docs.fontawesome.com/web/setup/upgrade/whats-changed#full-style-names) the CSS classes should be "fa-solid" or "fa-brands":

```php
?>
<span class="fa-solid fa-bomb" aria-hidden="true"></span> <?php echo Text::_('JSAVE') ?> 
<span class="fa-brands fa-facebook" aria-hidden="true"></span> <?php echo 'facebook' ?> 
```

## Source 15: general-concepts/web-asset-manager.md > Explaining asset stages

Section: Explaining asset stages

Each asset has 2 stages: **registered** and **used**.

## Source 16: general-concepts/web-asset-manager.md > General

Web Asset Manager
=======================

## Source 17: script.php:2021 > script.php:2021

### code search hit (pattern: '(30|60|90).*(day|days|period|duration)')
File: administrator/components/com_admin/script.php:2021
```
'/media/vendor/codemirror/theme/3024-day.css',
```

## Source 18: user-interface-text/punctuation.md > Ampersand

Section: Ampersand

Unless in a title or referring to a title use 'and' rather than an '&', unless it's part of a trademark. Where it is used then it should be `&amp;` and not `&`

## Source 19: user-interface-text/punctuation.md > Apostrophes

Section: Apostrophes

Used to indicate a missing letter or letters (can't, we'd) or a possessive (David's book).

## Source 20: user-interface-text/punctuation.md > Brackets

Section: Brackets

Use (round brackets), not [square brackets]. The only acceptable use for square brackets is to indicate that it is a placeholder eg [name] is replaced with the real name.

## Source 21: user-interface-text/punctuation.md > Bullet points (ul) and numbered steps (ol)

Section: Bullet points (ul) and numbered steps (ol)

You can use bullet points to make text easier to read. Make sure that:

* you always use an introductory line
* the bullets make sense running on from the lead-in line
* you use lower case at the start of the bullet
* you don't use more than one sentence per bullet point – use commas, dashes or semicolons to expand on an item
* you don't put 'or', 'and' after the bullets
* if you add links they appear within the text and not as the whole bullet
* there is no full stop after the last bullet point

Use numbered steps instead of bullet points to guide a user through a process. You don't need an introductory line and you can use links and downloads (with appropriate markup) in steps. Each step ends in a full stop because each step should be a complete sentence.

## Source 22: user-interface-text/punctuation.md > Ellipsis

Section: Ellipsis

An ellipsis a special character that resembles a set of three periods ( ... ) indicating an omission. In html this is represented by &hellip. There should be a single space on either side. Unless it is at the end of a string where there is no space or period after.
Example
* Read more ...
* Create some text ... add some pictures.

## Source 23: user-interface-text/punctuation.md > General

Punctuation
===========

## Source 24: user-interface-text/punctuation.md > Hyphenation

Section: Hyphenation

Hyphenate:
* 're-' words only if they start with 'e', eg re-evaluate
* co-ordinate
* co-operate

Don't hyphenate:
* email
* reuse
* reinvent
* reorder
* reopen

If in doubt, don't use a hyphen.

## Source 25: user-interface-text/punctuation.md > Italics

Section: Italics

Don't use italics. Use 'single quotation marks' if referring to a document, scheme or initiative.

## Source 26: user-interface-text/punctuation.md > Lists

Section: Lists

See bullets and steps

## Source 27: user-interface-text/punctuation.md > Period

Section: Period

All sentences end with a period. All tooltips end with a period. Bullet points (ul) do not end with a period. Each Numbered step (ol) ends with a period.

## Source 28: user-interface-text/punctuation.md > Punctuation

Section: Punctuation

For quotes, single quotes and speech marks use the character code not the keyboard. Order of precedence is HTML Name, HTML Decimal Code, Unicode Hexadecimal.

## Source 29: user-interface-text/punctuation.md > Punctuation > Oxford (or serial) comma.

Section: Punctuation > Oxford (or serial) comma.

We don't use the Oxford comma so the final item in a list before the 'and' does not have a comma.

## Source 30: user-interface-text/punctuation.md > Punctuation > Quotes and speech marks.

Section: Punctuation > Quotes and speech marks.

Use `&quot; &#34;  &#x22;` at the beginning and end.

## Source 31: user-interface-text/punctuation.md > Punctuation > Single quotes

Section: Punctuation > Single quotes

Use either `&#39; &#x27;` at the beginning and end.

Use single quotes:
* in headlines
* for unusual terms
* when referring to words or publications, for example: Download the manual 'Understanding ACL' (PDF, 360KB)'

## Source 32: user-interface-text/punctuation.md > Slashes

Section: Slashes

A slash (/) should not have spaces around it eg show/hide not show / hide.

## Source 33: user-interface-text/punctuation.md > Spaces

Section: Spaces

Use only one space after a full stop, not 2.

## Source 34: user-interface-text/punctuation.md > eg, etc and ie

Section: eg, etc and ie

* Don't use full stops after or between these notations.
* User testing has shown that some people are not familiar with abbreviations such as eg, so consider your audience before abbreviating.

## Source 35: user-interface-text/punctuation.md > etc

Section: etc

* See eg, etc and ie

## Source 36: user-interface-text/punctuation.md > full stop

Section: full stop

* See period

## Source 37: user-interface-text/punctuation.md > ie

Section: ie

* See eg, etc and ie
