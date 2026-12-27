export const THEMES = {
  github: { label: "GitHub", axis: 1 },
  off: { label: "Off", axis: 0 },
}
export const PALETTES = {
  light: { label: "Light" },
  dark: { label: "Dark" },
}

type Palette = keyof typeof PALETTES
export type FontSettings = { theme: keyof typeof THEMES; palette: Palette }

export const SURFACES = {
  light: { background: "#ffffff", ink: "#24292e" },
  dark: { background: "#0d1117", ink: "#c9d1d9" },
}
