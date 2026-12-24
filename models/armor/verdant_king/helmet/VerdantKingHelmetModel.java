import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

/**
 * 緑王シリーズ: helmet。形は verdant_king_helmet.bbmodel を Blockbench で書き出したもの (自動生成: models/armor/export_java.py)。
 * 部品の名前は HumanoidModel と同じ (head/hat/body/right_arm/left_arm/right_leg/left_leg) なので、そのまま new HumanoidModel<>(root) に渡せる。
 */
public final class VerdantKingHelmetModel {
	private VerdantKingHelmetModel() {}

	public static LayerDefinition createLayer() {
		MeshDefinition mesh = new MeshDefinition();
		PartDefinition partdefinition = mesh.getRoot();
		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create().texOffs(104, 15).addBox(-5.55F, -6.2F, -2.6F, 1.0F, 5.6F, 6.2F, new CubeDeformation(0.0F)) .texOffs(0, 74).addBox(-4.5F, -4.6F, -6.0F, 1.5F, 5.0F, 1.3F, new CubeDeformation(0.04F)) .texOffs(29, 85).addBox(-3.2F, -4.8F, -5.55F, 1.0F, 1.6F, 0.85F, new CubeDeformation(0.0F)) .texOffs(104, 15).mirror().addBox(4.55F, -6.2F, -2.6F, 1.0F, 5.6F, 6.2F, new CubeDeformation(0.01F)).mirror(false) .texOffs(0, 74).mirror().addBox(3.0F, -4.6F, -6.0F, 1.5F, 5.0F, 1.3F, new CubeDeformation(0.05F)).mirror(false) .texOffs(29, 85).mirror().addBox(2.2F, -4.8F, -5.55F, 1.0F, 1.6F, 0.85F, new CubeDeformation(0.01F)).mirror(false) .texOffs(0, 0).addBox(-6.75F, -2.5F, -6.55F, 13.5F, 1.0F, 13.5F, new CubeDeformation(0.0F)) .texOffs(0, 67).addBox(-4.0F, -6.3F, 4.7F, 8.0F, 5.9F, 1.0F, new CubeDeformation(0.06F)) .texOffs(0, 85).addBox(-3.4F, -6.2F, -5.6F, 6.8F, 1.8F, 1.0F, new CubeDeformation(0.0F)) .texOffs(84, 66).addBox(-4.55F, -8.6F, -4.55F, 9.1F, 1.6F, 9.1F, new CubeDeformation(0.02F)) .texOffs(18, 67).addBox(-3.0F, -9.1F, -3.0F, 6.0F, 0.6F, 6.0F, new CubeDeformation(0.04F)) .texOffs(54, 15).addBox(-6.25F, -6.85F, -6.25F, 12.5F, 1.5F, 12.5F, new CubeDeformation(0.06F)) .texOffs(102, 82).addBox(-4.45F, -5.7F, -6.675F, 1.5F, 2.5F, 0.75F, new CubeDeformation(0.0F)) .texOffs(119, 84).addBox(2.0F, -7.0F, -6.675F, 2.0F, 2.0F, 0.75F, new CubeDeformation(0.02F)) .texOffs(111, 82).addBox(5.2F, -6.4F, 2.125F, 1.0F, 3.0F, 0.75F, new CubeDeformation(0.04F)) .texOffs(89, 82).addBox(-3.6F, -7.1F, 5.925F, 2.0F, 3.0F, 0.75F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition hat = head.addOrReplaceChild("hat", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition halo = head.addOrReplaceChild("halo", CubeListBuilder.create().texOffs(50, 43).addBox(-5.25F, -0.5F, -5.25F, 10.5F, 1.0F, 10.5F, new CubeDeformation(0.0F)) .texOffs(115, 82).addBox(-3.6497F, -0.45F, -4.2536F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)) .texOffs(73, 83).addBox(0.3509F, -0.45F, 4.3256F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.02F)) .texOffs(77, 83).addBox(4.233F, -0.45F, -1.7682F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.06F)), PartPose.offset(0.0F, -11.6F, 0.0F));
		PartDefinition halo_gem = head.addOrReplaceChild("halo_gem", CubeListBuilder.create(), PartPose.offset(0.0F, -12.0F, 0.0F));
		PartDefinition crown = head.addOrReplaceChild("crown", CubeListBuilder.create().texOffs(84, 55).addBox(-5.0F, -0.5F, -5.0F, 10.0F, 1.0F, 10.0F, new CubeDeformation(0.0F)) .texOffs(114, 86).addBox(-4.0166F, -0.675F, -4.0166F, 0.75F, 0.75F, 0.75F, new CubeDeformation(0.0F)) .texOffs(59, 87).addBox(-3.8916F, -1.05F, -3.8916F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.02F)) .texOffs(114, 86).addBox(-4.0166F, -0.675F, 3.2666F, 0.75F, 0.75F, 0.75F, new CubeDeformation(0.0F)) .texOffs(59, 87).addBox(-3.8916F, -1.05F, 3.3916F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.02F)) .texOffs(114, 86).addBox(3.2666F, -0.675F, 3.2666F, 0.75F, 0.75F, 0.75F, new CubeDeformation(0.0F)) .texOffs(59, 87).addBox(3.3916F, -1.05F, 3.3916F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.02F)) .texOffs(114, 86).addBox(3.2666F, -0.675F, -4.0166F, 0.75F, 0.75F, 0.75F, new CubeDeformation(0.0F)) .texOffs(59, 87).addBox(3.3916F, -1.05F, -3.8916F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offset(0.0F, -15.4F, 0.0F));
		PartDefinition crown_gem = head.addOrReplaceChild("crown_gem", CubeListBuilder.create(), PartPose.offset(0.0F, -21.4F, 0.0F));
		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create(), PartPose.offset(0.0F, 0.0F, 0.0F));
		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create(), PartPose.offset(-5.0F, 2.0F, 0.0F));
		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create(), PartPose.offset(5.0F, 2.0F, 0.0F));
		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create(), PartPose.offset(-1.9F, 12.0F, 0.0F));
		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create(), PartPose.offset(1.9F, 12.0F, 0.0F));
		head_0(head);
		head_1(head);
		halo_0(halo);
		halo_gem_0(halo_gem);
		crown_0(crown);
		crown_gem_0(crown_gem);
		return LayerDefinition.create(mesh, 128, 128);
	}

	/** 浮いている部分の動き (6秒で一巡)。毎フレーム、姿勢を初期値に戻したあと (setupAnim のあと) に呼ぶ。seconds = ageInTicks / 20 */
	public static void animateFloat(ModelPart root, float seconds) {
		float s = seconds % 6.0F;
		ModelPart p;
		p = root.getChild("head").getChild("halo");
		p.xRot += -rad(3 * w(s, 1, 0));
		p.yRot += -rad(14 * w(s, 1, .1F));
		p.zRot += rad(3 * w(s, 1, .25F));
		p.y += -.35F * w(s, 2, 0);
		p = root.getChild("head").getChild("halo_gem");
		p.yRot += -rad(60 * s);
		p.y += -.4F * w(s, 2, .3F);
		p = root.getChild("head").getChild("crown");
		p.xRot += -rad(2 * w(s, 1, .5F));
		p.yRot += rad(12 * w(s, 1, 0));
		p.zRot += rad(2 * w(s, 1, .75F));
		p.y += -.55F * w(s, 2, .15F);
		p = root.getChild("head").getChild("crown_gem");
		p.yRot += rad(60 * s);
		p.y += -.7F * w(s, 2, .45F);
	}

	private static float w(float s, int perLoop, float phase) {
		return (float) Math.sin(2.0 * Math.PI * (perLoop * s / 6.0 + phase));
	}

	private static float rad(float degrees) {
		return (float) Math.toRadians(degrees);
	}

	private static void head_0(PartDefinition head) {
		head.addOrReplaceChild("browvine_lf0_r1", CubeListBuilder.create().texOffs(16, 85).addBox(-0.75F, -1.0001F, -0.025F, 1.5F, 2.0F, 0.05F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(3.0376F, -2.3255F, -6.4624F, 2.8505F, 0.2758F, 0.2101F));
		head.addOrReplaceChild("browvine_2_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -1.1249F, -0.25F, 0.5F, 2.25F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(2.6161F, -3.9381F, -6.252F, -0.0517F, 0.0F, 2.3942F));
		head.addOrReplaceChild("browvine_1_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -0.9999F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(2.7661F, -4.9381F, -6.252F, 0.0595F, 0.0F, -1.8752F));
		head.addOrReplaceChild("browvine_0_r1", CubeListBuilder.create().texOffs(87, 83).addBox(-0.25F, -1.625F, -0.25F, 0.5F, 3.25F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(4.6F, -5.8F, -5.3F, 0.6573F, 0.0F, -2.1112F));
		head.addOrReplaceChild("chip_2_m_r1", CubeListBuilder.create().texOffs(100, 86).addBox(-0.25F, -0.875F, -0.25F, 0.5F, 1.75F, 0.5F, new CubeDeformation(0.06F)) .texOffs(111, 86).addBox(-0.375F, -0.5F, -0.375F, 0.75F, 1.0F, 0.75F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-0.4F, -0.6F, -6.1F, -0.0977F, 0.0F, 0.1974F));
		head.addOrReplaceChild("chip_1_m_r1", CubeListBuilder.create().texOffs(102, 86).addBox(-0.25F, -1.125F, -0.25F, 0.5F, 2.25F, 0.5F, new CubeDeformation(0.02F)) .texOffs(41, 85).addBox(-0.5F, -0.625F, -0.5F, 1.0F, 1.25F, 1.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.7F, -2.5F, -6.1F, 0.0F, 0.0F, -0.3805F));
		head.addOrReplaceChild("chip_0_m_r1", CubeListBuilder.create().texOffs(100, 86).addBox(-0.25F, -0.875F, -0.25F, 0.5F, 1.75F, 0.5F, new CubeDeformation(0.06F)) .texOffs(111, 86).addBox(-0.375F, -0.5F, -0.375F, 0.75F, 1.0F, 0.75F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(2.0F, -1.6F, -6.1F, 0.0F, 0.0F, 0.2915F));
		head.addOrReplaceChild("rear_drop_m_r1", CubeListBuilder.create().texOffs(33, 85).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, -2.1676F, 6.1699F, -0.0599F, 0.0F, 3.1416F));
		head.addOrReplaceChild("rear_drop_r1", CubeListBuilder.create().texOffs(121, 74).addBox(-0.75F, -1.25F, -0.75F, 1.5F, 2.5F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -3.8146F, 6.0711F, -0.0599F, 0.0F, 3.1416F));
		head.addOrReplaceChild("rear_g_r1", CubeListBuilder.create().texOffs(24, 85).addBox(-0.75F, -0.75F, -0.3F, 1.5F, 1.5F, 0.6F, new CubeDeformation(0.06F)) .texOffs(54, 80).addBox(-1.3F, -1.3F, -1.0F, 2.6F, 2.6F, 0.9F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, -6.2F, 7.15F, 0.0F, 0.0F, 0.7854F));
		head.addOrReplaceChild("front_drop_m_r1", CubeListBuilder.create().texOffs(33, 85).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, -3.9645F, -6.0818F, 0.05F, 0.0F, -3.1416F));
		head.addOrReplaceChild("front_drop_r1", CubeListBuilder.create().texOffs(121, 74).addBox(-0.75F, -0.75F, -0.75F, 1.5F, 1.5F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -5.1131F, -6.0243F, 0.05F, 0.0F, -3.1416F));
		head.addOrReplaceChild("front_up_c_r1", CubeListBuilder.create().texOffs(85, 77).addBox(-0.375F, -2.5F, -0.45F, 0.75F, 5.0F, 0.9F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, -10.55F, -6.65F, -3.1416F, 0.0F, 3.1416F));
		head.addOrReplaceChild("front_up_r1", CubeListBuilder.create().texOffs(62, 67).addBox(-1.5F, -2.625F, -0.5F, 3.0F, 5.25F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, -10.6F, -6.65F, -3.1416F, 0.0F, 3.1416F));
		head.addOrReplaceChild("front_g_r1", CubeListBuilder.create().texOffs(59, 84).addBox(-1.15F, -1.15F, -0.3F, 2.3F, 2.3F, 0.6F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, -7.0F, -7.35F, -3.1416F, 0.0F, 2.3562F));
		head.addOrReplaceChild("front_f_r1", CubeListBuilder.create().texOffs(89, 77).addBox(-1.75F, -1.75F, -0.55F, 3.5F, 3.5F, 1.1F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -7.0F, -6.7F, -3.1416F, 0.0F, 2.3562F));
		head.addOrReplaceChild("band_th5_r1", CubeListBuilder.create().texOffs(96, 86).addBox(-0.25F, -0.875F, -0.25F, 0.5F, 1.75F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, -6.1537F, 6.5553F, -1.5708F, -0.0997F, 1.5708F));
		head.addOrReplaceChild("band_th4_r1", CubeListBuilder.create().texOffs(116, 0).addBox(-0.25F, -7.125F, -0.25F, 0.5F, 14.25F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, -6.1F, 0.0F, -1.0769F, 0.0F, -1.7288F));
		head.addOrReplaceChild("band_th3_r1", CubeListBuilder.create().texOffs(114, 0).addBox(-0.25F, -7.125F, -0.25F, 0.5F, 14.25F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, -6.1F, 0.0F, -0.6093F, 0.0F, -1.4898F));
		head.addOrReplaceChild("band_th2_r1", CubeListBuilder.create().texOffs(112, 0).addBox(-0.25F, -7.125F, -0.25F, 0.5F, 14.25F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -6.1F, 0.0F, 0.0F, 0.0F, -1.5459F));
		head.addOrReplaceChild("band_th1_r1", CubeListBuilder.create().texOffs(110, 0).addBox(-0.25F, -7.125F, -0.25F, 0.5F, 14.25F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, -6.1F, 0.0F, 0.6089F, 0.0F, -1.6618F));
		head.addOrReplaceChild("band_th0_r1", CubeListBuilder.create().texOffs(108, 0).addBox(-0.25F, -7.125F, -0.25F, 0.5F, 14.25F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, -6.1F, 0.0F, 1.078F, 0.0F, -1.4301F));
		head.addOrReplaceChild("band_2_r1", CubeListBuilder.create().texOffs(0, 30).addBox(-6.25F, -0.75F, -6.25F, 12.5F, 1.5F, 12.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, -6.1F, 0.0F, 0.0F, 1.0472F, 0.0F));
		head.addOrReplaceChild("band_1_r1", CubeListBuilder.create().texOffs(54, 29).addBox(-6.25F, -0.75F, -6.25F, 12.5F, 1.5F, 12.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -6.1F, 0.0F, 0.0F, 0.5236F, 0.0F));
		head.addOrReplaceChild("halfring_th7_r1", CubeListBuilder.create().texOffs(96, 86).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(3.9003F, -1.7989F, 5.9824F, -0.8572F, 0.0F, 2.2484F));
		head.addOrReplaceChild("halfring_th6_r1", CubeListBuilder.create().texOffs(96, 86).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(5.6276F, -2.2147F, 4.5968F, -0.6201F, 0.0F, 1.1528F));
		head.addOrReplaceChild("halfring_th5_r1", CubeListBuilder.create().texOffs(98, 86).addBox(-0.25F, -1.125F, -0.25F, 0.5F, 2.25F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(7.1834F, -2.0766F, 1.4666F, -0.1737F, 0.0F, 1.4696F));
		head.addOrReplaceChild("halfring_th4_r1", CubeListBuilder.create().texOffs(96, 86).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(6.6335F, -1.7989F, -1.9553F, 0.2857F, 0.0F, 2.0127F));
		head.addOrReplaceChild("halfring_th3_r1", CubeListBuilder.create().texOffs(96, 86).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.9935F, -2.2147F, 6.1206F, -0.8987F, 0.0F, -1.0115F));
		head.addOrReplaceChild("halfring_th2_r1", CubeListBuilder.create().texOffs(98, 86).addBox(-0.25F, -1.125F, -0.25F, 0.5F, 2.25F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-5.7479F, -2.0766F, 4.6907F, -0.6594F, 0.0F, -1.4446F));
		head.addOrReplaceChild("halfring_th1_r1", CubeListBuilder.create().texOffs(96, 86).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.8689F, -1.7989F, 1.4112F, -0.159F, 0.0F, -1.9994F));
		head.addOrReplaceChild("halfring_th0_r1", CubeListBuilder.create().texOffs(96, 86).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-6.792F, -2.2147F, -2.0069F, 0.296F, 0.0F, -1.2182F));
		head.addOrReplaceChild("halfring_2_r1", CubeListBuilder.create().texOffs(0, 15).addBox(-6.75F, -0.5F, -6.75F, 13.5F, 1.0F, 13.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, -2.0F, 0.2F, 0.0F, 1.0472F, 0.0F));
		head.addOrReplaceChild("halfring_1_r1", CubeListBuilder.create().texOffs(54, 0).addBox(-6.75F, -0.5F, -6.75F, 13.5F, 1.0F, 13.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, -2.0F, 0.2F, 0.0F, 0.5236F, 0.0F));
		head.addOrReplaceChild("lf_b_l_r1", CubeListBuilder.create().texOffs(16, 85).mirror().addBox(-0.75F, -1.0001F, -0.025F, 1.5F, 2.0F, 0.05F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(6.841F, -2.7743F, 3.6886F, -0.553F, -0.4503F, 1.3696F));
		head.addOrReplaceChild("lf_a_l_r1", CubeListBuilder.create().texOffs(20, 85).mirror().addBox(-0.75F, -1.25F, -0.025F, 1.5F, 2.5F, 0.05F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(7.4489F, -2.5737F, -2.6042F, 2.3747F, -0.5022F, -1.4279F));
		head.addOrReplaceChild("root_2_lf0_l_r1", CubeListBuilder.create().texOffs(16, 85).mirror().addBox(-0.75F, -1.0F, -0.025F, 1.5F, 2.0F, 0.05F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.9516F, 2.8F, 5.7313F, -0.3641F, -0.3306F, 2.801F));
		head.addOrReplaceChild("root_2_1_l_r1", CubeListBuilder.create().texOffs(94, 86).mirror().addBox(-0.25F, -1.125F, -0.25F, 0.5F, 2.25F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.9516F, 1.05F, 5.5113F, 0.0967F, 0.0F, -2.7431F));
		head.addOrReplaceChild("root_2_0_l_r1", CubeListBuilder.create().texOffs(89, 86).mirror().addBox(-0.375F, -1.125F, -0.375F, 0.75F, 2.25F, 0.75F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.1016F, -0.85F, 5.3613F, -0.2492F, 0.0F, 2.8843F));
		head.addOrReplaceChild("root_1_1_l_r1", CubeListBuilder.create().texOffs(92, 86).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.3475F, 0.6F, 3.7915F, 0.1155F, 0.0F, 2.7611F));
		head.addOrReplaceChild("root_1_0_l_r1", CubeListBuilder.create().texOffs(51, 85).mirror().addBox(-0.375F, -1.0F, -0.375F, 0.75F, 2.0F, 0.75F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(5.2275F, -1.0F, 3.6415F, -0.2944F, 0.0F, -2.8966F));
		head.addOrReplaceChild("root_0_lf0_l_r1", CubeListBuilder.create().texOffs(16, 85).mirror().addBox(-0.75F, -1.0F, -0.025F, 1.5F, 2.0F, 0.05F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(6.4557F, 1.4269F, -0.0382F, -2.7539F, -0.4001F, -0.5382F));
		head.addOrReplaceChild("root_0_1_l_r1", CubeListBuilder.create().texOffs(117, 86).mirror().addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(6.4449F, 0.0F, -0.269F, 0.146F, 0.0F, -2.6516F));
		head.addOrReplaceChild("root_0_0_l_r1", CubeListBuilder.create().texOffs(48, 85).mirror().addBox(-0.375F, -0.875F, -0.375F, 0.75F, 1.75F, 0.75F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(6.5649F, -1.2F, -0.419F, -0.3764F, 0.0F, 2.8198F));
		head.addOrReplaceChild("hornvine2_lf1_l_r1", CubeListBuilder.create().texOffs(108, 86).mirror().addBox(-0.5F, -0.75F, -0.025F, 1.0F, 1.5F, 0.05F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(8.1989F, 0.2705F, -1.2F, -3.1416F, -0.0169F, 0.2915F));
		head.addOrReplaceChild("hornvine2_lf0_l_r1", CubeListBuilder.create().texOffs(16, 85).mirror().addBox(-0.75F, -1.0F, -0.025F, 1.5F, 2.0F, 0.05F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(9.5963F, -0.9785F, -1.7256F, 2.8565F, -0.4823F, -0.8953F));
		head.addOrReplaceChild("hornvine2_1_l_r1", CubeListBuilder.create().texOffs(126, 80).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(8.65F, -1.2F, -1.4F, -0.2342F, 0.0F, -2.8387F));
		head.addOrReplaceChild("hornvine2_0_l_r1", CubeListBuilder.create().texOffs(126, 80).mirror().addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(8.65F, -2.9F, -1.65F, -0.0535F, 0.0F, 2.8706F));
		head.addOrReplaceChild("hornvine_lf4_l_r1", CubeListBuilder.create().texOffs(108, 86).mirror().addBox(-0.5F, -0.75F, -0.025F, 1.0F, 1.5F, 0.05F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(9.0061F, -13.2359F, -1.595F, 2.5016F, -0.0558F, -2.7196F));
		head.addOrReplaceChild("hornvine_lf3_l_r1", CubeListBuilder.create().texOffs(16, 85).mirror().addBox(-0.75F, -1.0F, -0.025F, 1.5F, 2.0F, 0.05F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(7.5128F, -11.5588F, 0.9101F, 0.2017F, 0.4968F, -1.01F));
		head.addOrReplaceChild("hornvine_lf2_l_r1", CubeListBuilder.create().texOffs(20, 85).mirror().addBox(-0.75F, -1.25F, -0.025F, 1.5F, 2.5F, 0.05F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(12.6082F, -9.4299F, 2.0416F, -0.4444F, -0.4111F, 1.2184F));
		head.addOrReplaceChild("hornvine_lf1_l_r1", CubeListBuilder.create().texOffs(108, 86).mirror().addBox(-0.5F, -0.75F, -0.025F, 1.0F, 1.5F, 0.05F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(12.0779F, -6.7138F, -1.1875F, 2.7283F, -0.4719F, -1.6654F));
		head.addOrReplaceChild("hornvine_lf0_l_r1", CubeListBuilder.create().texOffs(16, 85).mirror().addBox(-0.75F, -1.0F, -0.025F, 1.5F, 2.0F, 0.05F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(9.6608F, -4.4164F, -2.8341F, 1.7547F, -0.4611F, -0.7764F));
		head.addOrReplaceChild("hornvine_7_l_r1", CubeListBuilder.create().texOffs(126, 80).mirror().addBox(-0.25F, -1.125F, -0.25F, 0.5F, 2.25F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(9.059F, -12.818F, -1.1201F, 0.2887F, 0.0F, 0.905F));
		head.addOrReplaceChild("hornvine_6_l_r1", CubeListBuilder.create().texOffs(126, 80).mirror().addBox(-0.25F, -1.375F, -0.25F, 0.5F, 2.75F, 0.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(8.3751F, -11.6204F, 0.2342F, 1.0487F, 0.0F, -0.0925F));
		head.addOrReplaceChild("hornvine_5_l_r1", CubeListBuilder.create().texOffs(126, 80).mirror().addBox(-0.25F, -1.0001F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(9.0703F, -10.593F, 1.7713F, 0.547F, 0.0F, -0.9977F));
		head.addOrReplaceChild("hornvine_4_l_r1", CubeListBuilder.create().texOffs(126, 80).mirror().addBox(-0.25F, -0.9999F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(10.4405F, -9.7422F, 2.1628F, -0.0831F, 0.0F, -1.0305F));
		head.addOrReplaceChild("hornvine_3_l_r1", CubeListBuilder.create().texOffs(126, 80).mirror().addBox(-0.25F, -1.375F, -0.25F, 0.5F, 2.75F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(11.6313F, -8.5697F, 1.2136F, -0.7929F, 0.0F, -0.559F));
		head.addOrReplaceChild("hornvine_2_l_r1", CubeListBuilder.create().texOffs(54, 84).mirror().addBox(-0.375F, -1.625F, -0.375F, 0.75F, 3.25F, 0.75F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(11.5287F, -6.8605F, -0.5548F, -0.6691F, 0.0F, 0.522F));
		head.addOrReplaceChild("hornvine_1_l_r1", CubeListBuilder.create().texOffs(84, 83).mirror().addBox(-0.375F, -1.5F, -0.375F, 0.75F, 3.0F, 0.75F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(10.004F, -4.9923F, -1.7235F, -0.2088F, 0.0F, 0.8237F));
		head.addOrReplaceChild("hornvine_0_l_r1", CubeListBuilder.create().texOffs(81, 83).mirror().addBox(-0.375F, -1.375F, -0.375F, 0.75F, 2.75F, 0.75F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(7.9703F, -3.55F, -1.7009F, 0.245F, 0.0F, 1.0961F));
		head.addOrReplaceChild("horn_t_l_r1", CubeListBuilder.create().texOffs(71, 84).mirror().addBox(-0.25F, -0.875F, -0.25F, 0.5F, 1.75F, 0.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(7.275F, -18.95F, -0.225F, 0.0372F, 0.6069F, -0.3877F));
		head.addOrReplaceChild("horn_5_l_r1", CubeListBuilder.create().texOffs(37, 85).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(7.875F, -17.55F, -0.15F, 0.0746F, 0.6109F, -0.3661F));
		head.addOrReplaceChild("horn_4_l_r1", CubeListBuilder.create().texOffs(30, 80).mirror().addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(8.8F, -15.5F, 0.05F, 0.1277F, 0.6122F, -0.3588F));
		head.addOrReplaceChild("horn_3_l_r1", CubeListBuilder.create().texOffs(76, 77).mirror().addBox(-1.125F, -1.875F, -1.125F, 2.25F, 3.75F, 2.25F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(9.8F, -12.5F, 0.35F, 0.1066F, 0.6367F, -0.1675F));
		head.addOrReplaceChild("horn_2_l_r1", CubeListBuilder.create().texOffs(70, 67).mirror().addBox(-1.375F, -2.0F, -1.375F, 2.75F, 4.0F, 2.75F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(9.95F, -9.0F, 0.55F, 0.0342F, 0.6375F, 0.1584F));
		head.addOrReplaceChild("horn_1_l_r1", CubeListBuilder.create().texOffs(50, 67).mirror().addBox(-1.5F, -1.625F, -1.5F, 3.0F, 3.25F, 3.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(8.85F, -5.95F, 0.55F, -0.0391F, 0.5614F, 0.5764F));
		head.addOrReplaceChild("horn_0_l_r1", CubeListBuilder.create().texOffs(66, 74).mirror().addBox(-1.25F, -1.625F, -1.25F, 2.5F, 3.25F, 2.5F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(6.6F, -4.35F, 0.4F, -0.0704F, 0.1893F, 1.3125F));
		head.addOrReplaceChild("temple_2_l_r1", CubeListBuilder.create().texOffs(46, 74).mirror().addBox(-2.75F, -0.75F, -2.25F, 5.5F, 1.5F, 4.5F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(6.1F, -4.3F, 0.3F, -3.1416F, 1.0472F, 1.5708F));
		head.addOrReplaceChild("temple_1_l_r1", CubeListBuilder.create().texOffs(26, 74).mirror().addBox(-2.75F, -0.75F, -2.25F, 5.5F, 1.5F, 4.5F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(6.1F, -4.3F, 0.3F, -3.1416F, 0.0F, 1.5708F));
		head.addOrReplaceChild("temple_0_l_r1", CubeListBuilder.create().texOffs(6, 74).mirror().addBox(-2.75F, -0.75F, -2.25F, 5.5F, 1.5F, 4.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(6.1F, -4.3F, 0.3F, -3.1416F, -1.0472F, 1.5708F));
		head.addOrReplaceChild("rim_5_m_l_r1", CubeListBuilder.create().texOffs(45, 85).mirror().addBox(-0.375F, -0.875F, -0.3749F, 0.75F, 1.75F, 0.75F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(1.8224F, -8.3366F, 5.007F, -2.566F, 1.3636F, -2.5348F));
		head.addOrReplaceChild("rim_5_l_r1", CubeListBuilder.create().texOffs(36, 80).mirror().addBox(-0.625F, -1.25F, -0.625F, 1.25F, 2.5F, 1.25F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(1.7593F, -6.7977F, 4.8335F, -2.566F, 1.3636F, -2.5348F));
		head.addOrReplaceChild("rim_4_m_l_r1", CubeListBuilder.create().texOffs(33, 85).mirror().addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(3.8571F, -10.2045F, 3.9942F, -0.4599F, 1.3765F, -0.3693F));
		head.addOrReplaceChild("rim_4_l_r1", CubeListBuilder.create().texOffs(121, 74).mirror().addBox(-0.75F, -2.125F, -0.75F, 1.5F, 4.25F, 1.5F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(3.6461F, -7.6726F, 3.7756F, -0.4599F, 1.3765F, -0.3693F));
		head.addOrReplaceChild("rim_3_m_l_r1", CubeListBuilder.create().texOffs(45, 85).mirror().addBox(-0.375F, -0.875F, -0.375F, 0.75F, 1.75F, 0.75F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(5.0773F, -8.7338F, 2.0139F, -0.0891F, 1.0455F, 0.0337F));
		head.addOrReplaceChild("rim_3_l_r1", CubeListBuilder.create().texOffs(36, 80).mirror().addBox(-0.625F, -1.375F, -0.625F, 1.25F, 2.75F, 1.25F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.884F, -6.9962F, 1.9358F, -0.0891F, 1.0455F, 0.0337F));
		head.addOrReplaceChild("rim_2_m_l_r1", CubeListBuilder.create().texOffs(45, 85).mirror().addBox(-0.375F, -0.875F, -0.375F, 0.75F, 1.75F, 0.75F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(4.8938F, -7.7409F, -2.1382F, 0.0633F, 0.6971F, 0.1498F));
		head.addOrReplaceChild("rim_2_l_r1", CubeListBuilder.create().texOffs(36, 80).mirror().addBox(-0.625F, -0.875F, -0.625F, 1.25F, 1.75F, 1.25F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.7577F, -6.4998F, -2.0776F, 0.0633F, 0.6971F, 0.1498F));
		head.addOrReplaceChild("rim_1_m_l_r1", CubeListBuilder.create().texOffs(45, 85).mirror().addBox(-0.375F, -0.875F, -0.375F, 0.75F, 1.75F, 0.75F, new CubeDeformation(0.01F)).mirror(false), PartPose.offsetAndRotation(3.5169F, -9.5281F, -4.1913F, 0.0972F, 0.3475F, 0.1102F));
	}

	private static void head_1(PartDefinition head) {
		head.addOrReplaceChild("rim_1_l_r1", CubeListBuilder.create().texOffs(36, 80).mirror().addBox(-0.625F, -1.75F, -0.625F, 1.25F, 3.5F, 1.25F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(3.3523F, -7.3934F, -3.9951F, 0.0972F, 0.3475F, 0.1102F));
		head.addOrReplaceChild("rim_0_m_l_r1", CubeListBuilder.create().texOffs(125, 84).mirror().addBox(-0.375F, -0.7499F, -0.375F, 0.75F, 1.5F, 0.75F, new CubeDeformation(0.05F)).mirror(false), PartPose.offsetAndRotation(1.9924F, -8.2559F, -4.9314F, 0.1107F, 0.0F, 0.0449F));
		head.addOrReplaceChild("rim_0_l_r1", CubeListBuilder.create().texOffs(107, 82).mirror().addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(1.9277F, -6.8163F, -4.7712F, 0.1107F, 0.0F, 0.0449F));
		head.addOrReplaceChild("post_l_r1", CubeListBuilder.create().texOffs(121, 66).mirror().addBox(-0.8F, -3.2F, -0.8F, 1.6F, 6.4F, 1.6F, new CubeDeformation(0.07F)).mirror(false), PartPose.offsetAndRotation(4.75F, -3.0F, -4.3F, 0.0F, 0.7854F, 0.0F));
		head.addOrReplaceChild("wall_corner_l_r1", CubeListBuilder.create().texOffs(42, 67).mirror().addBox(-1.5F, -3.0F, -0.5F, 3.0F, 6.0F, 1.0F, new CubeDeformation(0.03F)).mirror(false), PartPose.offsetAndRotation(4.6F, -3.2F, 4.3F, 0.0F, -0.7854F, 0.0F));
		head.addOrReplaceChild("lf_b_r1", CubeListBuilder.create().texOffs(16, 85).addBox(-0.75F, -1.0001F, -0.025F, 1.5F, 2.0F, 0.05F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-6.841F, -2.7743F, 3.6886F, -0.553F, 0.4503F, -1.3696F));
		head.addOrReplaceChild("lf_a_r1", CubeListBuilder.create().texOffs(20, 85).addBox(-0.75F, -1.25F, -0.025F, 1.5F, 2.5F, 0.05F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-7.4489F, -2.5737F, -2.6042F, 2.3747F, 0.5022F, 1.4279F));
		head.addOrReplaceChild("root_2_lf0_r1", CubeListBuilder.create().texOffs(16, 85).addBox(-0.75F, -1.0F, -0.025F, 1.5F, 2.0F, 0.05F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.9516F, 2.8F, 5.7313F, -0.3641F, 0.3306F, -2.801F));
		head.addOrReplaceChild("root_2_1_r1", CubeListBuilder.create().texOffs(94, 86).addBox(-0.25F, -1.125F, -0.25F, 0.5F, 2.25F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.9516F, 1.05F, 5.5113F, 0.0967F, 0.0F, 2.7431F));
		head.addOrReplaceChild("root_2_0_r1", CubeListBuilder.create().texOffs(89, 86).addBox(-0.375F, -1.125F, -0.375F, 0.75F, 2.25F, 0.75F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.1016F, -0.85F, 5.3613F, -0.2492F, 0.0F, -2.8843F));
		head.addOrReplaceChild("root_1_1_r1", CubeListBuilder.create().texOffs(92, 86).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.3475F, 0.6F, 3.7915F, 0.1155F, 0.0F, -2.7611F));
		head.addOrReplaceChild("root_1_0_r1", CubeListBuilder.create().texOffs(51, 85).addBox(-0.375F, -1.0F, -0.375F, 0.75F, 2.0F, 0.75F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-5.2275F, -1.0F, 3.6415F, -0.2944F, 0.0F, 2.8966F));
		head.addOrReplaceChild("root_0_lf0_r1", CubeListBuilder.create().texOffs(16, 85).addBox(-0.75F, -1.0F, -0.025F, 1.5F, 2.0F, 0.05F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-6.4557F, 1.4269F, -0.0382F, -2.7539F, 0.4001F, 0.5382F));
		head.addOrReplaceChild("root_0_1_r1", CubeListBuilder.create().texOffs(117, 86).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-6.4449F, 0.0F, -0.269F, 0.146F, 0.0F, 2.6516F));
		head.addOrReplaceChild("root_0_0_r1", CubeListBuilder.create().texOffs(48, 85).addBox(-0.375F, -0.875F, -0.375F, 0.75F, 1.75F, 0.75F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.5649F, -1.2F, -0.419F, -0.3764F, 0.0F, -2.8198F));
		head.addOrReplaceChild("hornvine2_lf1_r1", CubeListBuilder.create().texOffs(108, 86).addBox(-0.5F, -0.75F, -0.025F, 1.0F, 1.5F, 0.05F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-8.1989F, 0.2705F, -1.2F, -3.1416F, 0.0169F, -0.2915F));
		head.addOrReplaceChild("hornvine2_lf0_r1", CubeListBuilder.create().texOffs(16, 85).addBox(-0.75F, -1.0F, -0.025F, 1.5F, 2.0F, 0.05F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-9.5963F, -0.9785F, -1.7256F, 2.8565F, 0.4823F, 0.8953F));
		head.addOrReplaceChild("hornvine2_1_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-8.65F, -1.2F, -1.4F, -0.2342F, 0.0F, 2.8387F));
		head.addOrReplaceChild("hornvine2_0_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-8.65F, -2.9F, -1.65F, -0.0535F, 0.0F, -2.8706F));
		head.addOrReplaceChild("hornvine_lf4_r1", CubeListBuilder.create().texOffs(108, 86).addBox(-0.5F, -0.75F, -0.025F, 1.0F, 1.5F, 0.05F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-9.0061F, -13.2359F, -1.595F, 2.5016F, 0.0558F, 2.7196F));
		head.addOrReplaceChild("hornvine_lf3_r1", CubeListBuilder.create().texOffs(16, 85).addBox(-0.75F, -1.0F, -0.025F, 1.5F, 2.0F, 0.05F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-7.5128F, -11.5588F, 0.9101F, 0.2017F, -0.4968F, 1.01F));
		head.addOrReplaceChild("hornvine_lf2_r1", CubeListBuilder.create().texOffs(20, 85).addBox(-0.75F, -1.25F, -0.025F, 1.5F, 2.5F, 0.05F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-12.6082F, -9.4299F, 2.0416F, -0.4444F, 0.4111F, -1.2184F));
		head.addOrReplaceChild("hornvine_lf1_r1", CubeListBuilder.create().texOffs(108, 86).addBox(-0.5F, -0.75F, -0.025F, 1.0F, 1.5F, 0.05F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-12.0779F, -6.7138F, -1.1875F, 2.7283F, 0.4719F, 1.6654F));
		head.addOrReplaceChild("hornvine_lf0_r1", CubeListBuilder.create().texOffs(16, 85).addBox(-0.75F, -1.0F, -0.025F, 1.5F, 2.0F, 0.05F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-9.6608F, -4.4164F, -2.8341F, 1.7547F, 0.4611F, 0.7764F));
		head.addOrReplaceChild("hornvine_7_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -1.125F, -0.25F, 0.5F, 2.25F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-9.059F, -12.818F, -1.1201F, 0.2887F, 0.0F, -0.905F));
		head.addOrReplaceChild("hornvine_6_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -1.375F, -0.25F, 0.5F, 2.75F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-8.3751F, -11.6204F, 0.2342F, 1.0487F, 0.0F, 0.0925F));
		head.addOrReplaceChild("hornvine_5_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -1.0001F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-9.0703F, -10.593F, 1.7713F, 0.547F, 0.0F, 0.9977F));
		head.addOrReplaceChild("hornvine_4_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -0.9999F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-10.4405F, -9.7422F, 2.1628F, -0.0831F, 0.0F, 1.0305F));
		head.addOrReplaceChild("hornvine_3_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -1.375F, -0.25F, 0.5F, 2.75F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-11.6313F, -8.5697F, 1.2136F, -0.7929F, 0.0F, 0.559F));
		head.addOrReplaceChild("hornvine_2_r1", CubeListBuilder.create().texOffs(54, 84).addBox(-0.375F, -1.625F, -0.375F, 0.75F, 3.25F, 0.75F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-11.5287F, -6.8605F, -0.5548F, -0.6691F, 0.0F, -0.522F));
		head.addOrReplaceChild("hornvine_1_r1", CubeListBuilder.create().texOffs(84, 83).addBox(-0.375F, -1.5F, -0.375F, 0.75F, 3.0F, 0.75F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-10.004F, -4.9923F, -1.7235F, -0.2088F, 0.0F, -0.8237F));
		head.addOrReplaceChild("hornvine_0_r1", CubeListBuilder.create().texOffs(81, 83).addBox(-0.375F, -1.375F, -0.375F, 0.75F, 2.75F, 0.75F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-7.9703F, -3.55F, -1.7009F, 0.245F, 0.0F, -1.0961F));
		head.addOrReplaceChild("horn_t_r1", CubeListBuilder.create().texOffs(71, 84).addBox(-0.25F, -0.875F, -0.25F, 0.5F, 1.75F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-7.275F, -18.95F, -0.225F, 0.0372F, -0.6069F, 0.3877F));
		head.addOrReplaceChild("horn_5_r1", CubeListBuilder.create().texOffs(37, 85).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-7.875F, -17.55F, -0.15F, 0.0746F, -0.6109F, 0.3661F));
		head.addOrReplaceChild("horn_4_r1", CubeListBuilder.create().texOffs(30, 80).addBox(-0.75F, -1.5F, -0.75F, 1.5F, 3.0F, 1.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-8.8F, -15.5F, 0.05F, 0.1277F, -0.6122F, 0.3588F));
		head.addOrReplaceChild("horn_3_r1", CubeListBuilder.create().texOffs(76, 77).addBox(-1.125F, -1.875F, -1.125F, 2.25F, 3.75F, 2.25F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-9.8F, -12.5F, 0.35F, 0.1066F, -0.6367F, 0.1675F));
		head.addOrReplaceChild("horn_2_r1", CubeListBuilder.create().texOffs(70, 67).addBox(-1.375F, -2.0F, -1.375F, 2.75F, 4.0F, 2.75F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-9.95F, -9.0F, 0.55F, 0.0342F, -0.6375F, -0.1584F));
		head.addOrReplaceChild("horn_1_r1", CubeListBuilder.create().texOffs(50, 67).addBox(-1.5F, -1.625F, -1.5F, 3.0F, 3.25F, 3.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-8.85F, -5.95F, 0.55F, -0.0391F, -0.5614F, -0.5764F));
		head.addOrReplaceChild("horn_0_r1", CubeListBuilder.create().texOffs(66, 74).addBox(-1.25F, -1.625F, -1.25F, 2.5F, 3.25F, 2.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.6F, -4.35F, 0.4F, -0.0704F, -0.1893F, -1.3125F));
		head.addOrReplaceChild("temple_2_r1", CubeListBuilder.create().texOffs(46, 74).addBox(-2.75F, -0.75F, -2.25F, 5.5F, 1.5F, 4.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-6.1F, -4.3F, 0.3F, -3.1416F, -1.0472F, -1.5708F));
		head.addOrReplaceChild("temple_1_r1", CubeListBuilder.create().texOffs(26, 74).addBox(-2.75F, -0.75F, -2.25F, 5.5F, 1.5F, 4.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-6.1F, -4.3F, 0.3F, -3.1416F, 0.0F, -1.5708F));
		head.addOrReplaceChild("temple_0_r1", CubeListBuilder.create().texOffs(6, 74).addBox(-2.75F, -0.75F, -2.25F, 5.5F, 1.5F, 4.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-6.1F, -4.3F, 0.3F, -3.1416F, 1.0472F, -1.5708F));
		head.addOrReplaceChild("rim_5_m_r1", CubeListBuilder.create().texOffs(45, 85).addBox(-0.375F, -0.875F, -0.3749F, 0.75F, 1.75F, 0.75F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.8224F, -8.3366F, 5.007F, -2.566F, -1.3636F, 2.5348F));
		head.addOrReplaceChild("rim_5_r1", CubeListBuilder.create().texOffs(36, 80).addBox(-0.625F, -1.25F, -0.625F, 1.25F, 2.5F, 1.25F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.7593F, -6.7977F, 4.8335F, -2.566F, -1.3636F, 2.5348F));
		head.addOrReplaceChild("rim_4_m_r1", CubeListBuilder.create().texOffs(33, 85).addBox(-0.5F, -1.0F, -0.5F, 1.0F, 2.0F, 1.0F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.8571F, -10.2045F, 3.9942F, -0.4599F, -1.3765F, 0.3693F));
		head.addOrReplaceChild("rim_4_r1", CubeListBuilder.create().texOffs(121, 74).addBox(-0.75F, -2.125F, -0.75F, 1.5F, 4.25F, 1.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-3.6461F, -7.6726F, 3.7756F, -0.4599F, -1.3765F, 0.3693F));
		head.addOrReplaceChild("rim_3_m_r1", CubeListBuilder.create().texOffs(45, 85).addBox(-0.375F, -0.875F, -0.375F, 0.75F, 1.75F, 0.75F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.0773F, -8.7338F, 2.0139F, -0.0891F, -1.0455F, -0.0337F));
		head.addOrReplaceChild("rim_3_r1", CubeListBuilder.create().texOffs(36, 80).addBox(-0.625F, -1.375F, -0.625F, 1.25F, 2.75F, 1.25F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.884F, -6.9962F, 1.9358F, -0.0891F, -1.0455F, -0.0337F));
		head.addOrReplaceChild("rim_2_m_r1", CubeListBuilder.create().texOffs(45, 85).addBox(-0.375F, -0.875F, -0.375F, 0.75F, 1.75F, 0.75F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.8938F, -7.7409F, -2.1382F, 0.0633F, -0.6971F, -0.1498F));
		head.addOrReplaceChild("rim_2_r1", CubeListBuilder.create().texOffs(36, 80).addBox(-0.625F, -0.875F, -0.625F, 1.25F, 1.75F, 1.25F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.7577F, -6.4998F, -2.0776F, 0.0633F, -0.6971F, -0.1498F));
		head.addOrReplaceChild("rim_1_m_r1", CubeListBuilder.create().texOffs(45, 85).addBox(-0.375F, -0.875F, -0.375F, 0.75F, 1.75F, 0.75F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.5169F, -9.5281F, -4.1913F, 0.0972F, -0.3475F, -0.1102F));
		head.addOrReplaceChild("rim_1_r1", CubeListBuilder.create().texOffs(36, 80).addBox(-0.625F, -1.75F, -0.625F, 1.25F, 3.5F, 1.25F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.3523F, -7.3934F, -3.9951F, 0.0972F, -0.3475F, -0.1102F));
		head.addOrReplaceChild("rim_0_m_r1", CubeListBuilder.create().texOffs(125, 84).addBox(-0.375F, -0.7499F, -0.375F, 0.75F, 1.5F, 0.75F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-1.9924F, -8.2559F, -4.9314F, 0.1107F, 0.0F, -0.0449F));
		head.addOrReplaceChild("rim_0_r1", CubeListBuilder.create().texOffs(107, 82).addBox(-0.5F, -1.25F, -0.5F, 1.0F, 2.5F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-1.9277F, -6.8163F, -4.7712F, 0.1107F, 0.0F, -0.0449F));
		head.addOrReplaceChild("post_r1", CubeListBuilder.create().texOffs(121, 66).addBox(-0.8F, -3.2F, -0.8F, 1.6F, 6.4F, 1.6F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-4.75F, -3.0F, -4.3F, 0.0F, -0.7854F, 0.0F));
		head.addOrReplaceChild("wall_corner_r1", CubeListBuilder.create().texOffs(42, 67).addBox(-1.5F, -3.0F, -0.5F, 3.0F, 6.0F, 1.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.6F, -3.2F, 4.3F, 0.0F, 0.7854F, 0.0F));
	}

	private static void halo_0(PartDefinition halo) {
		halo.addOrReplaceChild("halo_lf2_r1", CubeListBuilder.create().texOffs(20, 85).addBox(-0.75F, -1.25F, -0.025F, 1.5F, 2.5F, 0.05F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(5.8092F, -0.3457F, -1.5566F, 2.863F, -0.508F, -1.8251F));
		halo.addOrReplaceChild("halo_lf1_r1", CubeListBuilder.create().texOffs(20, 85).addBox(-0.7499F, -1.25F, -0.025F, 1.5F, 2.5F, 0.05F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(1.0443F, -0.3457F, 5.9228F, -1.5411F, -0.4158F, 1.9069F));
		halo.addOrReplaceChild("halo_lf0_r1", CubeListBuilder.create().texOffs(20, 85).addBox(-0.75F, -1.25F, -0.025F, 1.5F, 2.5F, 0.05F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.8658F, -0.3457F, -4.6071F, 2.2052F, 0.4884F, 1.5599F));
		halo.addOrReplaceChild("halo_th7_r1", CubeListBuilder.create().texOffs(96, 86).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(1.8622F, 0.2011F, -5.1165F, 1.0293F, 0.0F, 2.4917F));
		halo.addOrReplaceChild("halo_th6_r1", CubeListBuilder.create().texOffs(96, 86).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(5.0857F, -0.2147F, -2.3715F, 0.4103F, 0.0F, 1.2023F));
		halo.addOrReplaceChild("halo_th5_r1", CubeListBuilder.create().texOffs(98, 86).addBox(-0.25F, -1.125F, -0.25F, 0.5F, 2.25F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(5.4166F, -0.0766F, 1.9715F, -0.3473F, 0.0F, 1.4648F));
		halo.addOrReplaceChild("halo_th4_r1", CubeListBuilder.create().texOffs(96, 86).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(2.3011F, 0.2011F, 4.9347F, -0.9728F, 0.0F, 2.3876F));
		halo.addOrReplaceChild("halo_th3_r1", CubeListBuilder.create().texOffs(96, 86).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-1.9192F, -0.2147F, 5.2731F, -1.0907F, 0.0F, -0.7739F));
		halo.addOrReplaceChild("halo_th2_r1", CubeListBuilder.create().texOffs(98, 86).addBox(-0.25F, -1.125F, -0.25F, 0.5F, 2.25F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-5.4166F, -0.0766F, 1.9715F, -0.3473F, 0.0F, -1.4648F));
		halo.addOrReplaceChild("halo_th1_r1", CubeListBuilder.create().texOffs(96, 86).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.9347F, 0.2011F, -2.3011F, 0.3956F, 0.0F, -2.0317F));
		halo.addOrReplaceChild("halo_th0_r1", CubeListBuilder.create().texOffs(96, 86).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-1.9192F, -0.2147F, -5.2731F, 1.0907F, 0.0F, -0.7739F));
		halo.addOrReplaceChild("halo_2_r1", CubeListBuilder.create().texOffs(42, 55).addBox(-5.25F, -0.5F, -5.25F, 10.5F, 1.0F, 10.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, 1.0472F, 0.0F));
		halo.addOrReplaceChild("halo_1_r1", CubeListBuilder.create().texOffs(0, 44).addBox(-5.25F, -0.5F, -5.25F, 10.5F, 1.0F, 10.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, 0.5236F, 0.0F));
	}

	private static void halo_gem_0(PartDefinition halo_gem) {
		halo_gem.addOrReplaceChild("halo_gem_t_r1", CubeListBuilder.create().texOffs(46, 80).addBox(-0.375F, -2.125F, -0.375F, 0.75F, 4.25F, 0.75F, new CubeDeformation(0.02F)) .texOffs(23, 80).addBox(-0.875F, -1.5F, -0.875F, 1.75F, 3.0F, 1.75F, new CubeDeformation(0.0F)) .texOffs(13, 80).addBox(-1.25F, -0.875F, -1.25F, 2.5F, 1.75F, 2.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, -0.7854F, 0.0F));
	}

	private static void crown_0(PartDefinition crown) {
		crown.addOrReplaceChild("crowndrop_1_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(4.3813F, 2.1F, -2.6885F, -0.5193F, 0.0F, 2.9028F));
		crown.addOrReplaceChild("crowndrop_0_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -1.0F, -0.25F, 0.5F, 2.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(4.2516F, 0.8F, -2.7163F, 0.3213F, 0.0F, 3.1316F));
		crown.addOrReplaceChild("crownvine_lf2_r1", CubeListBuilder.create().texOffs(20, 85).addBox(-0.75F, -1.25F, -0.025F, 1.5F, 2.5F, 0.05F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(5.7736F, -1.3402F, -1.9636F, 2.9834F, -0.4764F, -2.2832F));
		crown.addOrReplaceChild("crownvine_lf1_r1", CubeListBuilder.create().texOffs(108, 86).addBox(-0.5F, -0.7499F, -0.025F, 1.0F, 1.5F, 0.05F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.7168F, -1.4321F, 5.2179F, -0.8915F, -0.1292F, -0.0867F));
		crown.addOrReplaceChild("crownvine_lf0_r1", CubeListBuilder.create().texOffs(16, 85).addBox(-0.75F, -1.0F, -0.025F, 1.5F, 2.0F, 0.05F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.0733F, -1.8244F, 3.4879F, -0.4824F, 0.166F, -0.6267F));
		crown.addOrReplaceChild("crownvine_6_r1", CubeListBuilder.create().texOffs(57, 84).addBox(-0.25F, -1.75F, -0.25F, 0.5F, 3.5F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(4.7608F, -0.95F, -0.2831F, 1.6798F, 0.2892F, -1.5708F));
		crown.addOrReplaceChild("crownvine_5_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -1.25F, -0.25F, 0.5F, 2.5F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(4.2492F, -0.9259F, 2.2436F, 1.0493F, 0.0F, 0.6207F));
		crown.addOrReplaceChild("crownvine_4_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -0.75F, -0.25F, 0.5F, 1.5F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(3.5597F, -0.2783F, 3.7051F, 0.8523F, 0.0F, 1.111F));
		crown.addOrReplaceChild("crownvine_3_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -1.375F, -0.25F, 0.5F, 2.75F, 0.5F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(2.017F, -0.5523F, 4.4152F, 0.2034F, 0.0F, 1.93F));
		crown.addOrReplaceChild("crownvine_2_r1", CubeListBuilder.create().texOffs(87, 83).addBox(-0.25F, -1.5F, -0.25F, 0.5F, 3.0F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-0.4854F, -0.4F, 4.8056F, 0.0884F, 0.0F, 1.1414F));
		crown.addOrReplaceChild("crownvine_1_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -0.5F, -0.25F, 0.5F, 1.0F, 0.5F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-2.1316F, 0.0759F, 4.6991F, -0.5792F, 0.0F, 1.9246F));
		crown.addOrReplaceChild("crownvine_0_r1", CubeListBuilder.create().texOffs(126, 80).addBox(-0.25F, -1.125F, -0.25F, 0.5F, 2.25F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.0531F, -0.5741F, 3.7591F, -0.731F, 0.0F, 2.3026F));
		crown.addOrReplaceChild("cr_7u_c_r1", CubeListBuilder.create().texOffs(49, 80).addBox(-0.375F, -1.625F, -0.2F, 0.75F, 3.25F, 0.4F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(3.449F, -1.7949F, -3.449F, 3.0618F, 0.7854F, 3.1416F));
		crown.addOrReplaceChild("cr_7u_r1", CubeListBuilder.create().texOffs(0, 81).addBox(-1.25F, -1.6249F, -0.25F, 2.5F, 3.25F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(3.4518F, -1.8448F, -3.4518F, 3.0618F, 0.7854F, -3.1416F));
		crown.addOrReplaceChild("cr_6u_c_r1", CubeListBuilder.create().texOffs(49, 80).addBox(-0.375F, -2.125F, -0.2F, 0.75F, 4.25F, 0.4F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(4.9813F, -3.0908F, 0.0F, -0.0798F, 1.5708F, 0.0F));
		crown.addOrReplaceChild("cr_6u_r1", CubeListBuilder.create().texOffs(6, 80).addBox(-1.5F, -2.125F, -0.25F, 3.0F, 4.25F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(4.9852F, -3.1406F, 0.0F, -0.0798F, 1.5708F, 0.0F));
		crown.addOrReplaceChild("cr_6_g_r1", CubeListBuilder.create().texOffs(104, 86).addBox(-0.6F, -0.6F, -0.3F, 1.2F, 1.2F, 0.6F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(5.25F, -0.3F, 0.0F, 1.5708F, 0.7854F, 1.5708F));
		crown.addOrReplaceChild("cr_6_f_r1", CubeListBuilder.create().texOffs(65, 84).addBox(-1.05F, -1.05F, -0.4F, 2.1F, 2.1F, 0.8F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(4.75F, -0.3F, 0.0F, 1.5708F, 0.7854F, 1.5708F));
		crown.addOrReplaceChild("cr_5u_c_r1", CubeListBuilder.create().texOffs(49, 80).addBox(-0.375F, -1.625F, -0.2F, 0.75F, 3.25F, 0.4F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(3.449F, -1.7949F, 3.449F, -0.0798F, 0.7854F, 0.0F));
		crown.addOrReplaceChild("cr_5u_r1", CubeListBuilder.create().texOffs(120, 80).addBox(-1.25F, -1.6249F, -0.25F, 2.5F, 3.25F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(3.4518F, -1.8448F, 3.4518F, -0.0798F, 0.7854F, 0.0F));
		crown.addOrReplaceChild("cr_4u_c_r1", CubeListBuilder.create().texOffs(49, 80).addBox(-0.375F, -2.125F, -0.2F, 0.75F, 4.25F, 0.4F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, -3.0908F, 4.9813F, -0.0798F, 0.0F, 0.0F));
		crown.addOrReplaceChild("cr_4u_r1", CubeListBuilder.create().texOffs(113, 77).addBox(-1.5F, -2.125F, -0.25F, 3.0F, 4.25F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -3.1406F, 4.9852F, -0.0798F, 0.0F, 0.0F));
		crown.addOrReplaceChild("cr_4_g_r1", CubeListBuilder.create().texOffs(104, 86).addBox(-0.6F, -0.6F, -0.3F, 1.2F, 1.2F, 0.6F, new CubeDeformation(0.06F)) .texOffs(65, 84).addBox(-1.05F, -1.05F, -0.9F, 2.1F, 2.1F, 0.8F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, -0.3F, 5.25F, 0.0F, 0.0F, 0.7854F));
		crown.addOrReplaceChild("cr_3u_c_r1", CubeListBuilder.create().texOffs(49, 80).addBox(-0.375F, -1.625F, -0.2F, 0.75F, 3.25F, 0.4F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.449F, -1.7949F, 3.449F, -0.0798F, -0.7854F, 0.0F));
		crown.addOrReplaceChild("cr_3u_r1", CubeListBuilder.create().texOffs(67, 80).addBox(-1.25F, -1.6249F, -0.25F, 2.5F, 3.25F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.4518F, -1.8448F, 3.4518F, -0.0798F, -0.7854F, 0.0F));
		crown.addOrReplaceChild("cr_2u_c_r1", CubeListBuilder.create().texOffs(49, 80).addBox(-0.375F, -2.125F, -0.2F, 0.75F, 4.25F, 0.4F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(-4.9813F, -3.0908F, 0.0F, -0.0798F, -1.5708F, 0.0F));
		crown.addOrReplaceChild("cr_2u_r1", CubeListBuilder.create().texOffs(106, 77).addBox(-1.5F, -2.125F, -0.25F, 3.0F, 4.25F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.9852F, -3.1406F, 0.0F, -0.0798F, -1.5708F, 0.0F));
		crown.addOrReplaceChild("cr_2_g_r1", CubeListBuilder.create().texOffs(104, 86).addBox(-0.6F, -0.6F, -0.3F, 1.2F, 1.2F, 0.6F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-5.25F, -0.3F, 0.0F, -1.5708F, -0.7854F, 1.5708F));
		crown.addOrReplaceChild("cr_2_f_r1", CubeListBuilder.create().texOffs(65, 84).addBox(-1.05F, -1.05F, -0.4F, 2.1F, 2.1F, 0.8F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-4.75F, -0.3F, 0.0F, -1.5708F, -0.7854F, 1.5708F));
		crown.addOrReplaceChild("cr_1u_c_r1", CubeListBuilder.create().texOffs(49, 80).addBox(-0.375F, -1.625F, -0.2F, 0.75F, 3.25F, 0.4F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(-3.449F, -1.7949F, -3.449F, 3.0618F, -0.7854F, 3.1416F));
		crown.addOrReplaceChild("cr_1u_r1", CubeListBuilder.create().texOffs(61, 80).addBox(-1.25F, -1.6249F, -0.25F, 2.5F, 3.25F, 0.5F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(-3.4518F, -1.8448F, -3.4518F, 3.0618F, -0.7854F, 3.1416F));
		crown.addOrReplaceChild("cr_0u_c_r1", CubeListBuilder.create().texOffs(49, 80).addBox(-0.375F, -2.125F, -0.2F, 0.75F, 4.25F, 0.4F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, -3.0908F, -4.9813F, 3.0618F, 0.0F, 3.1416F));
		crown.addOrReplaceChild("cr_0u_r1", CubeListBuilder.create().texOffs(99, 77).addBox(-1.5F, -2.125F, -0.25F, 3.0F, 4.25F, 0.5F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -3.1406F, -4.9852F, 3.0618F, 0.0F, 3.1416F));
		crown.addOrReplaceChild("cr_0_g_r1", CubeListBuilder.create().texOffs(104, 86).addBox(-0.6F, -0.6F, -0.3F, 1.2F, 1.2F, 0.6F, new CubeDeformation(0.06F)), PartPose.offsetAndRotation(0.0F, -0.3F, -5.25F, -3.1416F, 0.0F, 2.3562F));
		crown.addOrReplaceChild("cr_0_f_r1", CubeListBuilder.create().texOffs(65, 84).addBox(-1.05F, -1.05F, -0.4F, 2.1F, 2.1F, 0.8F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, -0.3F, -4.75F, -3.1416F, 0.0F, 2.3562F));
		crown.addOrReplaceChild("crown_1_r1", CubeListBuilder.create().texOffs(0, 56).addBox(-5.0F, -0.5F, -5.0F, 10.0F, 1.0F, 10.0F, new CubeDeformation(0.02F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, 0.7854F, 0.0F));
	}

	private static void crown_gem_0(PartDefinition crown_gem) {
		crown_gem.addOrReplaceChild("crown_gem_t_r1", CubeListBuilder.create().texOffs(52, 80).addBox(-0.25F, -2.125F, -0.25F, 0.5F, 4.25F, 0.5F, new CubeDeformation(0.0F)) .texOffs(41, 80).addBox(-0.625F, -1.5F, -0.625F, 1.25F, 3.0F, 1.25F, new CubeDeformation(0.06F)) .texOffs(95, 82).addBox(-0.875F, -0.875F, -0.875F, 1.75F, 1.75F, 1.75F, new CubeDeformation(0.04F)), PartPose.offsetAndRotation(0.0F, 0.0F, 0.0F, 0.0F, -0.7854F, 0.0F));
	}
}
