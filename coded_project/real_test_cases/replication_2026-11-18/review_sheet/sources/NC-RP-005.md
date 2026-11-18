# Passages for story NC-RP-005

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: Version13000Date20170926101637.php:24 > Version13000Date20170926101637.php:24

### code search hit (pattern: 'brute.?force')
File: core/Migrations/Version13000Date20170926101637.php:24
```
'bruteforce_attempts' => ['id'],
```

## Source 2: admin_manual/configuration_server/bruteforce_configuration.md > Brute force protection > How it works > Example: The login page

Section: Brute force protection > How it works > Example: The login page

The brute force protection is easiest to see in action on the login page. If you try to log in the first time with an invalid username and/or password you will not notice anything. But if you do this a few times you start to notice that the verification of the login is taking longer each time. This is the brute force protection kicking in.

The maximum delay is 25 seconds, unless maximum number of attempts (currently 10) was reached within the last 30 minutes (in which case a `429 Too Many Requests` will be returned until the maximum attempts within the recent time has dropped below the threshold).

After a successful login (from the same source IP address), any prior invalid login attempts will be cleared and you will no longer be hit by the delay.

> [!NOTE]
> Not all actions are necessarily viewed the same. It is possible for some activities to be more (or less) strict than others.

## Source 3: admin_manual/configuration_server/bruteforce_configuration.md > Brute force protection > Introduction

Section: Brute force protection > Introduction

Nextcloud has built-in protection against brute force attempts.

The brute force protection feature is meant to protect Nextcloud servers from attempts to guess passwords and tokens in various ways. Besides the obvious "let's try a big list of commonly used passwords" attack, it also makes it harder to use slightly more sophisticated attacks via the reset password page or trying to find app password tokens. It is used throughout the Nextcloud ecosystem, including by other apps, if they have sensitive entrypoints (and choose to enable support for it).

## Source 4: admin_manual/configuration_server/bruteforce_configuration.md > Brute force protection > Troubleshooting > Excluding IP addresses from brute force protection

Section: Brute force protection > Troubleshooting > Excluding IP addresses from brute force protection

> [!NOTE]
> Most nuisance triggering of brute force protection can be resolved through proper configuration of reverse proxies. In other cases, select IP addresses that need to be whitelisted can be configured within this app (while leaving brute force protection enabled). This can be useful for testing purposes or when there are a lot of people (or devices) connecting from a known, single IP address.

It's possible to exclude IP addresses from the brute force protection.

- Make sure the `bruteforcesettings` app is enabled (it is by default)
- Login as admin and go to **Administration settings -\> Security**

<div class="danger">

<div class="title">

Danger

</div>

Any excluded IP address can perform authentication attempts without any throttling. It's best to exclude as few IP addresses as you can, or even none at all.

</div>

## Source 5: admin_manual/configuration_server/bruteforce_configuration.md > Brute force protection > Usage > Brute force protection and load balancers/reverse proxies

Section: Brute force protection > Usage > Brute force protection and load balancers/reverse proxies

If you are behind a reverse proxy or load balancer it is important you make sure it is setup properly. Especially the **trusted_proxies** and **forwarded_for_headers** <span class="title-ref">config.php</span> variables need to be set correctly. Otherwise it can happen that Nextcloud actually starts throttling all traffic coming from the reverse proxy or load balancer. For more information see `reverse_proxy_configuration`.

## Source 6: admin_manual/configuration_server/bruteforce_configuration.md > Brute force protection > Usage > The brute force settings app

Section: Brute force protection > Usage > The brute force settings app

This app, which shipped and enabled by default, makes it possible (via the Web UI) to view the status of a connection and modify certain parameters of the brute force protection built into Nextcloud Server.

The user interface added by this app is found under *Administration settings -\> Security* under the *Brute-force IP whitelist* heading.

Currently an admin can view the status of the IP address they are connecting from as well as specify IPv4 or IPv6 addresses and ranges to exempt from brute force protection.

Additional enhancements may be made in the future, within this app and/or in combination with Nextcloud Server for additional monitoring or behavior adjustments related to brute force protection.

> [!WARNING]
> Disabling the `bruteforcesettings` app does **not** disable brute force protection - it merely removes your ability to adjust brute force related settings from the Web interface.

<div class="danger">

<div class="title">

Danger

</div>

You would need to adjust the parameter `auth.bruteforce.protection.enabled` in your Nextcloud `config.php` to disable brute force protection, which is **heavily discouraged for production servers**, particularly if your server is reachable via a public IP address. It allows an attacker to iterate over all users and their passwords as well as two-factor verifications afterwards ultimately leading to admin access.

</div>

## Source 7: admin_manual/configuration_server/bruteforce_configuration.md > Brute force protection > Usage > `occ` commands

Section: Brute force protection > Usage > `occ` commands

There are several brute force related `occ` commands under `occ security`.

## Source 8: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > User session > ratelimit.protection.enabled

Section: Configuration Parameters > User session > ratelimit.protection.enabled

'ratelimit.protection.enabled' => true,

Whether the rate limit protection shipped with Nextcloud should be enabled or not.

> [!WARNING]
> Disabling this is discouraged for security reasons.

Defaults to `true`

## Source 9: config_sample_php_parameters.md > Configuration Parameters > Sharing > sharing.enable_mail_link_password_expiration

Section: Configuration Parameters > Sharing > sharing.enable_mail_link_password_expiration

'sharing.enable_mail_link_password_expiration' => false,

Enables expiration for link share passwords sent by email (sharebymail).

The passwords will expire after the configured interval; the users can still request a new one on the public link page.

## Source 10: config_sample_php_parameters.md > Configuration Parameters > Sharing > sharing.mail_link_password_expiration_interval

Section: Configuration Parameters > Sharing > sharing.mail_link_password_expiration_interval

'sharing.mail_link_password_expiration_interval' => 3600,

Expiration interval for passwords, in seconds.

## Source 11: developer_manual/basics/controllers.md > Controllers

Section: Controllers

<div class="sectionauthor">

Bernhard Posselt \<<dev@bernhard-posselt.com>\>

</div>

Controllers are used to connect `routes <routing>` with app logic. Think of it as callbacks that are executed once a request has come in. Controllers are defined inside the **lib/Controller/** directory.

To create a controller, simply extend the Controller class and create a method that should be executed on a request:

``` php
<?php
namespace OCA\MyApp\Controller;

use OCP\AppFramework\Controller;
use OCP\AppFramework\Http\Response;

class AuthorController extends Controller {

    public function index(): Response {

    }
}
```

## Source 12: developer_manual/basics/controllers.md > Controllers > Connecting a controller and a route

Section: Controllers > Connecting a controller and a route

If you use a proper namespace for your app (see `appclassloader`) Nextcloud will resolve your controller and its dependencies automatically.

An example route name would look like this:

    author_api#some_method

This name is processed in the following way:

- Remove the underscore and uppercase the next character:

      authorApi#someMethod

- Split at the \# and uppercase the first letter of the left part:

      AuthorApi
      someMethod

- Append Controller to the first part:

      AuthorApiController
      someMethod

- Now retrieve the service listed under **AuthorApiController** from the container, look up the parameters of the **someMethod** method in the request, cast them if there are PHPDoc type annotations and execute the **someMethod** method on the controller with those parameters.

## Source 13: developer_manual/basics/controllers.md > Controllers > Data-based responses

Section: Controllers > Data-based responses

In contrast to the HTML template responses, the data responses return some user-data in packed form. There are different encodings thinkable like JSON, XML, or other formats. The main point is that the data is requested by the browser using JavaScript on behalf of the shown website. The user only indirectly requested the data by user interaction with the frontend.

## Source 14: developer_manual/basics/controllers.md > Controllers > Getting request parameters

Section: Controllers > Getting request parameters

Parameters can be passed in many ways:

- Extracted from the URL using curly braces like **{key}** inside the URL (see `routing`)
- Appended to the URL as a GET request (e.g. ?something=true)
- application/x-www-form-urlencoded from a form or jQuery
- application/json from a POST, PATCH or PUT request

All those parameters can easily be accessed by adding them to the controller method:

``` php
<?php
namespace OCA\MyApp\Controller;

use OCP\AppFramework\Controller;
use OCP\AppFramework\Http\Response;

class PageController extends Controller {

    // this method will be executed with the id and name parameter taken
    // from the request
    public function doSomething(string $id, string $name): Response {

    }

}
```

It is also possible to set default parameter values by using PHP default method values so common values can be omitted:

``` php
<?php
namespace OCA\MyApp\Controller;

use OCP\AppFramework\Controller;
use OCP\AppFramework\Http\Response;

class PageController extends Controller {

    /**
     * @param int $id
     */
    public function doSomething(int $id, string $name='john', string $job='author'): Response {
        // GET ?id=3&job=killer
        // $id = 3
        // $name = 'john'
        // $job = 'killer'
    }

}
```

## Source 15: developer_manual/basics/controllers.md > Controllers > Getting request parameters > Casting parameters

Section: Controllers > Getting request parameters > Casting parameters

URL, GET and application/x-www-form-urlencoded have the problem that every parameter is a string, meaning that:

    ?doMore=false

would be passed in as the string *'false'* which is not what one would expect. To cast these to the correct types, simply add PHPDoc in the form of:

    @param type $name

``` php
<?php
namespace OCA\MyApp\Controller;

use OCP\AppFramework\Controller;
use OCP\AppFramework\Http\Response;

class PageController extends Controller {

    /**
     * @param int $id
     * @param bool $doMore
     * @param float $value
     */
    public function doSomething(int $id, bool $doMore, float $value): Response {
        // GET /index.php/apps/myapp?id=3&doMore=false&value=3.5
        // => $id = 3
        //    $doMore = false
        //    $value = 3.5
    }

}
```

The following types will be cast:

- **bool** or **boolean**
- **float**
- **int** or **integer**

## Source 16: developer_manual/basics/controllers.md > Controllers > Getting request parameters > JSON parameters

Section: Controllers > Getting request parameters > JSON parameters

It is possible to pass JSON using a POST, PUT or PATCH request. To do that the **Content-Type** header has to be set to **application/json**. The JSON is being parsed as an array and the first level keys will be used to pass in the arguments, e.g.:

    POST /index.php/apps/myapp/authors
    Content-Type: application/json
    {
        "name": "test",
        "number": 3,
        "publisher": true,
        "customFields": {
            "mail": "test@example.com",
            "address": "Somewhere"
        }
    }

``` php
<?php
namespace OCA\MyApp\Controller;

use OCP\AppFramework\Controller;
use OCP\AppFramework\Http\Response;

class PageController extends Controller {

    public function create(string $name, int $number, string $publisher, array $customFields): Response {
        // $name = 'test'
        // $number = 3
        // $publisher = true
        // $customFields = array("mail" => "test@example.com", "address" => "Somewhere")
    }

}
```

## Source 17: developer_manual/basics/controllers.md > Controllers > Security considerations > Brute-force protection

Section: Controllers > Security considerations > Brute-force protection

Nextcloud supports brute-force protection on an action basis. By default controller methods are not protected. Brute-force protection should be used on security sensitive functions (e.g. login attempts) to increase the overall security of your application.

The native brute-force protection will slow down requests if too many violations have been found. This slow down will be applied to all requests against a brute-force protected controller with the same action from the affected IP.

To enable brute force protection the following *Attribute* can be added to the controller:

- `#[BruteForceProtection(action: 'string')]`: "string" is the name of the action. Such as "login" or "reset". Brute-force attempts are on a per-action basis; this means if a violation for the "login" action is triggered, other actions such as "reset" or "foobar" are not affected.

> [!NOTE]
> The attribute is only available in Nextcloud 27 or later. In older versions the `@BruteForceProtection(action=string)` annotation can be used, but that does not allow multiple assignments to a single controller method.

Then the **throttle()** method has to be called on the response in case of a violation. Doing so will increase the throttle counter and make following requests slower, until a slowness of roughly 30 seconds is reached and the controller returns a `429 Too Many Requests` status without further processing the request.

A controller method that would implement brute-force protection with an action of "foobar" would look as following:

``` php
<?php
namespace OCA\MyApp\Controller;

use OCP\IRequest;
use OCP\AppFramework\Controller;
use OCP\AppFramework\Http\Attribute\BruteForceProtection;
use OCP\AppFramework\Http\TemplateResponse;

class PageController extends Controller {

#[BruteForceProtection(action: 'foobar')]
    public function bruteforceProtected(): TemplateResponse {
        $templateResponse = new TemplateResponse(…);
        // In case of a violation increase the throttle counter
        // note that $this->auth->isSuccessful here is just an
        // example.
        if (!$this->auth->isSuccessful()) {
             $templateResponse->throttle();
        }
        return $templateResponse;
    }
}
```

## Source 18: developer_manual/basics/controllers.md > Controllers > Security considerations > Brute-force protection

Section: Controllers > Security considerations > Brute-force protection

of a violation increase the throttle counter // note that $this->auth->isSuccessful here is just an // example. if (!$this->auth->isSuccessful()) { $templateResponse->throttle(); } return $templateResponse; } } ```

A controller can also have multiple factors to brute force against. In this case you can specify multiple attributes and then in the throttle you specify the action which was violated. This is especially useful when a secret, in the sample below token, could be guessed on multiple endpoints e.g. a share token on the API level, preview endpoint, frontend controller, etc. while another secret (password), is specific to this one controller method.

``` php
<?php
namespace OCA\MyApp\Controller;

use OCP\IRequest;
use OCP\AppFramework\Controller;
use OCP\AppFramework\Http\Attribute\BruteForceProtection;
use OCP\AppFramework\Http\TemplateResponse;

class PageController extends Controller {

#[BruteForceProtection(action: 'token')]
    #[BruteForceProtection(action: 'password')]
    public function getPasswordProtectedShare(string $token, string $password): TemplateResponse {
        $templateResponse = new TemplateResponse(…);
        if (!$this->shareManager->getByToken($token)) {
            $templateResponse->throttle(['action' => 'token']);
        }
        // …
        if (!$share->verifyPassword($password)) {
            $templateResponse->throttle(['action' => 'password']);
        }
        return $templateResponse;
    }
}
```

## Source 19: files_sharing-init.js:1 > files_sharing-init.js:1

### code search hit (pattern: 'shared.?link')
File: dist/files_sharing-init.js:1
```
(()=>{var e,t,i,r={7145(e,t,i){"use strict";i.d(t,{A:()=>s});var r=i(87485),n=i(81222);class s{constructor(){var e,t,i;e=this,i=void 0,(t=function(e){var t=function(e){if("object"!=typeof e||!e)return e;var t=e[Symbol.toPrimitive];if(void 0!==t){var i=t.call(e,"string");if("object"!=typeof i)return i;throw new TypeError("@@toPrimitive must return a primitive value.")}return String(e)}(e);return"symbol"==typeof t?t:t+""}(t="_capabilities"))in e?Object.defineProperty(e,t,{value:i,enumerable:!0,configurable:!0,writable:!0}):e[t]=i,this._capabilities=(0,r.F)()}get defaultPermissions(){return this.
```

## Source 20: index.md > Login Flow

Section: Login Flow

This document provides a quick overview of the new login flow that should be used by clients to obtain login credentials. This will assure that each client gets its own set of credentials. This has several advantages:

1.  A client never stores the password of the user
2.  The user can revoke access on a per client basis from the web

## Source 21: login.cy.ts:16 > login.cy.ts:16

### code search hit (pattern: 'brute.?force')
File: cypress/e2e/login/login.cy.ts:16
```
// disable brute force protection
```

## Source 22: login.cy.ts:17 > login.cy.ts:17

### code search hit (pattern: 'brute.?force')
File: cypress/e2e/login/login.cy.ts:17
```
cy.runOccCommand('config:system:set auth.bruteforce.protection.enabled --value false --type bool')
```

## Source 23: lv.js:269 > lv.js:269

### code search hit (pattern: 'brute_force_protection|rate_limit|throttle')
File: core/l10n/lv.js:269
```
"We have detected multiple invalid login attempts from your IP. Therefore your next login is throttled up to 30 seconds." : "Mēs esam noteikuši vairākus nederīgus pieteikšanās mēģinājumus no šīs IP adreses, tādējādi nākamā pieteikšanās ir ierobežota līdz 30 sekundēm.",
```

## Source 24: pt_PT.js:512 > pt_PT.js:512

### code search hit (pattern: 'brute_force_protection|rate_limit|throttle')
File: core/l10n/pt_PT.js:512
```
"We have detected multiple invalid login attempts from your IP. Therefore your next login is throttled up to 30 seconds." : "Nós detetamos múltiplas tentativas falhadas de autenticação com o seu IP. Por isso, a sua próxima autenticação será adiada até 30 segundos. ",
```

## Source 25: sharing.md > File Sharing > Public link shares

Section: File Sharing > Public link shares

You can share files and folders via public links.

A random 15-digit token will be created. The link will look like `https://cloud.example.com/s/yxcFKRWBJqYYzp4`.

A number of options are available for public *folder* shares:

<figure>
<img src="../images/sharing_public_folder.png" />
</figure>

- **Read only** to allow viewing and downloading
- **Allow upload and editing**
- With **File drop**, the sharee can only upload files to a folder without seeing the files that are already in that folder.
- **Hide download** hides the download buttons and the default browser right-click options in order to make downloading for the sharee harder
- **Password protect**
- **Set expiration date** will automatically disable the share
- **Note to recipient**
- **Unshare** to revert the share
- **Add another link** to create multiple public links with different rights

For public *file* shares, you may allow editing the file with one of Nextcloud's collaborative editing solutions:

<figure>
<img src="../images/sharing_public_file.png" />
</figure>

> [!NOTE]
> Password protection as well as file expiration are also propagated using Federated File Sharing since Nextcloud 22.

## Source 26: vi.js:339 > vi.js:339

### code search hit (pattern: 'brute_force_protection|rate_limit|throttle')
File: core/l10n/vi.js:339
```
"We have detected multiple invalid login attempts from your IP. Therefore your next login is throttled up to 30 seconds." : "Chúng tôi đã phát hiện nhiều lần đăng nhập không hợp lệ từ IP của bạn. Do đó, lần đăng nhập tiếp theo của bạn được điều chỉnh lên đến 30 giây.",
```

## Source 27: view_file-drop.cy.ts:148 > view_file-drop.cy.ts:148

### code search hit (pattern: 'is_shared_link|public_link|shared_link')
File: cypress/e2e/files_sharing/public-share/view_file-drop.cy.ts:148
```
before(() => cy.runOccCommand('config:app:set --value \'TEST: Some disclaimer text\' --type string core shareapi_public_link_disclaimertext'))
```
