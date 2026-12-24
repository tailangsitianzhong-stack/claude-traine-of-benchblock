"""Blockbench 本体が書き出した Java から形の部分だけを取り出し、いまの版で使える小さなクラスにまとめる。
仮の受け皿 (形の計算だけをする同名クラス) でコンパイルして動かし、全部品の角の位置を元のモデルと照合する (静止と、浮く動きの途中)。
使い方: python3 export_java.py [部位 ...]"""
import re, subprocess, tempfile, sys, numpy as np
from armorkit import *; import build_verdant_king as K
W = 'w(s, {}, {}F)'.format
ANIM = dict(helmet=[('halo', 'head', dict(xRot='-rad(3 * w(s, 1, 0))', yRot='-rad(14 * w(s, 1, .1F))', zRot='rad(3 * w(s, 1, .25F))', y='-.35F * w(s, 2, 0)')), ('halo_gem', 'head', dict(yRot='-rad(60 * s)', y='-.4F * w(s, 2, .3F)')), ('crown', 'head', dict(xRot='-rad(2 * w(s, 1, .5F))', yRot='rad(12 * w(s, 1, 0))', zRot='rad(2 * w(s, 1, .75F))', y='-.55F * w(s, 2, .15F)')), ('crown_gem', 'head', dict(yRot='rad(60 * s)', y='-.7F * w(s, 2, .45F)'))],
    chestplate=[('core', 'body', dict(scale='1 + .07F * w(s, 4, 0)')), ('float_low', 'body', dict(yRot='-rad(60 * s)', y='-.45F * w(s, 2, 0)')), ('float_back', 'body', dict(yRot='-rad(10 * w(s, 1, 0))', y='-.5F * w(s, 2, .4F)'))],
    leggings=[(f'{n}_knee', f'{n}_leg', dict(y=f'-.22F * w(s, 2, {p}F)', z='-.15F * w(s, 1, 0)')) for n, p in (('right', '.2'), ('left', '.7'))],
    boots=[x for n, p, q, g in (('right', '0', '.1F', '-'), ('left', '.5F', '.6F', '')) for x in ((f'{n}_halo', f'{n}_leg', dict(xRot=f'-rad(3 * w(s, 1, {p}))', yRot=f'{g}rad(5 * w(s, 1, 0))', y=f'-.4F * w(s, 2, {q})')), (f'{n}_swirl', f'{n}_leg', dict(yRot=('' if g else '-') + 'rad(120 * s)')))])
STUB = {'builders/CubeDeformation': 'public class CubeDeformation { public final float g; public CubeDeformation(float g) { this.g = g; } }',
    'builders/CubeListBuilder': 'import java.util.*; public class CubeListBuilder { public List<float[]> b = new ArrayList<>(); int u, v; boolean m; public static CubeListBuilder create() { return new CubeListBuilder(); } public CubeListBuilder texOffs(int u, int v) { this.u = u; this.v = v; return this; } public CubeListBuilder mirror() { m = true; return this; } public CubeListBuilder mirror(boolean x) { m = x; return this; } public CubeListBuilder addBox(float x, float y, float z, float w, float h, float d, CubeDeformation c) { b.add(new float[]{x - c.g, y - c.g, z - c.g, x + w + c.g, y + h + c.g, z + d + c.g, u, v, m ? 1 : 0}); return this; } }',
    'PartPose': 'public class PartPose { public float[] p; PartPose(float... p) { this.p = p; } public static PartPose offset(float x, float y, float z) { return new PartPose(x, y, z, 0, 0, 0); } public static PartPose offsetAndRotation(float x, float y, float z, float a, float b, float c) { return new PartPose(x, y, z, a, b, c); } }',
    'builders/PartDefinition': 'import java.util.*; import net.minecraft.client.model.geom.*; public class PartDefinition { public Map<String, PartDefinition> c = new LinkedHashMap<>(); public CubeListBuilder l; public PartPose p; public PartDefinition addOrReplaceChild(String n, CubeListBuilder l, PartPose p) { if (c.containsKey(n)) throw new RuntimeException("dup " + n); PartDefinition d = new PartDefinition(); d.l = l; d.p = p; c.put(n, d); return d; } public PartDefinition getChild(String n) { return c.get(n); } }',
    'builders/MeshDefinition': 'public class MeshDefinition { PartDefinition r = new PartDefinition(); public PartDefinition getRoot() { return r; } }',
    'builders/LayerDefinition': 'public class LayerDefinition { public MeshDefinition m; public int w, h; public static LayerDefinition create(MeshDefinition m, int w, int h) { LayerDefinition l = new LayerDefinition(); l.m = m; l.w = w; l.h = h; return l; } }',
    'ModelPart': '''import java.util.*; import net.minecraft.client.model.geom.builders.*; public class ModelPart { public float x, y, z, xRot, yRot, zRot, xScale = 1, yScale = 1, zScale = 1; Map<String, ModelPart> c = new LinkedHashMap<>(); List<float[]> b = new ArrayList<>(); public ModelPart getChild(String n) { return c.get(n); }
    public ModelPart(PartDefinition d) { if (d.p != null) { x = d.p.p[0]; y = d.p.p[1]; z = d.p.p[2]; xRot = d.p.p[3]; yRot = d.p.p[4]; zRot = d.p.p[5]; b = d.l.b; } d.c.forEach((n, k) -> c.put(n, new ModelPart(k))); }
    public void dump(double[] m, StringBuilder o) { double a = Math.cos(xRot), A = Math.sin(xRot), e = Math.cos(yRot), E = Math.sin(yRot), i = Math.cos(zRot), I = Math.sin(zRot); double[][] r = {{i * e, i * E * A - I * a, i * E * a + I * A}, {I * e, I * E * A + i * a, I * E * a - i * A}, {-E, e * A, e * a}}; double[] s = {xScale, yScale, zScale}, t = {x, y, z}, n = new double[12];
      for (int q = 0; q < 3; q++) { for (int k = 0; k < 3; k++) for (int h = 0; h < 3; h++) n[q * 4 + k] += m[q * 4 + h] * r[h][k] * s[k]; n[q * 4 + 3] = m[q * 4 + 3]; for (int h = 0; h < 3; h++) n[q * 4 + 3] += m[q * 4 + h] * t[h]; }
      for (float[] f : b) { for (int k = 0; k < 8; k++) for (int q = 0; q < 3; q++) o.append(n[q * 4] * f[(k & 1) * 3] + n[q * 4 + 1] * f[(k >> 1 & 1) * 3 + 1] + n[q * 4 + 2] * f[(k >> 2) * 3 + 2] + n[q * 4 + 3]).append(' '); o.append((int) f[6]).append(' ').append((int) f[7]).append('\\n'); } for (ModelPart k : c.values()) k.dump(n, o); } }'''}
def make(piece):
    n = 'verdant_king_' + piece; cls = 'VerdantKing' + piece.capitalize() + 'Model'; src = f'{HERE}/verdant_king/{piece}/{n}.bbmodel'; raw = tempfile.mktemp('.java'); subprocess.run(['node', f'{HERE}/../../tools/blockbench/export_java.cjs', src, raw], check=True); t = open(raw).read()
    a = t.index('PartDefinition partdefinition = meshdefinition.getRoot();'); body = t[a:t.index('return LayerDefinition.create')]; size = re.search(r'LayerDefinition\.create\(meshdefinition, (\d+), (\d+)\)', t).groups()
    st = [' '.join(x.split()) for x in re.split(r';\s*\n', body)[1:] if x.strip()]; bones = {'partdefinition': None}; blocks = {}; frame = []; m0 = re.compile(r'PartDefinition (\w+) = (\w+)\.addOrReplaceChild\("(\w+)", (.*)$')
    for s in st:
        v, p, name, rest = m0.match(s).groups()
        if v in BONES or v == 'hat' or 'r1' != v[-2:]: bones[v] = p; frame.append((v, p, name, rest))
        else: blocks.setdefault(p, []).append(f'{p}.addOrReplaceChild("{name}", {rest};')
    out = [f'''import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 緑王シリーズ: {piece}。形は {n}.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class {cls} {{
	private {cls}() {{}}

	public static LayerDefinition createLayer() {{
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();''']
    calls, methods = [], []
    for v, p, name, rest in frame:
        out.append(f'		PartDefinition {v} = {p}.addOrReplaceChild("{name}", {rest};')
        for k in range(0, len(blocks.get(v, [])), 80): calls.append(f'		{v}_{k // 80}({v});'); methods.append(f'	private static void {v}_{k // 80}(PartDefinition {v}) {{\n' + '\n'.join('		' + x for x in blocks[v][k:k + 80]) + '\n	}')
    out += calls + [f'		return LayerDefinition.create(mesh, {size[0]}, {size[1]});\n	}}\n']
    out.append('	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */\n	public static void animateFloat(ModelPart root, float seconds) {\n		float s = seconds % 6.0F;\n		ModelPart p;')
    for b, parent, ch in ANIM[piece]:
        out.append(f'		p = root.getChild("{parent}").getChild("{b}");'); out += [f'		p.xScale = p.yScale = p.zScale = {e};' if c == 'scale' else f'		p.{c} += {e};' for c, e in ch.items()]
    out.append('''	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}
'''); out += ['\n\n'.join(methods), '}']; code = '\n'.join(out) + '\n'; open(f'{HERE}/verdant_king/{piece}/{cls}.java', 'w').write(code); return cls, code
def check(piece, cls, code):
    M = Armor('t', 256, 256, 2); K.PIECES[piece](M); B = Rig(M); d = tempfile.mkdtemp(); base = d + '/net/minecraft/client/model/geom'; os.makedirs(base + '/builders')
    for k, v in STUB.items(): open(f'{base}/{k}.java', 'w').write(f"package net.minecraft.client.model.geom{'.builders' if '/' in k else ''}; {v}")
    open(f'{d}/{cls}.java', 'w').write(code); open(f'{d}/Run.java', 'w').write(f'import net.minecraft.client.model.geom.*; public class Run {{ public static void main(String[] a) throws Exception {{ for (String t : new String[]{{"-1", "0.7", "2.3", "5.1"}}) {{ var l = {cls}.createLayer(); ModelPart r = new ModelPart(l.m.getRoot()); float s = Float.parseFloat(t); if (s >= 0) {cls}.animateFloat(r, s); StringBuilder o = new StringBuilder(); r.dump(new double[]{{1,0,0,0, 0,1,0,0, 0,0,1,0}}, o); java.nio.file.Files.writeString(java.nio.file.Path.of("{d}/o" + t), o); }} }} }}')
    q = subprocess.run(f'cd {d} && javac -encoding UTF-8 -d out $(find . -name "*.java") && java -cp out Run', shell=True, capture_output=True, text=True); assert q.returncode == 0, q.stderr[-1500:]
    big = max(int(x) for x in re.findall(r'^\s+(\d+): \w*return', subprocess.run(f'javap -c -p -cp {d}/out {cls}', shell=True, capture_output=True, text=True).stdout, re.M)); worst = []
    for t in (-1, .7, 2.3, 5.1):
        X = np.loadtxt(f'{d}/o' + (str(t) if t >= 0 else '-1')); J = X[:, :24].reshape(-1, 8, 3); P = {k: (np.zeros(3) if r is None else np.array(euler(r)), np.zeros(3) if p is None else p, np.ones(3) if k3 is None else k3) for k, (r, p, k3) in K.floating(t).items() if k in M.bones} if t >= 0 else {}; g = np.array([[1 if k >> i & 1 else -1 for i in range(3)] for k in range(8)]); w = B.world(P)
        E = np.array([c + g @ np.asarray(a) for _, c, a in B.boxes(w)]) * [-1, -1, 1] + [0, 24, 0]; f = lambda Y: np.concatenate([Y.mean(1), Y.std(1)], 1); a, b = f(J), f(E); assert len(a) == len(b), (len(a), len(b)); D = np.abs(a[:, None] - b[None]).max(2)
        worst.append(max(D.min(0).max(), D.min(1).max()))
    print(f'{cls}: 部品 {len(J)}  位置のずれ 静止 {worst[0]:.4f} / 動き {max(worst[1:]):.4f}  いちばん大きいメソッド {big} バイト (上限 65535)')
if __name__ == '__main__':
    for p in sys.argv[1:] or K.PIECES: check(p, *make(p))
