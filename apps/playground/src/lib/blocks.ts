import type { Highlight } from "@/lib/palettes"

export type BlockMotion = "roll" | "part" | "lean"

export type Block = {
  label: string
  text: string
  color: `#${string}`
  motion: BlockMotion
  highlight: Highlight
  wide?: boolean
}

const INK = "#14201f"
const WHITE = "#ffffff"

function luminance(hex: string) {
  const digits = hex.slice(1)
  const full = digits.length < 6 ? digits.replace(/./g, "$&$&") : digits
  const [r, g, b] = [0, 2, 4].map((i) => {
    const c = parseInt(full.slice(i, i + 2), 16) / 255
    return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4
  })
  return 0.2126 * r + 0.7152 * g + 0.0722 * b
}

function contrast(a: string, b: string) {
  const [light, dark] = [luminance(a), luminance(b)].sort((x, y) => y - x)
  return (light + 0.05) / (dark + 0.05)
}

export function inkFor(color: string) {
  return contrast(color, INK) >= contrast(color, WHITE) ? INK : WHITE
}
