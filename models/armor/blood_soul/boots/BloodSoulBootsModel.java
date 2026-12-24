import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 血冥の魂シリーズ: boots。形は blood_soul_boots.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class BloodSoulBootsModel {
	private BloodSoulBootsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(96, 16).addBox(-3.025F, 7.0F, -3.25F, 5.0F, 4.0F, 6.5F, new CubeDeformation(0.0F)) .texOffs(96, 37).addBox(-3.225F, 6.55F, -3.5F, 5.0F, 1.0F, 7.0F, new CubeDeformation(0.02F)) .texOffs(96, 27).addBox(-3.675F, 4.65F, -4.0F, 5.5F, 2.0F, 8.0F, new CubeDeformation(0.04F)) .texOffs(87, 44).addBox(-2.0F, 4.1F, -5.0F, 3.0F, 2.5F, 1.5F, new CubeDeformation(0.06F)) .texOffs(119, 45).addBox(-1.25F, 7.1F, -4.3F, 1.5F, 2.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(0, 44).addBox(-3.175F, 10.6F, -7.7F, 5.0F, 1.5F, 6.0F, new CubeDeformation(0.04F)) .texOffs(22, 44).addBox(-3.125F, 10.55F, -2.1F, 5.0F, 1.5F, 6.0F, new CubeDeformation(0.06F)) .texOffs(44, 44).addBox(-2.6F, 9.05F, -7.0F, 4.0F, 2.0F, 3.5F, new CubeDeformation(0.0F)) .texOffs(74, 44).addBox(-2.35F, 8.7F, -6.45F, 3.5F, 0.5F, 3.0F, new CubeDeformation(0.02F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition right_ring = right_leg.addOrReplaceChild("right_ring", CubeListBuilder.create().texOffs(0, 0).addBox(-7.5F, -0.03F, -7.5F, 15.0F, 0.06F, 15.0F, new CubeDeformation(0.0F)) .texOffs(0, 16).addBox(-6.0F, -2.0F, -6.0F, 12.0F, 2.0F, 12.0F, new CubeDeformation(0.02F)), PartPose.offset(-0.6F, 11.94F, -2.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(96, 16).mirror().addBox(-1.975F, 7.0F, -3.25F, 5.0F, 4.0F, 6.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(96, 37).mirror().addBox(-1.775F, 6.55F, -3.5F, 5.0F, 1.0F, 7.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(96, 27).mirror().addBox(-1.825F, 4.65F, -4.0F, 5.5F, 2.0F, 8.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(87, 44).mirror().addBox(-1.0F, 4.1F, -5.0F, 3.0F, 2.5F, 1.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(119, 45).mirror().addBox(-0.25F, 7.1F, -4.3F, 1.5F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(0, 44).mirror().addBox(-1.825F, 10.6F, -7.7F, 5.0F, 1.5F, 6.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(22, 44).mirror().addBox(-1.875F, 10.55F, -2.1F, 5.0F, 1.5F, 6.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(44, 44).mirror().addBox(-1.4F, 9.05F, -7.0F, 4.0F, 2.0F, 3.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(74, 44).mirror().addBox(-1.15F, 8.7F, -6.45F, 3.5F, 0.5F, 3.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition left_ring = left_leg.addOrReplaceChild("left_ring", CubeListBuilder.create().texOffs(60, 0).addBox(-7.5F, -0.03F, -7.5F, 15.0F, 0.06F, 15.0F, new CubeDeformation(0.06F)) .texOffs(0, 30).addBox(-6.0F, -2.0F, -6.0F, 12.0F, 2.0F, 12.0F, new CubeDeformation(0.0F)), PartPose.offset(0.6F, 11.86F, -2.0F));
		right_leg_0(right_leg);
		right_ring_0(right_ring);
		left_leg_0(left_leg);
		left_ring_0(left_ring);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("right_leg").getChild("right_ring");
		p.yRot += rad(60 * s);
		p = root.getChild("left_leg").getChild("left_ring");
		p.yRot += -rad(60 * s);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("ving_2_r1", CubeListBuilder.create().texOffs(59, 48).addBox(-0.5F, -1.0F, -0.25F, 1.0F, 2.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.4F, 6.2F, 5.0F, -1.7086F, -0.9828F, 1.5708F));
		right_leg.addOrReplaceChild("ving_1_r1", CubeListBuilder.create().texOffs(108, 45).addBox(-0.75F, -1.5F, -0.5F, 1.5F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.05F, 7.7F, 3.8F, -1.7755F, -0.8442F, 1.5708F));
		right_leg.addOrReplaceChild("ving_0_r1", CubeListBuilder.create().texOffs(102, 45).addBox(-1.0F, -1.5F, -0.5F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.55F, 9.5F, 2.2F, -1.7755F, -0.8442F, 1.5708F));
		right_leg.addOrReplaceChild("wing_2_r1", CubeListBuilder.create().texOffs(124, 45).addBox(-0.5F, -1.25F, -0.25F, 1.0F, 2.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-5.05F, 1.3F, 2.75F, -1.7337F, -1.4056F, 1.5708F));
		right_leg.addOrReplaceChild("wing_1_r1", CubeListBuilder.create().texOffs(96, 45).addBox(-1.0F, -1.5F, -0.5F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.55F, 3.3F, 2.2F, -1.8614F, -1.222F, 1.5708F));
		right_leg.addOrReplaceChild("wing_0_r1", CubeListBuilder.create().texOffs(120, 37).addBox(-1.25F, -1.5F, -0.5F, 2.5F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.95F, 5.4F, 1.2F, -1.782F, -1.0304F, 1.5708F));
		right_leg.addOrReplaceChild("strap_r1", CubeListBuilder.create().texOffs(120, 41).addBox(-1.0F, -1.5F, -0.5F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.1F, 9.8F, -3.4F, 1.5708F, -0.9828F, -1.5708F));
		right_leg.addOrReplaceChild("instep_r1", CubeListBuilder.create().texOffs(59, 44).addBox(-2.6F, -0.75F, -1.2F, 5.0F, 1.5F, 2.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.5F, 8.8F, -4.0F, 0.3491F, 0.0F, 0.0F));
		right_leg.addOrReplaceChild("crest_d_r1", CubeListBuilder.create().texOffs(113, 45).addBox(-1.0F, -1.0F, -0.5F, 2.0F, 2.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.5F, 6.6F, -4.3F, 0.0F, 0.0F, 0.7854F));
	}

	private static void right_ring_0(PartDefinition right_ring) {
		right_ring.addOrReplaceChild("right_flame_1_r1", CubeListBuilder.create().texOffs(48, 16).addBox(-6.0F, -1.0F, -6.0F, 12.0F, 2.0F, 12.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, -1.0F, 0.0F, 0.0F, 0.7854F, 0.0F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("ving_2_l_r1", CubeListBuilder.create().texOffs(59, 48).mirror().addBox(-0.5F, -1.0F, -0.25F, 1.0F, 2.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.4F, 6.2F, 5.0F, -1.7086F, 0.9828F, -1.5708F));
		left_leg.addOrReplaceChild("ving_1_l_r1", CubeListBuilder.create().texOffs(108, 45).mirror().addBox(-0.75F, -1.5F, -0.5F, 1.5F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.05F, 7.7F, 3.8F, -1.7755F, 0.8442F, -1.5708F));
		left_leg.addOrReplaceChild("ving_0_l_r1", CubeListBuilder.create().texOffs(102, 45).mirror().addBox(-1.0F, -1.5F, -0.5F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.55F, 9.5F, 2.2F, -1.7755F, 0.8442F, -1.5708F));
		left_leg.addOrReplaceChild("wing_2_l_r1", CubeListBuilder.create().texOffs(124, 45).mirror().addBox(-0.5F, -1.25F, -0.25F, 1.0F, 2.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(5.05F, 1.3F, 2.75F, -1.7337F, 1.4056F, -1.5708F));
		left_leg.addOrReplaceChild("wing_1_l_r1", CubeListBuilder.create().texOffs(96, 45).mirror().addBox(-1.0F, -1.5F, -0.5F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.55F, 3.3F, 2.2F, -1.8614F, 1.222F, -1.5708F));
		left_leg.addOrReplaceChild("wing_0_l_r1", CubeListBuilder.create().texOffs(120, 37).mirror().addBox(-1.25F, -1.5F, -0.5F, 2.5F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.95F, 5.4F, 1.2F, -1.782F, 1.0304F, -1.5708F));
		left_leg.addOrReplaceChild("strap_l_r1", CubeListBuilder.create().texOffs(120, 41).mirror().addBox(-1.0F, -1.5F, -0.5F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.1F, 9.8F, -3.4F, 1.5708F, 0.9828F, 1.5708F));
		left_leg.addOrReplaceChild("instep_l_r1", CubeListBuilder.create().texOffs(59, 44).mirror().addBox(-2.4F, -0.75F, -1.2F, 5.0F, 1.5F, 2.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.5F, 8.8F, -4.0F, 0.3491F, 0.0F, 0.0F));
		left_leg.addOrReplaceChild("crest_d_l_r1", CubeListBuilder.create().texOffs(113, 45).mirror().addBox(-1.0F, -1.0F, -0.5F, 2.0F, 2.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.5F, 6.6F, -4.3F, 0.0F, 0.0F, -0.7854F));
	}

	private static void left_ring_0(PartDefinition left_ring) {
		left_ring.addOrReplaceChild("left_flame_1_r1", CubeListBuilder.create().texOffs(48, 30).addBox(-6.0F, -1.0F, -6.0F, 12.0F, 2.0F, 12.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, -1.0F, 0.0F, 0.0F, 0.7854F, 0.0F));
	}
}
