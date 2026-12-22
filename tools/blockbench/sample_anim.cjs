// 各ボーンの、アニメーション中の回転角 (静止角を含む合計・度) を Blockbench 本体の補間どおりに取り出す。
// 使い方: node sample_anim.cjs <model.bbmodel> <out.json> [1秒あたりの回数=120]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [model, out, rate = '120'] = process.argv.slice(2);
(async () => {
  const browser = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.BB_PORT || 9333}`);
  const page = browser.contexts()[0].pages()[0];
  const res = await page.evaluate(async ({ content, name, rate }) => {
    while (ModelProject.all.length) { Project.saved = true; await Project.close(true); }
    loadModelFile({ name, path: '/nonexistent/' + name, content });
    await new Promise(r => setTimeout(r, 1000)); Modes.options.animate.select(); const R = {};
    for (const a of Animation.all) {
      a.select(); const keys = Object.values(a.animators).flatMap(b => (b.keyframes || []).map(k => k.time)), n = Math.round(a.length * rate);
      const ts = [...new Set([...Array(n + 1).keys()].map(i => +(a.length * i / n).toFixed(4)).concat(keys.map(t => +t.toFixed(4))))].sort((x, y) => x - y);
      R[a.name] = { t: ts, bones: {} };
      for (const t of ts) { Timeline.time = t; Animator.preview(); for (const g of Group.all) { const m = g.mesh; (R[a.name].bones[g.name] ||= []).push([m.rotation.x, m.rotation.y, m.rotation.z].map(v => v * 180 / Math.PI).concat(m.position.toArray())); } }
    }
    Modes.options.edit.select(); Project.saved = true; return R;
  }, { content: fs.readFileSync(model, 'utf8'), name: path.basename(model), rate: +rate });
  fs.writeFileSync(out, JSON.stringify(res)); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
