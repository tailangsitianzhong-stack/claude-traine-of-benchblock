import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 大晶の霊廟シリーズ: boots。形は great_crystal_boots.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class GreatCrystalBootsModel {
	private GreatCrystalBootsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(0, 16).addBox(-3.025F, 6.1F, -2.95F, 5.0F, 5.0F, 6.0F, new CubeDeformation(0.0F)) .texOffs(22, 16).addBox(-3.625F, 4.8F, -3.7F, 5.5F, 1.5F, 7.5F, new CubeDeformation(0.02F)) .texOffs(48, 16).addBox(-3.175F, 6.0F, -3.5F, 5.0F, 1.0F, 7.0F, new CubeDeformation(0.04F)) .texOffs(48, 24).addBox(-1.85F, 5.45F, -4.8F, 2.5F, 1.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(114, 21).addBox(-1.35F, 4.7F, -5.05F, 1.5F, 3.0F, 0.2F, new CubeDeformation(0.0F)) .texOffs(55, 24).addBox(-1.1F, 7.7F, -4.6F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(72, 23).addBox(-2.85F, 9.2F, -7.05F, 4.5F, 2.0F, 4.0F, new CubeDeformation(0.0F)) .texOffs(114, 16).addBox(-2.35F, 8.55F, -6.45F, 3.5F, 1.0F, 3.5F, new CubeDeformation(0.02F)) .texOffs(72, 16).addBox(-3.125F, 10.6F, -7.5F, 5.0F, 1.5F, 5.5F, new CubeDeformation(0.04F)) .texOffs(93, 16).addBox(-3.175F, 10.9F, -1.95F, 5.0F, 1.0F, 5.5F, new CubeDeformation(0.06F)) .texOffs(89, 23).addBox(-3.075F, 8.5F, -4.25F, 5.0F, 1.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(102, 23).addBox(-2.6F, 9.0F, 3.0F, 4.0F, 2.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition right_swirl = right_leg.addOrReplaceChild("right_swirl", CubeListBuilder.create().texOffs(0, 0).addBox(-7.5F, -0.03F, -7.5F, 15.0F, 0.06F, 15.0F, new CubeDeformation(0.0F)), PartPose.offset(-0.6F, 11.94F, -2.5F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(0, 16).mirror().addBox(-1.975F, 6.1F, -2.95F, 5.0F, 5.0F, 6.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(22, 16).mirror().addBox(-1.875F, 4.8F, -3.7F, 5.5F, 1.5F, 7.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(48, 16).mirror().addBox(-1.825F, 6.0F, -3.5F, 5.0F, 1.0F, 7.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(48, 24).mirror().addBox(-0.65F, 5.45F, -4.8F, 2.5F, 1.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(114, 21).mirror().addBox(-0.15F, 4.7F, -5.05F, 1.5F, 3.0F, 0.2F, new CubeDeformation(0.01F)).mirror(false) .texOffs(55, 24).mirror().addBox(0.1F, 7.7F, -4.6F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(72, 23).mirror().addBox(-1.65F, 9.2F, -7.05F, 4.5F, 2.0F, 4.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(114, 16).mirror().addBox(-1.15F, 8.55F, -6.45F, 3.5F, 1.0F, 3.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(72, 16).mirror().addBox(-1.875F, 10.6F, -7.5F, 5.0F, 1.5F, 5.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(93, 16).mirror().addBox(-1.825F, 10.9F, -1.95F, 5.0F, 1.0F, 5.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(89, 23).mirror().addBox(-1.925F, 8.5F, -4.25F, 5.0F, 1.0F, 1.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(102, 23).mirror().addBox(-1.4F, 9.0F, 3.0F, 4.0F, 2.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition left_swirl = left_leg.addOrReplaceChild("left_swirl", CubeListBuilder.create().texOffs(60, 0).addBox(-7.5F, -0.03F, -7.5F, 15.0F, 0.06F, 15.0F, new CubeDeformation(0.02F)), PartPose.offset(0.6F, 11.86F, -2.5F));
		right_leg_0(right_leg);
		left_leg_0(left_leg);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("right_leg").getChild("right_swirl");
		p.yRot += rad(60 * s);
		p = root.getChild("left_leg").getChild("left_swirl");
		p.yRot += -rad(60 * s);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("brace_r1", CubeListBuilder.create().texOffs(120, 0).addBox(-0.75F, -2.75F, -0.5F, 1.5F, 5.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.2F, 9.35F, 0.9F, -1.5708F, -0.7999F, 1.5708F));
		right_leg.addOrReplaceChild("strap_s_r1", CubeListBuilder.create().texOffs(118, 21).addBox(-0.75F, -1.5F, -0.5F, 1.5F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.1F, 9.9F, -3.05F, -1.6155F, 1.2215F, 1.7682F));
		right_leg.addOrReplaceChild("gem_d_r1", CubeListBuilder.create().texOffs(123, 21).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(-0.03F)), PartPose.offsetAndRotation(-0.6F, 7.0F, -4.3F, 0.0F, 0.0F, 0.7854F));
		right_leg.addOrReplaceChild("gem_u_r1", CubeListBuilder.create().texOffs(123, 21).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.6F, 5.4F, -4.3F, 0.0F, 0.0F, 0.7854F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("brace_l_r1", CubeListBuilder.create().texOffs(120, 0).mirror().addBox(-0.75F, -2.75F, -0.5F, 1.5F, 5.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.2F, 9.35F, 0.9F, -1.5708F, 0.7999F, -1.5708F));
		left_leg.addOrReplaceChild("strap_s_l_r1", CubeListBuilder.create().texOffs(118, 21).mirror().addBox(-0.75F, -1.5F, -0.5F, 1.5F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.1F, 9.9F, -3.05F, -1.6155F, -1.2215F, -1.7682F));
		left_leg.addOrReplaceChild("gem_d_l_r1", CubeListBuilder.create().texOffs(123, 21).mirror().addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(-0.02F)).mirror(false), PartPose.offsetAndRotation(0.6F, 7.0F, -4.3F, 0.0F, 0.0F, -0.7854F));
		left_leg.addOrReplaceChild("gem_u_l_r1", CubeListBuilder.create().texOffs(123, 21).mirror().addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.6F, 5.4F, -4.3F, 0.0F, 0.0F, -0.7854F));
	}
}
