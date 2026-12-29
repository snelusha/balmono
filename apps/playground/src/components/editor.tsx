import { type FontSettings, PALETTES, variationAxes } from "@/lib/palettes"

type EditorProps = {
  code: string
  onChange: (code: string) => void
  settings: FontSettings
}

export function Editor({ code, onChange, settings }: EditorProps) {
  const { palette } = settings
  const { background, ink } = PALETTES[palette]
  const lineCount = code.split("\n").length
  const lines = Array.from({ length: lineCount }, (_, i) => i + 1).join("\n")

  return (
    <div
      tabIndex={-1}
      className="flex grow scrollbar-thin [scrollbar-color:#8b949e_transparent] overflow-x-auto font-code text-[15px] leading-[1.65] pointer-coarse:text-[16px]"
      style={{ backgroundColor: background, color: ink }}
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
            aria-label="Ballerina code, editable"
            value={code}
            onChange={(event) => onChange(event.target.value)}
            spellCheck={false}
            autoCapitalize="off"
            autoComplete="off"
            autoCorrect="off"
            wrap="off"
            className="absolute inset-0 size-full resize-none overflow-hidden p-6 selection:bg-[#54aeff59]"
            style={{
              fontPalette: palette,
              fontVariationSettings: variationAxes(settings)
                .map(({ tag, value }) => `${tag} ${value}`)
                .join(", "),
              color: ink,
              caretColor: ink,
            }}
          />
        </div>
      </div>
    </div>
  )
}
