import { useLayoutEffect, useRef } from "react"

import {
  type FontSettings,
  type Highlight,
  paletteName,
  SURFACES,
  THEMES,
} from "@/lib/palettes"

type EditorProps = {
  code: string
  onChange: (code: string) => void
  settings: FontSettings
  highlight: Highlight | null
}

export function Editor({ code, onChange, settings, highlight }: EditorProps) {
  const { theme, palette } = settings
  const textarea = useRef<HTMLTextAreaElement>(null)

  useLayoutEffect(() => {
    const element = textarea.current
    if (!element) return
    element.style.transition = "none"
    void getComputedStyle(element).color
    element.style.transition = ""
  }, [theme, palette])

  const surface = SURFACES[palette]
  const lineCount = code.split("\n").length
  const lines = Array.from({ length: lineCount }, (_, i) => i + 1).join("\n")

  return (
    <div
      tabIndex={-1}
      className="flex grow scrollbar-thin [scrollbar-color:#8b949e_transparent] overflow-x-auto font-code text-[15px] leading-[1.65] pointer-coarse:text-[16px]"
      style={{ backgroundColor: surface.background, color: surface.ink }}
    >
      <div className="flex min-w-full shrink-0">
        <pre
          aria-hidden
          className="box-content shrink-0 py-6 pl-gutter text-right code-plain opacity-60 select-none"
          style={{ width: `${Math.max(2, String(lineCount).length)}ch` }}
        >
          {lines}
        </pre>
        <div className="relative grow">
          <pre aria-hidden className="invisible p-6 font-code">
            {code + "\u200b"}
          </pre>
          <textarea
            tabIndex={-1}
            ref={textarea}
            aria-label="Ballerina code, editable"
            value={code}
            onChange={(event) => onChange(event.target.value)}
            spellCheck={false}
            autoCapitalize="off"
            autoComplete="off"
            autoCorrect="off"
            wrap="off"
            className="absolute inset-0 size-full resize-none overflow-hidden p-6 transition-[font-palette,color] duration-500 selection:bg-[#54aeff59] motion-reduce:transition-none"
            style={{
              fontPalette: paletteName(palette, highlight),
              fontVariationSettings: `"THME" ${THEMES[theme].axis}`,
              color: highlight
                ? `color-mix(in srgb, ${surface.ink} 20%, ${surface.background})`
                : surface.ink,
              caretColor: surface.ink,
            }}
          />
        </div>
      </div>
    </div>
  )
}
