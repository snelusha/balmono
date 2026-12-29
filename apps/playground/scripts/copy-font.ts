import { copyFile, mkdir } from "node:fs/promises"
import { join } from "node:path"

const app = join(import.meta.dirname, "..")
const source = join(app, "../../packages/font/dist")
const destination = join(app, "public/fonts")
const file = "BalMono-Regular.woff2"

await mkdir(destination, { recursive: true })
await copyFile(join(source, file), join(destination, file))
