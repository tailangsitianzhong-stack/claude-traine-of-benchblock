import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 陽鉄の熾火シリーズ: leggings。形は sun_ember_leggings.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SunEmberLeggingsModel {
	private SunEmberLeggingsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition belt_ring = body.addOrReplaceChild("belt_ring", CubeListBuilder.create(), PartPose.offset(0.0F, 13.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(0, 0).addBox(-2.0F, 0.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.25F)) .texOffs(88, 13).addBox(-2.15F, 1.1F, -2.85F, 4.0F, 3.5F, 0.5F, new CubeDeformation(0.02F)) .texOffs(112, 0).addBox(-3.0F, -0.45F, -2.7F, 1.0F, 5.5F, 6.0F, new CubeDeformation(0.04F)) .texOffs(78, 13).addBox(-2.25F, 0.25F, 2.3F, 4.0F, 4.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(88, 17).addBox(-3.05F, 0.1F, -3.6F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(19, 21).addBox(-3.1F, 2.95F, -3.6F, 1.5F, 2.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(94, 17).addBox(-0.15F, 1.2F, -3.95F, 2.0F, 2.0F, 1.5F, new CubeDeformation(0.04F)) .texOffs(101, 17).addBox(0.4F, 3.05F, -3.95F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.06F)) .texOffs(107, 17).addBox(-3.1F, 3.2F, -4.05F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(84, 19).addBox(0.9F, 3.55F, -4.4F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(112, 12).addBox(-3.1F, 5.1F, -3.25F, 1.0F, 2.0F, 6.5F, new CubeDeformation(0.02F)) .texOffs(0, 20).addBox(-2.7F, 5.1F, 2.35F, 4.5F, 2.0F, 1.0F, new CubeDeformation(0.04F)) .texOffs(16, 13).addBox(-2.675F, 6.85F, -3.1F, 4.5F, 1.5F, 6.0F, new CubeDeformation(0.06F)) .texOffs(59, 13).addBox(-2.335F, 7.9F, -2.85F, 4.0F, 2.5F, 5.5F, new CubeDeformation(0.0F)) .texOffs(30, 21).addBox(-1.55F, 7.1F, -3.3F, 2.5F, 1.5F, 0.4F, new CubeDeformation(0.02F)) .texOffs(37, 13).addBox(-2.675F, 10.15F, -3.3F, 4.5F, 1.0F, 6.5F, new CubeDeformation(0.04F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition right_knee = right_leg.addOrReplaceChild("right_knee", CubeListBuilder.create(), PartPose.offset(-0.3F, 4.3F, -4.9F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(0, 0).mirror().addBox(-2.0F, 0.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.26F)).mirror(false) .texOffs(88, 13).mirror().addBox(-1.85F, 1.1F, -2.85F, 4.0F, 3.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(112, 0).mirror().addBox(2.0F, -0.45F, -2.7F, 1.0F, 5.5F, 6.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(78, 13).mirror().addBox(-1.75F, 0.25F, 2.3F, 4.0F, 4.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(88, 17).mirror().addBox(1.05F, 0.1F, -3.6F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(19, 21).mirror().addBox(1.6F, 2.95F, -3.6F, 1.5F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(94, 17).mirror().addBox(-1.85F, 1.2F, -3.95F, 2.0F, 2.0F, 1.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(101, 17).mirror().addBox(-1.9F, 3.05F, -3.95F, 1.5F, 2.0F, 1.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(107, 17).mirror().addBox(2.1F, 3.2F, -4.05F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(84, 19).mirror().addBox(-1.9F, 3.55F, -4.4F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(112, 12).mirror().addBox(2.1F, 5.1F, -3.25F, 1.0F, 2.0F, 6.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(0, 20).mirror().addBox(-1.8F, 5.1F, 2.35F, 4.5F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(16, 13).mirror().addBox(-1.825F, 6.85F, -3.1F, 4.5F, 1.5F, 6.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(59, 13).mirror().addBox(-1.665F, 7.9F, -2.85F, 4.0F, 2.5F, 5.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(30, 21).mirror().addBox(-0.95F, 7.1F, -3.3F, 2.5F, 1.5F, 0.4F, new CubeDeformation(0.03F)).mirror(false) .texOffs(37, 13).mirror().addBox(-1.825F, 10.15F, -3.3F, 4.5F, 1.0F, 6.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition left_knee = left_leg.addOrReplaceChild("left_knee", CubeListBuilder.create(), PartPose.offset(0.3F, 4.3F, -4.9F));
		belt_ring_0(belt_ring);
		right_leg_0(right_leg);
		right_knee_0(right_knee);
		left_leg_0(left_leg);
		left_knee_0(left_knee);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("body").getChild("belt_ring");
		p.yRot += -rad(7.5F * s);
		p.y += -.25F * w(s, 1, 0);
		p = root.getChild("right_leg").getChild("right_knee");
		p.yRot += -rad(60 * s);
		p.y += -.3F * w(s, 2, 0);
		p = root.getChild("left_leg").getChild("left_knee");
		p.yRot += rad(60 * s);
		p.y += -.3F * w(s, 2, .3F);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void belt_ring_0(PartDefinition belt_ring) {
		belt_ring.addOrReplaceChild("links_1_r1", CubeListBuilder.create().texOffs(64, 0).addBox(-6.0F, -0.5F, -6.0F, 12.0F, 1.0F, 12.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, 0.3927F, 0.0F));
		belt_ring.addOrReplaceChild("links_0_r1", CubeListBuilder.create().texOffs(16, 0).addBox(-6.0F, -0.5F, -6.0F, 12.0F, 1.0F, 12.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, -0.3927F, 0.0F));
		belt_ring.addOrReplaceChild("plate_7_r1", CubeListBuilder.create().texOffs(97, 13).addBox(-2.0F, -1.25F, -0.5F, 4.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)), PartPose.offsetAndRotation(2.2004F, 0.0F, -5.3123F, 0.0F, 5.8905F, 0.0F));
		belt_ring.addOrReplaceChild("plate_6_r1", CubeListBuilder.create().texOffs(97, 13).addBox(-2.0F, -1.25F, -0.5F, 4.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)), PartPose.offsetAndRotation(5.3123F, 0.0F, -2.2004F, 0.0F, 5.1051F, 0.0F));
		belt_ring.addOrReplaceChild("plate_5_r1", CubeListBuilder.create().texOffs(97, 13).addBox(-2.0F, -1.25F, -0.5F, 4.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)), PartPose.offsetAndRotation(5.3123F, 0.0F, 2.2004F, 0.0F, 4.3197F, 0.0F));
		belt_ring.addOrReplaceChild("plate_4_r1", CubeListBuilder.create().texOffs(97, 13).addBox(-2.0F, -1.25F, -0.5F, 4.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)), PartPose.offsetAndRotation(2.2004F, 0.0F, 5.3123F, 0.0F, 3.5343F, 0.0F));
		belt_ring.addOrReplaceChild("plate_3_r1", CubeListBuilder.create().texOffs(97, 13).addBox(-2.0F, -1.25F, -0.5F, 4.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)), PartPose.offsetAndRotation(-2.2004F, 0.0F, 5.3123F, 0.0F, 2.7489F, 0.0F));
		belt_ring.addOrReplaceChild("plate_2_r1", CubeListBuilder.create().texOffs(97, 13).addBox(-2.0F, -1.25F, -0.5F, 4.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)), PartPose.offsetAndRotation(-5.3123F, 0.0F, 2.2004F, 0.0F, 1.9635F, 0.0F));
		belt_ring.addOrReplaceChild("plate_1_r1", CubeListBuilder.create().texOffs(97, 13).addBox(-2.0F, -1.25F, -0.5F, 4.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)), PartPose.offsetAndRotation(-5.3123F, 0.0F, -2.2004F, 0.0F, 1.1781F, 0.0F));
		belt_ring.addOrReplaceChild("plate_0_r1", CubeListBuilder.create().texOffs(97, 13).addBox(-2.0F, -1.25F, -0.5F, 4.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)), PartPose.offsetAndRotation(-2.2004F, 0.0F, -5.3123F, 0.0F, 0.3927F, 0.0F));
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("prow_c_r1", CubeListBuilder.create().texOffs(107, 13).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.3F, 6.5F, -4.75F, 0.0F, -0.7854F, 0.0F));
		right_leg.addOrReplaceChild("prow_i_r1", CubeListBuilder.create().texOffs(8, 16).addBox(-0.1F, -1.85F, 0.0F, 2.5F, 2.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-0.3F, 6.8F, -4.9F, 0.0F, -0.4887F, -0.2269F));
		right_leg.addOrReplaceChild("prow_o_r1", CubeListBuilder.create().texOffs(0, 16).addBox(-2.95F, -1.85F, 0.0F, 3.0F, 2.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.3F, 6.8F, -4.9F, 0.0F, 0.4887F, 0.2269F));
	}

	private static void right_knee_0(PartDefinition right_knee) {
		right_knee.addOrReplaceChild("gem_3_r1", CubeListBuilder.create().texOffs(82, 19).addBox(-0.25F, -1.75F, -0.25F, 0.5F, 3.5F, 0.5F, new CubeDeformation(0.04F)) .texOffs(78, 19).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(24, 21).addBox(-0.75F, -0.75F, -0.75F, 1.5F, 1.5F, 1.5F, new CubeDeformation(0.0F)) .texOffs(11, 21).addBox(-1.0F, -0.25F, -1.0F, 2.0F, 0.5F, 2.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, -0.7854F, 0.0F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("prow_c_l_r1", CubeListBuilder.create().texOffs(107, 13).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.3F, 6.5F, -4.75F, 0.0F, 0.7854F, 0.0F));
		left_leg.addOrReplaceChild("prow_i_l_r1", CubeListBuilder.create().texOffs(8, 16).mirror().addBox(-2.4F, -1.85F, 0.0F, 2.5F, 2.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(0.3F, 6.8F, -4.9F, 0.0F, 0.4887F, 0.2269F));
		left_leg.addOrReplaceChild("prow_o_l_r1", CubeListBuilder.create().texOffs(0, 16).mirror().addBox(-0.05F, -1.85F, 0.0F, 3.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.3F, 6.8F, -4.9F, 0.0F, -0.4887F, -0.2269F));
	}

	private static void left_knee_0(PartDefinition left_knee) {
		left_knee.addOrReplaceChild("gem_3_l_r1", CubeListBuilder.create().texOffs(82, 19).mirror().addBox(-0.25F, -1.75F, -0.25F, 0.5F, 3.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(78, 19).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(24, 21).mirror().addBox(-0.75F, -0.75F, -0.75F, 1.5F, 1.5F, 1.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(11, 21).mirror().addBox(-1.0F, -0.25F, -1.0F, 2.0F, 0.5F, 2.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, 0.7854F, 0.0F));
	}
}
