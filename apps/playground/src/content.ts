import type { Block } from "@/lib/blocks"

const releases = "https://github.com/snelusha/balmono/releases/latest/download"

export const site = {
  name: "balmono",
  headline: ["Ballerina syntax,", "baked into a font."],
  downloads: [
    { format: "WOFF2", url: `${releases}/BalMono-Regular.woff2` },
    { format: "TTF", url: `${releases}/BalMono-Regular.ttf` },
  ],
  github: "https://github.com/snelusha/balmono",
  agent: {
    prompt:
      "Add the BalMono font to this project for its Ballerina code. Follow the instructions at https://raw.githubusercontent.com/snelusha/balmono/main/skills/balmono/SKILL.md",
    install: "npx skills add snelusha/balmono",
  },
  author: { name: "snelusha", url: "https://github.com/snelusha" },
}

export const blocks: Block[] = [
  {
    label: "Strings",
    text: '"a"',
    color: "#ff5a1f",
    motion: "part",
  },
  {
    label: "Numbers",
    text: "42",
    color: "#ffd23f",
    motion: "roll",
  },
  {
    label: "Keywords",
    text: "function",
    color: "#0a6b68",
    motion: "roll",
    wide: true,
  },
  {
    label: "Comments",
    text: "//",
    color: "#14201f",
    motion: "lean",
  },
  {
    label: "Types",
    text: "int",
    color: "#1f55c4",
    motion: "roll",
  },
  {
    label: "Functions",
    text: "()",
    color: "#ffb3d1",
    motion: "part",
  },
]

export const example = {
  file: "main.bal",
  code: `# Returns the string \`Hello\` with the input string name.
#
# + name - name as a string or nil
# + return - "Hello, " with the input string name
public function hello(string? name) returns string {
    if name !is () {
        return string \`Hello, \${name}\`;
    }
    return "Hello, World!";
}`,
}
