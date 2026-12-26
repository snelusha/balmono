import { Button as ButtonPrimitive } from "@ui-sdk/react/button"
import { cva, type VariantProps } from "class-variance-authority"
import { cn } from "cn"
import type { ComponentProps } from "react"

export const buttonVariants = cva(
  "inline-flex shrink-0 items-center justify-center border border-transparent bg-clip-padding whitespace-nowrap transition-all select-none active:translate-y-px",
  {
    variants: {
      variant: {
        ghost: "hover:bg-track",
        link: "underline-offset-4 hover:underline",
      },
      size: {
        default: "h-8",
        sm: "h-7 px-2.5",
        icon: "size-9",
      },
    },
    defaultVariants: {
      size: "default",
    },
  }
)

export function Button({
  className,
  variant,
  size,
  ...props
}: ComponentProps<typeof ButtonPrimitive> &
  VariantProps<typeof buttonVariants>) {
  return (
    <ButtonPrimitive
      tabIndex={-1}
      className={cn(buttonVariants({ variant, size, className }))}
      {...props}
    />
  )
}
