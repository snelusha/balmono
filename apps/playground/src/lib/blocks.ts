export type BlockMotion = "roll" | "part" | "lean"

export type Block = {
  label: string
  text: string
  color: `#${string}`
  motion: BlockMotion
  wide?: boolean
}

const INK = "#14201f"
const WHITE = "#ffffff"

function luminance(hex: string) {
  const [r, g, b] = [1, 3, 5].map((i) => {
    const c = parseInt(hex.slice(i, i + 2), 16) / 255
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
