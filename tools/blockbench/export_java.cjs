// Modded Entity の .bbmodel を Blockbench 本体で開き、Java (1.17 以降・Mojang 名) を書き出す。使い方: node export_java.cjs <model.bbmodel> <out.java>
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.BB_PORT || 9333}`), page = b.contexts()[0].pages()[0];
  const r = await page.evaluate(async c => { const clear = async () => { while (ModelProject.all.length) { Project.saved = true; await Project.close(true); } }; await clear(); loadModelFile({ name: 'model.bbmodel', path: '/nonexistent/model.bbmodel', content: c }); await new Promise(r => setTimeout(r, 1000)); Project.modded_entity_version = '1.17'; const j = Codecs.modded_entity.compile(); await clear(); return j; }, fs.readFileSync(process.argv[2], 'utf8'));
  fs.writeFileSync(process.argv[3], r); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
