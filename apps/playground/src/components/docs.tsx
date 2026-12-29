import { cn } from "cn"
import type { ReactNode } from "react"

import { CopyButton, CssSample } from "@/components/css-sample"
import { DownloadLink } from "@/components/links"
import { site } from "@/content"
import { type FontSettings, THEMES } from "@/lib/palettes"
import { agentPrompt, toText, usageCss } from "@/lib/usage-css"

const LAST_THEME = Math.max(...Object.values(THEMES).map(({ axis }) => axis))

const HEADING =
  "text-[28px] leading-[1.15] font-semibold tracking-[-0.03em] text-ink"
const SECTION =
  "grid gap-x-[clamp(32px,5vw,64px)] gap-y-7 border-line py-[clamp(36px,4.4vw,56px)] min-[701px]:grid-cols-2"

function Code({ children }: { children: string }) {
  return (
    <code className="bg-track px-1 py-0.5 code-plain text-[0.86em] whitespace-nowrap text-ink">
      {children}
    </code>
  )
}

function Section({ title, children }: { title: string; children: ReactNode }) {
  return (
    <div className={cn(SECTION, "border-t")}>
      <h2 className={HEADING}>{title}</h2>
      <div className="flex min-w-0 flex-col gap-7">{children}</div>
    </div>
  )
}

function Note({ title, children }: { title: string; children: ReactNode }) {
  return (
    <div className="max-w-140">
      <h3 className="mb-1.5 text-[18px] leading-snug font-semibold tracking-[-0.01em]">
        {title}
      </h3>
      <p className="text-soft">{children}</p>
    </div>
  )
}

function Usage({ settings }: { settings: FontSettings }) {
  const css = usageCss(settings)
  const prompt = agentPrompt(settings)

  return (
    <div className={SECTION}>
      <div className="flex max-w-130 min-w-0 flex-col gap-4 text-soft">
        <h2 className={HEADING}>Use it with CSS</h2>
        <p>
          Save the WOFF2 next to your stylesheet and add this CSS. It follows
          the settings you pick in the{" "}
          <a
            tabIndex={-1}
            href="#playground"
            className="text-ink underline underline-offset-4"
          >
            playground
          </a>
          .
        </p>
        <p>
          Choose a color theme with <Code>THME</Code> (1–{LAST_THEME}), or set
          it to 0 to turn highlighting off. It defaults to 1.
        </p>
        <p>
          Set <Code>DPTH</Code> from 0 to 100 to vary the weight of the code:
          keywords, functions and types get heavier, and comments get lighter.
          It defaults to 0 and needs a color theme.
        </p>
        <p>
          Choose a <Code>light</Code> or <Code>dark</Code> palette with{" "}
          <Code>font-palette</Code>, or change single colors with{" "}
          <Code>@font-palette-values</Code>.
        </p>
        <p>
          Using a coding agent? Copy the prompt, which includes these settings,
          and paste it in. Or install the skill with{" "}
          <Code>{site.agent.install}</Code>.
        </p>
      </div>
      <div className="min-w-0 self-start border border-line">
        <div className="flex min-h-11 items-center justify-between gap-4 border-b border-line px-gutter text-[15px]">
          <span className="font-medium">style.css</span>
          <div className="flex items-center gap-4">
            <CopyButton
              key={prompt}
              tokens={[prompt]}
              label="Prompt"
              source="usage"
              event="prompt_copied"
            />
            <CopyButton
              key={toText(css)}
              tokens={css}
              label="CSS"
              source="usage"
            />
          </div>
        </div>
        <CssSample
          tokens={css}
          className="px-gutter py-5 text-[clamp(12px,3.2vw,14px)]"
        />
      </div>
    </div>
  )
}

export function Docs({ settings }: { settings: FontSettings }) {
  return (
    <section aria-label="Docs">
      <Usage settings={settings} />
      <Section title="Limitations">
        <Note title="It colors, it doesn't check">
          It can color a keyword in plain text, and a typo can still look right.
        </Note>
        <Note title="Every line starts fresh">
          Browsers shape text one line at a time. A string template that runs
          over several lines can lose its color, or get the wrong one, after the
          first.
        </Note>
        <Note title="Plain ASCII works best">
          The rules cover basic Latin letters, digits and symbols. A character
          like <Code>é</Code> still shows, but it can cut off the color of the
          string or comment around it.
        </Note>
      </Section>
      <Section title="How it works">
        <Note title="How a font can color code">
          OpenType lets a font swap a character for another version based on the
          text around it, and a color font can give each version its own color.
          BalMono carries rules for Ballerina&apos;s syntax, so{" "}
          <Code>return</Code> gets one color in code and another inside a
          string. No script is needed.
        </Note>
        <Note title="Open source">
          The letters come from{" "}
          <a
            tabIndex={-1}
            href="https://github.com/anomalyco/openmono"
            className="text-ink underline underline-offset-4"
          >
            OpenMono
          </a>
          , and every character keeps its width, so code stays aligned. BalMono
          is free to use under the SIL Open Font License 1.1.
        </Note>
      </Section>
    </section>
  )
}

export function Footer() {
  return (
    <footer className="mx-auto max-w-page px-gutter">
      <div className="flex flex-wrap items-center justify-between gap-x-7 gap-y-1 border-t border-line py-3 text-[14px]">
        <span>
          Baked by{" "}
          <a
            tabIndex={-1}
            href={site.author.url}
            className="inline-flex min-h-11 items-center underline underline-offset-5"
          >
            @{site.author.name}
          </a>
        </span>
        <span className="flex items-center gap-4 code-plain">
          <span className="uppercase">Download</span>
          {site.downloads.map((download) => (
            <DownloadLink key={download.format} {...download} />
          ))}
        </span>
      </div>
    </footer>
  )
}
