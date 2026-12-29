# BalMono

Ballerina syntax, baked into a font.

BalMono is a monospace font that highlights [Ballerina](https://ballerina.io) code by itself. The colors come from rules inside the font, so there is no JavaScript to run and no markup to add. It even works in a plain `<textarea>`.

## Use it

Download `BalMono-Regular.woff2` from the [releases page](https://github.com/snelusha/balmono/releases), save it next to your stylesheet and add:

```css
@font-face {
  font-family: "BalMono";
  src: url("./BalMono-Regular.woff2");
}

textarea,
pre,
code {
  font-family: "BalMono", monospace;
  font-variation-settings: "THME" 1;
  font-palette: light;
}
```

Choose a color theme with `THME`, or set it to `0` to turn highlighting off:

| `THME` | Theme            |
| ------ | ---------------- |
| `1`    | GitHub (default) |
| `2`    | One Dark         |

Set `DPTH` from `0` (default) to `100` to vary the weight of the code as well: keywords, functions and types get heavier, and comments get lighter. Every character keeps its width. It needs a color theme, so it does nothing with `THME` at `0`:

```css
font-variation-settings:
  "THME" 1,
  "DPTH" 100;
```

Choose a light or dark palette with `font-palette: light` or `font-palette: dark`, or change single colors with `@font-palette-values`.

## Use it with an agent

Install the skill, then ask your coding agent to add BalMono:

```sh
npx skills add snelusha/balmono
```

Or paste this prompt, with nothing to install. The copy on the [website](https://balmono.snelusha.dev) also includes the theme and palette you pick there:

```text
Add the BalMono font to this project for its Ballerina code. Follow the instructions at https://raw.githubusercontent.com/snelusha/balmono/main/skills/balmono/SKILL.md
```

## Limitations

- It colors code but doesn't check it, so a typo can still look right.
- Each visible line is colored on its own, so string templates that span several lines, and any long line that wraps, can lose their color.
- Characters outside basic ASCII can cut off the color of the string or comment around them.

## Development

You need [Bun](https://bun.com) 1.5 and [uv](https://docs.astral.sh/uv/), which installs Python for you.

```sh
bun install
bun run dev
```

The font is in `packages/font` and the site is in `apps/playground`.

## License

The font is licensed under the [SIL Open Font License 1.1](packages/font/vendor/openmono/OFL.txt), and the source code under [MIT](LICENSE).

BalMono is based on [OpenMono](https://github.com/anomalyco/openmono), which is built on [Iosevka](https://github.com/be5invis/Iosevka).
