<div class="sectionauthor">

John Molakvoæ \<<skjnldsv@protonmail.com>\>

</div>

<div class="codeauthor">

John Molakvoæ \<<skjnldsv@protonmail.com>\>

</div>

# HTML elements

## Progress bar

Nextcloud support and provides an already themed progress bar.

Please use the html5 `progress` element.

<figure class="figure-with-code">
<img src="../images/progress.png" alt="Progress html5" />
</figure>

``` html
<progress value="42.79" max="100"></progress>
```

## Checkboxes and radios

As default html5 checkboxes & radios are **not** customizable, we created an override using label and `::after` elements.

There are 2 colors:

- Default themed with the primary color.
- White colored.

Requirements:

- You need to have a `label` element **directly** after the `input` element.
- The input **must** have the `checkbox` or `radio` class.
- To use the white theme, you **need** to also add the `checkbox--white` or `radio--white` class.
- Your label **must** have an associated text for accessibility.

<figure class="figure-with-code">
<img src="../images/checkboxes.png" alt="Nextcloud&#39;s themed checkboxes" />
</figure>

``` html
<input type="checkbox" id="test1" class="checkbox"
       checked="checked">
<label for="test1">Selected</label><br>
<input type="checkbox" id="test2" class="checkbox">
<label for="test2">Unselected</label><br>
<input type="checkbox" id="test3" class="checkbox"
       disabled="disabled">
<label for="test3">Disabled</label><br>
<input type="checkbox" id="test4" class="checkbox">
<label for="test4">Hovered</label><br>
```

<figure class="figure-with-code">
<img src="../images/radios.png" alt="Nextcloud&#39;s themed radios" />
</figure>

``` html
<input type="radio" id="test1" class="radio"
       checked="checked">
<label for="test1">Selected</label><br>
<input type="radio" id="test2" class="radio">
<label for="test2">Unselected</label><br>
<input type="radio" id="test3" class="radio"
       disabled="disabled">
<label for="test3">Disabled</label><br>
<input type="radio" id="test4" class="radio">
<label for="test4">Hovered</label><br>
```

## Buttons
