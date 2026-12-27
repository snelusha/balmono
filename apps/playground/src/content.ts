import type { Block } from "@/lib/blocks"

export const site = {
  name: "balmono",
  headline: ["Ballerina syntax,", "baked into a font."],
  downloads: [
    { format: "WOFF2", url: "/fonts/BalMono-Regular.woff2" },
    { format: "TTF", url: "/fonts/BalMono-Regular.ttf" },
  ],
  github: "https://github.com/snelusha/balmono",
  author: { name: "snelusha", url: "https://github.com/snelusha" },
}

export const blocks: Block[] = [
  {
    label: "Strings",
    text: '"a"',
    color: "#ff5a1f",
  },
  {
    label: "Numbers",
    text: "42",
    color: "#ffd23f",
  },
  {
    label: "Keywords",
    text: "function",
    color: "#0a6b68",
    wide: true,
  },
  {
    label: "Comments",
    text: "//",
    color: "#14201f",
  },
  {
    label: "Types",
    text: "int",
    color: "#1f55c4",
  },
  {
    label: "Functions",
    text: "()",
    color: "#ffb3d1",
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
