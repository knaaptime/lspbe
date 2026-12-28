// The site publishes the results in _freeze/, so chapters execute only in the
// locked environment. Quarto runs this before every render and preview.
if (!Deno.env.get("PIXI_PROJECT_NAME")) {
  console.error(
    "Run `pixi run render` or `pixi run preview`: outside pixi, chapters " +
      "execute in whichever Python is active and overwrite _freeze/.",
  );
  Deno.exit(1);
}
