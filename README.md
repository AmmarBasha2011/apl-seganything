Last updated: 2026-12-02

# مكتبة seganything للغة APL

تقطيع الصور من Meta. كلمات عربية للغة APL تلف حزمة Python الحقيقية `segment_anything`.

## التثبيت

```
عمار مكتبة تحميل seganything
```

أو من داخل مشروعك:

```apl
استورد seganything
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `segment_anything`، فلازم تكون متسطبة:

```
pip install segment_anything
```

## الكلمات اللي بتضيفها

**81 عنصراً عربياً** (الدوال: 81، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تقطيع_اوتوماتيك_ماسك_جينيراتور_سام_اوتوماتيك_ماسك_جينيراتور` | `segment_anything.automatic_mask_generator.SamAutomaticMaskGenerator` | دالة |
| `تقطيع_اوتوماتيك_ماسك_جينيراتور_سام_اوتوماتيك_ماسك_جينيراتور_بوستبروسيس_سمال_ريجيونس` | `segment_anything.automatic_mask_generator.SamAutomaticMaskGenerator.postprocess_small_regions` | دالة |
| `تقطيع_اوتوماتيك_ماسك_جينيراتور_سام_اوتوماتيك_ماسك_جينيراتور_جينيرات` | `segment_anything.automatic_mask_generator.SamAutomaticMaskGenerator.generate` | دالة |
| `تقطيع_بريديكتور_سام_بريديكتور` | `segment_anything.predictor.SamPredictor` | دالة |
| `تقطيع_بريديكتور_سام_بريديكتور_بريديكت` | `segment_anything.predictor.SamPredictor.predict` | دالة |
| `تقطيع_بريديكتور_سام_بريديكتور_بريديكت_تورتش` | `segment_anything.predictor.SamPredictor.predict_torch` | دالة |
| `تقطيع_بريديكتور_سام_بريديكتور_جلب_يماج_يمبيدينج` | `segment_anything.predictor.SamPredictor.get_image_embedding` | دالة |
| `تقطيع_بريديكتور_سام_بريديكتور_ريسيت_يماج` | `segment_anything.predictor.SamPredictor.reset_image` | دالة |
| `تقطيع_بريديكتور_سام_بريديكتور_ضبط_تورتش_يماج` | `segment_anything.predictor.SamPredictor.set_torch_image` | دالة |
| `تقطيع_بريديكتور_سام_بريديكتور_ضبط_يماج` | `segment_anything.predictor.SamPredictor.set_image` | دالة |
| `تقطيع_موديلينج_برومبت_ينكودير_برومبت_ينكودير` | `segment_anything.modeling.prompt_encoder.PromptEncoder` | دالة |
| `تقطيع_موديلينج_برومبت_ينكودير_برومبت_ينكودير_جلب_دينس_بي` | `segment_anything.modeling.prompt_encoder.PromptEncoder.get_dense_pe` | دالة |
| `تقطيع_موديلينج_برومبت_ينكودير_برومبت_ينكودير_فوروارد` | `segment_anything.modeling.prompt_encoder.PromptEncoder.forward` | دالة |
| `تقطيع_موديلينج_برومبت_ينكودير_بوسيتيون_يمبيدينج_عشوائي` | `segment_anything.modeling.prompt_encoder.PositionEmbeddingRandom` | دالة |
| `تقطيع_موديلينج_برومبت_ينكودير_بوسيتيون_يمبيدينج_عشوائي_فوروارد` | `segment_anything.modeling.prompt_encoder.PositionEmbeddingRandom.forward` | دالة |
| `تقطيع_موديلينج_برومبت_ينكودير_بوسيتيون_يمبيدينج_عشوائي_فوروارد_ويث_كوردس` | `segment_anything.modeling.prompt_encoder.PositionEmbeddingRandom.forward_with_coords` | دالة |
| `تقطيع_موديلينج_ترانسفورمير_اتينتيون` | `segment_anything.modeling.transformer.Attention` | دالة |
| `تقطيع_موديلينج_ترانسفورمير_اتينتيون_فوروارد` | `segment_anything.modeling.transformer.Attention.forward` | دالة |
| `تقطيع_موديلينج_ترانسفورمير_تو_وي_اتينتيون_بلوك` | `segment_anything.modeling.transformer.TwoWayAttentionBlock` | دالة |
| `تقطيع_موديلينج_ترانسفورمير_تو_وي_اتينتيون_بلوك_فوروارد` | `segment_anything.modeling.transformer.TwoWayAttentionBlock.forward` | دالة |
| `تقطيع_موديلينج_ترانسفورمير_تو_وي_ترانسفورمير` | `segment_anything.modeling.transformer.TwoWayTransformer` | دالة |
| `تقطيع_موديلينج_ترانسفورمير_تو_وي_ترانسفورمير_فوروارد` | `segment_anything.modeling.transformer.TwoWayTransformer.forward` | دالة |
| `تقطيع_موديلينج_سام_سام` | `segment_anything.modeling.sam.Sam` | دالة |
| `تقطيع_موديلينج_سام_سام_بريبروسيس` | `segment_anything.modeling.sam.Sam.preprocess` | دالة |
| `تقطيع_موديلينج_سام_سام_بوستبروسيس_ماسكس` | `segment_anything.modeling.sam.Sam.postprocess_masks` | دالة |
| `تقطيع_موديلينج_سام_سام_فوروارد` | `segment_anything.modeling.sam.Sam.forward` | دالة |
| `تقطيع_موديلينج_كومون_MLP_بلوك` | `segment_anything.modeling.common.MLPBlock` | دالة |
| `تقطيع_موديلينج_كومون_MLP_بلوك_فوروارد` | `segment_anything.modeling.common.MLPBlock.forward` | دالة |
| `تقطيع_موديلينج_كومون_لير_نورم_2_د` | `segment_anything.modeling.common.LayerNorm2d` | دالة |
| `تقطيع_موديلينج_كومون_لير_نورم_2_د_فوروارد` | `segment_anything.modeling.common.LayerNorm2d.forward` | دالة |
| `تقطيع_موديلينج_ماسك_ديكودير_MLP` | `segment_anything.modeling.mask_decoder.MLP` | دالة |
| `تقطيع_موديلينج_ماسك_ديكودير_MLP_فوروارد` | `segment_anything.modeling.mask_decoder.MLP.forward` | دالة |
| `تقطيع_موديلينج_ماسك_ديكودير_ماسك_ديكودير` | `segment_anything.modeling.mask_decoder.MaskDecoder` | دالة |
| `تقطيع_موديلينج_ماسك_ديكودير_ماسك_ديكودير_بريديكت_ماسكس` | `segment_anything.modeling.mask_decoder.MaskDecoder.predict_masks` | دالة |
| `تقطيع_موديلينج_ماسك_ديكودير_ماسك_ديكودير_فوروارد` | `segment_anything.modeling.mask_decoder.MaskDecoder.forward` | دالة |
| `تقطيع_موديلينج_يماج_ينكودير_أضف_ديكومبوسيد_ريل_بوس` | `segment_anything.modeling.image_encoder.add_decomposed_rel_pos` | دالة |
| `تقطيع_موديلينج_يماج_ينكودير_اتينتيون` | `segment_anything.modeling.image_encoder.Attention` | دالة |
| `تقطيع_موديلينج_يماج_ينكودير_اتينتيون_فوروارد` | `segment_anything.modeling.image_encoder.Attention.forward` | دالة |
| `تقطيع_موديلينج_يماج_ينكودير_باتش_يمبيد` | `segment_anything.modeling.image_encoder.PatchEmbed` | دالة |
| `تقطيع_موديلينج_يماج_ينكودير_باتش_يمبيد_فوروارد` | `segment_anything.modeling.image_encoder.PatchEmbed.forward` | دالة |
| `تقطيع_موديلينج_يماج_ينكودير_بلوك` | `segment_anything.modeling.image_encoder.Block` | دالة |
| `تقطيع_موديلينج_يماج_ينكودير_بلوك_فوروارد` | `segment_anything.modeling.image_encoder.Block.forward` | دالة |
| `تقطيع_موديلينج_يماج_ينكودير_جلب_ريل_بوس` | `segment_anything.modeling.image_encoder.get_rel_pos` | دالة |
| `تقطيع_موديلينج_يماج_ينكودير_نافذة_قسّم` | `segment_anything.modeling.image_encoder.window_partition` | دالة |
| `تقطيع_موديلينج_يماج_ينكودير_نافذة_ونبارتيتيون` | `segment_anything.modeling.image_encoder.window_unpartition` | دالة |
| `تقطيع_موديلينج_يماج_ينكودير_يماج_ينكودير_في_T` | `segment_anything.modeling.image_encoder.ImageEncoderViT` | دالة |
| `تقطيع_موديلينج_يماج_ينكودير_يماج_ينكودير_في_T_فوروارد` | `segment_anything.modeling.image_encoder.ImageEncoderViT.forward` | دالة |
| `تقطيع_وتيلس_امج_احذف_سمال_ريجيونس` | `segment_anything.utils.amg.remove_small_regions` | دالة |
| `تقطيع_وتيلس_امج_اري_فروم_رل` | `segment_anything.utils.amg.area_from_rle` | دالة |
| `تقطيع_وتيلس_امج_باتش_مكرر` | `segment_anything.utils.amg.batch_iterator` | دالة |
| `تقطيع_وتيلس_امج_باتشيد_ماسك_إلى_بوكس` | `segment_anything.utils.amg.batched_mask_to_box` | دالة |
| `تقطيع_وتيلس_امج_بوكس_كسيكسي_إلى_كسيوه` | `segment_anything.utils.amg.box_xyxy_to_xywh` | دالة |
| `تقطيع_وتيلس_امج_بويلد_بوينت_جريد` | `segment_anything.utils.amg.build_point_grid` | دالة |
| `تقطيع_وتيلس_امج_بويلد_كل_لير_بوينت_جريدس` | `segment_anything.utils.amg.build_all_layer_point_grids` | دالة |
| `تقطيع_وتيلس_امج_جينيرات_كروب_بوكسيس` | `segment_anything.utils.amg.generate_crop_boxes` | دالة |
| `تقطيع_وتيلس_امج_رل_إلى_ماسك` | `segment_anything.utils.amg.rle_to_mask` | دالة |
| `تقطيع_وتيلس_امج_كالكولات_ستابيليتي_سكور` | `segment_anything.utils.amg.calculate_stability_score` | دالة |
| `تقطيع_وتيلس_امج_كوكو_ينكود_رل` | `segment_anything.utils.amg.coco_encode_rle` | دالة |
| `تقطيع_وتيلس_امج_ماسك_إلى_رل_بيتورتش` | `segment_anything.utils.amg.mask_to_rle_pytorch` | دالة |
| `تقطيع_وتيلس_امج_ماسك_بيانات` | `segment_anything.utils.amg.MaskData` | دالة |
| `تقطيع_وتيلس_امج_ماسك_بيانات_إلى_نومبي` | `segment_anything.utils.amg.MaskData.to_numpy` | دالة |
| `تقطيع_وتيلس_امج_ماسك_بيانات_صفّي` | `segment_anything.utils.amg.MaskData.filter` | دالة |
| `تقطيع_وتيلس_امج_ماسك_بيانات_عناصر` | `segment_anything.utils.amg.MaskData.items` | دالة |
| `تقطيع_وتيلس_امج_ماسك_بيانات_كات` | `segment_anything.utils.amg.MaskData.cat` | دالة |
| `تقطيع_وتيلس_امج_ونكروب_بوكسيس_كسيكسي` | `segment_anything.utils.amg.uncrop_boxes_xyxy` | دالة |
| `تقطيع_وتيلس_امج_ونكروب_بوينتس` | `segment_anything.utils.amg.uncrop_points` | دالة |
| `تقطيع_وتيلس_امج_ونكروب_ماسكس` | `segment_anything.utils.amg.uncrop_masks` | دالة |
| `تقطيع_وتيلس_امج_يس_بوكس_نير_كروب_يدج` | `segment_anything.utils.amg.is_box_near_crop_edge` | دالة |
| `تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد` | `segment_anything.utils.transforms.ResizeLongestSide` | دالة |
| `تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد_ابلي_بوكسيس` | `segment_anything.utils.transforms.ResizeLongestSide.apply_boxes` | دالة |
| `تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد_ابلي_بوكسيس_تورتش` | `segment_anything.utils.transforms.ResizeLongestSide.apply_boxes_torch` | دالة |
| `تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد_ابلي_كوردس` | `segment_anything.utils.transforms.ResizeLongestSide.apply_coords` | دالة |
| `تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد_ابلي_كوردس_تورتش` | `segment_anything.utils.transforms.ResizeLongestSide.apply_coords_torch` | دالة |
| `تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد_ابلي_يماج` | `segment_anything.utils.transforms.ResizeLongestSide.apply_image` | دالة |
| `تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد_ابلي_يماج_تورتش` | `segment_anything.utils.transforms.ResizeLongestSide.apply_image_torch` | دالة |
| `تقطيع_وتيلس_ترانسفورمس_ريسيز_الأطول_سيد_جلب_بريبروسيس_شاب` | `segment_anything.utils.transforms.ResizeLongestSide.get_preprocess_shape` | دالة |
| `تقطيع_وتيلس_ونكس_سام_ونكس_موديل` | `segment_anything.utils.onnx.SamOnnxModel` | دالة |
| `تقطيع_وتيلس_ونكس_سام_ونكس_موديل_ريسيز_الأطول_يماج_حجم` | `segment_anything.utils.onnx.SamOnnxModel.resize_longest_image_size` | دالة |
| `تقطيع_وتيلس_ونكس_سام_ونكس_موديل_سيليكت_ماسكس` | `segment_anything.utils.onnx.SamOnnxModel.select_masks` | دالة |
| `تقطيع_وتيلس_ونكس_سام_ونكس_موديل_فوروارد` | `segment_anything.utils.onnx.SamOnnxModel.forward` | دالة |
| `تقطيع_وتيلس_ونكس_سام_ونكس_موديل_ماسك_بوستبروسيسينج` | `segment_anything.utils.onnx.SamOnnxModel.mask_postprocessing` | دالة |
