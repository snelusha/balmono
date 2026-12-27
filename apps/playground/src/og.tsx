import { createRoot } from "react-dom/client"

import "./index.css"
import "./og.css"
import { ShareImage } from "@/components/share-image"

const fonts = [
  '16px "BalMono"',
  '600 16px "Archivo Variable"',
  '700 16px "OpenMono Byline"',
]

// The intro starts on mount, so mount only once the first frame can be right.
await Promise.all(fonts.map((font) => document.fonts.load(font)))

createRoot(document.getElementById("root")!).render(<ShareImage />)
