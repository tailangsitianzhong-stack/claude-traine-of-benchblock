import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 大晶の霊廟シリーズ: chestplate。形は great_crystal_chestplate.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class GreatCrystalChestplateModel {
	private GreatCrystalChestplateModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(53, 24).addBox(-4.9F, -0.5F, -3.4F, 1.5F, 2.0F, 7.0F, new CubeDeformation(0.0F)) .texOffs(44, 40).addBox(-5.3F, 9.65F, -4.15F, 1.0F, 2.5F, 1.5F, new CubeDeformation(0.04F)) .texOffs(108, 40).addBox(-5.3F, 9.65F, 2.85F, 1.0F, 2.5F, 1.5F, new CubeDeformation(0.06F)) .texOffs(116, 18).addBox(-4.1F, 1.35F, 3.55F, 1.5F, 7.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(53, 24).mirror().addBox(3.4F, -0.5F, -3.4F, 1.5F, 2.0F, 7.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(44, 40).mirror().addBox(4.3F, 9.65F, -4.15F, 1.0F, 2.5F, 1.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(108, 40).mirror().addBox(4.3F, 9.65F, 2.85F, 1.0F, 2.5F, 1.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(116, 18).mirror().addBox(2.6F, 1.35F, 3.55F, 1.5F, 7.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(0, 0).addBox(-4.0F, 0.0F, -2.0F, 8.0F, 12.0F, 4.0F, new CubeDeformation(0.27F)) .texOffs(58, 0).addBox(-5.0F, 1.1F, -3.9F, 10.0F, 6.5F, 7.5F, new CubeDeformation(0.02F)) .texOffs(0, 26).addBox(-4.5F, 7.45F, -3.35F, 9.0F, 1.5F, 6.5F, new CubeDeformation(0.04F)) .texOffs(70, 32).addBox(-4.5F, 8.75F, -3.1F, 9.0F, 1.5F, 6.0F, new CubeDeformation(0.06F)) .texOffs(58, 14).addBox(-5.0F, 9.8F, -3.7F, 10.0F, 2.5F, 7.5F, new CubeDeformation(0.0F)) .texOffs(0, 41).addBox(-3.5F, 0.05F, -4.2F, 7.0F, 1.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(73, 40).addBox(-4.25F, -1.45F, 3.1F, 8.5F, 3.0F, 1.0F, new CubeDeformation(0.04F)) .texOffs(115, 10).addBox(-2.5F, 1.6F, -4.8F, 5.0F, 7.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(115, 0).addBox(-2.5F, 0.6F, -5.35F, 5.0F, 9.0F, 0.25F, new CubeDeformation(0.04F)) .texOffs(116, 39).addBox(-2.0F, 8.85F, -5.44F, 4.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(16, 41).addBox(-1.5F, 11.65F, -5.44F, 3.0F, 1.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(24, 41).addBox(-0.75F, 12.95F, -5.44F, 1.5F, 1.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition heart = body.addOrReplaceChild("heart", CubeListBuilder.create().texOffs(49, 39).addBox(-1.0F, -2.0F, -0.25F, 2.0F, 4.0F, 0.3F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, 5.1F, -5.6F));
		PartDefinition cape = body.addOrReplaceChild("cape", CubeListBuilder.create(), PartPose.offset(0.0F, 12.0F, 3.5F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create().texOffs(24, 0).addBox(-3.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.25F)) .texOffs(40, 0).addBox(-1.65F, -5.45F, -4.0F, 1.0F, 6.5F, 8.0F, new CubeDeformation(0.04F)) .texOffs(0, 16).addBox(-6.45F, 2.3F, -4.5F, 4.5F, 1.0F, 9.0F, new CubeDeformation(0.0F)) .texOffs(93, 12).addBox(-5.7F, -1.7F, -3.5F, 4.0F, 4.0F, 7.0F, new CubeDeformation(0.02F)) .texOffs(27, 16).addBox(-6.1F, -2.6F, -4.25F, 4.5F, 1.0F, 8.5F, new CubeDeformation(0.04F)) .texOffs(93, 23).addBox(-5.4F, 3.25F, -3.25F, 3.5F, 2.0F, 6.5F, new CubeDeformation(0.06F)) .texOffs(31, 26).addBox(-5.65F, 4.9F, -3.5F, 4.0F, 1.0F, 7.0F, new CubeDeformation(0.0F)) .texOffs(100, 32).addBox(-3.0F, 6.55F, -2.0F, 4.0F, 3.5F, 4.0F, new CubeDeformation(0.5F)) .texOffs(0, 34).addBox(-3.85F, 6.1F, -2.75F, 5.5F, 1.0F, 5.5F, new CubeDeformation(0.0F)) .texOffs(22, 34).addBox(-3.8F, 9.6F, -2.75F, 5.5F, 1.0F, 5.5F, new CubeDeformation(0.02F)), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create().texOffs(24, 0).mirror().addBox(-1.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.26F)).mirror(false) .texOffs(40, 0).mirror().addBox(0.65F, -5.45F, -4.0F, 1.0F, 6.5F, 8.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(0, 16).mirror().addBox(1.95F, 2.3F, -4.5F, 4.5F, 1.0F, 9.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(93, 12).mirror().addBox(1.7F, -1.7F, -3.5F, 4.0F, 4.0F, 7.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(27, 16).mirror().addBox(1.6F, -2.6F, -4.25F, 4.5F, 1.0F, 8.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(93, 23).mirror().addBox(1.9F, 3.25F, -3.25F, 3.5F, 2.0F, 6.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(31, 26).mirror().addBox(1.65F, 4.9F, -3.5F, 4.0F, 1.0F, 7.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(100, 32).mirror().addBox(-1.0F, 6.55F, -2.0F, 4.0F, 3.5F, 4.0F, new CubeDeformation(0.51F)).mirror(false) .texOffs(0, 34).mirror().addBox(-1.65F, 6.1F, -2.75F, 5.5F, 1.0F, 5.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(22, 34).mirror().addBox(-1.7F, 9.6F, -2.75F, 5.5F, 1.0F, 5.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		body_0(body);
		cape_0(cape);
		right_arm_0(right_arm);
		left_arm_0(left_arm);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("body").getChild("heart");
		p.xScale = p.yScale = p.zScale = 1 + .1F * w(s, 3, 0);
		p = root.getChild("body").getChild("cape");
		p.xRot += rad(2.5F - 2.5F * w(s, 2, 0)) + .8F * Math.max(0, Math.max(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("frame_5_r1", CubeListBuilder.create().texOffs(44, 34).addBox(-0.75F, -2.25F, -0.5F, 1.5F, 4.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.3F, 8.6F, -5.3F, -0.7854F, -1.5708F, 0.0F));
		body.addOrReplaceChild("frame_4_r1", CubeListBuilder.create().texOffs(121, 33).addBox(-0.75F, -2.25F, -0.5F, 1.5F, 4.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(1.3F, 8.6F, -5.3F, -2.3562F, -1.5708F, 0.0F));
		body.addOrReplaceChild("frame_3_r1", CubeListBuilder.create().texOffs(116, 33).addBox(-0.75F, -2.5F, -0.5F, 1.5F, 5.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(2.6F, 5.1F, -5.3F, 3.1416F, -1.5708F, 0.0F));
		body.addOrReplaceChild("frame_2_r1", CubeListBuilder.create().texOffs(63, 33).addBox(-0.75F, -2.25F, -0.5F, 1.5F, 4.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(1.3F, 1.6F, -5.3F, 2.3562F, -1.5708F, 0.0F));
		body.addOrReplaceChild("frame_1_r1", CubeListBuilder.create().texOffs(58, 33).addBox(-0.75F, -2.25F, -0.5F, 1.5F, 4.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.3F, 1.6F, -5.3F, 0.7854F, -1.5708F, 0.0F));
		body.addOrReplaceChild("frame_0_r1", CubeListBuilder.create().texOffs(53, 33).addBox(-0.75F, -2.5F, -0.5F, 1.5F, 5.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.6F, 5.1F, -5.3F, 0.0F, -1.5708F, 0.0F));
		body.addOrReplaceChild("yoke_l_r1", CubeListBuilder.create().texOffs(92, 40).mirror().addBox(-1.5F, -1.5F, -0.5F, 3.0F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.35F, 2.1F, -4.35F, 2.9579F, -0.0255F, -0.2583F));
		body.addOrReplaceChild("yoke_r1", CubeListBuilder.create().texOffs(92, 40).addBox(-1.5F, -1.5F, -0.5F, 3.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.35F, 2.1F, -4.35F, 2.9579F, 0.0255F, 0.2583F));
	}

	private static void cape_0(PartDefinition cape) {
		cape.addOrReplaceChild("cape_r1", CubeListBuilder.create().texOffs(93, 0).addBox(-5.0F, 0.0F, -0.2F, 10.0F, 11.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 0.0F, 1.0F, 0.2094F, 0.0F, 0.0F));
	}

	private static void right_arm_0(PartDefinition right_arm) {
		right_arm.addOrReplaceChild("spire_t_r1", CubeListBuilder.create().texOffs(100, 40).addBox(-1.0F, -1.0F, -1.0F, 2.0F, 2.0F, 2.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.9F, -5.85F, 0.0F, -0.0411F, -0.8051F, 0.9847F));
		right_arm.addOrReplaceChild("spire_r1", CubeListBuilder.create().texOffs(116, 26).addBox(-1.5F, -3.45F, -1.5F, 3.0F, 3.5F, 3.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.9F, -2.6F, 0.0F, 0.0F, -0.5585F, 0.0F));
		right_arm.addOrReplaceChild("fin_d_r1", CubeListBuilder.create().texOffs(54, 40).addBox(-4.25F, -1.25F, -0.5F, 8.5F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.75F, 1.5F, 0.0F, 2.6079F, 1.5708F, 0.0F));
	}

	private static void left_arm_0(PartDefinition left_arm) {
		left_arm.addOrReplaceChild("spire_t_l_r1", CubeListBuilder.create().texOffs(100, 40).mirror().addBox(-1.0F, -1.0F, -1.0F, 2.0F, 2.0F, 2.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.9F, -5.85F, 0.0F, -0.0411F, 0.8051F, -0.9847F));
		left_arm.addOrReplaceChild("spire_l_r1", CubeListBuilder.create().texOffs(116, 26).mirror().addBox(-1.5F, -3.45F, -1.5F, 3.0F, 3.5F, 3.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.9F, -2.6F, 0.0F, 0.0F, 0.5585F, 0.0F));
		left_arm.addOrReplaceChild("fin_d_l_r1", CubeListBuilder.create().texOffs(54, 40).mirror().addBox(-4.25F, -1.25F, -0.5F, 8.5F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(1.75F, 1.5F, 0.0F, 2.6079F, -1.5708F, 0.0F));
	}
}
