import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 枯王シリーズ: boots。形は withered_king_boots.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class WitheredKingBootsModel {
	private WitheredKingBootsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(16, 0).addBox(-3.025F, 5.5F, -2.05F, 5.0F, 5.5F, 5.5F, new CubeDeformation(0.0F)) .texOffs(67, 0).addBox(-2.765F, 6.4F, -3.55F, 4.5F, 4.0F, 3.0F, new CubeDeformation(0.02F)) .texOffs(102, 0).addBox(-3.165F, 5.625F, -0.825F, 5.0F, 1.5F, 4.5F, new CubeDeformation(0.04F)) .texOffs(102, 6).addBox(-3.165F, 7.825F, -0.775F, 5.0F, 1.0F, 4.5F, new CubeDeformation(0.06F)) .texOffs(67, 7).addBox(-3.165F, 9.225F, -0.725F, 5.0F, 1.0F, 4.5F, new CubeDeformation(0.0F)) .texOffs(82, 0).addBox(-2.55F, 5.3F, -2.85F, 4.0F, 1.0F, 6.0F, new CubeDeformation(0.02F)) .texOffs(86, 7).addBox(-2.55F, 5.0F, -4.55F, 4.0F, 4.0F, 0.5F, new CubeDeformation(0.04F)) .texOffs(98, 12).addBox(-2.05F, 6.0F, -4.3F, 3.0F, 2.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(121, 0).addBox(-0.8F, 5.75F, -4.8F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(37, 0).addBox(-3.125F, 11.1F, -6.4F, 5.0F, 1.0F, 10.0F, new CubeDeformation(0.02F)) .texOffs(86, 12).addBox(-2.6F, 10.0F, -6.65F, 4.0F, 1.5F, 2.0F, new CubeDeformation(0.0F)) .texOffs(121, 3).addBox(-1.85F, 10.55F, -7.3F, 2.5F, 1.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(47, 11).addBox(-3.125F, 10.3F, 1.35F, 5.0F, 1.0F, 2.5F, new CubeDeformation(0.04F)) .texOffs(0, 0).addBox(-4.0F, 5.6F, -3.5F, 0.5F, 6.0F, 7.5F, new CubeDeformation(0.04F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(16, 0).mirror().addBox(-1.975F, 5.5F, -2.05F, 5.0F, 5.5F, 5.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(67, 0).mirror().addBox(-1.735F, 6.4F, -3.55F, 4.5F, 4.0F, 3.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(102, 0).mirror().addBox(-1.835F, 5.625F, -0.825F, 5.0F, 1.5F, 4.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(102, 6).mirror().addBox(-1.835F, 7.825F, -0.775F, 5.0F, 1.0F, 4.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(67, 7).mirror().addBox(-1.835F, 9.225F, -0.725F, 5.0F, 1.0F, 4.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(82, 0).mirror().addBox(-1.45F, 5.3F, -2.85F, 4.0F, 1.0F, 6.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(86, 7).mirror().addBox(-1.45F, 5.0F, -4.55F, 4.0F, 4.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(98, 12).mirror().addBox(-0.95F, 6.0F, -4.3F, 3.0F, 2.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(121, 0).mirror().addBox(0.3F, 5.75F, -4.8F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(37, 0).mirror().addBox(-1.875F, 11.1F, -6.4F, 5.0F, 1.0F, 10.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(86, 12).mirror().addBox(-1.4F, 10.0F, -6.65F, 4.0F, 1.5F, 2.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(121, 3).mirror().addBox(-0.65F, 10.55F, -7.3F, 2.5F, 1.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(47, 11).mirror().addBox(-1.875F, 10.3F, 1.35F, 5.0F, 1.0F, 2.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(0, 0).mirror().addBox(3.5F, 5.6F, -3.5F, 0.5F, 6.0F, 7.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		right_leg_0(right_leg);
		left_leg_0(left_leg);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("root_c_1_r1", CubeListBuilder.create().texOffs(123, 0).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.7F, 8.3F, -3.6F, 0.5584F, 0.0F, 2.4669F));
		right_leg.addOrReplaceChild("root_c_0_r1", CubeListBuilder.create().texOffs(123, 0).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.3F, 7.3F, -2.6F, 0.8393F, 0.0F, 2.7611F));
		right_leg.addOrReplaceChild("root_a_2_r1", CubeListBuilder.create().texOffs(123, 0).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.4F, 7.0F, 1.0F, 0.0F, 0.0F, -0.1244F));
		right_leg.addOrReplaceChild("root_a_1_r1", CubeListBuilder.create().texOffs(125, 0).addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.0F, 8.7F, 1.1F, 0.105F, 0.0F, -0.3217F));
		right_leg.addOrReplaceChild("root_a_0_r1", CubeListBuilder.create().texOffs(123, 0).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.55F, 10.4F, 1.3F, 0.1222F, 0.0F, -0.1853F));
		right_leg.addOrReplaceChild("sab_b_r1", CubeListBuilder.create().texOffs(32, 11).addBox(-2.6F, -0.8F, -1.25F, 5.0F, 1.5F, 2.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.55F, 10.2F, -4.6F, 0.2443F, 0.0F, 0.0F));
		right_leg.addOrReplaceChild("sab_a_r1", CubeListBuilder.create().texOffs(16, 11).addBox(-2.95F, -0.75F, -1.25F, 5.5F, 1.5F, 2.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.55F, 9.6F, -3.3F, 0.3142F, 0.0F, 0.0F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("root_c_1_l_r1", CubeListBuilder.create().texOffs(123, 0).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(2.7F, 8.3F, -3.6F, 0.5584F, 0.0F, -2.4669F));
		left_leg.addOrReplaceChild("root_c_0_l_r1", CubeListBuilder.create().texOffs(123, 0).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.3F, 7.3F, -2.6F, 0.8393F, 0.0F, -2.7611F));
		left_leg.addOrReplaceChild("root_a_2_l_r1", CubeListBuilder.create().texOffs(123, 0).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.4F, 7.0F, 1.0F, 0.0F, 0.0F, 0.1244F));
		left_leg.addOrReplaceChild("root_a_1_l_r1", CubeListBuilder.create().texOffs(125, 0).mirror().addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.0F, 8.7F, 1.1F, 0.105F, 0.0F, 0.3217F));
		left_leg.addOrReplaceChild("root_a_0_l_r1", CubeListBuilder.create().texOffs(123, 0).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.55F, 10.4F, 1.3F, 0.1222F, 0.0F, 0.1853F));
		left_leg.addOrReplaceChild("sab_b_l_r1", CubeListBuilder.create().texOffs(32, 11).mirror().addBox(-2.4F, -0.8F, -1.25F, 5.0F, 1.5F, 2.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.55F, 10.2F, -4.6F, 0.2443F, 0.0F, 0.0F));
		left_leg.addOrReplaceChild("sab_a_l_r1", CubeListBuilder.create().texOffs(16, 11).mirror().addBox(-2.55F, -0.75F, -1.25F, 5.5F, 1.5F, 2.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.55F, 9.6F, -3.3F, 0.3142F, 0.0F, 0.0F));
	}
}
