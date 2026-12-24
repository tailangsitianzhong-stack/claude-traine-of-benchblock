import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 陽鉄の熾火シリーズ: helmet。形は sun_ember_helmet.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SunEmberHelmetModel {
	private SunEmberHelmetModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create().texOffs(0, 0).addBox(-5.5F, -5.5F, -3.9F, 1.0F, 5.5F, 8.5F, new CubeDeformation(0.02F)) .texOffs(85, 0).addBox(-6.3F, -7.25F, -4.15F, 1.5F, 2.5F, 8.5F, new CubeDeformation(0.04F)) .texOffs(79, 19).addBox(-5.65F, -9.9F, -5.65F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(41, 13).addBox(-5.6F, -9.95F, -2.8F, 1.0F, 3.0F, 4.5F, new CubeDeformation(0.02F)) .texOffs(85, 19).addBox(-5.5F, -10.55F, 3.25F, 1.5F, 3.5F, 1.5F, new CubeDeformation(0.04F)) .texOffs(114, 9).addBox(-6.95F, -8.2F, -2.25F, 1.5F, 4.0F, 4.5F, new CubeDeformation(0.06F)) .texOffs(0, 0).mirror().addBox(4.5F, -5.5F, -3.9F, 1.0F, 5.5F, 8.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(85, 0).mirror().addBox(4.8F, -7.25F, -4.15F, 1.5F, 2.5F, 8.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(79, 19).mirror().addBox(4.15F, -9.9F, -5.65F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(41, 13).mirror().addBox(4.6F, -9.95F, -2.8F, 1.0F, 3.0F, 4.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(85, 19).mirror().addBox(4.0F, -10.55F, 3.25F, 1.5F, 3.5F, 1.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(114, 9).mirror().addBox(5.45F, -8.2F, -2.25F, 1.5F, 4.0F, 4.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(52, 19).addBox(-2.0F, -3.8F, -5.4F, 4.0F, 4.0F, 1.0F, new CubeDeformation(0.04F)) .texOffs(19, 0).addBox(-4.75F, -8.85F, -4.75F, 9.5F, 3.5F, 9.5F, new CubeDeformation(0.06F)) .texOffs(99, 18).addBox(-4.5F, -6.15F, 4.5F, 9.0F, 6.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(31, 13).addBox(-1.5F, -9.45F, -7.35F, 3.0F, 5.5F, 2.0F, new CubeDeformation(0.02F)) .texOffs(33, 21).addBox(-1.0F, -4.0F, -7.1F, 2.0F, 1.5F, 1.5F, new CubeDeformation(0.04F)) .texOffs(95, 19).addBox(-0.5F, -2.6F, -6.85F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(105, 0).addBox(-1.5F, -11.05F, -3.6F, 3.0F, 2.0F, 7.0F, new CubeDeformation(0.02F)) .texOffs(105, 9).addBox(-1.5F, -8.6F, 4.85F, 3.0F, 7.0F, 1.5F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_embers = head.addOrReplaceChild("right_embers", CubeListBuilder.create(), PartPose.offset(-9.4F, -13.0F, 0.0F));
		PartDefinition left_embers = head.addOrReplaceChild("left_embers", CubeListBuilder.create(), PartPose.offset(9.4F, -13.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		head_0(head);
		right_embers_0(right_embers);
		left_embers_0(left_embers);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("head").getChild("right_embers");
		p.yRot += -rad(60 * s);
		p.y += -.6F * w(s, 2, 0);
		p = root.getChild("head").getChild("left_embers");
		p.yRot += rad(60 * s);
		p.y += -.6F * w(s, 2, .5F);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void head_0(PartDefinition head) {
		head.addOrReplaceChild("crest_r_r1", CubeListBuilder.create().texOffs(62, 19).addBox(-1.5F, -1.5F, -0.75F, 3.0F, 3.0F, 1.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, -9.05F, 4.0F, -0.761F, 0.0F, 3.1416F));
		head.addOrReplaceChild("crest_s_r1", CubeListBuilder.create().texOffs(119, 18).addBox(-1.5F, -1.75F, -0.75F, 3.0F, 3.5F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -9.5F, -4.75F, -2.0473F, 0.0F, 3.1416F));
		head.addOrReplaceChild("flap_e_l_r1", CubeListBuilder.create().texOffs(23, 21).mirror().addBox(-1.75F, -0.5F, -0.75F, 3.5F, 1.0F, 1.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(6.3285F, 0.678F, 6.633F, 0.503F, 0.6981F, -0.0104F));
		head.addOrReplaceChild("flap_l_r1", CubeListBuilder.create().texOffs(0, 14).mirror().addBox(-1.75F, -3.0F, -0.5F, 3.5F, 6.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(5.35F, -2.0F, 5.5F, 0.503F, 0.6981F, -0.0104F));
		head.addOrReplaceChild("horn_6_l_r1", CubeListBuilder.create().texOffs(91, 19).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(8.5F, -20.3F, 0.05F, 0.0427F, 0.5745F, 0.3904F));
		head.addOrReplaceChild("horn_5_l_r1", CubeListBuilder.create().texOffs(71, 19).mirror().addBox(-1.0F, -1.5F, -1.0F, 2.0F, 3.0F, 2.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(8.1F, -17.9F, 0.15F, 0.0552F, 0.6099F, -0.059F));
		head.addOrReplaceChild("horn_4_l_r1", CubeListBuilder.create().texOffs(9, 14).mirror().addBox(-1.25F, -1.75F, -1.25F, 2.5F, 3.5F, 2.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(9.0F, -15.7F, 0.2F, 0.0F, 0.5151F, -0.6288F));
		head.addOrReplaceChild("horn_3_l_r1", CubeListBuilder.create().texOffs(19, 13).mirror().addBox(-1.5F, -2.25F, -1.5F, 3.0F, 4.5F, 3.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(10.5F, -13.1F, 0.15F, -0.0357F, 0.5612F, -0.4556F));
		head.addOrReplaceChild("horn_2_l_r1", CubeListBuilder.create().texOffs(85, 11).mirror().addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(11.05F, -10.0F, 0.05F, -0.0379F, 0.6095F, 0.0718F));
		head.addOrReplaceChild("horn_1_l_r1", CubeListBuilder.create().texOffs(71, 11).mirror().addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(9.9F, -7.3F, 0.0F, 0.0F, 0.4779F, 0.7378F));
		head.addOrReplaceChild("horn_0_l_r1", CubeListBuilder.create().texOffs(57, 11).mirror().addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(7.45F, -6.1F, 0.0F, 0.0F, 0.0481F, 1.5019F));
		head.addOrReplaceChild("roof_l_r1", CubeListBuilder.create().texOffs(57, 0).mirror().addBox(-0.15F, -0.1F, -5.0F, 4.0F, 1.0F, 10.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(1.4F, -9.3F, 0.0F, 0.0F, 0.0F, 0.2967F));
		head.addOrReplaceChild("jawbar_l_r1", CubeListBuilder.create().texOffs(52, 13).mirror().addBox(0.1F, 0.4F, -0.9F, 1.0F, 4.5F, 1.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(13, 21).mirror().addBox(0.4F, 1.1F, 0.0F, 4.0F, 3.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(40, 21).mirror().addBox(-0.75F, -0.95F, 0.4F, 4.5F, 1.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(1.2F, -4.0F, -5.6F, 0.0F, -0.2967F, 0.0F));
		head.addOrReplaceChild("eyebar_l_r1", CubeListBuilder.create().texOffs(40, 23).mirror().addBox(0.95F, 0.4F, -0.5F, 3.5F, 1.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(1.2F, -4.0F, -5.6F, 0.0F, -0.2967F, -0.0698F));
		head.addOrReplaceChild("brow_l_r1", CubeListBuilder.create().texOffs(0, 21).mirror().addBox(-0.1F, -3.25F, -1.15F, 5.0F, 2.5F, 1.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.2F, -4.0F, -5.6F, 0.0F, -0.2967F, -0.1047F));
		head.addOrReplaceChild("flap_e_r1", CubeListBuilder.create().texOffs(23, 21).addBox(-1.75F, -0.5F, -0.75F, 3.5F, 1.0F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.3285F, 0.678F, 6.633F, 0.503F, -0.6981F, 0.0104F));
		head.addOrReplaceChild("flap_r1", CubeListBuilder.create().texOffs(0, 14).addBox(-1.75F, -3.0F, -0.5F, 3.5F, 6.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-5.35F, -2.0F, 5.5F, 0.503F, -0.6981F, 0.0104F));
		head.addOrReplaceChild("horn_6_r1", CubeListBuilder.create().texOffs(91, 19).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-8.5F, -20.3F, 0.05F, 0.0427F, -0.5745F, -0.3904F));
		head.addOrReplaceChild("horn_5_r1", CubeListBuilder.create().texOffs(71, 19).addBox(-1.0F, -1.5F, -1.0F, 2.0F, 3.0F, 2.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-8.1F, -17.9F, 0.15F, 0.0552F, -0.6099F, 0.059F));
		head.addOrReplaceChild("horn_4_r1", CubeListBuilder.create().texOffs(9, 14).addBox(-1.25F, -1.75F, -1.25F, 2.5F, 3.5F, 2.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-9.0F, -15.7F, 0.2F, 0.0F, -0.5151F, 0.6288F));
		head.addOrReplaceChild("horn_3_r1", CubeListBuilder.create().texOffs(19, 13).addBox(-1.5F, -2.25F, -1.5F, 3.0F, 4.5F, 3.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-10.5F, -13.1F, 0.15F, -0.0357F, -0.5612F, 0.4556F));
		head.addOrReplaceChild("horn_2_r1", CubeListBuilder.create().texOffs(85, 11).addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-11.05F, -10.0F, 0.05F, -0.0379F, -0.6095F, -0.0718F));
		head.addOrReplaceChild("horn_1_r1", CubeListBuilder.create().texOffs(71, 11).addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-9.9F, -7.3F, 0.0F, 0.0F, -0.4779F, -0.7378F));
		head.addOrReplaceChild("horn_0_r1", CubeListBuilder.create().texOffs(57, 11).addBox(-1.75F, -2.25F, -1.75F, 3.5F, 4.5F, 3.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-7.45F, -6.1F, 0.0F, 0.0F, -0.0481F, -1.5019F));
		head.addOrReplaceChild("roof_r1", CubeListBuilder.create().texOffs(57, 0).addBox(-3.85F, -0.1F, -5.0F, 4.0F, 1.0F, 10.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.4F, -9.3F, 0.0F, 0.0F, 0.0F, -0.2967F));
		head.addOrReplaceChild("jawbar_r1", CubeListBuilder.create().texOffs(52, 13).addBox(-1.1F, 0.4F, -0.9F, 1.0F, 4.5F, 1.5F, new CubeDeformation(0.0F)) .texOffs(13, 21).addBox(-4.4F, 1.1F, 0.0F, 4.0F, 3.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(40, 21).addBox(-3.75F, -0.95F, 0.4F, 4.5F, 1.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.2F, -4.0F, -5.6F, 0.0F, 0.2967F, 0.0F));
		head.addOrReplaceChild("eyebar_r1", CubeListBuilder.create().texOffs(40, 23).addBox(-4.45F, 0.4F, -0.5F, 3.5F, 1.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-1.2F, -4.0F, -5.6F, 0.0F, 0.2967F, 0.0698F));
		head.addOrReplaceChild("brow_r1", CubeListBuilder.create().texOffs(0, 21).addBox(-4.9F, -3.25F, -1.15F, 5.0F, 2.5F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.2F, -4.0F, -5.6F, 0.0F, 0.2967F, 0.1047F));
	}

	private static void right_embers_0(PartDefinition right_embers) {
		right_embers.addOrReplaceChild("right_embers_3_r1", CubeListBuilder.create().texOffs(95, 21).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(1.9F, -5.6F, 1.0F, -0.7854F, 0.0F, 0.6109F));
		right_embers.addOrReplaceChild("right_embers_2_r1", CubeListBuilder.create().texOffs(50, 21).addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.9F, -3.6F, 2.3F, -0.7854F, 0.0F, 0.6109F));
		right_embers.addOrReplaceChild("right_embers_1_r1", CubeListBuilder.create().texOffs(50, 21).addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(2.4F, -0.6F, -1.9F, -0.7854F, 0.0F, 0.6109F));
		right_embers.addOrReplaceChild("right_embers_0_r1", CubeListBuilder.create().texOffs(95, 21).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.7F, 2.6F, -1.2F, -0.7854F, 0.0F, 0.6109F));
	}

	private static void left_embers_0(PartDefinition left_embers) {
		left_embers.addOrReplaceChild("left_embers_3_r1", CubeListBuilder.create().texOffs(95, 21).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.9F, -5.6F, 1.0F, -0.7854F, 0.0F, 0.6109F));
		left_embers.addOrReplaceChild("left_embers_2_r1", CubeListBuilder.create().texOffs(50, 21).addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.9F, -3.6F, 2.3F, -0.7854F, 0.0F, 0.6109F));
		left_embers.addOrReplaceChild("left_embers_1_r1", CubeListBuilder.create().texOffs(50, 21).addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.4F, -0.6F, -1.9F, -0.7854F, 0.0F, 0.6109F));
		left_embers.addOrReplaceChild("left_embers_0_r1", CubeListBuilder.create().texOffs(95, 21).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(2.7F, 2.6F, -1.2F, -0.7854F, 0.0F, 0.6109F));
	}
}
