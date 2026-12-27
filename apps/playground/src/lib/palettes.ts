export const THEMES = {
  github: { label: "GitHub", axis: 1 },
  off: { label: "Off", axis: 0 },
}
export const PALETTES = {
  light: { label: "Light", background: "#ffffff", ink: "#24292e" },
  dark: { label: "Dark", background: "#0d1117", ink: "#c9d1d9" },
}

export type FontSettings = {
  theme: keyof typeof THEMES
  palette: keyof typeof PALETTES
}
