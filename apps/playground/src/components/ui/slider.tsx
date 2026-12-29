import * as SliderPrimitive from "@ui-sdk/react/slider"

type SliderProps = {
  label: string
  value: number
  disabled?: boolean
  onChange: (value: number) => void
}

export function Slider({ label, value, disabled, onChange }: SliderProps) {
  return (
    <SliderPrimitive.Slider
      value={value}
      min={0}
      max={100}
      disabled={disabled}
      onValueChange={onChange}
      className="flex w-[168px] items-center gap-5 data-disabled:opacity-40"
    >
      <SliderPrimitive.SliderControl className="flex h-9 grow touch-none items-center select-none pointer-coarse:h-11">
        <SliderPrimitive.SliderTrack className="relative h-0.5 w-full bg-line">
          <SliderPrimitive.SliderIndicator className="h-full bg-ink" />
          <SliderPrimitive.SliderThumb
            aria-label={label}
            className="size-4 bg-ink ring-ink/25 has-[:focus-visible]:ring-4"
          />
        </SliderPrimitive.SliderTrack>
      </SliderPrimitive.SliderControl>
      <SliderPrimitive.SliderValue className="w-[3ch] text-right tabular-nums" />
    </SliderPrimitive.Slider>
  )
}
