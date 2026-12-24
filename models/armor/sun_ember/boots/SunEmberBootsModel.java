import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 陽鉄の熾火シリーズ: boots。形は sun_ember_boots.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SunEmberBootsModel {
	private SunEmberBootsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(0, 16).addBox(-2.75F, 5.35F, -2.65F, 4.5F, 5.0F, 5.5F, new CubeDeformation(0.0F)) .texOffs(113, 20).addBox(-2.5F, 4.5F, -3.65F, 4.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(84, 21).addBox(-2.5F, 4.5F, 2.8F, 4.0F, 2.0F, 1.0F, new CubeDeformation(0.04F)) .texOffs(63, 16).addBox(-3.7F, 4.5F, -2.15F, 1.0F, 2.0F, 4.5F, new CubeDeformation(0.06F)) .texOffs(74, 16).addBox(1.36F, 4.5F, -2.15F, 0.5F, 2.0F, 4.5F, new CubeDeformation(0.0F)) .texOffs(124, 4).addBox(-3.05F, 4.8F, -3.1F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(123, 7).addBox(-3.05F, 4.8F, 2.2F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.04F)) .texOffs(94, 21).addBox(-3.125F, 8.4F, -3.6F, 5.0F, 1.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(84, 16).addBox(-3.225F, 10.55F, 0.6F, 5.0F, 1.5F, 3.0F, new CubeDeformation(0.04F)) .texOffs(44, 16).addBox(-2.5F, 9.5F, -4.85F, 4.0F, 2.0F, 5.5F, new CubeDeformation(0.0F)) .texOffs(100, 16).addBox(-2.5F, 8.8F, -7.05F, 4.0F, 2.5F, 2.5F, new CubeDeformation(0.02F)) .texOffs(20, 16).addBox(-3.075F, 10.9F, -7.55F, 5.0F, 1.0F, 7.0F, new CubeDeformation(0.04F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition right_swirl = right_leg.addOrReplaceChild("right_swirl", CubeListBuilder.create().texOffs(0, 0).addBox(-7.5F, -0.03F, -7.5F, 15.0F, 0.06F, 15.0F, new CubeDeformation(0.04F)), PartPose.offset(-0.6F, 11.94F, -2.5F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(0, 16).mirror().addBox(-1.75F, 5.35F, -2.65F, 4.5F, 5.0F, 5.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(113, 20).mirror().addBox(-1.5F, 4.5F, -3.65F, 4.0F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(84, 21).mirror().addBox(-1.5F, 4.5F, 2.8F, 4.0F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(63, 16).mirror().addBox(2.7F, 4.5F, -2.15F, 1.0F, 2.0F, 4.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(74, 16).mirror().addBox(-1.86F, 4.5F, -2.15F, 0.5F, 2.0F, 4.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(124, 4).mirror().addBox(2.05F, 4.8F, -3.1F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(123, 7).mirror().addBox(2.05F, 4.8F, 2.2F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(94, 21).mirror().addBox(-1.875F, 8.4F, -3.6F, 5.0F, 1.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(84, 16).mirror().addBox(-1.775F, 10.55F, 0.6F, 5.0F, 1.5F, 3.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(44, 16).mirror().addBox(-1.5F, 9.5F, -4.85F, 4.0F, 2.0F, 5.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(100, 16).mirror().addBox(-1.5F, 8.8F, -7.05F, 4.0F, 2.5F, 2.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(20, 16).mirror().addBox(-1.925F, 10.9F, -7.55F, 5.0F, 1.0F, 7.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition left_swirl = left_leg.addOrReplaceChild("left_swirl", CubeListBuilder.create().texOffs(60, 0).addBox(-7.5F, -0.03F, -7.5F, 15.0F, 0.06F, 15.0F, new CubeDeformation(0.06F)), PartPose.offset(0.6F, 11.86F, -2.5F));
		right_leg_0(right_leg);
		left_leg_0(left_leg);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("right_leg").getChild("right_swirl");
		p.yRot += rad(120 * s);
		p = root.getChild("left_leg").getChild("left_swirl");
		p.yRot += -rad(120 * s);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("instep_r1", CubeListBuilder.create().texOffs(113, 16).addBox(-2.0F, -1.25F, -0.5F, 4.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.5F, 9.4F, -3.95F, 2.0152F, 0.0F, 0.0F));
		right_leg.addOrReplaceChild("brace_b_r1", CubeListBuilder.create().texOffs(124, 0).addBox(-0.75F, -1.5F, -0.25F, 1.5F, 3.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.1F, 9.85F, 1.2F, 1.5708F, 0.8551F, -1.5708F));
		right_leg.addOrReplaceChild("brace_f_r1", CubeListBuilder.create().texOffs(120, 0).addBox(-0.5F, -1.75F, -0.5F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.1F, 9.5F, -2.0F, -1.5708F, 0.8685F, 1.5708F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("instep_l_r1", CubeListBuilder.create().texOffs(113, 16).mirror().addBox(-2.0F, -1.25F, -0.5F, 4.0F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.5F, 9.4F, -3.95F, 2.0152F, 0.0F, 0.0F));
		left_leg.addOrReplaceChild("brace_b_l_r1", CubeListBuilder.create().texOffs(124, 0).mirror().addBox(-0.75F, -1.5F, -0.25F, 1.5F, 3.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.1F, 9.85F, 1.2F, 1.5708F, -0.8551F, 1.5708F));
		left_leg.addOrReplaceChild("brace_f_l_r1", CubeListBuilder.create().texOffs(120, 0).mirror().addBox(-0.5F, -1.75F, -0.5F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.1F, 9.5F, -2.0F, -1.5708F, -0.8685F, -1.5708F));
	}
}
