import type { CSSProperties } from "react"

import { ColorBlock } from "@/components/color-block"
import { Headline } from "@/components/headline"
import { blocks, site } from "@/content"

/** Where each block's characters sit, measured from public/og.png. */
const glyphs: Record<string, CSSProperties> = {
  Strings: { fontSize: 117.5, letterSpacing: "-0.022em", top: 18 },
  Numbers: { fontSize: 118, letterSpacing: "-0.027em", top: 18 },
  Keywords: { fontSize: 96, letterSpacing: "-0.062em", top: 30, left: 31.75 },
  Comments: { fontSize: 128.8, letterSpacing: "-0.204em", top: 16, left: 39.2 },
  Types: { fontSize: 123, letterSpacing: "-0.082em", top: 18 },
  Functions: { fontSize: 124, letterSpacing: "0.03em", top: 18 },
}

/** The 1200×630 share image: the hero at a fixed size, signed instead of linked. */
export function ShareImage() {
  return (
    <main className="pointer-events-none relative grid h-[630px] w-[1200px] grid-flow-dense grid-cols-4 grid-rows-3 overflow-hidden bg-white text-[18px] leading-[6px] tracking-[-0.01em] [--spacing-gutter:32px]">
      <div className="relative col-span-2 row-span-2">
        <span className="absolute top-[27px] left-gutter text-[26px] leading-none font-semibold tracking-[-0.023em]">
          {site.name}
        </span>
        <Headline className="absolute bottom-[27px] left-gutter text-[56px] leading-[55px] font-bold tracking-[-0.04em]" />
      </div>

      {blocks.map((block, i) => (
        <ColorBlock
          key={block.label}
          block={block}
          index={i}
          glyphStyle={{
            position: "absolute",
            left: "var(--spacing-gutter)",
            // Room for the last character to part or lean without being cropped.
            paddingRight: "0.6em",
            ...glyphs[block.label],
          }}
        />
      ))}

      <div className="relative font-['OpenMono_Byline'] leading-none font-bold">
        <span className="absolute top-[113px] left-gutter text-[23px] tracking-normal whitespace-nowrap">
          Baked by
        </span>
        <span className="absolute top-[145px] left-gutter text-[40px] tracking-[-0.031em]">
          @{site.author.name}
        </span>
      </div>
    </main>
  )
}
