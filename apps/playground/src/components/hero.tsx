import { track } from "@databuddy/sdk"
import { ArrowUpRight01Icon, Download01Icon } from "@hugeicons/core-free-icons"

import { ColorBlock } from "@/components/color-block"
import { Headline } from "@/components/headline"
import { HeroLink } from "@/components/links"
import { blocks, site } from "@/content"

export function Hero() {
  return (
    <section
      aria-label="What the font colors"
      className="grid grid-flow-dense auto-rows-[minmax(132px,auto)] grid-cols-2 min-[701px]:auto-rows-[minmax(clamp(170px,18.75vw,240px),auto)] min-[701px]:grid-cols-4"
    >
      <div className="col-span-2 flex min-h-65 flex-col justify-between p-gutter min-[701px]:row-span-2">
        <span className="text-[22px] leading-tight font-semibold tracking-[-0.03em] select-none">
          {site.name}
        </span>
        <Headline className="text-[min(12.8vw,84px)] leading-[0.95] font-semibold tracking-tighter min-[701px]:text-[clamp(42px,6.5vw,84px)]" />
      </div>

      {blocks.map((block, i) => (
        <ColorBlock key={block.label} block={block} index={i} />
      ))}

      <div className="@container flex flex-col">
        {site.downloads.map(({ format, url }) => (
          <HeroLink
            key={format}
            href={url}
            icon={Download01Icon}
            download
            onClick={() => track("font_downloaded", { format, source: "hero" })}
          >
            Download {format}
          </HeroLink>
        ))}
        <HeroLink href={site.github} icon={ArrowUpRight01Icon}>
          GitHub
        </HeroLink>
      </div>
    </section>
  )
}
