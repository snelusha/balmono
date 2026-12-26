import { ArrowDown01Icon, Tick02Icon } from "@hugeicons/core-free-icons"
import { HugeiconsIcon } from "@hugeicons/react"
import * as SelectPrimitive from "@ui-sdk/react/select"
import type { ReactNode } from "react"

export const Select = SelectPrimitive.Select

export function SelectLabel({ children }: { children: string }) {
  return (
    <SelectPrimitive.SelectLabel className="font-semibold">
      {children}
    </SelectPrimitive.SelectLabel>
  )
}

export function SelectTrigger() {
  return (
    <SelectPrimitive.SelectTrigger
      tabIndex={-1}
      className="flex h-9 w-[168px] items-center justify-between border border-line pr-2 pl-3 whitespace-nowrap transition-colors select-none hover:bg-track pointer-coarse:h-11"
    >
      <SelectPrimitive.SelectValue />
      <HugeiconsIcon
        icon={ArrowDown01Icon}
        strokeWidth={2}
        className="size-4 text-soft"
      />
    </SelectPrimitive.SelectTrigger>
  )
}

export function SelectContent({ children }: { children: ReactNode }) {
  return (
    <SelectPrimitive.SelectContent
      align="center"
      sideOffset={4}
      alignItemWithTrigger={false}
      className="max-h-(--available-height) w-(--anchor-width) origin-(--transform-origin) overflow-x-hidden overflow-y-auto bg-white text-ink shadow-md ring-1 ring-ink/10 transition-none duration-100 data-closed:animate-out data-closed:fade-out-0 data-closed:zoom-out-95 data-open:animate-in data-open:fade-in-0 data-open:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=top]:slide-in-from-bottom-2 motion-reduce:animate-none"
    >
      {children}
    </SelectPrimitive.SelectContent>
  )
}

export function SelectItem({
  value,
  children,
}: {
  value: string
  children: string
}) {
  return (
    <SelectPrimitive.SelectItem
      value={value}
      className="relative flex cursor-default items-center py-2 pr-8 pl-3 select-none focus:bg-track pointer-coarse:min-h-11"
    >
      <SelectPrimitive.SelectItemText>
        {children}
      </SelectPrimitive.SelectItemText>
      <SelectPrimitive.SelectItemIndicator className="absolute right-2">
        <HugeiconsIcon icon={Tick02Icon} strokeWidth={2} className="size-4" />
      </SelectPrimitive.SelectItemIndicator>
    </SelectPrimitive.SelectItem>
  )
}
