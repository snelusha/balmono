import { cn } from "cn"

import { type Block, inkFor } from "@/lib/blocks"

export function ColorBlock({ block }: { block: Block }) {
  return (
    <div
      className={cn(
        "@container relative select-none",
        block.wide && "col-span-2"
      )}
      style={{ backgroundColor: block.color, color: inkFor(block.color) }}
    >
      <div className="absolute inset-0 flex flex-col justify-between p-gutter">
        <span
          aria-hidden
          className="overflow-hidden code-plain leading-[1.16] tracking-[-0.06em] whitespace-nowrap"
          style={{
            fontSize: `min(${block.wide ? "clamp(64px, 10vw, 128px)" : "clamp(64px, 11.5vw, 148px)"}, calc((100cqw - 2 * var(--spacing-gutter)) / ${(block.text.length * 0.56).toFixed(2)}))`,
          }}
        >
          {block.text}
        </span>
        <span className="font-semibold">{block.label}</span>
      </div>
    </div>
  )
}
