---
name: balmono
description: Use when adding the BalMono font to a website or web app, or when showing syntax-highlighted Ballerina (.bal) code on a web page.
---

# Add BalMono to a website

BalMono is a monospace font that colors Ballerina code by itself, using only CSS. It colors any text it is given, so apply it only to Ballerina code.

## 1. Add the font

Save this file with the site's other fonts:

https://github.com/snelusha/balmono/releases/latest/download/BalMono-Regular.woff2

## 2. Output plain text

BalMono needs escaped plain text, without colored `<span>`s:

```html
<pre class="ballerina"><code>int count = 42;</code></pre>
```

If the site uses a highlighter such as Shiki, make it skip Ballerina and leave other languages as they are. Keep any wrapper, classes and attributes the site relies on.

## 3. Add the CSS

Adapt the URL, the class and the dark mode selector (a class, an attribute or `prefers-color-scheme`) to the site. Leave out the dark rule if the site has no dark mode.

```css
@font-face {
  font-family: "BalMono";
  src: url("./BalMono-Regular.woff2") format("woff2");
  font-display: swap;
}

.ballerina code,
textarea.ballerina {
  font-family: "BalMono", monospace;
  white-space: pre;
}

.ballerina {
  font-variation-settings: "THME" 1;
  font-palette: light;
  background: #ffffff;
  color: #24292e;
  overflow-x: auto;
}

.dark .ballerina {
  font-palette: dark;
  background: #0d1117;
  color: #c9d1d9;
}
```

Keep `white-space: pre`, because wrapped lines lose their colors. The same class works on a `<textarea>`. If the code looks larger than the site's other code, give it the same font size. The site's own code background and text color are fine too, if the code stays readable.

## Settings

Use the user's settings if they gave any. If the site has both light and dark modes, use their theme in both, with the `light` palette in light mode and `dark` in dark mode.

| Setting        | Values                                        |
| -------------- | --------------------------------------------- |
| `"THME"`       | `0` off, `1` GitHub (default), `2` One Dark   |
| `"DPTH"`       | `0` even weight (default) to `100` full depth |
| `font-palette` | `light` or `dark`; both work with every theme |

`"DPTH"` makes keywords, functions and types heavier and comments lighter. Add it after the theme, as in `"THME" 1, "DPTH" 100`. It does nothing when `"THME"` is `0`.

To change single colors, use `@font-palette-values`.

## Limitations

Tell the user if these affect their code:

- String templates that span several lines can lose their color.
- Characters outside basic ASCII can cut off the color of the string or comment around them.

## Check

Open the page and confirm that Ballerina code is colored and readable in every mode the site has, and that other code looks the same as before. If you can't open a browser, say so.
