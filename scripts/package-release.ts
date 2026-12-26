import { createHash } from "node:crypto"
import { cp, mkdir, readdir, readFile, rm, writeFile } from "node:fs/promises"
import { join } from "node:path"

const args = process.argv.slice(2)
const option = (name: string) => args[args.indexOf(name) + 1]
const input = option("--input")
const output = option("--output")
if (!input || !output) throw new Error("Expected --input and --output")

const root = new URL("..", import.meta.url).pathname
const files = ["BalMono-Regular.ttf", "BalMono-Regular.woff2"]
for (const file of files) await readFile(join(input, file))
await rm(output, { recursive: true, force: true })
await mkdir(output, { recursive: true })
for (const file of files) await cp(join(input, file), join(output, file))
await cp(
  join(root, "packages/font/vendor/openmono/OFL.txt"),
  join(output, "OFL.txt")
)
await cp(join(root, "packages/font/NOTICE.md"), join(output, "NOTICE.md"))
const manifest = await Promise.all(
  (await readdir(output)).sort().map(
    async (file) =>
      `${createHash("sha256")
        .update(await readFile(join(output, file)))
        .digest("hex")}  ${file}`
  )
)
await writeFile(join(output, "SHA256SUMS"), `${manifest.join("\n")}\n`)
