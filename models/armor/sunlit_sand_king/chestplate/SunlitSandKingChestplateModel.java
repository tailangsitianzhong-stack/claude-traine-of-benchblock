import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 陽光の砂王の装束: chestplate。形は sunlit_sand_king_chestplate.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SunlitSandKingChestplateModel {
	private SunlitSandKingChestplateModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(76, 23).addBox(-5.275F, -0.6F, -3.45F, 1.5F, 3.0F, 7.0F, new CubeDeformation(0.04F)) .texOffs(123, 42).addBox(-3.1F, 10.5F, -4.15F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(0, 27).addBox(-5.3F, 8.05F, -3.5F, 1.0F, 1.5F, 7.0F, new CubeDeformation(0.0F)) .texOffs(76, 23).mirror().addBox(3.775F, -0.6F, -3.45F, 1.5F, 3.0F, 7.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(123, 42).mirror().addBox(2.6F, 10.5F, -4.15F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(0, 27).mirror().addBox(4.3F, 8.05F, -3.5F, 1.0F, 1.5F, 7.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(0, 0).addBox(-5.0F, 1.05F, -3.25F, 10.0F, 10.5F, 6.5F, new CubeDeformation(0.0F)) .texOffs(93, 23).addBox(-5.0F, 9.65F, -3.5F, 10.0F, 1.5F, 7.0F, new CubeDeformation(0.04F)) .texOffs(76, 13).addBox(-5.25F, 10.8F, -3.75F, 10.5F, 2.0F, 7.5F, new CubeDeformation(0.06F)) .texOffs(123, 39).addBox(-1.0F, 10.45F, -4.6F, 2.0F, 2.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(114, 40).addBox(-2.0F, 9.45F, -5.05F, 4.0F, 4.5F, 0.5F, new CubeDeformation(0.02F)) .texOffs(55, 41).addBox(-0.75F, 11.325F, -5.625F, 1.5F, 2.0F, 1.0F, new CubeDeformation(0.04F)) .texOffs(88, 45).addBox(-0.75F, 10.925F, -5.3F, 1.5F, 0.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(49, 44).addBox(-0.75F, 9.5F, -5.575F, 1.5F, 1.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(7, 42).addBox(-0.5F, 9.25F, -5.575F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(91, 40).addBox(-5.0F, -0.65F, 2.9F, 10.0F, 3.0F, 1.5F, new CubeDeformation(0.04F)) .texOffs(20, 41).addBox(-5.0F, -0.25F, -4.35F, 10.0F, 3.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(60, 40).addBox(-5.0F, -0.1F, -4.925F, 10.0F, 4.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(0, 36).addBox(-2.5F, 3.9F, -5.2F, 5.0F, 5.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition tabard = body.addOrReplaceChild("tabard", CubeListBuilder.create().texOffs(113, 0).addBox(-2.25F, -0.1F, -0.6F, 4.5F, 9.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(42, 41).addBox(-1.5F, 2.5F, -1.1F, 3.0F, 3.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 12.6F, -4.2F));
		PartDefinition stream = body.addOrReplaceChild("stream", CubeListBuilder.create(), PartPose.offset(3.6F, 2.0F, 4.7F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create().texOffs(59, 0).addBox(-3.0F, -2.05F, -2.0F, 4.0F, 8.5F, 4.0F, new CubeDeformation(0.35F)) .texOffs(93, 32).addBox(-3.75F, 4.65F, -2.5F, 5.0F, 2.5F, 5.0F, new CubeDeformation(0.02F)) .texOffs(16, 34).addBox(-3.65F, 3.4F, -2.75F, 5.0F, 1.5F, 5.5F, new CubeDeformation(0.04F)), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create().texOffs(59, 0).mirror().addBox(-1.0F, -2.05F, -2.0F, 4.0F, 8.5F, 4.0F, new CubeDeformation(0.36F)).mirror(false) .texOffs(93, 32).mirror().addBox(-1.25F, 4.65F, -2.5F, 5.0F, 2.5F, 5.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(16, 34).mirror().addBox(-1.35F, 3.4F, -2.75F, 5.0F, 1.5F, 5.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(37, 34).addBox(-5.0F, 2.95F, -2.85F, 1.0F, 3.5F, 1.5F, new CubeDeformation(0.0F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		body_0(body);
		tabard_0(tabard);
		stream_0(stream);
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
		p = root.getChild("body").getChild("stream");
		p.xRot += rad(4 - 4 * w(s, 2, .1F));
		p.yRot += -rad(6 * w(s, 1, 0));
		p.zRot += rad(4 * w(s, 2, 0));
		p = root.getChild("body").getChild("tabard");
		p.xRot += -rad(1.5F + 1.5F * w(s, 2, .3F)) + .9F * Math.min(0, Math.min(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("su_back_g_r1", CubeListBuilder.create().texOffs(0, 45).addBox(-0.75F, -0.75F, -0.25F, 1.5F, 1.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 5.6F, 5.1F, -3.1416F, 0.0F, 2.3562F));
		body.addOrReplaceChild("su_back_r1", CubeListBuilder.create().texOffs(60, 33).addBox(-3.0F, -3.0F, -0.25F, 6.0F, 6.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 5.6F, 4.75F, -3.1416F, 0.0F, 3.1416F));
		body.addOrReplaceChild("su_heart_g_r1", CubeListBuilder.create().texOffs(54, 44).addBox(-0.75F, -0.75F, -0.25F, 1.5F, 1.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 6.4F, -5.35F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("rivet_r1", CubeListBuilder.create().texOffs(47, 45).addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.65F, 7.1F, -4.0F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("keeper_2_r1", CubeListBuilder.create().texOffs(83, 45).addBox(-1.0F, -0.25F, -0.25F, 2.0F, 0.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(1.768F, 4.092F, -3.85F, -3.1416F, 0.0F, -2.1686F));
		body.addOrReplaceChild("keeper_1_r1", CubeListBuilder.create().texOffs(42, 45).addBox(-1.0F, -0.25F, -0.25F, 2.0F, 0.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(3.214F, 7.484F, -4.1F, -3.1416F, 0.0F, 2.1686F));
		body.addOrReplaceChild("keeper_0_r1", CubeListBuilder.create().texOffs(37, 45).addBox(-1.0F, -0.25F, -0.25F, 2.0F, 0.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(2.18F, 6.78F, -4.1F, -3.1416F, 0.0F, 2.1686F));
		body.addOrReplaceChild("buckle_r1", CubeListBuilder.create().texOffs(49, 41).addBox(-1.25F, -1.25F, -0.25F, 2.5F, 2.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.674F, 4.156F, -4.2F, -3.1416F, 0.0F, 2.1686F));
		body.addOrReplaceChild("strap_b1_r1", CubeListBuilder.create().texOffs(90, 0).addBox(-0.75F, -5.75F, -0.5F, 1.5F, 11.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.3F, 5.5F, 3.75F, 0.0F, 0.0F, -0.973F));
		body.addOrReplaceChild("strap_b2_r1", CubeListBuilder.create().texOffs(85, 0).addBox(-0.75F, -5.75F, -0.5F, 1.5F, 11.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.3F, 5.5F, 3.5F, 0.0F, 0.0F, 0.973F));
		body.addOrReplaceChild("strap_f1_r1", CubeListBuilder.create().texOffs(80, 0).addBox(-0.75F, -5.75F, -0.5F, 1.5F, 11.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.3F, 5.5F, -3.75F, -3.1416F, 0.0F, 2.1686F));
		body.addOrReplaceChild("strap_f2_r1", CubeListBuilder.create().texOffs(75, 0).addBox(-0.75F, -5.75F, -0.5F, 1.5F, 11.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-0.3F, 5.5F, -3.5F, -3.1416F, 0.0F, -2.1686F));
		body.addOrReplaceChild("sash_s_l_r1", CubeListBuilder.create().texOffs(123, 0).mirror().addBox(-0.75F, -4.75F, -0.25F, 1.5F, 9.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(5.6F, 15.1F, -0.2F, -1.5708F, 0.0F, -1.5708F));
		body.addOrReplaceChild("sash_l_r1", CubeListBuilder.create().texOffs(88, 33).mirror().addBox(-0.75F, -2.75F, -0.25F, 1.5F, 5.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.05F, 14.0F, -4.6F, -3.101F, 0.0F, 1.989F));
		body.addOrReplaceChild("sash_s_r1", CubeListBuilder.create().texOffs(123, 0).addBox(-0.75F, -4.75F, -0.25F, 1.5F, 9.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-5.6F, 15.1F, -0.2F, -1.5708F, 0.0F, 1.5708F));
		body.addOrReplaceChild("sash_r1", CubeListBuilder.create().texOffs(88, 33).addBox(-0.75F, -2.75F, -0.25F, 1.5F, 5.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.05F, 14.0F, -4.6F, -3.101F, 0.0F, -1.989F));
	}

	private static void tabard_0(PartDefinition tabard) {
		tabard.addOrReplaceChild("su_tab_g_r1", CubeListBuilder.create().texOffs(26, 45).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 4.0F, -1.1F, 0.0F, 0.0F, 0.7854F));
	}

	private static void stream_0(PartDefinition stream) {
		stream.addOrReplaceChild("stream_c_r1", CubeListBuilder.create().texOffs(120, 32).addBox(-1.0F, -3.25F, -0.25F, 2.0F, 6.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(5.3F, 7.6F, 2.95F, 0.2498F, 0.3009F, -0.3592F));
		stream.addOrReplaceChild("stream_b_r1", CubeListBuilder.create().texOffs(83, 33).addBox(-1.0F, -2.75F, -0.25F, 2.0F, 5.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(6.55F, 6.5F, 2.8F, 0.276F, 0.3584F, -0.673F));
		stream.addOrReplaceChild("stream_a_r1", CubeListBuilder.create().texOffs(113, 32).addBox(-1.5F, -3.75F, -0.25F, 3.0F, 7.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(2.2F, 2.5F, 1.05F, 0.3257F, 0.349F, -0.6067F));
	}

	private static void right_arm_0(PartDefinition right_arm) {
		right_arm.addOrReplaceChild("su_padsun_g_r1", CubeListBuilder.create().texOffs(23, 45).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-5.8172F, -0.8892F, 0.0F, 1.5708F, 0.7854F, 2.2689F));
		right_arm.addOrReplaceChild("su_padsun_r1", CubeListBuilder.create().texOffs(11, 41).addBox(-2.0F, -2.0F, -0.25F, 4.0F, 4.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-5.6257F, -0.7285F, 0.0F, -0.6981F, 1.5708F, 0.0F));
		right_arm.addOrReplaceChild("su_pad_4_t_r1", CubeListBuilder.create().texOffs(35, 45).addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.4926F, -4.4724F, 3.5327F, -1.6905F, -1.1428F, 1.2793F));
		right_arm.addOrReplaceChild("su_pad_4_r1", CubeListBuilder.create().texOffs(20, 45).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.257F, -3.949F, 3.2731F, -1.6905F, -1.1428F, 1.2793F));
		right_arm.addOrReplaceChild("su_pad_3_t_r1", CubeListBuilder.create().texOffs(33, 45).addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.6395F, -4.7989F, 1.9069F, -1.6987F, -1.3395F, 1.2793F));
		right_arm.addOrReplaceChild("su_pad_3_r1", CubeListBuilder.create().texOffs(7, 45).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-1.3158F, -4.0795F, 1.7228F, -1.6987F, -1.3395F, 1.2793F));
		right_arm.addOrReplaceChild("su_pad_2_t_r1", CubeListBuilder.create().texOffs(31, 45).addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.7463F, -5.0363F, 0.0F, -0.4229F, -1.5708F, 0.0F));
		right_arm.addOrReplaceChild("su_pad_2_r1", CubeListBuilder.create().texOffs(4, 45).addBox(-0.5F, -0.75F, -0.25F, 1.0F, 1.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.3585F, -4.1745F, 0.0F, -0.4229F, -1.5708F, 0.0F));
		right_arm.addOrReplaceChild("su_pad_1_t_r1", CubeListBuilder.create().texOffs(29, 45).addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.6395F, -4.7989F, -1.9069F, 1.4429F, -1.3395F, -1.8623F));
		right_arm.addOrReplaceChild("su_pad_1_r1", CubeListBuilder.create().texOffs(125, 44).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-1.3158F, -4.0795F, -1.7228F, 1.4429F, -1.3395F, -1.8623F));
		right_arm.addOrReplaceChild("su_pad_0_t_r1", CubeListBuilder.create().texOffs(58, 44).addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.4926F, -4.4724F, -3.5327F, 1.4511F, -1.1428F, -1.8623F));
		right_arm.addOrReplaceChild("su_pad_0_r1", CubeListBuilder.create().texOffs(125, 42).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.257F, -3.949F, -3.2731F, 1.4511F, -1.1428F, -1.8623F));
		right_arm.addOrReplaceChild("pad_r_r1", CubeListBuilder.create().texOffs(95, 0).addBox(-0.5F, -2.25F, -4.0F, 1.0F, 4.5F, 8.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-0.8F, -1.8F, 0.0F, 0.0F, 0.0F, -0.1745F));
		right_arm.addOrReplaceChild("pad_ae_r1", CubeListBuilder.create().texOffs(20, 25).addBox(-1.75F, -0.5F, -3.75F, 3.5F, 1.0F, 7.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.0885F, -0.3018F, 0.0F, 0.0F, 0.0F, -0.3142F));
		right_arm.addOrReplaceChild("pad_ce_r1", CubeListBuilder.create().texOffs(55, 24).addBox(-0.5F, -1.25F, -3.25F, 1.0F, 2.5F, 6.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-5.1172F, 3.9606F, 0.0F, 0.0F, 0.0F, -1.1868F));
		right_arm.addOrReplaceChild("pad_c_r1", CubeListBuilder.create().texOffs(42, 33).addBox(-1.5F, -1.0F, -3.0F, 3.0F, 2.0F, 6.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.5F, 2.7F, 0.0F, 0.0F, 0.0F, -1.1868F));
		right_arm.addOrReplaceChild("pad_be_r1", CubeListBuilder.create().texOffs(59, 13).addBox(-0.5F, -1.5F, -3.75F, 1.0F, 3.0F, 7.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-5.5051F, 1.4614F, 0.0F, 0.0F, 0.0F, -0.8727F));
		right_arm.addOrReplaceChild("pad_b_r1", CubeListBuilder.create().texOffs(0, 17).addBox(-1.5F, -1.25F, -3.5F, 3.0F, 2.5F, 7.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.4F, 0.3F, 0.0F, 0.0F, 0.0F, -0.8727F));
		right_arm.addOrReplaceChild("pad_a_r1", CubeListBuilder.create().texOffs(33, 15).addBox(-2.0F, -1.25F, -3.5F, 4.0F, 2.5F, 7.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.3F, -1.6F, 0.0F, 0.0F, 0.0F, -0.3142F));
	}

	private static void left_arm_0(PartDefinition left_arm) {
		left_arm.addOrReplaceChild("su_padsun_g_l_r1", CubeListBuilder.create().texOffs(23, 45).mirror().addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(5.8172F, -0.8892F, 0.0F, 1.5708F, -0.7854F, -2.2689F));
		left_arm.addOrReplaceChild("su_padsun_l_r1", CubeListBuilder.create().texOffs(11, 41).mirror().addBox(-2.0F, -2.0F, -0.25F, 4.0F, 4.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(5.6257F, -0.7285F, 0.0F, -0.6981F, -1.5708F, 0.0F));
		left_arm.addOrReplaceChild("su_pad_4_t_l_r1", CubeListBuilder.create().texOffs(35, 45).mirror().addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(1.4926F, -4.4724F, 3.5327F, -1.6905F, 1.1428F, -1.2793F));
		left_arm.addOrReplaceChild("su_pad_4_l_r1", CubeListBuilder.create().texOffs(20, 45).mirror().addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.257F, -3.949F, 3.2731F, -1.6905F, 1.1428F, -1.2793F));
		left_arm.addOrReplaceChild("su_pad_3_t_l_r1", CubeListBuilder.create().texOffs(33, 45).mirror().addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(1.6395F, -4.7989F, 1.9069F, -1.6987F, 1.3395F, -1.2793F));
		left_arm.addOrReplaceChild("su_pad_3_l_r1", CubeListBuilder.create().texOffs(7, 45).mirror().addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(1.3158F, -4.0795F, 1.7228F, -1.6987F, 1.3395F, -1.2793F));
		left_arm.addOrReplaceChild("su_pad_2_t_l_r1", CubeListBuilder.create().texOffs(31, 45).mirror().addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(1.7463F, -5.0363F, 0.0F, -0.4229F, 1.5708F, 0.0F));
		left_arm.addOrReplaceChild("su_pad_2_l_r1", CubeListBuilder.create().texOffs(4, 45).mirror().addBox(-0.5F, -0.75F, -0.25F, 1.0F, 1.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.3585F, -4.1745F, 0.0F, -0.4229F, 1.5708F, 0.0F));
		left_arm.addOrReplaceChild("su_pad_1_t_l_r1", CubeListBuilder.create().texOffs(29, 45).mirror().addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(1.6395F, -4.7989F, -1.9069F, 1.4429F, 1.3395F, 1.8623F));
		left_arm.addOrReplaceChild("su_pad_1_l_r1", CubeListBuilder.create().texOffs(125, 44).mirror().addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(1.3158F, -4.0795F, -1.7228F, 1.4429F, 1.3395F, 1.8623F));
		left_arm.addOrReplaceChild("su_pad_0_t_l_r1", CubeListBuilder.create().texOffs(58, 44).mirror().addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(1.4926F, -4.4724F, -3.5327F, 1.4511F, 1.1428F, 1.8623F));
		left_arm.addOrReplaceChild("su_pad_0_l_r1", CubeListBuilder.create().texOffs(125, 42).mirror().addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.257F, -3.949F, -3.2731F, 1.4511F, 1.1428F, 1.8623F));
		left_arm.addOrReplaceChild("pad_r_l_r1", CubeListBuilder.create().texOffs(95, 0).mirror().addBox(-0.5F, -2.25F, -4.0F, 1.0F, 4.5F, 8.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(0.8F, -1.8F, 0.0F, 0.0F, 0.0F, 0.1745F));
		left_arm.addOrReplaceChild("pad_ae_l_r1", CubeListBuilder.create().texOffs(20, 25).mirror().addBox(-1.75F, -0.5F, -3.75F, 3.5F, 1.0F, 7.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(2.0885F, -0.3018F, 0.0F, 0.0F, 0.0F, 0.3142F));
		left_arm.addOrReplaceChild("pad_ce_l_r1", CubeListBuilder.create().texOffs(55, 24).mirror().addBox(-0.5F, -1.25F, -3.25F, 1.0F, 2.5F, 6.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(5.1172F, 3.9606F, 0.0F, 0.0F, 0.0F, 1.1868F));
		left_arm.addOrReplaceChild("pad_c_l_r1", CubeListBuilder.create().texOffs(42, 33).mirror().addBox(-1.5F, -1.0F, -3.0F, 3.0F, 2.0F, 6.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.5F, 2.7F, 0.0F, 0.0F, 0.0F, 1.1868F));
		left_arm.addOrReplaceChild("pad_be_l_r1", CubeListBuilder.create().texOffs(59, 13).mirror().addBox(-0.5F, -1.5F, -3.75F, 1.0F, 3.0F, 7.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(5.5051F, 1.4614F, 0.0F, 0.0F, 0.0F, 0.8727F));
		left_arm.addOrReplaceChild("pad_b_l_r1", CubeListBuilder.create().texOffs(0, 17).mirror().addBox(-1.5F, -1.25F, -3.5F, 3.0F, 2.5F, 7.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.4F, 0.3F, 0.0F, 0.0F, 0.0F, 0.8727F));
		left_arm.addOrReplaceChild("pad_a_l_r1", CubeListBuilder.create().texOffs(33, 15).mirror().addBox(-2.0F, -1.25F, -3.5F, 4.0F, 2.5F, 7.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.3F, -1.6F, 0.0F, 0.0F, 0.0F, 0.3142F));
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("tasset_e_r1", CubeListBuilder.create().texOffs(125, 32).addBox(-0.2F, 0.1F, -4.75F, 1.0F, 6.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(33, 0).addBox(-3.45F, -0.1F, -4.5F, 4.0F, 6.0F, 9.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.1F, 0.5F, 0.0F, 0.0F, 0.0F, 0.1222F));
		right_leg.addOrReplaceChild("pouch_r1", CubeListBuilder.create().texOffs(83, 39).addBox(-0.75F, -1.5F, -1.25F, 1.5F, 3.0F, 2.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.7F, 2.0F, -2.3F, 0.0F, 0.0F, 0.1396F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("scab_t_r1", CubeListBuilder.create().texOffs(0, 42).addBox(-1.0F, -0.75F, -0.75F, 2.0F, 1.5F, 1.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(5.575F, 8.8F, -1.665F, 1.6949F, 1.5125F, 1.5708F));
		left_leg.addOrReplaceChild("scab_r1", CubeListBuilder.create().texOffs(73, 33).addBox(-0.75F, -2.75F, -0.5F, 1.5F, 5.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(5.1F, 5.7F, -1.9F, 1.7175F, 1.4969F, 1.5708F));
		left_leg.addOrReplaceChild("tasset_e_l_r1", CubeListBuilder.create().texOffs(125, 32).mirror().addBox(-0.8F, 0.1F, -4.75F, 1.0F, 6.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(33, 0).mirror().addBox(-0.55F, -0.1F, -4.5F, 4.0F, 6.0F, 9.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.1F, 0.5F, 0.0F, 0.0F, 0.0F, -0.1222F));
		left_leg.addOrReplaceChild("pouch_l_r1", CubeListBuilder.create().texOffs(83, 39).mirror().addBox(-0.75F, -1.5F, -1.25F, 1.5F, 3.0F, 2.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.7F, 2.0F, -2.3F, 0.0F, 0.0F, -0.1396F));
	}
}
