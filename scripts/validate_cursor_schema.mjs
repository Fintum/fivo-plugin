#!/usr/bin/env node
// Validates the Cursor manifest as cursor/plugins' scripts/validate-plugins.mjs does: Ajv with allErrors plus ajv-formats.
// Ajv is not a dependency of this repo: install ajv and ajv-formats anywhere and point NODE_PATH at that node_modules.
// Usage: NODE_PATH=<dir>/node_modules node scripts/validate_cursor_schema.mjs [manifest] [schema]

import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const require = createRequire(import.meta.url);
const Ajv = require("ajv").default;
const addFormats = require("ajv-formats").default;

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const [manifestArg, schemaArg] = process.argv.slice(2);
const manifestPath = manifestArg ?? resolve(root, ".cursor-plugin/plugin.json");
const schemaPath = schemaArg ?? resolve(root, "scripts/schemas/cursor-plugin.schema.json");
const name = manifestArg ?? ".cursor-plugin/plugin.json";

const loadJSON = (path) => JSON.parse(readFileSync(path, "utf-8"));

const ajv = new Ajv({ allErrors: true });
addFormats(ajv);
const validate = ajv.compile(loadJSON(schemaPath));

if (validate(loadJSON(manifestPath))) {
  console.log(`${name} matches Cursor's plugin schema.`);
  process.exit(0);
}
console.error(`${name} does not match Cursor's plugin schema:`);
for (const err of validate.errors) {
  const detail =
    err.keyword === "additionalProperties"
      ? `${err.message}: "${err.params.additionalProperty}"`
      : err.message;
  console.error(`  ${err.instancePath || "/"}: ${detail}`);
}
process.exit(1);
