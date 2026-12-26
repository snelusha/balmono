import { copyFile, mkdir } from "node:fs/promises"
import { join } from "node:path"

const app = join(import.meta.dirname, "..")
const source = join(app, "../../packages/font/dist")
const destination = join(app, "public/fonts")

await mkdir(destination, { recursive: true })
for (const file of ["BalMono-Regular.woff2", "BalMono-Regular.ttf"])
  await copyFile(join(source, file), join(destination, file))
