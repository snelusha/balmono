import { track } from "@databuddy/sdk"
import {
  Cancel01Icon,
  Copy01Icon,
  Tick02Icon,
} from "@hugeicons/core-free-icons"
import { HugeiconsIcon } from "@hugeicons/react"
import { cn } from "cn"
import { useEffect, useState } from "react"

import { Button } from "@/components/ui/button"
import { type Token, type Tone, toText } from "@/lib/usage-css"

const TONES: Record<Tone, string> = {
  rule: "text-[#d73a49]",
  property: "text-[#005cc5]",
  string: "text-[#032f62]",
  selector: "text-[#6f42c1]",
}

export function CssSample({
  tokens,
  className,
}: {
  tokens: Token[]
  className: string
}) {
  return (
    <pre
      tabIndex={-1}
      className={cn(
        "scrollbar-thin overflow-x-auto code-plain text-[#24292e]",
        className,
        "leading-[1.7]"
      )}
    >
      {tokens.map((token, i) =>
        typeof token === "string" ? (
          token
        ) : (
          <span key={i} className={TONES[token[0]]}>
            {token[1]}
          </span>
        )
      )}
    </pre>
  )
}

const ICONS = {
  Copied: Tick02Icon,
  "Couldn't copy": Cancel01Icon,
}

type CopyButtonProps = {
  tokens: Token[]
  label: string
  source: "settings" | "usage"
  event?: "css_copied" | "prompt_copied"
  iconOnly?: boolean
}

export function CopyButton(props: CopyButtonProps) {
  const { tokens, label, source, event = "css_copied", iconOnly } = props
  const [result, setResult] = useState<"Copied" | "Couldn't copy" | null>(null)

  useEffect(() => {
    if (!result) return
    const timer = setTimeout(() => setResult(null), 2000)
    return () => clearTimeout(timer)
  }, [result])

  const copy = async () => {
    try {
      await navigator.clipboard.writeText(toText(tokens))
      setResult("Copied")
      track(event, { source })
    } catch {
      setResult("Couldn't copy")
    }
  }

  const icon = (
    <HugeiconsIcon
      icon={result ? ICONS[result] : Copy01Icon}
      strokeWidth={2}
      className="size-4"
    />
  )

  if (iconOnly) {
    return (
      <Button
        variant="ghost"
        size="icon"
        onClick={copy}
        aria-label={label}
        title={label}
        className="pointer-coarse:size-11"
      >
        {icon}
        <span aria-live="polite" className="sr-only">
          {result}
        </span>
      </Button>
    )
  }

  return (
    <Button
      variant="link"
      onClick={copy}
      className="code-plain text-[14px] uppercase pointer-coarse:h-11"
    >
      <span aria-hidden>[</span>
      <span aria-live="polite">
        {result ?? (
          <>
            <span className="sr-only">Copy </span>
            {label}
          </>
        )}
      </span>
      <span aria-hidden>]</span>
    </Button>
  )
}
