import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 血冥の魂シリーズ: helmet。形は blood_soul_helmet.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class BloodSoulHelmetModel {
	private BloodSoulHelmetModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create().texOffs(6, 22).addBox(-5.65F, -4.45F, -5.75F, 1.5F, 3.5F, 1.0F, new CubeDeformation(0.0F)) .texOffs(30, 22).addBox(-5.85F, -1.5F, -5.875F, 2.5F, 3.0F, 1.0F, new CubeDeformation(0.02F)) .texOffs(16, 14).addBox(-3.7F, -1.8F, -6.1F, 1.5F, 4.5F, 1.0F, new CubeDeformation(0.04F)) .texOffs(12, 27).addBox(-3.15F, 2.3F, -6.1F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(0, 0).addBox(-5.5F, -4.85F, -4.6F, 1.0F, 4.5F, 9.5F, new CubeDeformation(0.0F)) .texOffs(37, 21).addBox(-5.7F, -0.65F, -5.0F, 1.0F, 1.0F, 6.5F, new CubeDeformation(0.02F)) .texOffs(26, 22).addBox(-5.75F, -4.3F, -0.2F, 1.0F, 4.0F, 1.0F, new CubeDeformation(0.04F)) .texOffs(21, 0).addBox(-5.95F, -6.35F, -5.5F, 1.5F, 2.0F, 11.0F, new CubeDeformation(0.0F)) .texOffs(52, 28).addBox(-5.7F, -6.1F, -5.95F, 5.0F, 1.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(35, 29).addBox(-5.5F, -4.65F, -5.85F, 5.0F, 1.0F, 1.0F, new CubeDeformation(0.04F)) .texOffs(30, 26).addBox(-6.1F, -6.45F, -6.3F, 1.0F, 2.5F, 1.5F, new CubeDeformation(0.06F)) .texOffs(6, 22).mirror().addBox(4.15F, -4.45F, -5.75F, 1.5F, 3.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(30, 22).mirror().addBox(3.35F, -1.5F, -5.875F, 2.5F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(16, 14).mirror().addBox(2.2F, -1.8F, -6.1F, 1.5F, 4.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(12, 27).mirror().addBox(2.15F, 2.3F, -6.1F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(0, 0).mirror().addBox(4.5F, -4.85F, -4.6F, 1.0F, 4.5F, 9.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(37, 21).mirror().addBox(4.7F, -0.65F, -5.0F, 1.0F, 1.0F, 6.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(26, 22).mirror().addBox(4.75F, -4.3F, -0.2F, 1.0F, 4.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(21, 0).mirror().addBox(4.45F, -6.35F, -5.5F, 1.5F, 2.0F, 11.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(52, 28).mirror().addBox(0.7F, -6.1F, -5.95F, 5.0F, 1.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(35, 29).mirror().addBox(0.5F, -4.65F, -5.85F, 5.0F, 1.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(30, 26).mirror().addBox(5.1F, -6.45F, -6.3F, 1.0F, 2.5F, 1.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(52, 21).addBox(-4.5F, -5.05F, -5.1F, 9.0F, 6.5F, 0.5F, new CubeDeformation(0.04F)) .texOffs(46, 0).addBox(-4.75F, -7.9F, -4.85F, 9.5F, 2.0F, 10.0F, new CubeDeformation(0.02F)) .texOffs(85, 11).addBox(-4.25F, -9.35F, -4.05F, 8.5F, 1.5F, 8.5F, new CubeDeformation(0.04F)) .texOffs(71, 21).addBox(-4.5F, -6.1F, 4.6F, 9.0F, 6.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(103, 27).addBox(-4.75F, -0.5F, 4.6F, 9.5F, 1.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(85, 0).addBox(-1.25F, -10.3F, -4.55F, 2.5F, 1.5F, 9.5F, new CubeDeformation(0.02F)) .texOffs(103, 21).addBox(-1.25F, -9.9F, -5.75F, 2.5F, 4.0F, 1.5F, new CubeDeformation(0.04F)) .texOffs(119, 0).addBox(-1.25F, -9.8F, 5.05F, 2.5F, 8.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(119, 10).addBox(-2.0F, -8.6F, -7.4F, 4.0F, 6.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(0, 22).addBox(-1.25F, -6.6F, 6.55F, 2.5F, 4.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition soul = head.addOrReplaceChild("soul", CubeListBuilder.create(), PartPose.offset(0.0F, -2.0F, -5.8F));
		PartDefinition crown_gem = head.addOrReplaceChild("crown_gem", CubeListBuilder.create(), PartPose.offset(0.0F, -16.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		head_0(head);
		soul_0(soul);
		crown_gem_0(crown_gem);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("head").getChild("crown_gem");
		p.yRot += -rad(60 * s);
		p.y += -.5F * w(s, 2, 0);
		p = root.getChild("head").getChild("soul");
		p.y += -.2F * w(s, 2, 0);
		p.xScale = p.yScale = p.zScale = 1 + .12F * w(s, 3, 0);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void head_0(PartDefinition head) {
		head.addOrReplaceChild("gem_b_d_r1", CubeListBuilder.create().texOffs(87, 28).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(-0.04F)), PartPose.offsetAndRotation(0.0F, -4.12F, 6.2F, 0.0F, 0.0F, 0.7854F));
		head.addOrReplaceChild("gem_b_u_r1", CubeListBuilder.create().texOffs(25, 27).addBox(-0.75F, -0.75F, -0.5F, 1.5F, 1.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -5.08F, 6.2F, 0.0F, 0.0F, 0.7854F));
		head.addOrReplaceChild("gem_d_r1", CubeListBuilder.create().texOffs(81, 28).addBox(-1.0F, -1.0F, -0.5F, 2.0F, 2.0F, 1.0F, new CubeDeformation(-0.04F)), PartPose.offsetAndRotation(0.0F, -4.72F, -6.4F, 0.0F, 0.0F, 0.7854F));
		head.addOrReplaceChild("gem_u_r1", CubeListBuilder.create().texOffs(75, 28).addBox(-1.0F, -1.0F, -0.5F, 2.0F, 2.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -6.48F, -6.4F, 0.0F, 0.0F, 0.7854F));
		head.addOrReplaceChild("horn_6_l_r1", CubeListBuilder.create().texOffs(8, 27).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(7.05F, -22.9F, 0.0F, 0.0F, 0.0F, 0.1355F));
		head.addOrReplaceChild("horn_5_l_r1", CubeListBuilder.create().texOffs(111, 21).mirror().addBox(-1.0F, -1.75F, -1.0F, 2.0F, 3.5F, 2.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(7.15F, -20.5F, 0.0F, 0.0F, 0.0F, -0.19F));
		head.addOrReplaceChild("horn_4_l_r1", CubeListBuilder.create().texOffs(91, 21).mirror().addBox(-1.5F, -2.0F, -1.5F, 3.0F, 4.0F, 3.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(8.05F, -17.8F, 0.05F, 0.0324F, 0.0F, -0.4347F));
		head.addOrReplaceChild("horn_3_l_r1", CubeListBuilder.create().texOffs(0, 14).mirror().addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(9.15F, -14.8F, 0.15F, 0.0301F, 0.0F, -0.2742F));
		head.addOrReplaceChild("horn_2_l_r1", CubeListBuilder.create().texOffs(21, 13).mirror().addBox(-2.0F, -2.25F, -2.0F, 4.0F, 4.5F, 4.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(9.4F, -11.6F, 0.2F, 0.0F, 0.0F, 0.1244F));
		head.addOrReplaceChild("horn_1_l_r1", CubeListBuilder.create().texOffs(64, 12).mirror().addBox(-2.0F, -2.25F, -2.0F, 4.0F, 4.5F, 4.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(8.3F, -8.8F, 0.2F, 0.0F, 0.0F, 0.6435F));
		head.addOrReplaceChild("horn_0_l_r1", CubeListBuilder.create().texOffs(46, 12).mirror().addBox(-2.25F, -2.25F, -2.25F, 4.5F, 4.5F, 4.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.9F, -7.1F, 0.2F, 0.0F, 0.0F, 1.249F));
		head.addOrReplaceChild("flap_e_l_r1", CubeListBuilder.create().texOffs(64, 28).mirror().addBox(-2.0F, -0.5F, -0.75F, 4.0F, 1.0F, 1.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(6.2489F, 1.9795F, 6.2734F, -0.4266F, -0.4795F, 3.082F));
		head.addOrReplaceChild("flap_l_r1", CubeListBuilder.create().texOffs(119, 17).mirror().addBox(-1.75F, -2.5F, -0.5F, 3.5F, 5.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(5.6F, -0.4F, 5.3F, 0.4266F, 0.4795F, -0.0596F));
		head.addOrReplaceChild("ear_c_l_r1", CubeListBuilder.create().texOffs(16, 26).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(7.25F, -5.35F, 6.1F, -1.8174F, 0.6579F, -1.5708F));
		head.addOrReplaceChild("ear_b_l_r1", CubeListBuilder.create().texOffs(11, 22).mirror().addBox(-0.75F, -2.0F, -0.5F, 1.5F, 4.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(6.5F, -3.8F, 4.0F, -1.7992F, 0.6202F, -1.5708F));
		head.addOrReplaceChild("ear_a_l_r1", CubeListBuilder.create().texOffs(119, 23).mirror().addBox(-1.0F, -1.5F, -0.5F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(6.0F, -2.3F, 2.0F, -1.645F, 0.7328F, -1.5708F));
		head.addOrReplaceChild("horn_6_r1", CubeListBuilder.create().texOffs(8, 27).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-7.05F, -22.9F, 0.0F, 0.0F, 0.0F, -0.1355F));
		head.addOrReplaceChild("horn_5_r1", CubeListBuilder.create().texOffs(111, 21).addBox(-1.0F, -1.75F, -1.0F, 2.0F, 3.5F, 2.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-7.15F, -20.5F, 0.0F, 0.0F, 0.0F, 0.19F));
		head.addOrReplaceChild("horn_4_r1", CubeListBuilder.create().texOffs(91, 21).addBox(-1.5F, -2.0F, -1.5F, 3.0F, 4.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-8.05F, -17.8F, 0.05F, 0.0324F, 0.0F, 0.4347F));
		head.addOrReplaceChild("horn_3_r1", CubeListBuilder.create().texOffs(0, 14).addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-9.15F, -14.8F, 0.15F, 0.0301F, 0.0F, 0.2742F));
		head.addOrReplaceChild("horn_2_r1", CubeListBuilder.create().texOffs(21, 13).addBox(-2.0F, -2.25F, -2.0F, 4.0F, 4.5F, 4.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-9.4F, -11.6F, 0.2F, 0.0F, 0.0F, -0.1244F));
		head.addOrReplaceChild("horn_1_r1", CubeListBuilder.create().texOffs(64, 12).addBox(-2.0F, -2.25F, -2.0F, 4.0F, 4.5F, 4.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-8.3F, -8.8F, 0.2F, 0.0F, 0.0F, -0.6435F));
		head.addOrReplaceChild("horn_0_r1", CubeListBuilder.create().texOffs(46, 12).addBox(-2.25F, -2.25F, -2.25F, 4.5F, 4.5F, 4.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.9F, -7.1F, 0.2F, 0.0F, 0.0F, -1.249F));
		head.addOrReplaceChild("flap_e_r1", CubeListBuilder.create().texOffs(64, 28).addBox(-2.0F, -0.5F, -0.75F, 4.0F, 1.0F, 1.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-6.2489F, 1.9795F, 6.2734F, -0.4266F, 0.4795F, -3.082F));
		head.addOrReplaceChild("flap_r1", CubeListBuilder.create().texOffs(119, 17).addBox(-1.75F, -2.5F, -0.5F, 3.5F, 5.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-5.6F, -0.4F, 5.3F, 0.4266F, -0.4795F, 0.0596F));
		head.addOrReplaceChild("ear_c_r1", CubeListBuilder.create().texOffs(16, 26).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-7.25F, -5.35F, 6.1F, -1.8174F, -0.6579F, 1.5708F));
		head.addOrReplaceChild("ear_b_r1", CubeListBuilder.create().texOffs(11, 22).addBox(-0.75F, -2.0F, -0.5F, 1.5F, 4.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.5F, -3.8F, 4.0F, -1.7992F, -0.6202F, 1.5708F));
		head.addOrReplaceChild("ear_a_r1", CubeListBuilder.create().texOffs(119, 23).addBox(-1.0F, -1.5F, -0.5F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-6.0F, -2.3F, 2.0F, -1.645F, -0.7328F, 1.5708F));
	}

	private static void soul_0(PartDefinition soul) {
		soul.addOrReplaceChild("soul_c_r1", CubeListBuilder.create().texOffs(125, 23).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(20, 27).addBox(-1.0F, -1.0F, 0.05F, 2.0F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 0.0F, -0.2F, 0.0F, 0.0F, 0.7854F));
	}

	private static void crown_gem_0(PartDefinition crown_gem) {
		crown_gem.addOrReplaceChild("crown_c_r1", CubeListBuilder.create().texOffs(14, 14).addBox(-0.25F, -3.0F, -0.25F, 0.5F, 6.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(16, 20).addBox(-0.5F, -2.25F, -0.5F, 1.0F, 4.5F, 1.0F, new CubeDeformation(0.0F)) .texOffs(20, 22).addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.06F)) .texOffs(0, 27).addBox(-1.0F, -0.75F, -1.0F, 2.0F, 1.5F, 2.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, -0.7854F, 0.0F));
	}
}
