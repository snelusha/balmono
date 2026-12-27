import { track } from "@databuddy/sdk"
import { HugeiconsIcon, type IconSvgElement } from "@hugeicons/react"
import { cn } from "cn"
import type { ReactNode } from "react"

import { buttonVariants } from "@/components/ui/button"
import { site } from "@/content"

type Download = (typeof site.downloads)[number]

export function DownloadLink({ format, url }: Download) {
  return (
    <a
      tabIndex={-1}
      href={url}
      download
      onClick={() => track("font_downloaded", { format, source: "footer" })}
      aria-label={`Download ${format}`}
      className={cn(
        buttonVariants({ variant: "link" }),
        "h-11 font-semibold uppercase"
      )}
    >
      [{format}]
    </a>
  )
}

type HeroLinkProps = {
  href: string
  icon: IconSvgElement
  download?: boolean
  onClick?: () => void
  children: ReactNode
}

export function HeroLink(props: HeroLinkProps) {
  const { href, icon, download, onClick, children } = props

  return (
    <a
      tabIndex={-1}
      href={href}
      download={download}
      onClick={onClick}
      className="group relative flex min-h-12 grow items-center justify-between gap-2 border-b border-line px-gutter text-[clamp(16px,8cqw,24px)] font-semibold tracking-[-0.01em] whitespace-nowrap transition-colors duration-300 hover:text-white hover:delay-120 motion-reduce:transition-none @min-[260px]:tracking-[-0.03em]"
    >
      <span
        aria-hidden
        className="absolute inset-x-0 top-0 -bottom-px bg-ink transition-[clip-path] duration-500 ease-[cubic-bezier(0.65,0,0.15,1)] [clip-path:inset(0_100%_0_0)] group-hover:delay-120 group-hover:[clip-path:inset(0)] motion-reduce:transition-none"
      />
      <span className="relative">{children}</span>
      <HugeiconsIcon
        icon={icon}
        strokeWidth={2}
        aria-hidden
        className="relative size-[1.1em] shrink-0 @max-[170px]:hidden"
      />
    </a>
  )
}
