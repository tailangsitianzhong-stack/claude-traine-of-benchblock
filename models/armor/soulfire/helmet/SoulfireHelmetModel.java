import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 魂火シリーズ: helmet。形は soulfire_helmet.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SoulfireHelmetModel {
	private SoulfireHelmetModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create().texOffs(0, 20).addBox(-5.25F, -7.45F, -5.15F, 10.5F, 2.5F, 10.5F, new CubeDeformation(0.0F)) .texOffs(42, 32).addBox(-4.75F, -8.65F, -4.9F, 9.5F, 1.5F, 10.0F, new CubeDeformation(0.02F)) .texOffs(0, 44).addBox(-3.5F, -9.5F, -4.5F, 7.0F, 1.0F, 9.0F, new CubeDeformation(0.04F)) .texOffs(32, 44).addBox(-2.5F, -10.45F, -3.65F, 5.0F, 1.0F, 7.5F, new CubeDeformation(0.06F)) .texOffs(104, 47).addBox(-4.5F, -5.15F, 4.6F, 9.0F, 6.5F, 1.0F, new CubeDeformation(0.0F)) .texOffs(81, 38).addBox(-5.5F, -6.5F, -5.75F, 11.0F, 9.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(44, 18).addBox(-5.75F, -7.5F, -6.05F, 11.5F, 2.0F, 12.0F, new CubeDeformation(0.04F)) .texOffs(24, 60).addBox(-5.75F, -10.2F, -6.0F, 11.5F, 3.0F, 0.5F, new CubeDeformation(0.06F)) .texOffs(89, 61).addBox(-5.75F, -10.2F, 5.4F, 11.5F, 3.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(91, 0).addBox(-5.8F, -10.2F, -5.5F, 0.5F, 3.0F, 11.0F, new CubeDeformation(0.02F)) .texOffs(91, 0).mirror().addBox(5.3F, -10.2F, -5.5F, 0.5F, 3.0F, 11.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(57, 52).addBox(-1.75F, -11.35F, -6.55F, 3.5F, 7.0F, 0.5F, new CubeDeformation(0.06F)) .texOffs(48, 53).addBox(-1.0F, -8.95F, -6.9F, 2.0F, 3.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(48, 57).addBox(-1.0F, -9.5F, -6.3F, 2.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition flame = head.addOrReplaceChild("flame", CubeListBuilder.create().texOffs(57, 44).addBox(-5.5F, -7.7F, -4.15F, 11.0F, 7.5F, 0.5F, new CubeDeformation(0.04F)) .texOffs(104, 38).addBox(-5.5F, -8.2F, 3.75F, 11.0F, 8.0F, 0.5F, new CubeDeformation(0.06F)) .texOffs(91, 27).addBox(-5.0F, -11.7F, -0.45F, 10.0F, 10.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, -7.4F, 0.0F));
		PartDefinition flame_b = head.addOrReplaceChild("flame_b", CubeListBuilder.create().texOffs(44, 0).addBox(-4.55F, -7.7F, -5.25F, 0.5F, 7.5F, 10.5F, new CubeDeformation(0.02F)) .texOffs(66, 0).addBox(4.05F, -7.2F, -5.25F, 0.5F, 7.0F, 10.5F, new CubeDeformation(0.04F)) .texOffs(0, 0).addBox(-0.45F, -10.7F, -5.0F, 0.5F, 9.5F, 10.0F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, -7.4F, 0.0F));
		PartDefinition motes = head.addOrReplaceChild("motes", CubeListBuilder.create().texOffs(54, 58).addBox(-3.85F, -0.85F, -2.65F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(54, 59).addBox(4.15F, 0.75F, -3.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(54, 60).addBox(1.15F, -4.65F, 1.35F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(56, 60).addBox(-5.05F, 1.95F, 3.35F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(58, 60).addBox(5.15F, -1.85F, 2.35F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, -14.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(91, 14).addBox(-5.75F, -0.15F, -4.45F, 1.5F, 3.5F, 9.0F, new CubeDeformation(0.04F)) .texOffs(91, 14).mirror().addBox(4.25F, -0.15F, -4.45F, 1.5F, 3.5F, 9.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(0, 54).addBox(-5.5F, -0.5F, 3.35F, 11.0F, 3.5F, 2.0F, new CubeDeformation(0.0F)) .texOffs(0, 60).addBox(-5.25F, -0.05F, -5.55F, 10.5F, 3.5F, 1.5F, new CubeDeformation(0.02F)) .texOffs(97, 55).addBox(-5.5F, 0.2F, -6.175F, 11.0F, 4.0F, 2.0F, new CubeDeformation(0.04F)) .texOffs(65, 56).addBox(-5.25F, 1.5F, -5.875F, 10.5F, 4.0F, 1.5F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition scarf_tail = body.addOrReplaceChild("scarf_tail", CubeListBuilder.create().texOffs(97, 48).addBox(-1.6F, -0.5F, -1.0F, 3.0F, 6.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(124, 47).addBox(0.6F, 0.7F, -0.6F, 1.5F, 6.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(123, 58).addBox(-0.75F, 0.2F, -1.45F, 1.5F, 2.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(54, 56).addBox(-0.5F, 0.7F, -1.8F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(-4.0F, 2.2F, -5.4F));
		PartDefinition scarf_end = body.addOrReplaceChild("scarf_end", CubeListBuilder.create().texOffs(80, 48).addBox(-2.4F, -0.45F, 0.2F, 8.0F, 7.5F, 0.5F, new CubeDeformation(0.04F)) .texOffs(32, 53).addBox(-4.55F, -0.6F, 0.7F, 7.5F, 6.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, 1.6F, 5.0F));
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
		p = root.getChild("head").getChild("flame");
		p.zRot += rad(3 * w(s, 3, 0));
		p.xScale = p.yScale = p.zScale = 1 + .07F * w(s, 6, 0) + .04F * w(s, 12, .1F);
		p = root.getChild("head").getChild("flame_b");
		p.xScale = p.yScale = p.zScale = 1 + .07F * w(s, 6, .5F) + .04F * w(s, 12, .1F);
		p = root.getChild("head").getChild("motes");
		p.yRot += -rad(60 * s);
		p.y += -.8F * w(s, 2, 0);
		p = root.getChild("body").getChild("scarf_tail");
		p.xRot += -rad(2 + 2 * w(s, 2, 0));
		p.zRot += rad(2 * w(s, 1, 0));
		p = root.getChild("body").getChild("scarf_end");
		p.xRot += rad(3 - 3 * w(s, 2, .2F));
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void head_0(PartDefinition head) {
		head.addOrReplaceChild("corner_t_l_r1", CubeListBuilder.create().texOffs(54, 53).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(5.925F, -9.5F, -6.125F, 3.0587F, 0.0F, -3.0585F));
		head.addOrReplaceChild("corner_l_r1", CubeListBuilder.create().texOffs(124, 54).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(5.775F, -7.45F, -5.975F, 3.0614F, 0.0F, -3.0611F));
		head.addOrReplaceChild("corner_t_r1", CubeListBuilder.create().texOffs(54, 53).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-5.925F, -9.5F, -6.125F, 3.0587F, 0.0F, 3.0585F));
		head.addOrReplaceChild("corner_r1", CubeListBuilder.create().texOffs(124, 54).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-5.775F, -7.45F, -5.975F, 3.0614F, 0.0F, 3.0611F));
		head.addOrReplaceChild("slope_l_r1", CubeListBuilder.create().texOffs(0, 33).mirror().addBox(-2.0F, -0.75F, -4.75F, 4.0F, 1.5F, 9.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.85F, -8.7F, 0.1F, 0.0F, 0.0F, 0.8029F));
		head.addOrReplaceChild("side_l_r1", CubeListBuilder.create().texOffs(21, 0).mirror().addBox(-0.55F, -0.5F, -5.25F, 1.0F, 8.0F, 10.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.8F, -5.0F, 0.0F, 0.0F, 0.0F, -0.0698F));
		head.addOrReplaceChild("slope_r1", CubeListBuilder.create().texOffs(0, 33).addBox(-2.0F, -0.75F, -4.75F, 4.0F, 1.5F, 9.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.85F, -8.7F, 0.1F, 0.0F, 0.0F, -0.8029F));
		head.addOrReplaceChild("side_r1", CubeListBuilder.create().texOffs(21, 0).addBox(-0.45F, -0.5F, -5.25F, 1.0F, 8.0F, 10.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.8F, -5.0F, 0.0F, 0.0F, 0.0F, 0.0698F));
	}
}
