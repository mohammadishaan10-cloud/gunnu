// Render the animation frame by frame in headless Chromium and mux it with the
// narration into an MP4:  node build/render.js <out.mp4> [width] [height] [fps]
const { chromium } = require("playwright");
const { spawn } = require("child_process");
const path = require("path");
(async () => {
  const [out, w = 1080, h = 1920, fps = 30] = process.argv.slice(2);
  const root = path.resolve(__dirname, "..");
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: +w, height: +h } });
  page.on("pageerror", e => { console.error(e); process.exit(1); });
  await page.goto(`file://${root}/index.html?render=1&w=${w}&h=${h}`);
  await page.waitForFunction("window.READY === true", null, { timeout: 30000 });
  const total = await page.evaluate(() => window.TIMELINE.total);
  const frames = Math.ceil(total * fps);
  const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", String(fps), "-c:v", "mjpeg", "-i", "-",
    "-i", `${root}/audio/poem.mp3`, "-map", "0:v", "-map", "1:a",
    "-c:v", "libx264", "-preset", "slow", "-crf", "21", "-pix_fmt", "yuv420p", "-tune", "film",
    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], { stdio: ["pipe", "inherit", "inherit"] });
  const t0 = Date.now();
  for (let f = 0; f < frames; f++) {
    const b64 = await page.evaluate(t => { window.renderAt(t); return document.getElementById("c").toDataURL("image/jpeg", 0.95).slice(23); }, f / fps);
    if (!ff.stdin.write(Buffer.from(b64, "base64"))) await new Promise(r => ff.stdin.once("drain", r));
    if (f % 150 === 0) console.log(`${out}: frame ${f}/${frames} (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on("close", r));
  await browser.close();
  console.log(`done ${out} in ${((Date.now() - t0) / 1000).toFixed(0)}s`);
})();
