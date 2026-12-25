import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 陽光の霧の狩装束: leggings。形は sunlit_mist_leggings.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SunlitMistLeggingsModel {
	private SunlitMistLeggingsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(0, 14).addBox(-4.65F, 10.1F, -3.275F, 3.0F, 1.5F, 6.5F, new CubeDeformation(0.02F)) .texOffs(0, 14).mirror().addBox(1.65F, 10.1F, -3.275F, 3.0F, 1.5F, 6.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(75, 17).addBox(-4.5F, 10.7F, -2.5F, 9.0F, 2.0F, 5.0F, new CubeDeformation(0.0F)) .texOffs(52, 0).addBox(-5.0F, 11.3F, -3.25F, 10.0F, 2.0F, 6.5F, new CubeDeformation(0.02F)) .texOffs(85, 0).addBox(-4.5F, 13.05F, -3.25F, 9.0F, 2.5F, 6.5F, new CubeDeformation(0.04F)) .texOffs(33, 19).addBox(-1.75F, 11.05F, -3.9F, 3.5F, 2.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(123, 16).addBox(-2.9F, 11.05F, -3.65F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(61, 18).addBox(-1.75F, 10.55F, -4.4F, 3.5F, 3.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition sash = body.addOrReplaceChild("sash", CubeListBuilder.create().texOffs(123, 7).addBox(-0.5F, -1.5F, -0.85F, 1.0F, 5.0F, 0.5F, new CubeDeformation(0.04F)) .texOffs(8, 22).addBox(-0.75F, 3.05F, -1.15F, 1.5F, 1.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offset(2.9F, 13.0F, -3.9F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(23, 0).addBox(-2.61F, 0.5F, -2.75F, 4.5F, 5.0F, 5.5F, new CubeDeformation(0.0F)) .texOffs(75, 9).addBox(-3.02F, 3.5F, -3.0F, 5.0F, 2.0F, 6.0F, new CubeDeformation(0.02F)) .texOffs(97, 9).addBox(-3.05F, 5.6F, -3.25F, 5.0F, 1.0F, 6.5F, new CubeDeformation(0.04F)) .texOffs(0, 22).addBox(-2.0F, 5.1F, -4.05F, 3.0F, 2.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(26, 19).addBox(-1.75F, 4.85F, -4.12F, 2.5F, 2.5F, 1.0F, new CubeDeformation(0.0F)) .texOffs(69, 18).addBox(-1.5F, 4.6F, -3.98F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(123, 13).addBox(-1.25F, 5.1F, -4.35F, 1.5F, 2.0F, 0.5F, new CubeDeformation(0.04F)) .texOffs(123, 19).addBox(-1.5F, 5.35F, -4.37F, 2.0F, 1.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(52, 9).addBox(-3.15F, 6.3F, -3.25F, 5.0F, 2.5F, 6.5F, new CubeDeformation(0.0F)) .texOffs(23, 11).addBox(-2.3F, 8.15F, -2.5F, 4.0F, 2.5F, 5.0F, new CubeDeformation(0.02F)) .texOffs(103, 17).addBox(-2.575F, 10.45F, -2.75F, 4.5F, 1.5F, 5.5F, new CubeDeformation(0.04F)) .texOffs(41, 17).addBox(-5.8F, 2.0F, -2.1F, 2.0F, 3.0F, 3.0F, new CubeDeformation(0.02F)) .texOffs(51, 18).addBox(-5.9F, 1.65F, -2.1F, 2.0F, 1.5F, 3.0F, new CubeDeformation(0.04F)) .texOffs(36, 22).addBox(-6.3F, 2.45F, -0.85F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(41, 11).addBox(-3.0F, 3.6F, -4.25F, 5.0F, 5.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition right_drape = right_leg.addOrReplaceChild("right_drape", CubeListBuilder.create(), PartPose.offset(-3.1F, 2.0F, 1.6F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(23, 0).mirror().addBox(-1.89F, 0.5F, -2.75F, 4.5F, 5.0F, 5.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(75, 9).mirror().addBox(-1.98F, 3.5F, -3.0F, 5.0F, 2.0F, 6.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(97, 9).mirror().addBox(-1.95F, 5.6F, -3.25F, 5.0F, 1.0F, 6.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(0, 22).mirror().addBox(-1.0F, 5.1F, -4.05F, 3.0F, 2.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(26, 19).mirror().addBox(-0.75F, 4.85F, -4.12F, 2.5F, 2.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(69, 18).mirror().addBox(-0.5F, 4.6F, -3.98F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(123, 13).mirror().addBox(-0.25F, 5.1F, -4.35F, 1.5F, 2.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(123, 19).mirror().addBox(-0.5F, 5.35F, -4.37F, 2.0F, 1.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(52, 9).mirror().addBox(-1.85F, 6.3F, -3.25F, 5.0F, 2.5F, 6.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(23, 11).mirror().addBox(-1.7F, 8.15F, -2.5F, 4.0F, 2.5F, 5.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(103, 17).mirror().addBox(-1.925F, 10.45F, -2.75F, 4.5F, 1.5F, 5.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(41, 17).mirror().addBox(3.8F, 2.0F, -2.1F, 2.0F, 3.0F, 3.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(51, 18).mirror().addBox(3.9F, 1.65F, -2.1F, 2.0F, 1.5F, 3.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(36, 22).mirror().addBox(5.8F, 2.45F, -0.85F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(41, 11).mirror().addBox(-2.0F, 3.6F, -4.25F, 5.0F, 5.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition left_drape = left_leg.addOrReplaceChild("left_drape", CubeListBuilder.create(), PartPose.offset(3.1F, 2.0F, 1.6F));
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
		p = root.getChild("body").getChild("sash");
		p.xRot += -rad(1.5F + 1.5F * w(s, 2, .4F)) + .9F * Math.min(0, Math.min(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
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
		body.addOrReplaceChild("su_belt_g_r1", CubeListBuilder.create().texOffs(33, 22).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 12.3F, -4.45F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("hip_k_r1", CubeListBuilder.create().texOffs(123, 21).addBox(-1.0F, -0.5F, -0.25F, 2.0F, 1.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.0F, 14.475F, -4.35F, -3.1416F, 0.0F, 1.1584F));
		body.addOrReplaceChild("hip_l_r1", CubeListBuilder.create().texOffs(123, 0).mirror().addBox(-0.75F, -3.25F, -0.25F, 1.5F, 6.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(2.95F, 14.45F, -4.05F, -3.1245F, 0.0F, 2.0115F));
		body.addOrReplaceChild("hip_r1", CubeListBuilder.create().texOffs(123, 0).addBox(-0.75F, -3.25F, -0.25F, 1.5F, 6.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.95F, 14.45F, -4.05F, -3.1245F, 0.0F, -2.0115F));
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("su_pouch_g_r1", CubeListBuilder.create().texOffs(16, 22).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-6.3F, 3.7F, -0.6F, 1.5708F, 0.7854F, 1.5708F));
		right_leg.addOrReplaceChild("su_pouch_r1", CubeListBuilder.create().texOffs(19, 19).addBox(-1.5F, -1.5F, -0.25F, 3.0F, 3.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-6.0F, 3.7F, -0.6F, 0.0F, 1.5708F, 0.0F));
		right_leg.addOrReplaceChild("su_knee_g_r1", CubeListBuilder.create().texOffs(13, 22).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-0.5F, 6.1F, -4.95F, 0.0F, 0.0F, 0.7854F));
		right_leg.addOrReplaceChild("coat_r1", CubeListBuilder.create().texOffs(0, 0).addBox(-3.35F, -0.25F, -3.75F, 4.0F, 6.5F, 7.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.1F, 1.0F, 0.0F, 0.0F, 0.0F, 0.0873F));
	}

	private static void right_drape_0(PartDefinition right_drape) {
		right_drape.addOrReplaceChild("drape_r1", CubeListBuilder.create().texOffs(43, 0).addBox(-2.0F, -4.5F, -0.25F, 4.0F, 9.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.9F, 4.1F, 0.6F, 0.7645F, -1.4401F, -0.5317F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("su_pouch_g_l_r1", CubeListBuilder.create().texOffs(16, 22).mirror().addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(6.3F, 3.7F, -0.6F, 1.5708F, -0.7854F, -1.5708F));
		left_leg.addOrReplaceChild("su_pouch_l_r1", CubeListBuilder.create().texOffs(19, 19).mirror().addBox(-1.5F, -1.5F, -0.25F, 3.0F, 3.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(6.0F, 3.7F, -0.6F, 0.0F, -1.5708F, 0.0F));
		left_leg.addOrReplaceChild("su_knee_g_l_r1", CubeListBuilder.create().texOffs(13, 22).mirror().addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(0.5F, 6.1F, -4.95F, 0.0F, 0.0F, -0.7854F));
		left_leg.addOrReplaceChild("coat_l_r1", CubeListBuilder.create().texOffs(0, 0).mirror().addBox(-0.65F, -0.25F, -3.75F, 4.0F, 6.5F, 7.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.1F, 1.0F, 0.0F, 0.0F, 0.0F, -0.0873F));
	}

	private static void left_drape_0(PartDefinition left_drape) {
		left_drape.addOrReplaceChild("drape_l_r1", CubeListBuilder.create().texOffs(43, 0).mirror().addBox(-2.0F, -4.5F, -0.25F, 4.0F, 9.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.9F, 4.1F, 0.6F, 0.7645F, 1.4401F, 0.5317F));
	}
}
