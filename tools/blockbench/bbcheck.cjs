// Blockbench 本体で .bbmodel を開き、4方向の画像とアニメーションのコマ一覧を書き出す。
// 使い方: node bbcheck.cjs <model.bbmodel> <出力フォルダ> [1アニメのコマ数=6]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [model, out, frames = '6'] = process.argv.slice(2);
if (!model || !out) { console.error('usage: node bbcheck.cjs <model.bbmodel> <outdir> [frames]'); process.exit(1); }

(async () => {
  const browser = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.BB_PORT || 9333}`);
  const page = browser.contexts()[0].pages()[0];
  const res = await page.evaluate(async ({ content, name, frames }) => {
    const sleep = ms => new Promise(r => setTimeout(r, ms));
    while (ModelProject.all.length) { Project.saved = true; await Project.close(true); }
    loadModelFile({ name, path: '/nonexistent/' + name, content });
    await sleep(1200);
    Project.saved = true;
    const pv = MediaPreview; pv.setProjectionMode(false); // 撮影専用。画面上のプレビューはサイズを変えられない
    const S = 600;
    pv.resize(S, S);

    // 全キューブの頂点 (ワールド座標)。scale 0 で隠れたものは除く。
    const corners = () => {
      scene.updateMatrixWorld(true);
      const pts = [];
      for (const c of Cube.all) {
        const m = c.mesh;
        if (new THREE.Vector3().setFromMatrixScale(m.matrixWorld).length() < 1e-3) continue;
        const pos = m.geometry.attributes.position;
        for (let i = 0; i < pos.count; i++) pts.push(new THREE.Vector3().fromBufferAttribute(pos, i).applyMatrix4(m.matrixWorld));
      }
      return pts;
    };
    // 正面は -Z 側から見る。+X はキャラの右 (正面図では画面の左)。
    const VIEWS = { front: [0, 0, -1], quarter: [0.6, 0.15, -1], side_left: [-1, 0, 0], side_right: [1, 0, 0], back: [0, 0, 1] };
    const shot = (dir, box) => {
      const center = box.getCenter(new THREE.Vector3()), r = box.getSize(new THREE.Vector3()).length() / 2;
      const cam = pv.camera; cam.fov = 18; cam.aspect = pv.canvas.width / pv.canvas.height; cam.updateProjectionMatrix();
      const d = r / Math.sin(cam.fov * Math.PI / 360) * 1.02;
      pv.controls.target.copy(center);
      cam.position.copy(new THREE.Vector3(...dir).normalize().multiplyScalar(d).add(center));
      cam.lookAt(center);
      let url;
      Canvas.withoutGizmos(() => { pv.render(); url = pv.canvas.toDataURL(); });
      return new Promise(res => { const im = new Image(); im.onload = () => res(im); im.src = url; });
    };
    const sheet = async (rows) => { // rows: [{label, images}]
      const cell = 360, head = 26;
      const cv = document.createElement('canvas');
      cv.width = cell * Math.max(...rows.map(r => r.images.length)); cv.height = rows.length * (cell + head);
      const g = cv.getContext('2d');
      g.fillStyle = '#f2efe8'; g.fillRect(0, 0, cv.width, cv.height);
      g.fillStyle = '#333'; g.font = '18px sans-serif';
      rows.forEach((r, y) => {
        g.fillText(r.label, 8, y * (cell + head) + 20);
        r.images.forEach((im, x) => g.drawImage(im, x * cell, y * (cell + head) + head, cell, cell));
      });
      return cv.toDataURL();
    };

    Modes.options.edit.select(); unselectAll();
    const restBox = new THREE.Box3().setFromPoints(corners());
    const imgs = [];
    for (const k in VIEWS) imgs.push(await shot(VIEWS[k], restBox));
    const sheets = { views: await sheet([{ label: Object.keys(VIEWS).join('  |  '), images: imgs }]) };

    if (Animation.all.length) {
      Modes.options.animate.select();
      for (const a of Animation.all) {
        a.select();
        const times = [...Array(frames).keys()].map(i => +(a.length * i / frames).toFixed(3));
        const box = restBox.clone();
        for (const t of times) { Timeline.setTime(t); Animator.preview(); box.expandByPoint(new THREE.Vector3()); corners().forEach(p => box.expandByPoint(p)); }
        const rows = [];
        for (const v of ['quarter', 'side_right']) {
          const images = [];
          for (const t of times) { Timeline.setTime(t); Animator.preview(); images.push(await shot(VIEWS[v], box)); }
          rows.push({ label: `${a.name} ${v}  t=${times.join(', ')}`, images });
        }
        sheets['anim_' + a.name] = await sheet(rows);
      }
      Modes.options.edit.select();
    }
    Project.saved = true;
    const size = restBox.getSize(new THREE.Vector3());
    return {
      sheets,
      info: {
        blockbench: Blockbench.version, format: Format.id, euler_order: Format.euler_order,
        cubes: Cube.all.length, bones: Group.all.map(g => g.name),
        animations: Animation.all.map(a => ({ name: a.name, length: a.length })),
        size_blocks_xyz: [size.x, size.y, size.z].map(v => +(v / 16).toFixed(2)),
      },
    };
  }, { content: fs.readFileSync(model, 'utf8'), name: path.basename(model), frames: +frames });

  fs.mkdirSync(out, { recursive: true });
  for (const [k, url] of Object.entries(res.sheets)) fs.writeFileSync(path.join(out, k + '.png'), Buffer.from(url.split(',')[1], 'base64'));
  console.log(JSON.stringify(res.info));
  process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
