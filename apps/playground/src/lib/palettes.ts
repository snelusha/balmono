export const THEMES = {
  github: { label: "GitHub", axis: 1 },
  off: { label: "Off", axis: 0 },
}
export const PALETTES = {
  light: { label: "Light" },
  dark: { label: "Dark" },
}

export type Palette = keyof typeof PALETTES
export type FontSettings = { theme: keyof typeof THEMES; palette: Palette }

const ENTRIES = ["keyword", "string", "comment", "value", "function"] as const
export type Highlight = (typeof ENTRIES)[number]

const COLORS: Record<Palette, string[]> = {
  light: ["#d73a49", "#032f62", "#6a737d", "#005cc5", "#6f42c1"],
  dark: ["#ff7b72", "#a5d6ff", "#8b949e", "#79c0ff", "#d2a8ff"],
}

export const SURFACES = {
  light: { background: "#ffffff", ink: "#24292e" },
  dark: { background: "#0d1117", ink: "#c9d1d9" },
}

const FADED = "33"

export function paletteName(palette: Palette, highlight: Highlight | null) {
  return highlight
    ? `--balmono-${palette}-${highlight}`
    : `--balmono-${palette}`
}

function paletteRule(palette: Palette, highlight: Highlight | null) {
  const overrides = highlight
    ? ENTRIES.flatMap((entry, i) =>
        entry === highlight ? [] : `${i} ${COLORS[palette][i]}${FADED}`
      )
    : []
  return `@font-palette-values ${paletteName(palette, highlight)} {
  font-family: "BalMono";
  base-palette: ${palette === "light" ? 0 : 1};
  ${overrides.length ? `override-colors: ${overrides.join(", ")};` : ""}
}`
}

export const paletteCss = (["light", "dark"] as const)
  .flatMap((palette) =>
    [null, ...ENTRIES].map((highlight) => paletteRule(palette, highlight))
  )
  .join("\n")
