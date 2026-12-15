const fs = require("fs");
const path = require("path");
const { pathToFileURL } = require("url");
const { chromium } = require("playwright");

const ROOT = "/Users/noahdabney/AI.Stuff";
const OUT = path.join(ROOT, "System/GitHub.Profile/assets/screenshots");
fs.mkdirSync(OUT, { recursive: true });

function fileDataUri(absPath) {
  const ext = path.extname(absPath).toLowerCase();
  const mime = ext === ".png" ? "image/png" : "image/jpeg";
  return `data:${mime};base64,${fs.readFileSync(absPath).toString("base64")}`;
}

async function cropImage(page, srcPath, outName, vw, vh, objPos = "center center", fit = "cover", bg = "#070B14", pad = 0) {
  await page.setViewportSize({ width: vw, height: vh });
  const uri = fileDataUri(srcPath);
  await page.setContent(`<!doctype html><html><body style="margin:0;padding:${pad}px;background:${bg};width:${vw}px;height:${vh}px;box-sizing:border-box;overflow:hidden;display:flex;align-items:center;justify-content:center;">
    <img src="${uri}" style="width:100%;height:100%;object-fit:${fit};object-position:${objPos};display:block;"/>
  </body></html>`, { waitUntil: "load" });
  await page.screenshot({ path: path.join(OUT, outName), type: "jpeg", quality: 90 });
  console.log("Saved", outName);
}

(async () => {
  const browser = await chromium.launch({
    headless: true,
    args: ["--single-process", "--no-zygote", "--no-sandbox", "--use-angle=swiftshader-webgl", "--enable-unsafe-swiftshader"]
  });
  const page = await browser.newPage({ viewport: { width: 880, height: 480 }, deviceScaleFactor: 1 });

  // 1. World Simulator triptych panels (Cell 63um, Planet Earth night, Solar System 11 AU)
  await cropImage(page, path.join(ROOT, "Apps/World.Simulator/tmp/iphone-review/05-cell-fight.png"), "world-cell.jpg", 290, 460, "50% 48%", "cover");
  await cropImage(page, path.join(ROOT, "Apps/World.Simulator/tmp/iphone-review/01-globe-action.png"), "world-earth.jpg", 290, 460, "48% 45%", "cover");
  await cropImage(page, path.join(ROOT, "Apps/World.Simulator/tmp/iphone-review/07-solar-system.png"), "world-solar.jpg", 290, 460, "44% 46%", "cover");

  // 2. Eugeneicks hero title screen
  await cropImage(page, path.join(ROOT, "Apps/Eugeneicks/Eugeneicks.App.Store.Screenshots/6.9in-2868x1320/1-title.jpg"), "eugeneicks-title.jpg", 860, 470, "50% 42%", "cover");

  // 3. HiveTempo native iOS top-half (clean, zero private brand names)
  await cropImage(page, path.join(ROOT, "Apps/HiveTempo/docs/screens/design-review-today.png"), "hivetempo-ios.jpg", 420, 480, "50% 0%", "cover", "#ffffff");

  // 4. Agent Builder adorable creature evolution sheet
  await cropImage(page, path.join(ROOT, "Apps/Agent.Builder/art-concepts/favorite-A-soft.png"), "agent-builder-creatures.jpg", 860, 470, "50% 50%", "contain", "#FAF7FF", 18);

  // 5. Capture live HiveMind iPhone app UI (dark mode)
  await page.emulateMedia({ colorScheme: "dark" });
  await page.setViewportSize({ width: 390, height: 520 });
  const hmUrl = pathToFileURL(path.join(ROOT, "Apps/HiveMind.App/index.html")).href;
  await page.goto(hmUrl, { waitUntil: "load" });
  await page.waitForTimeout(400);
  await page.screenshot({ path: path.join(OUT, "hivemind-iphone-ui.jpg"), type: "jpeg", quality: 92 });
  console.log("Saved hivemind-iphone-ui.jpg");

  await browser.close();
})();
