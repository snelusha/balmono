import { useState } from "react"

import { Editor } from "@/components/editor"
import { FontSettingsPanel } from "@/components/font-settings"
import { Button } from "@/components/ui/button"
import { example } from "@/content"
import type { FontSettings, Highlight } from "@/lib/palettes"

type PlaygroundProps = {
  settings: FontSettings
  onSettings: (settings: FontSettings) => void
  highlight: Highlight | null
  onEdit: () => void
}

export function Playground(props: PlaygroundProps) {
  const { settings, onSettings, highlight, onEdit } = props
  const [code, setCode] = useState(example.code)

  return (
    <section
      id="playground"
      aria-labelledby="playground-title"
      className="pt-[clamp(40px,4.4vw,56px)]"
    >
      <h2
        id="playground-title"
        className="pb-5 text-[clamp(26px,2.6vw,32px)] leading-[1.1] font-semibold tracking-[-0.04em]"
      >
        Playground
      </h2>

      <div className="grid border border-line min-[901px]:grid-cols-[minmax(0,1fr)_clamp(330px,30vw,384px)]">
        <div className="flex min-w-0 flex-col">
          <div className="flex items-center justify-between gap-4 border-b border-line px-gutter text-[15px]">
            <span className="flex min-h-11 items-center font-medium">
              {example.file}
            </span>
            {code !== example.code && (
              <Button
                variant="ghost"
                size="sm"
                className="-mr-2.5 text-[14px] font-medium pointer-coarse:h-11"
                onClick={() => setCode(example.code)}
              >
                Reset
              </Button>
            )}
          </div>
          <Editor
            code={code}
            onChange={(next) => {
              setCode(next)
              onEdit()
            }}
            settings={settings}
            highlight={highlight}
          />
        </div>
        <FontSettingsPanel settings={settings} onChange={onSettings} />
      </div>
    </section>
  )
}
