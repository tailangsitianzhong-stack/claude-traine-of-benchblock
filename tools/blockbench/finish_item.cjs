// Java Block/Item 形式の仕上げ。Blockbench 本体で開いて .json を書き出し、.bbmodel を本体の形式で保存し直し、両方を開き直して全部品の角の位置と持ち方が同じか照合する。
// 使い方: node finish_item.cjs <model.bbmodel>
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const file = path.resolve(process.argv[2]), base = file.replace(/\.bbmodel$/, '');
(async () => {
  const b = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.BB_PORT || 9333}`), page = b.contexts()[0].pages()[0];
  const r = await page.evaluate(async ({ content, name }) => {
    const wait = t => new Promise(r => setTimeout(r, t)), clear = async () => { while (ModelProject.all.length) { Project.saved = true; await Project.close(true); } };
    const snap = () => { scene.updateMatrixWorld(true); const g = scene.position; return { fmt: Format.id, v: Cube.all.map(c => { const a = c.mesh.geometry.attributes.position, o = []; for (let i = 0; i < a.count; i++) { const p = new THREE.Vector3().fromBufferAttribute(a, i).applyMatrix4(c.mesh.matrixWorld); o.push(p.x, p.y, p.z); } return o; }),
      light: Cube.all.map(c => c.light_emission), uv: Cube.all.map(c => Object.values(c.faces).map(f => f.uv.map(v => +(v * 16 / Project.texture_width).toFixed(4)))), missing: Cube.all.reduce((n, c) => n + Object.values(c.faces).filter(f => !f.getTexture()).length, 0),
      disp: JSON.stringify(Object.fromEntries(DisplayMode.slots.filter(s => Project.display_settings[s]).map(s => [s, Project.display_settings[s].export()]))) }; };
    await clear(); loadModelFile({ name, path: '/nonexistent/' + name, content }); await wait(1000); const s0 = snap();
    const json = Codecs.java_block.compile({ prevent_dialog: true }), bb = Codecs.project.compile();
    await clear(); loadModelFile({ name, path: '/nonexistent/' + name, content: bb }); await wait(1000); const s1 = snap();
    await clear(); loadModelFile({ name: name.replace('.bbmodel', '.json'), path: '/nonexistent/' + name.replace('.bbmodel', '.json'), content: json }); await wait(1000); const s2 = snap(); await clear();
    return { json, bb, s0, s1, s2 };
  }, { content: fs.readFileSync(file, 'utf8'), name: path.basename(file) });
  const diff = (a, c) => { let d = a.v.length === c.v.length ? 0 : Infinity; a.v.forEach((p, i) => p.forEach((x, j) => d = Math.max(d, Math.abs(x - c.v[i][j])))); return d; }, uv = (a, c) => { let d = 0; a.uv.flat(2).forEach((x, i) => d = Math.max(d, Math.abs(x - c.uv.flat(2)[i]))); return d; };
  console.log('形式', r.s0.fmt, '部品', r.s0.v.length, '未割り当ての面', r.s0.missing);
  console.log('開き直した bbmodel: 位置のずれ', diff(r.s0, r.s1).toFixed(5), 'UV', uv(r.s0, r.s1).toFixed(4), '持ち方', r.s0.disp === r.s1.disp, '光', String(r.s0.light) === String(r.s1.light));
  console.log('開き直した json   : 位置のずれ', diff(r.s0, r.s2).toFixed(5), 'UV', uv(r.s0, r.s2).toFixed(4), '持ち方', r.s0.disp === r.s2.disp, '光', String(r.s0.light) === String(r.s2.light));
  fs.writeFileSync(base + '.json', r.json); fs.writeFileSync(file, r.bb); const j = JSON.parse(r.json), all = j.elements.flatMap(e => [...e.from, ...e.to]);
  console.log('座標の範囲', Math.min(...all), Math.max(...all), 'テクスチャ', JSON.stringify(j.textures), '面なし', j.elements.filter(e => Object.keys(e.faces).length < 6).length); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
