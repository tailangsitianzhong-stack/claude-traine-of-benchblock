import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 大海の海王シリーズ: leggings。形は sea_king_leggings.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SeaKingLeggingsModel {
	private SeaKingLeggingsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(100, 40).addBox(-6.05F, 12.5F, -4.0F, 1.5F, 2.0F, 3.5F, new CubeDeformation(0.06F)) .texOffs(56, 41).addBox(-6.9F, 11.6F, -4.15F, 2.0F, 1.0F, 3.0F, new CubeDeformation(0.0F)) .texOffs(41, 45).addBox(-7.15F, 12.5F, -4.0F, 1.0F, 1.0F, 2.0F, new CubeDeformation(0.02F)) .texOffs(100, 40).mirror().addBox(4.55F, 12.5F, -4.0F, 1.5F, 2.0F, 3.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(56, 41).mirror().addBox(4.9F, 11.6F, -4.15F, 2.0F, 1.0F, 3.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(41, 45).mirror().addBox(6.15F, 12.5F, -4.0F, 1.0F, 1.0F, 2.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(76, 40).addBox(-4.0F, 13.3F, -2.0F, 8.0F, 2.0F, 4.0F, new CubeDeformation(0.4F)) .texOffs(16, 12).addBox(-5.25F, 13.1F, -4.5F, 10.5F, 2.0F, 9.0F, new CubeDeformation(0.06F)) .texOffs(49, 41).addBox(-1.25F, 12.95F, -5.35F, 2.5F, 2.5F, 1.0F, new CubeDeformation(0.0F)) .texOffs(47, 45).addBox(-0.75F, 13.45F, -5.7F, 1.5F, 1.5F, 0.5F, new CubeDeformation(0.02F)) .texOffs(41, 41).addBox(-1.5F, 12.75F, 4.2F, 3.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition tabard = body.addOrReplaceChild("tabard", CubeListBuilder.create().texOffs(20, 34).addBox(-2.0F, 3.4F, -4.8F, 4.0F, 5.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, 12.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(0, 0).addBox(-2.0F, 1.0F, -2.0F, 4.0F, 11.0F, 4.0F, new CubeDeformation(0.25F)) .texOffs(0, 34).addBox(-2.525F, 2.65F, -2.75F, 4.5F, 1.0F, 5.5F, new CubeDeformation(0.02F)) .texOffs(36, 23).addBox(-2.675F, 3.6F, -3.25F, 4.5F, 3.0F, 6.5F, new CubeDeformation(0.04F)) .texOffs(36, 33).addBox(-2.4F, 6.4F, -3.0F, 4.0F, 2.0F, 6.0F, new CubeDeformation(0.06F)) .texOffs(58, 32).addBox(-2.325F, 8.45F, -2.5F, 4.0F, 3.5F, 5.0F, new CubeDeformation(0.0F)) .texOffs(36, 41).addBox(-1.15F, 7.5F, -3.1F, 2.0F, 4.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(88, 23).addBox(-3.85F, 5.9F, -3.75F, 7.0F, 1.0F, 7.5F, new CubeDeformation(0.04F)) .texOffs(102, 32).addBox(-3.25F, 9.6F, -3.25F, 6.0F, 1.0F, 6.5F, new CubeDeformation(0.02F)) .texOffs(55, 45).addBox(-2.0F, 3.05F, -5.0F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition right_stream = right_leg.addOrReplaceChild("right_stream", CubeListBuilder.create(), PartPose.offset(-0.15F, 7.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(0, 0).mirror().addBox(-2.0F, 1.0F, -2.0F, 4.0F, 11.0F, 4.0F, new CubeDeformation(0.26F)).mirror(false) .texOffs(0, 34).mirror().addBox(-1.975F, 2.65F, -2.75F, 4.5F, 1.0F, 5.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(36, 23).mirror().addBox(-1.825F, 3.6F, -3.25F, 4.5F, 3.0F, 6.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(36, 33).mirror().addBox(-1.6F, 6.4F, -3.0F, 4.0F, 2.0F, 6.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(58, 32).mirror().addBox(-1.675F, 8.45F, -2.5F, 4.0F, 3.5F, 5.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(36, 41).mirror().addBox(-0.85F, 7.5F, -3.1F, 2.0F, 4.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(88, 23).mirror().addBox(-3.15F, 5.9F, -3.75F, 7.0F, 1.0F, 7.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(102, 32).mirror().addBox(-2.75F, 9.6F, -3.25F, 6.0F, 1.0F, 6.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(55, 45).mirror().addBox(1.0F, 3.05F, -5.0F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition left_stream = left_leg.addOrReplaceChild("left_stream", CubeListBuilder.create(), PartPose.offset(0.15F, 7.0F, 0.0F));
		body_0(body);
		right_leg_0(right_leg);
		right_stream_0(right_stream);
		left_leg_0(left_leg);
		left_stream_0(left_stream);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("right_leg").getChild("right_stream");
		p.yRot += rad(120 * s);
		p = root.getChild("left_leg").getChild("left_stream");
		p.yRot += -rad(120 * s);
		p = root.getChild("body").getChild("tabard");
		p.xRot += -rad(1.5F + 1.5F * w(s, 2, 0)) + .9F * Math.min(0, Math.min(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("buckle_1_r1", CubeListBuilder.create().texOffs(0, 41).addBox(-2.0F, -0.5F, -2.0F, 4.0F, 1.0F, 4.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 14.2F, -4.9F, -1.5708F, 0.0F, -0.7854F));
		body.addOrReplaceChild("buckle_0_r1", CubeListBuilder.create().texOffs(110, 40).addBox(-2.0F, -0.5F, -2.0F, 4.0F, 1.0F, 4.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 14.2F, -4.9F, -1.5708F, 0.0F, 0.0F));
		body.addOrReplaceChild("belt_2_r1", CubeListBuilder.create().texOffs(55, 0).addBox(-4.75F, -1.0F, -5.0F, 9.5F, 2.0F, 10.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 14.1F, 0.0F, 0.0F, 1.0472F, 0.0F));
		body.addOrReplaceChild("belt_1_r1", CubeListBuilder.create().texOffs(16, 0).addBox(-5.0F, -1.0F, -4.75F, 10.0F, 2.0F, 9.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 14.1F, 0.0F, 0.0F, 0.5236F, 0.0F));
		body.addOrReplaceChild("back_co_t0_l_r1", CubeListBuilder.create().texOffs(74, 41).mirror().addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.7F, 11.8F, 5.7F, -0.0882F, 0.0F, 0.7854F));
		body.addOrReplaceChild("back_co_1_l_r1", CubeListBuilder.create().texOffs(126, 40).mirror().addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.65F, 11.6F, 5.7F, -0.0967F, 0.0F, -0.245F));
		body.addOrReplaceChild("back_co_0_l_r1", CubeListBuilder.create().texOffs(28, 44).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(2.75F, 13.5F, 5.2F, -0.4132F, 0.0F, 0.1651F));
		body.addOrReplaceChild("back_co_t0_r1", CubeListBuilder.create().texOffs(74, 41).addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.7F, 11.8F, 5.7F, -0.0882F, 0.0F, -0.7854F));
		body.addOrReplaceChild("back_co_1_r1", CubeListBuilder.create().texOffs(126, 40).addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.65F, 11.6F, 5.7F, -0.0967F, 0.0F, 0.245F));
		body.addOrReplaceChild("back_co_0_r1", CubeListBuilder.create().texOffs(28, 44).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.75F, 13.5F, 5.2F, -0.4132F, 0.0F, -0.1651F));
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("hang_90_r1", CubeListBuilder.create().texOffs(32, 44).addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-1.5F, 5.4F, -4.7F, 0.0F, -2.3562F, 0.0F));
		right_leg.addOrReplaceChild("hang_0_r1", CubeListBuilder.create().texOffs(32, 44).addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.5F, 5.4F, -4.7F, 0.0F, -0.7854F, 0.0F));
		right_leg.addOrReplaceChild("cloth_2_r1", CubeListBuilder.create().texOffs(20, 40).addBox(-1.75F, -2.5F, -0.25F, 3.5F, 5.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.9539F, 5.1F, 4.1198F, 0.2165F, -0.4887F, 0.0F));
		right_leg.addOrReplaceChild("cloth_1_r1", CubeListBuilder.create().texOffs(29, 39).addBox(-1.5F, -2.25F, -0.25F, 3.0F, 4.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.7905F, 4.85F, 0.7496F, 0.2165F, -1.3963F, 0.0F));
		right_leg.addOrReplaceChild("cloth_0_r1", CubeListBuilder.create().texOffs(29, 34).addBox(-1.5F, -2.25F, -0.25F, 3.0F, 4.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.1008F, 4.85F, -2.7182F, -2.925F, -0.9076F, 3.1416F));
		right_leg.addOrReplaceChild("pr_d_r1", CubeListBuilder.create().texOffs(74, 44).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.35F, 9.25F, -1.1F, 0.1346F, 0.0F, -0.4939F));
		right_leg.addOrReplaceChild("ring_d_1_r1", CubeListBuilder.create().texOffs(76, 32).addBox(-3.25F, -0.5F, -3.25F, 6.5F, 1.0F, 6.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.25F, 10.1F, 0.0F, 0.0F, 0.7854F, 0.0F));
		right_leg.addOrReplaceChild("pr_b_r1", CubeListBuilder.create().texOffs(70, 41).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.1F, 5.35F, 3.1F, -0.2832F, 0.0F, -0.3985F));
		right_leg.addOrReplaceChild("pr_o1_r1", CubeListBuilder.create().texOffs(126, 43).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.2F, 4.5F, -1.75F, 0.0706F, 0.0F, 0.1419F));
		right_leg.addOrReplaceChild("pr_o0_r1", CubeListBuilder.create().texOffs(16, 45).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.9F, 5.65F, -1.65F, 0.0654F, 0.0F, -0.5517F));
		right_leg.addOrReplaceChild("vee_i_r1", CubeListBuilder.create().texOffs(66, 41).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.7F, 7.0F, -3.85F, 2.946F, 0.0F, 0.9828F));
		right_leg.addOrReplaceChild("vee_o_r1", CubeListBuilder.create().texOffs(16, 41).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.4F, 7.0F, -3.85F, 2.946F, 0.0F, -0.9828F));
		right_leg.addOrReplaceChild("ring_u_1_r1", CubeListBuilder.create().texOffs(58, 23).addBox(-3.75F, -0.5F, -3.75F, 7.5F, 1.0F, 7.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.35F, 6.4F, 0.0F, 0.0F, 0.7854F, 0.0F));
	}

	private static void right_stream_0(PartDefinition right_stream) {
		right_stream.addOrReplaceChild("st_b1_r1", CubeListBuilder.create().texOffs(59, 45).addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.0F, 2.8F, 3.8F, -0.6109F, -0.7854F, 0.0F));
		right_stream.addOrReplaceChild("st_b0_r1", CubeListBuilder.create().texOffs(51, 45).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.4F, -0.2F, -1.8F, -0.6109F, -0.7854F, 0.0F));
		right_stream.addOrReplaceChild("stream_2_r1", CubeListBuilder.create().texOffs(0, 23).addBox(-4.5F, -1.0F, -4.5F, 9.0F, 2.0F, 9.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 1.2F, 0.0F, -0.274F, 1.0306F, -0.4809F));
		right_stream.addOrReplaceChild("stream_1_r1", CubeListBuilder.create().texOffs(91, 12).addBox(-4.5F, -1.0F, -4.5F, 9.0F, 2.0F, 9.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 1.2F, 0.0F, -0.1609F, 0.518F, -0.3245F));
		right_stream.addOrReplaceChild("stream_0_r1", CubeListBuilder.create().texOffs(55, 12).addBox(-4.5F, -1.0F, -4.5F, 9.0F, 2.0F, 9.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 1.2F, 0.0F, -0.1396F, 0.0F, -0.2443F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("hang_90_l_r1", CubeListBuilder.create().texOffs(32, 44).mirror().addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(1.5F, 5.4F, -4.7F, 0.0F, 2.3562F, 0.0F));
		left_leg.addOrReplaceChild("hang_0_l_r1", CubeListBuilder.create().texOffs(32, 44).mirror().addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(1.5F, 5.4F, -4.7F, 0.0F, 0.7854F, 0.0F));
		left_leg.addOrReplaceChild("cloth_2_l_r1", CubeListBuilder.create().texOffs(20, 40).mirror().addBox(-1.75F, -2.5F, -0.25F, 3.5F, 5.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(1.9539F, 5.1F, 4.1198F, 0.2165F, 0.4887F, 0.0F));
		left_leg.addOrReplaceChild("cloth_1_l_r1", CubeListBuilder.create().texOffs(29, 39).mirror().addBox(-1.5F, -2.25F, -0.25F, 3.0F, 4.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.7905F, 4.85F, 0.7496F, 0.2165F, 1.3963F, 0.0F));
		left_leg.addOrReplaceChild("cloth_0_l_r1", CubeListBuilder.create().texOffs(29, 34).mirror().addBox(-1.5F, -2.25F, -0.25F, 3.0F, 4.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.1008F, 4.85F, -2.7182F, -2.925F, 0.9076F, -3.1416F));
		left_leg.addOrReplaceChild("pr_d_l_r1", CubeListBuilder.create().texOffs(74, 44).mirror().addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.35F, 9.25F, -1.1F, 0.1346F, 0.0F, 0.4939F));
		left_leg.addOrReplaceChild("ring_d_1_l_r1", CubeListBuilder.create().texOffs(76, 32).mirror().addBox(-3.25F, -0.5F, -3.25F, 6.5F, 1.0F, 6.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.25F, 10.1F, 0.0F, 0.0F, -0.7854F, 0.0F));
		left_leg.addOrReplaceChild("pr_b_l_r1", CubeListBuilder.create().texOffs(70, 41).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.1F, 5.35F, 3.1F, -0.2832F, 0.0F, 0.3985F));
		left_leg.addOrReplaceChild("pr_o1_l_r1", CubeListBuilder.create().texOffs(126, 43).mirror().addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.2F, 4.5F, -1.75F, 0.0706F, 0.0F, -0.1419F));
		left_leg.addOrReplaceChild("pr_o0_l_r1", CubeListBuilder.create().texOffs(16, 45).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.9F, 5.65F, -1.65F, 0.0654F, 0.0F, 0.5517F));
		left_leg.addOrReplaceChild("vee_i_l_r1", CubeListBuilder.create().texOffs(66, 41).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(-0.7F, 7.0F, -3.85F, 2.946F, 0.0F, -0.9828F));
		left_leg.addOrReplaceChild("vee_o_l_r1", CubeListBuilder.create().texOffs(16, 41).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.4F, 7.0F, -3.85F, 2.946F, 0.0F, 0.9828F));
		left_leg.addOrReplaceChild("ring_u_1_l_r1", CubeListBuilder.create().texOffs(58, 23).mirror().addBox(-3.75F, -0.5F, -3.75F, 7.5F, 1.0F, 7.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.35F, 6.4F, 0.0F, 0.0F, -0.7854F, 0.0F));
	}

	private static void left_stream_0(PartDefinition left_stream) {
		left_stream.addOrReplaceChild("st_b1_l_r1", CubeListBuilder.create().texOffs(59, 45).mirror().addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.0F, 2.8F, 3.8F, -0.6109F, 0.7854F, 0.0F));
		left_stream.addOrReplaceChild("st_b0_l_r1", CubeListBuilder.create().texOffs(51, 45).mirror().addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.4F, -0.2F, -1.8F, -0.6109F, 0.7854F, 0.0F));
		left_stream.addOrReplaceChild("stream_2_l_r1", CubeListBuilder.create().texOffs(0, 23).mirror().addBox(-4.5F, -1.0F, -4.5F, 9.0F, 2.0F, 9.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.0F, 1.2F, 0.0F, -0.274F, -1.0306F, 0.4809F));
		left_stream.addOrReplaceChild("stream_1_l_r1", CubeListBuilder.create().texOffs(91, 12).mirror().addBox(-4.5F, -1.0F, -4.5F, 9.0F, 2.0F, 9.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(0.0F, 1.2F, 0.0F, -0.1609F, -0.518F, 0.3245F));
		left_stream.addOrReplaceChild("stream_0_l_r1", CubeListBuilder.create().texOffs(55, 12).mirror().addBox(-4.5F, -1.0F, -4.5F, 9.0F, 2.0F, 9.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.0F, 1.2F, 0.0F, -0.1396F, 0.0F, 0.2443F));
	}
}
