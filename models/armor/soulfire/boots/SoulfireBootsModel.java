import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 魂火シリーズ: boots。形は soulfire_boots.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SoulfireBootsModel {
	private SoulfireBootsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(92, 0).addBox(-2.725F, 7.6F, -3.0F, 4.5F, 3.5F, 6.0F, new CubeDeformation(0.0F)) .texOffs(69, 0).addBox(-3.065F, 6.95F, -3.25F, 5.0F, 3.5F, 6.5F, new CubeDeformation(0.02F)) .texOffs(13, 0).addBox(-3.175F, 11.05F, -6.55F, 5.0F, 1.0F, 10.0F, new CubeDeformation(0.04F)) .texOffs(13, 11).addBox(-2.7F, 11.4F, -7.1F, 4.0F, 0.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(113, 6).addBox(-2.9F, 9.7F, -6.3F, 4.5F, 1.5F, 3.0F, new CubeDeformation(0.0F)) .texOffs(104, 10).addBox(-2.4F, 10.15F, -6.85F, 3.5F, 1.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(91, 10).addBox(-2.4F, 9.3F, -5.95F, 3.5F, 0.5F, 3.0F, new CubeDeformation(0.04F)) .texOffs(68, 10).addBox(-2.95F, 9.9F, 1.3F, 4.5F, 1.5F, 2.0F, new CubeDeformation(0.0F)) .texOffs(43, 0).addBox(-3.65F, 5.45F, -3.75F, 5.5F, 2.5F, 7.5F, new CubeDeformation(0.0F)) .texOffs(23, 11).addBox(-1.4F, 6.55F, -3.85F, 1.0F, 1.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition right_fire = right_leg.addOrReplaceChild("right_fire", CubeListBuilder.create().texOffs(0, 0).addBox(-3.3F, -5.1F, -2.6F, 0.5F, 5.5F, 6.0F, new CubeDeformation(0.06F)) .texOffs(81, 10).addBox(-2.55F, -3.6F, -4.25F, 4.5F, 3.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(43, 10).addBox(-2.65F, -3.5F, 4.45F, 4.5F, 4.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(26, 11).addBox(-4.2F, -6.05F, -1.05F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(28, 11).addBox(-1.4F, -6.45F, -3.85F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(-0.55F, 10.6F, -1.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(92, 0).mirror().addBox(-1.775F, 7.6F, -3.0F, 4.5F, 3.5F, 6.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(69, 0).mirror().addBox(-1.935F, 6.95F, -3.25F, 5.0F, 3.5F, 6.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(13, 0).mirror().addBox(-1.825F, 11.05F, -6.55F, 5.0F, 1.0F, 10.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(13, 11).mirror().addBox(-1.3F, 11.4F, -7.1F, 4.0F, 0.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(113, 6).mirror().addBox(-1.6F, 9.7F, -6.3F, 4.5F, 1.5F, 3.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(104, 10).mirror().addBox(-1.1F, 10.15F, -6.85F, 3.5F, 1.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(91, 10).mirror().addBox(-1.1F, 9.3F, -5.95F, 3.5F, 0.5F, 3.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(68, 10).mirror().addBox(-1.55F, 9.9F, 1.3F, 4.5F, 1.5F, 2.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(43, 0).mirror().addBox(-1.85F, 5.45F, -3.75F, 5.5F, 2.5F, 7.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(23, 11).mirror().addBox(0.4F, 6.55F, -3.85F, 1.0F, 1.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition left_fire = left_leg.addOrReplaceChild("left_fire", CubeListBuilder.create().texOffs(0, 0).mirror().addBox(2.8F, -5.1F, -2.6F, 0.5F, 5.5F, 6.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(81, 10).mirror().addBox(-1.95F, -3.6F, -4.25F, 4.5F, 3.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(43, 10).mirror().addBox(-1.85F, -3.5F, 4.45F, 4.5F, 4.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(26, 11).mirror().addBox(3.7F, -6.05F, -1.05F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(28, 11).mirror().addBox(0.9F, -6.45F, -3.85F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offset(0.55F, 10.6F, -1.0F));
		right_leg_0(right_leg);
		right_fire_0(right_fire);
		left_leg_0(left_leg);
		left_fire_0(left_fire);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("right_leg").getChild("right_fire");
		p.xScale = p.yScale = p.zScale = 1 + .08F * w(s, 6, .1F) + .04F * w(s, 12, .1F);
		p = root.getChild("left_leg").getChild("left_fire");
		p.xScale = p.yScale = p.zScale = 1 + .08F * w(s, 6, .6F) + .04F * w(s, 12, .1F);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("instep_r1", CubeListBuilder.create().texOffs(53, 10).addBox(-2.69F, -0.8F, -1.3F, 5.0F, 1.5F, 2.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.55F, 9.6F, -3.5F, 0.2793F, 0.0F, 0.0F));
	}

	private static void right_fire_0(PartDefinition right_fire) {
		right_fire.addOrReplaceChild("bf_c_r1", CubeListBuilder.create().texOffs(113, 0).addBox(-1.25F, -5.0F, -0.25F, 2.5F, 5.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.85F, 0.4F, -2.4F, 0.0F, -0.6109F, 0.0F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("instep_l_r1", CubeListBuilder.create().texOffs(53, 10).mirror().addBox(-2.31F, -0.8F, -1.3F, 5.0F, 1.5F, 2.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.55F, 9.6F, -3.5F, 0.2793F, 0.0F, 0.0F));
	}

	private static void left_fire_0(PartDefinition left_fire) {
		left_fire.addOrReplaceChild("bf_c_l_r1", CubeListBuilder.create().texOffs(113, 0).mirror().addBox(-1.25F, -5.0F, -0.25F, 2.5F, 5.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(2.85F, 0.4F, -2.4F, 0.0F, 0.6109F, 0.0F));
	}
}
