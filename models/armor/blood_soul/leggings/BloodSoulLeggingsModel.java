import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 血冥の魂シリーズ: leggings。形は blood_soul_leggings.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class BloodSoulLeggingsModel {
	private BloodSoulLeggingsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(9, 22).addBox(-3.0F, 11.65F, -4.95F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(9, 22).mirror().addBox(2.0F, 11.65F, -4.95F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(58, 10).addBox(-5.0F, 11.3F, -3.75F, 10.0F, 1.0F, 7.5F, new CubeDeformation(0.04F)) .texOffs(16, 12).addBox(-4.75F, 12.15F, -3.5F, 9.5F, 1.5F, 7.0F, new CubeDeformation(0.06F)) .texOffs(93, 10).addBox(-5.0F, 13.5F, -3.75F, 10.0F, 1.0F, 7.5F, new CubeDeformation(0.0F)) .texOffs(0, 23).addBox(-1.75F, 11.4F, 3.2F, 3.5F, 3.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(114, 19).addBox(-2.0F, 10.9F, -5.5F, 4.0F, 5.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition tabard = body.addOrReplaceChild("tabard", CubeListBuilder.create().texOffs(0, 15).addBox(-2.0F, 2.5F, -4.8F, 4.0F, 7.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 12.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(0, 0).addBox(-2.0F, 1.0F, -2.0F, 4.0F, 11.0F, 4.0F, new CubeDeformation(0.25F)) .texOffs(36, 0).addBox(-2.9F, 1.45F, -3.0F, 5.0F, 4.5F, 6.0F, new CubeDeformation(0.02F)) .texOffs(16, 0).addBox(-2.6F, 5.975F, -2.75F, 4.5F, 6.0F, 5.5F, new CubeDeformation(0.04F)) .texOffs(49, 19).addBox(-3.075F, 5.9F, -3.25F, 5.0F, 1.5F, 6.5F, new CubeDeformation(0.06F)) .texOffs(72, 19).addBox(-2.725F, 9.4F, -3.0F, 4.5F, 1.5F, 6.0F, new CubeDeformation(0.0F)) .texOffs(15, 21).addBox(-1.25F, 4.8F, -4.5F, 2.0F, 4.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(26, 21).addBox(-0.4F, 3.1F, -3.1F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(101, 25).addBox(-2.45F, 4.15F, -2.9F, 2.0F, 2.0F, 2.0F, new CubeDeformation(0.02F)) .texOffs(32, 21).addBox(-2.7F, 4.7F, -0.7F, 1.5F, 1.5F, 3.0F, new CubeDeformation(0.04F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition right_arc = right_leg.addOrReplaceChild("right_arc", CubeListBuilder.create().texOffs(58, 0).addBox(-3.75F, -1.0F, -3.75F, 7.5F, 2.0F, 7.5F, new CubeDeformation(0.02F)), PartPose.offset(-0.25F, 8.5F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(0, 0).mirror().addBox(-2.0F, 1.0F, -2.0F, 4.0F, 11.0F, 4.0F, new CubeDeformation(0.26F)).mirror(false) .texOffs(36, 0).mirror().addBox(-2.1F, 1.45F, -3.0F, 5.0F, 4.5F, 6.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(16, 0).mirror().addBox(-1.9F, 5.975F, -2.75F, 4.5F, 6.0F, 5.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(49, 19).mirror().addBox(-1.925F, 5.9F, -3.25F, 5.0F, 1.5F, 6.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(72, 19).mirror().addBox(-1.775F, 9.4F, -3.0F, 4.5F, 1.5F, 6.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(15, 21).mirror().addBox(-0.75F, 4.8F, -4.5F, 2.0F, 4.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(26, 21).mirror().addBox(-1.1F, 3.1F, -3.1F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(101, 25).mirror().addBox(0.45F, 4.15F, -2.9F, 2.0F, 2.0F, 2.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(32, 21).mirror().addBox(1.2F, 4.7F, -0.7F, 1.5F, 1.5F, 3.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition left_arc = left_leg.addOrReplaceChild("left_arc", CubeListBuilder.create().texOffs(58, 0).mirror().addBox(-3.75F, -1.0F, -3.75F, 7.5F, 2.0F, 7.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offset(0.25F, 8.5F, 0.0F));
		body_0(body);
		right_leg_0(right_leg);
		right_arc_0(right_arc);
		left_leg_0(left_leg);
		left_arc_0(left_arc);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("body").getChild("tabard");
		p.xRot += -rad(1.5F + 1.5F * w(s, 2, .3F)) + .9F * Math.min(0, Math.min(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
		p = root.getChild("right_leg").getChild("right_arc");
		p.yRot += -rad(120 * s);
		p.y += -.6F * w(s, 2, 0);
		p = root.getChild("left_leg").getChild("left_arc");
		p.yRot += rad(120 * s);
		p.y += -.6F * w(s, 2, .5F);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("buckle_d_r1", CubeListBuilder.create().texOffs(119, 25).addBox(-1.0F, -1.0F, -0.5F, 2.0F, 2.0F, 1.0F, new CubeDeformation(-0.04F)), PartPose.offsetAndRotation(0.0F, 13.8F, -4.5F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("buckle_u_r1", CubeListBuilder.create().texOffs(113, 25).addBox(-1.0F, -1.0F, -0.5F, 2.0F, 2.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 13.0F, -4.5F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("brk_d_l_r1", CubeListBuilder.create().texOffs(109, 25).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.45F, 15.1F, -4.75F, 3.0233F, 0.0F, 0.9828F));
		body.addOrReplaceChild("brk_d_r1", CubeListBuilder.create().texOffs(109, 25).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.45F, 15.1F, -4.75F, 3.0233F, 0.0F, -0.9828F));
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("strip_b_r1", CubeListBuilder.create().texOffs(93, 19).addBox(-1.75F, -3.0F, -0.25F, 3.5F, 6.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 5.0F, 3.95F, 0.1161F, 0.0F, 0.0333F));
		right_leg.addOrReplaceChild("strip_f_r1", CubeListBuilder.create().texOffs(123, 19).addBox(-1.0F, -2.5F, -0.25F, 2.0F, 5.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.5F, 4.5F, -3.9F, -3.0237F, 0.0F, -2.9829F));
		right_leg.addOrReplaceChild("shard_2t_r1", CubeListBuilder.create().texOffs(30, 26).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.9506F, 7.8955F, 2.1F, -0.7854F, 0.0F, -2.8319F));
		right_leg.addOrReplaceChild("shard_2_r1", CubeListBuilder.create().texOffs(41, 21).addBox(-0.75F, -1.75F, -0.5F, 1.5F, 3.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.4324F, 6.2764F, 2.1F, 0.3097F, -1.5708F, 0.0F));
		right_leg.addOrReplaceChild("shard_1t_r1", CubeListBuilder.create().texOffs(9, 26).addBox(-0.5F, -0.75F, -0.75F, 1.0F, 1.5F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.6211F, 9.9909F, 0.3F, -0.7854F, 0.0F, -2.8319F));
		right_leg.addOrReplaceChild("shard_1_r1", CubeListBuilder.create().texOffs(9, 15).addBox(-1.0F, -2.75F, -0.5F, 2.0F, 5.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.7677F, 7.3241F, 0.3F, 0.3097F, -1.5708F, 0.0F));
		right_leg.addOrReplaceChild("shard_0t_r1", CubeListBuilder.create().texOffs(26, 26).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-5.1334F, 8.467F, -1.7F, -0.7854F, 0.0F, -2.8319F));
		right_leg.addOrReplaceChild("shard_0_r1", CubeListBuilder.create().texOffs(20, 21).addBox(-1.0F, -2.0F, -0.5F, 2.0F, 4.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.5239F, 6.5621F, -1.7F, 0.3097F, -1.5708F, 0.0F));
		right_leg.addOrReplaceChild("panel_g_r1", CubeListBuilder.create().texOffs(14, 26).addBox(-0.25F, -0.75F, -0.75F, 0.5F, 1.5F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.4767F, 3.0334F, 0.0F, -0.7854F, 0.0F, -2.8319F));
		right_leg.addOrReplaceChild("panel_r1", CubeListBuilder.create().texOffs(101, 19).addBox(-2.75F, -2.5F, -0.5F, 5.5F, 5.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.1705F, 3.8953F, 0.0F, 0.3097F, -1.5708F, 0.0F));
		right_leg.addOrReplaceChild("knee_d_r1", CubeListBuilder.create().texOffs(22, 26).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(-0.04F)), PartPose.offsetAndRotation(-0.25F, 7.44F, -3.6F, 0.0F, 0.0F, 0.7854F));
		right_leg.addOrReplaceChild("knee_u_r1", CubeListBuilder.create().texOffs(18, 26).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.25F, 6.16F, -3.6F, 0.0F, 0.0F, 0.7854F));
	}

	private static void right_arc_0(PartDefinition right_arc) {
		right_arc.addOrReplaceChild("arc_1_r1", CubeListBuilder.create().texOffs(88, 0).addBox(-3.75F, -1.0F, -3.75F, 7.5F, 2.0F, 7.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, 0.7854F, 0.0F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("strip_b_l_r1", CubeListBuilder.create().texOffs(93, 19).mirror().addBox(-1.75F, -3.0F, -0.25F, 3.5F, 6.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.0F, 5.0F, 3.95F, 0.1161F, 0.0F, -0.0333F));
		left_leg.addOrReplaceChild("strip_f_l_r1", CubeListBuilder.create().texOffs(123, 19).mirror().addBox(-1.0F, -2.5F, -0.25F, 2.0F, 5.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(1.5F, 4.5F, -3.9F, -3.0237F, 0.0F, 2.9829F));
		left_leg.addOrReplaceChild("shard_2t_l_r1", CubeListBuilder.create().texOffs(30, 26).mirror().addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.9506F, 7.8955F, 2.1F, -0.7854F, 0.0F, 2.8319F));
		left_leg.addOrReplaceChild("shard_2_l_r1", CubeListBuilder.create().texOffs(41, 21).mirror().addBox(-0.75F, -1.75F, -0.5F, 1.5F, 3.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.4324F, 6.2764F, 2.1F, 0.3097F, 1.5708F, 0.0F));
		left_leg.addOrReplaceChild("shard_1t_l_r1", CubeListBuilder.create().texOffs(9, 26).mirror().addBox(-0.5F, -0.75F, -0.75F, 1.0F, 1.5F, 1.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.6211F, 9.9909F, 0.3F, -0.7854F, 0.0F, 2.8319F));
		left_leg.addOrReplaceChild("shard_1_l_r1", CubeListBuilder.create().texOffs(9, 15).mirror().addBox(-1.0F, -2.75F, -0.5F, 2.0F, 5.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.7677F, 7.3241F, 0.3F, 0.3097F, 1.5708F, 0.0F));
		left_leg.addOrReplaceChild("shard_0t_l_r1", CubeListBuilder.create().texOffs(26, 26).mirror().addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(5.1334F, 8.467F, -1.7F, -0.7854F, 0.0F, 2.8319F));
		left_leg.addOrReplaceChild("shard_0_l_r1", CubeListBuilder.create().texOffs(20, 21).mirror().addBox(-1.0F, -2.0F, -0.5F, 2.0F, 4.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.5239F, 6.5621F, -1.7F, 0.3097F, 1.5708F, 0.0F));
		left_leg.addOrReplaceChild("panel_g_l_r1", CubeListBuilder.create().texOffs(14, 26).mirror().addBox(-0.25F, -0.75F, -0.75F, 0.5F, 1.5F, 1.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.4767F, 3.0334F, 0.0F, -0.7854F, 0.0F, 2.8319F));
		left_leg.addOrReplaceChild("panel_l_r1", CubeListBuilder.create().texOffs(101, 19).mirror().addBox(-2.75F, -2.5F, -0.5F, 5.5F, 5.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.1705F, 3.8953F, 0.0F, 0.3097F, 1.5708F, 0.0F));
		left_leg.addOrReplaceChild("knee_d_l_r1", CubeListBuilder.create().texOffs(22, 26).mirror().addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(-0.03F)).mirror(false), PartPose.offsetAndRotation(0.25F, 7.44F, -3.6F, 0.0F, 0.0F, -0.7854F));
		left_leg.addOrReplaceChild("knee_u_l_r1", CubeListBuilder.create().texOffs(18, 26).mirror().addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.25F, 6.16F, -3.6F, 0.0F, 0.0F, -0.7854F));
	}

	private static void left_arc_0(PartDefinition left_arc) {
		left_arc.addOrReplaceChild("arc_1_l_r1", CubeListBuilder.create().texOffs(88, 0).mirror().addBox(-3.75F, -1.0F, -3.75F, 7.5F, 2.0F, 7.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, -0.7854F, 0.0F));
	}
}
