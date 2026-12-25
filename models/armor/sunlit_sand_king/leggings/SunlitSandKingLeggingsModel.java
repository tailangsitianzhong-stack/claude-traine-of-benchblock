import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 陽光の砂王の装束: leggings。形は sunlit_sand_king_leggings.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SunlitSandKingLeggingsModel {
	private SunlitSandKingLeggingsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(0, 19).addBox(-4.5F, 10.7F, -2.5F, 9.0F, 1.0F, 5.0F, new CubeDeformation(0.04F)) .texOffs(59, 9).addBox(-5.0F, 11.4F, -3.0F, 10.0F, 1.5F, 6.0F, new CubeDeformation(0.06F)) .texOffs(91, 9).addBox(-5.0F, 12.55F, -3.25F, 10.0F, 1.5F, 6.5F, new CubeDeformation(0.0F)) .texOffs(87, 0).addBox(4.85F, 14.0F, -4.05F, 0.5F, 1.0F, 7.5F, new CubeDeformation(0.06F)) .texOffs(24, 0).addBox(-5.25F, 13.9F, -3.5F, 10.5F, 3.0F, 7.0F, new CubeDeformation(0.0F)) .texOffs(71, 24).addBox(2.1F, 11.15F, -4.75F, 2.0F, 2.5F, 1.5F, new CubeDeformation(0.02F)) .texOffs(36, 23).addBox(-1.75F, 10.65F, -4.35F, 3.5F, 3.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition apron = body.addOrReplaceChild("apron", CubeListBuilder.create().texOffs(85, 17).addBox(-2.0F, 0.0F, -0.35F, 4.5F, 6.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(95, 23).addBox(-5.0F, -0.1F, -0.55F, 10.0F, 4.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offset(0.0F, 13.6F, -3.4F));
		PartDefinition apron_b = body.addOrReplaceChild("apron_b", CubeListBuilder.create().texOffs(95, 17).addBox(-5.0F, -0.15F, -0.05F, 10.0F, 5.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, 13.6F, 3.4F));
		PartDefinition sash = body.addOrReplaceChild("sash", CubeListBuilder.create().texOffs(36, 18).addBox(-0.75F, -0.65F, -0.45F, 1.5F, 4.5F, 0.3F, new CubeDeformation(0.0F)), PartPose.offset(3.1F, 13.6F, -4.3F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(0, 0).addBox(-2.61F, 0.5F, -2.75F, 4.5F, 5.0F, 5.5F, new CubeDeformation(0.0F)) .texOffs(59, 0).addBox(-3.02F, 2.4F, -3.0F, 5.0F, 3.0F, 6.0F, new CubeDeformation(0.02F)) .texOffs(0, 11).addBox(-2.65F, 6.0F, -2.75F, 4.5F, 2.5F, 5.5F, new CubeDeformation(0.04F)) .texOffs(24, 10).addBox(-3.05F, 5.6F, -3.25F, 5.0F, 1.0F, 6.5F, new CubeDeformation(0.06F)) .texOffs(47, 17).addBox(-2.3F, 8.3F, -2.5F, 4.0F, 2.5F, 5.0F, new CubeDeformation(0.0F)) .texOffs(65, 17).addBox(-2.575F, 10.6F, -2.75F, 4.5F, 1.5F, 5.5F, new CubeDeformation(0.02F)) .texOffs(78, 24).addBox(-2.0F, 5.1F, -4.05F, 3.0F, 2.0F, 1.0F, new CubeDeformation(0.04F)) .texOffs(28, 24).addBox(-1.75F, 4.85F, -4.12F, 2.5F, 2.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(65, 24).addBox(-1.5F, 4.6F, -3.98F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(7, 25).addBox(-1.25F, 5.1F, -4.35F, 1.5F, 2.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(11, 25).addBox(-1.5F, 5.35F, -4.37F, 2.0F, 1.5F, 0.5F, new CubeDeformation(0.04F)) .texOffs(116, 17).addBox(-3.0F, 3.6F, -4.25F, 5.0F, 5.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition right_drape = right_leg.addOrReplaceChild("right_drape", CubeListBuilder.create(), PartPose.offset(-3.1F, 2.0F, 2.4F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(0, 0).mirror().addBox(-1.89F, 0.5F, -2.75F, 4.5F, 5.0F, 5.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(59, 0).mirror().addBox(-1.98F, 2.4F, -3.0F, 5.0F, 3.0F, 6.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(0, 11).mirror().addBox(-1.85F, 6.0F, -2.75F, 4.5F, 2.5F, 5.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(24, 10).mirror().addBox(-1.95F, 5.6F, -3.25F, 5.0F, 1.0F, 6.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(47, 17).mirror().addBox(-1.7F, 8.3F, -2.5F, 4.0F, 2.5F, 5.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(65, 17).mirror().addBox(-1.925F, 10.6F, -2.75F, 4.5F, 1.5F, 5.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(78, 24).mirror().addBox(-1.0F, 5.1F, -4.05F, 3.0F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(28, 24).mirror().addBox(-0.75F, 4.85F, -4.12F, 2.5F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(65, 24).mirror().addBox(-0.5F, 4.6F, -3.98F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(7, 25).mirror().addBox(-0.25F, 5.1F, -4.35F, 1.5F, 2.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(11, 25).mirror().addBox(-0.5F, 5.35F, -4.37F, 2.0F, 1.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(116, 17).mirror().addBox(-2.0F, 3.6F, -4.25F, 5.0F, 5.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition left_drape = left_leg.addOrReplaceChild("left_drape", CubeListBuilder.create(), PartPose.offset(3.1F, 2.0F, 2.4F));
		body_0(body);
		right_leg_0(right_leg);
		right_drape_0(right_drape);
		left_leg_0(left_leg);
		left_drape_0(left_drape);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("body").getChild("apron");
		p.xRot += -rad(1 + w(s, 2, .1F)) + .9F * Math.min(0, Math.min(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
		p = root.getChild("body").getChild("apron_b");
		p.xRot += rad(1.5F - 1.5F * w(s, 2, 0)) + .8F * Math.max(0, Math.max(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
		p = root.getChild("body").getChild("sash");
		p.xRot += -rad(2.5F + 1.5F * w(s, 2, .4F)) + .9F * Math.min(0, Math.min(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
		p = root.getChild("right_leg").getChild("right_drape");
		p.xRot += rad(2 - 2 * w(s, 2, 0));
		p.zRot += rad(2 + 2 * w(s, 2, .2F));
		p = root.getChild("left_leg").getChild("left_drape");
		p.xRot += rad(2 - 2 * w(s, 2, .5F));
		p.zRot += -rad(2 + 2 * w(s, 2, .7F));
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("su_backb_g_r1", CubeListBuilder.create().texOffs(44, 22).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 12.4F, 4.3F, -3.1416F, 0.0F, 2.3562F));
		body.addOrReplaceChild("su_backb_r1", CubeListBuilder.create().texOffs(116, 23).addBox(-1.75F, -1.75F, -0.25F, 3.5F, 3.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 12.4F, 4.0F, -3.1416F, 0.0F, 3.1416F));
		body.addOrReplaceChild("su_belt_g_r1", CubeListBuilder.create().texOffs(44, 20).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 12.4F, -4.4F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("blue_r1", CubeListBuilder.create().texOffs(124, 0).addBox(-0.75F, -3.5F, -0.25F, 1.5F, 7.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(1.8F, 14.15F, -3.9F, -3.1416F, 0.0F, -1.4682F));
		body.addOrReplaceChild("belt_x_r1", CubeListBuilder.create().texOffs(20, 0).addBox(-0.75F, -5.0F, -0.25F, 1.5F, 10.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-0.1F, 12.85F, -3.45F, -3.1416F, 0.0F, -1.7197F));
		body.addOrReplaceChild("sling_k_l_r1", CubeListBuilder.create().texOffs(21, 25).mirror().addBox(-0.75F, -0.25F, -0.25F, 1.5F, 0.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.65F, 15.15F, -4.1F, -3.1416F, 0.0F, -0.9273F));
		body.addOrReplaceChild("sling_l_r1", CubeListBuilder.create().texOffs(33, 18).mirror().addBox(-0.5F, -2.5F, -0.25F, 1.0F, 5.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.55F, 15.0F, -4.05F, -3.1416F, 0.0F, 2.2744F));
		body.addOrReplaceChild("sling_k_r1", CubeListBuilder.create().texOffs(21, 25).addBox(-0.75F, -0.25F, -0.25F, 1.5F, 0.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.65F, 15.15F, -4.1F, -3.1416F, 0.0F, 0.9273F));
		body.addOrReplaceChild("sling_r1", CubeListBuilder.create().texOffs(33, 18).addBox(-0.5F, -2.5F, -0.25F, 1.0F, 5.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.55F, 15.0F, -4.05F, -3.1416F, 0.0F, -2.2744F));
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("su_knee_g_r1", CubeListBuilder.create().texOffs(44, 18).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.5F, 6.1F, -4.95F, 0.0F, 0.0F, 0.7854F));
		right_leg.addOrReplaceChild("pommel_r1", CubeListBuilder.create().texOffs(16, 25).addBox(-0.75F, -0.5F, -0.5F, 1.5F, 1.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.666F, 0.5F, -0.5F, 0.0898F, -1.5708F, 0.0F));
		right_leg.addOrReplaceChild("grip_r1", CubeListBuilder.create().texOffs(124, 23).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.7875F, 1.85F, -0.5F, 0.0898F, -1.5708F, 0.0F));
		right_leg.addOrReplaceChild("guard_r1", CubeListBuilder.create().texOffs(0, 25).addBox(-1.0F, -0.5F, -0.75F, 2.0F, 1.0F, 1.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.9135F, 3.25F, -0.5F, 0.0898F, -1.5708F, 0.0F));
		right_leg.addOrReplaceChild("sheath_b_r1", CubeListBuilder.create().texOffs(86, 24).addBox(-1.0F, -0.5F, -0.75F, 2.0F, 1.0F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.017F, 4.4F, -0.5F, 0.0898F, -1.5708F, 0.0F));
		right_leg.addOrReplaceChild("sheath_r1", CubeListBuilder.create().texOffs(28, 18).addBox(-0.75F, -2.25F, -0.5F, 1.5F, 4.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.143F, 5.8F, -0.5F, 0.0898F, -1.5708F, 0.0F));
	}

	private static void right_drape_0(PartDefinition right_drape) {
		right_drape.addOrReplaceChild("drape_r1", CubeListBuilder.create().texOffs(81, 0).addBox(-1.25F, -4.0F, -0.25F, 2.5F, 8.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.5F, 3.8F, 0.35F, 0.9777F, -1.3993F, -0.8143F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("su_knee_g_l_r1", CubeListBuilder.create().texOffs(44, 18).mirror().addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.5F, 6.1F, -4.95F, 0.0F, 0.0F, -0.7854F));
		left_leg.addOrReplaceChild("pommel_l_r1", CubeListBuilder.create().texOffs(16, 25).mirror().addBox(-0.75F, -0.5F, -0.5F, 1.5F, 1.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.666F, 0.5F, -0.5F, 0.0898F, 1.5708F, 0.0F));
		left_leg.addOrReplaceChild("grip_l_r1", CubeListBuilder.create().texOffs(124, 23).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.7875F, 1.85F, -0.5F, 0.0898F, 1.5708F, 0.0F));
		left_leg.addOrReplaceChild("guard_l_r1", CubeListBuilder.create().texOffs(0, 25).mirror().addBox(-1.0F, -0.5F, -0.75F, 2.0F, 1.0F, 1.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.9135F, 3.25F, -0.5F, 0.0898F, 1.5708F, 0.0F));
		left_leg.addOrReplaceChild("sheath_b_l_r1", CubeListBuilder.create().texOffs(86, 24).mirror().addBox(-1.0F, -0.5F, -0.75F, 2.0F, 1.0F, 1.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.017F, 4.4F, -0.5F, 0.0898F, 1.5708F, 0.0F));
		left_leg.addOrReplaceChild("sheath_l_r1", CubeListBuilder.create().texOffs(28, 18).mirror().addBox(-0.75F, -2.25F, -0.5F, 1.5F, 4.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.143F, 5.8F, -0.5F, 0.0898F, 1.5708F, 0.0F));
	}

	private static void left_drape_0(PartDefinition left_drape) {
		left_drape.addOrReplaceChild("drape_l_r1", CubeListBuilder.create().texOffs(81, 0).mirror().addBox(-1.25F, -4.0F, -0.25F, 2.5F, 8.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.5F, 3.8F, 0.35F, 0.9777F, 1.3993F, 0.8143F));
	}
}
