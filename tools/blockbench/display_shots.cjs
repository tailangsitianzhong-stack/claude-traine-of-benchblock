// Display タブの見え方を持ち方ごとに撮る。使い方: node display_shots.cjs <model.bbmodel> <出力の頭> [slot[:参照モデル] ...]
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const [file, out, ...only] = process.argv.slice(2);
const LOAD = { thirdperson_righthand: 'loadThirdRight', thirdperson_lefthand: 'loadThirdLeft', firstperson_righthand: 'loadFirstRight', firstperson_lefthand: 'loadFirstLeft', gui: 'loadGUI', ground: 'loadGround', fixed: 'loadFixed', head: 'loadHead', on_shelf: 'loadShelf' };
(async () => {
  const b = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.BB_PORT || 9333}`), page = b.contexts()[0].pages()[0];
  await page.evaluate(async ({ content, name }) => { while (ModelProject.all.length) { Project.saved = true; await Project.close(true); } loadModelFile({ name, path: '/nonexistent/' + name, content }); await new Promise(r => setTimeout(r, 1000)); Modes.options.display.select(); }, { content: fs.readFileSync(file, 'utf8'), name: path.basename(file) });
  for (const s of only.length ? only : ['thirdperson_righthand', 'thirdperson_lefthand', 'firstperson_righthand', 'firstperson_lefthand', 'gui', 'ground', 'fixed']) {
    await page.evaluate(async s => { DisplayMode[s](); await new Promise(r => setTimeout(r, 900)); Blockbench.dispatchEvent('render_frame'); }, LOAD[s]);
    if (process.env.CAM && s.startsWith('third')) await page.evaluate(c => { const [x, y, z, tx, ty, tz] = c.split(',').map(Number); Preview.selected.loadAnglePreset({ position: [x, y, z], target: [tx, ty, tz] }); }, process.env.CAM);
    await page.waitForTimeout(400); await page.locator('.preview canvas').first().screenshot({ path: `${out}_${s}.png` });
  }
  await page.evaluate(() => { Modes.options.edit.select(); Project.saved = true; }); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
