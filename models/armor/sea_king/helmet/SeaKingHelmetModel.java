import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 大海の海王シリーズ: helmet。形は sea_king_helmet.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SeaKingHelmetModel {
	private SeaKingHelmetModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create().texOffs(55, 13).addBox(-5.35F, -5.45F, -5.7F, 1.0F, 4.5F, 1.0F, new CubeDeformation(0.0F)) .texOffs(94, 27).addBox(-4.5F, -5.45F, -5.75F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(8, 21).addBox(-5.35F, -0.8F, -6.4F, 3.0F, 2.5F, 1.5F, new CubeDeformation(0.04F)) .texOffs(120, 26).addBox(-5.55F, -2.3F, -6.0F, 2.0F, 2.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(73, 18).addBox(-3.0F, -0.85F, -6.5F, 1.0F, 3.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(0, 0).addBox(-5.5F, -6.3F, -4.65F, 1.0F, 5.0F, 9.5F, new CubeDeformation(0.02F)) .texOffs(33, 13).addBox(-5.75F, -1.45F, -4.45F, 1.0F, 1.0F, 6.0F, new CubeDeformation(0.04F)) .texOffs(73, 23).addBox(-5.75F, -5.9F, -4.95F, 1.0F, 2.0F, 2.0F, new CubeDeformation(0.06F)) .texOffs(103, 26).addBox(-6.1F, -4.4F, -1.6F, 0.5F, 2.0F, 2.0F, new CubeDeformation(0.04F)) .texOffs(108, 26).addBox(-5.45F, -6.3F, -6.3F, 4.5F, 1.0F, 1.5F, new CubeDeformation(0.02F)) .texOffs(57, 23).addBox(-6.1F, -7.45F, -6.5F, 2.0F, 1.5F, 2.5F, new CubeDeformation(0.02F)) .texOffs(66, 23).addBox(-6.8F, -6.9F, -7.1F, 1.5F, 1.5F, 2.0F, new CubeDeformation(0.04F)) .texOffs(55, 13).mirror().addBox(4.35F, -5.45F, -5.7F, 1.0F, 4.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(94, 27).mirror().addBox(3.5F, -5.45F, -5.75F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(8, 21).mirror().addBox(2.35F, -0.8F, -6.4F, 3.0F, 2.5F, 1.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(120, 26).mirror().addBox(3.55F, -2.3F, -6.0F, 2.0F, 2.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(73, 18).mirror().addBox(2.0F, -0.85F, -6.5F, 1.0F, 3.0F, 1.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(0, 0).mirror().addBox(4.5F, -6.3F, -4.65F, 1.0F, 5.0F, 9.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(33, 13).mirror().addBox(4.75F, -1.45F, -4.45F, 1.0F, 1.0F, 6.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(73, 23).mirror().addBox(4.75F, -5.9F, -4.95F, 1.0F, 2.0F, 2.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(103, 26).mirror().addBox(5.6F, -4.4F, -1.6F, 0.5F, 2.0F, 2.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(108, 26).mirror().addBox(0.95F, -6.3F, -6.3F, 4.5F, 1.0F, 1.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(57, 23).mirror().addBox(4.1F, -7.45F, -6.5F, 2.0F, 1.5F, 2.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(66, 23).mirror().addBox(5.3F, -6.9F, -7.1F, 1.5F, 1.5F, 2.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(90, 9).addBox(-4.5F, -5.7F, -4.95F, 9.0F, 7.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(21, 0).addBox(-4.75F, -8.6F, -4.65F, 9.5F, 3.0F, 9.5F, new CubeDeformation(0.0F)) .texOffs(59, 0).addBox(-3.75F, -9.95F, -3.9F, 7.5F, 1.5F, 8.0F, new CubeDeformation(0.02F)) .texOffs(0, 15).addBox(-2.25F, -10.85F, -2.4F, 4.5F, 1.0F, 5.0F, new CubeDeformation(0.04F)) .texOffs(59, 10).addBox(-4.5F, -6.45F, 4.5F, 9.0F, 6.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(57, 27).addBox(-4.75F, -0.45F, 4.5F, 9.5F, 1.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(122, 0).addBox(-0.75F, -7.65F, 5.25F, 1.5F, 7.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(48, 28).addBox(-0.5F, -5.45F, -7.0F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(52, 28).addBox(-0.5F, -8.0F, -7.95F, 1.0F, 2.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_drops = head.addOrReplaceChild("right_drops", CubeListBuilder.create(), PartPose.offset(-7.2F, -3.0F, 0.0F));
		PartDefinition left_drops = head.addOrReplaceChild("left_drops", CubeListBuilder.create(), PartPose.offset(7.2F, -3.0F, 0.0F));
		PartDefinition orb = head.addOrReplaceChild("orb", CubeListBuilder.create().texOffs(103, 22).addBox(-1.5F, -1.0F, -1.0F, 3.0F, 2.0F, 2.0F, new CubeDeformation(0.02F)) .texOffs(27, 20).addBox(-1.0F, -1.5F, -1.0F, 2.0F, 3.0F, 2.0F, new CubeDeformation(0.04F)) .texOffs(35, 20).addBox(-1.0F, -1.0F, -1.5F, 2.0F, 2.0F, 3.0F, new CubeDeformation(0.06F)) .texOffs(47, 19).addBox(-1.25F, -1.25F, -1.25F, 2.5F, 2.5F, 2.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, -2.3F, -5.6F));
		PartDefinition orb_small = head.addOrReplaceChild("orb_small", CubeListBuilder.create(), PartPose.offset(0.0F, -2.3F, -6.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		head_0(head);
		head_1(head);
		right_drops_0(right_drops);
		left_drops_0(left_drops);
		orb_small_0(orb_small);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("head").getChild("orb");
		p.y += -.25F * w(s, 2, 0);
		p.xScale = p.yScale = p.zScale = 1 + .05F * w(s, 4, 0);
		p = root.getChild("head").getChild("orb_small");
		p.zRot += rad(60 * s);
		p = root.getChild("head").getChild("right_drops");
		p.y += -.5F * w(s, 2, 0);
		p = root.getChild("head").getChild("left_drops");
		p.y += -.5F * w(s, 2, .5F);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void head_0(PartDefinition head) {
		head.addOrReplaceChild("trb_l2_r1", CubeListBuilder.create().texOffs(6, 29).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(2.178F, -11.8352F, 5.9918F, -0.0473F, 0.0161F, 0.3278F));
		head.addOrReplaceChild("trb_l1_r1", CubeListBuilder.create().texOffs(0, 26).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(2.046F, -10.0974F, 5.9049F, -0.0494F, -0.0075F, -0.1497F));
		head.addOrReplaceChild("trb_l0_r1", CubeListBuilder.create().texOffs(40, 25).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(1.1F, -8.7091F, 5.8355F, -0.0242F, 0.0437F, 1.0639F));
		head.addOrReplaceChild("trb_r2_r1", CubeListBuilder.create().texOffs(4, 29).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.178F, -11.8352F, 5.9918F, -0.0473F, -0.0161F, -0.3278F));
		head.addOrReplaceChild("trb_r1_r1", CubeListBuilder.create().texOffs(36, 25).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.046F, -10.0974F, 5.9049F, -0.0494F, 0.0075F, 0.1497F));
		head.addOrReplaceChild("trb_r0_r1", CubeListBuilder.create().texOffs(32, 25).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-1.1F, -8.7091F, 5.8355F, -0.0242F, -0.0437F, -1.0639F));
		head.addOrReplaceChild("trb_p_r1", CubeListBuilder.create().texOffs(28, 29).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, -13.3933F, 6.0697F, -0.05F, 0.0F, 0.0F));
		head.addOrReplaceChild("trb_h_r1", CubeListBuilder.create().texOffs(89, 27).addBox(-1.0F, -1.0F, -0.25F, 2.0F, 2.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -12.4345F, 6.0217F, -0.0353F, 0.0353F, 0.7848F));
		head.addOrReplaceChild("trb_c_r1", CubeListBuilder.create().texOffs(123, 16).addBox(-0.5F, -2.5001F, -0.5F, 1.0F, 5.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, -9.9575F, 5.8979F, -0.05F, 0.0F, 0.0F));
		head.addOrReplaceChild("gem_g_r1", CubeListBuilder.create().texOffs(84, 27).addBox(-1.0F, -1.0F, -0.25F, 2.0F, 2.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(113, 22).addBox(-1.5F, -1.5F, 0.05F, 3.0F, 3.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, -7.0F, -7.35F, 0.0F, 0.0F, 0.7854F));
		head.addOrReplaceChild("tri_l2_r1", CubeListBuilder.create().texOffs(126, 28).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(2.178F, -12.6232F, -6.2155F, -0.0191F, 0.0059F, 0.3001F));
		head.addOrReplaceChild("tri_l1_r1", CubeListBuilder.create().texOffs(28, 25).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(2.046F, -10.7095F, -6.2538F, -0.0198F, -0.0027F, -0.1364F));
		head.addOrReplaceChild("tri_l0_r1", CubeListBuilder.create().texOffs(24, 25).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(1.1F, -9.1758F, -6.2845F, -0.0105F, 0.017F, 1.0197F));
		head.addOrReplaceChild("tri_r2_r1", CubeListBuilder.create().texOffs(55, 28).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.178F, -12.6232F, -6.2155F, -0.0191F, -0.0059F, -0.3001F));
		head.addOrReplaceChild("tri_r1_r1", CubeListBuilder.create().texOffs(20, 25).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.046F, -10.7095F, -6.2538F, -0.0198F, 0.0027F, 0.1364F));
		head.addOrReplaceChild("tri_r0_r1", CubeListBuilder.create().texOffs(16, 25).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.1F, -9.1758F, -6.2845F, -0.0105F, -0.017F, -1.0197F));
		head.addOrReplaceChild("tri_p_r1", CubeListBuilder.create().texOffs(26, 29).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -14.3388F, -6.1812F, -0.02F, 0.0F, 0.0F));
		head.addOrReplaceChild("tri_h_r1", CubeListBuilder.create().texOffs(79, 27).addBox(-1.0F, -1.0F, -0.25F, 2.0F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, -13.283F, -6.2023F, -0.0141F, 0.0141F, 0.7853F));
		head.addOrReplaceChild("tri_c_r1", CubeListBuilder.create().texOffs(123, 9).addBox(-0.5F, -2.75F, -0.5F, 1.0F, 5.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, -10.5756F, -6.2565F, -0.02F, 0.0F, 0.0F));
		head.addOrReplaceChild("cr_o2_l_r1", CubeListBuilder.create().texOffs(126, 25).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.2F, -11.0F, -6.15F, -3.0831F, 0.0F, -2.7828F));
		head.addOrReplaceChild("cr_o1_l_r1", CubeListBuilder.create().texOffs(12, 25).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.1F, -9.4F, -6.2F, -3.1416F, 0.0F, 2.9442F));
		head.addOrReplaceChild("cr_o0_l_r1", CubeListBuilder.create().texOffs(8, 25).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.65F, -7.5F, -6.1F, 3.0635F, 0.0F, -2.6079F));
		head.addOrReplaceChild("fin_3_l_r1", CubeListBuilder.create().texOffs(53, 24).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(12.1F, -13.0F, 3.5F, 0.1157F, 0.5987F, -0.2261F));
		head.addOrReplaceChild("fin_2_l_r1", CubeListBuilder.create().texOffs(117, 17).mirror().addBox(-0.75F, -1.75F, -0.75F, 1.5F, 3.5F, 1.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(11.9F, -10.6F, 3.7F, 0.0801F, 0.5752F, 0.3866F));
		head.addOrReplaceChild("fin_1_l_r1", CubeListBuilder.create().texOffs(89, 17).mirror().addBox(-1.0F, -2.0F, -1.0F, 2.0F, 4.0F, 2.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(10.1F, -8.3F, 3.7F, -0.0684F, 0.392F, 0.9391F));
		head.addOrReplaceChild("fin_0_l_r1", CubeListBuilder.create().texOffs(79, 10).mirror().addBox(-1.0F, -2.25F, -1.0F, 2.0F, 4.5F, 2.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(7.0F, -7.2F, 3.2F, -0.2183F, 0.0911F, 1.44F));
		head.addOrReplaceChild("hornco_t1_l_r1", CubeListBuilder.create().texOffs(44, 28).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(12.8F, -17.8F, -1.4F, 0.0F, 0.0F, 0.9273F));
		head.addOrReplaceChild("hornco_t0_l_r1", CubeListBuilder.create().texOffs(49, 24).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(8.2F, -14.1F, -3.1F, 0.1828F, 0.0F, -0.588F));
		head.addOrReplaceChild("hornco_3_l_r1", CubeListBuilder.create().texOffs(126, 22).mirror().addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(11.8F, -18.3F, -1.2F, -0.177F, 0.0F, -0.1799F));
		head.addOrReplaceChild("hornco_2_l_r1", CubeListBuilder.create().texOffs(45, 24).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(11.5F, -16.0F, -1.8F, -0.2985F, 0.0F, 0.3948F));
		head.addOrReplaceChild("hornco_1_l_r1", CubeListBuilder.create().texOffs(4, 21).mirror().addBox(-0.5F, -1.75F, -0.5F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(9.9F, -14.0F, -2.55F, -0.2519F, 0.0F, 0.942F));
		head.addOrReplaceChild("hornco_0_l_r1", CubeListBuilder.create().texOffs(0, 21).mirror().addBox(-0.5F, -1.75F, -0.5F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(8.0F, -12.1F, -2.75F, 0.1098F, 0.0F, 0.6288F));
		head.addOrReplaceChild("horn_6_l_r1", CubeListBuilder.create().texOffs(99, 23).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(8.0F, -23.7F, 0.05F, 0.06F, 0.5624F, 0.4502F));
		head.addOrReplaceChild("horn_5_l_r1", CubeListBuilder.create().texOffs(19, 20).mirror().addBox(-1.0F, -1.25F, -1.0F, 2.0F, 2.5F, 2.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(7.7F, -21.7F, 0.15F, 0.0552F, 0.6099F, -0.059F));
		head.addOrReplaceChild("horn_4_l_r1", CubeListBuilder.create().texOffs(79, 17).mirror().addBox(-1.25F, -1.75F, -1.25F, 2.5F, 3.5F, 2.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(8.35F, -19.3F, 0.2F, 0.0F, 0.5726F, -0.4002F));
		head.addOrReplaceChild("horn_3_l_r1", CubeListBuilder.create().texOffs(21, 13).mirror().addBox(-1.5F, -2.0F, -1.5F, 3.0F, 4.0F, 3.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(9.4F, -16.5F, 0.15F, -0.0379F, 0.5829F, -0.3426F));
		head.addOrReplaceChild("horn_2_l_r1", CubeListBuilder.create().texOffs(109, 9).mirror().addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(9.65F, -13.4F, 0.05F, -0.0376F, 0.6065F, 0.1336F));
		head.addOrReplaceChild("horn_1_l_r1", CubeListBuilder.create().texOffs(106, 0).mirror().addBox(-2.0F, -2.5F, -2.0F, 4.0F, 5.0F, 4.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(8.3F, -10.5F, 0.0F, 0.0F, 0.4908F, 0.7023F));
		head.addOrReplaceChild("horn_0_l_r1", CubeListBuilder.create().texOffs(90, 0).mirror().addBox(-2.0F, -2.25F, -2.0F, 4.0F, 4.5F, 4.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.6F, -8.7F, 0.0F, 0.0F, 0.2058F, 1.2679F));
		head.addOrReplaceChild("flap_e_l_r1", CubeListBuilder.create().texOffs(8, 29).mirror().addBox(-1.75F, -0.25F, -0.75F, 3.5F, 0.5F, 1.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(6.544F, 1.824F, 5.544F, 0.4986F, 0.9188F, 0.1004F));
		head.addOrReplaceChild("flap_l_r1", CubeListBuilder.create().texOffs(47, 13).mirror().addBox(-1.5F, -2.5F, -0.5F, 3.0F, 5.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(5.9F, -0.2F, 4.9F, 0.4986F, 0.9188F, 0.1004F));
		head.addOrReplaceChild("ear_co_t2_l_r1", CubeListBuilder.create().texOffs(98, 27).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(11.2F, -7.2F, 6.2F, -0.1937F, 0.0F, 1.3734F));
		head.addOrReplaceChild("ear_co_t1_l_r1", CubeListBuilder.create().texOffs(95, 23).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(9.7F, -5.3F, 5.9F, -0.4133F, 0.0F, 1.837F));
		head.addOrReplaceChild("ear_co_t0_l_r1", CubeListBuilder.create().texOffs(91, 23).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(7.5F, -5.6F, 3.7F, -0.2798F, 0.0F, 0.2915F));
		head.addOrReplaceChild("ear_co_3_l_r1", CubeListBuilder.create().texOffs(87, 23).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(10.7F, -7.9F, 6.1F, -0.0968F, 0.0F, 0.5071F));
		head.addOrReplaceChild("ear_co_2_l_r1", CubeListBuilder.create().texOffs(83, 23).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(9.4F, -6.3F, 5.7F, -0.2751F, 0.0F, 0.852F));
		head.addOrReplaceChild("ear_co_1_l_r1", CubeListBuilder.create().texOffs(79, 23).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(7.9F, -5.1F, 4.4F, -0.8604F, 0.0F, 0.9505F));
		head.addOrReplaceChild("ear_co_0_l_r1", CubeListBuilder.create().texOffs(97, 17).mirror().addBox(-0.75F, -2.0F, -0.75F, 1.5F, 4.0F, 1.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(6.7F, -4.1F, 2.0F, -1.1031F, 0.0F, 0.7854F));
		head.addOrReplaceChild("ear_1_l_r1", CubeListBuilder.create().texOffs(59, 18).mirror().addBox(-1.75F, -0.5F, -1.75F, 3.5F, 1.0F, 3.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(6.0F, -3.4F, -0.6F, 0.0F, -0.7854F, -1.5708F));
		head.addOrReplaceChild("ear_0_l_r1", CubeListBuilder.create().texOffs(103, 17).mirror().addBox(-1.75F, -0.5F, -1.75F, 3.5F, 1.0F, 3.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(6.0F, -3.4F, -0.6F, 0.0F, 0.0F, -1.5708F));
		head.addOrReplaceChild("cr_o2_r1", CubeListBuilder.create().texOffs(126, 25).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.2F, -11.0F, -6.15F, -3.0831F, 0.0F, 2.7828F));
		head.addOrReplaceChild("cr_o1_r1", CubeListBuilder.create().texOffs(12, 25).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.1F, -9.4F, -6.2F, -3.1416F, 0.0F, -2.9442F));
		head.addOrReplaceChild("cr_o0_r1", CubeListBuilder.create().texOffs(8, 25).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.65F, -7.5F, -6.1F, 3.0635F, 0.0F, 2.6079F));
		head.addOrReplaceChild("fin_3_r1", CubeListBuilder.create().texOffs(53, 24).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-12.1F, -13.0F, 3.5F, 0.1157F, -0.5987F, 0.2261F));
		head.addOrReplaceChild("fin_2_r1", CubeListBuilder.create().texOffs(117, 17).addBox(-0.75F, -1.75F, -0.75F, 1.5F, 3.5F, 1.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-11.9F, -10.6F, 3.7F, 0.0801F, -0.5752F, -0.3866F));
		head.addOrReplaceChild("fin_1_r1", CubeListBuilder.create().texOffs(89, 17).addBox(-1.0F, -2.0F, -1.0F, 2.0F, 4.0F, 2.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-10.1F, -8.3F, 3.7F, -0.0684F, -0.392F, -0.9391F));
		head.addOrReplaceChild("fin_0_r1", CubeListBuilder.create().texOffs(79, 10).addBox(-1.0F, -2.25F, -1.0F, 2.0F, 4.5F, 2.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-7.0F, -7.2F, 3.2F, -0.2183F, -0.0911F, -1.44F));
		head.addOrReplaceChild("hornco_t1_r1", CubeListBuilder.create().texOffs(44, 28).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-12.8F, -17.8F, -1.4F, 0.0F, 0.0F, -0.9273F));
		head.addOrReplaceChild("hornco_t0_r1", CubeListBuilder.create().texOffs(49, 24).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-8.2F, -14.1F, -3.1F, 0.1828F, 0.0F, 0.588F));
		head.addOrReplaceChild("hornco_3_r1", CubeListBuilder.create().texOffs(126, 22).addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-11.8F, -18.3F, -1.2F, -0.177F, 0.0F, 0.1799F));
		head.addOrReplaceChild("hornco_2_r1", CubeListBuilder.create().texOffs(45, 24).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-11.5F, -16.0F, -1.8F, -0.2985F, 0.0F, -0.3948F));
		head.addOrReplaceChild("hornco_1_r1", CubeListBuilder.create().texOffs(4, 21).addBox(-0.5F, -1.75F, -0.5F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-9.9F, -14.0F, -2.55F, -0.2519F, 0.0F, -0.942F));
		head.addOrReplaceChild("hornco_0_r1", CubeListBuilder.create().texOffs(0, 21).addBox(-0.5F, -1.75F, -0.5F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-8.0F, -12.1F, -2.75F, 0.1098F, 0.0F, -0.6288F));
		head.addOrReplaceChild("horn_6_r1", CubeListBuilder.create().texOffs(99, 23).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-8.0F, -23.7F, 0.05F, 0.06F, -0.5624F, -0.4502F));
		head.addOrReplaceChild("horn_5_r1", CubeListBuilder.create().texOffs(19, 20).addBox(-1.0F, -1.25F, -1.0F, 2.0F, 2.5F, 2.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-7.7F, -21.7F, 0.15F, 0.0552F, -0.6099F, 0.059F));
		head.addOrReplaceChild("horn_4_r1", CubeListBuilder.create().texOffs(79, 17).addBox(-1.25F, -1.75F, -1.25F, 2.5F, 3.5F, 2.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-8.35F, -19.3F, 0.2F, 0.0F, -0.5726F, 0.4002F));
		head.addOrReplaceChild("horn_3_r1", CubeListBuilder.create().texOffs(21, 13).addBox(-1.5F, -2.0F, -1.5F, 3.0F, 4.0F, 3.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-9.4F, -16.5F, 0.15F, -0.0379F, -0.5829F, 0.3426F));
		head.addOrReplaceChild("horn_2_r1", CubeListBuilder.create().texOffs(109, 9).addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-9.65F, -13.4F, 0.05F, -0.0376F, -0.6065F, -0.1336F));
		head.addOrReplaceChild("horn_1_r1", CubeListBuilder.create().texOffs(106, 0).addBox(-2.0F, -2.5F, -2.0F, 4.0F, 5.0F, 4.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-8.3F, -10.5F, 0.0F, 0.0F, -0.4908F, -0.7023F));
		head.addOrReplaceChild("horn_0_r1", CubeListBuilder.create().texOffs(90, 0).addBox(-2.0F, -2.25F, -2.0F, 4.0F, 4.5F, 4.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.6F, -8.7F, 0.0F, 0.0F, -0.2058F, -1.2679F));
		head.addOrReplaceChild("flap_e_r1", CubeListBuilder.create().texOffs(8, 29).addBox(-1.75F, -0.25F, -0.75F, 3.5F, 0.5F, 1.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-6.544F, 1.824F, 5.544F, 0.4986F, -0.9188F, -0.1004F));
		head.addOrReplaceChild("flap_r1", CubeListBuilder.create().texOffs(47, 13).addBox(-1.5F, -2.5F, -0.5F, 3.0F, 5.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-5.9F, -0.2F, 4.9F, 0.4986F, -0.9188F, -0.1004F));
		head.addOrReplaceChild("ear_co_t2_r1", CubeListBuilder.create().texOffs(98, 27).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-11.2F, -7.2F, 6.2F, -0.1937F, 0.0F, -1.3734F));
		head.addOrReplaceChild("ear_co_t1_r1", CubeListBuilder.create().texOffs(95, 23).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-9.7F, -5.3F, 5.9F, -0.4133F, 0.0F, -1.837F));
		head.addOrReplaceChild("ear_co_t0_r1", CubeListBuilder.create().texOffs(91, 23).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-7.5F, -5.6F, 3.7F, -0.2798F, 0.0F, -0.2915F));
		head.addOrReplaceChild("ear_co_3_r1", CubeListBuilder.create().texOffs(87, 23).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-10.7F, -7.9F, 6.1F, -0.0968F, 0.0F, -0.5071F));
		head.addOrReplaceChild("ear_co_2_r1", CubeListBuilder.create().texOffs(83, 23).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-9.4F, -6.3F, 5.7F, -0.2751F, 0.0F, -0.852F));
		head.addOrReplaceChild("ear_co_1_r1", CubeListBuilder.create().texOffs(79, 23).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-7.9F, -5.1F, 4.4F, -0.8604F, 0.0F, -0.9505F));
		head.addOrReplaceChild("ear_co_0_r1", CubeListBuilder.create().texOffs(97, 17).addBox(-0.75F, -2.0F, -0.75F, 1.5F, 4.0F, 1.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-6.7F, -4.1F, 2.0F, -1.1031F, 0.0F, -0.7854F));
		head.addOrReplaceChild("ear_1_r1", CubeListBuilder.create().texOffs(59, 18).addBox(-1.75F, -0.5F, -1.75F, 3.5F, 1.0F, 3.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-6.0F, -3.4F, -0.6F, 0.0F, 0.7854F, 1.5708F));
	}

	private static void head_1(PartDefinition head) {
		head.addOrReplaceChild("ear_0_r1", CubeListBuilder.create().texOffs(103, 17).addBox(-1.75F, -0.5F, -1.75F, 3.5F, 1.0F, 3.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.0F, -3.4F, -0.6F, 0.0F, 0.0F, 1.5708F));
	}

	private static void right_drops_0(PartDefinition right_drops) {
		right_drops.addOrReplaceChild("rd_c_r1", CubeListBuilder.create().texOffs(18, 29).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.6F, -1.8F, -5.6F, -0.6109F, -0.7854F, 0.0F));
		right_drops.addOrReplaceChild("rd_b_90_r1", CubeListBuilder.create().texOffs(4, 26).addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-1.2F, 1.4F, 6.4F, 0.0F, -2.3562F, 0.0F));
		right_drops.addOrReplaceChild("rd_b_0_r1", CubeListBuilder.create().texOffs(4, 26).addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.2F, 1.4F, 6.4F, 0.0F, -0.7854F, 0.0F));
		right_drops.addOrReplaceChild("rd_a_90_r1", CubeListBuilder.create().texOffs(121, 22).addBox(-1.0F, -1.5F, -0.1F, 2.0F, 3.0F, 0.2F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.2F, 0.6F, -5.8F, 0.0F, -2.3562F, 0.0F));
		right_drops.addOrReplaceChild("rd_a_0_r1", CubeListBuilder.create().texOffs(121, 22).addBox(-1.0F, -1.5F, -0.1F, 2.0F, 3.0F, 0.2F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.2F, 0.6F, -5.8F, 0.0F, -0.7854F, 0.0F));
	}

	private static void left_drops_0(PartDefinition left_drops) {
		left_drops.addOrReplaceChild("rd_c_l_r1", CubeListBuilder.create().texOffs(18, 29).mirror().addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.6F, -1.8F, -5.6F, -0.6109F, 0.7854F, 0.0F));
		left_drops.addOrReplaceChild("rd_b_90_l_r1", CubeListBuilder.create().texOffs(4, 26).mirror().addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(1.2F, 1.4F, 6.4F, 0.0F, 2.3562F, 0.0F));
		left_drops.addOrReplaceChild("rd_b_0_l_r1", CubeListBuilder.create().texOffs(4, 26).mirror().addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(1.2F, 1.4F, 6.4F, 0.0F, 0.7854F, 0.0F));
		left_drops.addOrReplaceChild("rd_a_90_l_r1", CubeListBuilder.create().texOffs(121, 22).mirror().addBox(-1.0F, -1.5F, -0.1F, 2.0F, 3.0F, 0.2F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.2F, 0.6F, -5.8F, 0.0F, 2.3562F, 0.0F));
		left_drops.addOrReplaceChild("rd_a_0_l_r1", CubeListBuilder.create().texOffs(121, 22).mirror().addBox(-1.0F, -1.5F, -0.1F, 2.0F, 3.0F, 0.2F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.2F, 0.6F, -5.8F, 0.0F, 0.7854F, 0.0F));
	}

	private static void orb_small_0(PartDefinition orb_small) {
		orb_small.addOrReplaceChild("orbs_2_r1", CubeListBuilder.create().texOffs(30, 29).addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(1.4F, -2.0F, -0.2F, -0.6109F, -0.7854F, 0.0F));
		orb_small.addOrReplaceChild("orbs_1_r1", CubeListBuilder.create().texOffs(22, 29).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(1.9F, 1.5F, -0.2F, -0.6109F, -0.7854F, 0.0F));
		orb_small.addOrReplaceChild("orbs_0_r1", CubeListBuilder.create().texOffs(18, 29).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.4F, 0.7F, -0.2F, -0.6109F, -0.7854F, 0.0F));
	}
}
