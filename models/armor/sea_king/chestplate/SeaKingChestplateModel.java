import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 大海の海王シリーズ: chestplate。形は sea_king_chestplate.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SeaKingChestplateModel {
	private SeaKingChestplateModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(67, 94).addBox(-3.2F, 11.0F, -4.8F, 0.5F, 1.0F, 1.0F, new CubeDeformation(0.04F)) .texOffs(70, 91).addBox(-2.3F, 1.2F, -5.15F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(74, 91).addBox(-3.65F, 1.05F, -4.9F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.0F)) .texOffs(67, 94).mirror().addBox(2.7F, 11.0F, -4.8F, 0.5F, 1.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(70, 91).mirror().addBox(1.3F, 1.2F, -5.15F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(74, 91).mirror().addBox(2.65F, 1.05F, -4.9F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(0, 0).addBox(-4.0F, 0.0F, -2.0F, 8.0F, 12.0F, 4.0F, new CubeDeformation(0.27F)) .texOffs(62, 0).addBox(-4.75F, -0.4F, -4.25F, 9.5F, 2.0F, 8.5F, new CubeDeformation(0.06F)) .texOffs(120, 0).addBox(-0.75F, 1.4F, 3.05F, 1.5F, 9.0F, 1.5F, new CubeDeformation(0.06F)) .texOffs(38, 22).addBox(-5.25F, 10.1F, -4.25F, 10.5F, 1.0F, 8.5F, new CubeDeformation(0.0F)) .texOffs(51, 94).addBox(-0.5F, 12.1F, -5.3F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition heart = body.addOrReplaceChild("heart", CubeListBuilder.create().texOffs(14, 86).addBox(-1.75F, -0.65F, -1.25F, 3.5F, 2.5F, 2.5F, new CubeDeformation(0.04F)) .texOffs(111, 84).addBox(-1.25F, -1.15F, -1.25F, 2.5F, 3.5F, 2.5F, new CubeDeformation(0.06F)) .texOffs(63, 85).addBox(-1.25F, -0.65F, -1.75F, 2.5F, 2.5F, 3.5F, new CubeDeformation(0.0F)) .texOffs(111, 78).addBox(-1.5F, -0.9F, -1.5F, 3.0F, 3.0F, 3.0F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 6.4F, -4.3F));
		PartDefinition drops = body.addOrReplaceChild("drops", CubeListBuilder.create(), PartPose.offset(0.0F, 13.0F, 0.0F));
		PartDefinition bubbles = body.addOrReplaceChild("bubbles", CubeListBuilder.create(), PartPose.offset(0.0F, 7.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create().texOffs(24, 0).addBox(-3.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.25F)) .texOffs(40, 0).addBox(-4.4F, -3.05F, -3.5F, 4.0F, 4.5F, 7.0F, new CubeDeformation(0.06F)) .texOffs(104, 42).addBox(-2.05F, 2.3F, -4.25F, 2.5F, 1.0F, 8.5F, new CubeDeformation(0.04F)) .texOffs(36, 91).addBox(-2.45F, 1.85F, -4.95F, 2.0F, 2.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(48, 94).addBox(-1.95F, 2.35F, -5.3F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.02F)) .texOffs(83, 70).addBox(-3.0F, 6.55F, -2.0F, 4.0F, 3.5F, 4.0F, new CubeDeformation(0.5F)) .texOffs(63, 78).addBox(-4.0F, 6.1F, -3.0F, 6.0F, 1.0F, 6.0F, new CubeDeformation(0.06F)) .texOffs(0, 79).addBox(-4.0F, 9.55F, -3.0F, 6.0F, 0.5F, 6.0F, new CubeDeformation(0.02F)) .texOffs(99, 70).addBox(-5.5F, -8.9F, -3.0F, 3.0F, 1.5F, 6.0F, new CubeDeformation(0.06F)) .texOffs(0, 71).addBox(-7.2F, -9.0F, -3.25F, 2.0F, 1.5F, 6.5F, new CubeDeformation(0.0F)) .texOffs(99, 90).addBox(-3.1F, -7.5F, -2.75F, 1.0F, 2.0F, 1.5F, new CubeDeformation(0.02F)) .texOffs(82, 91).addBox(-2.9F, -7.5F, -0.45F, 1.0F, 1.5F, 1.5F, new CubeDeformation(0.04F)) .texOffs(104, 90).addBox(-3.2F, -7.5F, 1.6F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(63, 94).addBox(-4.7F, -7.5F, -3.4F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(75, 85).addBox(-9.2F, -4.65F, -3.05F, 1.5F, 1.5F, 4.5F, new CubeDeformation(0.04F)), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create().texOffs(24, 0).mirror().addBox(-1.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.26F)).mirror(false) .texOffs(40, 0).mirror().addBox(0.4F, -3.05F, -3.5F, 4.0F, 4.5F, 7.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(104, 42).mirror().addBox(-0.45F, 2.3F, -4.25F, 2.5F, 1.0F, 8.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(36, 91).mirror().addBox(0.45F, 1.85F, -4.95F, 2.0F, 2.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false) .texOffs(48, 94).mirror().addBox(0.95F, 2.35F, -5.3F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(83, 70).mirror().addBox(-1.0F, 6.55F, -2.0F, 4.0F, 3.5F, 4.0F, new CubeDeformation(0.51F)).mirror(false) .texOffs(63, 78).mirror().addBox(-2.0F, 6.1F, -3.0F, 6.0F, 1.0F, 6.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(0, 79).mirror().addBox(-2.0F, 9.55F, -3.0F, 6.0F, 0.5F, 6.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		body_0(body);
		heart_0(heart);
		drops_0(drops);
		bubbles_0(bubbles);
		right_arm_0(right_arm);
		left_arm_0(left_arm);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("body").getChild("heart");
		p.y += -.3F * w(s, 2, 0);
		p.xScale = p.yScale = p.zScale = 1 + .05F * w(s, 4, 0);
		p = root.getChild("body").getChild("drops");
		p.y += -.35F * w(s, 2, .3F);
		p = root.getChild("body").getChild("bubbles");
		p.y += -.6F * w(s, 1, 0);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("buckle_1_r1", CubeListBuilder.create().texOffs(0, 86).addBox(-1.75F, -0.5F, -1.75F, 3.5F, 1.0F, 3.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 10.8F, -4.9F, -1.5708F, 0.0F, -0.7854F));
		body.addOrReplaceChild("buckle_0_r1", CubeListBuilder.create().texOffs(87, 85).addBox(-1.75F, -0.5F, -1.75F, 3.5F, 1.0F, 3.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 10.8F, -4.9F, -1.5708F, 0.0F, 0.0F));
		body.addOrReplaceChild("belt_2_r1", CubeListBuilder.create().texOffs(0, 16).addBox(-4.5F, -0.5F, -5.0F, 9.0F, 1.0F, 10.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 10.6F, 0.0F, 0.0F, 1.0472F, 0.0F));
		body.addOrReplaceChild("belt_1_r1", CubeListBuilder.create().texOffs(76, 22).addBox(-5.0F, -0.5F, -4.5F, 10.0F, 1.0F, 9.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 10.6F, 0.0F, 0.0F, 0.5236F, 0.0F));
		body.addOrReplaceChild("rib_4_1_r1", CubeListBuilder.create().texOffs(0, 62).addBox(-4.0F, -0.5F, -4.0F, 8.0F, 1.0F, 8.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 9.4F, 0.0F, -0.2204F, 0.7732F, -0.1552F));
		body.addOrReplaceChild("rib_4_0_r1", CubeListBuilder.create().texOffs(51, 70).addBox(-4.5F, -0.5F, -3.5F, 9.0F, 1.0F, 7.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 9.4F, 0.0F, -0.1571F, 0.0F, 0.0F));
		body.addOrReplaceChild("rib_3_1_r1", CubeListBuilder.create().texOffs(70, 42).addBox(-4.25F, -0.5F, -4.25F, 8.5F, 1.0F, 8.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 7.8F, 0.0F, -0.2204F, 0.7732F, -0.1552F));
		body.addOrReplaceChild("rib_3_0_r1", CubeListBuilder.create().texOffs(76, 61).addBox(-4.75F, -0.5F, -3.75F, 9.5F, 1.0F, 7.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 7.8F, 0.0F, -0.1571F, 0.0F, 0.0F));
		body.addOrReplaceChild("rib_2_1_r1", CubeListBuilder.create().texOffs(0, 37).addBox(-4.5F, -0.5F, -4.5F, 9.0F, 1.0F, 9.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 6.1F, 0.0F, -0.2204F, 0.7732F, -0.1552F));
		body.addOrReplaceChild("rib_2_0_r1", CubeListBuilder.create().texOffs(78, 52).addBox(-5.0F, -0.5F, -4.0F, 10.0F, 1.0F, 8.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 6.1F, 0.0F, -0.1571F, 0.0F, 0.0F));
		body.addOrReplaceChild("rib_1_1_r1", CubeListBuilder.create().texOffs(72, 32).addBox(-4.5F, -0.5F, -4.5F, 9.0F, 1.0F, 9.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 4.4F, 0.0F, -0.2204F, 0.7732F, -0.1552F));
		body.addOrReplaceChild("rib_1_0_r1", CubeListBuilder.create().texOffs(42, 52).addBox(-5.0F, -0.5F, -4.0F, 10.0F, 1.0F, 8.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 4.4F, 0.0F, -0.1571F, 0.0F, 0.0F));
		body.addOrReplaceChild("rib_0_1_r1", CubeListBuilder.create().texOffs(36, 42).addBox(-4.25F, -0.5F, -4.25F, 8.5F, 1.0F, 8.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 2.7F, 0.0F, -0.2204F, 0.7732F, -0.1552F));
		body.addOrReplaceChild("rib_0_0_r1", CubeListBuilder.create().texOffs(42, 61).addBox(-4.75F, -0.5F, -3.75F, 9.5F, 1.0F, 7.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 2.7F, 0.0F, -0.1571F, 0.0F, 0.0F));
		body.addOrReplaceChild("bowl_1_r1", CubeListBuilder.create().texOffs(62, 11).addBox(-4.5F, -1.0F, -4.5F, 9.0F, 2.0F, 9.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 0.6F, 0.0F, 0.0F, 0.7854F, 0.0F));
		body.addOrReplaceChild("side_r_1_l_r1", CubeListBuilder.create().texOffs(42, 90).mirror().addBox(-1.5F, -0.5F, -1.5F, 3.0F, 1.0F, 3.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(5.5F, 10.6F, 0.0F, 0.0F, -0.7854F, -1.5708F));
		body.addOrReplaceChild("side_r_0_l_r1", CubeListBuilder.create().texOffs(42, 86).mirror().addBox(-1.5F, -0.5F, -1.5F, 3.0F, 1.0F, 3.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.5F, 10.6F, 0.0F, 0.0F, 0.0F, -1.5708F));
		body.addOrReplaceChild("neck_co_t1_l_r1", CubeListBuilder.create().texOffs(95, 90).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.6F, -3.7F, 6.9F, -0.0938F, 0.0F, 0.852F));
		body.addOrReplaceChild("neck_co_t0_l_r1", CubeListBuilder.create().texOffs(91, 90).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(2.2F, -1.3F, 6.6F, -0.1646F, 0.0F, -0.7266F));
		body.addOrReplaceChild("neck_co_2_l_r1", CubeListBuilder.create().texOffs(40, 94).mirror().addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.6F, -4.1F, 6.9F, -0.0892F, 0.0F, -0.1799F));
		body.addOrReplaceChild("neck_co_1_l_r1", CubeListBuilder.create().texOffs(87, 90).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.4F, -1.7F, 6.6F, -0.146F, 0.0F, 0.2985F));
		body.addOrReplaceChild("neck_co_0_l_r1", CubeListBuilder.create().texOffs(107, 85).mirror().addBox(-0.5F, -2.0F, -0.5F, 1.0F, 4.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(2.8F, 1.0F, 5.5F, -0.5668F, 0.0F, 0.1419F));
		body.addOrReplaceChild("side_r_1_r1", CubeListBuilder.create().texOffs(42, 90).addBox(-1.5F, -0.5F, -1.5F, 3.0F, 1.0F, 3.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-5.5F, 10.6F, 0.0F, 0.0F, 0.7854F, 1.5708F));
		body.addOrReplaceChild("side_r_0_r1", CubeListBuilder.create().texOffs(42, 86).addBox(-1.5F, -0.5F, -1.5F, 3.0F, 1.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.5F, 10.6F, 0.0F, 0.0F, 0.0F, 1.5708F));
		body.addOrReplaceChild("neck_co_t1_r1", CubeListBuilder.create().texOffs(95, 90).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.6F, -3.7F, 6.9F, -0.0938F, 0.0F, -0.852F));
		body.addOrReplaceChild("neck_co_t0_r1", CubeListBuilder.create().texOffs(91, 90).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.2F, -1.3F, 6.6F, -0.1646F, 0.0F, 0.7266F));
		body.addOrReplaceChild("neck_co_2_r1", CubeListBuilder.create().texOffs(40, 94).addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.6F, -4.1F, 6.9F, -0.0892F, 0.0F, 0.1799F));
		body.addOrReplaceChild("neck_co_1_r1", CubeListBuilder.create().texOffs(87, 90).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.4F, -1.7F, 6.6F, -0.146F, 0.0F, -0.2985F));
		body.addOrReplaceChild("neck_co_0_r1", CubeListBuilder.create().texOffs(107, 85).addBox(-0.5F, -2.0F, -0.5F, 1.0F, 4.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.8F, 1.0F, 5.5F, -0.5668F, 0.0F, -0.1419F));
	}

	private static void heart_0(PartDefinition heart) {
		heart.addOrReplaceChild("heart_2_r1", CubeListBuilder.create().texOffs(78, 91).addBox(-0.5F, -3.4F, -0.5F, 1.0F, 1.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(54, 86).addBox(-1.0F, -2.1F, -1.0F, 2.0F, 1.5F, 2.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, -0.7854F, 0.0F));
	}

	private static void drops_0(PartDefinition drops) {
		drops.addOrReplaceChild("drop_4_90_r1", CubeListBuilder.create().texOffs(66, 91).addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(2.4F, 0.8F, 4.8F, 0.0F, -2.3562F, 0.0F));
		drops.addOrReplaceChild("drop_4_0_r1", CubeListBuilder.create().texOffs(66, 91).addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(2.4F, 0.8F, 4.8F, 0.0F, -0.7854F, 0.0F));
		drops.addOrReplaceChild("drop_3_90_r1", CubeListBuilder.create().texOffs(66, 91).addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.4F, 0.8F, 4.8F, 0.0F, -2.3562F, 0.0F));
		drops.addOrReplaceChild("drop_3_0_r1", CubeListBuilder.create().texOffs(66, 91).addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-2.4F, 0.8F, 4.8F, 0.0F, -0.7854F, 0.0F));
		drops.addOrReplaceChild("drop_2_90_r1", CubeListBuilder.create().texOffs(66, 91).addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(3.0F, 0.6F, -4.7F, 0.0F, -2.3562F, 0.0F));
		drops.addOrReplaceChild("drop_2_0_r1", CubeListBuilder.create().texOffs(66, 91).addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(3.0F, 0.6F, -4.7F, 0.0F, -0.7854F, 0.0F));
		drops.addOrReplaceChild("drop_1_90_r1", CubeListBuilder.create().texOffs(66, 91).addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.0F, 0.6F, -4.7F, 0.0F, -2.3562F, 0.0F));
		drops.addOrReplaceChild("drop_1_0_r1", CubeListBuilder.create().texOffs(66, 91).addBox(-0.75F, -1.25F, -0.1F, 1.5F, 2.5F, 0.2F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.0F, 0.6F, -4.7F, 0.0F, -0.7854F, 0.0F));
		drops.addOrReplaceChild("drop_0_90_r1", CubeListBuilder.create().texOffs(121, 89).addBox(-1.0F, -1.5F, -0.1F, 2.0F, 3.0F, 0.2F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 1.7F, -5.2F, 0.0F, -2.3562F, 0.0F));
		drops.addOrReplaceChild("drop_0_0_r1", CubeListBuilder.create().texOffs(121, 89).addBox(-1.0F, -1.5F, -0.1F, 2.0F, 3.0F, 0.2F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 1.7F, -5.2F, 0.0F, -0.7854F, 0.0F));
	}

	private static void bubbles_0(PartDefinition bubbles) {
		bubbles.addOrReplaceChild("bub_4_r1", CubeListBuilder.create().texOffs(72, 94).addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(2.2F, -2.6F, 5.4F, -0.6109F, -0.7854F, 0.0F));
		bubbles.addOrReplaceChild("bub_3_r1", CubeListBuilder.create().texOffs(59, 94).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.8F, 0.0F, 5.2F, -0.6109F, -0.7854F, 0.0F));
		bubbles.addOrReplaceChild("bub_2_r1", CubeListBuilder.create().texOffs(59, 94).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(2.4F, -4.6F, -5.8F, -0.6109F, -0.7854F, 0.0F));
		bubbles.addOrReplaceChild("bub_1_r1", CubeListBuilder.create().texOffs(72, 94).addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(1.2F, 2.0F, -5.6F, -0.6109F, -0.7854F, 0.0F));
		bubbles.addOrReplaceChild("bub_0_r1", CubeListBuilder.create().texOffs(55, 94).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-1.6F, 2.4F, -5.4F, -0.6109F, -0.7854F, 0.0F));
	}

	private static void right_arm_0(PartDefinition right_arm) {
		right_arm.addOrReplaceChild("wbub_1_r1", CubeListBuilder.create().texOffs(59, 94).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.8F, -5.4F, -3.6F, -0.6109F, -0.7854F, 0.0F));
		right_arm.addOrReplaceChild("wbub_0_r1", CubeListBuilder.create().texOffs(55, 94).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-8.6F, -0.8F, -3.0F, -0.6109F, -0.7854F, 0.0F));
		right_arm.addOrReplaceChild("wave_s0_r1", CubeListBuilder.create().texOffs(51, 78).addBox(-0.75F, -1.75F, -2.25F, 1.5F, 3.5F, 4.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-7.4F, -2.8F, -0.7F, 0.0779F, 0.0F, -0.8961F));
		right_arm.addOrReplaceChild("wave_3_r1", CubeListBuilder.create().texOffs(17, 71).addBox(-0.75F, -1.5F, -2.5F, 1.5F, 3.0F, 5.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-5.7F, -8.0F, 0.0F, 0.0F, 0.0F, 1.1526F));
		right_arm.addOrReplaceChild("wave_2_r1", CubeListBuilder.create().texOffs(110, 61).addBox(-1.0F, -1.5F, -2.75F, 2.0F, 3.0F, 5.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-6.95F, -6.6F, 0.0F, 0.0F, 0.0F, 0.3367F));
		right_arm.addOrReplaceChild("wave_1_r1", CubeListBuilder.create().texOffs(26, 52).addBox(-1.0F, -1.75F, -3.0F, 2.0F, 3.5F, 6.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.85F, -4.5F, 0.0F, 0.0F, 0.0F, -0.3883F));
		right_arm.addOrReplaceChild("wave_0_r1", CubeListBuilder.create().texOffs(98, 11).addBox(-1.25F, -2.0F, -3.25F, 2.5F, 4.0F, 6.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-5.3F, -2.5F, 0.0F, 0.0F, 0.0F, -0.8851F));
		right_arm.addOrReplaceChild("cuff_d_1_r1", CubeListBuilder.create().texOffs(24, 79).addBox(-3.0F, -0.25F, -3.0F, 6.0F, 0.5F, 6.0F, new CubeDeformation(0.04F)) .texOffs(87, 78).addBox(-3.0F, -3.7F, -3.0F, 6.0F, 1.0F, 6.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.0F, 9.8F, 0.0F, 0.0F, 0.7854F, 0.0F));
		right_arm.addOrReplaceChild("trim_o_r1", CubeListBuilder.create().texOffs(0, 47).addBox(-3.05F, -0.4F, -4.25F, 4.5F, 1.0F, 8.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.0F, 3.6F, 0.0F, 0.0F, 0.0F, -0.1745F));
		right_arm.addOrReplaceChild("plate_l_r1", CubeListBuilder.create().texOffs(32, 70).addBox(-1.9F, -0.5F, -3.25F, 3.0F, 2.5F, 6.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.0F, 4.0F, 0.0F, 0.0F, 0.0F, -0.1745F));
		right_arm.addOrReplaceChild("plate_u_r1", CubeListBuilder.create().texOffs(98, 0).addBox(-2.15F, -1.3F, -3.75F, 3.5F, 3.0F, 7.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.0F, 2.0F, 0.0F, 0.0F, 0.0F, -0.1745F));
		right_arm.addOrReplaceChild("arch_1_r1", CubeListBuilder.create().texOffs(36, 32).addBox(-4.5F, -0.5F, -4.5F, 9.0F, 1.0F, 9.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.9F, -0.2F, 0.0F, 0.0F, 0.7854F, 1.5708F));
		right_arm.addOrReplaceChild("arch_0_r1", CubeListBuilder.create().texOffs(0, 27).addBox(-4.5F, -0.5F, -4.5F, 9.0F, 1.0F, 9.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-0.9F, -0.2F, 0.0F, 0.0F, 0.0F, 1.5708F));
	}

	private static void left_arm_0(PartDefinition left_arm) {
		left_arm.addOrReplaceChild("sbub_2_r1", CubeListBuilder.create().texOffs(72, 94).addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(10.0F, -8.6F, -0.6F, -0.6109F, -0.7854F, 0.0F));
		left_arm.addOrReplaceChild("sbub_1_r1", CubeListBuilder.create().texOffs(59, 94).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(4.0F, -6.6F, -3.4F, -0.6109F, -0.7854F, 0.0F));
		left_arm.addOrReplaceChild("sbub_0_r1", CubeListBuilder.create().texOffs(55, 94).addBox(-0.5F, -0.5F, -0.5F, 1.0F, 1.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(9.6F, -5.4F, -2.0F, -0.6109F, -0.7854F, 0.0F));
		left_arm.addOrReplaceChild("arm_cb_t1_r1", CubeListBuilder.create().texOffs(36, 94).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(7.7F, -5.25F, 3.1F, -0.1092F, 0.0F, 1.7359F));
		left_arm.addOrReplaceChild("arm_cb_t0_r1", CubeListBuilder.create().texOffs(32, 91).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(4.4F, -5.4F, 2.95F, -0.1384F, 0.0F, -0.3805F));
		left_arm.addOrReplaceChild("arm_cb_2_r1", CubeListBuilder.create().texOffs(46, 94).addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(7.2F, -6.3F, 3.0F, 0.0F, 0.0F, 0.4182F));
		left_arm.addOrReplaceChild("arm_cb_1_r1", CubeListBuilder.create().texOffs(28, 91).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(5.8F, -4.9F, 2.9F, -0.0892F, 0.0F, 1.1071F));
		left_arm.addOrReplaceChild("arm_cb_0_r1", CubeListBuilder.create().texOffs(24, 91).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(4.1F, -3.4F, 2.4F, -0.3167F, 0.0F, 0.6107F));
		left_arm.addOrReplaceChild("arm_co_t3_r1", CubeListBuilder.create().texOffs(20, 91).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(7.8F, -2.9F, -4.6F, 0.0F, 0.0F, 0.1799F));
		left_arm.addOrReplaceChild("arm_co_t2_r1", CubeListBuilder.create().texOffs(16, 91).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(5.9F, -1.6F, -5.2F, 0.0F, 0.0F, 0.0831F));
		left_arm.addOrReplaceChild("arm_co_t1_r1", CubeListBuilder.create().texOffs(12, 91).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(6.3F, 0.6F, -5.3F, 0.0892F, 0.0F, 2.6779F));
		left_arm.addOrReplaceChild("arm_co_t0_r1", CubeListBuilder.create().texOffs(8, 91).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(3.4F, -1.0F, -5.6F, 0.1629F, 0.0F, -0.1651F));
		left_arm.addOrReplaceChild("arm_co_3_r1", CubeListBuilder.create().texOffs(4, 91).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(8.5F, -1.9F, -4.4F, -0.2174F, 0.0F, 1.4601F));
		left_arm.addOrReplaceChild("arm_co_2_r1", CubeListBuilder.create().texOffs(0, 91).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(6.7F, -1.1F, -4.9F, -0.2573F, 0.0F, 0.9098F));
		left_arm.addOrReplaceChild("arm_co_1_r1", CubeListBuilder.create().texOffs(116, 90).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(4.7F, -0.1F, -5.3F, -0.0875F, 0.0F, 1.3045F));
		left_arm.addOrReplaceChild("arm_co_0_r1", CubeListBuilder.create().texOffs(101, 85).addBox(-0.75F, -1.75F, -0.75F, 1.5F, 3.5F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(2.6F, 1.1F, -5.0F, 0.289F, 0.0F, 0.838F));
		left_arm.addOrReplaceChild("spear_g_r1", CubeListBuilder.create().texOffs(54, 90).addBox(-0.75F, -0.75F, -1.0F, 1.5F, 1.5F, 2.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(5.955F, -7.0113F, -2.2494F, 3.0696F, -0.0718F, 2.9138F));
		left_arm.addOrReplaceChild("spear_l2_r1", CubeListBuilder.create().texOffs(44, 94).addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(6.3832F, -13.3383F, -2.8208F, 3.0447F, -0.0306F, -2.8917F));
		left_arm.addOrReplaceChild("spear_l1_r1", CubeListBuilder.create().texOffs(38, 86).addBox(-0.5F, -1.75F, -0.5001F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(5.1606F, -11.0248F, -2.5545F, 3.0408F, 0.0135F, -2.4541F));
		left_arm.addOrReplaceChild("spear_l0_r1", CubeListBuilder.create().texOffs(34, 86).addBox(-0.5F, -2.0F, -0.5F, 1.0F, 4.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(5.1677F, -8.588F, -2.3437F, 3.0923F, -0.0889F, 2.6334F));
		left_arm.addOrReplaceChild("spear_r2_r1", CubeListBuilder.create().texOffs(42, 94).addBox(-0.25F, -1.2499F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(11.4316F, -10.2082F, -2.8208F, 3.0447F, 0.0306F, -2.2815F));
		left_arm.addOrReplaceChild("spear_r1_r1", CubeListBuilder.create().texOffs(30, 86).addBox(-0.5F, -1.75F, -0.5001F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(9.9031F, -8.0845F, -2.5545F, 3.0408F, -0.0135F, -2.7191F));
		left_arm.addOrReplaceChild("spear_r0_r1", CubeListBuilder.create().texOffs(26, 86).addBox(-0.5F, -2.0F, -0.5F, 1.0F, 4.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(7.7174F, -7.0072F, -2.3437F, 3.0923F, 0.0889F, -1.5234F));
		left_arm.addOrReplaceChild("spear_p_r1", CubeListBuilder.create().texOffs(70, 94).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(9.7294F, -13.099F, -2.9799F, 3.04F, 0.0F, -2.5866F));
		left_arm.addOrReplaceChild("spear_h_r1", CubeListBuilder.create().texOffs(61, 91).addBox(-1.0F, -1.0F, -0.25F, 2.0F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(9.0584F, -12.0168F, -2.85F, 3.0696F, -0.0718F, 2.9138F));
		left_arm.addOrReplaceChild("spear_c_r1", CubeListBuilder.create().texOffs(117, 70).addBox(-0.5F, -3.25F, -0.5F, 1.0F, 6.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(7.3599F, -9.2773F, -2.5213F, 3.04F, 0.0F, -2.5866F));
		left_arm.addOrReplaceChild("shaft_t1_r1", CubeListBuilder.create().texOffs(124, 93).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(6.0066F, -5.5203F, -2.2464F, 0.2136F, 0.0F, 1.3521F));
		left_arm.addOrReplaceChild("shaft_t0_r1", CubeListBuilder.create().texOffs(120, 93).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(2.9581F, -4.3292F, -2.0435F, 0.2136F, 0.0F, -0.7086F));
		left_arm.addOrReplaceChild("shaft_2_r1", CubeListBuilder.create().texOffs(112, 90).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(5.5308F, -6.1658F, -2.1479F, 0.1068F, 0.0F, 0.465F));
		left_arm.addOrReplaceChild("shaft_1_r1", CubeListBuilder.create().texOffs(108, 90).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(4.3323F, -4.4748F, -1.945F, 0.0883F, 0.0F, 0.7414F));
		left_arm.addOrReplaceChild("shaft_0_r1", CubeListBuilder.create().texOffs(121, 84).addBox(-0.75F, -1.5F, -0.7501F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(3.0791F, -2.6146F, -1.7217F, 0.1081F, 0.0F, 0.4411F));
		left_arm.addOrReplaceChild("cuff_d_1_l_r1", CubeListBuilder.create().texOffs(24, 79).mirror().addBox(-3.0F, -0.25F, -3.0F, 6.0F, 0.5F, 6.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(87, 78).mirror().addBox(-3.0F, -3.7F, -3.0F, 6.0F, 1.0F, 6.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.0F, 9.8F, 0.0F, 0.0F, -0.7854F, 0.0F));
		left_arm.addOrReplaceChild("trim_o_l_r1", CubeListBuilder.create().texOffs(0, 47).mirror().addBox(-1.45F, -0.4F, -4.25F, 4.5F, 1.0F, 8.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.0F, 3.6F, 0.0F, 0.0F, 0.0F, 0.1745F));
		left_arm.addOrReplaceChild("plate_l_l_r1", CubeListBuilder.create().texOffs(32, 70).mirror().addBox(-1.1F, -0.5F, -3.25F, 3.0F, 2.5F, 6.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.0F, 4.0F, 0.0F, 0.0F, 0.0F, 0.1745F));
		left_arm.addOrReplaceChild("plate_u_l_r1", CubeListBuilder.create().texOffs(98, 0).mirror().addBox(-1.35F, -1.3F, -3.75F, 3.5F, 3.0F, 7.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.0F, 2.0F, 0.0F, 0.0F, 0.0F, 0.1745F));
		left_arm.addOrReplaceChild("arch_1_l_r1", CubeListBuilder.create().texOffs(36, 32).mirror().addBox(-4.5F, -0.5F, -4.5F, 9.0F, 1.0F, 9.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(0.9F, -0.2F, 0.0F, 0.0F, -0.7854F, -1.5708F));
		left_arm.addOrReplaceChild("arch_0_l_r1", CubeListBuilder.create().texOffs(0, 27).mirror().addBox(-4.5F, -0.5F, -4.5F, 9.0F, 1.0F, 9.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(0.9F, -0.2F, 0.0F, 0.0F, 0.0F, -1.5708F));
	}
}
