Last updated: 2026-12-11

# مكتبة surya_ocr للغة APL

مكتبة surya للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `surya`.

## التثبيت

```
عمار مكتبة تحميل surya_ocr
```

أو من داخل مشروعك:

```apl
استورد surya
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `surya`، فلازم تكون متسطبة:

```
pip install surya-ocr
```

## الكلمات اللي بتضيفها

**153 عنصراً عربياً** (الدوال: 123، الثوابت: 30).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سوريا_تابل_ريك_تابل_ريك_بريديكتور` | `surya.table_rec.TableRecPredictor` | دالة |
| `سوريا_تابل_ريك_تابل_ريك_بريديكتور_إلى` | `surya.table_rec.TableRecPredictor.to` | دالة |
| `سوريا_تابل_ريك_تابل_ريك_بريديكتور_بريديكت_فول` | `surya.table_rec.TableRecPredictor.predict_full` | دالة |
| `سوريا_تابل_ريك_ستشيما_تابل_رو` | `surya.table_rec.schema.TableRow` | دالة |
| `سوريا_تابل_ريك_ستشيما_تابل_سيل` | `surya.table_rec.schema.TableCell` | دالة |
| `سوريا_تابل_ريك_ستشيما_تابل_كول` | `surya.table_rec.schema.TableCol` | دالة |
| `سوريا_تابل_ريك_ستشيما_تابل_نتيجة` | `surya.table_rec.schema.TableResult` | دالة |
| `سوريا_تسجيل_جلب_لوجير` | `surya.logging.get_logger` | دالة |
| `سوريا_تسجيل_كونفيجور_تسجيل` | `surya.logging.configure_logging` | دالة |
| `سوريا_ريكوجنيتيون_ريكوجنيتيون_بريديكتور` | `surya.recognition.RecognitionPredictor` | دالة |
| `سوريا_ريكوجنيتيون_ريكوجنيتيون_بريديكتور_إلى` | `surya.recognition.RecognitionPredictor.to` | دالة |
| `سوريا_ريكوجنيتيون_ستشيما_باج_OCR_نتيجة` | `surya.recognition.schema.PageOCRResult` | دالة |
| `سوريا_ريكوجنيتيون_ستشيما_بلوك_OCR_نتيجة` | `surya.recognition.schema.BlockOCRResult` | دالة |
| `سوريا_سكريبتس_إعداد_CLI_لودير` | `surya.scripts.config.CLILoader` | دالة |
| `سوريا_سكريبتس_إعداد_CLI_لودير_اكتب_اوتبوت` | `surya.scripts.config.CLILoader.write_output` | دالة |
| `سوريا_سكريبتس_إعداد_CLI_لودير_بارس_مدى_نص` | `surya.scripts.config.CLILoader.parse_range_str` | دالة |
| `سوريا_سكريبتس_إعداد_CLI_لودير_حمّل` | `surya.scripts.config.CLILoader.load` | دالة |
| `سوريا_سكريبتس_إعداد_CLI_لودير_كومون_خيارات` | `surya.scripts.config.CLILoader.common_options` | دالة |
| `سوريا_سكريبتس_إعداد_CLI_لودير_هاندل_سكيل_أعلام` | `surya.scripts.config.CLILoader.handle_skill_flags` | دالة |
| `سوريا_سكريبتس_بويلد_جوف_باتش_تشيكبوينت` | `surya.scripts.build_gguf.patch_checkpoint` | دالة |
| `سوريا_سكريبتس_بويلد_جوف_باتش_كونفيرتير` | `surya.scripts.build_gguf.patch_converter` | دالة |
| `سوريا_سكريبتس_بويلد_جوف_تشيك_رينام_بريكونديتيونس` | `surya.scripts.build_gguf.check_rename_preconditions` | دالة |
| `سوريا_سكريبتس_بويلد_جوف_توكينيزير_تشخش` | `surya.scripts.build_gguf.tokenizer_chkhsh` | دالة |
| `سوريا_سكريبتس_بويلد_جوف_ديسيد_يوس_رينام` | `surya.scripts.build_gguf.decide_eos_rename` | دالة |
| `سوريا_سكريبتس_بويلد_جوف_ريجيستير_هاش_باتش` | `surya.scripts.build_gguf.register_hash_patch` | دالة |
| `سوريا_سكريبتس_بويلد_جوف_ريسولف_تشيكبوينت` | `surya.scripts.build_gguf.resolve_checkpoint` | دالة |
| `سوريا_سكريبتس_بويلد_جوف_ريسيت_كونفيرتير` | `surya.scripts.build_gguf.reset_converter` | دالة |
| `سوريا_سكريبتس_بويلد_جوف_رينام_يوس_باتش` | `surya.scripts.build_gguf.rename_eos_patch` | دالة |
| `سوريا_سكريبتس_بويلد_جوف_مين` | `surya.scripts.build_gguf.main` | دالة |
| `سوريا_سكريبتس_بويلد_جوف_يكستراكت_تشكتكست` | `surya.scripts.build_gguf.extract_chktxt` | دالة |
| `سوريا_سكريبتس_بويلد_جوف_ينسور_لاما_كب` | `surya.scripts.build_gguf.ensure_llama_cpp` | دالة |
| `سوريا_سكريبتس_بويلد_جوف_يوس_سبيليد_حسب_هف` | `surya.scripts.build_gguf.eos_spelled_by_hf` | دالة |
| `سوريا_سكريبتس_بويلد_جوف_يوس_سبيلينج_ريبورت` | `surya.scripts.build_gguf.eos_spelling_report` | دالة |
| `سوريا_سكريبتس_بويلد_ملكس_تشيك_باثس` | `surya.scripts.build_mlx.check_paths` | دالة |
| `سوريا_سكريبتس_بويلد_ملكس_ريبير` | `surya.scripts.build_mlx.repair` | دالة |
| `سوريا_سكريبتس_بويلد_ملكس_ريسولف_تشيكبوينت` | `surya.scripts.build_mlx.resolve_checkpoint` | دالة |
| `سوريا_سكريبتس_بويلد_ملكس_شا` | `surya.scripts.build_mlx.sha` | دالة |
| `سوريا_سكريبتس_بويلد_ملكس_مين` | `surya.scripts.build_mlx.main` | دالة |
| `سوريا_سكريبتس_بويلد_ملكس_يوس_توكين_يد` | `surya.scripts.build_mlx.eos_token_id` | دالة |
| `سوريا_سكريبتس_فيوير_ريندير_فيوير_هتمل` | `surya.scripts.viewer.render_viewer_html` | دالة |
| `سوريا_سكريبتس_فيوير_فيوير_ينجين` | `surya.scripts.viewer.ViewerEngine` | دالة |
| `سوريا_سكريبتس_فيوير_فيوير_ينجين_باج` | `surya.scripts.viewer.ViewerEngine.page` | دالة |
| `سوريا_سكريبتس_فيوير_فيوير_ينجين_جلب_بريديكتورس` | `surya.scripts.viewer.ViewerEngine.get_predictors` | دالة |
| `سوريا_سكريبتس_فيوير_فيوير_ينجين_معلومات` | `surya.scripts.viewer.ViewerEngine.info` | دالة |
| `سوريا_سكريبتس_فيوير_فيوير_ينجين_وبلود` | `surya.scripts.viewer.ViewerEngine.upload` | دالة |
| `سوريا_سكريبتس_فيوير_ماك_هاندلير` | `surya.scripts.viewer.make_handler` | دالة |
| `سوريا_سكيلس_جلب_سكيل_ماركدون` | `surya.skills.get_skill_markdown` | دالة |
| `سوريا_سكيلس_ينستال_سكيل` | `surya.skills.install_skill` | دالة |
| `سوريا_سيتينجس_سيتينجس` | `surya.settings.Settings` | دالة |
| `سوريا_كومون_بلانك_نير_وهيت_فراكتيون` | `surya.common.blank.near_white_fraction` | دالة |
| `سوريا_كومون_بلانك_هل_بلانك_ريجيون` | `surya.common.blank.is_blank_region` | دالة |
| `سوريا_كومون_بوليجون_بوليجون_بوكس` | `surya.common.polygon.PolygonBox` | دالة |
| `سوريا_كومون_بوليجون_بوليجون_بوكس_تقاطع_اري` | `surya.common.polygon.PolygonBox.intersection_area` | دالة |
| `سوريا_كومون_بوليجون_بوليجون_بوكس_راوند` | `surya.common.polygon.PolygonBox.round` | دالة |
| `سوريا_كومون_بوليجون_بوليجون_بوكس_ريسكال` | `surya.common.polygon.PolygonBox.rescale` | دالة |
| `سوريا_كومون_بوليجون_بوليجون_بوكس_فيت_إلى_باوندس` | `surya.common.polygon.PolygonBox.fit_to_bounds` | دالة |
| `سوريا_كومون_بوليجون_بوليجون_بوكس_كس_وفيرلاب` | `surya.common.polygon.PolygonBox.x_overlap` | دالة |
| `سوريا_كومون_بوليجون_بوليجون_بوكس_كونفيرت_بوكس_إلى_بوليجون` | `surya.common.polygon.PolygonBox.convert_bbox_to_polygon` | دالة |
| `سوريا_كومون_بوليجون_بوليجون_بوكس_ي_وفيرلاب` | `surya.common.polygon.PolygonBox.y_overlap` | دالة |
| `سوريا_كومون_بوليجون_بوليجون_بوكس_يكسباند` | `surya.common.polygon.PolygonBox.expand` | دالة |
| `سوريا_كومون_وتيل_كلين_بوكسيس` | `surya.common.util.clean_boxes` | دالة |
| `سوريا_كومون_وتيل_يكسباند_بوكس` | `surya.common.util.expand_bbox` | دالة |
| `سوريا_لياوت_ستشيما_لياوت_بوكس` | `surya.layout.schema.LayoutBox` | دالة |
| `سوريا_لياوت_ستشيما_لياوت_نتيجة` | `surya.layout.schema.LayoutResult` | دالة |
| `سوريا_لياوت_لياوت_بريديكتور` | `surya.layout.LayoutPredictor` | دالة |
| `سوريا_لياوت_لياوت_بريديكتور_إلى` | `surya.layout.LayoutPredictor.to` | دالة |
| `سوريا_ينفيرينك_بارسيرس_بارس_فول_باج_هتمل` | `surya.inference.parsers.parse_full_page_html` | دالة |
| `سوريا_ينفيرينك_بارسيرس_بارس_لياوت` | `surya.inference.parsers.parse_layout` | دالة |
| `سوريا_ينفيرينك_بارسيرس_بارسيد_فول_باج_بلوك` | `surya.inference.parsers.ParsedFullPageBlock` | دالة |
| `سوريا_ينفيرينك_بارسيرس_بارسيد_لياوت_بلوك` | `surya.inference.parsers.ParsedLayoutBlock` | دالة |
| `سوريا_ينفيرينك_بارسيرس_دينورم_بوكس` | `surya.inference.parsers.denorm_bbox` | دالة |
| `سوريا_ينفيرينك_بارسيرس_سانيتيز_وكر_هتمل` | `surya.inference.parsers.sanitize_ocr_html` | دالة |
| `سوريا_ينفيرينك_بارسيرس_كلين_بلوك_هتمل` | `surya.inference.parsers.clean_block_html` | دالة |
| `سوريا_ينفيرينك_بارسيرس_هتمل_لوكس_ترونكاتيد` | `surya.inference.parsers.html_looks_truncated` | دالة |
| `سوريا_ينفيرينك_باكيندس_أساس_باكيند` | `surya.inference.backends.base.Backend` | دالة |
| `سوريا_ينفيرينك_باكيندس_أساس_باكيند_إيقاف` | `surya.inference.backends.base.Backend.stop` | دالة |
| `سوريا_ينفيرينك_باكيندس_أساس_باكيند_بدء` | `surya.inference.backends.base.Backend.start` | دالة |
| `سوريا_ينفيرينك_باكيندس_أساس_باكيند_جينيرات` | `surya.inference.backends.base.Backend.generate` | دالة |
| `سوريا_ينفيرينك_باكيندس_أساس_باكيند_كاباسيتي` | `surya.inference.backends.base.Backend.capacity` | دالة |
| `سوريا_ينفيرينك_باكيندس_أساس_سيرفير_هاندل` | `surya.inference.backends.base.ServerHandle` | دالة |
| `سوريا_ينفيرينك_باكيندس_سباون_اتاتش_ور_سباون` | `surya.inference.backends.spawn.attach_or_spawn` | دالة |
| `سوريا_ينفيرينك_باكيندس_سباون_انتظار_فور_هيلث` | `surya.inference.backends.spawn.wait_for_health` | دالة |
| `سوريا_ينفيرينك_باكيندس_سباون_بروب_موديل_يد` | `surya.inference.backends.spawn.probe_model_id` | دالة |
| `سوريا_ينفيرينك_باكيندس_سباون_بروب_موديل_يدس` | `surya.inference.backends.spawn.probe_model_ids` | دالة |
| `سوريا_ينفيرينك_باكيندس_سباون_بروب_هيلث` | `surya.inference.backends.spawn.probe_health` | دالة |
| `سوريا_ينفيرينك_باكيندس_سباون_جد_فري_بورت` | `surya.inference.backends.spawn.find_free_port` | دالة |
| `سوريا_ينفيرينك_باكيندس_سباون_سباون_خطأ` | `surya.inference.backends.spawn.SpawnError` | دالة |
| `سوريا_ينفيرينك_باكيندس_سباون_سباون_هاندل` | `surya.inference.backends.spawn.SpawnHandle` | دالة |
| `سوريا_ينفيرينك_باكيندس_سباون_سباونيد_سيرفير` | `surya.inference.backends.spawn.SpawnedServer` | دالة |
| `سوريا_ينفيرينك_باكيندس_فلم_فلم_باكيند` | `surya.inference.backends.vllm.VllmBackend` | دالة |
| `سوريا_ينفيرينك_باكيندس_فلم_فلم_باكيند_إيقاف` | `surya.inference.backends.vllm.VllmBackend.stop` | دالة |
| `سوريا_ينفيرينك_باكيندس_فلم_فلم_باكيند_بدء` | `surya.inference.backends.vllm.VllmBackend.start` | دالة |
| `سوريا_ينفيرينك_باكيندس_فلم_فلم_باكيند_جينيرات` | `surya.inference.backends.vllm.VllmBackend.generate` | دالة |
| `سوريا_ينفيرينك_باكيندس_فلم_فلم_باكيند_كاباسيتي` | `surya.inference.backends.vllm.VllmBackend.capacity` | دالة |
| `سوريا_ينفيرينك_باكيندس_لاماكب_لاما_كب_باكيند` | `surya.inference.backends.llamacpp.LlamaCppBackend` | دالة |
| `سوريا_ينفيرينك_باكيندس_لاماكب_لاما_كب_باكيند_إيقاف` | `surya.inference.backends.llamacpp.LlamaCppBackend.stop` | دالة |
| `سوريا_ينفيرينك_باكيندس_لاماكب_لاما_كب_باكيند_بدء` | `surya.inference.backends.llamacpp.LlamaCppBackend.start` | دالة |
| `سوريا_ينفيرينك_باكيندس_لاماكب_لاما_كب_باكيند_جينيرات` | `surya.inference.backends.llamacpp.LlamaCppBackend.generate` | دالة |
| `سوريا_ينفيرينك_باكيندس_لاماكب_لاما_كب_باكيند_كاباسيتي` | `surya.inference.backends.llamacpp.LlamaCppBackend.capacity` | دالة |
| `سوريا_ينفيرينك_باكيندس_ملكس_ملكس_باكيند` | `surya.inference.backends.mlx.MlxBackend` | دالة |
| `سوريا_ينفيرينك_باكيندس_ملكس_ملكس_باكيند_إيقاف` | `surya.inference.backends.mlx.MlxBackend.stop` | دالة |
| `سوريا_ينفيرينك_باكيندس_ملكس_ملكس_باكيند_بدء` | `surya.inference.backends.mlx.MlxBackend.start` | دالة |
| `سوريا_ينفيرينك_باكيندس_ملكس_ملكس_باكيند_جينيرات` | `surya.inference.backends.mlx.MlxBackend.generate` | دالة |
| `سوريا_ينفيرينك_باكيندس_ملكس_ملكس_باكيند_كاباسيتي` | `surya.inference.backends.mlx.MlxBackend.capacity` | دالة |
| `سوريا_ينفيرينك_باكيندس_وبيني_كلينت_تشات_كومبليتيونس_باتش` | `surya.inference.backends.openai_client.chat_completions_batch` | دالة |
| `سوريا_ينفيرينك_باكيندس_وبيني_كلينت_ينكود_يماج_ب_64` | `surya.inference.backends.openai_client.encode_image_b64` | دالة |
| `سوريا_ينفيرينك_جلب_افتراضي_ماناجير` | `surya.inference.get_default_manager` | دالة |
| `سوريا_ينفيرينك_ستشيما_باتش_اوتبوت_عنصر` | `surya.inference.schema.BatchOutputItem` | دالة |
| `سوريا_ينفيرينك_ستشيما_باتش_ينبوت_عنصر` | `surya.inference.schema.BatchInputItem` | دالة |
| `سوريا_ينفيرينك_ستشيما_جينيراتيون_نتيجة` | `surya.inference.schema.GenerationResult` | دالة |
| `سوريا_ينفيرينك_سوريا_ينفيرينك_ماناجير` | `surya.inference.SuryaInferenceManager` | دالة |
| `سوريا_ينفيرينك_سوريا_ينفيرينك_ماناجير_إيقاف` | `surya.inference.SuryaInferenceManager.stop` | دالة |
| `سوريا_ينفيرينك_سوريا_ينفيرينك_ماناجير_بدء` | `surya.inference.SuryaInferenceManager.start` | دالة |
| `سوريا_ينفيرينك_سوريا_ينفيرينك_ماناجير_جينيرات` | `surya.inference.SuryaInferenceManager.generate` | دالة |
| `سوريا_ينفيرينك_سوريا_ينفيرينك_ماناجير_كاباسيتي` | `surya.inference.SuryaInferenceManager.capacity` | دالة |
| `سوريا_ينفيرينك_كومباكت_ديكود` | `surya.inference.compact.decode` | دالة |
| `سوريا_ينفيرينك_كومباكت_كانونيكال_تاج` | `surya.inference.compact.canonical_tag` | دالة |
| `سوريا_ينفيرينك_كومباكت_كانونيكاليز` | `surya.inference.compact.canonicalize` | دالة |
| `سوريا_ينفيرينك_كومباكت_ينكود` | `surya.inference.compact.encode` | دالة |
| `سوريا_ينفيرينك_ميرجيد_سيلس_كونفيرت_ميرجيد_سيلس` | `surya.inference.merged_cells.convert_merged_cells` | دالة |
| `سوريا_ينفيرينك_وتيل_ديتيكت_كرر_توكين` | `surya.inference.util.detect_repeat_token` | دالة |
| `سوريا_ينفيرينك_وتيل_سكال_إلى_فيت` | `surya.inference.util.scale_to_fit` | دالة |
| `سوريا_ينفيرينك_وتيل_يماج_توكين_بودجيت` | `surya.inference.util.image_token_budget` | دالة |
| `سوريا_تابل_ريك_برومبت_TYPE_BLOCK` | `surya.table_rec.PROMPT_TYPE_BLOCK` | ثابت |
| `سوريا_ريكوجنيتيون_برومبت_TYPE_BLOCK` | `surya.recognition.PROMPT_TYPE_BLOCK` | ثابت |
| `سوريا_ريكوجنيتيون_برومبت_TYPE_HIGH_اكوراسي_BBOX` | `surya.recognition.PROMPT_TYPE_HIGH_ACCURACY_BBOX` | ثابت |
| `سوريا_سكريبتس_بويلد_جوف_LLAMA_CPP_REPO` | `surya.scripts.build_gguf.LLAMA_CPP_REPO` | ثابت |
| `سوريا_سكريبتس_بويلد_جوف_LLAMA_CPP_REV` | `surya.scripts.build_gguf.LLAMA_CPP_REV` | ثابت |
| `سوريا_سكريبتس_فيوير_LOGO` | `surya.scripts.viewer.LOGO` | ثابت |
| `سوريا_سكريبتس_فيوير_MAX_SIDE` | `surya.scripts.viewer.MAX_SIDE` | ثابت |
| `سوريا_سكريبتس_فيوير_PAGE` | `surya.scripts.viewer.PAGE` | ثابت |
| `سوريا_سكريبتس_فيوير_SURYA_فيرسيون` | `surya.scripts.viewer.SURYA_VERSION` | ثابت |
| `سوريا_كومون_بلانك_BLANK_PIXEL_فراكتيون` | `surya.common.blank.BLANK_PIXEL_FRACTION` | ثابت |
| `سوريا_كومون_بلانك_BLANK_WHITE_ثريشولد` | `surya.common.blank.BLANK_WHITE_THRESHOLD` | ثابت |
| `سوريا_كومون_بلانك_ونيفورم_COLOR_STD` | `surya.common.blank.UNIFORM_COLOR_STD` | ثابت |
| `سوريا_لياوت_برومبت_TYPE_لياوت` | `surya.layout.PROMPT_TYPE_LAYOUT` | ثابت |
| `سوريا_ينفيرينك_باكيندس_فلم_باسيلين_MAX_NUM_SEQS` | `surya.inference.backends.vllm.BASELINE_MAX_NUM_SEQS` | ثابت |
| `سوريا_ينفيرينك_باكيندس_فلم_باسيلين_MAX_باتشيد_توكينس` | `surya.inference.backends.vllm.BASELINE_MAX_BATCHED_TOKENS` | ثابت |
| `سوريا_ينفيرينك_باكيندس_فلم_باسيلين_VRAM_GB` | `surya.inference.backends.vllm.BASELINE_VRAM_GB` | ثابت |
| `سوريا_ينفيرينك_باكيندس_فلم_فلم_باكيند_MAX_AUTO_باراليل` | `surya.inference.backends.vllm.VllmBackend.MAX_AUTO_PARALLEL` | ثابت |
| `سوريا_ينفيرينك_باكيندس_لاماكب_لاما_كب_باكيند_افتراضي_باراليل` | `surya.inference.backends.llamacpp.LlamaCppBackend.DEFAULT_PARALLEL` | ثابت |
| `سوريا_ينفيرينك_باكيندس_ملكس_ملكس_باكيند_افتراضي_باراليل` | `surya.inference.backends.mlx.MlxBackend.DEFAULT_PARALLEL` | ثابت |
| `سوريا_ينفيرينك_برومبتس_BLOCK_برومبت` | `surya.inference.prompts.BLOCK_PROMPT` | ثابت |
| `سوريا_ينفيرينك_برومبتس_HIGH_اكوراسي_BBOX_برومبت` | `surya.inference.prompts.HIGH_ACCURACY_BBOX_PROMPT` | ثابت |
| `سوريا_ينفيرينك_برومبتس_برومبت_TYPE_BLOCK` | `surya.inference.prompts.PROMPT_TYPE_BLOCK` | ثابت |
| `سوريا_ينفيرينك_برومبتس_برومبت_TYPE_HIGH_اكوراسي_BBOX` | `surya.inference.prompts.PROMPT_TYPE_HIGH_ACCURACY_BBOX` | ثابت |
| `سوريا_ينفيرينك_برومبتس_برومبت_TYPE_لياوت` | `surya.inference.prompts.PROMPT_TYPE_LAYOUT` | ثابت |
| `سوريا_ينفيرينك_برومبتس_لياوت_برومبت` | `surya.inference.prompts.LAYOUT_PROMPT` | ثابت |
| `سوريا_ينفيرينك_ستشيما_برومبت_TYPE_BLOCK` | `surya.inference.schema.PROMPT_TYPE_BLOCK` | ثابت |
| `سوريا_ينفيرينك_ستشيما_برومبت_TYPE_HIGH_اكوراسي_BBOX` | `surya.inference.schema.PROMPT_TYPE_HIGH_ACCURACY_BBOX` | ثابت |
| `سوريا_ينفيرينك_ستشيما_برومبت_TYPE_لياوت` | `surya.inference.schema.PROMPT_TYPE_LAYOUT` | ثابت |
| `سوريا_ينفيرينك_كومباكت_BOX` | `surya.inference.compact.BOX` | ثابت |
| `سوريا_ينفيرينك_كومباكت_MAX_COORD` | `surya.inference.compact.MAX_COORD` | ثابت |
