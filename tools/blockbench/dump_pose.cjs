// アニメーション中の全キューブの中心を Blockbench 本体から取り出す (自前の計算との照合用)。
// 使い方: node dump_pose.cjs <model.bbmodel> <out.json> [1アニメのコマ数=12]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [model, out, n = '12'] = process.argv.slice(2);
(async () => {
  const browser = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.BB_PORT || 9333}`);
  const page = browser.contexts()[0].pages()[0];
  const res = await page.evaluate(async ({ content, name, n }) => {
    while (ModelProject.all.length) { Project.saved = true; await Project.close(true); }
    loadModelFile({ name, path: '/nonexistent/' + name, content });
    await new Promise(r => setTimeout(r, 1000)); Modes.options.animate.select(); const R = {};
    for (const a of Animation.all) {
      a.select(); R[a.name] = [];
      for (let i = 0; i < n; i++) {
        const t = a.length * (i + .37) / n; Timeline.setTime(t); Animator.preview(); scene.updateMatrixWorld(true); const c = {};
        for (const q of Cube.all) { const p = q.mesh.geometry.attributes.position, v = new THREE.Vector3(), w = new THREE.Vector3(); for (let k = 0; k < p.count; k++) v.add(w.fromBufferAttribute(p, k)); c[q.name] = v.divideScalar(p.count).applyMatrix4(q.mesh.matrixWorld).toArray(); }
        R[a.name].push({ t: Timeline.time, c });
      }
    }
    Modes.options.edit.select(); Project.saved = true; return R;
  }, { content: fs.readFileSync(model, 'utf8'), name: path.basename(model), n: +n });
  fs.writeFileSync(out, JSON.stringify(res)); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
