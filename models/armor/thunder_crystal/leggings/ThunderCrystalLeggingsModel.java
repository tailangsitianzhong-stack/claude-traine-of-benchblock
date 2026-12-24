import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 紫電の雷晶シリーズ: leggings。形は thunder_crystal_leggings.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class ThunderCrystalLeggingsModel {
	private ThunderCrystalLeggingsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(91, 9).addBox(-5.0F, 11.3F, -3.5F, 10.0F, 1.0F, 7.0F, new CubeDeformation(0.0F)) .texOffs(38, 0).addBox(-5.25F, 12.2F, -4.0F, 10.5F, 1.5F, 8.0F, new CubeDeformation(0.02F)) .texOffs(75, 0).addBox(-5.0F, 13.45F, -3.75F, 10.0F, 1.0F, 7.5F, new CubeDeformation(0.04F)) .texOffs(99, 17).addBox(-2.5F, 11.05F, 3.55F, 5.0F, 3.0F, 0.5F, new CubeDeformation(0.06F)) .texOffs(56, 17).addBox(-1.5F, 10.85F, -5.5F, 3.0F, 4.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition star = body.addOrReplaceChild("star", CubeListBuilder.create().texOffs(76, 18).addBox(-1.0F, -1.5F, -0.3F, 2.0F, 3.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 13.1F, -5.6F));
		PartDefinition tabard = body.addOrReplaceChild("tabard", CubeListBuilder.create().texOffs(38, 10).addBox(-2.0F, 2.1F, -4.6F, 4.0F, 7.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 12.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(0, 0).addBox(-2.0F, 1.0F, -2.0F, 4.0F, 11.0F, 4.0F, new CubeDeformation(0.25F)) .texOffs(16, 0).addBox(-2.9F, 1.3F, -3.0F, 5.0F, 5.0F, 6.0F, new CubeDeformation(0.02F)) .texOffs(75, 9).addBox(-2.125F, 6.05F, -2.95F, 4.0F, 5.0F, 4.0F, new CubeDeformation(0.04F)) .texOffs(110, 0).addBox(-2.625F, 5.0F, 0.55F, 4.5F, 6.5F, 2.5F, new CubeDeformation(0.06F)) .texOffs(16, 11).addBox(-2.8F, 4.85F, -2.35F, 1.0F, 3.5F, 3.5F, new CubeDeformation(0.0F)) .texOffs(47, 10).addBox(-2.785F, 10.38F, -3.05F, 4.5F, 1.5F, 5.5F, new CubeDeformation(0.02F)) .texOffs(25, 17).addBox(-3.0F, 4.9F, -3.35F, 1.0F, 1.0F, 5.0F, new CubeDeformation(0.04F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition right_bolt = right_leg.addOrReplaceChild("right_bolt", CubeListBuilder.create().texOffs(110, 17).addBox(-1.5F, -0.2F, -1.3F, 3.0F, 3.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offset(-1.3F, 2.2F, -3.6F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(0, 0).mirror().addBox(-2.0F, 1.0F, -2.0F, 4.0F, 11.0F, 4.0F, new CubeDeformation(0.26F)).mirror(false) .texOffs(16, 0).mirror().addBox(-2.1F, 1.3F, -3.0F, 5.0F, 5.0F, 6.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(75, 9).mirror().addBox(-1.875F, 6.05F, -2.95F, 4.0F, 5.0F, 4.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(110, 0).mirror().addBox(-1.875F, 5.0F, 0.55F, 4.5F, 6.5F, 2.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(16, 11).mirror().addBox(1.8F, 4.85F, -2.35F, 1.0F, 3.5F, 3.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(47, 10).mirror().addBox(-1.715F, 10.38F, -3.05F, 4.5F, 1.5F, 5.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(25, 17).mirror().addBox(2.0F, 4.9F, -3.35F, 1.0F, 1.0F, 5.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition left_bolt = left_leg.addOrReplaceChild("left_bolt", CubeListBuilder.create().texOffs(110, 17).mirror().addBox(-1.5F, -0.2F, -1.3F, 3.0F, 3.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offset(1.3F, 2.2F, -3.6F));
		body_0(body);
		star_0(star);
		right_leg_0(right_leg);
		left_leg_0(left_leg);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("body").getChild("star");
		p.xScale = p.yScale = p.zScale = 1 + .08F * w(s, 4, 0);
		p = root.getChild("body").getChild("tabard");
		p.xRot += -rad(1.5F + 1.5F * w(s, 2, .3F)) + .9F * Math.min(0, Math.min(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
		p = root.getChild("right_leg").getChild("right_bolt");
		p.xScale = p.yScale = p.zScale = 1 + .1F * w(s, 12, 0) + .08F * w(s, 5, 0);
		p = root.getChild("left_leg").getChild("left_bolt");
		p.xScale = p.yScale = p.zScale = 1 + .1F * w(s, 12, .5F) + .08F * w(s, 5, .3F);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("buckle_d_r1", CubeListBuilder.create().texOffs(37, 18).addBox(-1.25F, -1.25F, -0.5F, 2.5F, 2.5F, 1.0F, new CubeDeformation(-0.04F)), PartPose.offsetAndRotation(0.0F, 13.9F, -4.6F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("buckle_u_r1", CubeListBuilder.create().texOffs(16, 18).addBox(-1.25F, -1.25F, -0.5F, 2.5F, 2.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 12.3F, -4.6F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("rear_g_r1", CubeListBuilder.create().texOffs(109, 21).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 12.6F, 4.0F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("plate_l_r1", CubeListBuilder.create().texOffs(70, 18).mirror().addBox(-1.0F, -1.25F, -0.5F, 2.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.6F, 13.3F, -4.2F, -2.9523F, 0.0F, -1.8623F));
		body.addOrReplaceChild("plate_r1", CubeListBuilder.create().texOffs(70, 18).addBox(-1.0F, -1.25F, -0.5F, 2.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.6F, 13.3F, -4.2F, -2.9523F, 0.0F, 1.8623F));
	}

	private static void star_0(PartDefinition star) {
		star.addOrReplaceChild("ray_3t_r1", CubeListBuilder.create().texOffs(22, 22).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(2.1F, 2.1F, 0.15F, 3.071F, 0.0F, -0.7854F));
		star.addOrReplaceChild("ray_3_r1", CubeListBuilder.create().texOffs(19, 22).addBox(-0.5F, -0.75F, -0.25F, 1.0F, 1.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(1.2F, 1.25F, 0.25F, 3.0674F, 0.0F, -0.838F));
		star.addOrReplaceChild("ray_2t_r1", CubeListBuilder.create().texOffs(126, 21).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.1F, 2.1F, 0.15F, 3.071F, 0.0F, 0.7854F));
		star.addOrReplaceChild("ray_2_r1", CubeListBuilder.create().texOffs(16, 22).addBox(-0.5F, -0.75F, -0.25F, 1.0F, 1.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.2F, 1.25F, 0.25F, 3.0674F, 0.0F, 0.838F));
		star.addOrReplaceChild("ray_1t_r1", CubeListBuilder.create().texOffs(23, 20).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(2.1F, -2.1F, 0.15F, 3.071F, 0.0F, -2.3562F));
		star.addOrReplaceChild("ray_1_r1", CubeListBuilder.create().texOffs(44, 20).addBox(-0.5F, -0.75F, -0.25F, 1.0F, 1.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(1.2F, -1.25F, 0.25F, 3.0674F, 0.0F, -2.3036F));
		star.addOrReplaceChild("ray_0t_r1", CubeListBuilder.create().texOffs(23, 18).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.1F, -2.1F, 0.15F, 3.071F, 0.0F, 2.3562F));
		star.addOrReplaceChild("ray_0_r1", CubeListBuilder.create().texOffs(44, 18).addBox(-0.5F, -0.75F, -0.25F, 1.0F, 1.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.2F, -1.25F, 0.25F, 3.0674F, 0.0F, 2.3036F));
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("strip_c_r1", CubeListBuilder.create().texOffs(5, 15).addBox(-1.0F, -2.5F, -0.25F, 2.0F, 5.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.85F, 4.3F, 3.65F, 0.1124F, -0.2907F, 0.0759F));
		right_leg.addOrReplaceChild("strip_b_r1", CubeListBuilder.create().texOffs(67, 10).addBox(-1.5F, -3.0F, -0.25F, 3.0F, 6.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.25F, 4.8F, 3.9F, 0.1067F, 0.0F, 0.0179F));
		right_leg.addOrReplaceChild("strip_f_r1", CubeListBuilder.create().texOffs(0, 15).addBox(-1.0F, -2.75F, -0.25F, 2.0F, 5.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.55F, 4.65F, -3.9F, -3.0304F, 0.0F, -2.9734F));
		right_leg.addOrReplaceChild("wing_2t_r1", CubeListBuilder.create().texOffs(4, 21).addBox(-0.25F, -1.0F, -1.0F, 0.5F, 2.0F, 2.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-5.454F, 9.9529F, 0.0F, -0.7854F, 0.0F, -2.8139F));
		right_leg.addOrReplaceChild("wing_2_r1", CubeListBuilder.create().texOffs(63, 17).addBox(-1.25F, -2.0F, -0.5F, 2.5F, 4.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.8424F, 8.154F, 0.0F, 0.3277F, -1.5708F, 0.0F));
		right_leg.addOrReplaceChild("wing_1t_r1", CubeListBuilder.create().texOffs(10, 15).addBox(-0.25F, -1.25F, -1.25F, 0.5F, 2.5F, 2.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.0814F, 7.6806F, 0.0F, -0.7854F, 0.0F, -2.8139F));
		right_leg.addOrReplaceChild("wing_1_r1", CubeListBuilder.create().texOffs(47, 17).addBox(-1.75F, -2.0F, -0.5F, 3.5F, 4.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.4698F, 5.8818F, 0.0F, 0.3277F, -1.5708F, 0.0F));
		right_leg.addOrReplaceChild("wing_0_r1", CubeListBuilder.create().texOffs(25, 11).addBox(-2.25F, -2.25F, -0.5F, 4.5F, 4.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.1938F, 3.8935F, 0.0F, 0.3277F, -1.5708F, 0.0F));
		right_leg.addOrReplaceChild("knee_i_m_r1", CubeListBuilder.create().texOffs(122, 21).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(1.7723F, 3.3106F, -2.9045F, 0.0485F, 0.0F, 0.245F));
		right_leg.addOrReplaceChild("knee_i__r1", CubeListBuilder.create().texOffs(10, 20).addBox(-0.75F, -1.0F, -0.75F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(1.4695F, 4.5218F, -2.8439F, 0.0485F, 0.0F, 0.245F));
		right_leg.addOrReplaceChild("knee_o_m_r1", CubeListBuilder.create().texOffs(118, 21).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.5155F, 3.3392F, -2.903F, 0.0461F, 0.0F, -0.3976F));
		right_leg.addOrReplaceChild("knee_o__r1", CubeListBuilder.create().texOffs(81, 18).addBox(-0.75F, -1.0F, -0.75F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-1.9933F, 4.5826F, -2.8409F, 0.0461F, 0.0F, -0.3976F));
		right_leg.addOrReplaceChild("knee_m_t_r1", CubeListBuilder.create().texOffs(114, 21).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-0.15F, 2.1656F, -3.5634F, 0.0997F, 0.0F, 0.0F));
		right_leg.addOrReplaceChild("knee_m_m_r1", CubeListBuilder.create().texOffs(91, 17).addBox(-1.0F, -1.25F, -1.0F, 2.0F, 2.5F, 2.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.15F, 3.7888F, -3.4011F, 0.0997F, 0.0F, 0.0F));
		right_leg.addOrReplaceChild("knee_m_r1", CubeListBuilder.create().texOffs(117, 17).addBox(-1.25F, -0.75F, -1.25F, 2.5F, 1.5F, 2.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.15F, 5.1346F, -3.2665F, 0.0997F, 0.0F, 0.0F));
		right_leg.addOrReplaceChild("knee_o_r1", CubeListBuilder.create().texOffs(0, 21).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.1F, 5.9F, -3.525F, 2.8476F, 0.0F, -1.0863F));
		right_leg.addOrReplaceChild("knee_i_r1", CubeListBuilder.create().texOffs(87, 18).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.8F, 5.9F, -3.5F, 2.8691F, 0.0F, 1.0863F));
		right_leg.addOrReplaceChild("toe_w_r1", CubeListBuilder.create().texOffs(104, 21).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.85F, 11.05F, -3.525F, 2.8477F, 0.0F, -1.2278F));
		right_leg.addOrReplaceChild("toe_v_r1", CubeListBuilder.create().texOffs(99, 21).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.55F, 11.05F, -3.5F, 2.8787F, 0.0F, 1.2278F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("strip_c_l_r1", CubeListBuilder.create().texOffs(5, 15).mirror().addBox(-1.0F, -2.5F, -0.25F, 2.0F, 5.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(1.85F, 4.3F, 3.65F, 0.1124F, 0.2907F, -0.0759F));
		left_leg.addOrReplaceChild("strip_b_l_r1", CubeListBuilder.create().texOffs(67, 10).mirror().addBox(-1.5F, -3.0F, -0.25F, 3.0F, 6.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(-0.25F, 4.8F, 3.9F, 0.1067F, 0.0F, -0.0179F));
		left_leg.addOrReplaceChild("strip_f_l_r1", CubeListBuilder.create().texOffs(0, 15).mirror().addBox(-1.0F, -2.75F, -0.25F, 2.0F, 5.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(1.55F, 4.65F, -3.9F, -3.0304F, 0.0F, 2.9734F));
		left_leg.addOrReplaceChild("wing_2t_l_r1", CubeListBuilder.create().texOffs(4, 21).mirror().addBox(-0.25F, -1.0F, -1.0F, 0.5F, 2.0F, 2.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(5.454F, 9.9529F, 0.0F, -0.7854F, 0.0F, 2.8139F));
		left_leg.addOrReplaceChild("wing_2_l_r1", CubeListBuilder.create().texOffs(63, 17).mirror().addBox(-1.25F, -2.0F, -0.5F, 2.5F, 4.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.8424F, 8.154F, 0.0F, 0.3277F, 1.5708F, 0.0F));
		left_leg.addOrReplaceChild("wing_1t_l_r1", CubeListBuilder.create().texOffs(10, 15).mirror().addBox(-0.25F, -1.25F, -1.25F, 0.5F, 2.5F, 2.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.0814F, 7.6806F, 0.0F, -0.7854F, 0.0F, 2.8139F));
		left_leg.addOrReplaceChild("wing_1_l_r1", CubeListBuilder.create().texOffs(47, 17).mirror().addBox(-1.75F, -2.0F, -0.5F, 3.5F, 4.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.4698F, 5.8818F, 0.0F, 0.3277F, 1.5708F, 0.0F));
		left_leg.addOrReplaceChild("wing_0_l_r1", CubeListBuilder.create().texOffs(25, 11).mirror().addBox(-2.25F, -2.25F, -0.5F, 4.5F, 4.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.1938F, 3.8935F, 0.0F, 0.3277F, 1.5708F, 0.0F));
		left_leg.addOrReplaceChild("knee_i_m_l_r1", CubeListBuilder.create().texOffs(122, 21).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(-1.7723F, 3.3106F, -2.9045F, 0.0485F, 0.0F, -0.245F));
		left_leg.addOrReplaceChild("knee_i__l_r1", CubeListBuilder.create().texOffs(10, 20).mirror().addBox(-0.75F, -1.0F, -0.75F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(-1.4695F, 4.5218F, -2.8439F, 0.0485F, 0.0F, -0.245F));
		left_leg.addOrReplaceChild("knee_o_m_l_r1", CubeListBuilder.create().texOffs(118, 21).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.5155F, 3.3392F, -2.903F, 0.0461F, 0.0F, 0.3976F));
		left_leg.addOrReplaceChild("knee_o__l_r1", CubeListBuilder.create().texOffs(81, 18).mirror().addBox(-0.75F, -1.0F, -0.75F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(1.9933F, 4.5826F, -2.8409F, 0.0461F, 0.0F, 0.3976F));
		left_leg.addOrReplaceChild("knee_m_t_l_r1", CubeListBuilder.create().texOffs(114, 21).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(0.15F, 2.1656F, -3.5634F, 0.0997F, 0.0F, 0.0F));
		left_leg.addOrReplaceChild("knee_m_m_l_r1", CubeListBuilder.create().texOffs(91, 17).mirror().addBox(-1.0F, -1.25F, -1.0F, 2.0F, 2.5F, 2.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.15F, 3.7888F, -3.4011F, 0.0997F, 0.0F, 0.0F));
		left_leg.addOrReplaceChild("knee_m_l_r1", CubeListBuilder.create().texOffs(117, 17).mirror().addBox(-1.25F, -0.75F, -1.25F, 2.5F, 1.5F, 2.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.15F, 5.1346F, -3.2665F, 0.0997F, 0.0F, 0.0F));
		left_leg.addOrReplaceChild("knee_o_l_r1", CubeListBuilder.create().texOffs(0, 21).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(1.1F, 5.9F, -3.525F, 2.8476F, 0.0F, 1.0863F));
		left_leg.addOrReplaceChild("knee_i_l_r1", CubeListBuilder.create().texOffs(87, 18).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(-0.8F, 5.9F, -3.5F, 2.8691F, 0.0F, -1.0863F));
		left_leg.addOrReplaceChild("toe_w_l_r1", CubeListBuilder.create().texOffs(104, 21).mirror().addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.85F, 11.05F, -3.525F, 2.8477F, 0.0F, 1.2278F));
		left_leg.addOrReplaceChild("toe_v_l_r1", CubeListBuilder.create().texOffs(99, 21).mirror().addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(-0.55F, 11.05F, -3.5F, 2.8787F, 0.0F, -1.2278F));
	}
}
