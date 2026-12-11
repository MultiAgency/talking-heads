import js from "@eslint/js";
import tseslint from "typescript-eslint";
import { vibestackConfig } from "vibestack/eslint";

export default vibestackConfig({
  root: import.meta.dirname,
  uiPackage: "",
  plugins: { js, tseslint },
});
