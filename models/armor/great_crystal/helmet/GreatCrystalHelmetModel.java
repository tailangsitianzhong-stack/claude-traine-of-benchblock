import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 大晶の霊廟シリーズ: helmet。形は great_crystal_helmet.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class GreatCrystalHelmetModel {
	private GreatCrystalHelmetModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create().texOffs(103, 11).addBox(-5.4F, -4.75F, -6.2F, 2.0F, 5.5F, 1.5F, new CubeDeformation(0.0F)) .texOffs(124, 10).addBox(-3.4F, -2.55F, -5.8F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(48, 20).addBox(-3.7F, -4.7F, -5.75F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)) .texOffs(18, 20).addBox(-5.9F, -0.8F, -6.85F, 1.5F, 1.5F, 2.0F, new CubeDeformation(0.06F)) .texOffs(90, 19).addBox(-5.95F, -5.5F, -6.9F, 2.5F, 1.5F, 2.0F, new CubeDeformation(0.0F)) .texOffs(0, 0).addBox(-5.5F, -7.35F, -4.6F, 1.0F, 8.0F, 9.5F, new CubeDeformation(0.02F)) .texOffs(52, 20).addBox(-6.0F, -3.9F, 0.3F, 1.0F, 1.0F, 3.0F, new CubeDeformation(0.04F)) .texOffs(60, 20).addBox(-6.0F, -2.4F, -0.1F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(124, 15).addBox(-6.05F, -3.1F, 2.7F, 1.0F, 4.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(25, 20).addBox(-6.4F, -0.65F, 3.7F, 1.5F, 1.5F, 2.0F, new CubeDeformation(0.02F)) .texOffs(97, 11).addBox(-5.3F, -6.95F, 4.6F, 1.5F, 6.5F, 1.5F, new CubeDeformation(0.06F)) .texOffs(110, 10).addBox(-6.3F, -8.5F, -2.75F, 1.5F, 4.0F, 5.5F, new CubeDeformation(0.06F)) .texOffs(103, 11).mirror().addBox(3.4F, -4.75F, -6.2F, 2.0F, 5.5F, 1.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(124, 10).mirror().addBox(2.4F, -2.55F, -5.8F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(48, 20).mirror().addBox(2.7F, -4.7F, -5.75F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(18, 20).mirror().addBox(4.4F, -0.8F, -6.85F, 1.5F, 1.5F, 2.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(90, 19).mirror().addBox(3.45F, -5.5F, -6.9F, 2.5F, 1.5F, 2.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(0, 0).mirror().addBox(4.5F, -7.35F, -4.6F, 1.0F, 8.0F, 9.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(52, 20).mirror().addBox(5.0F, -3.9F, 0.3F, 1.0F, 1.0F, 3.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(60, 20).mirror().addBox(5.0F, -2.4F, -0.1F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(124, 15).mirror().addBox(5.05F, -3.1F, 2.7F, 1.0F, 4.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(25, 20).mirror().addBox(4.9F, -0.65F, 3.7F, 1.5F, 1.5F, 2.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(97, 11).mirror().addBox(3.8F, -6.95F, 4.6F, 1.5F, 6.5F, 1.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(110, 10).mirror().addBox(4.8F, -8.5F, -2.75F, 1.5F, 4.0F, 5.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(110, 0).addBox(-3.5F, -8.4F, -5.5F, 7.0F, 9.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(77, 19).addBox(-2.0F, -9.8F, -6.8F, 4.0F, 1.5F, 2.5F, new CubeDeformation(0.0F)) .texOffs(49, 0).addBox(-4.5F, -8.6F, -4.55F, 9.0F, 1.5F, 9.5F, new CubeDeformation(0.02F)) .texOffs(21, 0).addBox(-2.0F, -10.0F, -4.6F, 4.0F, 1.5F, 10.0F, new CubeDeformation(0.04F)) .texOffs(118, 20).addBox(-1.0F, -10.15F, -7.4F, 2.0F, 1.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(124, 20).addBox(-0.75F, -10.65F, -7.6F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.0F)) .texOffs(49, 11).addBox(-4.5F, -7.15F, 4.4F, 9.0F, 7.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(89, 23).addBox(-2.5F, -0.45F, 5.0F, 5.0F, 1.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition eye = head.addOrReplaceChild("eye", CubeListBuilder.create(), PartPose.offset(0.0F, -4.1F, -5.6F));
		PartDefinition crown_gem = head.addOrReplaceChild("crown_gem", CubeListBuilder.create().texOffs(10, 18).addBox(-1.0F, -1.75F, -1.0F, 2.0F, 3.5F, 2.0F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, -14.4F, 0.0F));
		PartDefinition crown_shards = head.addOrReplaceChild("crown_shards", CubeListBuilder.create(), PartPose.offset(0.0F, -14.2F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		head_0(head);
		eye_0(eye);
		crown_gem_0(crown_gem);
		crown_shards_0(crown_shards);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("head").getChild("crown_gem");
		p.yRot += -rad(60 * s);
		p.y += -.5F * w(s, 2, 0);
		p = root.getChild("head").getChild("crown_shards");
		p.yRot += rad(60 * s);
		p.y += -.35F * w(s, 2, .4F);
		p = root.getChild("head").getChild("eye");
		p.xScale = p.yScale = p.zScale = 1 + .1F * w(s, 3, 0);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void head_0(PartDefinition head) {
		head.addOrReplaceChild("key_d_r1", CubeListBuilder.create().texOffs(43, 23).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(-0.03F)), PartPose.offsetAndRotation(0.0F, -8.7F, -6.9F, 0.0F, 0.0F, 0.7854F));
		head.addOrReplaceChild("key_u_r1", CubeListBuilder.create().texOffs(43, 23).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -10.1F, -6.9F, 0.0F, 0.0F, 0.7854F));
		head.addOrReplaceChild("chin_t_r1", CubeListBuilder.create().texOffs(105, 23).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(69, 19).addBox(-1.0F, -3.3F, -1.0F, 2.0F, 3.0F, 2.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 1.3F, -5.5F, 0.0F, -0.7854F, 0.0F));
		head.addOrReplaceChild("claw_b_l_r1", CubeListBuilder.create().texOffs(114, 20).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(6.8F, -6.15F, 2.4F, -0.0673F, 0.0F, 0.5693F));
		head.addOrReplaceChild("claw_f_l_r1", CubeListBuilder.create().texOffs(110, 20).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(6.8F, -6.15F, -2.4F, 3.0743F, 0.0F, -2.5723F));
		head.addOrReplaceChild("horn_6_l_r1", CubeListBuilder.create().texOffs(64, 20).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(8.65F, -22.0F, 0.05F, 0.06F, 0.6028F, 0.1829F));
		head.addOrReplaceChild("horn_5_l_r1", CubeListBuilder.create().texOffs(35, 19).mirror().addBox(-1.0F, -1.5F, -1.0F, 2.0F, 3.0F, 2.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(8.75F, -19.75F, 0.15F, 0.0476F, 0.6039F, -0.1703F));
		head.addOrReplaceChild("horn_4_l_r1", CubeListBuilder.create().texOffs(0, 18).mirror().addBox(-1.25F, -1.75F, -1.25F, 2.5F, 3.5F, 2.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(9.65F, -17.2F, 0.2F, 0.0F, 0.5594F, -0.4636F));
		head.addOrReplaceChild("horn_3_l_r1", CubeListBuilder.create().texOffs(35, 12).mirror().addBox(-1.5F, -2.0F, -1.5F, 3.0F, 4.0F, 3.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(10.75F, -14.35F, 0.15F, -0.0372F, 0.589F, -0.3033F));
		head.addOrReplaceChild("horn_2_l_r1", CubeListBuilder.create().texOffs(21, 12).mirror().addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(10.9F, -11.2F, 0.05F, -0.0373F, 0.6044F, 0.1641F));
		head.addOrReplaceChild("horn_1_l_r1", CubeListBuilder.create().texOffs(83, 11).mirror().addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(9.5F, -8.4F, 0.0F, 0.0F, 0.4764F, 0.7419F));
		head.addOrReplaceChild("horn_0_l_r1", CubeListBuilder.create().texOffs(69, 11).mirror().addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(6.9F, -6.75F, 0.0F, 0.0F, 0.1985F, 1.2793F));
		head.addOrReplaceChild("eave_l_r1", CubeListBuilder.create().texOffs(86, 0).mirror().addBox(-1.3F, -0.7F, -4.55F, 2.5F, 1.5F, 9.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.6F, -7.8F, 0.0F, 0.0F, 0.0F, 0.5585F));
		head.addOrReplaceChild("arci_1_l_r1", CubeListBuilder.create().texOffs(43, 19).mirror().addBox(-0.75F, -1.25F, -0.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.9676F, -7.2591F, -5.35F, 0.9338F, 1.5708F, 0.0F));
		head.addOrReplaceChild("arci_0_l_r1", CubeListBuilder.create().texOffs(43, 19).mirror().addBox(-0.75F, -1.25F, -0.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.0932F, -5.8184F, -5.35F, 0.3752F, 1.5708F, 0.0F));
		head.addOrReplaceChild("arch_1_l_r1", CubeListBuilder.create().texOffs(103, 18).mirror().addBox(-1.0F, -1.5F, -0.75F, 2.0F, 3.0F, 1.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(2.6235F, -8.1455F, -5.5F, 0.9338F, 1.5708F, 0.0F));
		head.addOrReplaceChild("arch_0_l_r1", CubeListBuilder.create().texOffs(103, 18).mirror().addBox(-1.0F, -1.5F, -0.75F, 2.0F, 3.0F, 1.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.1243F, -6.2246F, -5.5F, 0.3752F, 1.5708F, 0.0F));
		head.addOrReplaceChild("claw_b_r1", CubeListBuilder.create().texOffs(114, 20).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-6.8F, -6.15F, 2.4F, -0.0673F, 0.0F, -0.5693F));
		head.addOrReplaceChild("claw_f_r1", CubeListBuilder.create().texOffs(110, 20).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.8F, -6.15F, -2.4F, 3.0743F, 0.0F, 2.5723F));
		head.addOrReplaceChild("horn_6_r1", CubeListBuilder.create().texOffs(64, 20).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-8.65F, -22.0F, 0.05F, 0.06F, -0.6028F, -0.1829F));
		head.addOrReplaceChild("horn_5_r1", CubeListBuilder.create().texOffs(35, 19).addBox(-1.0F, -1.5F, -1.0F, 2.0F, 3.0F, 2.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-8.75F, -19.75F, 0.15F, 0.0476F, -0.6039F, 0.1703F));
		head.addOrReplaceChild("horn_4_r1", CubeListBuilder.create().texOffs(0, 18).addBox(-1.25F, -1.75F, -1.25F, 2.5F, 3.5F, 2.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-9.65F, -17.2F, 0.2F, 0.0F, -0.5594F, 0.4636F));
		head.addOrReplaceChild("horn_3_r1", CubeListBuilder.create().texOffs(35, 12).addBox(-1.5F, -2.0F, -1.5F, 3.0F, 4.0F, 3.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-10.75F, -14.35F, 0.15F, -0.0372F, -0.589F, 0.3033F));
		head.addOrReplaceChild("horn_2_r1", CubeListBuilder.create().texOffs(21, 12).addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-10.9F, -11.2F, 0.05F, -0.0373F, -0.6044F, -0.1641F));
		head.addOrReplaceChild("horn_1_r1", CubeListBuilder.create().texOffs(83, 11).addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-9.5F, -8.4F, 0.0F, 0.0F, -0.4764F, -0.7419F));
		head.addOrReplaceChild("horn_0_r1", CubeListBuilder.create().texOffs(69, 11).addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.9F, -6.75F, 0.0F, 0.0F, -0.1985F, -1.2793F));
		head.addOrReplaceChild("eave_r1", CubeListBuilder.create().texOffs(86, 0).addBox(-1.2F, -0.7F, -4.55F, 2.5F, 1.5F, 9.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.6F, -7.8F, 0.0F, 0.0F, 0.0F, -0.5585F));
		head.addOrReplaceChild("arci_1_r1", CubeListBuilder.create().texOffs(43, 19).addBox(-0.75F, -1.25F, -0.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.9676F, -7.2591F, -5.35F, 0.9338F, -1.5708F, 0.0F));
		head.addOrReplaceChild("arci_0_r1", CubeListBuilder.create().texOffs(43, 19).addBox(-0.75F, -1.25F, -0.5F, 1.5F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.0932F, -5.8184F, -5.35F, 0.3752F, -1.5708F, 0.0F));
		head.addOrReplaceChild("arch_1_r1", CubeListBuilder.create().texOffs(103, 18).addBox(-1.0F, -1.5F, -0.75F, 2.0F, 3.0F, 1.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.6235F, -8.1455F, -5.5F, 0.9338F, -1.5708F, 0.0F));
		head.addOrReplaceChild("arch_0_r1", CubeListBuilder.create().texOffs(103, 18).addBox(-1.0F, -1.5F, -0.75F, 2.0F, 3.0F, 1.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.1243F, -6.2246F, -5.5F, 0.3752F, -1.5708F, 0.0F));
	}

	private static void eye_0(PartDefinition eye) {
		eye.addOrReplaceChild("eye_r1", CubeListBuilder.create().texOffs(101, 23).addBox(-0.75F, -0.75F, -0.25F, 1.5F, 1.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, 0.0F, 0.7854F));
	}

	private static void crown_gem_0(PartDefinition crown_gem) {
		crown_gem.addOrReplaceChild("crown_gem_b_r1", CubeListBuilder.create().texOffs(83, 23).addBox(-0.75F, -0.75F, -0.75F, 1.5F, 1.5F, 1.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 1.6F, 0.0F, 0.4636F, -0.4205F, -2.4569F));
		crown_gem.addOrReplaceChild("crown_gem_t_r1", CubeListBuilder.create().texOffs(77, 23).addBox(-0.75F, -0.75F, -0.75F, 1.5F, 1.5F, 1.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, -1.6F, 0.0F, 0.4636F, -0.4205F, 0.6847F));
	}

	private static void crown_shards_0(PartDefinition crown_shards) {
		crown_shards.addOrReplaceChild("chip_5_90_r1", CubeListBuilder.create().texOffs(32, 20).addBox(-0.5F, -1.0F, -0.0999F, 1.0F, 2.0F, 0.2F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(2.9699F, -1.6F, -2.9699F, -0.1745F, 3.927F, 0.0F));
		crown_shards.addOrReplaceChild("chip_5_0_r1", CubeListBuilder.create().texOffs(32, 20).addBox(-0.5F, -1.0F, -0.0999F, 1.0F, 2.0F, 0.2F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(2.9699F, -1.6F, -2.9699F, -0.1745F, 5.4978F, 0.0F));
		crown_shards.addOrReplaceChild("chip_4_90_r1", CubeListBuilder.create().texOffs(32, 20).addBox(-0.5F, -1.0F, -0.1F, 1.0F, 2.0F, 0.2F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(3.7671F, 1.2F, 1.0094F, -0.1745F, 2.8798F, 0.0F));
		crown_shards.addOrReplaceChild("chip_4_0_r1", CubeListBuilder.create().texOffs(32, 20).addBox(-0.5F, -1.0F, -0.1F, 1.0F, 2.0F, 0.2F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(3.7671F, 1.2F, 1.0094F, -0.1745F, 4.4506F, 0.0F));
		crown_shards.addOrReplaceChild("chip_3_90_r1", CubeListBuilder.create().texOffs(99, 19).addBox(-0.75F, -1.5F, -0.1F, 1.5F, 3.0F, 0.2F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(1.0353F, -1.0F, 3.8637F, -0.1745F, 1.8326F, 0.0F));
		crown_shards.addOrReplaceChild("chip_3_0_r1", CubeListBuilder.create().texOffs(99, 19).addBox(-0.75F, -1.5F, -0.1F, 1.5F, 3.0F, 0.2F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(1.0353F, -1.0F, 3.8637F, -0.1745F, 3.4034F, 0.0F));
		crown_shards.addOrReplaceChild("chip_2_90_r1", CubeListBuilder.create().texOffs(32, 20).addBox(-0.5F, -1.0F, -0.1F, 1.0F, 2.0F, 0.2F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.4426F, 1.0F, 2.911F, -0.1745F, 0.8727F, 0.0F));
		crown_shards.addOrReplaceChild("chip_2_0_r1", CubeListBuilder.create().texOffs(32, 20).addBox(-0.5F, -1.0F, -0.1F, 1.0F, 2.0F, 0.2F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.4426F, 1.0F, 2.911F, -0.1745F, 2.4435F, 0.0F));
		crown_shards.addOrReplaceChild("chip_1_90_r1", CubeListBuilder.create().texOffs(32, 20).addBox(-0.5F, -1.0F, -0.1F, 1.0F, 2.0F, 0.2F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.0569F, -1.4F, -1.087F, -0.1745F, -0.2618F, 0.0F));
		crown_shards.addOrReplaceChild("chip_1_0_r1", CubeListBuilder.create().texOffs(32, 20).addBox(-0.5F, -1.0F, -0.1F, 1.0F, 2.0F, 0.2F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.0569F, -1.4F, -1.087F, -0.1745F, 1.309F, 0.0F));
		crown_shards.addOrReplaceChild("chip_0_90_r1", CubeListBuilder.create().texOffs(99, 19).addBox(-0.75F, -1.5F, -0.1F, 1.5F, 3.0F, 0.2F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.2997F, 1.4F, -3.5708F, -0.1745F, -1.2217F, 0.0F));
		crown_shards.addOrReplaceChild("chip_0_0_r1", CubeListBuilder.create().texOffs(99, 19).addBox(-0.75F, -1.5F, -0.1F, 1.5F, 3.0F, 0.2F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.2997F, 1.4F, -3.5708F, -0.1745F, 0.3491F, 0.0F));
	}
}
