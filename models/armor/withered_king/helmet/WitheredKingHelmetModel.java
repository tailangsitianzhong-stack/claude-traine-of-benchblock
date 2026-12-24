import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 枯王シリーズ: helmet。形は withered_king_helmet.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class WitheredKingHelmetModel {
	private WitheredKingHelmetModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create().texOffs(24, 0).addBox(-5.3F, -5.5F, -4.8F, 1.0F, 7.0F, 9.5F, new CubeDeformation(0.04F)) .texOffs(122, 42).addBox(-5.45F, -4.2F, -5.3F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(0, 0).addBox(-6.2F, -12.85F, -5.65F, 0.5F, 7.5F, 11.5F, new CubeDeformation(0.04F)) .texOffs(24, 0).mirror().addBox(4.3F, -5.5F, -4.8F, 1.0F, 7.0F, 9.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(122, 42).mirror().addBox(4.45F, -4.2F, -5.3F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(0, 0).mirror().addBox(5.7F, -12.85F, -5.65F, 0.5F, 7.5F, 11.5F, new CubeDeformation(0.05F)).mirror(false) .texOffs(45, 0).addBox(5.7F, -6.05F, -5.6F, 0.5F, 8.5F, 7.0F, new CubeDeformation(0.0F)) .texOffs(60, 14).addBox(-5.25F, -7.15F, -4.9F, 10.5F, 2.5F, 10.0F, new CubeDeformation(0.04F)) .texOffs(53, 27).addBox(-4.5F, -8.55F, -4.4F, 9.0F, 1.5F, 9.0F, new CubeDeformation(0.06F)) .texOffs(0, 29).addBox(-3.5F, -9.5F, -3.4F, 7.0F, 1.0F, 7.0F, new CubeDeformation(0.0F)) .texOffs(101, 14).addBox(-1.0F, -10.05F, -4.9F, 2.0F, 3.0F, 10.0F, new CubeDeformation(0.02F)) .texOffs(89, 27).addBox(-4.5F, -5.45F, 4.6F, 9.0F, 6.5F, 1.0F, new CubeDeformation(0.04F)) .texOffs(99, 42).addBox(-4.5F, -4.5F, -4.95F, 9.0F, 3.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(60, 0).addBox(-5.75F, -7.1F, -5.7F, 11.5F, 2.0F, 11.5F, new CubeDeformation(0.02F)) .texOffs(89, 35).addBox(-6.25F, -11.5F, -6.4F, 12.5F, 6.0F, 0.5F, new CubeDeformation(0.04F)) .texOffs(28, 29).addBox(-5.75F, -11.5F, 5.7F, 11.5F, 6.0F, 0.5F, new CubeDeformation(0.06F)) .texOffs(45, 16).addBox(-1.75F, -14.9F, -7.0F, 3.5F, 11.0F, 0.5F, new CubeDeformation(0.0F)) .texOffs(37, 36).addBox(-0.75F, -10.55F, -6.55F, 1.5F, 5.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(24, 17).addBox(-5.8F, 0.4F, -4.4F, 1.5F, 3.0F, 9.0F, new CubeDeformation(0.06F)) .texOffs(24, 17).mirror().addBox(4.3F, 0.4F, -4.4F, 1.5F, 3.0F, 9.0F, new CubeDeformation(0.07F)).mirror(false) .texOffs(109, 27).addBox(1.7F, -0.15F, -6.35F, 6.0F, 7.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(28, 36).addBox(-6.6F, 0.85F, -6.25F, 4.0F, 6.5F, 0.5F, new CubeDeformation(0.02F)) .texOffs(42, 38).addBox(-4.75F, 0.15F, -4.85F, 9.5F, 4.5F, 1.0F, new CubeDeformation(0.04F)) .texOffs(0, 37).addBox(-5.5F, 0.2F, 3.65F, 11.0F, 4.0F, 1.5F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		head_0(head);
		body_0(body);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void head_0(PartDefinition head) {
		head.addOrReplaceChild("back_g_r1", CubeListBuilder.create().texOffs(75, 42).addBox(-4.5F, -0.1F, -0.3F, 9.0F, 4.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, -0.4F, 5.4F, 0.2793F, 0.0F, 0.0F));
		head.addOrReplaceChild("root_3_r1", CubeListBuilder.create().texOffs(25, 37).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(4.75F, 1.3F, -5.65F, 0.1629F, 0.0F, -2.9764F));
		head.addOrReplaceChild("root_2_r1", CubeListBuilder.create().texOffs(25, 37).addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(5.25F, -0.5F, -5.25F, 0.2533F, 0.0F, -2.7707F));
		head.addOrReplaceChild("root_1_r1", CubeListBuilder.create().texOffs(118, 42).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(5.65F, -2.5F, -5.0F, 0.0F, 0.0F, -3.0962F));
		head.addOrReplaceChild("root_0_r1", CubeListBuilder.create().texOffs(118, 42).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(5.3F, -4.7F, -5.45F, -0.367F, 0.0F, 2.7928F));
		head.addOrReplaceChild("corner_b_1_l_r1", CubeListBuilder.create().texOffs(25, 37).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(25, 37).addBox(-12.65F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(6.2F, -9.1F, 6.1F, -0.1107F, 0.0F, 0.0F));
		head.addOrReplaceChild("corner_b_0_l_r1", CubeListBuilder.create().texOffs(118, 42).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.95F, -7.0F, 5.8F, -0.1617F, 0.0F, 0.2054F));
		head.addOrReplaceChild("corner_2_l_r1", CubeListBuilder.create().texOffs(25, 37).mirror().addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(6.1F, -11.4F, -6.1F, 0.0F, 0.0F, -0.0997F));
		head.addOrReplaceChild("corner_1_l_r1", CubeListBuilder.create().texOffs(118, 42).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(6.15F, -9.4F, -6.05F, 0.0499F, 0.0F, 0.05F));
		head.addOrReplaceChild("corner_0_l_r1", CubeListBuilder.create().texOffs(118, 42).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(5.85F, -7.1F, -5.85F, 0.1128F, 0.0F, 0.19F));
		head.addOrReplaceChild("neck_g_l_r1", CubeListBuilder.create().texOffs(0, 19).mirror().addBox(-0.4F, -0.1F, -1.7F, 1.0F, 5.0F, 5.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.0F, -1.6F, 2.0F, 0.0F, 0.0F, -0.2443F));
		head.addOrReplaceChild("brow_l_r1", CubeListBuilder.create().texOffs(63, 38).mirror().addBox(-2.5F, -2.1F, -0.5F, 5.0F, 4.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false) .texOffs(115, 35).mirror().addBox(-2.5F, 1.55F, -0.5F, 5.0F, 5.5F, 1.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(2.35F, -3.9F, -5.75F, 0.0F, -0.3491F, 0.0F));
		head.addOrReplaceChild("corner_b_0_r1", CubeListBuilder.create().texOffs(118, 42).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.95F, -7.0F, 5.8F, -0.1617F, 0.0F, -0.2054F));
		head.addOrReplaceChild("corner_2_r1", CubeListBuilder.create().texOffs(25, 37).addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-6.1F, -11.4F, -6.1F, 0.0F, 0.0F, 0.0997F));
		head.addOrReplaceChild("corner_1_r1", CubeListBuilder.create().texOffs(118, 42).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-6.15F, -9.4F, -6.05F, 0.0499F, 0.0F, -0.05F));
		head.addOrReplaceChild("corner_0_r1", CubeListBuilder.create().texOffs(118, 42).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-5.85F, -7.1F, -5.85F, 0.1128F, 0.0F, -0.19F));
		head.addOrReplaceChild("neck_g_r1", CubeListBuilder.create().texOffs(0, 19).addBox(-0.6F, -0.1F, -1.7F, 1.0F, 5.0F, 5.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.0F, -1.6F, 2.0F, 0.0F, 0.0F, 0.2443F));
		head.addOrReplaceChild("brow_r1", CubeListBuilder.create().texOffs(63, 38).addBox(-2.5F, -2.1F, -0.5F, 5.0F, 4.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(115, 35).addBox(-2.5F, 1.55F, -0.5F, 5.0F, 5.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.35F, -3.9F, -5.75F, 0.0F, 0.3491F, 0.0F));
	}

	private static void body_0(PartDefinition body) {
		body.addOrReplaceChild("nb_e_0_r1", CubeListBuilder.create().texOffs(95, 42).addBox(-0.5F, -1.75F, -0.5F, 1.0F, 3.5F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.7F, 1.2F, -3.5F, 1.7617F, 0.2606F, -1.5708F));
		body.addOrReplaceChild("nb_a_1_r1", CubeListBuilder.create().texOffs(118, 42).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(5.5F, 1.5F, -5.05F, 0.9695F, 0.0F, -2.1112F));
		body.addOrReplaceChild("nb_a_0_r1", CubeListBuilder.create().texOffs(95, 42).addBox(-0.5F, -2.0F, -0.5F, 1.0F, 4.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(6.2F, 0.9F, -2.4F, 1.4616F, 0.1651F, -1.5708F));
	}
}
