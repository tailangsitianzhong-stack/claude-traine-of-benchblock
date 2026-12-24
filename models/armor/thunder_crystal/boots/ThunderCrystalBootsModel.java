import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 紫電の雷晶シリーズ: boots。形は thunder_crystal_boots.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class ThunderCrystalBootsModel {
	private ThunderCrystalBootsModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(72, 0).addBox(-3.025F, 6.45F, -3.25F, 5.0F, 4.5F, 6.5F, new CubeDeformation(0.0F)) .texOffs(95, 0).addBox(-3.625F, 4.75F, -3.7F, 5.5F, 2.0F, 7.5F, new CubeDeformation(0.02F)) .texOffs(95, 10).addBox(-3.175F, 10.6F, -7.7F, 5.0F, 1.5F, 6.0F, new CubeDeformation(0.04F)) .texOffs(72, 11).addBox(-3.125F, 10.9F, -1.95F, 5.0F, 1.0F, 5.5F, new CubeDeformation(0.06F)) .texOffs(72, 18).addBox(-2.65F, 9.05F, -7.1F, 4.0F, 2.0F, 3.5F, new CubeDeformation(0.0F)) .texOffs(101, 18).addBox(-2.4F, 8.4F, -6.55F, 3.5F, 1.0F, 3.0F, new CubeDeformation(0.02F)) .texOffs(87, 22).addBox(-3.225F, 7.1F, -4.1F, 5.0F, 1.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(114, 21).addBox(-3.6F, 7.25F, 0.55F, 1.0F, 1.0F, 3.0F, new CubeDeformation(0.06F)) .texOffs(86, 25).addBox(-3.225F, 7.25F, 2.75F, 5.0F, 1.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition right_zigs = right_leg.addOrReplaceChild("right_zigs", CubeListBuilder.create(), PartPose.offset(-0.5F, 6.0F, 0.0F));
		PartDefinition right_ring = right_leg.addOrReplaceChild("right_ring", CubeListBuilder.create().texOffs(0, 0).addBox(-9.0F, -0.03F, -9.0F, 18.0F, 0.06F, 18.0F, new CubeDeformation(0.0F)), PartPose.offset(-0.6F, 11.94F, -2.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(72, 0).mirror().addBox(-1.975F, 6.45F, -3.25F, 5.0F, 4.5F, 6.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(95, 0).mirror().addBox(-1.875F, 4.75F, -3.7F, 5.5F, 2.0F, 7.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(95, 10).mirror().addBox(-1.825F, 10.6F, -7.7F, 5.0F, 1.5F, 6.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(72, 11).mirror().addBox(-1.875F, 10.9F, -1.95F, 5.0F, 1.0F, 5.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(72, 18).mirror().addBox(-1.35F, 9.05F, -7.1F, 4.0F, 2.0F, 3.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(101, 18).mirror().addBox(-1.1F, 8.4F, -6.55F, 3.5F, 1.0F, 3.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(87, 22).mirror().addBox(-1.775F, 7.1F, -4.1F, 5.0F, 1.0F, 1.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(114, 21).mirror().addBox(2.6F, 7.25F, 0.55F, 1.0F, 1.0F, 3.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(86, 25).mirror().addBox(-1.775F, 7.25F, 2.75F, 5.0F, 1.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offset(1.9F, 12.0F, 0.0F));
		PartDefinition left_zigs = left_leg.addOrReplaceChild("left_zigs", CubeListBuilder.create(), PartPose.offset(0.5F, 6.0F, 0.0F));
		PartDefinition left_ring = left_leg.addOrReplaceChild("left_ring", CubeListBuilder.create().texOffs(0, 19).addBox(-9.0F, -0.03F, -9.0F, 18.0F, 0.06F, 18.0F, new CubeDeformation(0.02F)), PartPose.offset(0.6F, 11.86F, -2.0F));
		right_leg_0(right_leg);
		right_zigs_0(right_zigs);
		left_leg_0(left_leg);
		left_zigs_0(left_zigs);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("right_leg").getChild("right_zigs");
		p.y += -.35F * w(s, 2, 0);
		p = root.getChild("left_leg").getChild("left_zigs");
		p.y += -.35F * w(s, 2, .5F);
		p = root.getChild("right_leg").getChild("right_ring");
		p.yRot += rad(60 * s);
		p = root.getChild("left_leg").getChild("left_ring");
		p.yRot += -rad(60 * s);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void right_leg_0(PartDefinition right_leg) {
		right_leg.addOrReplaceChild("brace_r1", CubeListBuilder.create().texOffs(121, 5).addBox(-1.0F, -1.5F, -0.5F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.2F, 10.35F, 2.0F, -1.5708F, -1.1233F, 1.5708F));
		right_leg.addOrReplaceChild("band_e_r1", CubeListBuilder.create().texOffs(117, 17).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.1F, 8.55F, 0.0F, -1.5708F, -0.7532F, 1.5708F));
		right_leg.addOrReplaceChild("band_d_r1", CubeListBuilder.create().texOffs(124, 13).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.1F, 8.45F, -1.8F, -1.5708F, 0.7045F, 1.5708F));
		right_leg.addOrReplaceChild("arch_r1", CubeListBuilder.create().texOffs(121, 0).addBox(-0.75F, -1.75F, -0.5F, 1.5F, 3.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.85F, 9.8F, -4.0F, -1.5708F, -1.1659F, 1.5708F));
		right_leg.addOrReplaceChild("instep_r1", CubeListBuilder.create().texOffs(87, 18).addBox(-2.35F, -0.75F, -1.35F, 4.5F, 1.5F, 2.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.5F, 8.7F, -3.6F, 0.384F, 0.0F, 0.0F));
	}

	private static void right_zigs_0(PartDefinition right_zigs) {
		right_zigs.addOrReplaceChild("zig_s_d1_r1", CubeListBuilder.create().texOffs(126, 19).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.3744F, 4.3017F, 4.0328F, 1.8654F, 1.0489F, -1.5708F));
		right_zigs.addOrReplaceChild("zig_s_d0_r1", CubeListBuilder.create().texOffs(77, 24).addBox(-0.75F, -1.0F, -0.5F, 1.5F, 2.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.777F, 3.1514F, 4.6399F, 1.8753F, 1.1151F, -1.5708F));
		right_zigs.addOrReplaceChild("zig_s_u1_r1", CubeListBuilder.create().texOffs(126, 17).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.4256F, 1.2983F, 4.7672F, -1.8654F, -1.0489F, 1.5708F));
		right_zigs.addOrReplaceChild("zig_s_u0_r1", CubeListBuilder.create().texOffs(72, 24).addBox(-0.75F, -1.0F, -0.5F, 1.5F, 2.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.023F, 2.4486F, 4.1601F, -1.8753F, -1.1151F, 1.5708F));
		right_zigs.addOrReplaceChild("zig_o_d1_r1", CubeListBuilder.create().texOffs(122, 21).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.1638F, 1.189F, 3.0573F, 1.8721F, 1.0928F, -1.5708F));
		right_zigs.addOrReplaceChild("zig_o_d0_r1", CubeListBuilder.create().texOffs(117, 13).addBox(-1.0F, -1.25F, -0.75F, 2.0F, 2.5F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.8043F, -0.6409F, 3.9291F, 1.8805F, 1.1535F, -1.5708F));
		right_zigs.addOrReplaceChild("zig_o_u1_r1", CubeListBuilder.create().texOffs(122, 17).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.8362F, -3.5891F, 4.1427F, -1.8721F, -1.0928F, 1.5708F));
		right_zigs.addOrReplaceChild("zig_o_u0_r1", CubeListBuilder.create().texOffs(121, 9).addBox(-1.0F, -1.25F, -0.75F, 2.0F, 2.5F, 1.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.1957F, -1.7591F, 3.2709F, -1.8805F, -1.1535F, 1.5708F));
		right_zigs.addOrReplaceChild("zig_f_d1_r1", CubeListBuilder.create().texOffs(82, 24).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.0411F, 2.1852F, -4.6007F, -3.0975F, 0.0F, -0.4883F));
		right_zigs.addOrReplaceChild("zig_f_d0_r1", CubeListBuilder.create().texOffs(105, 22).addBox(-0.75F, -1.0F, -0.5F, 1.5F, 2.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.7835F, 0.6646F, -4.6768F, -3.0961F, 0.0F, -0.4263F));
		right_zigs.addOrReplaceChild("zig_f_u1_r1", CubeListBuilder.create().texOffs(110, 22).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.9589F, -1.7852F, -4.7993F, 3.0975F, 0.0F, 2.6533F));
		right_zigs.addOrReplaceChild("zig_f_u0_r1", CubeListBuilder.create().texOffs(100, 22).addBox(-0.75F, -1.0F, -0.5F, 1.5F, 2.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.2165F, -0.2646F, -4.7232F, 3.0961F, 0.0F, 2.7153F));
	}

	private static void left_leg_0(PartDefinition left_leg) {
		left_leg.addOrReplaceChild("brace_l_r1", CubeListBuilder.create().texOffs(121, 5).mirror().addBox(-1.0F, -1.5F, -0.5F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.2F, 10.35F, 2.0F, -1.5708F, 1.1233F, -1.5708F));
		left_leg.addOrReplaceChild("band_e_l_r1", CubeListBuilder.create().texOffs(117, 17).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.1F, 8.55F, 0.0F, -1.5708F, 0.7532F, -1.5708F));
		left_leg.addOrReplaceChild("band_d_l_r1", CubeListBuilder.create().texOffs(124, 13).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.1F, 8.45F, -1.8F, -1.5708F, -0.7045F, -1.5708F));
		left_leg.addOrReplaceChild("arch_l_r1", CubeListBuilder.create().texOffs(121, 0).mirror().addBox(-0.75F, -1.75F, -0.5F, 1.5F, 3.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.85F, 9.8F, -4.0F, -1.5708F, 1.1659F, -1.5708F));
		left_leg.addOrReplaceChild("instep_l_r1", CubeListBuilder.create().texOffs(87, 18).mirror().addBox(-2.15F, -0.75F, -1.35F, 4.5F, 1.5F, 2.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.5F, 8.7F, -3.6F, 0.384F, 0.0F, 0.0F));
	}

	private static void left_zigs_0(PartDefinition left_zigs) {
		left_zigs.addOrReplaceChild("zig_s_d1_l_r1", CubeListBuilder.create().texOffs(126, 19).mirror().addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.3744F, 4.3017F, 4.0328F, 1.8654F, -1.0489F, 1.5708F));
		left_zigs.addOrReplaceChild("zig_s_d0_l_r1", CubeListBuilder.create().texOffs(77, 24).mirror().addBox(-0.75F, -1.0F, -0.5F, 1.5F, 2.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.777F, 3.1514F, 4.6399F, 1.8753F, -1.1151F, 1.5708F));
		left_zigs.addOrReplaceChild("zig_s_u1_l_r1", CubeListBuilder.create().texOffs(126, 17).mirror().addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.4256F, 1.2983F, 4.7672F, -1.8654F, 1.0489F, -1.5708F));
		left_zigs.addOrReplaceChild("zig_s_u0_l_r1", CubeListBuilder.create().texOffs(72, 24).mirror().addBox(-0.75F, -1.0F, -0.5F, 1.5F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.023F, 2.4486F, 4.1601F, -1.8753F, 1.1151F, -1.5708F));
		left_zigs.addOrReplaceChild("zig_o_d1_l_r1", CubeListBuilder.create().texOffs(122, 21).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.1638F, 1.189F, 3.0573F, 1.8721F, -1.0928F, 1.5708F));
		left_zigs.addOrReplaceChild("zig_o_d0_l_r1", CubeListBuilder.create().texOffs(117, 13).mirror().addBox(-1.0F, -1.25F, -0.75F, 2.0F, 2.5F, 1.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.8043F, -0.6409F, 3.9291F, 1.8805F, -1.1535F, 1.5708F));
		left_zigs.addOrReplaceChild("zig_o_u1_l_r1", CubeListBuilder.create().texOffs(122, 17).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.8362F, -3.5891F, 4.1427F, -1.8721F, 1.0928F, -1.5708F));
		left_zigs.addOrReplaceChild("zig_o_u0_l_r1", CubeListBuilder.create().texOffs(121, 9).mirror().addBox(-1.0F, -1.25F, -0.75F, 2.0F, 2.5F, 1.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.1957F, -1.7591F, 3.2709F, -1.8805F, 1.1535F, -1.5708F));
		left_zigs.addOrReplaceChild("zig_f_d1_l_r1", CubeListBuilder.create().texOffs(82, 24).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(2.0411F, 2.1852F, -4.6007F, -3.0975F, 0.0F, 0.4883F));
		left_zigs.addOrReplaceChild("zig_f_d0_l_r1", CubeListBuilder.create().texOffs(105, 22).mirror().addBox(-0.75F, -1.0F, -0.5F, 1.5F, 2.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(2.7835F, 0.6646F, -4.6768F, -3.0961F, 0.0F, 0.4263F));
		left_zigs.addOrReplaceChild("zig_f_u1_l_r1", CubeListBuilder.create().texOffs(110, 22).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.9589F, -1.7852F, -4.7993F, 3.0975F, 0.0F, -2.6533F));
		left_zigs.addOrReplaceChild("zig_f_u0_l_r1", CubeListBuilder.create().texOffs(100, 22).mirror().addBox(-0.75F, -1.0F, -0.5F, 1.5F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(2.2165F, -0.2646F, -4.7232F, 3.0961F, 0.0F, -2.7153F));
	}
}
