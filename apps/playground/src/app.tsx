import { MotionConfig } from "motion/react"
import { useRef, useState } from "react"

import { Docs, Footer } from "@/components/docs"
import { Hero } from "@/components/hero"
import { Playground } from "@/components/playground"
import { type FontSettings, type Highlight, paletteCss } from "@/lib/palettes"

export default function App() {
  const [settings, setSettings] = useState<FontSettings>({
    theme: "github",
    palette: "light",
  })
  const [highlight, setHighlight] = useState<Highlight | null>(null)
  const timers = useRef<number[]>([])

  const clear = () => {
    timers.current.forEach(clearTimeout)
    setHighlight(null)
  }

  const pick = (next: Highlight) => {
    clear()
    setSettings({ ...settings, theme: "github" })
    timers.current = [
      window.setTimeout(() => setHighlight(next), 450),
      window.setTimeout(() => setHighlight(null), 2650),
    ]
  }

  return (
    <MotionConfig reducedMotion="user">
      <style>{paletteCss}</style>
      <main>
        <Hero onPick={pick} />
        <div className="mx-auto max-w-page px-gutter">
          <Playground
            settings={settings}
            onSettings={setSettings}
            highlight={highlight}
            onEdit={clear}
          />
          <Docs settings={settings} />
        </div>
      </main>
      <Footer />
    </MotionConfig>
  )
}
