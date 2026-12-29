import { MotionConfig } from "motion/react"
import { useState } from "react"

import { Docs, Footer } from "@/components/docs"
import { Hero } from "@/components/hero"
import { Playground } from "@/components/playground"
import type { FontSettings } from "@/lib/palettes"

export default function App() {
  const [settings, setSettings] = useState<FontSettings>({
    theme: "github",
    palette: "light",
    depth: 0,
  })

  return (
    <MotionConfig reducedMotion="user">
      <main>
        <Hero />
        <div className="mx-auto max-w-page px-gutter">
          <Playground settings={settings} onSettings={setSettings} />
          <Docs settings={settings} />
        </div>
      </main>
      <Footer />
    </MotionConfig>
  )
}
