import { cn } from "cn"
import { motion, useReducedMotion, type Variants } from "motion/react"
import { type CSSProperties, useState } from "react"

import { type Block, type BlockMotion, inkFor } from "@/lib/blocks"

type Offset = { x?: string; y?: string; skewX?: number }

const REST = { x: "0em", y: "0em", skewX: 0 }

const MOVES: Record<BlockMotion, (i: number, count: number) => Offset> = {
  roll: () => ({ y: "-1.16em" }),
  part: (i, count) =>
    i === 0 ? { x: "-0.05em" } : i === count - 1 ? { x: "0.2em" } : {},
  lean: () => ({ x: "0.16em", skewX: -10 }),
}

function characterVariants(
  motionName: BlockMotion,
  i: number,
  count: number,
  blockIndex: number
): Variants {
  const to = { ...REST, ...MOVES[motionName](i, count) }
  const settle = {
    duration: 0.7,
    delay: i * 0.03,
    ease: [0.2, 0.85, 0.2, 1] as const,
  }
  return {
    hidden: REST,
    intro: {
      x: [REST.x, to.x, to.x, REST.x],
      y: [REST.y, to.y, to.y, REST.y],
      skewX: [REST.skewX, to.skewX, to.skewX, REST.skewX],
      transition: {
        duration: 1.5,
        times: [0, 0.45, 0.55, 1],
        delay: 1.15 + blockIndex * 0.11 + i * 0.035,
        ease: [0.45, 0, 0.15, 1],
      },
    },
    rest: { ...REST, transition: settle },
    active: { ...to, transition: settle },
  }
}

type ColorBlockProps = {
  block: Block
  index: number
  /** Overrides how the characters are sized and placed. */
  glyphStyle?: CSSProperties
}

export function ColorBlock({ block, index, glyphStyle }: ColorBlockProps) {
  const still = useReducedMotion()
  const [introDone, setIntroDone] = useState(false)
  const characters = [...block.text]

  const face = (animated: boolean) => (
    <>
      <span
        aria-hidden
        className="overflow-hidden code-plain leading-[1.16] tracking-[-0.06em] whitespace-nowrap"
        style={{
          fontSize: `min(${block.wide ? "clamp(64px, 10vw, 128px)" : "clamp(64px, 11.5vw, 148px)"}, calc((100cqw - 2 * var(--spacing-gutter)) / ${(characters.length * 0.56).toFixed(2)}))`,
          ...glyphStyle,
        }}
      >
        {characters.map((character, i) => (
          <motion.span
            key={i}
            className="inline-block whitespace-pre"
            style={
              block.motion === "roll"
                ? { textShadow: "0 1.16em 0 currentColor" }
                : undefined
            }
            variants={
              animated
                ? characterVariants(block.motion, i, characters.length, index)
                : undefined
            }
          >
            {character}
          </motion.span>
        ))}
      </span>
      <span className="mt-auto font-semibold">{block.label}</span>
    </>
  )
  const faceClass = "absolute inset-0 flex flex-col justify-between p-gutter"

  return (
    <motion.div
      initial={still ? false : "hidden"}
      animate={still || introDone ? "rest" : "intro"}
      whileHover={still ? undefined : "active"}
      onHoverStart={() => setIntroDone(true)}
      onAnimationComplete={(name) => {
        if (name === "intro") setIntroDone(true)
      }}
      className={cn(
        "@container relative overflow-hidden select-none",
        block.wide && "col-span-2"
      )}
      style={{ color: inkFor(block.color) }}
    >
      <span
        aria-hidden
        className={cn(
          faceClass,
          "text-ink inset-ring-[0.5px] inset-ring-[#cfd6d4]"
        )}
      >
        {face(false)}
      </span>
      <motion.span
        className={faceClass}
        style={{ backgroundColor: block.color }}
        variants={{
          hidden: { clipPath: "inset(0% 100% 0% 0%)" },
          intro: {
            clipPath: "inset(0% 0% 0% 0%)",
            transition: {
              duration: 1,
              delay: 0.35 + index * 0.11,
              ease: [0.65, 0, 0.15, 1],
            },
          },
          rest: { clipPath: "inset(0% 0% 0% 0%)" },
          active: { clipPath: "inset(0% 0% 0% 0%)" },
        }}
      >
        {face(true)}
      </motion.span>
    </motion.div>
  )
}
