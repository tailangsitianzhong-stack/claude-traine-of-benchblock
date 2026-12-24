import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 枯王シリーズ: leggings。形は withered_king_leggings.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class WitheredKingLeggingsModel {
	private WitheredKingLeggingsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(9, 23).addBox(-2.725F, 13.7F, -3.7F, 1.5F, 4.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(9, 23).mirror().addBox(1.225F, 13.7F, -3.7F, 1.5F, 4.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(40, 19).addBox(-4.5F, 10.55F, -2.75F, 9.0F, 1.5F, 5.5F, new CubeDeformation(0.0F)) .texOffs(54, 11).addBox(-5.0F, 11.65F, -3.25F, 10.0F, 1.5F, 6.5F, new CubeDeformation(0.02F)) .texOffs(87, 18).addBox(-4.75F, 13.0F, -3.0F, 9.5F, 2.0F, 6.0F, new CubeDeformation(0.04F)) .texOffs(74, 19).addBox(-2.25F, 12.8F, -4.2F, 4.5F, 4.0F, 0.5F, new CubeDeformation(0.06F)) .texOffs(40, 26).addBox(-1.75F, 12.8F, -3.9F, 3.5F, 2.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(21, 11).addBox(-8.0F, 9.15F, -5.3F, 16.0F, 7.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition apron = body.addOrReplaceChild("apron", CubeListBuilder.create().texOffs(118, 18).addBox(-2.0F, -0.05F, -0.3F, 4.0F, 6.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 13.6F, -3.3F));
		PartDefinition apron_b = body.addOrReplaceChild("apron_b", CubeListBuilder.create().texOffs(0, 15).addBox(-4.5F, -0.3F, -0.1F, 9.0F, 7.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offset(0.0F, 13.6F, 3.3F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(21, 0).addBox(-2.61F, 0.7F, -2.75F, 4.5F, 5.0F, 5.5F, new CubeDeformation(0.0F)) .texOffs(0, 23).addBox(-2.5F, 3.1F, -4.45F, 4.0F, 4.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(49, 26).addBox(-2.0F, 4.1F, -4.2F, 3.0F, 2.0F, 1.0F, new CubeDeformation(0.04F)) .texOffs(84, 19).addBox(-0.75F, 3.85F, -4.7F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(105, 0).addBox(-2.7F, 6.05F, -2.9F, 4.5F, 4.5F, 4.0F, new CubeDeformation(0.0F)) .texOffs(105, 9).addBox(-2.625F, 5.65F, -0.325F, 4.5F, 5.5F, 3.0F, new CubeDeformation(0.02F)) .texOffs(69, 25).addBox(-2.75F, 6.6F, -0.1F, 4.5F, 1.0F, 3.0F, new CubeDeformation(0.04F)) .texOffs(19, 19).addBox(-2.65F, 10.45F, -3.35F, 4.5F, 1.5F, 6.0F, new CubeDeformation(0.06F)) .texOffs(57, 26).addBox(-2.15F, 10.95F, -4.3F, 3.5F, 1.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(21, 0).mirror().addBox(-1.89F, 0.7F, -2.75F, 4.5F, 5.0F, 5.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(0, 23).mirror().addBox(-1.5F, 3.1F, -4.45F, 4.0F, 4.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(49, 26).mirror().addBox(-1.0F, 4.1F, -4.2F, 3.0F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(84, 19).mirror().addBox(0.25F, 3.85F, -4.7F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(105, 0).mirror().addBox(-1.8F, 6.05F, -2.9F, 4.5F, 4.5F, 4.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(105, 9).mirror().addBox(-1.875F, 5.65F, -0.325F, 4.5F, 5.5F, 3.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(69, 25).mirror().addBox(-1.75F, 6.6F, -0.1F, 4.5F, 1.0F, 3.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(19, 19).mirror().addBox(-1.85F, 10.45F, -3.35F, 4.5F, 1.5F, 6.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(57, 26).mirror().addBox(-1.35F, 10.95F, -4.3F, 3.5F, 1.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(69, 19).addBox(3.9F, 2.7F, -4.85F, 2.0F, 5.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offset(1.9F, 12.0F, 0.0F));
		body_0(body);
		right_leg_0(right_leg);
		left_leg_0(left_leg);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("body").getChild("apron");
		p.xRot += -rad(1 + w(s, 2, .1F)) + .9F * Math.min(0, Math.min(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
		p = root.getChild("body").getChild("apron_b");
		p.xRot += rad(1.5F - 1.5F * w(s, 2, .6F)) + .8F * Math.max(0, Math.max(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("vine_6_r1", CubeListBuilder.create().texOffs(13, 23).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(5.8F, 15.0F, -4.5F, 0.0926F, 0.0F, 2.7611F));
		body.addOrReplaceChild("vine_5_r1", CubeListBuilder.create().texOffs(118, 25).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(4.6F, 13.1F, -4.5F, -0.0829F, 0.0F, 2.415F));
		body.addOrReplaceChild("vine_4_r1", CubeListBuilder.create().texOffs(13, 23).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(2.8F, 11.85F, -4.65F, -0.0472F, 0.0F, 1.9075F));
		body.addOrReplaceChild("vine_3_r1", CubeListBuilder.create().texOffs(118, 25).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.7F, 11.85F, -4.75F, -0.0433F, 0.0F, 1.2627F));
		body.addOrReplaceChild("vine_2_r1", CubeListBuilder.create().texOffs(118, 25).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.6F, 12.05F, -4.7F, 0.0825F, 0.0F, 1.6952F));
		body.addOrReplaceChild("vine_1_r1", CubeListBuilder.create().texOffs(118, 25).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.9F, 12.35F, -4.55F, 0.042F, 0.0F, 1.1825F));
		body.addOrReplaceChild("vine_0_r1", CubeListBuilder.create().texOffs(118, 25).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-5.8F, 13.7F, -4.15F, 0.2829F, 0.0F, 0.7266F));
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("lame_2_r1", CubeListBuilder.create().texOffs(84, 0).addBox(-2.95F, 3.25F, -3.75F, 3.0F, 2.5F, 7.5F, new CubeDeformation(0.0F)) .texOffs(41, 0).addBox(-2.85F, 1.45F, -4.0F, 3.0F, 2.5F, 8.0F, new CubeDeformation(0.06F)) .texOffs(63, 0).addBox(-2.5F, -0.35F, -4.0F, 2.5F, 2.5F, 8.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-1.1F, 1.0F, 0.0F, 0.0F, 0.0F, 0.2094F));
		right_leg.addOrReplaceChild("rags_r1", CubeListBuilder.create().texOffs(0, 0).addBox(-3.1F, 0.2F, -3.5F, 3.5F, 8.0F, 7.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-0.1F, 0.5F, 0.0F, 0.0F, 0.0F, 0.1047F));
		right_leg.addOrReplaceChild("root_b_0_r1", CubeListBuilder.create().texOffs(84, 22).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.3F, 8.1F, -2.8F, -0.3027F, 0.0F, -2.4669F));
		right_leg.addOrReplaceChild("root_a_2_r1", CubeListBuilder.create().texOffs(84, 22).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.2F, 9.1F, -3.45F, -0.0855F, 0.0F, 2.6012F));
		right_leg.addOrReplaceChild("root_a_1_r1", CubeListBuilder.create().texOffs(84, 22).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.1F, 8.2F, -3.35F, 0.2051F, 0.0F, 2.1588F));
		right_leg.addOrReplaceChild("root_a_0_r1", CubeListBuilder.create().texOffs(13, 23).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.0F, 7.1F, -2.6F, 0.6673F, 0.0F, 2.7367F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("lame_2_l_r1", CubeListBuilder.create().texOffs(84, 0).mirror().addBox(-0.05F, 3.25F, -3.75F, 3.0F, 2.5F, 7.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(41, 0).mirror().addBox(-0.15F, 1.45F, -4.0F, 3.0F, 2.5F, 8.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(63, 0).mirror().addBox(0.0F, -0.35F, -4.0F, 2.5F, 2.5F, 8.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(1.1F, 1.0F, 0.0F, 0.0F, 0.0F, -0.2094F));
		left_leg.addOrReplaceChild("rags_l_r1", CubeListBuilder.create().texOffs(0, 0).mirror().addBox(-0.4F, 0.2F, -3.5F, 3.5F, 8.0F, 7.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(0.1F, 0.5F, 0.0F, 0.0F, 0.0F, -0.1047F));
		left_leg.addOrReplaceChild("root_b_0_l_r1", CubeListBuilder.create().texOffs(84, 22).mirror().addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.3F, 8.1F, -2.8F, -0.3027F, 0.0F, 2.4669F));
		left_leg.addOrReplaceChild("root_a_2_l_r1", CubeListBuilder.create().texOffs(84, 22).mirror().addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(1.2F, 9.1F, -3.45F, -0.0855F, 0.0F, -2.6012F));
		left_leg.addOrReplaceChild("root_a_1_l_r1", CubeListBuilder.create().texOffs(84, 22).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(2.1F, 8.2F, -3.35F, 0.2051F, 0.0F, -2.1588F));
		left_leg.addOrReplaceChild("root_a_0_l_r1", CubeListBuilder.create().texOffs(13, 23).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.0F, 7.1F, -2.6F, 0.6673F, 0.0F, -2.7367F));
	}
}
