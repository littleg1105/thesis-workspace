# Passages for story JM-RP-004

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: Blog.php:965 > Blog.php:965

### code search hit (pattern: '(login|auth|session|user).*(component|scope|permission|token)')
File: plugins/sampledata/blog/src/Extension/Blog.php:965
```
'component_id' => ExtensionHelper::getExtensionRecord('com_users', 'component')->extension_id,
```

## Source 2: Blog.php:982 > Blog.php:982

### code search hit (pattern: '(login|auth|session|user).*(component|scope|permission|token)')
File: plugins/sampledata/blog/src/Extension/Blog.php:982
```
'component_id' => ExtensionHelper::getExtensionRecord('com_users', 'component')->extension_id,
```

## Source 3: PhpVersionCheck.php:77 > PhpVersionCheck.php:77

### code search hit (pattern: '(superuser|is_superuser|admin|role).*(token|component|permission)')
File: plugins/quickicon/phpversioncheck/src/Extension/PhpVersionCheck.php:77
```
* Check the PHP version after the admin component has been dispatched.
```

## Source 4: Styles.cy.js:40 > Styles.cy.js:40

### code search hit (pattern: '(superuser|is_superuser|admin|role).*(token|component|permission)')
File: tests/System/integration/administrator/components/com_templates/Styles.cy.js:40
```
cy.intercept('**/administrator/index.php?option=com_config&view=component&component=com_templates*').as('options');
```

## Source 5: Templates.cy.js:40 > Templates.cy.js:40

### code search hit (pattern: '(superuser|is_superuser|admin|role).*(token|component|permission)')
File: tests/System/integration/administrator/components/com_templates/Templates.cy.js:40
```
cy.intercept('**/administrator/index.php?option=com_config&view=component&component=com_templates*').as('options');
```

## Source 6: general-concepts/forms/mvc-etc.md > General

MVC and other considerations
============================

## Source 7: general-concepts/forms/mvc-etc.md > Introduction

Section: Introduction

The way that the code of the previous section was written isn't the best approach if you are developing a genuine Joomla component. Instead you should follow the way that the Joomla core code is designed, in particular splitting your component into MVC - model, view, controller pattern. The revised component code `com_sample_form2` at the end of this section follows this approach. 

This section describes MVC and other design patterns, and following these patterns generally make the component code easier to follow, especially in large components.

## Source 8: general-concepts/forms/mvc-etc.md > Introduction > Joomla MVC Classes

Section: Introduction > Joomla MVC Classes

Joomla provides feature-rich Controller, View and Model classes from which your component Controllers, Views and Models can inherit. The Model code in `com_sample_form2` inherits from FormModel which shields somewhat the Joomla Form API explained in the previous section. In this case our model calls the FormModel `loadForm()` method, and this method then executes a callback to our `loadFormData()` to provide the data to `bind()` to the form. So in the code there isn't a separate call to `bind()`.

## Source 9: general-concepts/forms/mvc-etc.md > Introduction > Joomla MVC Split

Section: Introduction > Joomla MVC Split

In general terms Joomla splits components into separate types of functionality:

- the Controller contains the logic to decide how to respond to the HTTP request - in particular, deciding which View and Model to use
- the View defines what data items should be shown on the web page to be presented, and makes calls to the Model to obtain those data items
- the Model provides access to the data
- the tmpl file is an extension of the View (it runs within the context of the View class instance and so has direct access to the `$this` variable of the View object). It outputs the HTML for the component, and it includes in the output the data which has been collated by the View. It's separate from the View code so that the HTML output can easily be overridden using a template override.

## Source 10: general-concepts/forms/mvc-etc.md > Introduction > Post/Request/Get Pattern

Section: Introduction > Post/Request/Get Pattern

In Joomla all of the HTML output (such as the display of a form) is performed in response to an HTTP GET, following the [Post/Redirect/Get Pattern](https://en.wikipedia.org/wiki/Post/Redirect/Get) pattern. The sample code of the previous section doesn't follow this pattern, but instead outputs the validation errors and re-displays the form in the response to the HTTP POST request.

To follow the Joomla pattern, in the code which handles the POST we should include a HTTP GET redirect to the form URL. As that GET will then be a new HTTP request/response we must store in the user session the data to be shown when the form is redisplayed, which includes the following 2 items:

- the validation error messages are stored and output using the `enqueueMessage()` method (which stores data in the user session automatically for us)
```php
$app = Factory::getApplication();
$app->enqueueMessage('some message text');
```

- the user-entered data is stored using `setUserState()` and retrieved using `getUserState()`, and keyed by a context which should be unique to this form. For example:
```php
$app->setUserState('com_sample_form2.sample', $data);
```

The code which provides the data for the form `bind()` operation must first check using `getUserState()` to see if there is any data in the session, as it will be the data which the user previously entered, and should be redisplayed. 

Also, if the user enters data which successfully passes validation then `setUserState()` should then be called passing `null` in order to clear this prefill data in the session; otherwise it will appear whenever the user next displays the form.

Of course, although Joomla works using this pattern, you don't always have to follow it. For example, if you have a large amount of confirmation data which you want to output after a form has been successfully submitted then you can instead output this just as a response to the HTTP POST.

## Source 11: general-concepts/forms/mvc-etc.md > Introduction > Security Token

Section: Introduction > Security Token

Joomla uses a security token on forms to prevent [CSRF attacks](https://en.wikipedia.org/wiki/Cross-site_request_forgery). The token is output in the layout file
```php
<?php echo HTMLHelper::_('form.token'); ?>
```
and checked within the controller handling the POST:
```php
$this->checkToken();
```
If the token is found to be invalid then `checkToken()` outputs a warning and redirects the user back to the previous page.

## Source 12: general-concepts/forms/mvc-etc.md > Introduction > Separate Controllers

Section: Introduction > Separate Controllers

Joomla routes HTTP requests to separate Controllers based on the value of the *task* URL parameter sent in the request. This parameter is often set by Joomla core javascript based on the submit button, e.g. in the example below:
```php
onclick="Joomla.submitbutton('myform.submit')"
```
When the `submit` button is clicked then the onclick listener calls the javascript function `Joomla.submitbutton` passing in the parameter 'myform.submit', and this results in the *task* parameter being set to "myform.submit". 

In general the *task* parameter is of the form `<controller type>.<method>` and so in this case the HTTP POST containing the form data will be handled by the MyformController and its `submit` method.

## Source 13: general-concepts/forms/mvc-etc.md > Introduction > Validation

Section: Introduction > Validation

This is covered in the following sections.

## Source 14: general-concepts/forms/mvc-etc.md > Sample Code > admin/services/provider.php

Section: Sample Code > admin/services/provider.php

This is just a standard source file associated with Joomla [Dependency Injection](../dependency-injection/index.md).

## Source 15: general-concepts/forms/mvc-etc.md > Sample Code > site/src/Controller/MyformController.php

Section: Sample Code > site/src/Controller/MyformController.php

When the HTTP POST is received Joomla will route it to this Controller, and call the `submit` method.
```php
$this->checkToken();
```
This will check the security token and cause the form submission to be rejected if it's not valid.

```php
$model = $this->getModel('sample');
$form = $model->getForm(null, false);
```
As in the DisplayController we get the Model. However there's not going to be a View here, so the Controller has to call `getForm` instead. We pass `false` as the second parameter, because we're not expecting it to call back to the Model to prefill the data.

```php
// name of array 'jform' must match 'control' => 'jform' line in the model code
$data  = $this->input->post->get('jform', array(), 'array');
```
This retrieves the parameters sent in the HTTP POST request.

```php
// This is validate() from the FormModel class, not the Form class
// FormModel::validate() calls both Form::filter() and Form::validate() methods
$validData = $model->validate($form, $data);
```
This handles the Form filter and validation steps.

```php
if ($validData === false)
{
    $errors = $model->getErrors();

foreach ($errors as $error)
    {
        if ($error instanceof \Exception)
        {
            $app->enqueueMessage($error->getMessage(), 'warning');
        }
        else
        {
            $app->enqueueMessage($error, 'warning');
        }
    }

// Save the form data in the session, using a unique identifier
    $app->setUserState('com_sample_form2.sample', $data);
}
else
{
    $app->enqueueMessage("Data successfully validated", 'notice');
    // Clear the form data in the session
    $app->setUserState('com_sample_form2.sample', null);
}
```
If the data is invalid then it outputs the associated error messages and uses `setUserState` to store in the `Session` what the user has entered in the form.

If the data is valid then it outputs a success message, and clears the data in the `Session` so that the next time the form is shown it just has the normal prefill data.

## Source 16: general-concepts/forms/mvc-etc.md > Sample Code > site/tmpl/sample/default.php

Section: Sample Code > site/tmpl/sample/default.php

```php
<form action="<?php echo Route::_('index.php?option=com_sample_form2'); ?>"
    method="post" name="adminForm" id="adminForm" enctype="multipart/form-data">

	<?php echo $this->form->renderField('message');  ?>

	<?php echo $this->form->renderField('email');  ?>

	<?php echo $this->form->renderField('telephone');  ?>

	<button type="button" class="btn btn-primary" onclick="Joomla.submitbutton('myform.submit')">Submit</button>

	<input type="hidden" name="task" />
	<?php echo HtmlHelper::_('form.token'); ?>
</form>
```
There are a few points to note here:
- the `action` attribute on the `<form>` indicates that the POST should be back to our `com_sample_form2` component
- each of the fields is rendered as before using `renderField`
- the `submit` button has an onclick listener which will result in the `task` URL parameter being set to 'myform.submit'. Hence Joomla will route this to a `MyformController`, and method `submit()` within it.
- we still need to explicitly include a hidden field with type `task`
- the security token is included with `HtmlHelper::_('form.token')`. This will be sent as one of the POST parameters, and we need to check it when we handle the form submission.

## Source 17: general-concepts/webservices.md > Communicate with the Joomla 4.x Web Services API > Using the PHP cURL Functions

Section: Communicate with the Joomla 4.x Web Services API > Using the PHP cURL Functions

=> $headers, ] ); $response = curl_exec($curl);
curl_close($curl);
echo $response;
``` #### PATCH - Modify a specific Article ```php
$articleId = 1; // The Article ID of a specific Article

$data = [
'id'          => $articleId,
'title'       => 'How to add an article via the Joomla 4 API?',
'introtext'   => 'When using PATCH, articletext MUST be split into two parts or use at least just introtext in order to work properly',
'fulltext'    => 'MORE CONTENT if you wish',
];

$dataString = json_encode($data);

// HTTP request headers
$headers = [
'Accept: application/vnd.api+json',
'Content-Type: application/json',
'Content-Length: ' . mb_strlen($dataString),
sprintf('X-Joomla-Token: %s', trim($token)),
];

curl_setopt_array($curl, [
		CURLOPT_URL            => sprintf('%s/content/articles/%d',$url,$articleId),
		CURLOPT_RETURNTRANSFER => true,
		CURLOPT_ENCODING       => 'utf-8',
		CURLOPT_MAXREDIRS      => 10,
		CURLOPT_TIMEOUT        => 30,
		CURLOPT_FOLLOWLOCATION => true,
		CURLOPT_HTTP_VERSION   => CURL_HTTP_VERSION_2TLS,
		CURLOPT_CUSTOMREQUEST  => 'PATCH',
		CURLOPT_POSTFIELDS     => $dataString,
		CURLOPT_HTTPHEADER     => $headers,
	]
);

$response = curl_exec($curl);
curl_close($curl);
echo $response;
```

#### DELETE - Remove a specific Article

```php
$articleId = 1; // The Article ID of a specific Article

// HTTP request headers
$headers = [
'Accept: application/vnd.api+json',
'Content-Type: application/json',
sprintf('X-Joomla-Token: %s', trim($token)),
];

## Source 18: index.md > General

Web Services API
================

This is the content for tutorials how to work with the webservices API of Joomla.
:::caution TODO

This page is unfinished, please use the **Edit this Page** link at the bottom of this page to help make it more useful.

:::

## Source 19: index.md > To know before start

Section: To know before start

One of the current authentication the Joomla API use is a token based one. (It also has one for credentials, username and password, but you should always avoid using this one).

As a result, **the core was though and was develop for administration functionality and the idea for the application to interact with itself**. So the Authentication has been designed around that.

Although, if your content is designed to just outright be public (e.g. blog posts in your app) you can just use the public flag in your webservice plugin (more on this below).

## Source 20: security/csrf-protection.md > General

CSRF Protection
======================
Cross-Site request forgery is an attack type where an HTML form on an external, attacker-controlled site is used to perform an attack against a target site.

Imagine the following scenario: 
* you are running a Joomla site as an administrator and are currently logged in
* in the same browser you want to buy a super cheap new TV from an online shop that a stranger has just sent you via email
* you click on the "add to cart"-button of that online shop - however, instead of adding the item to a cart, you end up in the Joomla administration of your site, seeing a "the user has been added"-confirmation message

So, what has just happened? Well, you have been hacked!
The "add to cart"-form in the shop has been manipulated by the attacker:

```html
<form action="https://myjoomlasite.com/administrator/index.php" method="post">
    <input type="hidden" name="task" value="user.add" />
    <input type="hidden" name="option" value="com_users" />
    <input type="hidden" name="jform[username]" value="attackeruser" />
    <input type="hidden" name="jform[password]" value="attackerpwd123" />
    <input type="submit" value="Add to cart" />
</form>
```

The form's ```action``` attribute points to the victim's site - and therefore the request data of that form is forged across the two sites: a CSRF is happening. In this scenario, the CSRF is used to create a new user for the attacker - and as that request is executed with the permissions of the currently logged in user, the request succeeds.

Luckily, this scenario is theoretical as Joomla prevents CSRF attacks with a simple security measure.

## Source 21: security/csrf-protection.md > Prevention

Section: Prevention

In order to prevent CSRF attacks, a randomly generated string is appended to each and every request that is supposed to perform changes to the site:

```php
<form action="index.php" method="post">
    [...]
    <?php echo HTMLHelper::_('form.token'); ?>
</form>
```

The ```form.token``` method generates a hidden input element with a random name and "1" as value. The random name is stored in the user session and thereby Joomla can check if it's included in the request after the form has been submitted.
In order to trigger the check, use the ```$this->checkToken();``` method in controller classes or the ```Session::checkToken()``` method outside of controllers.

As the random name is stored in the user session and therefore session-specific, it's impossible for an external attacker to include it in the manipulated form. The CSRF attack will fail.

__Important:__ CSRF tokens are unrelated from permission checks! A passed CSRF check does __not__ prove that a user is logged in, or has specific permissions to execute a given task.
