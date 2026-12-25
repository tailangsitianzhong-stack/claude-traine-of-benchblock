import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 陽光の霧の狩装束: chestplate。形は sunlit_mist_chestplate.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SunlitMistChestplateModel {
	private SunlitMistChestplateModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(9, 21).addBox(-5.35F, -0.7F, -3.45F, 1.5F, 3.0F, 7.0F, new CubeDeformation(0.02F)) .texOffs(126, 40).addBox(-3.1F, 10.5F, -4.15F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.04F)) .texOffs(9, 21).mirror().addBox(3.85F, -0.7F, -3.45F, 1.5F, 3.0F, 7.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(126, 40).mirror().addBox(2.6F, 10.5F, -4.15F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(30, 0).addBox(-5.0F, 1.05F, -3.25F, 10.0F, 10.5F, 6.5F, new CubeDeformation(0.04F)) .texOffs(0, 31).addBox(-5.3F, 8.05F, -3.5F, 1.0F, 1.5F, 7.0F, new CubeDeformation(0.06F)) .texOffs(0, 31).mirror().addBox(4.3F, 8.05F, -3.5F, 1.0F, 1.5F, 7.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(86, 24).addBox(-5.0F, 9.65F, -3.5F, 10.0F, 1.5F, 7.0F, new CubeDeformation(0.02F)) .texOffs(30, 17).addBox(-5.25F, 10.8F, -3.75F, 10.5F, 2.0F, 7.5F, new CubeDeformation(0.04F)) .texOffs(24, 43).addBox(-1.75F, 9.6F, -5.35F, 3.5F, 4.0F, 0.5F, new CubeDeformation(0.06F)) .texOffs(38, 43).addBox(-1.25F, 10.6F, -5.1F, 2.5F, 2.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(74, 41).addBox(-5.25F, -0.9F, 2.7F, 10.5F, 3.5F, 2.0F, new CubeDeformation(0.04F)) .texOffs(104, 42).addBox(-5.0F, -0.45F, -4.35F, 10.0F, 3.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(16, 36).addBox(-5.25F, 0.1F, -4.925F, 10.5F, 5.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(32, 43).addBox(-1.25F, 1.1F, -5.67F, 2.5F, 4.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(85, 47).addBox(-0.75F, 1.85F, -6.02F, 1.5F, 2.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(46, 43).addBox(-1.0F, 1.85F, -5.42F, 2.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(62, 34).addBox(-3.0F, 0.1F, -5.55F, 6.0F, 6.0F, 0.5F, new CubeDeformation(0.04F)) .texOffs(40, 36).addBox(-3.0F, 8.6F, -5.2F, 6.0F, 6.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition tabard = body.addOrReplaceChild("tabard", CubeListBuilder.create().texOffs(106, 13).addBox(-2.25F, -0.1F, -0.6F, 4.5F, 9.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offset(0.0F, 12.6F, -4.2F));
		PartDefinition cape = body.addOrReplaceChild("cape", CubeListBuilder.create(), PartPose.offset(0.0F, 2.0F, 4.6F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create().texOffs(89, 0).addBox(-3.0F, -2.05F, -2.0F, 4.0F, 8.5F, 4.0F, new CubeDeformation(0.35F)) .texOffs(83, 33).addBox(-3.75F, 4.65F, -2.5F, 5.0F, 2.5F, 5.0F, new CubeDeformation(0.02F)) .texOffs(53, 41).addBox(-3.65F, 3.4F, -2.75F, 5.0F, 1.5F, 5.5F, new CubeDeformation(0.04F)), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create().texOffs(89, 0).mirror().addBox(-1.0F, -2.05F, -2.0F, 4.0F, 8.5F, 4.0F, new CubeDeformation(0.36F)).mirror(false) .texOffs(83, 33).mirror().addBox(-1.25F, 4.65F, -2.5F, 5.0F, 2.5F, 5.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(53, 41).mirror().addBox(-1.35F, 3.4F, -2.75F, 5.0F, 1.5F, 5.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(0, 47).addBox(-5.6F, 1.7F, -3.6F, 2.0F, 2.0F, 2.0F, new CubeDeformation(0.0F)) .texOffs(105, 47).addBox(-5.1F, 0.8F, -3.1F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(99, 47).addBox(-5.35F, 0.4F, -3.35F, 1.5F, 0.5F, 1.5F, new CubeDeformation(0.04F)) .texOffs(109, 47).addBox(-5.1F, -0.1F, -3.1F, 1.0F, 0.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(0, 47).mirror().addBox(3.6F, 1.7F, -3.6F, 2.0F, 2.0F, 2.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(105, 47).mirror().addBox(4.1F, 0.8F, -3.1F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(99, 47).mirror().addBox(3.85F, 0.4F, -3.35F, 1.5F, 0.5F, 1.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(109, 47).mirror().addBox(4.1F, -0.1F, -3.1F, 1.0F, 0.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		body_0(body);
		cape_0(cape);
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
		p = root.getChild("body").getChild("cape");
		p.xRot += rad(3 - 3 * w(s, 2, .1F)) + .5F * Math.max(0, Math.max(root.getChild("right_leg").xRot, root.getChild("left_leg").xRot));
		p.zRot += rad(1.5F * w(s, 1, 0));
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("su_clasp_g_r1", CubeListBuilder.create().texOffs(116, 47).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(113, 47).addBox(-0.5F, -0.5F, 0.05F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 11.6F, -5.75F, 0.0F, 0.0F, 0.7854F));
		body.addOrReplaceChild("curl_c_l_r1", CubeListBuilder.create().texOffs(124, 47).mirror().addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(2.7F, 2.55F, -4.95F, -3.1416F, 0.0F, 1.1071F));
		body.addOrReplaceChild("curl_b_l_r1", CubeListBuilder.create().texOffs(122, 47).mirror().addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(2.85F, 1.85F, -4.95F, -3.1416F, 0.0F, -0.5667F));
		body.addOrReplaceChild("curl_a_l_r1", CubeListBuilder.create().texOffs(126, 43).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.75F, 1.85F, -4.95F, -3.1416F, 0.0F, -2.2035F));
		body.addOrReplaceChild("curl_c_r1", CubeListBuilder.create().texOffs(124, 47).addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.7F, 2.55F, -4.95F, -3.1416F, 0.0F, -1.1071F));
		body.addOrReplaceChild("curl_b_r1", CubeListBuilder.create().texOffs(122, 47).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.85F, 1.85F, -4.95F, -3.1416F, 0.0F, 0.5667F));
		body.addOrReplaceChild("curl_a_r1", CubeListBuilder.create().texOffs(126, 43).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.75F, 1.85F, -4.95F, -3.1416F, 0.0F, 2.2035F));
		body.addOrReplaceChild("keeper_1_r1", CubeListBuilder.create().texOffs(19, 48).addBox(-1.0F, -0.25F, -0.25F, 2.0F, 0.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(1.956F, 3.964F, -4.0F, -3.1416F, 0.0F, -2.1686F));
		body.addOrReplaceChild("keeper_0_r1", CubeListBuilder.create().texOffs(14, 48).addBox(-1.0F, -0.25F, -0.25F, 2.0F, 0.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(2.744F, 7.164F, -4.2F, -3.1416F, 0.0F, 2.1686F));
		body.addOrReplaceChild("buckle_1_r1", CubeListBuilder.create().texOffs(74, 47).addBox(-1.25F, -1.25F, -0.25F, 2.5F, 2.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.932F, 7.292F, -4.0F, -3.1416F, 0.0F, -2.1686F));
		body.addOrReplaceChild("buckle_0_r1", CubeListBuilder.create().texOffs(47, 47).addBox(-1.25F, -1.25F, -0.25F, 2.5F, 2.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.204F, 4.476F, -4.2F, -3.1416F, 0.0F, 2.1686F));
		body.addOrReplaceChild("strap_b1_r1", CubeListBuilder.create().texOffs(120, 0).addBox(-0.75F, -5.75F, -0.5F, 1.5F, 11.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.3F, 5.5F, 3.75F, 0.0F, 0.0F, -0.973F));
		body.addOrReplaceChild("strap_b2_r1", CubeListBuilder.create().texOffs(115, 0).addBox(-0.75F, -5.75F, -0.5F, 1.5F, 11.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.3F, 5.5F, 3.5F, 0.0F, 0.0F, 0.973F));
		body.addOrReplaceChild("strap_f1_r1", CubeListBuilder.create().texOffs(110, 0).addBox(-0.75F, -5.75F, -0.5F, 1.5F, 11.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.3F, 5.5F, -3.75F, -3.1416F, 0.0F, 2.1686F));
		body.addOrReplaceChild("strap_f2_r1", CubeListBuilder.create().texOffs(105, 0).addBox(-0.75F, -5.75F, -0.5F, 1.5F, 11.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-0.3F, 5.5F, -3.5F, -3.1416F, 0.0F, -2.1686F));
		body.addOrReplaceChild("hang_l_r1", CubeListBuilder.create().texOffs(38, 47).mirror().addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.8F, 13.5F, -4.5F, -3.0318F, 0.0F, 2.5128F));
		body.addOrReplaceChild("hang_r1", CubeListBuilder.create().texOffs(38, 47).addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.8F, 13.5F, -4.5F, -3.0318F, 0.0F, -2.5128F));
	}

	private static void cape_0(PartDefinition cape) {
		cape.addOrReplaceChild("su_cape_g_r1", CubeListBuilder.create().texOffs(80, 47).addBox(-1.0F, -1.0F, -0.25F, 2.0F, 2.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 10.1945F, 2.7096F, 3.055F, -0.0863F, 2.3599F));
		cape.addOrReplaceChild("su_cape_r1", CubeListBuilder.create().texOffs(66, 25).addBox(-4.0F, -4.0F, -0.25F, 8.0F, 8.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 10.2311F, 2.4119F, 3.0194F, 0.0F, 3.1416F));
		cape.addOrReplaceChild("cape_w_l_r1", CubeListBuilder.create().texOffs(0, 0).mirror().addBox(-2.0F, -10.75F, -0.25F, 4.0F, 21.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(6.6F, 10.6F, 1.8F, 3.0215F, 0.3487F, 2.9104F));
		cape.addOrReplaceChild("cape_w_r1", CubeListBuilder.create().texOffs(0, 0).addBox(-2.0F, -10.75F, -0.25F, 4.0F, 21.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.6F, 10.6F, 1.8F, 3.0215F, -0.3487F, -2.9104F));
		cape.addOrReplaceChild("cape_r1", CubeListBuilder.create().texOffs(9, 0).addBox(-5.0F, -0.1F, 0.0F, 10.0F, 20.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.4F, 0.1222F, 0.0F, 0.0F));
	}

	private static void right_arm_0(PartDefinition right_arm) {
		right_arm.addOrReplaceChild("su_pad_3_t_r1", CubeListBuilder.create().texOffs(97, 47).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.7605F, -3.282F, 4.6658F, -1.7115F, 1.222F, 3.0419F));
		right_arm.addOrReplaceChild("su_pad_3_r1", CubeListBuilder.create().texOffs(92, 47).addBox(-0.5F, -1.25F, -0.25F, 1.0F, 2.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.9842F, -3.1932F, 4.0263F, -1.7115F, 1.222F, 3.0419F));
		right_arm.addOrReplaceChild("su_pad_2_t_r1", CubeListBuilder.create().texOffs(95, 47).addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-5.6759F, -3.4838F, 1.3876F, -1.7197F, 1.4701F, 3.0419F));
		right_arm.addOrReplaceChild("su_pad_2_r1", CubeListBuilder.create().texOffs(44, 47).addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.3503F, -3.3675F, 1.155F, -1.7197F, 1.4701F, 3.0419F));
		right_arm.addOrReplaceChild("su_pad_1_t_r1", CubeListBuilder.create().texOffs(8, 47).addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.6759F, -3.4838F, -1.3876F, 1.4219F, 1.4701F, -0.0997F));
		right_arm.addOrReplaceChild("su_pad_1_r1", CubeListBuilder.create().texOffs(41, 47).addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.3503F, -3.3675F, -1.155F, 1.4219F, 1.4701F, -0.0997F));
		right_arm.addOrReplaceChild("su_pad_0_t_r1", CubeListBuilder.create().texOffs(126, 46).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.7605F, -3.282F, -4.6658F, 1.4301F, 1.222F, -0.0997F));
		right_arm.addOrReplaceChild("su_pad_0_r1", CubeListBuilder.create().texOffs(89, 47).addBox(-0.5F, -1.25F, -0.25F, 1.0F, 2.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.9842F, -3.1932F, -4.0263F, 1.4301F, 1.222F, -0.0997F));
		right_arm.addOrReplaceChild("su_padsun_g_r1", CubeListBuilder.create().texOffs(119, 47).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.6624F, -3.9934F, 0.0F, 1.5708F, -0.7854F, 2.9322F));
		right_arm.addOrReplaceChild("su_padsun_r1", CubeListBuilder.create().texOffs(15, 43).addBox(-2.0F, -2.0F, -0.25F, 4.0F, 4.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.6F, -3.7F, 0.0F, 1.5708F, 0.0F, 2.9322F));
		right_arm.addOrReplaceChild("fe_t2_r1", CubeListBuilder.create().texOffs(121, 28).addBox(-1.25F, -3.2499F, -0.25F, 2.5F, 6.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.3689F, -2.2547F, 2.3864F, -1.58F, 1.4199F, 2.9927F));
		right_arm.addOrReplaceChild("fe_t1_r1", CubeListBuilder.create().texOffs(121, 13).addBox(-1.25F, -3.5F, -0.25F, 2.5F, 7.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.6979F, -2.5779F, 0.0F, 1.6057F, 1.5708F, 0.0F));
		right_arm.addOrReplaceChild("fe_t0_r1", CubeListBuilder.create().texOffs(121, 21).addBox(-1.25F, -3.2499F, -0.25F, 2.5F, 6.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.3689F, -2.2547F, -2.3864F, 1.5616F, 1.4199F, -0.1489F));
		right_arm.addOrReplaceChild("fe_b2_r1", CubeListBuilder.create().texOffs(99, 41).addBox(-1.0F, -2.75F, -0.25F, 2.0F, 5.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.7064F, 0.8239F, 3.8F, 0.0F, 0.253F, -2.234F));
		right_arm.addOrReplaceChild("fe_f2_r1", CubeListBuilder.create().texOffs(10, 40).addBox(-1.0F, -2.75F, -0.25F, 2.0F, 5.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.7064F, 0.8239F, -3.8F, -3.1416F, 0.253F, 0.9076F));
		right_arm.addOrReplaceChild("fe_b1_r1", CubeListBuilder.create().texOffs(5, 40).addBox(-1.0F, -3.25F, -0.25F, 2.0F, 6.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.3722F, -0.6904F, 3.5F, 0.0F, 0.2617F, -1.85F));
		right_arm.addOrReplaceChild("fe_f1_r1", CubeListBuilder.create().texOffs(0, 40).addBox(-1.0F, -3.25F, -0.25F, 2.0F, 6.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.3722F, -0.6904F, -3.5F, -3.1416F, 0.2617F, 1.2915F));
		right_arm.addOrReplaceChild("fe_b0_r1", CubeListBuilder.create().texOffs(121, 35).addBox(-1.0F, -3.25F, -0.25F, 2.0F, 6.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.9924F, -2.5162F, 3.2F, 0.0F, 0.2378F, -1.501F));
		right_arm.addOrReplaceChild("fe_f0_r1", CubeListBuilder.create().texOffs(75, 34).addBox(-1.0F, -3.25F, -0.25F, 2.0F, 6.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.9924F, -2.5162F, -3.2F, -3.1416F, 0.2378F, 1.6406F));
		right_arm.addOrReplaceChild("down_r1", CubeListBuilder.create().texOffs(26, 27).addBox(-2.0F, -1.25F, -3.25F, 4.0F, 2.5F, 6.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.0F, -1.2F, 0.0F, 0.0F, 0.0F, -0.3491F));
		right_arm.addOrReplaceChild("pad_ce_r1", CubeListBuilder.create().texOffs(47, 27).addBox(-0.5F, -1.25F, -3.25F, 1.0F, 2.5F, 6.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-5.1172F, 3.9606F, 0.0F, 0.0F, 0.0F, -1.1868F));
		right_arm.addOrReplaceChild("pad_c_r1", CubeListBuilder.create().texOffs(103, 33).addBox(-1.5F, -1.0F, -3.0F, 3.0F, 2.0F, 6.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.5F, 2.7F, 0.0F, 0.0F, 0.0F, -1.1868F));
		right_arm.addOrReplaceChild("pad_be_r1", CubeListBuilder.create().texOffs(89, 13).addBox(-0.5F, -1.5F, -3.75F, 1.0F, 3.0F, 7.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.5051F, 1.4614F, 0.0F, 0.0F, 0.0F, -0.8727F));
		right_arm.addOrReplaceChild("pad_b_r1", CubeListBuilder.create().texOffs(66, 15).addBox(-1.5F, -1.25F, -3.5F, 3.0F, 2.5F, 7.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.4F, 0.3F, 0.0F, 0.0F, 0.0F, -0.8727F));
	}

	private static void left_arm_0(PartDefinition left_arm) {
		left_arm.addOrReplaceChild("su_pad_3_t_l_r1", CubeListBuilder.create().texOffs(97, 47).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.7605F, -3.282F, 4.6658F, -1.7115F, -1.222F, -3.0419F));
		left_arm.addOrReplaceChild("su_pad_3_l_r1", CubeListBuilder.create().texOffs(92, 47).mirror().addBox(-0.5F, -1.25F, -0.25F, 1.0F, 2.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.9842F, -3.1932F, 4.0263F, -1.7115F, -1.222F, -3.0419F));
		left_arm.addOrReplaceChild("su_pad_2_t_l_r1", CubeListBuilder.create().texOffs(95, 47).mirror().addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(5.6759F, -3.4838F, 1.3876F, -1.7197F, -1.4701F, -3.0419F));
		left_arm.addOrReplaceChild("su_pad_2_l_r1", CubeListBuilder.create().texOffs(44, 47).mirror().addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.3503F, -3.3675F, 1.155F, -1.7197F, -1.4701F, -3.0419F));
		left_arm.addOrReplaceChild("su_pad_1_t_l_r1", CubeListBuilder.create().texOffs(8, 47).mirror().addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.6759F, -3.4838F, -1.3876F, 1.4219F, -1.4701F, 0.0997F));
		left_arm.addOrReplaceChild("su_pad_1_l_r1", CubeListBuilder.create().texOffs(41, 47).mirror().addBox(-0.5F, -1.5F, -0.25F, 1.0F, 3.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.3503F, -3.3675F, -1.155F, 1.4219F, -1.4701F, 0.0997F));
		left_arm.addOrReplaceChild("su_pad_0_t_l_r1", CubeListBuilder.create().texOffs(126, 46).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.7605F, -3.282F, -4.6658F, 1.4301F, -1.222F, 0.0997F));
		left_arm.addOrReplaceChild("su_pad_0_l_r1", CubeListBuilder.create().texOffs(89, 47).mirror().addBox(-0.5F, -1.25F, -0.25F, 1.0F, 2.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(2.9842F, -3.1932F, -4.0263F, 1.4301F, -1.222F, 0.0997F));
		left_arm.addOrReplaceChild("su_padsun_g_l_r1", CubeListBuilder.create().texOffs(119, 47).mirror().addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.6624F, -3.9934F, 0.0F, 1.5708F, 0.7854F, -2.9322F));
		left_arm.addOrReplaceChild("su_padsun_l_r1", CubeListBuilder.create().texOffs(15, 43).mirror().addBox(-2.0F, -2.0F, -0.25F, 4.0F, 4.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(1.6F, -3.7F, 0.0F, 1.5708F, 0.0F, -2.9322F));
		left_arm.addOrReplaceChild("fe_t2_l_r1", CubeListBuilder.create().texOffs(121, 28).mirror().addBox(-1.25F, -3.2499F, -0.25F, 2.5F, 6.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.3689F, -2.2547F, 2.3864F, -1.58F, -1.4199F, -2.9927F));
		left_arm.addOrReplaceChild("fe_t1_l_r1", CubeListBuilder.create().texOffs(121, 13).mirror().addBox(-1.25F, -3.5F, -0.25F, 2.5F, 7.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.6979F, -2.5779F, 0.0F, 1.6057F, -1.5708F, 0.0F));
		left_arm.addOrReplaceChild("fe_t0_l_r1", CubeListBuilder.create().texOffs(121, 21).mirror().addBox(-1.25F, -3.2499F, -0.25F, 2.5F, 6.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.3689F, -2.2547F, -2.3864F, 1.5616F, -1.4199F, 0.1489F));
		left_arm.addOrReplaceChild("fe_b2_l_r1", CubeListBuilder.create().texOffs(99, 41).mirror().addBox(-1.0F, -2.75F, -0.25F, 2.0F, 5.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(2.7064F, 0.8239F, 3.8F, 0.0F, -0.253F, 2.234F));
		left_arm.addOrReplaceChild("fe_f2_l_r1", CubeListBuilder.create().texOffs(10, 40).mirror().addBox(-1.0F, -2.75F, -0.25F, 2.0F, 5.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(2.7064F, 0.8239F, -3.8F, -3.1416F, -0.253F, -0.9076F));
		left_arm.addOrReplaceChild("fe_b1_l_r1", CubeListBuilder.create().texOffs(5, 40).mirror().addBox(-1.0F, -3.25F, -0.25F, 2.0F, 6.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.3722F, -0.6904F, 3.5F, 0.0F, -0.2617F, 1.85F));
		left_arm.addOrReplaceChild("fe_f1_l_r1", CubeListBuilder.create().texOffs(0, 40).mirror().addBox(-1.0F, -3.25F, -0.25F, 2.0F, 6.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.3722F, -0.6904F, -3.5F, -3.1416F, -0.2617F, -1.2915F));
		left_arm.addOrReplaceChild("fe_b0_l_r1", CubeListBuilder.create().texOffs(121, 35).mirror().addBox(-1.0F, -3.25F, -0.25F, 2.0F, 6.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(2.9924F, -2.5162F, 3.2F, 0.0F, -0.2378F, 1.501F));
		left_arm.addOrReplaceChild("fe_f0_l_r1", CubeListBuilder.create().texOffs(75, 34).mirror().addBox(-1.0F, -3.25F, -0.25F, 2.0F, 6.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(2.9924F, -2.5162F, -3.2F, -3.1416F, -0.2378F, -1.6406F));
		left_arm.addOrReplaceChild("down_l_r1", CubeListBuilder.create().texOffs(26, 27).mirror().addBox(-2.0F, -1.25F, -3.25F, 4.0F, 2.5F, 6.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.0F, -1.2F, 0.0F, 0.0F, 0.0F, 0.3491F));
		left_arm.addOrReplaceChild("pad_ce_l_r1", CubeListBuilder.create().texOffs(47, 27).mirror().addBox(-0.5F, -1.25F, -3.25F, 1.0F, 2.5F, 6.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(5.1172F, 3.9606F, 0.0F, 0.0F, 0.0F, 1.1868F));
		left_arm.addOrReplaceChild("pad_c_l_r1", CubeListBuilder.create().texOffs(103, 33).mirror().addBox(-1.5F, -1.0F, -3.0F, 3.0F, 2.0F, 6.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.5F, 2.7F, 0.0F, 0.0F, 0.0F, 1.1868F));
		left_arm.addOrReplaceChild("pad_be_l_r1", CubeListBuilder.create().texOffs(89, 13).mirror().addBox(-0.5F, -1.5F, -3.75F, 1.0F, 3.0F, 7.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.5051F, 1.4614F, 0.0F, 0.0F, 0.0F, 0.8727F));
		left_arm.addOrReplaceChild("pad_b_l_r1", CubeListBuilder.create().texOffs(66, 15).mirror().addBox(-1.5F, -1.25F, -3.5F, 3.0F, 2.5F, 7.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.4F, 0.3F, 0.0F, 0.0F, 0.0F, 0.8727F));
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("tasset_e_r1", CubeListBuilder.create().texOffs(126, 35).addBox(0.2F, 0.15F, -4.75F, 0.5F, 4.5F, 0.5F, new CubeDeformation(0.04F)) .texOffs(63, 0).addBox(-3.45F, -0.1F, -4.5F, 4.0F, 6.0F, 9.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-0.1F, 0.5F, 0.0F, 0.0F, 0.0F, 0.1222F));
		right_leg.addOrReplaceChild("sling_r1", CubeListBuilder.create().texOffs(10, 46).addBox(-0.75F, -1.75F, -0.25F, 1.5F, 3.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.5F, 3.25F, -4.65F, 3.0851F, 0.0F, -2.0091F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("tasset_e_l_r1", CubeListBuilder.create().texOffs(126, 35).mirror().addBox(-0.7F, 0.15F, -4.75F, 0.5F, 4.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(63, 0).mirror().addBox(-0.55F, -0.1F, -4.5F, 4.0F, 6.0F, 9.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(0.1F, 0.5F, 0.0F, 0.0F, 0.0F, -0.1222F));
		left_leg.addOrReplaceChild("sling_l_r1", CubeListBuilder.create().texOffs(10, 46).mirror().addBox(-0.75F, -1.75F, -0.25F, 1.5F, 3.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(2.5F, 3.25F, -4.65F, 3.0851F, 0.0F, 2.0091F));
	}
}
