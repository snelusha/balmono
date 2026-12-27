import { motion } from "motion/react"

import { site } from "@/content"

export function Headline({ className }: { className?: string }) {
  return (
    <h1 className={className}>
      {site.headline.map((line, i) => (
        <span
          key={line}
          className="mb-[-0.14em] block overflow-hidden pb-[0.14em]"
        >
          <motion.span
            className="block"
            initial={{ y: "112%" }}
            animate={{ y: "0%" }}
            transition={{
              duration: 1.1,
              delay: i * 0.09,
              ease: [0.16, 1, 0.3, 1],
            }}
          >
            {line}{" "}
          </motion.span>
        </span>
      ))}
    </h1>
  )
}
