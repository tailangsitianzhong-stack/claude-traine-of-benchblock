import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 大晶の霊廟シリーズ: leggings。形は great_crystal_leggings.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class GreatCrystalLeggingsModel {
	private GreatCrystalLeggingsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(57, 0).addBox(-5.0F, 11.45F, -3.5F, 10.0F, 1.0F, 7.0F, new CubeDeformation(0.04F)) .texOffs(57, 8).addBox(-4.75F, 12.2F, -3.25F, 9.5F, 1.5F, 6.5F, new CubeDeformation(0.06F)) .texOffs(91, 0).addBox(-5.0F, 13.45F, -3.5F, 10.0F, 1.0F, 7.0F, new CubeDeformation(0.0F)) .texOffs(21, 18).addBox(-4.6F, 12.25F, -3.65F, 3.0F, 1.5F, 0.3F, new CubeDeformation(0.02F)) .texOffs(120, 18).addBox(-4.6F, 12.25F, 3.35F, 3.0F, 1.5F, 0.3F, new CubeDeformation(0.04F)) .texOffs(33, 19).addBox(1.6F, 12.25F, -3.65F, 3.0F, 1.5F, 0.3F, new CubeDeformation(0.06F)) .texOffs(40, 19).addBox(1.6F, 12.25F, 3.35F, 3.0F, 1.5F, 0.3F, new CubeDeformation(0.0F)) .texOffs(61, 16).addBox(-1.5F, 12.3F, -4.7F, 3.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(123, 13).addBox(-1.0F, 11.3F, -5.0F, 2.0F, 4.0F, 0.2F, new CubeDeformation(0.0F)) .texOffs(81, 16).addBox(-1.0F, 12.45F, 3.35F, 2.0F, 1.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(102, 16).addBox(-0.75F, 11.95F, 4.35F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition tabard = body.addOrReplaceChild("tabard", CubeListBuilder.create().texOffs(110, 8).addBox(-1.5F, 2.25F, -4.4F, 3.0F, 5.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(118, 8).addBox(-1.0F, 2.5F, -4.55F, 2.0F, 6.5F, 0.2F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, 12.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(0, 0).addBox(-2.0F, 0.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.25F)) .texOffs(34, 0).addBox(-2.9F, 1.0F, -3.25F, 5.0F, 4.5F, 6.5F, new CubeDeformation(0.02F)) .texOffs(89, 8).addBox(-2.625F, 3.15F, -3.0F, 4.5F, 2.0F, 6.0F, new CubeDeformation(0.04F)) .texOffs(16, 0).addBox(-2.225F, 5.25F, -2.5F, 4.0F, 6.5F, 5.0F, new CubeDeformation(0.06F)) .texOffs(34, 11).addBox(-2.725F, 5.8F, -3.0F, 4.5F, 1.5F, 6.0F, new CubeDeformation(0.0F)) .texOffs(0, 16).addBox(-2.625F, 9.4F, -3.0F, 4.5F, 1.5F, 6.0F, new CubeDeformation(0.02F)) .texOffs(69, 16).addBox(-1.25F, 5.75F, -4.1F, 2.0F, 1.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(110, 15).addBox(-1.0F, 5.0F, -4.3F, 1.5F, 3.0F, 0.2F, new CubeDeformation(0.0F)) .texOffs(123, 8).addBox(-2.7F, 2.45F, -4.0F, 2.0F, 4.5F, 0.5F, new CubeDeformation(0.04F)) .texOffs(29, 12).addBox(-2.7F, 2.45F, 3.5F, 2.0F, 4.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(0, 0).mirror().addBox(-2.0F, 0.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.26F)).mirror(false) .texOffs(34, 0).mirror().addBox(-2.1F, 1.0F, -3.25F, 5.0F, 4.5F, 6.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(89, 8).mirror().addBox(-1.875F, 3.15F, -3.0F, 4.5F, 2.0F, 6.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(16, 0).mirror().addBox(-1.775F, 5.25F, -2.5F, 4.0F, 6.5F, 5.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(34, 11).mirror().addBox(-1.775F, 5.8F, -3.0F, 4.5F, 1.5F, 6.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(0, 16).mirror().addBox(-1.875F, 9.4F, -3.0F, 4.5F, 1.5F, 6.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(69, 16).mirror().addBox(-0.75F, 5.75F, -4.1F, 2.0F, 1.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(110, 15).mirror().addBox(-0.5F, 5.0F, -4.3F, 1.5F, 3.0F, 0.2F, new CubeDeformation(0.01F)).mirror(false) .texOffs(123, 8).mirror().addBox(0.7F, 2.45F, -4.0F, 2.0F, 4.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(29, 12).mirror().addBox(0.7F, 2.45F, 3.5F, 2.0F, 4.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		body_0(body);
		tabard_0(tabard);
		right_leg_0(right_leg);
		left_leg_0(left_leg);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("body").getChild("tabard");
		p.xRot += -rad(1.5F + 1.5F * w(s, 2, .3F)) + .9F * Math.min(0, Math.min(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("rear_d_r1", CubeListBuilder.create().texOffs(97, 16).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(-0.03F)), PartPose.offsetAndRotation(0.0F, 13.9F, 3.85F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("rear_u_r1", CubeListBuilder.create().texOffs(97, 16).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 12.5F, 3.85F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("buckle_d_r1", CubeListBuilder.create().texOffs(75, 16).addBox(-1.0F, -1.0F, -0.5F, 2.0F, 2.0F, 1.0F, new CubeDeformation(-0.03F)), PartPose.offsetAndRotation(0.0F, 14.4F, -4.2F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("buckle_u_r1", CubeListBuilder.create().texOffs(75, 16).addBox(-1.0F, -1.0F, -0.5F, 2.0F, 2.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 12.2F, -4.2F, 0.0F, 0.0F, 0.7854F));
	}

	private static void tabard_0(PartDefinition tabard) {
		tabard.addOrReplaceChild("tab_t_r1", CubeListBuilder.create().texOffs(87, 16).addBox(-1.0F, -1.0F, -0.25F, 2.0F, 2.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 7.8F, -3.9F, 0.0F, 0.0F, 0.7854F));
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("loop_b_r1", CubeListBuilder.create().texOffs(29, 17).addBox(-0.5F, -0.75F, -0.5F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.7F, 2.5F, 3.65F, 0.1244F, 0.0F, 0.0F));
		right_leg.addOrReplaceChild("loop_f_r1", CubeListBuilder.create().texOffs(106, 16).addBox(-0.5F, -0.75F, -0.5F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.7F, 2.5F, -3.65F, -3.0172F, 0.0F, 3.1416F));
		right_leg.addOrReplaceChild("tasset_t_r1", CubeListBuilder.create().texOffs(55, 16).addBox(-0.4999F, -1.0F, -1.0F, 1.0F, 2.0F, 2.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.0091F, 7.1638F, 0.0F, -0.7854F, 0.0F, -2.8501F));
		right_leg.addOrReplaceChild("tasset_r1", CubeListBuilder.create().texOffs(21, 12).addBox(-1.5F, -2.5F, -0.5F, 3.0F, 5.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.3339F, 4.9129F, 0.0F, 2.8501F, 1.5708F, 0.0F));
		right_leg.addOrReplaceChild("link_r1", CubeListBuilder.create().texOffs(114, 15).addBox(-0.75F, -1.0F, -0.75F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.4868F, 2.2226F, 0.0F, 2.8061F, 1.5708F, 0.0F));
		right_leg.addOrReplaceChild("knee_d_r1", CubeListBuilder.create().texOffs(92, 16).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(-0.03F)), PartPose.offsetAndRotation(-0.25F, 7.3F, -3.6F, 0.0F, 0.0F, 0.7854F));
		right_leg.addOrReplaceChild("knee_u_r1", CubeListBuilder.create().texOffs(92, 16).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.25F, 5.7F, -3.6F, 0.0F, 0.0F, 0.7854F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("loop_b_l_r1", CubeListBuilder.create().texOffs(29, 17).mirror().addBox(-0.5F, -0.75F, -0.5F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(1.7F, 2.5F, 3.65F, 0.1244F, 0.0F, 0.0F));
		left_leg.addOrReplaceChild("loop_f_l_r1", CubeListBuilder.create().texOffs(106, 16).mirror().addBox(-0.5F, -0.75F, -0.5F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(1.7F, 2.5F, -3.65F, -3.0172F, 0.0F, -3.1416F));
		left_leg.addOrReplaceChild("tasset_t_l_r1", CubeListBuilder.create().texOffs(55, 16).mirror().addBox(-0.5001F, -1.0F, -1.0F, 1.0F, 2.0F, 2.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.0091F, 7.1638F, 0.0F, -0.7854F, 0.0F, 2.8501F));
		left_leg.addOrReplaceChild("tasset_l_r1", CubeListBuilder.create().texOffs(21, 12).mirror().addBox(-1.5F, -2.5F, -0.5F, 3.0F, 5.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.3339F, 4.9129F, 0.0F, 2.8501F, -1.5708F, 0.0F));
		left_leg.addOrReplaceChild("link_l_r1", CubeListBuilder.create().texOffs(114, 15).mirror().addBox(-0.75F, -1.0F, -0.75F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.4868F, 2.2226F, 0.0F, 2.8061F, -1.5708F, 0.0F));
		left_leg.addOrReplaceChild("knee_d_l_r1", CubeListBuilder.create().texOffs(92, 16).mirror().addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(-0.02F)).mirror(false), PartPose.offsetAndRotation(0.25F, 7.3F, -3.6F, 0.0F, 0.0F, -0.7854F));
		left_leg.addOrReplaceChild("knee_u_l_r1", CubeListBuilder.create().texOffs(92, 16).mirror().addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.25F, 5.7F, -3.6F, 0.0F, 0.0F, -0.7854F));
	}
}
