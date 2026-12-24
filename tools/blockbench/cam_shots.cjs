// アニメーションを、決めた位置のカメラから連続で撮る。
// 使い方: node cam_shots.cjs <model.bbmodel> <出力フォルダ> <指定.json>
//   指定: [{ out, anim, time, w, h, fov, pos:[x,y,z], look:[x,y,z], only:[ボーン名...] (省略で全部), hide:'名前の頭' (その部品を隠す。配列でもよい), pick:'sw3_' (sw0_, sw1_ … と番号の付いた部品のうち、これだけを写す), bg ('none' で透明), up:[x,y,z] カメラの上 (省略で真上) }]   環境変数 UNLIT=1 で陰影なし (光る演出用。半透明も正しく写る)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const [model, dir, spec] = process.argv.slice(2);
(async () => {
  const b = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.BB_PORT || 9333}`), page = b.contexts()[0].pages()[0], jobs = JSON.parse(fs.readFileSync(spec));
  await page.evaluate(async ({ content, name, unlit }) => { settings.shading.set(!unlit); Canvas.updateShading?.(); while (ModelProject.all.length) { Project.saved = true; await Project.close(true); } const src = JSON.parse(content), wait = t => new Promise(r => setTimeout(r, t)); loadModelFile({ name, path: '/nonexistent/' + name, content }); for (let i = 0; i < 100 && (Cube.all.length < src.elements.length || Animation.all.length < (src.animations || []).length); i++) await wait(200); await wait(1000); MediaPreview.setProjectionMode(false); unselectAll(); if (Animation.all.length) Modes.options.animate.select(); }, { content: fs.readFileSync(model, 'utf8'), name: path.basename(model), unlit: !!process.env.UNLIT });
  for (let i = 0; i < jobs.length; i += 30) {
    const urls = await page.evaluate(async jobs => {
      const pv = MediaPreview, cam = pv.camera, out = [];
      for (const j of jobs) {
        if (j.anim) { const a = Animation.all.find(a => a.name === j.anim); if (!a.selected) a.select(); Timeline.setTime(j.time); Animator.preview(); } else if (Animation.all.length) Animator.showDefaultPose();       // 動きの指定なし = 静止の形
        const under = c => { for (let p = c.parent; p && p.name; p = p.parent) if (j.only.includes(p.name)) return true; return false; }; const vis = new Map(); if (j.only) for (const c of Cube.all) { vis.set(c, c.mesh.visible); c.mesh.visible = under(c); }
        if (j.hide) for (const c of Cube.all) if ([].concat(j.hide).some(h => c.name.startsWith(h))) { if (!vis.has(c)) vis.set(c, c.mesh.visible); c.mesh.visible = false; }
        if (j.pick) for (const c of Cube.all) if (/^sw\d+_/.test(c.name) && !c.name.startsWith(j.pick)) { if (!vis.has(c)) vis.set(c, c.mesh.visible); c.mesh.visible = false; }
        for (const c of Cube.all) c.mesh.renderOrder = c.name.startsWith('fx_') ? 5 : 0;       // 重ねた演出 (fx_) は、武器を描いた後に描く
        pv.resize(j.w, j.h); cam.fov = j.fov; cam.aspect = j.w / j.h; cam.near = .5; cam.updateProjectionMatrix(); pv.controls.target.set(...j.look); cam.position.set(...j.pos); cam.up.set(...(j.up || [0, 1, 0])); cam.lookAt(...j.look);
        const cv = document.createElement('canvas'); cv.width = j.w; cv.height = j.h; const g = cv.getContext('2d'); if (j.bg !== 'none') { g.fillStyle = j.bg || '#f2efe8'; g.fillRect(0, 0, j.w, j.h); }
        Canvas.withoutGizmos(() => { pv.render(); g.drawImage(pv.canvas, 0, 0, j.w, j.h); }); for (const [c, v] of vis) c.mesh.visible = v; out.push(cv.toDataURL());
      }
      return out;
    }, jobs.slice(i, i + 30));
    urls.forEach((u, k) => fs.writeFileSync(path.join(dir, jobs[i + k].out), Buffer.from(u.split(',')[1], 'base64')));
  }
  await page.evaluate(() => { MediaPreview.camera.up.set(0, 1, 0); Modes.options.edit.select(); settings.shading.set(true); Canvas.updateShading?.(); Project.saved = true; }); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
