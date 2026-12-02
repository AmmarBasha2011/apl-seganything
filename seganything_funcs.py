"""مولّد تلقائياً — مكتبة seganything لـ APL.

تقطيع الصور من Meta.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية segment_anything، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEGANYTHING_FUNCS = {
    "تقطيع_اوتوماتيك_ماسك_جينيراتور_سام_اوتوماتيك_ماسك_جينيراتور": "segment_anything.automatic_mask_generator.SamAutomaticMaskGenerator",
    "تقطيع_اوتوماتيك_ماسك_جينيراتور_سام_اوتوماتيك_ماسك_جينيراتور_بوستبروسيس_سمال_ريجيونس": "segment_anything.automatic_mask_generator.SamAutomaticMaskGenerator.postprocess_small_regions",
    "تقطيع_اوتوماتيك_ماسك_جينيراتور_سام_اوتوماتيك_ماسك_جينيراتور_جينيرات": "segment_anything.automatic_mask_generator.SamAutomaticMaskGenerator.generate",
    "تقطيع_بريديكتور_سام_بريديكتور": "segment_anything.predictor.SamPredictor",
    "تقطيع_بريديكتور_سام_بريديكتور_بريديكت": "segment_anything.predictor.SamPredictor.predict",
    "تقطيع_بريديكتور_سام_بريديكتور_بريديكت_تورتش": "segment_anything.predictor.SamPredictor.predict_torch",
    "تقطيع_بريديكتور_سام_بريديكتور_جلب_يماج_يمبيدينج": "segment_anything.predictor.SamPredictor.get_image_embedding",
    "تقطيع_بريديكتور_سام_بريديكتور_ريسيت_يماج": "segment_anything.predictor.SamPredictor.reset_image",
    "تقطيع_بريديكتور_سام_بريديكتور_ضبط_تورتش_يماج": "segment_anything.predictor.SamPredictor.set_torch_image",
    "تقطيع_بريديكتور_سام_بريديكتور_ضبط_يماج": "segment_anything.predictor.SamPredictor.set_image",
    "تقطيع_موديلينج_برومبت_ينكودير_برومبت_ينكودير": "segment_anything.modeling.prompt_encoder.PromptEncoder",
    "تقطيع_موديلينج_برومبت_ينكودير_برومبت_ينكودير_جلب_دينس_بي": "segment_anything.modeling.prompt_encoder.PromptEncoder.get_dense_pe",
    "تقطيع_موديلينج_برومبت_ينكودير_برومبت_ينكودير_فوروارد": "segment_anything.modeling.prompt_encoder.PromptEncoder.forward",
    "تقطيع_موديلينج_برومبت_ينكودير_بوسيتيون_يمبيدينج_عشوائي": "segment_anything.modeling.prompt_encoder.PositionEmbeddingRandom",
    "تقطيع_موديلينج_برومبت_ينكودير_بوسيتيون_يمبيدينج_عشوائي_فوروارد": "segment_anything.modeling.prompt_encoder.PositionEmbeddingRandom.forward",
    "تقطيع_موديلينج_برومبت_ينكودير_بوسيتيون_يمبيدينج_عشوائي_فوروارد_ويث_كوردس": "segment_anything.modeling.prompt_encoder.PositionEmbeddingRandom.forward_with_coords",
    "تقطيع_موديلينج_ترانسفورمير_اتينتيون": "segment_anything.modeling.transformer.Attention",
    "تقطيع_موديلينج_ترانسفورمير_اتينتيون_فوروارد": "segment_anything.modeling.transformer.Attention.forward",
    "تقطيع_موديلينج_ترانسفورمير_تو_وي_اتينتيون_بلوك": "segment_anything.modeling.transformer.TwoWayAttentionBlock",
    "تقطيع_موديلينج_ترانسفورمير_تو_وي_اتينتيون_بلوك_فوروارد": "segment_anything.modeling.transformer.TwoWayAttentionBlock.forward",
    "تقطيع_موديلينج_ترانسفورمير_تو_وي_ترانسفورمير": "segment_anything.modeling.transformer.TwoWayTransformer",
    "تقطيع_موديلينج_ترانسفورمير_تو_وي_ترانسفورمير_فوروارد": "segment_anything.modeling.transformer.TwoWayTransformer.forward",
    "تقطيع_موديلينج_سام_سام": "segment_anything.modeling.sam.Sam",
    "تقطيع_موديلينج_سام_سام_بريبروسيس": "segment_anything.modeling.sam.Sam.preprocess",
    "تقطيع_موديلينج_سام_سام_بوستبروسيس_ماسكس": "segment_anything.modeling.sam.Sam.postprocess_masks",
    "تقطيع_موديلينج_سام_سام_فوروارد": "segment_anything.modeling.sam.Sam.forward",
    "تقطيع_موديلينج_كومون_MLP_بلوك": "segment_anything.modeling.common.MLPBlock",
    "تقطيع_موديلينج_كومون_MLP_بلوك_فوروارد": "segment_anything.modeling.common.MLPBlock.forward",
    "تقطيع_موديلينج_كومون_لير_نورم_2_د": "segment_anything.modeling.common.LayerNorm2d",
    "تقطيع_موديلينج_كومون_لير_نورم_2_د_فوروارد": "segment_anything.modeling.common.LayerNorm2d.forward",
    "تقطيع_موديلينج_ماسك_ديكودير_MLP": "segment_anything.modeling.mask_decoder.MLP",
    "تقطيع_موديلينج_ماسك_ديكودير_MLP_فوروارد": "segment_anything.modeling.mask_decoder.MLP.forward",
    "تقطيع_موديلينج_ماسك_ديكودير_ماسك_ديكودير": "segment_anything.modeling.mask_decoder.MaskDecoder",
    "تقطيع_موديلينج_ماسك_ديكودير_ماسك_ديكودير_بريديكت_ماسكس": "segment_anything.modeling.mask_decoder.MaskDecoder.predict_masks",
    "تقطيع_موديلينج_ماسك_ديكودير_ماسك_ديكودير_فوروارد": "segment_anything.modeling.mask_decoder.MaskDecoder.forward",
    "تقطيع_موديلينج_يماج_ينكودير_أضف_ديكومبوسيد_ريل_بوس": "segment_anything.modeling.image_encoder.add_decomposed_rel_pos",
    "تقطيع_موديلينج_يماج_ينكودير_اتينتيون": "segment_anything.modeling.image_encoder.Attention",
    "تقطيع_موديلينج_يماج_ينكودير_اتينتيون_فوروارد": "segment_anything.modeling.image_encoder.Attention.forward",
    "تقطيع_موديلينج_يماج_ينكودير_باتش_يمبيد": "segment_anything.modeling.image_encoder.PatchEmbed",
    "تقطيع_موديلينج_يماج_ينكودير_باتش_يمبيد_فوروارد": "segment_anything.modeling.image_encoder.PatchEmbed.forward",
    "تقطيع_موديلينج_يماج_ينكودير_بلوك": "segment_anything.modeling.image_encoder.Block",
    "تقطيع_موديلينج_يماج_ينكودير_بلوك_فوروارد": "segment_anything.modeling.image_encoder.Block.forward",
    "تقطيع_موديلينج_يماج_ينكودير_جلب_ريل_بوس": "segment_anything.modeling.image_encoder.get_rel_pos",
    "تقطيع_موديلينج_يماج_ينكودير_نافذة_قسّم": "segment_anything.modeling.image_encoder.window_partition",
    "تقطيع_موديلينج_يماج_ينكودير_نافذة_ونبارتيتيون": "segment_anything.modeling.image_encoder.window_unpartition",
    "تقطيع_موديلينج_يماج_ينكودير_يماج_ينكودير_في_T": "segment_anything.modeling.image_encoder.ImageEncoderViT",
    "تقطيع_موديلينج_يماج_ينكودير_يماج_ينكودير_في_T_فوروارد": "segment_anything.modeling.image_encoder.ImageEncoderViT.forward",
    "تقطيع_وتيلس_امج_احذف_سمال_ريجيونس": "segment_anything.utils.amg.remove_small_regions",
    "تقطيع_وتيلس_امج_اري_فروم_رل": "segment_anything.utils.amg.area_from_rle",
    "تقطيع_وتيلس_امج_باتش_مكرر": "segment_anything.utils.amg.batch_iterator",
    "تقطيع_وتيلس_امج_باتشيد_ماسك_إلى_بوكس": "segment_anything.utils.amg.batched_mask_to_box",
    "تقطيع_وتيلس_امج_بوكس_كسيكسي_إلى_كسيوه": "segment_anything.utils.amg.box_xyxy_to_xywh",
    "تقطيع_وتيلس_امج_بويلد_بوينت_جريد": "segment_anything.utils.amg.build_point_grid",
    "تقطيع_وتيلس_امج_بويلد_كل_لير_بوينت_جريدس": "segment_anything.utils.amg.build_all_layer_point_grids",
    "تقطيع_وتيلس_امج_جينيرات_كروب_بوكسيس": "segment_anything.utils.amg.generate_crop_boxes",
    "تقطيع_وتيلس_امج_رل_إلى_ماسك": "segment_anything.utils.amg.rle_to_mask",
    "تقطيع_وتيلس_امج_كالكولات_ستابيليتي_سكور": "segment_anything.utils.amg.calculate_stability_score",
    "تقطيع_وتيلس_امج_كوكو_ينكود_رل": "segment_anything.utils.amg.coco_encode_rle",
    "تقطيع_وتيلس_امج_ماسك_إلى_رل_بيتورتش": "segment_anything.utils.amg.mask_to_rle_pytorch",
    "تقطيع_وتيلس_امج_ماسك_بيانات": "segment_anything.utils.amg.MaskData",
    "تقطيع_وتيلس_امج_ماسك_بيانات_إلى_نومبي": "segment_anything.utils.amg.MaskData.to_numpy",
    "تقطيع_وتيلس_امج_ماسك_بيانات_صفّي": "segment_anything.utils.amg.MaskData.filter",
    "تقطيع_وتيلس_امج_ماسك_بيانات_عناصر": "segment_anything.utils.amg.MaskData.items",
    "تقطيع_وتيلس_امج_ماسك_بيانات_كات": "segment_anything.utils.amg.MaskData.cat",
    "تقطيع_وتيلس_امج_ونكروب_بوكسيس_كسيكسي": "segment_anything.utils.amg.uncrop_boxes_xyxy",
    "تقطيع_وتيلس_امج_ونكروب_بوينتس": "segment_anything.utils.amg.uncrop_points",
    "تقطيع_وتيلس_امج_ونكروب_ماسكس": "segment_anything.utils.amg.uncrop_masks",
    "تقطيع_وتيلس_امج_يس_بوكس_نير_كروب_يدج": "segment_anything.utils.amg.is_box_near_crop_edge",
    "تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد": "segment_anything.utils.transforms.ResizeLongestSide",
    "تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد_ابلي_بوكسيس": "segment_anything.utils.transforms.ResizeLongestSide.apply_boxes",
    "تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد_ابلي_بوكسيس_تورتش": "segment_anything.utils.transforms.ResizeLongestSide.apply_boxes_torch",
    "تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد_ابلي_كوردس": "segment_anything.utils.transforms.ResizeLongestSide.apply_coords",
    "تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد_ابلي_كوردس_تورتش": "segment_anything.utils.transforms.ResizeLongestSide.apply_coords_torch",
    "تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد_ابلي_يماج": "segment_anything.utils.transforms.ResizeLongestSide.apply_image",
    "تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد_ابلي_يماج_تورتش": "segment_anything.utils.transforms.ResizeLongestSide.apply_image_torch",
    "تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد_جلب_بريبروسيس_شاب": "segment_anything.utils.transforms.ResizeLongestSide.get_preprocess_shape",
    "تقطيع_وتيلس_ونكس_سام_ونكس_موديل": "segment_anything.utils.onnx.SamOnnxModel",
    "تقطيع_وتيلس_ونكس_سام_ونكس_موديل_ريسيز_الأطول_يماج_حجم": "segment_anything.utils.onnx.SamOnnxModel.resize_longest_image_size",
    "تقطيع_وتيلس_ونكس_سام_ونكس_موديل_سيليكت_ماسكس": "segment_anything.utils.onnx.SamOnnxModel.select_masks",
    "تقطيع_وتيلس_ونكس_سام_ونكس_موديل_فوروارد": "segment_anything.utils.onnx.SamOnnxModel.forward",
    "تقطيع_وتيلس_ونكس_سام_ونكس_موديل_ماسك_بوستبروسيسينج": "segment_anything.utils.onnx.SamOnnxModel.mask_postprocessing",
}

SEGANYTHING_CONSTS = {
}

IMPORT_MODULES = ['segment_anything', 'segment_anything.automatic_mask_generator', 'segment_anything.build_sam', 'segment_anything.modeling.common', 'segment_anything.modeling.image_encoder', 'segment_anything.modeling.mask_decoder', 'segment_anything.modeling.prompt_encoder', 'segment_anything.modeling.sam', 'segment_anything.modeling.transformer', 'segment_anything.predictor', 'segment_anything.utils.amg', 'segment_anything.utils.onnx', 'segment_anything.utils.transforms']
IMPORT_CHECK = r"(?<![\w.])(?:segment_anything)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEGANYTHING_HELP = [
    "# seganything - تقطيع الصور من Meta",
]

_SEGANYTHING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _seganything_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEGANYTHING_CONSTS:
        return SEGANYTHING_CONSTS[word]
    if word in SEGANYTHING_FUNCS:
        return SEGANYTHING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEGANYTHING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEGANYTHING_TOKEN.sub(_seganything_replace, text)
