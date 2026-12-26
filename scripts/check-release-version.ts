const tag = process.argv[2]
if (!tag) throw new Error("Expected a version tag")

const version = Bun.spawnSync(
  ["uv", "run", "--locked", "balmono-build", "--version"],
  {
    cwd: new URL("../packages/font", import.meta.url).pathname,
    stdout: "pipe",
    stderr: "inherit",
  }
)
if (version.exitCode !== 0) process.exit(version.exitCode)

const expected = `v${new TextDecoder().decode(version.stdout).trim()}`
if (tag !== expected) {
  console.error(`Expected ${expected}, received ${tag}`)
  process.exit(1)
}
