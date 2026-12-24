import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 魂火シリーズ: chestplate。形は soulfire_chestplate.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SoulfireChestplateModel {
	private SoulfireChestplateModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(98, 24).addBox(-5.35F, -0.7F, -3.45F, 1.5F, 3.0F, 7.0F, new CubeDeformation(0.04F)) .texOffs(20, 18).addBox(-4.65F, 1.5F, -4.35F, 2.0F, 9.0F, 0.5F, new CubeDeformation(0.06F)) .texOffs(98, 24).mirror().addBox(3.85F, -0.7F, -3.45F, 1.5F, 3.0F, 7.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(20, 18).mirror().addBox(2.65F, 1.5F, -4.35F, 2.0F, 9.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(26, 0).addBox(-5.0F, 1.05F, -3.25F, 10.0F, 10.5F, 6.5F, new CubeDeformation(0.04F)) .texOffs(25, 27).addBox(-5.0F, 9.5F, -3.5F, 10.0F, 1.5F, 7.0F, new CubeDeformation(0.06F)) .texOffs(26, 17).addBox(-5.25F, 10.8F, -4.0F, 10.5F, 2.0F, 8.0F, new CubeDeformation(0.0F)) .texOffs(111, 40).addBox(-1.75F, 9.8F, -5.15F, 3.5F, 4.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(14, 43).addBox(-1.25F, 10.55F, -5.5F, 2.5F, 2.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(7, 43).addBox(-1.25F, 10.55F, -4.9F, 2.5F, 2.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(71, 36).addBox(-5.0F, -0.9F, 2.7F, 10.0F, 3.5F, 2.0F, new CubeDeformation(0.0F)) .texOffs(47, 42).addBox(-5.0F, -0.45F, -4.35F, 10.0F, 3.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(47, 36).addBox(-5.25F, 0.1F, -4.925F, 10.5F, 4.0F, 1.5F, new CubeDeformation(0.04F)) .texOffs(75, 42).addBox(-2.25F, 6.8F, -4.55F, 4.5F, 3.0F, 0.5F, new CubeDeformation(0.06F)) .texOffs(9, 37).addBox(-1.5F, 4.25F, -6.0F, 3.0F, 3.5F, 2.0F, new CubeDeformation(0.0F)) .texOffs(85, 42).addBox(-2.0F, 7.5F, -6.45F, 4.0F, 1.0F, 2.5F, new CubeDeformation(0.02F)) .texOffs(98, 42).addBox(-2.0F, 3.5F, -6.45F, 4.0F, 1.0F, 2.5F, new CubeDeformation(0.04F)) .texOffs(20, 44).addBox(-1.25F, 2.8F, -6.1F, 2.5F, 1.0F, 2.0F, new CubeDeformation(0.06F)) .texOffs(81, 46).addBox(-0.5F, 2.05F, -5.8F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition heart = body.addOrReplaceChild("heart", CubeListBuilder.create().texOffs(97, 34).addBox(-3.25F, -5.4F, -0.6F, 6.5F, 7.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(35, 44).addBox(-1.0F, -5.2F, -1.95F, 2.0F, 2.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offset(0.0F, 6.8F, -4.4F));
		PartDefinition tabard = body.addOrReplaceChild("tabard", CubeListBuilder.create().texOffs(69, 42).addBox(-1.25F, 0.1F, -1.05F, 2.5F, 4.0F, 0.5F, new CubeDeformation(0.06F)) .texOffs(115, 24).addBox(-2.5F, 0.05F, -0.2F, 5.0F, 8.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 12.6F, -4.2F));
		PartDefinition rear = body.addOrReplaceChild("rear", CubeListBuilder.create().texOffs(98, 13).addBox(-3.0F, -0.2F, -0.1F, 6.0F, 10.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 12.4F, 4.2F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create().texOffs(86, 0).addBox(-3.0F, -2.05F, -2.0F, 4.0F, 8.5F, 4.0F, new CubeDeformation(0.35F)) .texOffs(59, 27).addBox(-4.0F, 4.1F, -2.9F, 5.5F, 3.0F, 6.0F, new CubeDeformation(0.04F)) .texOffs(0, 43).addBox(-2.1F, -1.35F, -4.95F, 3.0F, 3.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(41, 43).addBox(-1.6F, -0.6F, -5.3F, 2.0F, 2.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(29, 44).addBox(-1.6F, -0.6F, -4.7F, 2.0F, 2.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition right_wisp = right_arm.addOrReplaceChild("right_wisp", CubeListBuilder.create().texOffs(119, 40).addBox(-1.55F, -3.9F, -0.85F, 2.5F, 4.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(41, 36).addBox(-0.55F, -3.4F, -1.85F, 0.5F, 4.0F, 2.5F, new CubeDeformation(0.0F)), PartPose.offset(-4.6F, 9.6F, -1.0F));
		PartDefinition right_flame = right_arm.addOrReplaceChild("right_flame", CubeListBuilder.create().texOffs(115, 33).addBox(-2.2F, -5.9F, -2.05F, 4.0F, 6.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(0, 37).addBox(-2.2F, -4.9F, 1.35F, 4.0F, 5.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(86, 13).addBox(-0.45F, -5.4F, -2.75F, 0.5F, 6.0F, 5.5F, new CubeDeformation(0.02F)), PartPose.offset(-3.0F, -2.4F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create().texOffs(86, 0).mirror().addBox(-1.0F, -2.05F, -2.0F, 4.0F, 8.5F, 4.0F, new CubeDeformation(0.36F)).mirror(false) .texOffs(59, 27).mirror().addBox(-1.5F, 4.1F, -2.9F, 5.5F, 3.0F, 6.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(0, 43).mirror().addBox(-0.9F, -1.35F, -4.95F, 3.0F, 3.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(41, 43).mirror().addBox(-0.4F, -0.6F, -5.3F, 2.0F, 2.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(29, 44).mirror().addBox(-0.4F, -0.6F, -4.7F, 2.0F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition left_wisp = left_arm.addOrReplaceChild("left_wisp", CubeListBuilder.create().texOffs(119, 40).mirror().addBox(-0.95F, -3.9F, -0.85F, 2.5F, 4.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(41, 36).mirror().addBox(0.05F, -3.4F, -1.85F, 0.5F, 4.0F, 2.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offset(4.6F, 9.6F, -1.0F));
		PartDefinition left_flame = left_arm.addOrReplaceChild("left_flame", CubeListBuilder.create().texOffs(115, 33).mirror().addBox(-1.8F, -5.9F, -2.05F, 4.0F, 6.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(0, 37).mirror().addBox(-1.8F, -4.9F, 1.35F, 4.0F, 5.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(86, 13).mirror().addBox(-0.05F, -5.4F, -2.75F, 0.5F, 6.0F, 5.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offset(3.0F, -2.4F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition charm = left_leg.addOrReplaceChild("charm", CubeListBuilder.create().texOffs(111, 45).addBox(-1.3F, 3.05F, -1.6F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(119, 45).addBox(-1.55F, 2.65F, -1.85F, 1.5F, 0.5F, 1.5F, new CubeDeformation(0.0F)) .texOffs(14, 46).addBox(-1.55F, 4.45F, -1.85F, 1.5F, 0.5F, 1.5F, new CubeDeformation(0.02F)) .texOffs(125, 44).addBox(-1.05F, 2.2F, -1.35F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.04F)) .texOffs(115, 45).addBox(0.7F, 3.65F, -0.6F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.0F)) .texOffs(40, 46).addBox(0.45F, 3.25F, -0.85F, 1.5F, 0.5F, 1.5F, new CubeDeformation(0.02F)) .texOffs(75, 46).addBox(0.45F, 5.05F, -0.85F, 1.5F, 0.5F, 1.5F, new CubeDeformation(0.04F)) .texOffs(125, 45).addBox(0.95F, 2.8F, -0.35F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offset(3.5F, 1.4F, -4.6F));
		body_0(body);
		right_arm_0(right_arm);
		left_arm_0(left_arm);
		right_leg_0(right_leg);
		left_leg_0(left_leg);
		charm_0(charm);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("right_arm").getChild("right_flame");
		p.zRot += rad(3 * w(s, 3, .2F));
		p.xScale = p.yScale = p.zScale = 1 + .1F * w(s, 6, .2F) + .04F * w(s, 12, .1F);
		p = root.getChild("left_arm").getChild("left_flame");
		p.zRot += rad(3 * w(s, 3, .7F));
		p.xScale = p.yScale = p.zScale = 1 + .1F * w(s, 6, .7F) + .04F * w(s, 12, .1F);
		p = root.getChild("right_arm").getChild("right_wisp");
		p.zRot += rad(4 * w(s, 3, .4F));
		p.xScale = p.yScale = p.zScale = 1 + .12F * w(s, 6, .4F) + .04F * w(s, 12, .1F);
		p = root.getChild("left_arm").getChild("left_wisp");
		p.zRot += rad(4 * w(s, 3, .9F));
		p.xScale = p.yScale = p.zScale = 1 + .12F * w(s, 6, .9F) + .04F * w(s, 12, .1F);
		p = root.getChild("body").getChild("heart");
		p.xScale = p.yScale = p.zScale = 1 + .06F * w(s, 4, 0) + .04F * w(s, 8, .1F);
		p = root.getChild("body").getChild("tabard");
		p.xRot += -rad(1.5F + 1.5F * w(s, 2, .3F)) + .9F * Math.min(0, Math.min(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
		p = root.getChild("body").getChild("rear");
		p.xRot += rad(1.5F - 1.5F * w(s, 2, 0)) + .8F * Math.max(0, Math.max(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
		p = root.getChild("left_leg").getChild("charm");
		p.zRot += rad(4 * w(s, 2, .1F));
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("chain_b_l_r1", CubeListBuilder.create().texOffs(19, 37).mirror().addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.35F, 13.1F, -5.0F, -2.9223F, 0.0F, -2.1176F));
		body.addOrReplaceChild("chain_a_l_r1", CubeListBuilder.create().texOffs(125, 33).mirror().addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(2.4F, 12.9F, -5.075F, 3.0122F, 0.0F, -0.838F));
		body.addOrReplaceChild("chain_b_r1", CubeListBuilder.create().texOffs(19, 37).addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.35F, 13.1F, -5.0F, -2.9223F, 0.0F, 2.1176F));
		body.addOrReplaceChild("chain_a_r1", CubeListBuilder.create().texOffs(125, 33).addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.4F, 12.9F, -5.075F, 3.0122F, 0.0F, 0.838F));
	}

	private static void right_arm_0(PartDefinition right_arm) {
		right_arm.addOrReplaceChild("pad_r_r1", CubeListBuilder.create().texOffs(102, 0).addBox(-0.5F, -2.5F, -3.75F, 1.0F, 5.0F, 7.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.6F, -2.3F, -0.2F, 0.0F, 0.0F, -0.1745F));
		right_arm.addOrReplaceChild("pad_ae_r1", CubeListBuilder.create().texOffs(0, 28).addBox(-1.75F, -0.5F, -4.0F, 3.5F, 1.0F, 8.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.0885F, -0.3018F, 0.0F, 0.0F, 0.0F, -0.3142F));
		right_arm.addOrReplaceChild("pad_a_r1", CubeListBuilder.create().texOffs(63, 17).addBox(-2.0F, -1.25F, -3.75F, 4.0F, 2.5F, 7.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.3F, -1.6F, 0.0F, 0.0F, 0.0F, -0.3142F));
		right_arm.addOrReplaceChild("pad_ce_r1", CubeListBuilder.create().texOffs(82, 27).addBox(-0.5F, -1.25F, -3.25F, 1.0F, 2.5F, 6.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.1172F, 3.9606F, 0.0F, 0.0F, 0.0F, -1.1868F));
		right_arm.addOrReplaceChild("pad_c_r1", CubeListBuilder.create().texOffs(23, 36).addBox(-1.5F, -1.0F, -3.0F, 3.0F, 2.0F, 6.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.5F, 2.7F, 0.0F, 0.0F, 0.0F, -1.1868F));
		right_arm.addOrReplaceChild("pad_be_r1", CubeListBuilder.create().texOffs(111, 13).addBox(-0.5F, -1.5F, -3.75F, 1.0F, 3.0F, 7.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-5.5051F, 1.4614F, 0.0F, 0.0F, 0.0F, -0.8727F));
		right_arm.addOrReplaceChild("pad_b_r1", CubeListBuilder.create().texOffs(0, 18).addBox(-1.5F, -1.25F, -3.5F, 3.0F, 2.5F, 7.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.4F, 0.3F, 0.0F, 0.0F, 0.0F, -0.8727F));
		right_arm.addOrReplaceChild("wide_r1", CubeListBuilder.create().texOffs(59, 0).addBox(-3.4F, -0.15F, -3.5F, 6.0F, 9.5F, 7.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.0F, 5.6F, 0.0F, 0.0F, 0.0F, 0.0873F));
	}

	private static void left_arm_0(PartDefinition left_arm) {
		left_arm.addOrReplaceChild("pad_r_l_r1", CubeListBuilder.create().texOffs(102, 0).mirror().addBox(-0.5F, -2.5F, -3.75F, 1.0F, 5.0F, 7.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.6F, -2.3F, -0.2F, 0.0F, 0.0F, 0.1745F));
		left_arm.addOrReplaceChild("pad_ae_l_r1", CubeListBuilder.create().texOffs(0, 28).mirror().addBox(-1.75F, -0.5F, -4.0F, 3.5F, 1.0F, 8.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(2.0885F, -0.3018F, 0.0F, 0.0F, 0.0F, 0.3142F));
		left_arm.addOrReplaceChild("pad_a_l_r1", CubeListBuilder.create().texOffs(63, 17).mirror().addBox(-2.0F, -1.25F, -3.75F, 4.0F, 2.5F, 7.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(2.3F, -1.6F, 0.0F, 0.0F, 0.0F, 0.3142F));
		left_arm.addOrReplaceChild("pad_ce_l_r1", CubeListBuilder.create().texOffs(82, 27).mirror().addBox(-0.5F, -1.25F, -3.25F, 1.0F, 2.5F, 6.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.1172F, 3.9606F, 0.0F, 0.0F, 0.0F, 1.1868F));
		left_arm.addOrReplaceChild("pad_c_l_r1", CubeListBuilder.create().texOffs(23, 36).mirror().addBox(-1.5F, -1.0F, -3.0F, 3.0F, 2.0F, 6.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.5F, 2.7F, 0.0F, 0.0F, 0.0F, 1.1868F));
		left_arm.addOrReplaceChild("pad_be_l_r1", CubeListBuilder.create().texOffs(111, 13).mirror().addBox(-0.5F, -1.5F, -3.75F, 1.0F, 3.0F, 7.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(5.5051F, 1.4614F, 0.0F, 0.0F, 0.0F, 0.8727F));
		left_arm.addOrReplaceChild("pad_b_l_r1", CubeListBuilder.create().texOffs(0, 18).mirror().addBox(-1.5F, -1.25F, -3.5F, 3.0F, 2.5F, 7.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.4F, 0.3F, 0.0F, 0.0F, 0.0F, 0.8727F));
		left_arm.addOrReplaceChild("wide_l_r1", CubeListBuilder.create().texOffs(59, 0).mirror().addBox(-2.6F, -0.15F, -3.5F, 6.0F, 9.5F, 7.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(1.0F, 5.6F, 0.0F, 0.0F, 0.0F, -0.0873F));
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("robe_r1", CubeListBuilder.create().texOffs(0, 0).addBox(-3.45F, 0.0F, -4.5F, 4.0F, 9.0F, 9.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.1F, 0.5F, 0.0F, 0.0F, 0.0F, 0.1047F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("robe_l_r1", CubeListBuilder.create().texOffs(0, 0).mirror().addBox(-0.55F, 0.0F, -4.5F, 4.0F, 9.0F, 9.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.1F, 0.5F, 0.0F, 0.0F, 0.0F, -0.1047F));
	}

	private static void charm_0(PartDefinition charm) {
		charm.addOrReplaceChild("charm_d_r1", CubeListBuilder.create().texOffs(125, 37).addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.9F, 1.8F, 0.1F, -3.0705F, 0.0F, 3.0703F));
		charm.addOrReplaceChild("charm_c_r1", CubeListBuilder.create().texOffs(125, 41).addBox(-0.5F, -1.25F, -0.25F, 1.0F, 2.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.8F, 1.4F, -0.6F, -2.9764F, 0.0F, 3.1416F));
	}
}
