// Copies the built theme into a vault: node scripts/install.mjs <vault path>
import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const vault = process.argv[2] ?? process.env.OBSIDIAN_VAULT;
if (!vault) {
  console.error("Usage: npm run install-theme -- <vault path>");
  process.exit(1);
}

const target = join(vault, ".obsidian", "themes", "Niltavi");
mkdirSync(target, { recursive: true });
for (const file of ["theme.css", "manifest.json"]) copyFileSync(file, join(target, file));
console.log(`Installed to ${target}`);
