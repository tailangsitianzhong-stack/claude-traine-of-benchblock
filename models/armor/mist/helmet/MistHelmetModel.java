import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 霧シリーズ: helmet。形は mist_helmet.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class MistHelmetModel {
	private MistHelmetModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create().texOffs(23, 0).addBox(-5.25F, -7.45F, -5.15F, 10.5F, 2.5F, 10.5F, new CubeDeformation(0.0F)) .texOffs(86, 0).addBox(-4.75F, -8.65F, -4.9F, 9.5F, 1.5F, 10.0F, new CubeDeformation(0.02F)) .texOffs(46, 13).addBox(-3.5F, -9.5F, -4.5F, 7.0F, 1.0F, 9.0F, new CubeDeformation(0.04F)) .texOffs(0, 23).addBox(-2.5F, -10.45F, -3.65F, 5.0F, 1.0F, 7.5F, new CubeDeformation(0.06F)) .texOffs(25, 23).addBox(-4.5F, -5.15F, 4.6F, 9.0F, 6.5F, 1.0F, new CubeDeformation(0.0F)) .texOffs(23, 13).addBox(-5.5F, -6.5F, -5.75F, 11.0F, 9.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(20, 32).addBox(-4.6F, -6.4F, -6.1F, 2.0F, 0.5F, 0.5F, new CubeDeformation(0.04F)) .texOffs(0, 32).addBox(-6.25F, -6.0F, -3.6F, 1.0F, 2.0F, 2.0F, new CubeDeformation(0.04F)) .texOffs(17, 32).addBox(-6.4F, -5.5F, -3.1F, 0.5F, 1.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(113, 20).addBox(-5.8F, -4.4F, -3.5F, 0.5F, 1.0F, 6.0F, new CubeDeformation(0.02F)) .texOffs(20, 32).mirror().addBox(2.6F, -6.4F, -6.1F, 2.0F, 0.5F, 0.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(0, 32).mirror().addBox(5.25F, -6.0F, -3.6F, 1.0F, 2.0F, 2.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(17, 32).mirror().addBox(5.9F, -5.5F, -3.1F, 0.5F, 1.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(113, 20).mirror().addBox(5.3F, -4.4F, -3.5F, 0.5F, 1.0F, 6.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(67, 30).addBox(-1.5F, -8.85F, -6.7F, 3.0F, 4.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(49, 31).addBox(-1.0F, -8.1F, -7.05F, 2.0F, 3.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(54, 31).addBox(-1.0F, -7.85F, -6.45F, 2.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition motes = head.addOrReplaceChild("motes", CubeListBuilder.create().texOffs(20, 33).addBox(-7.65F, -1.75F, -2.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(22, 33).addBox(2.75F, -4.85F, -6.85F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(104, 33).addBox(7.55F, 1.15F, 1.75F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(106, 33).addBox(-2.65F, -3.45F, 7.15F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(108, 33).addBox(-5.45F, 2.75F, -6.85F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, -6.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(65, 0).addBox(-5.75F, -0.15F, -4.45F, 1.5F, 3.5F, 9.0F, new CubeDeformation(0.06F)) .texOffs(65, 0).mirror().addBox(4.25F, -0.15F, -4.45F, 1.5F, 3.5F, 9.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(78, 23).addBox(-5.5F, -0.5F, 3.35F, 11.0F, 3.5F, 2.0F, new CubeDeformation(0.02F)) .texOffs(25, 31).addBox(-5.25F, -0.05F, -5.55F, 10.5F, 3.5F, 1.5F, new CubeDeformation(0.04F)) .texOffs(78, 29).addBox(-5.5F, 0.2F, -6.175F, 11.0F, 4.0F, 2.0F, new CubeDeformation(0.06F)) .texOffs(104, 27).addBox(-5.25F, 1.5F, -5.875F, 10.5F, 4.0F, 1.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition scarf_tail = body.addOrReplaceChild("scarf_tail", CubeListBuilder.create().texOffs(118, 12).addBox(-1.6F, -0.5F, -1.0F, 3.0F, 6.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(78, 13).addBox(0.6F, 0.7F, -0.6F, 1.5F, 6.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offset(-4.0F, 2.2F, -5.4F));
		PartDefinition scarf_end = body.addOrReplaceChild("scarf_end", CubeListBuilder.create().texOffs(45, 23).addBox(-2.4F, -0.45F, 0.2F, 8.0F, 7.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(62, 23).addBox(-4.55F, -0.6F, 0.7F, 7.5F, 6.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 1.6F, 5.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		head_0(head);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("body").getChild("scarf_tail");
		p.xRot += -rad(2 + 2 * w(s, 2, 0));
		p.zRot += rad(2 * w(s, 1, 0));
		p = root.getChild("body").getChild("scarf_end");
		p.xRot += rad(3 - 3 * w(s, 2, .2F));
		p = root.getChild("head").getChild("motes");
		p.yRot += -rad(60 * s);
		p.y += -.5F * w(s, 2, 0);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void head_0(PartDefinition head) {
		head.addOrReplaceChild("plume_2_l_r1", CubeListBuilder.create().texOffs(74, 30).mirror().addBox(-0.75F, -2.25F, -0.25F, 1.5F, 4.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(6.3751F, -7.0503F, -0.9873F, -2.145F, 0.8025F, -2.012F));
		head.addOrReplaceChild("plume_1_l_r1", CubeListBuilder.create().texOffs(62, 30).mirror().addBox(-1.0F, -2.5F, -0.25F, 2.0F, 5.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(7.4774F, -6.9274F, -1.4736F, -2.6997F, 0.4194F, -2.1659F));
		head.addOrReplaceChild("plume_0_l_r1", CubeListBuilder.create().texOffs(113, 12).mirror().addBox(-1.0F, -3.5F, -0.25F, 2.0F, 7.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(7.1828F, -8.4734F, -1.9653F, -2.9384F, 0.4544F, -2.6538F));
		head.addOrReplaceChild("med_1_l_r1", CubeListBuilder.create().texOffs(6, 32).mirror().addBox(-0.5F, -1.0F, -1.0F, 1.0F, 2.0F, 2.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(6, 32).addBox(-12.0F, -1.0F, -1.0F, 1.0F, 2.0F, 2.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(5.75F, -5.0F, -2.6F, -0.7854F, 0.0F, 0.0F));
		head.addOrReplaceChild("brow_d_l_r1", CubeListBuilder.create().texOffs(60, 31).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.85F, -5.35F, -5.95F, -3.1416F, 0.0F, -0.5404F));
		head.addOrReplaceChild("curl_b_l_r1", CubeListBuilder.create().texOffs(15, 32).mirror().addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(2.65F, -7.2F, -6.15F, -3.1416F, 0.0F, 3.0792F));
		head.addOrReplaceChild("curl_a_l_r1", CubeListBuilder.create().texOffs(12, 32).mirror().addBox(-0.5F, -1.0F, -0.25F, 1.0F, 2.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.25F, -6.5F, -6.2F, -3.1416F, 0.0F, -2.2265F));
		head.addOrReplaceChild("plume_2_r1", CubeListBuilder.create().texOffs(74, 30).addBox(-0.75F, -2.25F, -0.25F, 1.5F, 4.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.3751F, -7.0503F, -0.9873F, -2.145F, -0.8025F, 2.012F));
		head.addOrReplaceChild("plume_1_r1", CubeListBuilder.create().texOffs(62, 30).addBox(-1.0F, -2.5F, -0.25F, 2.0F, 5.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-7.4774F, -6.9274F, -1.4736F, -2.6997F, -0.4194F, 2.1659F));
		head.addOrReplaceChild("plume_0_r1", CubeListBuilder.create().texOffs(113, 12).addBox(-1.0F, -3.5F, -0.25F, 2.0F, 7.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-7.1828F, -8.4734F, -1.9653F, -2.9384F, -0.4544F, 2.6538F));
		head.addOrReplaceChild("brow_d_r1", CubeListBuilder.create().texOffs(60, 31).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.85F, -5.35F, -5.95F, -3.1416F, 0.0F, 0.5404F));
		head.addOrReplaceChild("curl_b_r1", CubeListBuilder.create().texOffs(15, 32).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.65F, -7.2F, -6.15F, -3.1416F, 0.0F, -3.0792F));
		head.addOrReplaceChild("curl_a_r1", CubeListBuilder.create().texOffs(12, 32).addBox(-0.5F, -1.0F, -0.25F, 1.0F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.25F, -6.5F, -6.2F, -3.1416F, 0.0F, 2.2265F));
		head.addOrReplaceChild("slope_l_r1", CubeListBuilder.create().texOffs(86, 12).mirror().addBox(-2.0F, -0.75F, -4.75F, 4.0F, 1.5F, 9.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.85F, -8.7F, 0.1F, 0.0F, 0.0F, 0.8029F));
		head.addOrReplaceChild("side_l_r1", CubeListBuilder.create().texOffs(0, 0).mirror().addBox(-0.55F, -0.5F, -5.25F, 1.0F, 8.0F, 10.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.8F, -5.0F, 0.0F, 0.0F, 0.0F, -0.0698F));
		head.addOrReplaceChild("slope_r1", CubeListBuilder.create().texOffs(86, 12).addBox(-2.0F, -0.75F, -4.75F, 4.0F, 1.5F, 9.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.85F, -8.7F, 0.1F, 0.0F, 0.0F, -0.8029F));
		head.addOrReplaceChild("side_r1", CubeListBuilder.create().texOffs(0, 0).addBox(-0.45F, -0.5F, -5.25F, 1.0F, 8.0F, 10.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.8F, -5.0F, 0.0F, 0.0F, 0.0F, 0.0698F));
	}
}
