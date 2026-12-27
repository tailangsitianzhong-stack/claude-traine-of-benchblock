// 任意の角度で大きく撮影して横に並べる。
// 使い方: node shot.cjs <model.bbmodel> <out.png> <yaw,pitch[,anim,time]> ...   環境変数 SIZE=700  FOCUS=ボーン名(その付近を拡大)  ZOOM=1.4(引いて撮る)  FIX=中心の高さ,半径(枠を固定。GIF 用)  BG=背景色  FLOOR=色(y=0 に床の板を置く。床下は隠れる)  EXTRA=大きさ比べや床の穴に置く箱の JSON [[x0,y0,z0,x1,y1,z1,色],…]  HIDE=隠すボーン名の正規表現  AT=x,y,z(枠の中心。FIX の高さの代わり)
//   yaw 0=正面, 正でキャラの左側へ回り込む (90=左側面, 180=背面, -90=右側面)。pitch 正で見下ろし。
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [model, out, ...angles] = process.argv.slice(2);
(async () => {
  const browser = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.BB_PORT || 9333}`);
  const page = browser.contexts()[0].pages()[0];
  const url = await page.evaluate(async ({ content, name, angles, S, focus, zoom, fix, bg, floor, extra, at, hide }) => {
    while (ModelProject.all.length) { Project.saved = true; await Project.close(true); }
    loadModelFile({ name, path: '/nonexistent/' + name, content });
    await new Promise(r => setTimeout(r, 1000));
    const pv = MediaPreview; pv.setProjectionMode(false); const cam = pv.camera; // 撮影専用。画面上のプレビューはサイズを変えられない
    pv.resize(S, S); unselectAll();
    const under = c => { for (let p = c.parent; p && p.name; p = p.parent) if (p.name === focus) return true; return false; };
    const box = () => {
      scene.updateMatrixWorld(true); const b = new THREE.Box3();
      for (const c of Cube.all) { if (focus && !under(c)) continue; const m = c.mesh, a = m.geometry.attributes.position;
        for (let i = 0; i < a.count; i++) b.expandByPoint(new THREE.Vector3().fromBufferAttribute(a, i).applyMatrix4(m.matrixWorld)); }
      return b;
    };
    const cv = document.createElement('canvas'); cv.width = S * angles.length; cv.height = S;
    const g = cv.getContext('2d'); g.fillStyle = bg; g.fillRect(0, 0, cv.width, S);
    if (hide) for (const g of Group.all) if (new RegExp(hide).test(g.name)) { g.visibility = false; const w = q => (q.children || []).forEach(k => { k.visibility = false; w(k); }); w(g); }
    Canvas.updateVisibility();
    const rest = box(), c = rest.getCenter(new THREE.Vector3()); if (fix) c.set(0, fix[0], 0); if (at) c.set(...at); const r = fix ? fix[1] : rest.getSize(new THREE.Vector3()).length() / 2 * .92 * zoom;
    let fl; if (floor) { fl = new THREE.Mesh(new THREE.PlaneGeometry(320, 320), new THREE.MeshBasicMaterial({ color: floor })); fl.rotation.x = -Math.PI / 2; fl.position.y = -.02; scene.add(fl); }
    const ex = extra.map(([a, b, d, e, f, h, col]) => { const m = new THREE.Mesh(new THREE.BoxGeometry(e - a, f - b, h - d), [.8, .8, 1, .4, .9, .7].map(k => new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(k) }))); m.position.set((a + e) / 2, (b + f) / 2, (d + h) / 2); scene.add(m); return m; });
    for (let n = 0; n < angles.length; n++) {
      const [yaw, pitch, anim, time] = angles[n].split(',');
      if (anim) { Modes.options.animate.select(); Animation.all.find(a => a.name === anim).select(); Timeline.setTime(+time); Animator.preview(); }
      else if (Modes.selected.id !== 'edit') Modes.options.edit.select();
      const y = yaw * Math.PI / 180, p = pitch * Math.PI / 180;
      cam.fov = 12; cam.aspect = pv.canvas.width / pv.canvas.height; cam.updateProjectionMatrix(); pv.controls.target.copy(c);
      cam.position.set(-Math.sin(y) * Math.cos(p), Math.sin(p), -Math.cos(y) * Math.cos(p)).multiplyScalar(r / Math.sin(6 * Math.PI / 180)).add(c); cam.lookAt(c);
      let u; Canvas.withoutGizmos(() => { pv.render(); u = pv.canvas.toDataURL(); });
      await new Promise(res => { const im = new Image(); im.onload = () => { g.drawImage(im, n * S, 0, S, S); res(); }; im.src = u; });
    }
    if (fl) scene.remove(fl); ex.forEach(m => scene.remove(m)); if (Modes.selected.id !== 'edit') Modes.options.edit.select();
    Project.saved = true; return cv.toDataURL();
  }, { content: fs.readFileSync(model, 'utf8'), name: path.basename(model), angles, S: +(process.env.SIZE || 700), focus: process.env.FOCUS || '', zoom: +(process.env.ZOOM || 1), fix: process.env.FIX ? process.env.FIX.split(',').map(Number) : null, bg: process.env.BG || '#f2efe8', floor: process.env.FLOOR || '', extra: JSON.parse(process.env.EXTRA || '[]'), hide: process.env.HIDE || '', at: process.env.AT ? process.env.AT.split(',').map(Number) : null });
  fs.writeFileSync(out, Buffer.from(url.split(',')[1], 'base64')); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
