import { DatabuddyProvider } from "@databuddy/sdk/react"
import { StrictMode } from "react"
import { createRoot } from "react-dom/client"

import "./index.css"
import App from "./app.tsx"

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App />
    <DatabuddyProvider
      clientId={import.meta.env.VITE_DATABUDDY_CLIENT_ID}
      autocapture={{ webVitals: true, errors: true, outgoingLinks: true }}
    />
  </StrictMode>
)
