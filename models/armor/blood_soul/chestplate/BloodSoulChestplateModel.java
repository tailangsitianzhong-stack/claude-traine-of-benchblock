import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 血冥の魂シリーズ: chestplate。形は blood_soul_chestplate.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class BloodSoulChestplateModel {
	private BloodSoulChestplateModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(92, 53).addBox(-5.55F, 2.3F, -3.4F, 1.0F, 1.0F, 6.0F, new CubeDeformation(0.04F)) .texOffs(106, 53).addBox(-5.55F, 4.3F, -3.3F, 1.0F, 1.0F, 5.5F, new CubeDeformation(0.02F)) .texOffs(0, 54).addBox(-5.55F, 6.3F, -3.45F, 1.0F, 1.0F, 5.5F, new CubeDeformation(0.0F)) .texOffs(13, 54).addBox(-5.55F, 8.0F, -3.35F, 1.0F, 1.0F, 5.0F, new CubeDeformation(0.06F)) .texOffs(97, 26).addBox(-5.45F, 9.8F, -4.5F, 3.5F, 2.0F, 8.5F, new CubeDeformation(0.02F)) .texOffs(53, 36).addBox(-5.45F, 11.5F, -4.5F, 3.5F, 1.0F, 8.5F, new CubeDeformation(0.04F)) .texOffs(43, 59).addBox(-2.1F, 9.65F, -5.1F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(37, 59).addBox(-3.0F, -2.05F, 3.95F, 1.5F, 3.5F, 1.5F, new CubeDeformation(0.06F)) .texOffs(92, 53).mirror().addBox(4.55F, 2.3F, -3.4F, 1.0F, 1.0F, 6.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(106, 53).mirror().addBox(4.55F, 4.3F, -3.3F, 1.0F, 1.0F, 5.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(0, 54).mirror().addBox(4.55F, 6.3F, -3.45F, 1.0F, 1.0F, 5.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(13, 54).mirror().addBox(4.55F, 8.0F, -3.35F, 1.0F, 1.0F, 5.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(97, 26).mirror().addBox(1.95F, 9.8F, -4.5F, 3.5F, 2.0F, 8.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(53, 36).mirror().addBox(1.95F, 11.5F, -4.5F, 3.5F, 1.0F, 8.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(43, 59).mirror().addBox(1.1F, 9.65F, -5.1F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(37, 59).mirror().addBox(1.5F, -2.05F, 3.95F, 1.5F, 3.5F, 1.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(34, 0).addBox(-4.0F, 0.0F, -2.0F, 8.0F, 12.0F, 4.0F, new CubeDeformation(0.27F)) .texOffs(0, 0).addBox(-5.0F, 1.3F, -3.7F, 10.0F, 9.0F, 7.0F, new CubeDeformation(0.02F)) .texOffs(0, 16).addBox(-4.75F, -0.6F, -4.25F, 9.5F, 2.0F, 8.5F, new CubeDeformation(0.0F)) .texOffs(64, 54).addBox(-1.0F, 0.75F, -5.5F, 2.0F, 3.5F, 1.0F, new CubeDeformation(0.04F)) .texOffs(20, 60).addBox(-1.25F, 11.1F, -4.95F, 2.5F, 3.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(37, 54).addBox(-1.75F, 8.2F, -6.15F, 3.5F, 4.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(47, 59).addBox(-5.25F, 0.8F, 3.2F, 10.5F, 2.0F, 1.5F, new CubeDeformation(0.06F)) .texOffs(45, 54).addBox(-1.5F, 0.35F, 5.45F, 3.0F, 4.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_wing = body.addOrReplaceChild("right_wing", CubeListBuilder.create(), PartPose.offset(-2.2F, 3.0F, 4.6F));
		PartDefinition left_wing = body.addOrReplaceChild("left_wing", CubeListBuilder.create(), PartPose.offset(2.2F, 3.0F, 4.6F));
		PartDefinition heart = body.addOrReplaceChild("heart", CubeListBuilder.create().texOffs(104, 60).addBox(-0.75F, -0.75F, -0.75F, 1.5F, 1.5F, 1.5F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, 6.0F, -4.2F));
		PartDefinition cape = body.addOrReplaceChild("cape", CubeListBuilder.create(), PartPose.offset(0.0F, 12.0F, 4.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create().texOffs(58, 0).addBox(-3.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.25F)) .texOffs(82, 0).addBox(-1.6F, -3.3F, -4.25F, 1.0F, 5.0F, 8.5F, new CubeDeformation(0.02F)) .texOffs(58, 46).addBox(-1.85F, -4.45F, -3.0F, 1.5F, 1.5F, 6.0F, new CubeDeformation(0.04F)) .texOffs(72, 25).addBox(-5.95F, -1.15F, -4.0F, 4.5F, 2.5F, 8.0F, new CubeDeformation(0.06F)) .texOffs(22, 46).addBox(-5.05F, -2.55F, -3.25F, 3.5F, 1.5F, 6.5F, new CubeDeformation(0.0F)) .texOffs(52, 54).addBox(-3.7F, -3.45F, -2.0F, 2.0F, 1.0F, 4.0F, new CubeDeformation(0.02F)) .texOffs(0, 27).addBox(-6.5F, 1.1F, -4.5F, 5.0F, 1.0F, 9.0F, new CubeDeformation(0.04F)) .texOffs(13, 60).addBox(-2.7F, -0.35F, -5.65F, 3.0F, 3.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(99, 46).addBox(-3.0F, 6.9F, -2.0F, 4.0F, 3.0F, 4.0F, new CubeDeformation(0.5F)) .texOffs(25, 54).addBox(-4.0F, 7.1F, -1.5F, 1.0F, 3.0F, 3.0F, new CubeDeformation(0.0F)) .texOffs(77, 46).addBox(-3.85F, 9.65F, -2.75F, 5.5F, 1.0F, 5.5F, new CubeDeformation(0.02F)), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create().texOffs(58, 0).mirror().addBox(-1.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.26F)).mirror(false) .texOffs(82, 0).mirror().addBox(0.6F, -3.3F, -4.25F, 1.0F, 5.0F, 8.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(58, 46).mirror().addBox(0.35F, -4.45F, -3.0F, 1.5F, 1.5F, 6.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(72, 25).mirror().addBox(1.45F, -1.15F, -4.0F, 4.5F, 2.5F, 8.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(22, 46).mirror().addBox(1.55F, -2.55F, -3.25F, 3.5F, 1.5F, 6.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(52, 54).mirror().addBox(1.7F, -3.45F, -2.0F, 2.0F, 1.0F, 4.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(0, 27).mirror().addBox(1.5F, 1.1F, -4.5F, 5.0F, 1.0F, 9.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(13, 60).mirror().addBox(-0.3F, -0.35F, -5.65F, 3.0F, 3.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(99, 46).mirror().addBox(-1.0F, 6.9F, -2.0F, 4.0F, 3.0F, 4.0F, new CubeDeformation(0.51F)).mirror(false) .texOffs(25, 54).mirror().addBox(3.0F, 7.1F, -1.5F, 1.0F, 3.0F, 3.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(77, 46).mirror().addBox(-1.65F, 9.65F, -2.75F, 5.5F, 1.0F, 5.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		body_0(body);
		right_wing_0(right_wing);
		left_wing_0(left_wing);
		heart_0(heart);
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
		p.xScale = p.yScale = p.zScale = 1 + .1F * w(s, 6, 0) + .06F * w(s, 12, .1F);
		p = root.getChild("body").getChild("right_wing");
		p.yRot += rad(6 * w(s, 2, 0));
		p = root.getChild("body").getChild("left_wing");
		p.yRot += -rad(6 * w(s, 2, 0));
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
		body.addOrReplaceChild("yoke_d_r1", CubeListBuilder.create().texOffs(115, 60).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(-0.04F)), PartPose.offsetAndRotation(0.0F, 3.08F, 5.0F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("yoke_u_r1", CubeListBuilder.create().texOffs(110, 60).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 2.12F, 5.0F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("cape_u_r1", CubeListBuilder.create().texOffs(74, 14).addBox(-5.0F, -5.25F, -0.25F, 10.0F, 10.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 6.8F, 4.075F, 0.072F, 0.0F, 0.0F));
		body.addOrReplaceChild("buckle_d_r1", CubeListBuilder.create().texOffs(93, 60).addBox(-1.0F, -1.0F, -0.5F, 2.0F, 2.0F, 1.0F, new CubeDeformation(-0.04F)), PartPose.offsetAndRotation(0.0F, 10.36F, -5.2F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("buckle_u_r1", CubeListBuilder.create().texOffs(87, 60).addBox(-1.0F, -1.0F, -0.5F, 2.0F, 2.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 10.04F, -5.2F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("pend_t_r1", CubeListBuilder.create().texOffs(81, 60).addBox(-1.0F, -1.0F, -0.5F, 2.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 14.2F, -4.45F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("chest_gem_c_r1", CubeListBuilder.create().texOffs(120, 62).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 2.5F, -5.0F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("collar_1_r1", CubeListBuilder.create().texOffs(36, 16).addBox(-4.5F, -1.0F, -4.5F, 9.0F, 2.0F, 9.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 0.4F, 0.0F, 0.0F, 0.7854F, 0.0F));
		body.addOrReplaceChild("neck_l_r1", CubeListBuilder.create().texOffs(123, 53).mirror().addBox(-0.75F, -2.25F, -0.5F, 1.5F, 4.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(2.4F, 1.4F, -4.3F, 2.9497F, 0.0F, 1.0637F));
		body.addOrReplaceChild("rib_3t_l_r1", CubeListBuilder.create().texOffs(47, 63).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(2.65F, 9.3F, -4.75F, 2.958F, 0.0F, 1.9513F));
		body.addOrReplaceChild("rib_3_l_r1", CubeListBuilder.create().texOffs(31, 60).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.2F, 9.05F, -4.05F, 2.6609F, 0.0F, 1.0222F));
		body.addOrReplaceChild("rib_2t_l_r1", CubeListBuilder.create().texOffs(8, 61).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.8F, 7.6F, -4.75F, 2.9216F, 0.0F, 2.0344F));
		body.addOrReplaceChild("rib_2_l_r1", CubeListBuilder.create().texOffs(27, 60).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.2F, 7.35F, -4.05F, 2.6609F, 0.0F, 1.0222F));
		body.addOrReplaceChild("rib_1t_l_r1", CubeListBuilder.create().texOffs(4, 61).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(2.8F, 5.6F, -4.75F, 2.9216F, 0.0F, 2.0344F));
		body.addOrReplaceChild("rib_1_l_r1", CubeListBuilder.create().texOffs(123, 59).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.2F, 5.35F, -4.05F, 2.6609F, 0.0F, 1.0222F));
		body.addOrReplaceChild("rib_0t_l_r1", CubeListBuilder.create().texOffs(0, 61).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(2.65F, 3.6F, -4.75F, 2.958F, 0.0F, 1.9513F));
		body.addOrReplaceChild("rib_0_l_r1", CubeListBuilder.create().texOffs(71, 59).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.2F, 3.35F, -4.05F, 2.6609F, 0.0F, 1.0222F));
		body.addOrReplaceChild("neck_r1", CubeListBuilder.create().texOffs(123, 53).addBox(-0.75F, -2.25F, -0.5F, 1.5F, 4.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.4F, 1.4F, -4.3F, 2.9497F, 0.0F, -1.0637F));
		body.addOrReplaceChild("rib_3t_r1", CubeListBuilder.create().texOffs(47, 63).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.65F, 9.3F, -4.75F, 2.958F, 0.0F, -1.9513F));
		body.addOrReplaceChild("rib_3_r1", CubeListBuilder.create().texOffs(31, 60).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.2F, 9.05F, -4.05F, 2.6609F, 0.0F, -1.0222F));
		body.addOrReplaceChild("rib_2t_r1", CubeListBuilder.create().texOffs(8, 61).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.8F, 7.6F, -4.75F, 2.9216F, 0.0F, -2.0344F));
		body.addOrReplaceChild("rib_2_r1", CubeListBuilder.create().texOffs(27, 60).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.2F, 7.35F, -4.05F, 2.6609F, 0.0F, -1.0222F));
		body.addOrReplaceChild("rib_1t_r1", CubeListBuilder.create().texOffs(4, 61).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.8F, 5.6F, -4.75F, 2.9216F, 0.0F, -2.0344F));
		body.addOrReplaceChild("rib_1_r1", CubeListBuilder.create().texOffs(123, 59).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.2F, 5.35F, -4.05F, 2.6609F, 0.0F, -1.0222F));
		body.addOrReplaceChild("rib_0t_r1", CubeListBuilder.create().texOffs(0, 61).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.65F, 3.6F, -4.75F, 2.958F, 0.0F, -1.9513F));
		body.addOrReplaceChild("rib_0_r1", CubeListBuilder.create().texOffs(71, 59).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.2F, 3.35F, -4.05F, 2.6609F, 0.0F, -1.0222F));
	}

	private static void right_wing_0(PartDefinition right_wing) {
		right_wing.addOrReplaceChild("quill_4_r1", CubeListBuilder.create().texOffs(33, 54).addBox(-0.5F, -2.25F, -0.5F, 1.0F, 4.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.7041F, -7.0959F, 5.9435F, -3.0495F, 0.0909F, 0.7938F));
		right_wing.addOrReplaceChild("plume_4_r1", CubeListBuilder.create().texOffs(121, 36).addBox(-1.25F, -4.25F, -0.25F, 2.5F, 8.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-6.9926F, -4.8074F, 6.241F, -3.0495F, 0.0909F, 0.7938F));
		right_wing.addOrReplaceChild("quill_3_r1", CubeListBuilder.create().texOffs(119, 53).addBox(-0.5F, -2.75F, -0.5F, 1.0F, 5.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.0902F, -8.4664F, 6.2437F, -3.0207F, 0.0459F, 1.2099F));
		right_wing.addOrReplaceChild("plume_3_r1", CubeListBuilder.create().texOffs(121, 25).addBox(-1.5F, -5.0F, -0.25F, 3.0F, 10.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-9.3339F, -7.2212F, 6.6654F, -3.0207F, 0.0459F, 1.2099F));
		right_wing.addOrReplaceChild("quill_2_r1", CubeListBuilder.create().texOffs(73, 46).addBox(-0.5F, -3.25F, -0.5F, 1.0F, 6.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-7.0842F, -10.4F, 6.0529F, -3.0123F, 0.0F, 1.5708F));
		right_wing.addOrReplaceChild("plume_2_r1", CubeListBuilder.create().texOffs(117, 13).addBox(-1.75F, -5.75F, -0.25F, 3.5F, 11.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-10.902F, -10.4F, 6.5493F, -3.0123F, 0.0F, 1.5708F));
		right_wing.addOrReplaceChild("quill_1_r1", CubeListBuilder.create().texOffs(121, 45).addBox(-0.5F, -3.5F, -0.5F, 1.0F, 7.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-8.2521F, -13.1469F, 6.3248F, -3.0199F, -0.0438F, 1.9145F));
		right_wing.addOrReplaceChild("plume_1_r1", CubeListBuilder.create().texOffs(74, 0).addBox(-1.75F, -6.5F, -0.25F, 3.5F, 13.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-12.2629F, -14.6067F, 6.8462F, -3.0199F, -0.0438F, 1.9145F));
		right_wing.addOrReplaceChild("plume_0_r1", CubeListBuilder.create().texOffs(101, 13).addBox(-2.0F, -6.25F, -0.25F, 4.0F, 12.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-13.0944F, -19.2808F, 6.6343F, -3.0434F, -0.0843F, 2.2781F));
		right_wing.addOrReplaceChild("wgem_r1", CubeListBuilder.create().texOffs(120, 60).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(51, 63).addBox(-0.75F, -0.75F, 0.1F, 1.5F, 1.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.6F, -10.0F, 4.0F, 0.0F, 0.0F, 0.7854F));
		right_wing.addOrReplaceChild("wb_n_r1", CubeListBuilder.create().texOffs(70, 54).addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.85F, -11.9F, 5.3025F, 3.1285F, -0.1286F, -3.0403F));
		right_wing.addOrReplaceChild("wb_x_r1", CubeListBuilder.create().texOffs(85, 53).addBox(-0.75F, -2.25F, -1.0F, 1.5F, 4.5F, 2.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.4F, -9.6F, 5.374F, -3.0437F, 0.0846F, 0.8603F));
		right_wing.addOrReplaceChild("wb_arm_r1", CubeListBuilder.create().texOffs(110, 13).addBox(-1.0F, -5.75F, -0.75F, 2.0F, 11.5F, 1.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-6.65F, -13.2F, 5.7965F, -3.0501F, -0.0915F, 2.3541F));
		right_wing.addOrReplaceChild("wb_2_r1", CubeListBuilder.create().texOffs(50, 46).addBox(-1.0F, -2.75F, -1.0F, 2.0F, 5.5F, 2.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.8F, -7.8F, 4.7F, -2.8489F, -0.1199F, 2.7568F));
		right_wing.addOrReplaceChild("wb_1_r1", CubeListBuilder.create().texOffs(42, 46).addBox(-1.0F, -2.75F, -1.0F, 2.0F, 5.5F, 2.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.3F, -4.2F, 3.05F, -2.6004F, -0.117F, 2.7006F));
		right_wing.addOrReplaceChild("wb_0_r1", CubeListBuilder.create().texOffs(77, 53).addBox(-1.0F, -2.25F, -1.0F, 2.0F, 4.5F, 2.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.3F, -1.0F, 1.15F, -2.6563F, -0.1253F, 2.8904F));
	}

	private static void left_wing_0(PartDefinition left_wing) {
		left_wing.addOrReplaceChild("quill_4_l_r1", CubeListBuilder.create().texOffs(33, 54).mirror().addBox(-0.5F, -2.25F, -0.5F, 1.0F, 4.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.7041F, -7.0959F, 5.9435F, -3.0495F, -0.0909F, -0.7938F));
		left_wing.addOrReplaceChild("plume_4_l_r1", CubeListBuilder.create().texOffs(121, 36).mirror().addBox(-1.25F, -4.25F, -0.25F, 2.5F, 8.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(6.9926F, -4.8074F, 6.241F, -3.0495F, -0.0909F, -0.7938F));
		left_wing.addOrReplaceChild("quill_3_l_r1", CubeListBuilder.create().texOffs(119, 53).mirror().addBox(-0.5F, -2.75F, -0.5F, 1.0F, 5.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(6.0902F, -8.4664F, 6.2437F, -3.0207F, -0.0459F, -1.2099F));
		left_wing.addOrReplaceChild("plume_3_l_r1", CubeListBuilder.create().texOffs(121, 25).mirror().addBox(-1.5F, -5.0F, -0.25F, 3.0F, 10.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(9.3339F, -7.2212F, 6.6654F, -3.0207F, -0.0459F, -1.2099F));
		left_wing.addOrReplaceChild("quill_2_l_r1", CubeListBuilder.create().texOffs(73, 46).mirror().addBox(-0.5F, -3.25F, -0.5F, 1.0F, 6.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(7.0842F, -10.4F, 6.0529F, -3.0123F, 0.0F, -1.5708F));
		left_wing.addOrReplaceChild("plume_2_l_r1", CubeListBuilder.create().texOffs(117, 13).mirror().addBox(-1.75F, -5.75F, -0.25F, 3.5F, 11.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(10.902F, -10.4F, 6.5493F, -3.0123F, 0.0F, -1.5708F));
		left_wing.addOrReplaceChild("quill_1_l_r1", CubeListBuilder.create().texOffs(121, 45).mirror().addBox(-0.5F, -3.5F, -0.5F, 1.0F, 7.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(8.2521F, -13.1469F, 6.3248F, -3.0199F, 0.0438F, -1.9145F));
		left_wing.addOrReplaceChild("plume_1_l_r1", CubeListBuilder.create().texOffs(74, 0).mirror().addBox(-1.75F, -6.5F, -0.25F, 3.5F, 13.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(12.2629F, -14.6067F, 6.8462F, -3.0199F, 0.0438F, -1.9145F));
		left_wing.addOrReplaceChild("plume_0_l_r1", CubeListBuilder.create().texOffs(101, 13).mirror().addBox(-2.0F, -6.25F, -0.25F, 4.0F, 12.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(13.0944F, -19.2808F, 6.6343F, -3.0434F, 0.0843F, -2.2781F));
		left_wing.addOrReplaceChild("wgem_l_r1", CubeListBuilder.create().texOffs(120, 60).mirror().addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(51, 63).mirror().addBox(-0.75F, -0.75F, 0.1F, 1.5F, 1.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.6F, -10.0F, 4.0F, 0.0F, 0.0F, -0.7854F));
		left_wing.addOrReplaceChild("wb_n_l_r1", CubeListBuilder.create().texOffs(70, 54).mirror().addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.85F, -11.9F, 5.3025F, 3.1285F, 0.1286F, 3.0403F));
		left_wing.addOrReplaceChild("wb_x_l_r1", CubeListBuilder.create().texOffs(85, 53).mirror().addBox(-0.75F, -2.25F, -1.0F, 1.5F, 4.5F, 2.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.4F, -9.6F, 5.374F, -3.0437F, -0.0846F, -0.8603F));
		left_wing.addOrReplaceChild("wb_arm_l_r1", CubeListBuilder.create().texOffs(110, 13).mirror().addBox(-1.0F, -5.75F, -0.75F, 2.0F, 11.5F, 1.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(6.65F, -13.2F, 5.7965F, -3.0501F, 0.0915F, -2.3541F));
		left_wing.addOrReplaceChild("wb_2_l_r1", CubeListBuilder.create().texOffs(50, 46).mirror().addBox(-1.0F, -2.75F, -1.0F, 2.0F, 5.5F, 2.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(2.8F, -7.8F, 4.7F, -2.8489F, 0.1199F, -2.7568F));
		left_wing.addOrReplaceChild("wb_1_l_r1", CubeListBuilder.create().texOffs(42, 46).mirror().addBox(-1.0F, -2.75F, -1.0F, 2.0F, 5.5F, 2.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(1.3F, -4.2F, 3.05F, -2.6004F, 0.117F, -2.7006F));
		left_wing.addOrReplaceChild("wb_0_l_r1", CubeListBuilder.create().texOffs(77, 53).mirror().addBox(-1.0F, -2.25F, -1.0F, 2.0F, 4.5F, 2.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.3F, -1.0F, 1.15F, -2.6563F, 0.1253F, -2.8904F));
	}

	private static void heart_0(PartDefinition heart) {
		heart.addOrReplaceChild("heart_r1", CubeListBuilder.create().texOffs(75, 60).addBox(-1.0F, -1.0F, -0.5F, 2.0F, 2.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, 0.0F, 0.7854F));
	}

	private static void cape_0(PartDefinition cape) {
		cape.addOrReplaceChild("cape_r1", CubeListBuilder.create().texOffs(101, 0).addBox(-5.0F, -0.5F, -0.2F, 10.0F, 12.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.5F, 0.2094F, 0.0F, 0.0F));
	}

	private static void right_arm_0(PartDefinition right_arm) {
		right_arm.addOrReplaceChild("clasp_u_r1", CubeListBuilder.create().texOffs(99, 60).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.2F, 1.32F, -4.7F, 0.0F, 0.0F, 0.7854F));
		right_arm.addOrReplaceChild("lame_2e_r1", CubeListBuilder.create().texOffs(0, 46).addBox(-2.35F, -0.2F, -3.5F, 4.0F, 0.5F, 7.0F, new CubeDeformation(0.0F)) .texOffs(100, 37).addBox(-1.95F, -1.55F, -3.5F, 3.5F, 1.5F, 7.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.5F, 6.9F, 0.0F, 0.0F, 0.0F, -0.1571F));
		right_arm.addOrReplaceChild("lame_1e_r1", CubeListBuilder.create().texOffs(26, 37).addBox(-2.9F, -0.2F, -4.0F, 4.5F, 0.5F, 8.0F, new CubeDeformation(0.04F)) .texOffs(77, 37).addBox(-2.5F, -1.55F, -3.75F, 4.0F, 1.5F, 7.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.5F, 5.3F, 0.0F, 0.0F, 0.0F, -0.1571F));
		right_arm.addOrReplaceChild("lame_0e_r1", CubeListBuilder.create().texOffs(0, 37).addBox(-3.1F, -0.2F, -4.25F, 4.5F, 0.5F, 8.5F, new CubeDeformation(0.0F)) .texOffs(28, 27).addBox(-2.95F, -1.55F, -4.0F, 4.5F, 1.5F, 8.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.5F, 3.7F, 0.0F, 0.0F, 0.0F, -0.1571F));
	}

	private static void left_arm_0(PartDefinition left_arm) {
		left_arm.addOrReplaceChild("clasp_u_l_r1", CubeListBuilder.create().texOffs(99, 60).mirror().addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.2F, 1.32F, -4.7F, 0.0F, 0.0F, -0.7854F));
		left_arm.addOrReplaceChild("lame_2e_l_r1", CubeListBuilder.create().texOffs(0, 46).mirror().addBox(-1.65F, -0.2F, -3.5F, 4.0F, 0.5F, 7.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(100, 37).mirror().addBox(-1.55F, -1.55F, -3.5F, 3.5F, 1.5F, 7.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.5F, 6.9F, 0.0F, 0.0F, 0.0F, 0.1571F));
		left_arm.addOrReplaceChild("lame_1e_l_r1", CubeListBuilder.create().texOffs(26, 37).mirror().addBox(-1.6F, -0.2F, -4.0F, 4.5F, 0.5F, 8.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(77, 37).mirror().addBox(-1.5F, -1.55F, -3.75F, 4.0F, 1.5F, 7.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.5F, 5.3F, 0.0F, 0.0F, 0.0F, 0.1571F));
		left_arm.addOrReplaceChild("lame_0e_l_r1", CubeListBuilder.create().texOffs(0, 37).mirror().addBox(-1.4F, -0.2F, -4.25F, 4.5F, 0.5F, 8.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(28, 27).mirror().addBox(-1.55F, -1.55F, -4.0F, 4.5F, 1.5F, 8.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.5F, 3.7F, 0.0F, 0.0F, 0.0F, 0.1571F));
	}
}
