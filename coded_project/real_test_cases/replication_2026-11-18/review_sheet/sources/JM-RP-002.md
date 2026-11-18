# Passages for story JM-RP-002

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: CodeMirrorProvider.php:4 > CodeMirrorProvider.php:4

### code search hit (pattern: 'System')
File: plugins/editors/codemirror/src/Provider/CodeMirrorProvider.php:4
```
* Joomla! Content Management System
```

## Source 2: EditorNoneProvider.php:4 > EditorNoneProvider.php:4

### code search hit (pattern: 'System')
File: plugins/editors/none/src/Provider/EditorNoneProvider.php:4
```
* Joomla! Content Management System
```

## Source 3: TinyMCEProvider.php:4 > TinyMCEProvider.php:4

### code search hit (pattern: 'System')
File: plugins/editors/tinymce/src/Provider/TinyMCEProvider.php:4
```
* Joomla! Content Management System
```

## Source 4: acl-access.md > Coding Approach

Section: Coding Approach

It's important to understand that Joomla doesn't magically apply the Access rules to ensure website visitors see only what they should be allowed to see. It's up to you when you're coding your extension to follow the example of the core Joomla components and apply the Access framework to your extension. Joomla does provide library functions which enable you (and the developers of the core Joomla components and modules) to apply the Access rules easily.

When checking Access in your code, the easiest approach is to use the `User::getAuthorisedViewLevels` function:
```php
$user = Factory::getApplication()->getIdentity();
$levels = $user->getAuthorisedViewLevels();
```
The `getAuthorisedViewLevels` function returns an array of integers, which are the values of the Access Levels which this User should be allowed to view. In the diagram above, where the Access Levels are represented by colours, this array would be the set of colours which the user was allowed to view.

(By the way, sometimes in the Joomla code you'll see `$groups = $user->getAuthorisedViewLevels();`, giving the impression that the function returns an array of User Groups, but this isn't the case and the code is misleading.)

So to check if a User may view a particular item, get the value of the item's Access field and check if that value is in the array returned by `getAuthorisedViewLevels`, eg 
```php
$levels = $user->getAuthorisedViewLevels();
$canView = in_array($item->access, $levels);
```

However, note that Super Users should be able to see all items, regardless of the Access Level, so generally there's another check:
```php
 if ($user->authorise('core.admin')) {
   // this is a Super user – allow the user to view the item
```

If the user doesn't have access to view an item, then you should consider how best to report the error. 
- If the user is logged in you may wish to return an HTTP status 403 (Forbidden). 
- If the user isn't logged in then you may wish to return a status 403, or you may wish to redirect the user to the login screen with a message to login in order to be able to view the item.

## Source 5: general-concepts/acl/acl-access.md > Coding Approach

Section: Coding Approach

403 (Forbidden). - If the user isn't logged in then you may wish to return a status 403, or you may wish to redirect the user to the login screen with a message to login in order to be able to view the item.

You can find if a user is logged in or not by checking the `guest` property of the User object. For example, to return a 403 with a "not authorised" message if the user isn't logged in:
```php
if ($user->guest) {
    throw new \Exception(Text::_('JERROR_ALERTNOAUTHOR'), 403);
}
```

## Source 6: general-concepts/acl/acl-access.md > Coding Approach

Section: Coding Approach

It's important to understand that Joomla doesn't magically apply the Access rules to ensure website visitors see only what they should be allowed to see. It's up to you when you're coding your extension to follow the example of the core Joomla components and apply the Access framework to your extension. Joomla does provide library functions which enable you (and the developers of the core Joomla components and modules) to apply the Access rules easily.

When checking Access in your code, the easiest approach is to use the `User::getAuthorisedViewLevels` function:
```php
$user = Factory::getApplication()->getIdentity();
$levels = $user->getAuthorisedViewLevels();
```
The `getAuthorisedViewLevels` function returns an array of integers, which are the values of the Access Levels which this User should be allowed to view. In the diagram above, where the Access Levels are represented by colours, this array would be the set of colours which the user was allowed to view.

(By the way, sometimes in the Joomla code you'll see `$groups = $user->getAuthorisedViewLevels();`, giving the impression that the function returns an array of User Groups, but this isn't the case and the code is misleading.)

So to check if a User may view a particular item, get the value of the item's Access field and check if that value is in the array returned by `getAuthorisedViewLevels`, eg 
```php
$levels = $user->getAuthorisedViewLevels();
$canView = in_array($item->access, $levels);
```

However, note that Super Users should be able to see all items, regardless of the Access Level, so generally there's another check:
```php
 if ($user->authorise('core.admin')) {
   // this is a Super user – allow the user to view the item
```

If the user doesn't have access to view an item, then you should consider how best to report the error. 
- If the user is logged in you may wish to return an HTTP status 403 (Forbidden). 
- If the user isn't logged in then you may wish to return a status 403, or you may wish to redirect the user to the login screen with a message to login in order to be able to view the item.

## Source 7: general-concepts/acl/acl-access.md > General

How Joomla Access Works
=======================

Joomla items such as Articles, Contacts and Menuitems have an Access field which is used in determining whether a user may or may not view that item. 

The value of the Access field is called the "Viewing Access Level", and it is basically an integer value which has an associated name; these level names can be seen on the admin back-end by selecting Users / Access Levels.

On that same form you can see the User Groups With Viewing Access to that Level. The administrator specifies the User Groups which are able to see an item with that Access Level.

When an administrator edits a User record, he/she can set in the Assigned User Groups tab the User Groups to which that User belongs. User Groups have a hierarchical (tree) structure, so that if a user belongs to a User Group which is a child of another, then that user is also a member of the parent User Group. 

For example, using the default Joomla User Groups, the Administrator User Group is a child of the Manager User Group, so a User who is assigned the Administrator User Group will also automatically belong to the Manager User Group. 

![Joomla Access levels](_assets/access-levels.jpg "Joomla Access levels")

Referring to the diagram, let's assume that the User belongs to User Groups (columns) A, C and D. The User may be assigned directly to one of these groups, or may belong to it because it's in the parent chain of a User Group to which the User has been assigned. 

The coloured diamonds represent the different Access Levels on the Joomla site.

The light blue Access Level allows visibility for User Groups A, D and E.

Because the User belongs to User Groups A and D, any item which has a light blue Access Level should be visible to this user.

If the User belongs to ***any*** User Group which is associated with an Access Level, then that User should be able to view it. It doesn't matter that the User doesn't belong to ***all*** the User Groups associated with an Access Level.

The red Access Level allows visibility for User Group E only.

Because the User doesn't belong to User Group E, any item which has a red Access Level should not be visible to this user. 

Following this approach you should see that the User should have visibility to item 5, but not to items 3 or 4.

## Source 8: general-concepts/menus-menuitems.md > Basic Operations

Section: Basic Operations

``` In summary, to filter the specific menu items you want, you pass an array of properties (from the list in the next section) and an array of corresponding values which those properties should have.

Unpublished menu items are not returned. They're not included within the `$sitemenu` structure.

As mentioned above, there isn't an equivalent method to get the menu items on the administrator back-end, as the Menu and Menuitem classes aren't used. If you wanted to access the menu details you would have to read and interpret the appropriate records from the database.

## Source 9: general-concepts/menus-menuitems.md > General

Menus and Menuitems
===================

## Source 10: general-concepts/menus-menuitems.md > Getting Individual Menu Items

Section: Getting Individual Menu Items

As well as the mechanisms described above for filtering down to the menu item(s) you want, there are some methods available to get directly to certain menu items.

## Source 11: general-concepts/menus-menuitems.md > Getting Individual Menu Items > Active Menu Item

Section: Getting Individual Menu Items > Active Menu Item

The active menu item of a site web page relates to the menu item which Joomla is using to determine the presentation of that page (e.g. using the Template Style defined for the menu item). To find this use: 
```php
use Joomla\CMS\Factory;
$app = Factory::getApplication();
$sitemenu = $app->getMenu();
$activeMenuitem = $sitemenu->getActive();
```
You can then get the properties and parameters of this menu item as described above. 

However, note that there have been unusual cases where the active menu item has not been set (when you get SEF URLs of the form /component/com_xxx).

## Source 12: general-concepts/menus-menuitems.md > Getting Individual Menu Items > Default Menu Item

Section: Getting Individual Menu Items > Default Menu Item

To find the default menu item for a language use for example: 
```php
$menuitem = $sitemenu->getItem($itemid);
```
(When you view the list of menuitems in the administrator back end, then this is the menuitem which has the country's flag set against it.)

## Source 13: general-concepts/menus-menuitems.md > Getting Individual Menu Items > Setting Menu Items

Section: Getting Individual Menu Items > Setting Menu Items

You can set menu item properties and parameters using for example: 
```php
$menuitem->setParams($params)     //set the params values

$sitemenu->setActive($itemid)     // set the active menu item
```
or by simply assigning different values to the menu item public properties. However these changes are not saved to the database and will last only for the duration of handling the current HTTP request.

## Source 14: general-concepts/menus-menuitems.md > Introduction

Section: Introduction

The Joomla Menu and Menuitem classes manage the configuration and display of menus and menu items on the site front end. The Menu is the set of navigation links which you can have as a main menu (e.g. at the top of your site) or as a subsidiary menu (e.g. in the footer). Each of the individual navigation links is a Menuitem. 

Within an overall Menu structure you can have a "submenu". This isn't implemented as a Joomla Menu construct, rather as a set of menu items below a parent menu item. The Joomla menu items are thus implemented in an ordered tree structure, specifically using the [Nested Set model](https://en.wikipedia.org/wiki/Nested_set_model).

This guide describes how you can use the Joomla API to access the menu and menuitem data, and includes sample module code which you can install on your site as a demonstration of the capabilities. 

Note that these classes aren't used in the administrator back end.

## Source 15: general-concepts/menus-menuitems.md > Properties and Parameters

Section: Properties and Parameters

The following are available as public properties of the Menuitem class.

Most of these are shown in the first tab ("Details") of the "Menus: Edit Item" form when you're editing a menu item within the back end.

Once you have a Menuitem object you can access the properties directly, as shown below.

```php
$menuitems = $sitemenu->getItems(array(), array());
foreach ($menuitems as $menuitem)
{
	echo "Itemid: {$menuitem->id}";
}
```
- **id** – this is the id of the menu item.

In Joomla code it's usually referred to as the Itemid, probably to distinguish it from the id of, for example, an article (as both often appear in URLs when not using SEF URLs)
- **menutype** – this identifies the Menu which the menu item belongs to.

It's a unique identifier Menu Type which you assign to a menu
- **title** – what will be displayed when the menu item is shown on the menu (called the "Menu Title" in the form).

- **alias** – the segment of the URL when using SEF URLs
- **note** – the optional note shown on the form
- **route** – the section of the SEF URL which gets to this menu item.

For example if the alias of this menu item is "me", the alias of its parent is "dad" and of its grandparent (at the top level of the menu) is "gran" then the route returned is "gran/dad/me".

- **link** – the link shown in the Link field of the form
- **type** – usually this will be "component" and the link will point to component functionality in Joomla.

But it may also be one of the following, when the Menu Item Type selected is one of the System Links:
    - "heading" – Menu Heading – a heading for the parent of submenu items
    - "alias" – Menu Item Alias – an alias to another menu item
    - "separator" – Separator – a text string (e.g.

dashes) to separate items in a menu
    - "url" – URL – a link to an external URL.

- **level** – the level within the menu item tree.

## Source 16: general-concepts/menus-menuitems.md > Properties and Parameters

Section: Properties and Parameters

– Separator – a text string (e.g. dashes) to separate items in a menu
    - "url" – URL – a link to an external URL. - **level** – the level within the menu item tree.

The "root" entry at the base of the tree is level "0", menu items at the top level in a menu have level "1", first submenu level "2", etc.

- **language** – the language code.

For example, "es-ES"
- **browserNav** – the value associated with the option entered in the Target Window field of the form.

Generally this means the following;
    - 0 – Parent – the link opens in the same tab
    - 1 – New Window with Navigation – the link opens in a new tab
    - 2 – New Window without Navigation – the link opens in a new window
- **access** – the id of the AccessLevel assigned to this menu item.

When you use this API it checks the logged on user and returns only those menu items which this user is permitted to view.

- **home** – whether or not this is a home page ("Default Page") for the site or language.

- **img** – this doesn't seem to be used any more.

You can specify an image to be used in the menu item, but this is now specified in the Link Type tab in the form and stored in the params "menu_image" field.

- **template_style_id** – the id of the Template Style entered in the form
- **component_id** – the id of the component associated with this menu item
- **parent_id** – the id of the parent in the menu item tree
- **component** – the name of the associated component, e.g.

"com_contact"
- **tree** – an array of the menu item ids getting to this menu item in the tree.

If this menu item has id 789, its parent id 456 and grandparent id 123, where the grandparent is on the topmost menu (ie its parent is the root node), then tree returned will be an array ("123", "456", "789").

- **query** – an associative array of the query parameters shown in the Link field on the form.

## Source 17: general-concepts/menus-menuitems.md > Sample Module Code

Section: Sample Module Code

$imgURL = JURI::root() . $img; echo "Image: {$img}<br><img src='{$imgURL}'><br>"; } } ``` Zip up the `mod_sample_menu` directory to create `mod_sample_menu.zip`.

Within your Joomla administrator go to Install Extensions and via the Upload Package File tab select this zip file to install this sample menu module.

Make this module visible by editing it (click on it within the Modules page) then:

- making its status Published
- selecting a position on the page for it to be shown
- on the menu assignment tab specify the pages it should appear on

When you visit a site web page then you should see the module in your selected position and it should show

- the `Itemid` of the current active menuitem,
- a set of properties associated with menu items having the current language,
- a couple of attributes from the params (displaying if the menu item is hidden and any image associated with a menu item).

You can get it to display the properties and parameters for other languages by adding a URL parameter like `?menulanguage=fr-FR`.

## Source 18: menus-menuitems.md > Basic Operations

Section: Basic Operations

``` In summary, to filter the specific menu items you want, you pass an array of properties (from the list in the next section) and an array of corresponding values which those properties should have.

Unpublished menu items are not returned. They're not included within the `$sitemenu` structure.

As mentioned above, there isn't an equivalent method to get the menu items on the administrator back-end, as the Menu and Menuitem classes aren't used. If you wanted to access the menu details you would have to read and interpret the appropriate records from the database.

## Source 19: provider.php:36 > provider.php:36

### code search hit (pattern: 'menu')
File: plugins/webservices/menus/services/provider.php:36
```
(array) PluginHelper::getPlugin('webservices', 'menus')
```

## Source 20: provider.php:5 > provider.php:5

### code search hit (pattern: 'menu')
File: plugins/webservices/menus/services/provider.php:5
```
* @subpackage  Webservices.menus
```

## Source 21: user.md > Privileges > getAuthorisedViewLevels()

Section: Privileges > getAuthorisedViewLevels()

`$user->getAuthorisedViewLevels()` returns an array of Viewing Access Levels ids (which you can see by navigating to the admin Users / Access Levels page). 
Generally components that want to restrict viewing pages assign an Access Level to each item – one of the Access Levels which you see on that admin page – and then store the id of the assigned access level against the item in a database field called `Access` within the item's database table. 
Then to check if a given user may view that item you would check if the value in the `Access` database field was within the array of AuthorisedViewLevels for that user.

For example, if you wanted to restrict an article called "article50" to a Viewing Access Level called Special (with an id of 3), then you would put 3 in the Access field of the Content record for article50, and a user would be allowed to view it if the array returned by `getAuthorisedViewLevels()` included the element 3.
