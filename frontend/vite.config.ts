import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { VitePWA } from "vite-plugin-pwa";

export default defineConfig({

  plugins: [

    react(),

    VitePWA({

      registerType: "autoUpdate",

      includeAssets: [],

      manifest: {

        name: "CHAI Voice",

        short_name: "CHAI",

        description:
          "Voice-enabled health worker assistant",

        theme_color: "#15803d",

        background_color: "#f7f9f8",

        display: "standalone",

        start_url: "/",

        icons: [],

      },

      workbox: {

        navigateFallback: "index.html",

      },

    }),

  ],

});