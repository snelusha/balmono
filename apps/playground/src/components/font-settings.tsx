import { CopyButton, CssSample } from "@/components/css-sample"
import {
  Select,
  SelectContent,
  SelectItem,
  SelectLabel,
  SelectTrigger,
} from "@/components/ui/select"
import { Slider } from "@/components/ui/slider"
import { type FontSettings, PALETTES, THEMES } from "@/lib/palettes"
import { settingsCss, toText } from "@/lib/usage-css"

type SettingProps<T extends string> = {
  label: string
  options: Record<T, { label: string }>
  value: T
  onChange: (value: T) => void
}

function Setting<T extends string>(props: SettingProps<T>) {
  const { label, options, value, onChange } = props
  const items = (Object.keys(options) as T[]).map((key) => ({
    value: key,
    label: options[key].label,
  }))

  return (
    <div className="flex items-center justify-between gap-4">
      <Select
        items={items}
        value={value}
        onValueChange={(next) => next && onChange(next as T)}
      >
        <SelectLabel>{label}</SelectLabel>
        <SelectTrigger />
        <SelectContent>
          {items.map((item) => (
            <SelectItem key={item.value} value={item.value}>
              {item.label}
            </SelectItem>
          ))}
        </SelectContent>
      </Select>
    </div>
  )
}

type FontSettingsPanelProps = {
  settings: FontSettings
  onChange: (settings: FontSettings) => void
}

export function FontSettingsPanel({
  settings,
  onChange,
}: FontSettingsPanelProps) {
  const css = settingsCss(settings, ":\n  ")

  return (
    <div
      role="group"
      aria-label="Font settings"
      className="flex min-w-0 flex-col border-line text-[14px] max-[900px]:border-t min-[901px]:border-l"
    >
      <div className="flex flex-col gap-2 p-gutter">
        <Setting
          label="Syntax theme"
          options={THEMES}
          value={settings.theme}
          onChange={(theme) => onChange({ ...settings, theme })}
        />
        <Setting
          label="Font palette"
          options={PALETTES}
          value={settings.palette}
          onChange={(palette) => onChange({ ...settings, palette })}
        />
        <div className="flex items-center justify-between gap-4">
          <span className="font-semibold">Syntax depth</span>
          <Slider
            label="Syntax depth"
            value={settings.depth}
            disabled={settings.theme === "off"}
            onChange={(depth) => onChange({ ...settings, depth })}
          />
        </div>
      </div>

      <div className="flex items-start justify-between gap-2 border-t border-line p-gutter">
        <CssSample tokens={css} className="min-w-0 text-[13px]" />
        <div className="-mt-2 -mr-2.5 pointer-coarse:-mt-3 pointer-coarse:-mr-3.5">
          <CopyButton
            key={toText(css)}
            iconOnly
            tokens={css}
            label="Copy settings"
            source="settings"
          />
        </div>
      </div>
    </div>
  )
}
