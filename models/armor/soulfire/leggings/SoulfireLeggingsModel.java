import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 魂火シリーズ: leggings。形は soulfire_leggings.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SoulfireLeggingsModel {
	private SoulfireLeggingsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(57, 19).addBox(-4.5F, 10.2F, -2.75F, 9.0F, 2.0F, 5.5F, new CubeDeformation(0.04F)) .texOffs(24, 15).addBox(-5.0F, 11.5F, -3.25F, 10.0F, 1.5F, 6.5F, new CubeDeformation(0.06F)) .texOffs(72, 10).addBox(-4.75F, 12.9F, -3.0F, 9.5F, 2.5F, 6.0F, new CubeDeformation(0.0F)) .texOffs(18, 17).addBox(-3.7F, 11.2F, -4.3F, 2.0F, 2.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(21, 20).addBox(2.95F, 11.3F, -4.15F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition apron = body.addOrReplaceChild("apron", CubeListBuilder.create().texOffs(105, 0).addBox(-2.25F, 0.1F, -0.6F, 4.5F, 9.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offset(0.0F, 13.0F, -3.6F));
		PartDefinition apron_b = body.addOrReplaceChild("apron_b", CubeListBuilder.create().texOffs(72, 0).addBox(-3.25F, 0.1F, 0.0F, 6.5F, 9.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, 13.0F, 3.6F));
		PartDefinition lamp_r = body.addOrReplaceChild("lamp_r", CubeListBuilder.create().texOffs(0, 17).addBox(-0.75F, 3.2F, -1.55F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.02F)) .texOffs(103, 17).addBox(-1.0F, 2.8F, -1.8F, 2.0F, 0.5F, 2.0F, new CubeDeformation(0.04F)) .texOffs(111, 17).addBox(-1.0F, 5.1F, -1.8F, 2.0F, 0.5F, 2.0F, new CubeDeformation(0.06F)) .texOffs(114, 20).addBox(-0.5F, 2.35F, -1.3F, 1.0F, 0.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offset(-2.9F, 13.4F, -4.6F));
		PartDefinition lamp_l = body.addOrReplaceChild("lamp_l", CubeListBuilder.create().texOffs(123, 6).addBox(-0.5F, -0.8F, -0.6F, 1.0F, 4.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(110, 20).addBox(-0.75F, 2.8F, -0.6F, 1.5F, 1.0F, 0.5F, new CubeDeformation(0.04F)) .texOffs(6, 17).addBox(-0.75F, 4.4F, -1.45F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.06F)) .texOffs(86, 19).addBox(-1.0F, 4.0F, -1.7F, 2.0F, 0.5F, 2.0F, new CubeDeformation(0.0F)) .texOffs(94, 19).addBox(-1.0F, 6.3F, -1.7F, 2.0F, 0.5F, 2.0F, new CubeDeformation(0.02F)) .texOffs(0, 21).addBox(-0.5F, 3.55F, -1.2F, 1.0F, 0.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offset(2.6F, 12.4F, -4.4F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(52, 0).addBox(-2.61F, 0.65F, -2.75F, 4.5F, 5.5F, 5.5F, new CubeDeformation(0.0F)) .texOffs(86, 0).addBox(-2.575F, 5.75F, -2.5F, 4.5F, 5.0F, 5.0F, new CubeDeformation(0.02F)) .texOffs(103, 10).addBox(-2.575F, 10.45F, -2.75F, 4.5F, 1.5F, 5.5F, new CubeDeformation(0.04F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(52, 0).mirror().addBox(-1.89F, 0.65F, -2.75F, 4.5F, 5.5F, 5.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(86, 0).mirror().addBox(-1.925F, 5.75F, -2.5F, 4.5F, 5.0F, 5.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(103, 10).mirror().addBox(-1.925F, 10.45F, -2.75F, 4.5F, 1.5F, 5.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition lamp_s = left_leg.addOrReplaceChild("lamp_s", CubeListBuilder.create().texOffs(12, 17).addBox(0.75F, 1.6F, -0.75F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(119, 19).addBox(0.5F, 1.2F, -1.0F, 2.0F, 0.5F, 2.0F, new CubeDeformation(0.02F)) .texOffs(102, 20).addBox(0.5F, 3.5F, -1.0F, 2.0F, 0.5F, 2.0F, new CubeDeformation(0.04F)) .texOffs(4, 21).addBox(1.0F, 0.75F, -0.5F, 1.0F, 0.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(123, 11).addBox(0.5F, -1.9F, -0.25F, 2.0F, 3.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(4.0F, 2.6F, -1.6F));
		body_0(body);
		lamp_r_0(lamp_r);
		right_leg_0(right_leg);
		left_leg_0(left_leg);
		lamp_s_0(lamp_s);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("body").getChild("apron");
		p.xRot += -rad(1.5F + 1.5F * w(s, 2, .1F)) + .9F * Math.min(0, Math.min(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
		p = root.getChild("body").getChild("apron_b");
		p.xRot += rad(1.5F - 1.5F * w(s, 2, .6F)) + .8F * Math.max(0, Math.max(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
		p = root.getChild("body").getChild("lamp_r");
		p.xRot += -rad(2 + 2 * w(s, 2, .2F)) + .9F * Math.min(0, Math.min(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
		p.zRot += rad(4 * w(s, 2, 0));
		p = root.getChild("body").getChild("lamp_l");
		p.xRot += -rad(2 + 2 * w(s, 2, .5F)) + .9F * Math.min(0, Math.min(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
		p.zRot += rad(4 * w(s, 2, .3F));
		p = root.getChild("left_leg").getChild("lamp_s");
		p.zRot += -rad(3 + 3 * w(s, 2, .6F));
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("runeband_b_r1", CubeListBuilder.create().texOffs(123, 0).addBox(-0.75F, -2.5F, -0.25F, 1.5F, 5.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(3.65F, 14.05F, -4.4F, 3.1007F, 0.0F, -1.1713F));
		body.addOrReplaceChild("runeband_r1", CubeListBuilder.create().texOffs(115, 0).addBox(-0.75F, -4.0F, -0.25F, 1.5F, 8.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.15F, 14.2F, -4.45F, -3.116F, 0.0F, -1.8561F));
		body.addOrReplaceChild("belt_x_r1", CubeListBuilder.create().texOffs(48, 0).addBox(-0.75F, -5.5F, -0.25F, 1.5F, 11.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 12.75F, -3.75F, -3.1416F, 0.0F, -1.4464F));
	}

	private static void lamp_r_0(PartDefinition lamp_r) {
		lamp_r.addOrReplaceChild("lr_c_r1", CubeListBuilder.create().texOffs(123, 15).addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 1.25F, -0.425F, -3.0215F, 0.0F, 3.1416F));
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("over_r1", CubeListBuilder.create().texOffs(24, 0).addBox(-3.45F, -0.15F, -4.25F, 3.5F, 6.5F, 8.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.1F, 1.0F, 0.0F, 0.0F, 0.0F, 0.1222F));
		right_leg.addOrReplaceChild("skirt_r1", CubeListBuilder.create().texOffs(0, 0).addBox(-3.3F, 0.0F, -4.0F, 4.0F, 9.0F, 8.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.1F, 1.0F, 0.0F, 0.0F, 0.0F, 0.1571F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("over_l_r1", CubeListBuilder.create().texOffs(24, 0).mirror().addBox(-0.05F, -0.15F, -4.25F, 3.5F, 6.5F, 8.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.1F, 1.0F, 0.0F, 0.0F, 0.0F, -0.1222F));
		left_leg.addOrReplaceChild("skirt_l_r1", CubeListBuilder.create().texOffs(0, 0).mirror().addBox(-0.7F, 0.0F, -4.0F, 4.0F, 9.0F, 8.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.1F, 1.0F, 0.0F, 0.0F, 0.0F, -0.1571F));
	}

	private static void lamp_s_0(PartDefinition lamp_s) {
		lamp_s.addOrReplaceChild("ls_c_r1", CubeListBuilder.create().texOffs(18, 20).addBox(-0.5F, -1.25F, -0.25F, 1.0F, 2.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.5F, 0.4F, 0.0F, -3.1416F, 0.0F, 2.4228F));
	}
}
