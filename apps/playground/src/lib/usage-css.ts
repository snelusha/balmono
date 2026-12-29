import { site } from "@/content"
import { type FontSettings, variationAxes } from "@/lib/palettes"

export type Tone = "rule" | "property" | "string" | "selector"
export type Token = string | [tone: Tone, text: string]

export const toText = (tokens: Token[]) =>
  tokens.map((token) => (typeof token === "string" ? token : token[1])).join("")

export function settingsCss(settings: FontSettings, separator = ": "): Token[] {
  const axis: Token[] = [
    ["property", "font-variation-settings"],
    separator,
    ...variationAxes(settings).flatMap(({ tag, value }, i): Token[] => [
      i ? ", " : "",
      ["string", tag],
      ` ${value}`,
    ]),
    ";",
  ]
  return settings.theme === "off"
    ? axis
    : [...axis, "\n", ["property", "font-palette"], `: ${settings.palette};`]
}

export const agentPrompt = (settings: FontSettings) =>
  `${site.agent.prompt}\n\nUse these settings:\n${toText(settingsCss(settings))}`

export function usageCss(settings: FontSettings): Token[] {
  return [
    ["rule", "@font-face"],
    " {\n  ",
    ["property", "font-family"],
    ": ",
    ["string", '"BalMono"'],
    ";\n  ",
    ["property", "src"],
    ": url(",
    ["string", '"./BalMono-Regular.woff2"'],
    ");\n}\n\n",
    ["selector", "textarea"],
    ", ",
    ["selector", "pre"],
    ", ",
    ["selector", "code"],
    " {\n  ",
    ["property", "font-family"],
    ": ",
    ["string", '"BalMono"'],
    ", monospace;\n  ",
    ...settingsCss(settings).map((token) => (token === "\n" ? "\n  " : token)),
    "\n}",
  ]
}
