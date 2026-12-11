"""مولّد تلقائياً — مكتبة surya_ocr لـ APL.

مكتبة surya للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية surya، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SURYA_OCR_FUNCS = {
    "سوريا_تابل_ريك_تابل_ريك_بريديكتور": "surya.table_rec.TableRecPredictor",
    "سوريا_تابل_ريك_تابل_ريك_بريديكتور_إلى": "surya.table_rec.TableRecPredictor.to",
    "سوريا_تابل_ريك_تابل_ريك_بريديكتور_بريديكت_فول": "surya.table_rec.TableRecPredictor.predict_full",
    "سوريا_تابل_ريك_ستشيما_تابل_رو": "surya.table_rec.schema.TableRow",
    "سوريا_تابل_ريك_ستشيما_تابل_سيل": "surya.table_rec.schema.TableCell",
    "سوريا_تابل_ريك_ستشيما_تابل_كول": "surya.table_rec.schema.TableCol",
    "سوريا_تابل_ريك_ستشيما_تابل_نتيجة": "surya.table_rec.schema.TableResult",
    "سوريا_تسجيل_جلب_لوجير": "surya.logging.get_logger",
    "سوريا_تسجيل_كونفيجور_تسجيل": "surya.logging.configure_logging",
    "سوريا_ريكوجنيتيون_ريكوجنيتيون_بريديكتور": "surya.recognition.RecognitionPredictor",
    "سوريا_ريكوجنيتيون_ريكوجنيتيون_بريديكتور_إلى": "surya.recognition.RecognitionPredictor.to",
    "سوريا_ريكوجنيتيون_ستشيما_باج_OCR_نتيجة": "surya.recognition.schema.PageOCRResult",
    "سوريا_ريكوجنيتيون_ستشيما_بلوك_OCR_نتيجة": "surya.recognition.schema.BlockOCRResult",
    "سوريا_سكريبتس_إعداد_CLI_لودير": "surya.scripts.config.CLILoader",
    "سوريا_سكريبتس_إعداد_CLI_لودير_اكتب_اوتبوت": "surya.scripts.config.CLILoader.write_output",
    "سوريا_سكريبتس_إعداد_CLI_لودير_بارس_مدى_نص": "surya.scripts.config.CLILoader.parse_range_str",
    "سوريا_سكريبتس_إعداد_CLI_لودير_حمّل": "surya.scripts.config.CLILoader.load",
    "سوريا_سكريبتس_إعداد_CLI_لودير_كومون_خيارات": "surya.scripts.config.CLILoader.common_options",
    "سوريا_سكريبتس_إعداد_CLI_لودير_هاندل_سكيل_أعلام": "surya.scripts.config.CLILoader.handle_skill_flags",
    "سوريا_سكريبتس_بويلد_جوف_باتش_تشيكبوينت": "surya.scripts.build_gguf.patch_checkpoint",
    "سوريا_سكريبتس_بويلد_جوف_باتش_كونفيرتير": "surya.scripts.build_gguf.patch_converter",
    "سوريا_سكريبتس_بويلد_جوف_تشيك_رينام_بريكونديتيونس": "surya.scripts.build_gguf.check_rename_preconditions",
    "سوريا_سكريبتس_بويلد_جوف_توكينيزير_تشخش": "surya.scripts.build_gguf.tokenizer_chkhsh",
    "سوريا_سكريبتس_بويلد_جوف_ديسيد_يوس_رينام": "surya.scripts.build_gguf.decide_eos_rename",
    "سوريا_سكريبتس_بويلد_جوف_ريجيستير_هاش_باتش": "surya.scripts.build_gguf.register_hash_patch",
    "سوريا_سكريبتس_بويلد_جوف_ريسولف_تشيكبوينت": "surya.scripts.build_gguf.resolve_checkpoint",
    "سوريا_سكريبتس_بويلد_جوف_ريسيت_كونفيرتير": "surya.scripts.build_gguf.reset_converter",
    "سوريا_سكريبتس_بويلد_جوف_رينام_يوس_باتش": "surya.scripts.build_gguf.rename_eos_patch",
    "سوريا_سكريبتس_بويلد_جوف_مين": "surya.scripts.build_gguf.main",
    "سوريا_سكريبتس_بويلد_جوف_يكستراكت_تشكتكست": "surya.scripts.build_gguf.extract_chktxt",
    "سوريا_سكريبتس_بويلد_جوف_ينسور_لاما_كب": "surya.scripts.build_gguf.ensure_llama_cpp",
    "سوريا_سكريبتس_بويلد_جوف_يوس_سبيليد_حسب_هف": "surya.scripts.build_gguf.eos_spelled_by_hf",
    "سوريا_سكريبتس_بويلد_جوف_يوس_سبيلينج_ريبورت": "surya.scripts.build_gguf.eos_spelling_report",
    "سوريا_سكريبتس_بويلد_ملكس_تشيك_باثس": "surya.scripts.build_mlx.check_paths",
    "سوريا_سكريبتس_بويلد_ملكس_ريبير": "surya.scripts.build_mlx.repair",
    "سوريا_سكريبتس_بويلد_ملكس_ريسولف_تشيكبوينت": "surya.scripts.build_mlx.resolve_checkpoint",
    "سوريا_سكريبتس_بويلد_ملكس_شا": "surya.scripts.build_mlx.sha",
    "سوريا_سكريبتس_بويلد_ملكس_مين": "surya.scripts.build_mlx.main",
    "سوريا_سكريبتس_بويلد_ملكس_يوس_توكين_يد": "surya.scripts.build_mlx.eos_token_id",
    "سوريا_سكريبتس_فيوير_ريندير_فيوير_هتمل": "surya.scripts.viewer.render_viewer_html",
    "سوريا_سكريبتس_فيوير_فيوير_ينجين": "surya.scripts.viewer.ViewerEngine",
    "سوريا_سكريبتس_فيوير_فيوير_ينجين_باج": "surya.scripts.viewer.ViewerEngine.page",
    "سوريا_سكريبتس_فيوير_فيوير_ينجين_جلب_بريديكتورس": "surya.scripts.viewer.ViewerEngine.get_predictors",
    "سوريا_سكريبتس_فيوير_فيوير_ينجين_معلومات": "surya.scripts.viewer.ViewerEngine.info",
    "سوريا_سكريبتس_فيوير_فيوير_ينجين_وبلود": "surya.scripts.viewer.ViewerEngine.upload",
    "سوريا_سكريبتس_فيوير_ماك_هاندلير": "surya.scripts.viewer.make_handler",
    "سوريا_سكيلس_جلب_سكيل_ماركدون": "surya.skills.get_skill_markdown",
    "سوريا_سكيلس_ينستال_سكيل": "surya.skills.install_skill",
    "سوريا_سيتينجس_سيتينجس": "surya.settings.Settings",
    "سوريا_كومون_بلانك_نير_وهيت_فراكتيون": "surya.common.blank.near_white_fraction",
    "سوريا_كومون_بلانك_هل_بلانك_ريجيون": "surya.common.blank.is_blank_region",
    "سوريا_كومون_بوليجون_بوليجون_بوكس": "surya.common.polygon.PolygonBox",
    "سوريا_كومون_بوليجون_بوليجون_بوكس_تقاطع_اري": "surya.common.polygon.PolygonBox.intersection_area",
    "سوريا_كومون_بوليجون_بوليجون_بوكس_راوند": "surya.common.polygon.PolygonBox.round",
    "سوريا_كومون_بوليجون_بوليجون_بوكس_ريسكال": "surya.common.polygon.PolygonBox.rescale",
    "سوريا_كومون_بوليجون_بوليجون_بوكس_فيت_إلى_باوندس": "surya.common.polygon.PolygonBox.fit_to_bounds",
    "سوريا_كومون_بوليجون_بوليجون_بوكس_كس_وفيرلاب": "surya.common.polygon.PolygonBox.x_overlap",
    "سوريا_كومون_بوليجون_بوليجون_بوكس_كونفيرت_بوكس_إلى_بوليجون": "surya.common.polygon.PolygonBox.convert_bbox_to_polygon",
    "سوريا_كومون_بوليجون_بوليجون_بوكس_ي_وفيرلاب": "surya.common.polygon.PolygonBox.y_overlap",
    "سوريا_كومون_بوليجون_بوليجون_بوكس_يكسباند": "surya.common.polygon.PolygonBox.expand",
    "سوريا_كومون_وتيل_كلين_بوكسيس": "surya.common.util.clean_boxes",
    "سوريا_كومون_وتيل_يكسباند_بوكس": "surya.common.util.expand_bbox",
    "سوريا_لياوت_ستشيما_لياوت_بوكس": "surya.layout.schema.LayoutBox",
    "سوريا_لياوت_ستشيما_لياوت_نتيجة": "surya.layout.schema.LayoutResult",
    "سوريا_لياوت_لياوت_بريديكتور": "surya.layout.LayoutPredictor",
    "سوريا_لياوت_لياوت_بريديكتور_إلى": "surya.layout.LayoutPredictor.to",
    "سوريا_ينفيرينك_بارسيرس_بارس_فول_باج_هتمل": "surya.inference.parsers.parse_full_page_html",
    "سوريا_ينفيرينك_بارسيرس_بارس_لياوت": "surya.inference.parsers.parse_layout",
    "سوريا_ينفيرينك_بارسيرس_بارسيد_فول_باج_بلوك": "surya.inference.parsers.ParsedFullPageBlock",
    "سوريا_ينفيرينك_بارسيرس_بارسيد_لياوت_بلوك": "surya.inference.parsers.ParsedLayoutBlock",
    "سوريا_ينفيرينك_بارسيرس_دينورم_بوكس": "surya.inference.parsers.denorm_bbox",
    "سوريا_ينفيرينك_بارسيرس_سانيتيز_وكر_هتمل": "surya.inference.parsers.sanitize_ocr_html",
    "سوريا_ينفيرينك_بارسيرس_كلين_بلوك_هتمل": "surya.inference.parsers.clean_block_html",
    "سوريا_ينفيرينك_بارسيرس_هتمل_لوكس_ترونكاتيد": "surya.inference.parsers.html_looks_truncated",
    "سوريا_ينفيرينك_باكيندس_أساس_باكيند": "surya.inference.backends.base.Backend",
    "سوريا_ينفيرينك_باكيندس_أساس_باكيند_إيقاف": "surya.inference.backends.base.Backend.stop",
    "سوريا_ينفيرينك_باكيندس_أساس_باكيند_بدء": "surya.inference.backends.base.Backend.start",
    "سوريا_ينفيرينك_باكيندس_أساس_باكيند_جينيرات": "surya.inference.backends.base.Backend.generate",
    "سوريا_ينفيرينك_باكيندس_أساس_باكيند_كاباسيتي": "surya.inference.backends.base.Backend.capacity",
    "سوريا_ينفيرينك_باكيندس_أساس_سيرفير_هاندل": "surya.inference.backends.base.ServerHandle",
    "سوريا_ينفيرينك_باكيندس_سباون_اتاتش_ور_سباون": "surya.inference.backends.spawn.attach_or_spawn",
    "سوريا_ينفيرينك_باكيندس_سباون_انتظار_فور_هيلث": "surya.inference.backends.spawn.wait_for_health",
    "سوريا_ينفيرينك_باكيندس_سباون_بروب_موديل_يد": "surya.inference.backends.spawn.probe_model_id",
    "سوريا_ينفيرينك_باكيندس_سباون_بروب_موديل_يدس": "surya.inference.backends.spawn.probe_model_ids",
    "سوريا_ينفيرينك_باكيندس_سباون_بروب_هيلث": "surya.inference.backends.spawn.probe_health",
    "سوريا_ينفيرينك_باكيندس_سباون_جد_فري_بورت": "surya.inference.backends.spawn.find_free_port",
    "سوريا_ينفيرينك_باكيندس_سباون_سباون_خطأ": "surya.inference.backends.spawn.SpawnError",
    "سوريا_ينفيرينك_باكيندس_سباون_سباون_هاندل": "surya.inference.backends.spawn.SpawnHandle",
    "سوريا_ينفيرينك_باكيندس_سباون_سباونيد_سيرفير": "surya.inference.backends.spawn.SpawnedServer",
    "سوريا_ينفيرينك_باكيندس_فلم_فلم_باكيند": "surya.inference.backends.vllm.VllmBackend",
    "سوريا_ينفيرينك_باكيندس_فلم_فلم_باكيند_إيقاف": "surya.inference.backends.vllm.VllmBackend.stop",
    "سوريا_ينفيرينك_باكيندس_فلم_فلم_باكيند_بدء": "surya.inference.backends.vllm.VllmBackend.start",
    "سوريا_ينفيرينك_باكيندس_فلم_فلم_باكيند_جينيرات": "surya.inference.backends.vllm.VllmBackend.generate",
    "سوريا_ينفيرينك_باكيندس_فلم_فلم_باكيند_كاباسيتي": "surya.inference.backends.vllm.VllmBackend.capacity",
    "سوريا_ينفيرينك_باكيندس_لاماكب_لاما_كب_باكيند": "surya.inference.backends.llamacpp.LlamaCppBackend",
    "سوريا_ينفيرينك_باكيندس_لاماكب_لاما_كب_باكيند_إيقاف": "surya.inference.backends.llamacpp.LlamaCppBackend.stop",
    "سوريا_ينفيرينك_باكيندس_لاماكب_لاما_كب_باكيند_بدء": "surya.inference.backends.llamacpp.LlamaCppBackend.start",
    "سوريا_ينفيرينك_باكيندس_لاماكب_لاما_كب_باكيند_جينيرات": "surya.inference.backends.llamacpp.LlamaCppBackend.generate",
    "سوريا_ينفيرينك_باكيندس_لاماكب_لاما_كب_باكيند_كاباسيتي": "surya.inference.backends.llamacpp.LlamaCppBackend.capacity",
    "سوريا_ينفيرينك_باكيندس_ملكس_ملكس_باكيند": "surya.inference.backends.mlx.MlxBackend",
    "سوريا_ينفيرينك_باكيندس_ملكس_ملكس_باكيند_إيقاف": "surya.inference.backends.mlx.MlxBackend.stop",
    "سوريا_ينفيرينك_باكيندس_ملكس_ملكس_باكيند_بدء": "surya.inference.backends.mlx.MlxBackend.start",
    "سوريا_ينفيرينك_باكيندس_ملكس_ملكس_باكيند_جينيرات": "surya.inference.backends.mlx.MlxBackend.generate",
    "سوريا_ينفيرينك_باكيندس_ملكس_ملكس_باكيند_كاباسيتي": "surya.inference.backends.mlx.MlxBackend.capacity",
    "سوريا_ينفيرينك_باكيندس_وبيني_كلينت_تشات_كومبليتيونس_باتش": "surya.inference.backends.openai_client.chat_completions_batch",
    "سوريا_ينفيرينك_باكيندس_وبيني_كلينت_ينكود_يماج_ب_64": "surya.inference.backends.openai_client.encode_image_b64",
    "سوريا_ينفيرينك_جلب_افتراضي_ماناجير": "surya.inference.get_default_manager",
    "سوريا_ينفيرينك_ستشيما_باتش_اوتبوت_عنصر": "surya.inference.schema.BatchOutputItem",
    "سوريا_ينفيرينك_ستشيما_باتش_ينبوت_عنصر": "surya.inference.schema.BatchInputItem",
    "سوريا_ينفيرينك_ستشيما_جينيراتيون_نتيجة": "surya.inference.schema.GenerationResult",
    "سوريا_ينفيرينك_سوريا_ينفيرينك_ماناجير": "surya.inference.SuryaInferenceManager",
    "سوريا_ينفيرينك_سوريا_ينفيرينك_ماناجير_إيقاف": "surya.inference.SuryaInferenceManager.stop",
    "سوريا_ينفيرينك_سوريا_ينفيرينك_ماناجير_بدء": "surya.inference.SuryaInferenceManager.start",
    "سوريا_ينفيرينك_سوريا_ينفيرينك_ماناجير_جينيرات": "surya.inference.SuryaInferenceManager.generate",
    "سوريا_ينفيرينك_سوريا_ينفيرينك_ماناجير_كاباسيتي": "surya.inference.SuryaInferenceManager.capacity",
    "سوريا_ينفيرينك_كومباكت_ديكود": "surya.inference.compact.decode",
    "سوريا_ينفيرينك_كومباكت_كانونيكال_تاج": "surya.inference.compact.canonical_tag",
    "سوريا_ينفيرينك_كومباكت_كانونيكاليز": "surya.inference.compact.canonicalize",
    "سوريا_ينفيرينك_كومباكت_ينكود": "surya.inference.compact.encode",
    "سوريا_ينفيرينك_ميرجيد_سيلس_كونفيرت_ميرجيد_سيلس": "surya.inference.merged_cells.convert_merged_cells",
    "سوريا_ينفيرينك_وتيل_ديتيكت_كرر_توكين": "surya.inference.util.detect_repeat_token",
    "سوريا_ينفيرينك_وتيل_سكال_إلى_فيت": "surya.inference.util.scale_to_fit",
    "سوريا_ينفيرينك_وتيل_يماج_توكين_بودجيت": "surya.inference.util.image_token_budget",
}

SURYA_OCR_CONSTS = {
    "سوريا_تابل_ريك_برومبت_TYPE_BLOCK": "surya.table_rec.PROMPT_TYPE_BLOCK",
    "سوريا_ريكوجنيتيون_برومبت_TYPE_BLOCK": "surya.recognition.PROMPT_TYPE_BLOCK",
    "سوريا_ريكوجنيتيون_برومبت_TYPE_HIGH_اكوراسي_BBOX": "surya.recognition.PROMPT_TYPE_HIGH_ACCURACY_BBOX",
    "سوريا_سكريبتس_بويلد_جوف_LLAMA_CPP_REPO": "surya.scripts.build_gguf.LLAMA_CPP_REPO",
    "سوريا_سكريبتس_بويلد_جوف_LLAMA_CPP_REV": "surya.scripts.build_gguf.LLAMA_CPP_REV",
    "سوريا_سكريبتس_فيوير_LOGO": "surya.scripts.viewer.LOGO",
    "سوريا_سكريبتس_فيوير_MAX_SIDE": "surya.scripts.viewer.MAX_SIDE",
    "سوريا_سكريبتس_فيوير_PAGE": "surya.scripts.viewer.PAGE",
    "سوريا_سكريبتس_فيوير_SURYA_فيرسيون": "surya.scripts.viewer.SURYA_VERSION",
    "سوريا_كومون_بلانك_BLANK_PIXEL_فراكتيون": "surya.common.blank.BLANK_PIXEL_FRACTION",
    "سوريا_كومون_بلانك_BLANK_WHITE_ثريشولد": "surya.common.blank.BLANK_WHITE_THRESHOLD",
    "سوريا_كومون_بلانك_ونيفورم_COLOR_STD": "surya.common.blank.UNIFORM_COLOR_STD",
    "سوريا_لياوت_برومبت_TYPE_لياوت": "surya.layout.PROMPT_TYPE_LAYOUT",
    "سوريا_ينفيرينك_باكيندس_فلم_باسيلين_MAX_NUM_SEQS": "surya.inference.backends.vllm.BASELINE_MAX_NUM_SEQS",
    "سوريا_ينفيرينك_باكيندس_فلم_باسيلين_MAX_باتشيد_توكينس": "surya.inference.backends.vllm.BASELINE_MAX_BATCHED_TOKENS",
    "سوريا_ينفيرينك_باكيندس_فلم_باسيلين_VRAM_GB": "surya.inference.backends.vllm.BASELINE_VRAM_GB",
    "سوريا_ينفيرينك_باكيندس_فلم_فلم_باكيند_MAX_AUTO_باراليل": "surya.inference.backends.vllm.VllmBackend.MAX_AUTO_PARALLEL",
    "سوريا_ينفيرينك_باكيندس_لاماكب_لاما_كب_باكيند_افتراضي_باراليل": "surya.inference.backends.llamacpp.LlamaCppBackend.DEFAULT_PARALLEL",
    "سوريا_ينفيرينك_باكيندس_ملكس_ملكس_باكيند_افتراضي_باراليل": "surya.inference.backends.mlx.MlxBackend.DEFAULT_PARALLEL",
    "سوريا_ينفيرينك_برومبتس_BLOCK_برومبت": "surya.inference.prompts.BLOCK_PROMPT",
    "سوريا_ينفيرينك_برومبتس_HIGH_اكوراسي_BBOX_برومبت": "surya.inference.prompts.HIGH_ACCURACY_BBOX_PROMPT",
    "سوريا_ينفيرينك_برومبتس_برومبت_TYPE_BLOCK": "surya.inference.prompts.PROMPT_TYPE_BLOCK",
    "سوريا_ينفيرينك_برومبتس_برومبت_TYPE_HIGH_اكوراسي_BBOX": "surya.inference.prompts.PROMPT_TYPE_HIGH_ACCURACY_BBOX",
    "سوريا_ينفيرينك_برومبتس_برومبت_TYPE_لياوت": "surya.inference.prompts.PROMPT_TYPE_LAYOUT",
    "سوريا_ينفيرينك_برومبتس_لياوت_برومبت": "surya.inference.prompts.LAYOUT_PROMPT",
    "سوريا_ينفيرينك_ستشيما_برومبت_TYPE_BLOCK": "surya.inference.schema.PROMPT_TYPE_BLOCK",
    "سوريا_ينفيرينك_ستشيما_برومبت_TYPE_HIGH_اكوراسي_BBOX": "surya.inference.schema.PROMPT_TYPE_HIGH_ACCURACY_BBOX",
    "سوريا_ينفيرينك_ستشيما_برومبت_TYPE_لياوت": "surya.inference.schema.PROMPT_TYPE_LAYOUT",
    "سوريا_ينفيرينك_كومباكت_BOX": "surya.inference.compact.BOX",
    "سوريا_ينفيرينك_كومباكت_MAX_COORD": "surya.inference.compact.MAX_COORD",
}

IMPORT_MODULES = ['surya', 'surya.common.blank', 'surya.common.polygon', 'surya.common.util', 'surya.inference', 'surya.inference.backends.base', 'surya.inference.backends.llamacpp', 'surya.inference.backends.mlx', 'surya.inference.backends.openai_client', 'surya.inference.backends.spawn', 'surya.inference.backends.vllm', 'surya.inference.compact', 'surya.inference.merged_cells', 'surya.inference.parsers', 'surya.inference.prompts', 'surya.inference.schema', 'surya.inference.util', 'surya.layout', 'surya.layout.schema', 'surya.logging', 'surya.recognition', 'surya.recognition.schema', 'surya.scripts.build_gguf', 'surya.scripts.build_mlx', 'surya.scripts.config', 'surya.scripts.viewer', 'surya.settings', 'surya.skills', 'surya.table_rec', 'surya.table_rec.schema']
IMPORT_CHECK = r"(?<![\w.])(?:surya)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SURYA_OCR_HELP = [
    "# surya_ocr - مكتبة surya للغة APL",
]

_SURYA_OCR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _surya_ocr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SURYA_OCR_CONSTS:
        return SURYA_OCR_CONSTS[word]
    if word in SURYA_OCR_FUNCS:
        return SURYA_OCR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SURYA_OCR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SURYA_OCR_TOKEN.sub(_surya_ocr_replace, text)
