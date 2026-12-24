import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 紫電の雷晶シリーズ: helmet。形は thunder_crystal_helmet.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class ThunderCrystalHelmetModel {
	private ThunderCrystalHelmetModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create().texOffs(0, 0).addBox(-5.5F, -7.05F, -4.55F, 1.0F, 6.5F, 9.5F, new CubeDeformation(0.0F)) .texOffs(14, 23).addBox(-6.15F, -7.5F, -5.35F, 1.5F, 3.0F, 3.5F, new CubeDeformation(0.02F)) .texOffs(96, 27).addBox(-5.55F, -2.5F, -5.8F, 2.5F, 3.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(91, 27).addBox(-3.2F, -2.15F, -6.3F, 1.0F, 3.5F, 1.5F, new CubeDeformation(0.04F)) .texOffs(33, 30).addBox(-2.9F, -0.3F, -6.7F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(53, 33).addBox(-3.8F, 0.8F, -6.3F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(81, 32).addBox(-5.65F, -0.7F, -6.15F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(24, 23).addBox(-5.7F, -0.65F, -4.9F, 1.0F, 1.0F, 6.0F, new CubeDeformation(0.04F)) .texOffs(117, 24).addBox(-6.3F, -4.65F, -3.1F, 1.0F, 2.5F, 3.0F, new CubeDeformation(0.0F)) .texOffs(0, 0).mirror().addBox(4.5F, -7.05F, -4.55F, 1.0F, 6.5F, 9.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(14, 23).mirror().addBox(4.65F, -7.5F, -5.35F, 1.5F, 3.0F, 3.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(96, 27).mirror().addBox(3.05F, -2.5F, -5.8F, 2.5F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(91, 27).mirror().addBox(2.2F, -2.15F, -6.3F, 1.0F, 3.5F, 1.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(33, 30).mirror().addBox(1.9F, -0.3F, -6.7F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(53, 33).mirror().addBox(2.8F, 0.8F, -6.3F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(81, 32).mirror().addBox(4.65F, -0.7F, -6.15F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(24, 23).mirror().addBox(4.7F, -0.65F, -4.9F, 1.0F, 1.0F, 6.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(117, 24).mirror().addBox(5.3F, -4.65F, -3.1F, 1.0F, 2.5F, 3.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(58, 19).addBox(-4.5F, -5.55F, -5.1F, 9.0F, 6.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(16, 30).addBox(-0.75F, -5.15F, -6.3F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(21, 0).addBox(-4.75F, -8.8F, -4.8F, 9.5F, 3.0F, 10.0F, new CubeDeformation(0.04F)) .texOffs(21, 13).addBox(-3.5F, -10.15F, -4.05F, 7.0F, 1.5F, 8.5F, new CubeDeformation(0.06F)) .texOffs(77, 20).addBox(-4.5F, -6.3F, 4.6F, 9.0F, 6.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(59, 32).addBox(-4.75F, -0.5F, 4.6F, 9.5F, 1.0F, 1.5F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arc = head.addOrReplaceChild("right_arc", CubeListBuilder.create().texOffs(83, 0).addBox(-3.5F, -1.25F, -3.5F, 7.0F, 2.5F, 7.0F, new CubeDeformation(0.0F)), PartPose.offset(-7.6F, -16.4F, 0.3F));
		PartDefinition left_arc = head.addOrReplaceChild("left_arc", CubeListBuilder.create().texOffs(83, 0).mirror().addBox(-3.5F, -1.25F, -3.5F, 7.0F, 2.5F, 7.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offset(7.6F, -16.4F, 0.3F));
		PartDefinition gem = head.addOrReplaceChild("gem", CubeListBuilder.create().texOffs(57, 26).addBox(-1.25F, -2.0F, -0.6F, 2.5F, 4.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, -6.4F, -7.2F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		head_0(head);
		right_arc_0(right_arc);
		left_arc_0(left_arc);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("head").getChild("gem");
		p.xScale = p.yScale = p.zScale = 1 + .1F * w(s, 4, 0);
		p = root.getChild("head").getChild("right_arc");
		p.yRot += -rad(120 * s);
		p.y += -1.5F * w(s, 2, 0);
		p = root.getChild("head").getChild("left_arc");
		p.yRot += rad(120 * s);
		p.y += -1.5F * w(s, 2, .5F);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void head_0(PartDefinition head) {
		head.addOrReplaceChild("gem_d_r1", CubeListBuilder.create().texOffs(45, 29).addBox(-1.25F, -1.25F, -0.5F, 2.5F, 2.5F, 1.0F, new CubeDeformation(-0.04F)), PartPose.offsetAndRotation(0.0F, -5.5F, -6.9F, 0.0F, 0.0F, 0.7854F));
		head.addOrReplaceChild("gem_u_r1", CubeListBuilder.create().texOffs(38, 29).addBox(-1.25F, -1.25F, -0.5F, 2.5F, 2.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -7.3F, -6.9F, 0.0F, 0.0F, 0.7854F));
		head.addOrReplaceChild("crest_c_m_r1", CubeListBuilder.create().texOffs(45, 33).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(1.9546F, -12.1728F, 3.5091F, -0.3738F, 0.0F, 0.1974F));
		head.addOrReplaceChild("crest_c_r1", CubeListBuilder.create().texOffs(109, 30).addBox(-0.75F, -1.25F, -0.75F, 1.5F, 2.5F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(1.6351F, -10.5753F, 2.8701F, -0.3738F, 0.0F, 0.1974F));
		head.addOrReplaceChild("crest_b_m_r1", CubeListBuilder.create().texOffs(27, 30).addBox(-0.75F, -1.25F, -0.75F, 1.5F, 2.5F, 1.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.8537F, -13.0316F, 1.9079F, -0.2413F, 0.0F, -0.1781F));
		head.addOrReplaceChild("crest_b_r1", CubeListBuilder.create().texOffs(71, 27).addBox(-1.0F, -1.5F, -1.0F, 2.0F, 3.0F, 2.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-1.4666F, -10.8813F, 1.3703F, -0.2413F, 0.0F, -0.1781F));
		head.addOrReplaceChild("crest_a_p_r1", CubeListBuilder.create().texOffs(41, 33).addBox(-0.5F, -0.75F, -0.5F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, -15.8717F, -2.8328F, -0.0997F, 0.0F, 0.0F));
		head.addOrReplaceChild("crest_a_t_r1", CubeListBuilder.create().texOffs(21, 30).addBox(-0.75F, -1.0F, -0.75F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -14.6578F, -2.9542F, -0.0997F, 0.0F, 0.0F));
		head.addOrReplaceChild("crest_a_m_r1", CubeListBuilder.create().texOffs(0, 24).addBox(-1.25F, -1.4999F, -1.25F, 2.5F, 3.0F, 2.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, -12.822F, -3.1378F, -0.0997F, 0.0F, 0.0F));
		head.addOrReplaceChild("crest_a_r1", CubeListBuilder.create().texOffs(97, 20).addBox(-1.5F, -2.0F, -1.5F, 3.0F, 4.0F, 3.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, -10.0159F, -3.4184F, -0.0997F, 0.0F, 0.0F));
		head.addOrReplaceChild("bolt_4_l_r1", CubeListBuilder.create().texOffs(51, 33).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.8F, -12.3F, -6.2F, -3.011F, 0.0F, -2.7367F));
		head.addOrReplaceChild("bolt_3_l_r1", CubeListBuilder.create().texOffs(37, 33).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.6F, -10.8F, -6.4F, -3.0182F, 0.0F, 3.0172F));
		head.addOrReplaceChild("bolt_2_l_r1", CubeListBuilder.create().texOffs(11, 30).mirror().addBox(-0.75F, -1.25F, -0.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.05F, -9.35F, -6.6F, -3.0332F, 0.0F, -2.3562F));
		head.addOrReplaceChild("bolt_1_l_r1", CubeListBuilder.create().texOffs(6, 30).mirror().addBox(-0.75F, -1.25F, -0.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(2.55F, -7.85F, -6.7F, -3.1416F, 0.0F, 2.9669F));
		head.addOrReplaceChild("bolt_0_l_r1", CubeListBuilder.create().texOffs(52, 29).mirror().addBox(-0.75F, -1.25F, -0.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(1.85F, -6.3F, -6.65F, 3.0962F, 0.0F, -2.2597F));
		head.addOrReplaceChild("ear_b_m_l_r1", CubeListBuilder.create().texOffs(89, 32).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(7.6136F, -3.6641F, 2.3748F, -0.3235F, 0.0F, 1.2793F));
		head.addOrReplaceChild("ear_b_l_r1", CubeListBuilder.create().texOffs(0, 30).mirror().addBox(-0.75F, -1.0F, -0.75F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(6.2968F, -3.269F, 1.9139F, -0.3235F, 0.0F, 1.2793F));
		head.addOrReplaceChild("ear_m_l_r1", CubeListBuilder.create().texOffs(103, 27).mirror().addBox(-0.75F, -1.25F, -0.75F, 1.5F, 2.5F, 1.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(8.2442F, -5.6176F, -2.3111F, 0.1882F, 0.0F, 0.8663F));
		head.addOrReplaceChild("ear_l_r1", CubeListBuilder.create().texOffs(63, 26).mirror().addBox(-1.0F, -1.5F, -1.0F, 2.0F, 3.0F, 2.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(6.5602F, -4.1861F, -1.89F, 0.1882F, 0.0F, 0.8663F));
		head.addOrReplaceChild("socket_l_r1", CubeListBuilder.create().texOffs(60, 11).mirror().addBox(-2.25F, -1.5F, -2.5F, 4.5F, 3.0F, 5.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(5.5F, -7.2F, 0.4F, 0.0F, 0.0F, 0.833F));
		head.addOrReplaceChild("barb_c1_l_r1", CubeListBuilder.create().texOffs(49, 33).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.75F, -16.7F, -0.3F, 0.0F, 0.0F, 0.1651F));
		head.addOrReplaceChild("barb_c0_l_r1", CubeListBuilder.create().texOffs(123, 30).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(5.4F, -15.2F, -0.15F, 0.1489F, 0.0F, -0.9273F));
		head.addOrReplaceChild("barb_b2_l_r1", CubeListBuilder.create().texOffs(93, 32).mirror().addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(10.0F, -20.4F, 0.4F, 0.0F, 0.0F, 0.3805F));
		head.addOrReplaceChild("barb_b1_l_r1", CubeListBuilder.create().texOffs(119, 30).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(9.8F, -18.2F, 0.4F, 0.0F, 0.0F, -0.1651F));
		head.addOrReplaceChild("barb_b0_l_r1", CubeListBuilder.create().texOffs(85, 27).mirror().addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(9.1F, -16.0F, 0.3F, -0.0742F, 0.0F, 0.7328F));
		head.addOrReplaceChild("barb_a2_l_r1", CubeListBuilder.create().texOffs(107, 31).mirror().addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(11.05F, -15.6F, -0.2F, 0.0F, 0.0F, 0.3367F));
		head.addOrReplaceChild("barb_a1_l_r1", CubeListBuilder.create().texOffs(115, 30).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(10.85F, -13.4F, -0.2F, 0.0F, 0.0F, -0.1244F));
		head.addOrReplaceChild("barb_a0_l_r1", CubeListBuilder.create().texOffs(79, 27).mirror().addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(9.9F, -11.5F, -0.1F, 0.0765F, 0.0F, 1.0041F));
		head.addOrReplaceChild("horn_6_l_r1", CubeListBuilder.create().texOffs(85, 32).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.65F, -24.2F, 0.0F, 0.0F, 0.0F, -0.4124F));
		head.addOrReplaceChild("horn_5_l_r1", CubeListBuilder.create().texOffs(109, 24).mirror().addBox(-1.0F, -1.75F, -1.0F, 2.0F, 3.5F, 2.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(6.5F, -22.1F, 0.05F, 0.0359F, 0.0F, -0.3672F));
		head.addOrReplaceChild("horn_4_l_r1", CubeListBuilder.create().texOffs(47, 23).mirror().addBox(-1.25F, -1.75F, -1.25F, 2.5F, 3.5F, 2.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(7.3F, -19.5F, 0.15F, 0.0375F, 0.0F, -0.2268F));
		head.addOrReplaceChild("horn_3_l_r1", CubeListBuilder.create().texOffs(111, 17).mirror().addBox(-1.5F, -1.75F, -1.5F, 3.0F, 3.5F, 3.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(7.5F, -16.8F, 0.25F, 0.0356F, 0.0F, 0.0713F));
		head.addOrReplaceChild("horn_2_l_r1", CubeListBuilder.create().texOffs(0, 16).mirror().addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(7.9F, -13.8F, 0.35F, 0.0298F, 0.0F, -0.3029F));
		head.addOrReplaceChild("horn_1_l_r1", CubeListBuilder.create().texOffs(111, 9).mirror().addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(8.0F, -10.7F, 0.4F, 0.0F, 0.0F, 0.2606F));
		head.addOrReplaceChild("horn_0_l_r1", CubeListBuilder.create().texOffs(111, 0).mirror().addBox(-1.75F, -2.5F, -1.75F, 3.5F, 5.0F, 3.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(6.2F, -7.9F, 0.4F, 0.0F, 0.0F, 0.8224F));
		head.addOrReplaceChild("flap_s_l_r1", CubeListBuilder.create().texOffs(123, 17).mirror().addBox(-0.5F, -2.5F, -0.75F, 1.0F, 5.0F, 1.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(6.4F, -0.6F, 1.8F, -0.9424F, -1.2088F, -2.5802F));
		head.addOrReplaceChild("flap_e_l_r1", CubeListBuilder.create().texOffs(96, 31).mirror().addBox(-2.0F, -0.5F, -0.75F, 4.0F, 1.0F, 1.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(7.0491F, 1.7351F, 4.443F, -0.9424F, -1.2088F, -2.5802F));
		head.addOrReplaceChild("flap_l_r1", CubeListBuilder.create().texOffs(38, 23).mirror().addBox(-1.75F, -2.5F, -0.5F, 3.5F, 5.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(6.2F, -0.6F, 3.7F, 0.9424F, 1.2088F, 0.5614F));
		head.addOrReplaceChild("brow_b_l_r1", CubeListBuilder.create().texOffs(57, 31).mirror().addBox(-0.25F, -1.5F, -0.25F, 0.5F, 3.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.6F, -5.725F, -6.35F, -2.9776F, -0.0593F, -2.1182F));
		head.addOrReplaceChild("brow_l_r1", CubeListBuilder.create().texOffs(52, 13).mirror().addBox(-1.0F, -3.25F, -0.5F, 2.0F, 6.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.9F, -5.25F, -5.9F, -3.0096F, -0.0662F, -2.0432F));
		head.addOrReplaceChild("eave_l_r1", CubeListBuilder.create().texOffs(60, 0).mirror().addBox(-1.25F, -1.0F, -4.3F, 2.5F, 2.0F, 9.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.3F, -7.7F, 0.0F, 0.0F, 0.0F, 0.4887F));
		head.addOrReplaceChild("bolt_4_r1", CubeListBuilder.create().texOffs(51, 33).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.8F, -12.3F, -6.2F, -3.011F, 0.0F, 2.7367F));
		head.addOrReplaceChild("bolt_3_r1", CubeListBuilder.create().texOffs(37, 33).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.6F, -10.8F, -6.4F, -3.0182F, 0.0F, -3.0172F));
		head.addOrReplaceChild("bolt_2_r1", CubeListBuilder.create().texOffs(11, 30).addBox(-0.75F, -1.25F, -0.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.05F, -9.35F, -6.6F, -3.0332F, 0.0F, 2.3562F));
		head.addOrReplaceChild("bolt_1_r1", CubeListBuilder.create().texOffs(6, 30).addBox(-0.75F, -1.25F, -0.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.55F, -7.85F, -6.7F, -3.1416F, 0.0F, -2.9669F));
		head.addOrReplaceChild("bolt_0_r1", CubeListBuilder.create().texOffs(52, 29).addBox(-0.75F, -1.25F, -0.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.85F, -6.3F, -6.65F, 3.0962F, 0.0F, 2.2597F));
		head.addOrReplaceChild("ear_b_m_r1", CubeListBuilder.create().texOffs(89, 32).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-7.6136F, -3.6641F, 2.3748F, -0.3235F, 0.0F, -1.2793F));
		head.addOrReplaceChild("ear_b_r1", CubeListBuilder.create().texOffs(0, 30).addBox(-0.75F, -1.0F, -0.75F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-6.2968F, -3.269F, 1.9139F, -0.3235F, 0.0F, -1.2793F));
		head.addOrReplaceChild("ear_m_r1", CubeListBuilder.create().texOffs(103, 27).addBox(-0.75F, -1.25F, -0.75F, 1.5F, 2.5F, 1.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-8.2442F, -5.6176F, -2.3111F, 0.1882F, 0.0F, -0.8663F));
		head.addOrReplaceChild("ear_r1", CubeListBuilder.create().texOffs(63, 26).addBox(-1.0F, -1.5F, -1.0F, 2.0F, 3.0F, 2.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-6.5602F, -4.1861F, -1.89F, 0.1882F, 0.0F, -0.8663F));
		head.addOrReplaceChild("socket_r1", CubeListBuilder.create().texOffs(60, 11).addBox(-2.25F, -1.5F, -2.5F, 4.5F, 3.0F, 5.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-5.5F, -7.2F, 0.4F, 0.0F, 0.0F, -0.833F));
		head.addOrReplaceChild("barb_c1_r1", CubeListBuilder.create().texOffs(49, 33).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.75F, -16.7F, -0.3F, 0.0F, 0.0F, -0.1651F));
		head.addOrReplaceChild("barb_c0_r1", CubeListBuilder.create().texOffs(123, 30).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-5.4F, -15.2F, -0.15F, 0.1489F, 0.0F, 0.9273F));
		head.addOrReplaceChild("barb_b2_r1", CubeListBuilder.create().texOffs(93, 32).addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-10.0F, -20.4F, 0.4F, 0.0F, 0.0F, -0.3805F));
		head.addOrReplaceChild("barb_b1_r1", CubeListBuilder.create().texOffs(119, 30).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-9.8F, -18.2F, 0.4F, 0.0F, 0.0F, 0.1651F));
		head.addOrReplaceChild("barb_b0_r1", CubeListBuilder.create().texOffs(85, 27).addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-9.1F, -16.0F, 0.3F, -0.0742F, 0.0F, -0.7328F));
		head.addOrReplaceChild("barb_a2_r1", CubeListBuilder.create().texOffs(107, 31).addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-11.05F, -15.6F, -0.2F, 0.0F, 0.0F, -0.3367F));
		head.addOrReplaceChild("barb_a1_r1", CubeListBuilder.create().texOffs(115, 30).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-10.85F, -13.4F, -0.2F, 0.0F, 0.0F, 0.1244F));
		head.addOrReplaceChild("barb_a0_r1", CubeListBuilder.create().texOffs(79, 27).addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-9.9F, -11.5F, -0.1F, 0.0765F, 0.0F, -1.0041F));
		head.addOrReplaceChild("horn_6_r1", CubeListBuilder.create().texOffs(85, 32).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.65F, -24.2F, 0.0F, 0.0F, 0.0F, 0.4124F));
		head.addOrReplaceChild("horn_5_r1", CubeListBuilder.create().texOffs(109, 24).addBox(-1.0F, -1.75F, -1.0F, 2.0F, 3.5F, 2.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-6.5F, -22.1F, 0.05F, 0.0359F, 0.0F, 0.3672F));
		head.addOrReplaceChild("horn_4_r1", CubeListBuilder.create().texOffs(47, 23).addBox(-1.25F, -1.75F, -1.25F, 2.5F, 3.5F, 2.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-7.3F, -19.5F, 0.15F, 0.0375F, 0.0F, 0.2268F));
		head.addOrReplaceChild("horn_3_r1", CubeListBuilder.create().texOffs(111, 17).addBox(-1.5F, -1.75F, -1.5F, 3.0F, 3.5F, 3.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-7.5F, -16.8F, 0.25F, 0.0356F, 0.0F, -0.0713F));
		head.addOrReplaceChild("horn_2_r1", CubeListBuilder.create().texOffs(0, 16).addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-7.9F, -13.8F, 0.35F, 0.0298F, 0.0F, 0.3029F));
		head.addOrReplaceChild("horn_1_r1", CubeListBuilder.create().texOffs(111, 9).addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-8.0F, -10.7F, 0.4F, 0.0F, 0.0F, -0.2606F));
		head.addOrReplaceChild("horn_0_r1", CubeListBuilder.create().texOffs(111, 0).addBox(-1.75F, -2.5F, -1.75F, 3.5F, 5.0F, 3.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-6.2F, -7.9F, 0.4F, 0.0F, 0.0F, -0.8224F));
		head.addOrReplaceChild("flap_s_r1", CubeListBuilder.create().texOffs(123, 17).addBox(-0.5F, -2.5F, -0.75F, 1.0F, 5.0F, 1.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-6.4F, -0.6F, 1.8F, -0.9424F, 1.2088F, 2.5802F));
		head.addOrReplaceChild("flap_e_r1", CubeListBuilder.create().texOffs(96, 31).addBox(-2.0F, -0.5F, -0.75F, 4.0F, 1.0F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-7.0491F, 1.7351F, 4.443F, -0.9424F, 1.2088F, 2.5802F));
		head.addOrReplaceChild("flap_r1", CubeListBuilder.create().texOffs(38, 23).addBox(-1.75F, -2.5F, -0.5F, 3.5F, 5.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-6.2F, -0.6F, 3.7F, 0.9424F, -1.2088F, -0.5614F));
		head.addOrReplaceChild("brow_b_r1", CubeListBuilder.create().texOffs(57, 31).addBox(-0.25F, -1.5F, -0.25F, 0.5F, 3.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.6F, -5.725F, -6.35F, -2.9776F, 0.0593F, 2.1182F));
		head.addOrReplaceChild("brow_r1", CubeListBuilder.create().texOffs(52, 13).addBox(-1.0F, -3.25F, -0.5F, 2.0F, 6.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.9F, -5.25F, -5.9F, -3.0096F, 0.0662F, 2.0432F));
		head.addOrReplaceChild("eave_r1", CubeListBuilder.create().texOffs(60, 0).addBox(-1.25F, -1.0F, -4.3F, 2.5F, 2.0F, 9.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.3F, -7.7F, 0.0F, 0.0F, 0.0F, -0.4887F));
	}

	private static void right_arc_0(PartDefinition right_arc) {
		right_arc.addOrReplaceChild("arc_1_r1", CubeListBuilder.create().texOffs(83, 10).addBox(-3.5F, -1.25F, -3.5F, 7.0F, 2.5F, 7.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, 0.7854F, 0.0F));
	}

	private static void left_arc_0(PartDefinition left_arc) {
		left_arc.addOrReplaceChild("arc_1_l_r1", CubeListBuilder.create().texOffs(83, 10).mirror().addBox(-3.5F, -1.25F, -3.5F, 7.0F, 2.5F, 7.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, -0.7854F, 0.0F));
	}
}
