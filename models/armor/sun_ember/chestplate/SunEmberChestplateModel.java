import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 陽鉄の熾火シリーズ: chestplate。形は sun_ember_chestplate.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SunEmberChestplateModel {
	private SunEmberChestplateModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(110, 13).addBox(-4.8F, -0.7F, -3.5F, 1.0F, 2.5F, 7.0F, new CubeDeformation(0.0F)) .texOffs(55, 34).addBox(-4.95F, -2.3F, -4.95F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.02F)) .texOffs(85, 37).addBox(-2.6F, -1.9F, -4.8F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.04F)) .texOffs(95, 37).addBox(-4.8F, -1.9F, -0.75F, 1.0F, 1.5F, 1.5F, new CubeDeformation(0.06F)) .texOffs(61, 34).addBox(-4.95F, -2.4F, 3.35F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(90, 37).addBox(-2.3F, -1.95F, 3.6F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(67, 34).addBox(-1.5F, 1.35F, -4.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.04F)) .texOffs(0, 38).addBox(-2.9F, 1.45F, -4.5F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(72, 34).addBox(-4.7F, 1.45F, -4.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.0F)) .texOffs(40, 0).addBox(-4.8F, 1.6F, -3.0F, 1.0F, 9.0F, 6.0F, new CubeDeformation(0.02F)) .texOffs(113, 36).addBox(-5.3F, 4.1F, -4.9F, 3.0F, 1.0F, 1.5F, new CubeDeformation(0.04F)) .texOffs(103, 30).addBox(-5.3F, 4.1F, -3.45F, 1.0F, 1.0F, 5.0F, new CubeDeformation(0.06F)) .texOffs(23, 37).addBox(-5.375F, 5.9F, -4.9F, 3.0F, 1.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(115, 30).addBox(-5.3F, 5.9F, -3.4F, 1.0F, 1.0F, 4.5F, new CubeDeformation(0.02F)) .texOffs(77, 37).addBox(-5.2F, 7.7F, -4.9F, 2.5F, 1.0F, 1.5F, new CubeDeformation(0.04F)) .texOffs(0, 32).addBox(-5.3F, 7.7F, -3.6F, 1.0F, 1.0F, 4.5F, new CubeDeformation(0.06F)) .texOffs(29, 32).addBox(-2.05F, 8.4F, -5.1F, 1.0F, 3.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(116, 0).addBox(-3.3F, 1.35F, 3.05F, 1.5F, 9.5F, 1.5F, new CubeDeformation(0.02F)) .texOffs(34, 36).addBox(-3.3F, 9.15F, 3.1F, 1.5F, 2.0F, 2.0F, new CubeDeformation(0.04F)) .texOffs(46, 25).addBox(-5.75F, 9.4F, -2.4F, 1.0F, 2.0F, 5.0F, new CubeDeformation(0.06F)) .texOffs(110, 13).mirror().addBox(3.8F, -0.7F, -3.5F, 1.0F, 2.5F, 7.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(55, 34).mirror().addBox(3.45F, -2.3F, -4.95F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(85, 37).mirror().addBox(1.1F, -1.9F, -4.8F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(95, 37).mirror().addBox(3.8F, -1.9F, -0.75F, 1.0F, 1.5F, 1.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(61, 34).mirror().addBox(3.45F, -2.4F, 3.35F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(90, 37).mirror().addBox(0.8F, -1.95F, 3.6F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(67, 34).mirror().addBox(0.0F, 1.35F, -4.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(0, 38).mirror().addBox(1.9F, 1.45F, -4.5F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(72, 34).mirror().addBox(3.2F, 1.45F, -4.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(40, 0).mirror().addBox(3.8F, 1.6F, -3.0F, 1.0F, 9.0F, 6.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(113, 36).mirror().addBox(2.3F, 4.1F, -4.9F, 3.0F, 1.0F, 1.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(103, 30).mirror().addBox(4.3F, 4.1F, -3.45F, 1.0F, 1.0F, 5.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(23, 37).mirror().addBox(2.375F, 5.9F, -4.9F, 3.0F, 1.0F, 1.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(115, 30).mirror().addBox(4.3F, 5.9F, -3.4F, 1.0F, 1.0F, 4.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(77, 37).mirror().addBox(2.7F, 7.7F, -4.9F, 2.5F, 1.0F, 1.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(0, 32).mirror().addBox(4.3F, 7.7F, -3.6F, 1.0F, 1.0F, 4.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(29, 32).mirror().addBox(1.05F, 8.4F, -5.1F, 1.0F, 3.0F, 1.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(116, 0).mirror().addBox(1.8F, 1.35F, 3.05F, 1.5F, 9.5F, 1.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(34, 36).mirror().addBox(1.8F, 9.15F, 3.1F, 1.5F, 2.0F, 2.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(46, 25).mirror().addBox(4.75F, 9.4F, -2.4F, 1.0F, 2.0F, 5.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(0, 0).addBox(-4.0F, 0.0F, -2.0F, 8.0F, 12.0F, 4.0F, new CubeDeformation(0.27F)) .texOffs(40, 15).addBox(-4.25F, 1.7F, -3.4F, 8.5F, 9.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(73, 13).addBox(-4.25F, 1.35F, 2.35F, 8.5F, 9.5F, 1.0F, new CubeDeformation(0.0F)) .texOffs(34, 32).addBox(-4.5F, -0.7F, -4.8F, 9.0F, 2.5F, 1.5F, new CubeDeformation(0.02F)) .texOffs(82, 33).addBox(-4.5F, -0.7F, 3.2F, 9.0F, 2.5F, 1.5F, new CubeDeformation(0.04F)) .texOffs(103, 36).addBox(-2.0F, 9.45F, 4.25F, 4.0F, 2.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition sun = body.addOrReplaceChild("sun", CubeListBuilder.create().texOffs(110, 23).addBox(-3.25F, -3.25F, -0.05F, 6.5F, 6.5F, 0.25F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 6.1F, -3.7F));
		PartDefinition core = body.addOrReplaceChild("core", CubeListBuilder.create().texOffs(122, 36).addBox(-1.25F, -1.25F, -0.05F, 2.5F, 2.5F, 0.25F, new CubeDeformation(0.02F)) .texOffs(4, 38).addBox(-0.75F, -0.75F, -0.35F, 1.5F, 1.5F, 0.25F, new CubeDeformation(0.04F)), PartPose.offset(0.0F, 6.1F, -4.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create().texOffs(24, 0).addBox(-3.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.25F)) .texOffs(54, 0).addBox(-0.45F, -5.65F, -4.25F, 1.0F, 6.5F, 8.5F, new CubeDeformation(0.0F)) .texOffs(0, 16).addBox(-5.65F, 3.45F, -4.25F, 3.5F, 1.0F, 8.5F, new CubeDeformation(0.04F)) .texOffs(73, 0).addBox(-5.35F, -3.5F, -3.75F, 5.0F, 5.0F, 7.5F, new CubeDeformation(0.06F)) .texOffs(59, 24).addBox(-5.6F, 0.6F, -4.0F, 3.5F, 1.5F, 8.0F, new CubeDeformation(0.02F)) .texOffs(82, 24).addBox(-5.0F, 1.7F, -3.5F, 3.5F, 2.0F, 7.0F, new CubeDeformation(0.04F)) .texOffs(23, 32).addBox(-5.65F, -6.1F, -3.95F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.06F)) .texOffs(41, 36).addBox(-5.65F, -5.75F, 2.45F, 1.5F, 2.5F, 1.5F, new CubeDeformation(0.0F)) .texOffs(47, 36).addBox(-3.1F, -5.1F, -4.1F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.02F)) .texOffs(11, 32).addBox(-5.45F, -4.2F, -2.5F, 1.0F, 1.0F, 5.0F, new CubeDeformation(0.04F)) .texOffs(24, 16).addBox(-3.0F, 6.45F, -2.0F, 4.0F, 3.5F, 4.0F, new CubeDeformation(0.5F)) .texOffs(24, 25).addBox(-3.8F, 5.7F, -2.75F, 5.5F, 1.0F, 5.5F, new CubeDeformation(0.0F)), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create().texOffs(24, 0).mirror().addBox(-1.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.26F)).mirror(false) .texOffs(54, 0).mirror().addBox(-0.55F, -5.65F, -4.25F, 1.0F, 6.5F, 8.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(0, 16).mirror().addBox(2.15F, 3.45F, -4.25F, 3.5F, 1.0F, 8.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(73, 0).mirror().addBox(0.35F, -3.5F, -3.75F, 5.0F, 5.0F, 7.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(59, 24).mirror().addBox(2.1F, 0.6F, -4.0F, 3.5F, 1.5F, 8.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(82, 24).mirror().addBox(1.5F, 1.7F, -3.5F, 3.5F, 2.0F, 7.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(23, 32).mirror().addBox(4.15F, -6.1F, -3.95F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(41, 36).mirror().addBox(4.15F, -5.75F, 2.45F, 1.5F, 2.5F, 1.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(47, 36).mirror().addBox(1.6F, -5.1F, -4.1F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(11, 32).mirror().addBox(4.45F, -4.2F, -2.5F, 1.0F, 1.0F, 5.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(24, 16).mirror().addBox(-1.0F, 6.45F, -2.0F, 4.0F, 3.5F, 4.0F, new CubeDeformation(0.51F)).mirror(false) .texOffs(24, 25).mirror().addBox(-1.7F, 5.7F, -2.75F, 5.5F, 1.0F, 5.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		body_0(body);
		right_arm_0(right_arm);
		left_arm_0(left_arm);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("body").getChild("sun");
		p.zRot += rad(60 * s);
		p = root.getChild("body").getChild("core");
		p.xScale = p.yScale = p.zScale = 1 + .09F * w(s, 4, 0);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("buckle_l_r1", CubeListBuilder.create().texOffs(0, 26).mirror().addBox(-0.1F, -2.7F, -0.1F, 3.0F, 4.0F, 1.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.0F, 11.0F, -6.9F, 0.0F, -0.6283F, 0.0F));
		body.addOrReplaceChild("belt_b_l_r1", CubeListBuilder.create().texOffs(9, 26).mirror().addBox(-1.25F, -2.25F, -0.5F, 2.5F, 4.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.65F, 10.4F, 3.35F, -0.6202F, 0.0F, -1.5708F));
		body.addOrReplaceChild("belt_f_l_r1", CubeListBuilder.create().texOffs(103, 24).mirror().addBox(-1.25F, -2.25F, -0.5F, 2.5F, 4.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.7F, 10.4F, -3.5F, 2.4186F, 0.0F, 1.5708F));
		body.addOrReplaceChild("buckle_r1", CubeListBuilder.create().texOffs(0, 26).addBox(-2.9F, -2.7F, -0.1F, 3.0F, 4.0F, 1.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 11.0F, -6.9F, 0.0F, 0.6283F, 0.0F));
		body.addOrReplaceChild("belt_b_r1", CubeListBuilder.create().texOffs(9, 26).addBox(-1.25F, -2.25F, -0.5F, 2.5F, 4.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.65F, 10.4F, 3.35F, -0.6202F, 0.0F, 1.5708F));
		body.addOrReplaceChild("belt_f_r1", CubeListBuilder.create().texOffs(103, 24).addBox(-1.25F, -2.25F, -0.5F, 2.5F, 4.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.7F, 10.4F, -3.5F, 2.4186F, 0.0F, -1.5708F));
	}

	private static void right_arm_0(PartDefinition right_arm) {
		right_arm.addOrReplaceChild("strap_r1", CubeListBuilder.create().texOffs(92, 13).addBox(-0.5F, -1.25F, -4.0F, 1.0F, 2.5F, 8.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.35F, 1.1F, 0.0F, -3.1416F, 0.0F, -2.5161F));
		right_arm.addOrReplaceChild("gold_d_r1", CubeListBuilder.create().texOffs(98, 0).addBox(-0.5F, -2.25F, -4.0F, 1.0F, 4.5F, 8.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.25F, 2.1F, 0.0F, -3.1416F, 0.0F, 0.634F));
	}

	private static void left_arm_0(PartDefinition left_arm) {
		left_arm.addOrReplaceChild("strap_l_r1", CubeListBuilder.create().texOffs(92, 13).mirror().addBox(-0.5F, -1.25F, -4.0F, 1.0F, 2.5F, 8.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.35F, 1.1F, 0.0F, -3.1416F, 0.0F, 2.5161F));
		left_arm.addOrReplaceChild("gold_d_l_r1", CubeListBuilder.create().texOffs(98, 0).mirror().addBox(-0.5F, -2.25F, -4.0F, 1.0F, 4.5F, 8.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(1.25F, 2.1F, 0.0F, -3.1416F, 0.0F, -0.634F));
	}
}
