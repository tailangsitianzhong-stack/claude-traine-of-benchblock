import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 紫電の雷晶シリーズ: chestplate。形は thunder_crystal_chestplate.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class ThunderCrystalChestplateModel {
	private ThunderCrystalChestplateModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(55, 46).addBox(-5.8F, 8.3F, -4.25F, 1.0F, 1.0F, 7.5F, new CubeDeformation(0.02F)) .texOffs(59, 36).addBox(-5.4F, 10.75F, -4.45F, 3.0F, 1.5F, 8.5F, new CubeDeformation(0.04F)) .texOffs(55, 46).mirror().addBox(4.8F, 8.3F, -4.25F, 1.0F, 1.0F, 7.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(59, 36).mirror().addBox(2.4F, 10.75F, -4.45F, 3.0F, 1.5F, 8.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(0, 0).addBox(-4.0F, 0.0F, -2.0F, 8.0F, 12.0F, 4.0F, new CubeDeformation(0.27F)) .texOffs(58, 0).addBox(-5.0F, 1.1F, -3.7F, 10.0F, 7.0F, 7.0F, new CubeDeformation(0.06F)) .texOffs(59, 26).addBox(-4.5F, 7.9F, -3.4F, 9.0F, 3.0F, 6.5F, new CubeDeformation(0.0F)) .texOffs(0, 16).addBox(-5.0F, -0.4F, -4.5F, 10.0F, 2.0F, 9.0F, new CubeDeformation(0.02F)) .texOffs(53, 55).addBox(-2.0F, 8.4F, -4.775F, 4.0F, 5.0F, 1.5F, new CubeDeformation(0.02F)) .texOffs(72, 62).addBox(-5.25F, 0.6F, 3.2F, 10.5F, 2.0F, 1.5F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition core = body.addOrReplaceChild("core", CubeListBuilder.create().texOffs(12, 55).addBox(-3.0F, -2.0F, -1.5F, 6.0F, 4.0F, 3.0F, new CubeDeformation(0.04F)) .texOffs(114, 35).addBox(-2.0F, -3.0F, -1.5F, 4.0F, 6.0F, 3.0F, new CubeDeformation(0.06F)) .texOffs(32, 37).addBox(-2.5F, -2.5F, -1.75F, 5.0F, 5.0F, 3.5F, new CubeDeformation(0.0F)) .texOffs(106, 54).addBox(-1.75F, -1.75F, -2.25F, 3.5F, 3.5F, 4.5F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 5.6F, -4.6F));
		PartDefinition cape = body.addOrReplaceChild("cape", CubeListBuilder.create(), PartPose.offset(0.0F, 12.0F, 4.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create().texOffs(24, 0).addBox(-3.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.25F)) .texOffs(40, 0).addBox(-1.7F, -5.1F, -4.0F, 1.0F, 7.0F, 8.0F, new CubeDeformation(0.04F)) .texOffs(38, 26).addBox(-1.95F, -5.25F, -4.5F, 1.5F, 1.5F, 9.0F, new CubeDeformation(0.06F)) .texOffs(96, 24).addBox(-7.05F, 1.6F, -4.75F, 5.5F, 1.5F, 9.5F, new CubeDeformation(0.0F)) .texOffs(32, 46).addBox(-5.9F, 2.75F, -3.75F, 4.0F, 1.5F, 7.5F, new CubeDeformation(0.02F)) .texOffs(0, 27).addBox(-6.35F, 4.05F, -4.25F, 4.5F, 1.5F, 8.5F, new CubeDeformation(0.04F)) .texOffs(103, 62).addBox(-2.3F, 0.15F, -5.5F, 2.0F, 2.5F, 1.5F, new CubeDeformation(0.06F)) .texOffs(104, 66).addBox(-1.8F, 0.9F, -5.85F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(90, 35).addBox(-6.1F, -1.2F, -3.5F, 4.5F, 3.0F, 7.0F, new CubeDeformation(0.02F)) .texOffs(72, 54).addBox(-3.0F, 6.45F, -2.0F, 4.0F, 3.5F, 4.0F, new CubeDeformation(0.5F)) .texOffs(30, 55).addBox(-3.9F, 6.1F, -3.0F, 5.5F, 1.0F, 6.0F, new CubeDeformation(0.04F)) .texOffs(54, 62).addBox(-4.0F, 6.85F, -1.5F, 1.0F, 2.5F, 3.0F, new CubeDeformation(0.06F)) .texOffs(12, 62).addBox(-3.85F, 9.55F, -2.75F, 5.5F, 1.0F, 5.5F, new CubeDeformation(0.0F)), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create().texOffs(24, 0).mirror().addBox(-1.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.26F)).mirror(false) .texOffs(40, 0).mirror().addBox(0.7F, -5.1F, -4.0F, 1.0F, 7.0F, 8.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(38, 26).mirror().addBox(0.45F, -5.25F, -4.5F, 1.5F, 1.5F, 9.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(96, 24).mirror().addBox(1.55F, 1.6F, -4.75F, 5.5F, 1.5F, 9.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(32, 46).mirror().addBox(1.9F, 2.75F, -3.75F, 4.0F, 1.5F, 7.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(0, 27).mirror().addBox(1.85F, 4.05F, -4.25F, 4.5F, 1.5F, 8.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(103, 62).mirror().addBox(0.3F, 0.15F, -5.5F, 2.0F, 2.5F, 1.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(104, 66).mirror().addBox(0.8F, 0.9F, -5.85F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(90, 35).mirror().addBox(1.6F, -1.2F, -3.5F, 4.5F, 3.0F, 7.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(72, 54).mirror().addBox(-1.0F, 6.45F, -2.0F, 4.0F, 3.5F, 4.0F, new CubeDeformation(0.51F)).mirror(false) .texOffs(30, 55).mirror().addBox(-1.6F, 6.1F, -3.0F, 5.5F, 1.0F, 6.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(54, 62).mirror().addBox(3.0F, 6.85F, -1.5F, 1.0F, 2.5F, 3.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(12, 62).mirror().addBox(-1.65F, 9.55F, -2.75F, 5.5F, 1.0F, 5.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		body_0(body);
		cape_0(cape);
		right_arm_0(right_arm);
		left_arm_0(left_arm);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("body").getChild("core");
		p.xScale = p.yScale = p.zScale = 1 + .05F * w(s, 4, 0) + .03F * w(s, 10, 0);
		p = root.getChild("body").getChild("cape");
		p.xRot += rad(2.5F - 2.5F * w(s, 2, 0)) + .8F * Math.max(0, Math.max(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("yoke_g_r1", CubeListBuilder.create().texOffs(100, 66).addBox(-0.75F, -0.75F, -0.25F, 1.5F, 1.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(96, 62).addBox(-1.25F, -1.25F, -1.05F, 2.5F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 2.2F, 5.45F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("cape_u_r1", CubeListBuilder.create().texOffs(96, 13).addBox(-5.0F, -5.25F, -0.25F, 10.0F, 10.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 6.8F, 4.075F, 0.072F, 0.0F, 0.0F));
		body.addOrReplaceChild("stub_3_r1", CubeListBuilder.create().texOffs(116, 66).addBox(-0.5F, -0.75F, -0.25F, 1.0F, 1.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(2.2274F, 3.3726F, -5.6F, 2.415F, 0.0F, 0.7854F));
		body.addOrReplaceChild("stub_2_r1", CubeListBuilder.create().texOffs(113, 66).addBox(-0.5F, -0.75F, -0.25F, 1.0F, 1.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(2.2274F, 7.8274F, -5.6F, 2.415F, 0.0F, 2.3562F));
		body.addOrReplaceChild("stub_1_r1", CubeListBuilder.create().texOffs(110, 66).addBox(-0.5F, -0.75F, -0.25F, 1.0F, 1.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.2274F, 7.8274F, -5.6F, 2.415F, 0.0F, -2.3562F));
		body.addOrReplaceChild("stub_0_r1", CubeListBuilder.create().texOffs(107, 66).addBox(-0.5F, -0.75F, -0.25F, 1.0F, 1.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.2274F, 3.3726F, -5.6F, 2.415F, 0.0F, -0.7854F));
		body.addOrReplaceChild("bar_h_r1", CubeListBuilder.create().texOffs(125, 59).addBox(-0.5F, -2.25F, -0.25F, 1.0F, 4.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 5.6F, -7.05F, -3.1416F, 0.0F, 1.5708F));
		body.addOrReplaceChild("bar_hb_r1", CubeListBuilder.create().texOffs(93, 66).addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(2.8F, 5.6F, -5.95F, 2.2707F, 0.0F, 1.5708F));
		body.addOrReplaceChild("bar_ha_r1", CubeListBuilder.create().texOffs(90, 66).addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.8F, 5.6F, -5.95F, 2.2707F, 0.0F, -1.5708F));
		body.addOrReplaceChild("bar_v_r1", CubeListBuilder.create().texOffs(122, 59).addBox(-0.5F, -2.25F, -0.25F, 1.0F, 4.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 5.6F, -7.17F, -3.1416F, 0.0F, 3.1416F));
		body.addOrReplaceChild("bar_vb_r1", CubeListBuilder.create().texOffs(87, 66).addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 8.4F, -6.07F, 2.2707F, 0.0F, 3.1416F));
		body.addOrReplaceChild("bar_va_r1", CubeListBuilder.create().texOffs(84, 66).addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 2.8F, -6.07F, 2.2707F, 0.0F, 0.0F));
		body.addOrReplaceChild("cage_2_r1", CubeListBuilder.create().texOffs(0, 46).addBox(-4.0F, -0.5F, -4.0F, 8.0F, 1.0F, 8.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 5.6F, -4.6F, -1.5708F, 0.0F, -1.0472F));
		body.addOrReplaceChild("cage_1_r1", CubeListBuilder.create().texOffs(82, 45).addBox(-4.0F, -0.5F, -4.0F, 8.0F, 1.0F, 8.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 5.6F, -4.6F, -1.5708F, 0.0F, -0.5236F));
		body.addOrReplaceChild("cage_0_r1", CubeListBuilder.create().texOffs(0, 37).addBox(-4.0F, -0.5F, -4.0F, 8.0F, 1.0F, 8.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 5.6F, -4.6F, -1.5708F, 0.0F, 0.0F));
		body.addOrReplaceChild("collar_w_r1", CubeListBuilder.create().texOffs(115, 62).addBox(-0.75F, -1.25F, -0.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.85F, 1.1F, -4.575F, 2.966F, 0.0F, -1.0391F));
		body.addOrReplaceChild("collar_v_r1", CubeListBuilder.create().texOffs(110, 62).addBox(-0.75F, -1.25F, -0.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.85F, 1.1F, -4.55F, 2.9906F, 0.0F, 1.0391F));
		body.addOrReplaceChild("collar_1_r1", CubeListBuilder.create().texOffs(58, 14).addBox(-4.75F, -1.0F, -4.75F, 9.5F, 2.0F, 9.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 0.6F, 0.0F, 0.0F, 0.7854F, 0.0F));
		body.addOrReplaceChild("pend_d_l_r1", CubeListBuilder.create().texOffs(122, 54).mirror().addBox(-0.5F, -1.75F, -0.5F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.15F, 13.35F, -4.9F, -3.1416F, 0.0F, 0.9929F));
		body.addOrReplaceChild("pend_s_l_r1", CubeListBuilder.create().texOffs(124, 64).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.1F, 11.5F, -4.9F, -3.1416F, 0.0F, -3.1416F));
		body.addOrReplaceChild("vee_o_l_r1", CubeListBuilder.create().texOffs(120, 64).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.5F, 9.45F, -4.3F, -2.9634F, 0.0F, -2.1963F));
		body.addOrReplaceChild("vee_i_l_r1", CubeListBuilder.create().texOffs(8, 63).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.9F, 9.45F, -4.4F, 3.0373F, 0.0F, -0.8224F));
		body.addOrReplaceChild("strap_2_l_r1", CubeListBuilder.create().texOffs(4, 63).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.6F, 3.95F, -4.35F, -3.0862F, 0.0F, -0.3393F));
		body.addOrReplaceChild("strap_1_l_r1", CubeListBuilder.create().texOffs(96, 66).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.8F, 2.6F, -4.3F, 3.0011F, 0.0F, 0.7854F));
		body.addOrReplaceChild("strap_0_l_r1", CubeListBuilder.create().texOffs(0, 63).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.95F, 1.25F, -4.05F, 2.9798F, 0.0F, -0.3906F));
		body.addOrReplaceChild("pend_d_r1", CubeListBuilder.create().texOffs(122, 54).addBox(-0.5F, -1.75F, -0.5F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.15F, 13.35F, -4.9F, -3.1416F, 0.0F, -0.9929F));
		body.addOrReplaceChild("pend_s_r1", CubeListBuilder.create().texOffs(124, 64).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.1F, 11.5F, -4.9F, -3.1416F, 0.0F, 3.1416F));
		body.addOrReplaceChild("vee_o_r1", CubeListBuilder.create().texOffs(120, 64).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.5F, 9.45F, -4.3F, -2.9634F, 0.0F, 2.1963F));
		body.addOrReplaceChild("vee_i_r1", CubeListBuilder.create().texOffs(8, 63).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.9F, 9.45F, -4.4F, 3.0373F, 0.0F, 0.8224F));
		body.addOrReplaceChild("strap_2_r1", CubeListBuilder.create().texOffs(4, 63).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.6F, 3.95F, -4.35F, -3.0862F, 0.0F, 0.3393F));
		body.addOrReplaceChild("strap_1_r1", CubeListBuilder.create().texOffs(96, 66).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.8F, 2.6F, -4.3F, 3.0011F, 0.0F, -0.7854F));
		body.addOrReplaceChild("strap_0_r1", CubeListBuilder.create().texOffs(0, 63).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.95F, 1.25F, -4.05F, 2.9798F, 0.0F, 0.3906F));
	}

	private static void cape_0(PartDefinition cape) {
		cape.addOrReplaceChild("cape_r1", CubeListBuilder.create().texOffs(92, 0).addBox(-5.0F, -0.5F, -0.2F, 10.0F, 12.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.5F, 0.2094F, 0.0F, 0.0F));
	}

	private static void right_arm_0(PartDefinition right_arm) {
		right_arm.addOrReplaceChild("back_1_r1", CubeListBuilder.create().texOffs(80, 66).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.4F, -5.2F, 4.1F, -0.2329F, 0.0F, -0.3217F));
		right_arm.addOrReplaceChild("back_0_r1", CubeListBuilder.create().texOffs(64, 61).addBox(-1.0F, -1.75F, -1.0F, 2.0F, 3.5F, 2.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.3F, -3.0F, 3.2F, -0.4569F, 0.0F, -0.6107F));
		right_arm.addOrReplaceChild("low_2_r1", CubeListBuilder.create().texOffs(76, 66).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-9.8F, -3.5F, -1.45F, 0.0507F, 0.0F, -0.4182F));
		right_arm.addOrReplaceChild("low_1_r1", CubeListBuilder.create().texOffs(122, 49).addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-8.6F, -1.7F, -1.3F, 0.0829F, 0.0F, -0.7266F));
		right_arm.addOrReplaceChild("low_0_r1", CubeListBuilder.create().texOffs(64, 55).addBox(-1.0F, -1.75F, -1.0F, 2.0F, 3.5F, 2.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.6F, -0.2F, -1.1F, 0.0744F, 0.0F, -1.1071F));
		right_arm.addOrReplaceChild("big_4_r1", CubeListBuilder.create().texOffs(72, 66).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-8.95F, -11.1F, 0.0F, 0.0F, 0.0F, -0.2709F));
		right_arm.addOrReplaceChild("big_3_r1", CubeListBuilder.create().texOffs(122, 44).addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-8.35F, -9.2F, 0.05F, 0.0472F, 0.0F, -0.3367F));
		right_arm.addOrReplaceChild("big_2_r1", CubeListBuilder.create().texOffs(34, 62).addBox(-1.25F, -2.0F, -1.25F, 2.5F, 4.0F, 2.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-7.45F, -6.9F, 0.2F, 0.0707F, 0.0F, -0.4002F));
		right_arm.addOrReplaceChild("big_1_r1", CubeListBuilder.create().texOffs(44, 62).addBox(-1.25F, -1.5F, -1.25F, 2.5F, 3.0F, 2.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.95F, -5.5F, 0.35F, 0.0523F, 0.0F, -1.4659F));
		right_arm.addOrReplaceChild("big_0_r1", CubeListBuilder.create().texOffs(0, 55).addBox(-1.5F, -2.25F, -1.5F, 3.0F, 4.5F, 3.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.1F, -3.9F, 0.4F, 0.0F, 0.0F, -0.5404F));
		right_arm.addOrReplaceChild("mass_t_r1", CubeListBuilder.create().texOffs(88, 54).addBox(-1.75F, -1.25F, -2.75F, 3.5F, 2.5F, 5.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.7F, -1.9F, 0.0F, 0.0F, 0.0F, -0.2443F));
	}

	private static void left_arm_0(PartDefinition left_arm) {
		left_arm.addOrReplaceChild("back_1_l_r1", CubeListBuilder.create().texOffs(80, 66).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.4F, -5.2F, 4.1F, -0.2329F, 0.0F, 0.3217F));
		left_arm.addOrReplaceChild("back_0_l_r1", CubeListBuilder.create().texOffs(64, 61).mirror().addBox(-1.0F, -1.75F, -1.0F, 2.0F, 3.5F, 2.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.3F, -3.0F, 3.2F, -0.4569F, 0.0F, 0.6107F));
		left_arm.addOrReplaceChild("low_2_l_r1", CubeListBuilder.create().texOffs(76, 66).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(9.8F, -3.5F, -1.45F, 0.0507F, 0.0F, 0.4182F));
		left_arm.addOrReplaceChild("low_1_l_r1", CubeListBuilder.create().texOffs(122, 49).mirror().addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(8.6F, -1.7F, -1.3F, 0.0829F, 0.0F, 0.7266F));
		left_arm.addOrReplaceChild("low_0_l_r1", CubeListBuilder.create().texOffs(64, 55).mirror().addBox(-1.0F, -1.75F, -1.0F, 2.0F, 3.5F, 2.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(6.6F, -0.2F, -1.1F, 0.0744F, 0.0F, 1.1071F));
		left_arm.addOrReplaceChild("big_4_l_r1", CubeListBuilder.create().texOffs(72, 66).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(8.95F, -11.1F, 0.0F, 0.0F, 0.0F, 0.2709F));
		left_arm.addOrReplaceChild("big_3_l_r1", CubeListBuilder.create().texOffs(122, 44).mirror().addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(8.35F, -9.2F, 0.05F, 0.0472F, 0.0F, 0.3367F));
		left_arm.addOrReplaceChild("big_2_l_r1", CubeListBuilder.create().texOffs(34, 62).mirror().addBox(-1.25F, -2.0F, -1.25F, 2.5F, 4.0F, 2.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(7.45F, -6.9F, 0.2F, 0.0707F, 0.0F, 0.4002F));
		left_arm.addOrReplaceChild("big_1_l_r1", CubeListBuilder.create().texOffs(44, 62).mirror().addBox(-1.25F, -1.5F, -1.25F, 2.5F, 3.0F, 2.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.95F, -5.5F, 0.35F, 0.0523F, 0.0F, 1.4659F));
		left_arm.addOrReplaceChild("big_0_l_r1", CubeListBuilder.create().texOffs(0, 55).mirror().addBox(-1.5F, -2.25F, -1.5F, 3.0F, 4.5F, 3.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.1F, -3.9F, 0.4F, 0.0F, 0.0F, 0.5404F));
		left_arm.addOrReplaceChild("mass_t_l_r1", CubeListBuilder.create().texOffs(88, 54).mirror().addBox(-1.75F, -1.25F, -2.75F, 3.5F, 2.5F, 5.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.7F, -1.9F, 0.0F, 0.0F, 0.0F, 0.2443F));
	}
}
