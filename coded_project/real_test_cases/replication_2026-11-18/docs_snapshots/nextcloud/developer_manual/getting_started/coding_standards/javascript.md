# JavaScript and Typescript

<div class="contents" data-local="">

</div>

## General rules and advice

- Nextcloud uses Vue.js for its interface, for a consistent user interface we recommend apps to also use Vue with `provided components <js-library_nextcloud-vue>`. Yet also vanilla JavaScript and HTML can be used.
- We recommend using Typescript for its type checking and improved static code analysis features.
- Do not create global variables, instead if needed use global namespace objects like `OCA.YourApp.…`
- Use JavaScript strict mode (automatically the case when using JavaScript modules)

### ESLint config

There is a shared configuration for [eslint](https://eslint.org/) that you can use to automatically format your Nextcloud apps's JavaScript and Typescript code. It consists of two parts: a [config package](https://github.com/nextcloud-libraries/eslint-config) that contains the formatting preferences and a [plugin](https://github.com/nextcloud-libraries/eslint-plugin) to detect deprecated and removed APIs in your code. See their readmes for instructions.

### Filesystem structure

For vanilla JavaScript we recommend the following structure:

- `appid/`: Root of the app  
  - `js/`: JavaScript files  
    - `appid.js`: Your app entry point

  - `css/`: Location for all CSS files  
    - `appid.css`

When using a bundler to compile Typescript (or JavaScript) we recommend the following structure:

- `appid/`: Root of the app  
  - `js/`: Compiled JavaScript files

  - `css/`: Compiled CSS output

  - `src/`: Root of all source files  
    - `components/`: Location of Vue components
    - `composables/`: Location of Vue composables
    - `services/`: Location for service files like API abstractions
    - `stores/`: Location of Pinia stores
    - `views/`: Location of views
    - `main.ts`: Main entry point of your app

#### Filenames

We do not have strict rules for filenames, either kebab case or camel case will work.

Yet we strongly recommend for Vue apps to follow the Vue recommendations and use the same filename as the component name. E.g. if your component is called `AppRoot` then the file should be called `AppRoot.vue`.

## Code style

### General

#### Naming and casing

- Use **camelCase** for

  > - functions
  > - methods
  > - properties
  > - variables

- Use **PascalCase** for

  > - classes
  > - enums
  > - types
  > - interfaces
  > - Vue components

- For readability only capitalize the first letter of abbreviations like `callHttpApi()` instead of `callHTTPAPI()`.

- Sub-components should be prefixed. E.g. splitting a component like `FileListEntry` into smaller components called `FileListEntryName`, `FileListEntryIcon` …

- Components should not have single-word names, this could conflict with current or future native HTML tags as these are always single-word. E.g. if you have a settings view, do not call it `Settings` but `SettingsView` or `UserSettings` etc.

<table>
<caption>Use camelCase for functions, methods, properties, and variables</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const fileId = 123 const obj = { myProperty: false, } doSomething()</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const file_id = 123 const obj = { 'my-property': false, } do_something()</p>
</blockquote></td>
</tr>
</tbody>
</table>

<table>
<caption>Use PascalCase for classes, interfaces, types and Vue components</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>class MyClass { /* ... <em>/ } interface IRequest { /</em> ... */ } type Arguments = string[]</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>class myClass { /* ... <em>/ } interface I_request { /</em> ... */ } type arguments = string[]</p>
</blockquote></td>
</tr>
</tbody>
</table>

#### Indentation

- Use tabs instead of spaces for indenting - tab width is 4 spaces.

  > - You can align e.g. comments using spaces if needed.

#### Semicolons

<table>
<caption>Avoid semicolons where not needed.</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const text = 'foo' doSomething()</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const text = 'foo'; doSomething();</p>
</blockquote></td>
</tr>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const text = 'foo' ;(someProp as SomeType).handle()</p>
</blockquote></td>
<td></td>
</tr>
</tbody>
</table>

### Strings

<table>
<caption>Use single quotes.</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const text = 'foo'</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const text = "foo"</p>
</blockquote></td>
</tr>
</tbody>
</table>

<table>
<caption>Prefer template literals for readability.</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const text = <span class="title-ref">Hello ${username}!</span></p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const text = 'Hello ' + username</p>
</blockquote></td>
</tr>
</tbody>
</table>

### Arrays

<table>
<caption>Avoid multiple properties on the same line</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>const arr = [</dt>
<dd>
<p>'first', 'second', 'third',</p>
</dd>
</dl>
<p>]</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const arr = ['first', 'second', 'third']</p>
</blockquote></td>
</tr>
</tbody>
</table>

<table>
<caption>Use dangling commas, this reduces the diff when adding new properties.</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>const arr = [</dt>
<dd>
<p>'first', 'second', 'third',</p>
</dd>
</dl>
<p>]</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>const arr = [</dt>
<dd>
<p>'first', 'second', 'third'</p>
</dd>
</dl>
<p>]</p>
</blockquote></td>
</tr>
<tr>
<td><p>.. code-block:: diff</p>
<blockquote>
<dl>
<dt>const arr = [</dt>
<dd>
<p>'first', 'second',</p>
</dd>
</dl>
<p>+ 'third', ]</p>
</blockquote></td>
<td><p>.. code-block:: diff</p>
<blockquote>
<dl>
<dt>const arr = [</dt>
<dd>
<p>'first',</p>
</dd>
</dl>
<ul>
<li>'second'</li>
<li>'second',</li>
</ul>
<p>+ 'third' ]</p>
</blockquote></td>
</tr>
</tbody>
</table>

### Functions

- No spaces between function name and parameters.
- Braces on same line as the definition.
- Use consistent new lines in parameters (either all on one line, or one parameter per line).
- For top-level functions, prefer regular functions over arrow functions. In Javascript functions defined with the `function` keyword will be hoisted, thus can even be used in other functions above their definition. Also using the `function` keyword makes the definition more explicit for readability. For callbacks anonymous arrow functions are often better suited as they do not create their own `this` binding.
- Always use parenthesis for arrow functions. This helps for readability and prevents issues if parameters are added.
- When using implicit return values in arrow functions with multi-line body use parenthesis around the body.

<table>
<caption>No space between function name and parameters</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>doSomething(1, false)</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>doSomething (1, false)</p>
</blockquote></td>
</tr>
</tbody>
</table>

<table>
<caption>Braces on same line as the definition.</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>function foo(name: string): boolean {</dt>
<dd>
<p>// do something</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>function foo(name: string): boolean { // do something }</p>
</blockquote></td>
</tr>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>function bar(</dt>
<dd>
<p>firstName: string, lastName: string,</p>
</dd>
<dt>): boolean {</dt>
<dd>
<p>// do something</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>function bar(</dt>
<dd>
<p>firstName: string, lastName: string,</p>
</dd>
</dl>
<p>): boolean { // do something }</p>
</blockquote></td>
</tr>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>const arrow = (name: string) =&gt; {</dt>
<dd>
<p>// do something</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const arrow = (name: string) =&gt; { // do something }</p>
</blockquote></td>
</tr>
</tbody>
</table>

<table>
<caption>Use consistent new lines in function parameters</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>function doSomething(num: number, enable: boolean) {</dt>
<dd>
<p>// ...</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>function doSomething(num: number,</dt>
<dd>
<p>enable: boolean) { // ...</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
</tr>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>function doSomething(</dt>
<dd>
<p>num: number, enable: boolean,</p>
</dd>
<dt>) {</dt>
<dd>
<p>// ...</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>function doSomething(</dt>
<dd>
<p>num: number, enable: boolean,</p>
</dd>
<dt>) {</dt>
<dd>
<p>// ...</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
</tr>
</tbody>
</table>

<table>
<caption>Prefer regular top-level functions.</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>export function doSomething(num: number, enable: boolean) {</dt>
<dd>
<p>// ...</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>export const doSomething = (num: number, enable: boolean) =&gt; {</dt>
<dd>
<p>// ...</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
</tr>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>someArray.map((item) =&gt; item.name) // or someArray.map((item) =&gt; { return item.name })</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>// while this is valid and work someArray.map(function (item) { return item.name }) // there is a caveat with accessing "this" someArray.map(function (item) { // "this" is not the previous context // but the context of the callback function. // Thus this.category will be undefined. return <span class="title-ref">${this.category}: ${item.name}</span> })</p>
</blockquote></td>
</tr>
</tbody>
</table>

<table>
<caption>Always use parenthesis for arrow function parameters.</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>myArray.map((item) =&gt; item.name)</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>myArray.map(item =&gt; item.name)</p>
</blockquote></td>
</tr>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>myArray.map((item, index) =&gt; getName(item, index))</p>
</blockquote></td>
<td></td>
</tr>
</tbody>
</table>

<table>
<caption>Use parenthesis for multi-line body of arrow functions.</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>myArray.map((item) =&gt; (</dt>
<dd>
<dl>
<dt>item.value</dt>
<dd>
<p>? 'yes' : 'no'</p>
</dd>
</dl>
</dd>
</dl>
<p>))</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>myArray.map((item) =&gt; item.value</dt>
<dd>
<p>? 'yes' : 'no'</p>
</dd>
</dl>
<p>)</p>
</blockquote></td>
</tr>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>myArray.map((item) =&gt; ({</dt>
<dd>
<p>prop: item.value, other: true,</p>
</dd>
</dl>
<p>}))</p>
</blockquote></td>
<td></td>
</tr>
</tbody>
</table>

### Objects

<table>
<caption>Only quote properties when needed.</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>const obj = {</dt>
<dd>
<p>noQuotesNeeded: true, 'quotes-needed': false,</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>const obj = {</dt>
<dd>
<p>'noQuotesNeeded': true, 'quotes-needed': false,</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
</tr>
</tbody>
</table>

<table>
<caption>Prefer shorthand properties</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const name = 'jdoe' // ... const obj = { name, id: 123, }</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const name = 'jdoe' // ... const obj = { name: name, id: 123, }</p>
</blockquote></td>
</tr>
</tbody>
</table>

<table>
<caption>Avoid multiple properties on the same line</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>const obj = {</dt>
<dd>
<p>first: 1, second: 'two',</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const obj = { first: 1, second: 'two' }</p>
</blockquote></td>
</tr>
</tbody>
</table>

<table>
<caption>Add spaces around content when needed</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const obj = { prop: true }</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>const obj = {prop: true}</p>
</blockquote></td>
</tr>
</tbody>
</table>

<table>
<caption>Use dangling commas, this reduces the diff when adding new properties.</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>const obj = {</dt>
<dd>
<p>first: 1, second: 2,</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>const obj = {</dt>
<dd>
<p>first: 1, second: 2</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
</tr>
<tr>
<td><p>.. code-block:: diff</p>
<blockquote>
<dl>
<dt>const obj = {</dt>
<dd>
<p>first: 1, second: 2,</p>
</dd>
</dl>
<p>+ third: 3, }</p>
</blockquote></td>
<td><p>.. code-block:: diff</p>
<blockquote>
<dl>
<dt>const obj = {</dt>
<dd>
<p>first: 1,</p>
</dd>
</dl>
<ul>
<li>second: 2</li>
<li>second: 2,</li>
</ul>
<p>+ third: 3 }</p>
</blockquote></td>
</tr>
</tbody>
</table>

### Operators

- Always use `===` and `!==` instead of `==` and `!=`
- Prefer explicit comparisons

Here's why:

``` javascript
'' == '0'           // false
0 == ''             // true
0 == '0'            // true

false == 'false'    // false
false == '0'        // true

false == undefined  // false
false == null       // false
null == undefined   // true

' \t\r\n ' == 0     // true
```

<table>
<caption>Use explicit comparisons</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>if (array.length &gt; 0) { /* ... */ }</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>if (array.length) { /* ... */ }</p>
</blockquote></td>
</tr>
<tr>
<td></td>
<td></td>
</tr>
</tbody>
</table>

### Control structures

- Always use braces, also for one line ifs
- Split long ifs into multiple lines
- Always use break in switch statements and prevent a default block with warnings if it shouldn't be accessed

<table>
<caption>Always use braces.</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>if (myVar === 'hi') {</dt>
<dd>
<p>doSomething()</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<p>if (array.length &gt; 0) doSomething()</p>
</blockquote></td>
</tr>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>for (let i = 0; i &lt; 4; i++) {</dt>
<dd>
<p>// your code</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>for (let i = 0; i &lt; 4; i++)</dt>
<dd>
<p>// your code</p>
</dd>
</dl>
</blockquote></td>
</tr>
</tbody>
</table>

<table>
<caption>Split long conditions into multiple lines.</caption>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>✅ Do</th>
<th>❌ Don't</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>if (something === 'something'</dt>
<dd>
<p>|| condition2 &amp;&amp; condition3</p>
</dd>
<dt>) {</dt>
<dd>
<p>// your code</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
<td><p>.. code-block:: javascript</p>
<blockquote>
<dl>
<dt>if (something === 'something' || condition2 &amp;&amp; condition3) {</dt>
<dd>
<p>// your code</p>
</dd>
</dl>
<p>}</p>
</blockquote></td>
</tr>
</tbody>
</table>
