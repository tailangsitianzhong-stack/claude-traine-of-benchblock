import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 陽光の霧の狩装束: boots。形は sunlit_mist_boots.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SunlitMistBootsModel {
	private SunlitMistBootsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(103, 0).addBox(-2.725F, 7.6F, -3.0F, 4.5F, 3.5F, 6.0F, new CubeDeformation(0.0F)) .texOffs(56, 0).addBox(-3.065F, 6.95F, -3.25F, 5.0F, 3.5F, 6.5F, new CubeDeformation(0.02F)) .texOffs(0, 0).addBox(-3.175F, 11.05F, -6.55F, 5.0F, 1.0F, 10.0F, new CubeDeformation(0.04F)) .texOffs(15, 14).addBox(-2.7F, 11.4F, -7.1F, 4.0F, 0.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(54, 10).addBox(-2.9F, 9.7F, -6.3F, 4.5F, 1.5F, 3.0F, new CubeDeformation(0.0F)) .texOffs(87, 14).addBox(-2.4F, 10.15F, -6.85F, 3.5F, 1.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(115, 10).addBox(-2.4F, 9.3F, -5.95F, 3.5F, 0.5F, 3.0F, new CubeDeformation(0.04F)) .texOffs(102, 10).addBox(-2.95F, 9.9F, 1.3F, 4.5F, 1.5F, 2.0F, new CubeDeformation(0.0F)) .texOffs(30, 0).addBox(-3.625F, 5.5F, -3.75F, 5.5F, 2.0F, 7.5F, new CubeDeformation(0.02F)) .texOffs(79, 0).addBox(-3.3F, 5.9F, -3.5F, 5.0F, 2.5F, 7.0F, new CubeDeformation(0.04F)) .texOffs(25, 11).addBox(-1.4F, 6.75F, -3.95F, 1.0F, 1.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(15, 11).addBox(-1.55F, 7.45F, -5.0F, 2.0F, 2.5F, 0.5F, new CubeDeformation(0.02F)) .texOffs(25, 13).addBox(-1.05F, 8.2F, -5.35F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(69, 10).addBox(-2.55F, 6.7F, -4.85F, 4.0F, 4.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition right_wing = right_leg.addOrReplaceChild("right_wing", CubeListBuilder.create().texOffs(0, 11).addBox(-0.5F, -1.0F, -1.0F, 1.0F, 2.0F, 2.0F, new CubeDeformation(0.06F)) .texOffs(99, 14).addBox(-0.55F, -0.5F, -0.5F, 0.5F, 1.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offset(-3.45F, 9.8F, 1.7F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(103, 0).mirror().addBox(-1.775F, 7.6F, -3.0F, 4.5F, 3.5F, 6.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(56, 0).mirror().addBox(-1.935F, 6.95F, -3.25F, 5.0F, 3.5F, 6.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(0, 0).mirror().addBox(-1.825F, 11.05F, -6.55F, 5.0F, 1.0F, 10.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(15, 14).mirror().addBox(-1.3F, 11.4F, -7.1F, 4.0F, 0.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(54, 10).mirror().addBox(-1.6F, 9.7F, -6.3F, 4.5F, 1.5F, 3.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(87, 14).mirror().addBox(-1.1F, 10.15F, -6.85F, 3.5F, 1.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(115, 10).mirror().addBox(-1.1F, 9.3F, -5.95F, 3.5F, 0.5F, 3.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(102, 10).mirror().addBox(-1.55F, 9.9F, 1.3F, 4.5F, 1.5F, 2.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(30, 0).mirror().addBox(-1.875F, 5.5F, -3.75F, 5.5F, 2.0F, 7.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(79, 0).mirror().addBox(-1.7F, 5.9F, -3.5F, 5.0F, 2.5F, 7.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(25, 11).mirror().addBox(0.4F, 6.75F, -3.95F, 1.0F, 1.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(15, 11).mirror().addBox(-0.45F, 7.45F, -5.0F, 2.0F, 2.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(25, 13).mirror().addBox(0.05F, 8.2F, -5.35F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(69, 10).mirror().addBox(-1.45F, 6.7F, -4.85F, 4.0F, 4.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition left_wing = left_leg.addOrReplaceChild("left_wing", CubeListBuilder.create().texOffs(0, 11).mirror().addBox(-0.5F, -1.0F, -1.0F, 1.0F, 2.0F, 2.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(99, 14).mirror().addBox(0.05F, -0.5F, -0.5F, 0.5F, 1.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offset(3.45F, 9.8F, 1.7F));
		right_leg_0(right_leg);
		right_wing_0(right_wing);
		left_leg_0(left_leg);
		left_wing_0(left_wing);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("right_leg").getChild("right_wing");
		p.yRot += -rad(5 + 5 * w(s, 4, 0));
		p = root.getChild("left_leg").getChild("left_wing");
		p.yRot += rad(5 + 5 * w(s, 4, 0));
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("su_toe_2_t_r1", CubeListBuilder.create().texOffs(28, 14).addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(28, 13).addBox(2.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.9F, 9.3952F, -7.1435F, 0.6327F, 0.0F, 0.0F));
		right_leg.addOrReplaceChild("su_toe_2_r1", CubeListBuilder.create().texOffs(105, 14).addBox(-0.5F, -0.25F, -0.25F, 1.0F, 0.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(102, 14).addBox(2.0F, -0.25F, -0.25F, 1.0F, 0.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.9F, 9.7581F, -6.8774F, 0.6327F, 0.0F, 0.0F));
		right_leg.addOrReplaceChild("su_toe_1_t_r1", CubeListBuilder.create().texOffs(28, 11).addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.65F, 9.0928F, -7.3653F, 0.6327F, 0.0F, 0.0F));
		right_leg.addOrReplaceChild("su_toe_1_r1", CubeListBuilder.create().texOffs(96, 14).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-0.65F, 9.6371F, -6.9661F, 0.6327F, 0.0F, 0.0F));
		right_leg.addOrReplaceChild("anklet_r1", CubeListBuilder.create().texOffs(30, 10).addBox(-2.65F, -0.5F, -3.55F, 5.0F, 1.0F, 7.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.55F, 9.0F, 0.0F, 0.1745F, 0.0F, 0.0F));
		right_leg.addOrReplaceChild("instep_r1", CubeListBuilder.create().texOffs(87, 10).addBox(-2.69F, -0.8F, -1.3F, 5.0F, 1.5F, 2.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.55F, 9.6F, -3.5F, 0.2793F, 0.0F, 0.0F));
	}

	private static void right_wing_0(PartDefinition right_wing) {
		right_wing.addOrReplaceChild("su_heel_r1", CubeListBuilder.create().texOffs(78, 10).addBox(-2.0F, -2.0F, -0.25F, 4.0F, 4.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.35F, 0.0F, 0.0F, 0.0F, 1.5708F, 0.0F));
		right_wing.addOrReplaceChild("plume_2_r1", CubeListBuilder.create().texOffs(20, 11).addBox(-0.5F, -1.25F, -0.25F, 1.0F, 2.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.2095F, -0.8213F, 1.3688F, -1.6393F, -0.5404F, 1.5708F));
		right_wing.addOrReplaceChild("plume_1_r1", CubeListBuilder.create().texOffs(12, 11).addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.2333F, -1.558F, 1.3197F, -1.6603F, -0.868F, 1.5708F));
		right_wing.addOrReplaceChild("plume_0_r1", CubeListBuilder.create().texOffs(124, 0).addBox(-0.5F, -2.0F, -0.25F, 1.0F, 4.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.2694F, -2.2452F, 0.943F, -1.681F, -1.1732F, 1.5708F));
		right_wing.addOrReplaceChild("medal_1_r1", CubeListBuilder.create().texOffs(6, 11).addBox(-0.5F, -1.0F, -1.0F, 1.0F, 2.0F, 2.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, -0.7854F, 0.0F, 0.0F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("su_toe_2_t_l_r1", CubeListBuilder.create().texOffs(28, 14).mirror().addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(28, 13).mirror().addBox(-2.75F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.9F, 9.3952F, -7.1435F, 0.6327F, 0.0F, 0.0F));
		left_leg.addOrReplaceChild("su_toe_2_l_r1", CubeListBuilder.create().texOffs(105, 14).mirror().addBox(-0.5F, -0.25F, -0.25F, 1.0F, 0.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(102, 14).mirror().addBox(-3.0F, -0.25F, -0.25F, 1.0F, 0.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(1.9F, 9.7581F, -6.8774F, 0.6327F, 0.0F, 0.0F));
		left_leg.addOrReplaceChild("su_toe_1_t_l_r1", CubeListBuilder.create().texOffs(28, 11).mirror().addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.65F, 9.0928F, -7.3653F, 0.6327F, 0.0F, 0.0F));
		left_leg.addOrReplaceChild("su_toe_1_l_r1", CubeListBuilder.create().texOffs(96, 14).mirror().addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(0.65F, 9.6371F, -6.9661F, 0.6327F, 0.0F, 0.0F));
		left_leg.addOrReplaceChild("anklet_l_r1", CubeListBuilder.create().texOffs(30, 10).mirror().addBox(-2.35F, -0.5F, -3.55F, 5.0F, 1.0F, 7.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.55F, 9.0F, 0.0F, 0.1745F, 0.0F, 0.0F));
		left_leg.addOrReplaceChild("instep_l_r1", CubeListBuilder.create().texOffs(87, 10).mirror().addBox(-2.31F, -0.8F, -1.3F, 5.0F, 1.5F, 2.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.55F, 9.6F, -3.5F, 0.2793F, 0.0F, 0.0F));
	}

	private static void left_wing_0(PartDefinition left_wing) {
		left_wing.addOrReplaceChild("su_heel_l_r1", CubeListBuilder.create().texOffs(78, 10).mirror().addBox(-2.0F, -2.0F, -0.25F, 4.0F, 4.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(-0.35F, 0.0F, 0.0F, 0.0F, -1.5708F, 0.0F));
		left_wing.addOrReplaceChild("plume_2_l_r1", CubeListBuilder.create().texOffs(20, 11).mirror().addBox(-0.5F, -1.25F, -0.25F, 1.0F, 2.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.2095F, -0.8213F, 1.3688F, -1.6393F, 0.5404F, -1.5708F));
		left_wing.addOrReplaceChild("plume_1_l_r1", CubeListBuilder.create().texOffs(12, 11).mirror().addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.2333F, -1.558F, 1.3197F, -1.6603F, 0.868F, -1.5708F));
		left_wing.addOrReplaceChild("plume_0_l_r1", CubeListBuilder.create().texOffs(124, 0).mirror().addBox(-0.5F, -2.0F, -0.25F, 1.0F, 4.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.2694F, -2.2452F, 0.943F, -1.681F, 1.1732F, -1.5708F));
		left_wing.addOrReplaceChild("medal_1_l_r1", CubeListBuilder.create().texOffs(6, 11).mirror().addBox(-0.5F, -1.0F, -1.0F, 1.0F, 2.0F, 2.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, -0.7854F, 0.0F, 0.0F));
	}
}
