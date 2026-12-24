import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 大海の海王シリーズ: boots。形は sea_king_boots.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SeaKingBootsModel {
	private SeaKingBootsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(52, 16).addBox(-2.775F, 8.8F, -6.35F, 4.5F, 2.5F, 5.5F, new CubeDeformation(0.0F)) .texOffs(0, 16).addBox(-3.525F, 11.025F, -6.85F, 5.5F, 1.0F, 10.5F, new CubeDeformation(0.02F)) .texOffs(32, 16).addBox(-3.075F, 5.1F, -1.65F, 5.0F, 6.0F, 5.0F, new CubeDeformation(0.04F)) .texOffs(120, 0).addBox(-3.2F, 5.3F, -2.8F, 1.5F, 4.0F, 1.5F, new CubeDeformation(0.06F)) .texOffs(111, 16).addBox(-3.2F, 4.35F, -4.2F, 1.5F, 1.5F, 3.0F, new CubeDeformation(0.0F)) .texOffs(64, 24).addBox(-3.2F, 5.35F, -4.7F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(120, 6).addBox(0.35F, 5.3F, -2.8F, 1.5F, 4.0F, 1.5F, new CubeDeformation(0.04F)) .texOffs(72, 21).addBox(0.35F, 4.35F, -4.2F, 1.5F, 1.5F, 3.0F, new CubeDeformation(0.06F)) .texOffs(81, 25).addBox(0.35F, 5.35F, -4.7F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition right_orb = right_leg.addOrReplaceChild("right_orb", CubeListBuilder.create().texOffs(115, 25).addBox(-0.75F, -0.5F, -0.5F, 1.5F, 1.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(106, 25).addBox(-0.5F, -0.75F, -0.5F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.0F)) .texOffs(110, 25).addBox(-0.5F, -0.5F, -0.75F, 1.0F, 1.0F, 1.5F, new CubeDeformation(0.02F)), PartPose.offset(-1.1F, 3.1F, -5.4F));
		PartDefinition right_halo = right_leg.addOrReplaceChild("right_halo", CubeListBuilder.create().texOffs(83, 16).addBox(-1.75F, -0.5F, -1.75F, 3.5F, 1.0F, 3.5F, new CubeDeformation(0.06F)), PartPose.offset(-1.1F, 4.4F, -5.4F));
		PartDefinition right_swirl = right_leg.addOrReplaceChild("right_swirl", CubeListBuilder.create().texOffs(0, 0).addBox(-7.5F, -0.03F, -7.5F, 15.0F, 0.06F, 15.0F, new CubeDeformation(0.04F)), PartPose.offset(-0.6F, 11.94F, -2.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(52, 16).mirror().addBox(-1.725F, 8.8F, -6.35F, 4.5F, 2.5F, 5.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(0, 16).mirror().addBox(-1.975F, 11.025F, -6.85F, 5.5F, 1.0F, 10.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(32, 16).mirror().addBox(-1.925F, 5.1F, -1.65F, 5.0F, 6.0F, 5.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(120, 0).mirror().addBox(1.7F, 5.3F, -2.8F, 1.5F, 4.0F, 1.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(111, 16).mirror().addBox(1.7F, 4.35F, -4.2F, 1.5F, 1.5F, 3.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(64, 24).mirror().addBox(1.7F, 5.35F, -4.7F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(120, 6).mirror().addBox(-1.85F, 5.3F, -2.8F, 1.5F, 4.0F, 1.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(72, 21).mirror().addBox(-1.85F, 4.35F, -4.2F, 1.5F, 1.5F, 3.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(81, 25).mirror().addBox(-1.85F, 5.35F, -4.7F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition left_orb = left_leg.addOrReplaceChild("left_orb", CubeListBuilder.create().texOffs(115, 25).mirror().addBox(-0.75F, -0.5F, -0.5F, 1.5F, 1.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(106, 25).mirror().addBox(-0.5F, -0.75F, -0.5F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(110, 25).mirror().addBox(-0.5F, -0.5F, -0.75F, 1.0F, 1.0F, 1.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offset(1.1F, 3.1F, -5.4F));
		PartDefinition left_halo = left_leg.addOrReplaceChild("left_halo", CubeListBuilder.create().texOffs(83, 16).mirror().addBox(-1.75F, -0.5F, -1.75F, 3.5F, 1.0F, 3.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offset(1.1F, 4.4F, -5.4F));
		PartDefinition left_swirl = left_leg.addOrReplaceChild("left_swirl", CubeListBuilder.create().texOffs(60, 0).addBox(-7.5F, -0.03F, -7.5F, 15.0F, 0.06F, 15.0F, new CubeDeformation(0.06F)), PartPose.offset(0.6F, 11.86F, -2.0F));
		right_leg_0(right_leg);
		right_orb_0(right_orb);
		right_halo_0(right_halo);
		left_leg_0(left_leg);
		left_orb_0(left_orb);
		left_halo_0(left_halo);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("right_leg").getChild("right_orb");
		p.y += -.35F * w(s, 2, 0);
		p = root.getChild("right_leg").getChild("right_halo");
		p.yRot += -rad(60 * s);
		p.y += -.3F * w(s, 2, .2F);
		p = root.getChild("right_leg").getChild("right_swirl");
		p.yRot += rad(120 * s);
		p = root.getChild("left_leg").getChild("left_orb");
		p.y += -.35F * w(s, 2, .5F);
		p = root.getChild("left_leg").getChild("left_halo");
		p.yRot += rad(60 * s);
		p.y += -.3F * w(s, 2, .7F);
		p = root.getChild("left_leg").getChild("left_swirl");
		p.yRot += -rad(120 * s);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("twig_3_r1", CubeListBuilder.create().texOffs(102, 25).addBox(-0.5F, -0.75F, -0.5F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.2F, 11.0F, -3.05F, -0.2032F, 0.0F, -0.2783F));
		right_leg.addOrReplaceChild("twig_2_r1", CubeListBuilder.create().texOffs(98, 25).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(1.0F, 10.9F, -7.15F, 0.3007F, 0.0F, 0.1244F));
		right_leg.addOrReplaceChild("twig_1_r1", CubeListBuilder.create().texOffs(94, 25).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.65F, 10.8F, -7.15F, 0.2674F, 0.0F, -0.1651F));
		right_leg.addOrReplaceChild("twig_0_r1", CubeListBuilder.create().texOffs(60, 24).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.05F, 10.6F, -5.7F, 0.0884F, 0.0F, -0.2235F));
		right_leg.addOrReplaceChild("curl_1_r1", CubeListBuilder.create().texOffs(100, 21).addBox(-1.25F, -0.5F, -1.25F, 2.5F, 1.0F, 2.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.5F, 9.0F, -0.4F, 0.0F, 0.7854F, 1.5708F));
		right_leg.addOrReplaceChild("curl_0_r1", CubeListBuilder.create().texOffs(90, 21).addBox(-1.25F, -0.5F, -1.25F, 2.5F, 1.0F, 2.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.5F, 9.0F, -0.4F, 0.0F, 0.0F, 1.5708F));
		right_leg.addOrReplaceChild("coral_t2_r1", CubeListBuilder.create().texOffs(56, 24).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.0F, 7.3F, 2.1F, -1.9082F, -0.2663F, 1.5708F));
		right_leg.addOrReplaceChild("coral_t1_r1", CubeListBuilder.create().texOffs(90, 25).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.8F, 2.7F, 2.0F, 0.6673F, 0.0F, -0.4049F));
		right_leg.addOrReplaceChild("coral_t0_r1", CubeListBuilder.create().texOffs(52, 24).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.25F, 5.0F, 2.8F, -1.0288F, 0.0F, -0.8442F));
		right_leg.addOrReplaceChild("coral_4_r1", CubeListBuilder.create().texOffs(86, 25).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.4F, 2.6F, 2.8F, -0.2432F, 0.0F, 0.1244F));
		right_leg.addOrReplaceChild("coral_3_r1", CubeListBuilder.create().texOffs(124, 21).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.15F, 4.4F, 2.2F, -0.361F, 0.0F, -0.3367F));
		right_leg.addOrReplaceChild("coral_2_r1", CubeListBuilder.create().texOffs(120, 21).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.7F, 6.5F, 1.4F, -0.3475F, 0.0F, -0.0907F));
		right_leg.addOrReplaceChild("coral_1_r1", CubeListBuilder.create().texOffs(120, 12).addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.6F, 8.6F, 1.6F, 0.5404F, 0.0F, 0.0F));
		right_leg.addOrReplaceChild("coral_0_r1", CubeListBuilder.create().texOffs(110, 21).addBox(-0.75F, -1.25F, -0.75F, 1.5F, 2.5F, 1.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.45F, 10.45F, 2.4F, 0.2277F, 0.0F, -0.1747F));
		right_leg.addOrReplaceChild("toe_3_r1", CubeListBuilder.create().texOffs(116, 21).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-0.5F, 6.15F, -7.5F, -2.4038F, 0.0F, 3.1416F));
		right_leg.addOrReplaceChild("toe_2_r1", CubeListBuilder.create().texOffs(120, 17).addBox(-1.0F, -1.25F, -0.5F, 2.0F, 2.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.5F, 7.45F, -8.1F, -3.009F, 0.0F, 3.1416F));
		right_leg.addOrReplaceChild("toe_1_r1", CubeListBuilder.create().texOffs(81, 21).addBox(-1.5F, -1.25F, -0.75F, 3.0F, 2.5F, 1.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-0.5F, 9.0F, -7.8F, 2.6779F, 0.0F, 3.1416F));
		right_leg.addOrReplaceChild("toe_0_r1", CubeListBuilder.create().texOffs(72, 16).addBox(-1.75F, -1.25F, -1.0F, 3.5F, 2.5F, 2.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.5F, 10.3F, -6.6F, 2.1294F, 0.0F, 3.1416F));
	}

	private static void right_orb_0(PartDefinition right_orb) {
		right_orb.addOrReplaceChild("hb0_r1", CubeListBuilder.create().texOffs(69, 24).addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-1.6F, 0.3F, -1.0F, -0.6109F, -0.7854F, 0.0F));
	}

	private static void right_halo_0(PartDefinition right_halo) {
		right_halo.addOrReplaceChild("halo_1_r1", CubeListBuilder.create().texOffs(97, 16).addBox(-1.75F, -0.5F, -1.75F, 3.5F, 1.0F, 3.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, 0.7854F, 0.0F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("twig_3_l_r1", CubeListBuilder.create().texOffs(102, 25).mirror().addBox(-0.5F, -0.75F, -0.5F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.2F, 11.0F, -3.05F, -0.2032F, 0.0F, 0.2783F));
		left_leg.addOrReplaceChild("twig_2_l_r1", CubeListBuilder.create().texOffs(98, 25).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(-1.0F, 10.9F, -7.15F, 0.3007F, 0.0F, -0.1244F));
		left_leg.addOrReplaceChild("twig_1_l_r1", CubeListBuilder.create().texOffs(94, 25).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.65F, 10.8F, -7.15F, 0.2674F, 0.0F, 0.1651F));
		left_leg.addOrReplaceChild("twig_0_l_r1", CubeListBuilder.create().texOffs(60, 24).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.05F, 10.6F, -5.7F, 0.0884F, 0.0F, 0.2235F));
		left_leg.addOrReplaceChild("curl_1_l_r1", CubeListBuilder.create().texOffs(100, 21).mirror().addBox(-1.25F, -0.5F, -1.25F, 2.5F, 1.0F, 2.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.5F, 9.0F, -0.4F, 0.0F, -0.7854F, -1.5708F));
		left_leg.addOrReplaceChild("curl_0_l_r1", CubeListBuilder.create().texOffs(90, 21).mirror().addBox(-1.25F, -0.5F, -1.25F, 2.5F, 1.0F, 2.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.5F, 9.0F, -0.4F, 0.0F, 0.0F, -1.5708F));
		left_leg.addOrReplaceChild("coral_t2_l_r1", CubeListBuilder.create().texOffs(56, 24).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.0F, 7.3F, 2.1F, -1.9082F, 0.2663F, -1.5708F));
		left_leg.addOrReplaceChild("coral_t1_l_r1", CubeListBuilder.create().texOffs(90, 25).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.8F, 2.7F, 2.0F, 0.6673F, 0.0F, 0.4049F));
		left_leg.addOrReplaceChild("coral_t0_l_r1", CubeListBuilder.create().texOffs(52, 24).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.25F, 5.0F, 2.8F, -1.0288F, 0.0F, 0.8442F));
		left_leg.addOrReplaceChild("coral_4_l_r1", CubeListBuilder.create().texOffs(86, 25).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.4F, 2.6F, 2.8F, -0.2432F, 0.0F, -0.1244F));
		left_leg.addOrReplaceChild("coral_3_l_r1", CubeListBuilder.create().texOffs(124, 21).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.15F, 4.4F, 2.2F, -0.361F, 0.0F, 0.3367F));
		left_leg.addOrReplaceChild("coral_2_l_r1", CubeListBuilder.create().texOffs(120, 21).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.7F, 6.5F, 1.4F, -0.3475F, 0.0F, 0.0907F));
		left_leg.addOrReplaceChild("coral_1_l_r1", CubeListBuilder.create().texOffs(120, 12).mirror().addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.6F, 8.6F, 1.6F, 0.5404F, 0.0F, 0.0F));
		left_leg.addOrReplaceChild("coral_0_l_r1", CubeListBuilder.create().texOffs(110, 21).mirror().addBox(-0.75F, -1.25F, -0.75F, 1.5F, 2.5F, 1.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.45F, 10.45F, 2.4F, 0.2277F, 0.0F, 0.1747F));
		left_leg.addOrReplaceChild("toe_3_l_r1", CubeListBuilder.create().texOffs(116, 21).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(0.5F, 6.15F, -7.5F, -2.4038F, 0.0F, -3.1416F));
		left_leg.addOrReplaceChild("toe_2_l_r1", CubeListBuilder.create().texOffs(120, 17).mirror().addBox(-1.0F, -1.25F, -0.5F, 2.0F, 2.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.5F, 7.45F, -8.1F, -3.009F, 0.0F, -3.1416F));
		left_leg.addOrReplaceChild("toe_1_l_r1", CubeListBuilder.create().texOffs(81, 21).mirror().addBox(-1.5F, -1.25F, -0.75F, 3.0F, 2.5F, 1.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(0.5F, 9.0F, -7.8F, 2.6779F, 0.0F, -3.1416F));
		left_leg.addOrReplaceChild("toe_0_l_r1", CubeListBuilder.create().texOffs(72, 16).mirror().addBox(-1.75F, -1.25F, -1.0F, 3.5F, 2.5F, 2.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.5F, 10.3F, -6.6F, 2.1294F, 0.0F, -3.1416F));
	}

	private static void left_orb_0(PartDefinition left_orb) {
		left_orb.addOrReplaceChild("hb0_l_r1", CubeListBuilder.create().texOffs(69, 24).mirror().addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(1.6F, 0.3F, -1.0F, -0.6109F, 0.7854F, 0.0F));
	}

	private static void left_halo_0(PartDefinition left_halo) {
		left_halo.addOrReplaceChild("halo_1_l_r1", CubeListBuilder.create().texOffs(97, 16).mirror().addBox(-1.75F, -0.5F, -1.75F, 3.5F, 1.0F, 3.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, -0.7854F, 0.0F));
	}
}
