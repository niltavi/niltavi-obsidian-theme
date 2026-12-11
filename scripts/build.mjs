// Builds theme.css from src/: concatenates the parts in order and embeds the
// font as a data URL, because community themes may not load remote assets.
import { readFileSync, writeFileSync } from "node:fs";

const parts = [
  "fonts",
  "tokens",
  "variables",
  "focus",
  "button",
  "overlays",
  "modal",
  "field",
  "switch",
  "controls",
  "workspace",
  "settings",
  "content",
  "canvas",
];

const font = readFileSync("src/fonts/dm-sans-latin-wght-normal.woff2").toString("base64");
const css = parts
  .map((name) => readFileSync(`src/${name}.css`, "utf8").trim())
  .join("\n\n")
  .replace("__DMSANS__", font);

writeFileSync("theme.css", css + "\n");
console.log(`theme.css ${(css.length / 1024).toFixed(1)} KB`);
