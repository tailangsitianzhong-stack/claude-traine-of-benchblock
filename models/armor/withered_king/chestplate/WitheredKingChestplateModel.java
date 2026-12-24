import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 枯王シリーズ: chestplate。形は withered_king_chestplate.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class WitheredKingChestplateModel {
	private WitheredKingChestplateModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(0, 27).addBox(-4.775F, -0.95F, -3.75F, 1.0F, 2.5F, 7.5F, new CubeDeformation(0.04F)) .texOffs(119, 47).addBox(-4.1F, 11.5F, -4.875F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(105, 49).addBox(-3.85F, 13.65F, -5.1F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(0, 27).mirror().addBox(3.775F, -0.95F, -3.75F, 1.0F, 2.5F, 7.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(119, 47).mirror().addBox(3.1F, 11.5F, -4.875F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(105, 49).mirror().addBox(3.35F, 13.65F, -5.1F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(0, 0).addBox(-5.0F, 1.05F, -3.25F, 10.0F, 10.5F, 6.5F, new CubeDeformation(0.0F)) .texOffs(108, 13).addBox(-4.5F, 1.5F, -4.1F, 9.0F, 9.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(73, 43).addBox(-2.75F, 2.625F, -4.6F, 5.5F, 6.5F, 0.5F, new CubeDeformation(0.04F)) .texOffs(37, 17).addBox(-4.5F, 1.3F, -5.1F, 9.0F, 9.0F, 0.5F, new CubeDeformation(0.06F)) .texOffs(0, 45).addBox(-4.5F, -0.9F, -4.65F, 9.0F, 4.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(85, 49).addBox(-4.5F, -1.1F, 3.2F, 9.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(0, 17).addBox(-5.25F, 10.7F, -4.05F, 10.5F, 2.0F, 8.0F, new CubeDeformation(0.02F)) .texOffs(119, 43).addBox(-2.4F, 10.1F, -4.9F, 3.0F, 3.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition tabard = body.addOrReplaceChild("tabard", CubeListBuilder.create().texOffs(108, 23).addBox(-2.25F, -0.1F, -0.4F, 4.5F, 9.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 12.6F, -4.2F));
		PartDefinition rear = body.addOrReplaceChild("rear", CubeListBuilder.create().texOffs(58, 16).addBox(-2.5F, -0.2F, -0.1F, 5.0F, 9.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 12.6F, 4.1F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create().texOffs(58, 0).addBox(-3.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.3F)) .texOffs(32, 44).addBox(-3.65F, 3.0F, -2.75F, 5.0F, 1.5F, 5.5F, new CubeDeformation(0.02F)) .texOffs(120, 39).addBox(-2.4F, -0.95F, -4.75F, 3.0F, 3.5F, 0.5F, new CubeDeformation(0.02F)) .texOffs(20, 49).addBox(-2.15F, -0.2F, -4.5F, 2.5F, 2.0F, 1.0F, new CubeDeformation(0.04F)) .texOffs(29, 49).addBox(-1.15F, 0.55F, -5.1F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(32, 36).addBox(-4.1F, 4.65F, -3.0F, 5.5F, 1.5F, 6.0F, new CubeDeformation(0.0F)) .texOffs(32, 27).addBox(-3.8F, 7.0F, -2.75F, 5.0F, 3.5F, 5.5F, new CubeDeformation(0.04F)) .texOffs(73, 36).addBox(-4.1F, 6.7F, -3.0F, 5.5F, 1.0F, 6.0F, new CubeDeformation(0.06F)) .texOffs(96, 42).addBox(-4.1F, 9.9F, -3.0F, 5.5F, 1.0F, 6.0F, new CubeDeformation(0.0F)) .texOffs(53, 44).addBox(-2.0F, 8.05F, -3.0F, 3.5F, 1.0F, 6.0F, new CubeDeformation(0.02F)) .texOffs(17, 27).addBox(-8.6F, -9.4F, -1.45F, 7.0F, 8.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(0, 37).addBox(-7.15F, -7.4F, 1.75F, 5.5F, 6.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create().texOffs(58, 0).mirror().addBox(-1.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.31F)).mirror(false) .texOffs(32, 44).mirror().addBox(-1.35F, 3.0F, -2.75F, 5.0F, 1.5F, 5.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(120, 39).mirror().addBox(-0.6F, -0.95F, -4.75F, 3.0F, 3.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(20, 49).mirror().addBox(-0.35F, -0.2F, -4.5F, 2.5F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(29, 49).mirror().addBox(0.65F, 0.55F, -5.1F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(32, 36).mirror().addBox(-1.4F, 4.65F, -3.0F, 5.5F, 1.5F, 6.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(32, 27).mirror().addBox(-1.2F, 7.0F, -2.75F, 5.0F, 3.5F, 5.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(73, 36).mirror().addBox(-1.4F, 6.7F, -3.0F, 5.5F, 1.0F, 6.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(96, 42).mirror().addBox(-1.4F, 9.9F, -3.0F, 5.5F, 1.0F, 6.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(53, 44).mirror().addBox(-1.5F, 8.05F, -3.0F, 3.5F, 1.0F, 6.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(17, 27).mirror().addBox(1.6F, -9.4F, -1.45F, 7.0F, 8.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(0, 37).mirror().addBox(1.65F, -7.4F, 1.75F, 5.5F, 6.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		body_0(body);
		right_arm_0(right_arm);
		left_arm_0(left_arm);
		right_leg_0(right_leg);
		left_leg_0(left_leg);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("body").getChild("tabard");
		p.xRot += -rad(1.5F + 1.5F * w(s, 2, .3F)) + .9F * Math.min(0, Math.min(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
		p = root.getChild("body").getChild("rear");
		p.xRot += rad(1.5F - 1.5F * w(s, 2, 0)) + .8F * Math.max(0, Math.max(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("belt_x_r1", CubeListBuilder.create().texOffs(123, 23).addBox(-0.75F, -2.25F, -0.25F, 1.5F, 4.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(1.9F, 12.0F, -4.35F, -3.1416F, 0.0F, -1.3371F));
		body.addOrReplaceChild("chain_c_r1", CubeListBuilder.create().texOffs(120, 34).addBox(-0.5F, -2.25F, -0.25F, 1.0F, 4.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.0F, 3.3F, -4.5F, 3.0962F, 0.0F, -0.6889F));
		body.addOrReplaceChild("chain_b_r1", CubeListBuilder.create().texOffs(123, 33).addBox(-0.5F, -2.0F, -0.25F, 1.0F, 4.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(3.15F, 8.45F, -4.575F, 3.1287F, 0.0F, 2.023F));
		body.addOrReplaceChild("chain_a_r1", CubeListBuilder.create().texOffs(120, 29).addBox(-0.5F, -2.25F, -0.25F, 1.0F, 4.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.9F, 8.15F, -4.575F, 3.1308F, 0.0F, -2.0926F));
		body.addOrReplaceChild("chain_h_l_r1", CubeListBuilder.create().texOffs(120, 23).mirror().addBox(-0.5F, -2.5F, -0.25F, 1.0F, 5.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(2.1F, 15.1F, -5.0F, -3.1016F, 0.0F, -3.1416F));
		body.addOrReplaceChild("chain_h_r1", CubeListBuilder.create().texOffs(120, 23).addBox(-0.5F, -2.5F, -0.25F, 1.0F, 5.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.1F, 15.1F, -5.0F, -3.1016F, 0.0F, 3.1416F));
	}

	private static void right_arm_0(PartDefinition right_arm) {
		right_arm.addOrReplaceChild("ant_c_1_r1", CubeListBuilder.create().texOffs(123, 47).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-6.1F, -2.9F, -1.2F, 0.0F, 0.0F, -0.9505F));
		right_arm.addOrReplaceChild("ant_c_0_r1", CubeListBuilder.create().texOffs(28, 45).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.3F, -2.2F, -1.2F, 0.0F, 0.0F, -1.3909F));
		right_arm.addOrReplaceChild("ant_a_1_r1", CubeListBuilder.create().texOffs(123, 47).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.0F, -5.2F, -1.2F, 0.0F, 0.0F, -0.4636F));
		right_arm.addOrReplaceChild("ant_a_0_r1", CubeListBuilder.create().texOffs(28, 45).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.0F, -3.4F, -1.2F, 0.0F, 0.0F, -0.5404F));
		right_arm.addOrReplaceChild("thorn_1_r1", CubeListBuilder.create().texOffs(27, 49).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-5.7F, 8.1F, -0.9F, 0.0F, 0.0F, -0.4049F));
		right_arm.addOrReplaceChild("thorn_0_r1", CubeListBuilder.create().texOffs(123, 47).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.7F, 9.1F, -0.85F, 0.0656F, 0.0F, -1.1659F));
		right_arm.addOrReplaceChild("elbow_p_r1", CubeListBuilder.create().texOffs(20, 45).addBox(-1.0F, -1.0F, -1.0F, 2.0F, 2.0F, 2.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.2F, 5.2F, 0.0F, 0.4636F, -0.4205F, -0.6411F));
		right_arm.addOrReplaceChild("pad_r_r1", CubeListBuilder.create().texOffs(74, 13).addBox(-0.5F, -2.5F, -3.75F, 1.0F, 5.0F, 7.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.8F, -2.3F, -0.2F, 0.0F, 0.0F, -0.1745F));
		right_arm.addOrReplaceChild("pad_ae_r1", CubeListBuilder.create().texOffs(98, 33).addBox(-1.75F, -0.5F, -3.75F, 3.5F, 1.0F, 7.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.0885F, -0.3018F, 0.0F, 0.0F, 0.0F, -0.3142F));
		right_arm.addOrReplaceChild("pad_ce_r1", CubeListBuilder.create().texOffs(17, 36).addBox(-0.5F, -1.25F, -3.25F, 1.0F, 2.5F, 6.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-5.1172F, 3.9606F, 0.0F, 0.0F, 0.0F, -1.1868F));
		right_arm.addOrReplaceChild("pad_c_r1", CubeListBuilder.create().texOffs(55, 36).addBox(-1.5F, -1.0F, -3.0F, 3.0F, 2.0F, 6.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.5F, 2.7F, 0.0F, 0.0F, 0.0F, -1.1868F));
		right_arm.addOrReplaceChild("pad_be_r1", CubeListBuilder.create().texOffs(91, 13).addBox(-0.5F, -1.5F, -3.75F, 1.0F, 3.0F, 7.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.5051F, 1.4614F, 0.0F, 0.0F, 0.0F, -0.8727F));
		right_arm.addOrReplaceChild("pad_b_r1", CubeListBuilder.create().texOffs(78, 26).addBox(-1.5F, -1.25F, -3.5F, 3.0F, 2.5F, 7.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.4F, 0.3F, 0.0F, 0.0F, 0.0F, -0.8727F));
		right_arm.addOrReplaceChild("pad_a_r1", CubeListBuilder.create().texOffs(56, 26).addBox(-2.0F, -1.25F, -3.5F, 4.0F, 2.5F, 7.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.3F, -1.6F, 0.0F, 0.0F, 0.0F, -0.3142F));
	}

	private static void left_arm_0(PartDefinition left_arm) {
		left_arm.addOrReplaceChild("ant_c_1_l_r1", CubeListBuilder.create().texOffs(123, 47).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(6.1F, -2.9F, -1.2F, 0.0F, 0.0F, 0.9505F));
		left_arm.addOrReplaceChild("ant_c_0_l_r1", CubeListBuilder.create().texOffs(28, 45).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.3F, -2.2F, -1.2F, 0.0F, 0.0F, 1.3909F));
		left_arm.addOrReplaceChild("ant_a_1_l_r1", CubeListBuilder.create().texOffs(123, 47).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.0F, -5.2F, -1.2F, 0.0F, 0.0F, 0.4636F));
		left_arm.addOrReplaceChild("ant_a_0_l_r1", CubeListBuilder.create().texOffs(28, 45).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.0F, -3.4F, -1.2F, 0.0F, 0.0F, 0.5404F));
		left_arm.addOrReplaceChild("thorn_1_l_r1", CubeListBuilder.create().texOffs(27, 49).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(5.7F, 8.1F, -0.9F, 0.0F, 0.0F, 0.4049F));
		left_arm.addOrReplaceChild("thorn_0_l_r1", CubeListBuilder.create().texOffs(123, 47).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.7F, 9.1F, -0.85F, 0.0656F, 0.0F, 1.1659F));
		left_arm.addOrReplaceChild("elbow_p_l_r1", CubeListBuilder.create().texOffs(20, 45).mirror().addBox(-1.0F, -1.0F, -1.0F, 2.0F, 2.0F, 2.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.2F, 5.2F, 0.0F, 0.4636F, 0.4205F, 0.6411F));
		left_arm.addOrReplaceChild("pad_r_l_r1", CubeListBuilder.create().texOffs(74, 13).mirror().addBox(-0.5F, -2.5F, -3.75F, 1.0F, 5.0F, 7.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.8F, -2.3F, -0.2F, 0.0F, 0.0F, 0.1745F));
		left_arm.addOrReplaceChild("pad_ae_l_r1", CubeListBuilder.create().texOffs(98, 33).mirror().addBox(-1.75F, -0.5F, -3.75F, 3.5F, 1.0F, 7.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.0885F, -0.3018F, 0.0F, 0.0F, 0.0F, 0.3142F));
		left_arm.addOrReplaceChild("pad_ce_l_r1", CubeListBuilder.create().texOffs(17, 36).mirror().addBox(-0.5F, -1.25F, -3.25F, 1.0F, 2.5F, 6.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(5.1172F, 3.9606F, 0.0F, 0.0F, 0.0F, 1.1868F));
		left_arm.addOrReplaceChild("pad_c_l_r1", CubeListBuilder.create().texOffs(55, 36).mirror().addBox(-1.5F, -1.0F, -3.0F, 3.0F, 2.0F, 6.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.5F, 2.7F, 0.0F, 0.0F, 0.0F, 1.1868F));
		left_arm.addOrReplaceChild("pad_be_l_r1", CubeListBuilder.create().texOffs(91, 13).mirror().addBox(-0.5F, -1.5F, -3.75F, 1.0F, 3.0F, 7.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.5051F, 1.4614F, 0.0F, 0.0F, 0.0F, 0.8727F));
		left_arm.addOrReplaceChild("pad_b_l_r1", CubeListBuilder.create().texOffs(78, 26).mirror().addBox(-1.5F, -1.25F, -3.5F, 3.0F, 2.5F, 7.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.4F, 0.3F, 0.0F, 0.0F, 0.0F, 0.8727F));
		left_arm.addOrReplaceChild("pad_a_l_r1", CubeListBuilder.create().texOffs(56, 26).mirror().addBox(-2.0F, -1.25F, -3.5F, 4.0F, 2.5F, 7.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(2.3F, -1.6F, 0.0F, 0.0F, 0.0F, 0.3142F));
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("tas_c_r1", CubeListBuilder.create().texOffs(123, 28).addBox(-0.5F, -2.25F, -0.25F, 1.0F, 4.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.15F, 3.4F, -5.325F, -3.1307F, 0.0F, 1.3949F));
		right_leg.addOrReplaceChild("tas_d_r1", CubeListBuilder.create().texOffs(102, 0).addBox(-4.0F, 2.2F, -4.75F, 3.5F, 3.5F, 9.5F, new CubeDeformation(0.06F)) .texOffs(74, 0).addBox(-4.15F, 0.0F, -5.0F, 4.0F, 3.0F, 10.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.1F, 0.5F, 0.0F, 0.0F, 0.0F, 0.1571F));
		right_leg.addOrReplaceChild("rags_r1", CubeListBuilder.create().texOffs(33, 0).addBox(-3.45F, -0.2F, -4.25F, 4.0F, 8.0F, 8.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-0.1F, 0.5F, 0.0F, 0.0F, 0.0F, 0.0873F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("tas_c_l_r1", CubeListBuilder.create().texOffs(123, 28).mirror().addBox(-0.5F, -2.25F, -0.25F, 1.0F, 4.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.15F, 3.4F, -5.325F, -3.1307F, 0.0F, -1.3949F));
		left_leg.addOrReplaceChild("tas_d_l_r1", CubeListBuilder.create().texOffs(102, 0).mirror().addBox(0.5F, 2.2F, -4.75F, 3.5F, 3.5F, 9.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(74, 0).mirror().addBox(0.15F, 0.0F, -5.0F, 4.0F, 3.0F, 10.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.1F, 0.5F, 0.0F, 0.0F, 0.0F, -0.1571F));
		left_leg.addOrReplaceChild("rags_l_r1", CubeListBuilder.create().texOffs(33, 0).mirror().addBox(-0.55F, -0.2F, -4.25F, 4.0F, 8.0F, 8.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(0.1F, 0.5F, 0.0F, 0.0F, 0.0F, -0.0873F));
	}
}
