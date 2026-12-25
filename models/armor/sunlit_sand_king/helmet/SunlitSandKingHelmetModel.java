import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 陽光の砂王の装束: helmet。形は sunlit_sand_king_helmet.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class SunlitSandKingHelmetModel {
	private SunlitSandKingHelmetModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create().texOffs(121, 50).addBox(-3.45F, -6.4F, -6.3F, 2.5F, 0.5F, 0.5F, new CubeDeformation(0.06F)) .texOffs(20, 51).addBox(-2.95F, -5.85F, -6.25F, 2.0F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(25, 51).addBox(-2.45F, -5.3F, -6.2F, 1.5F, 0.5F, 0.5F, new CubeDeformation(0.02F)) .texOffs(121, 50).mirror().addBox(0.95F, -6.4F, -6.3F, 2.5F, 0.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false) .texOffs(20, 51).mirror().addBox(0.95F, -5.85F, -6.25F, 2.0F, 0.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false) .texOffs(25, 51).mirror().addBox(0.95F, -5.3F, -6.2F, 1.5F, 0.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false) .texOffs(66, 13).addBox(-5.25F, -8.1F, -5.4F, 10.5F, 2.0F, 11.0F, new CubeDeformation(0.04F)) .texOffs(21, 26).addBox(-5.0F, -8.9F, -4.85F, 10.0F, 1.0F, 10.0F, new CubeDeformation(0.06F)) .texOffs(0, 37).addBox(-4.0F, -9.8F, -3.8F, 8.0F, 1.0F, 8.0F, new CubeDeformation(0.0F)) .texOffs(101, 37).addBox(-2.75F, -10.2F, -2.7F, 5.5F, 0.5F, 6.0F, new CubeDeformation(0.02F)) .texOffs(32, 37).addBox(-4.5F, -5.05F, 4.55F, 9.0F, 6.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(22, 13).addBox(-5.5F, -6.25F, -5.4F, 11.0F, 1.5F, 11.0F, new CubeDeformation(0.04F)) .texOffs(22, 0).addBox(-5.75F, -6.5F, -5.9F, 11.5F, 0.5F, 12.0F, new CubeDeformation(0.06F)) .texOffs(69, 0).addBox(-5.75F, -5.0F, -5.9F, 11.5F, 0.5F, 12.0F, new CubeDeformation(0.0F)) .texOffs(115, 50).addBox(-1.0F, -6.95F, -6.775F, 2.0F, 2.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(24, 46).addBox(-1.25F, -7.95F, -6.85F, 2.5F, 4.5F, 0.5F, new CubeDeformation(0.04F)) .texOffs(124, 19).addBox(-0.75F, -6.9F, -7.2F, 1.5F, 2.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(0, 51).addBox(-4.5F, -3.0F, -5.375F, 9.0F, 4.0F, 1.0F, new CubeDeformation(0.0F)) .texOffs(69, 45).addBox(-3.5F, -1.25F, -5.6F, 7.0F, 3.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(57, 45).addBox(-2.75F, -13.05F, -6.55F, 5.5F, 5.5F, 0.5F, new CubeDeformation(0.04F)) .texOffs(124, 24).addBox(-0.75F, -8.5F, -6.5F, 1.5F, 1.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition sun_motes = head.addOrReplaceChild("sun_motes", CubeListBuilder.create().texOffs(30, 47).addBox(-6.85F, -3.25F, -3.65F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(30, 48).addBox(5.35F, -4.65F, -4.85F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(30, 49).addBox(7.15F, -0.85F, 3.15F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(30, 50).addBox(-5.25F, -4.85F, 4.35F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, -7.0F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(0, 18).addBox(-5.75F, -0.45F, -4.45F, 1.5F, 3.5F, 9.0F, new CubeDeformation(0.04F)) .texOffs(0, 18).mirror().addBox(4.25F, -0.45F, -4.45F, 1.5F, 3.5F, 9.0F, new CubeDeformation(0.05F)).mirror(false) .texOffs(92, 44).addBox(-5.5F, -0.5F, 3.35F, 11.0F, 3.5F, 2.0F, new CubeDeformation(0.04F)) .texOffs(0, 46).addBox(-5.5F, -0.5F, -5.15F, 11.0F, 4.0F, 1.0F, new CubeDeformation(0.06F)) .texOffs(32, 45).addBox(-5.5F, 0.2F, -5.775F, 11.0F, 4.0F, 1.5F, new CubeDeformation(0.0F)) .texOffs(92, 50).addBox(-5.25F, 1.5F, -5.375F, 10.5F, 4.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition scarf_tail = body.addOrReplaceChild("scarf_tail", CubeListBuilder.create().texOffs(85, 44).addBox(-1.6F, -0.5F, -1.1F, 3.0F, 6.0F, 0.5F, new CubeDeformation(0.04F)) .texOffs(124, 0).addBox(0.6F, 0.7F, -0.7F, 1.5F, 6.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offset(-4.0F, 2.2F, -5.0F));
		PartDefinition scarf_end = body.addOrReplaceChild("scarf_end", CubeListBuilder.create().texOffs(52, 37).addBox(-2.4F, -0.45F, 0.2F, 8.0F, 7.5F, 0.5F, new CubeDeformation(0.0F)) .texOffs(85, 37).addBox(-4.55F, -0.6F, 0.7F, 7.5F, 6.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, 1.6F, 5.0F));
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
		p = root.getChild("head").getChild("sun_motes");
		p.yRot += -rad(60 * s);
		p.y += -.4F * w(s, 2, 0);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void head_0(PartDefinition head) {
		head.addOrReplaceChild("su_ear_g_l_r1", CubeListBuilder.create().texOffs(124, 30).mirror().addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(6.65F, -5.6F, -0.6F, 1.5708F, -0.7854F, -1.5708F));
		head.addOrReplaceChild("su_ear_l_r1", CubeListBuilder.create().texOffs(74, 50).mirror().addBox(-1.75F, -1.75F, -0.25F, 3.5F, 3.5F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(6.35F, -5.6F, -0.6F, 0.0F, -1.5708F, 0.0F));
		head.addOrReplaceChild("su_ray_1_t_l_r1", CubeListBuilder.create().texOffs(30, 46).mirror().addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(5.5925F, -7.2022F, -5.75F, -3.1416F, 0.0F, -2.906F));
		head.addOrReplaceChild("su_ray_1_l_r1", CubeListBuilder.create().texOffs(124, 28).mirror().addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(5.477F, -6.7209F, -5.75F, -3.1416F, 0.0F, -2.906F));
		head.addOrReplaceChild("su_ray_0_t_l_r1", CubeListBuilder.create().texOffs(124, 32).mirror().addBox(-0.25F, -0.5001F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.543F, -7.5914F, -5.75F, -3.1416F, 0.0F, -3.0222F));
		head.addOrReplaceChild("su_ray_0_l_r1", CubeListBuilder.create().texOffs(124, 26).mirror().addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.4572F, -6.8766F, -5.75F, -3.1416F, 0.0F, -3.0222F));
		head.addOrReplaceChild("su_horn_2_l_r1", CubeListBuilder.create().texOffs(124, 15).mirror().addBox(-0.25F, -1.5F, -0.5F, 0.5F, 3.0F, 1.0F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.375F, -11.1F, -6.2F, -3.1416F, 0.0F, 2.9163F));
		head.addOrReplaceChild("su_horn_1_l_r1", CubeListBuilder.create().texOffs(124, 11).mirror().addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.3F, -9.05F, -6.2F, -3.1416F, 0.0F, -2.8069F));
		head.addOrReplaceChild("su_horn_0_l_r1", CubeListBuilder.create().texOffs(124, 7).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(2.0F, -7.7F, -6.2F, -3.1416F, 0.0F, -2.0344F));
		head.addOrReplaceChild("su_ear_g_r1", CubeListBuilder.create().texOffs(124, 30).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-6.65F, -5.6F, -0.6F, 1.5708F, 0.7854F, 1.5708F));
		head.addOrReplaceChild("su_ear_r1", CubeListBuilder.create().texOffs(74, 50).addBox(-1.75F, -1.75F, -0.25F, 3.5F, 3.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.35F, -5.6F, -0.6F, 0.0F, 1.5708F, 0.0F));
		head.addOrReplaceChild("su_ray_1_t_r1", CubeListBuilder.create().texOffs(30, 46).addBox(-0.25F, -0.25F, -0.25F, 0.5F, 0.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-5.5925F, -7.2022F, -5.75F, -3.1416F, 0.0F, 2.906F));
		head.addOrReplaceChild("su_ray_1_r1", CubeListBuilder.create().texOffs(124, 28).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-5.477F, -6.7209F, -5.75F, -3.1416F, 0.0F, 2.906F));
		head.addOrReplaceChild("su_ray_0_t_r1", CubeListBuilder.create().texOffs(124, 32).addBox(-0.25F, -0.5001F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.543F, -7.5914F, -5.75F, -3.1416F, 0.0F, 3.0222F));
		head.addOrReplaceChild("su_ray_0_r1", CubeListBuilder.create().texOffs(124, 26).addBox(-0.5F, -0.5F, -0.25F, 1.0F, 1.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.4572F, -6.8766F, -5.75F, -3.1416F, 0.0F, 3.0222F));
		head.addOrReplaceChild("su_horn_2_r1", CubeListBuilder.create().texOffs(124, 15).addBox(-0.25F, -1.5F, -0.5F, 0.5F, 3.0F, 1.0F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.375F, -11.1F, -6.2F, -3.1416F, 0.0F, -2.9163F));
		head.addOrReplaceChild("su_horn_1_r1", CubeListBuilder.create().texOffs(124, 11).addBox(-0.5F, -1.5F, -0.5F, 1.0F, 3.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.3F, -9.05F, -6.2F, -3.1416F, 0.0F, 2.8069F));
		head.addOrReplaceChild("su_horn_0_r1", CubeListBuilder.create().texOffs(124, 7).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-2.0F, -7.7F, -6.2F, -3.1416F, 0.0F, 2.0344F));
		head.addOrReplaceChild("su_disc_g_r1", CubeListBuilder.create().texOffs(124, 22).addBox(-0.75F, -0.75F, -0.25F, 1.5F, 1.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, -10.3F, -6.7F, 0.0F, 0.0F, 0.7854F));
		head.addOrReplaceChild("tuck_r1", CubeListBuilder.create().texOffs(69, 37).addBox(-0.925F, -0.55F, -3.4F, 2.0F, 1.5F, 6.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(4.6F, -7.4F, 0.0F, -0.2443F, 0.0F, 0.0F));
		head.addOrReplaceChild("fold_b_r1", CubeListBuilder.create().texOffs(93, 26).addBox(-2.0F, -0.75F, -4.75F, 4.0F, 1.5F, 9.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(3.78F, -9.17F, 0.3F, 0.0F, 0.0F, 0.6981F));
		head.addOrReplaceChild("fold_a_r1", CubeListBuilder.create().texOffs(61, 26).addBox(-3.5F, -1.0F, -4.5F, 7.0F, 2.0F, 9.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-1.2F, -9.0F, -0.3F, 0.0F, 0.0F, -0.2793F));
		head.addOrReplaceChild("edge_d_l_r1", CubeListBuilder.create().texOffs(118, 44).mirror().addBox(-1.0F, -2.25F, -0.5F, 2.0F, 4.5F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.375F, 0.6F, -4.9F, 3.0696F, 0.0F, -2.8616F));
		head.addOrReplaceChild("edge_u_l_r1", CubeListBuilder.create().texOffs(69, 50).mirror().addBox(-0.75F, -2.0F, -0.5F, 1.5F, 4.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.675F, -2.95F, -5.0F, -3.0904F, 0.0F, 3.1032F));
		head.addOrReplaceChild("side_l_r1", CubeListBuilder.create().texOffs(0, 0).mirror().addBox(-0.55F, -0.1F, -4.75F, 1.0F, 7.5F, 10.0F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(4.8F, -5.0F, 0.0F, 0.0F, 0.0F, -0.0698F));
		head.addOrReplaceChild("edge_d_r1", CubeListBuilder.create().texOffs(118, 44).addBox(-1.0F, -2.25F, -0.5F, 2.0F, 4.5F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.375F, 0.6F, -4.9F, 3.0696F, 0.0F, 2.8616F));
		head.addOrReplaceChild("edge_u_r1", CubeListBuilder.create().texOffs(69, 50).addBox(-0.75F, -2.0F, -0.5F, 1.5F, 4.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.675F, -2.95F, -5.0F, -3.0904F, 0.0F, -3.1032F));
		head.addOrReplaceChild("side_r1", CubeListBuilder.create().texOffs(0, 0).addBox(-0.45F, -0.1F, -4.75F, 1.0F, 7.5F, 10.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.8F, -5.0F, 0.0F, 0.0F, 0.0F, 0.0698F));
	}
}
