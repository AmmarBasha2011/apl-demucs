"""مولّد تلقائياً — مكتبة demucs لـ APL.

مكتبة demucs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية demucs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEMUCS_FUNCS = {
    "ديموكس_ابلي_ابلي_موديل": "demucs.apply.apply_model",
    "ديموكس_ابلي_باج_من_موديلس": "demucs.apply.BagOfModels",
    "ديموكس_ابلي_باج_من_موديلس_فوروارد": "demucs.apply.BagOfModels.forward",
    "ديموكس_ابلي_تينسور_مقطع": "demucs.apply.TensorChunk",
    "ديموكس_ابلي_تينسور_مقطع_2": "demucs.apply.tensor_chunk",
    "ديموكس_ابلي_تينسور_مقطع_باديد": "demucs.apply.TensorChunk.padded",
    "ديموكس_ابي_حمّل_اوديو_خطأ": "demucs.api.LoadAudioError",
    "ديموكس_ابي_حمّل_موديل_خطأ": "demucs.api.LoadModelError",
    "ديموكس_ابي_سيباراتور": "demucs.api.Separator",
    "ديموكس_ابي_سيباراتور_حدّث_باراميتير": "demucs.api.Separator.update_parameter",
    "ديموكس_ابي_سيباراتور_سيبارات_اوديو_ملف": "demucs.api.Separator.separate_audio_file",
    "ديموكس_ابي_سيباراتور_سيبارات_تينسور": "demucs.api.Separator.separate_tensor",
    "ديموكس_ابي_قائمة_موديلس": "demucs.api.list_models",
    "ديموكس_اوجمينت_ريميكس": "demucs.augment.Remix",
    "ديموكس_اوجمينت_ريميكس_فوروارد": "demucs.augment.Remix.forward",
    "ديموكس_اوجمينت_سكال": "demucs.augment.Scale",
    "ديموكس_اوجمينت_سكال_فوروارد": "demucs.augment.Scale.forward",
    "ديموكس_اوجمينت_شيفت": "demucs.augment.Shift",
    "ديموكس_اوجمينت_شيفت_فوروارد": "demucs.augment.Shift.forward",
    "ديموكس_اوجمينت_فليب_تشانيلس": "demucs.augment.FlipChannels",
    "ديموكس_اوجمينت_فليب_تشانيلس_فوروارد": "demucs.augment.FlipChannels.forward",
    "ديموكس_اوجمينت_فليب_سيجن": "demucs.augment.FlipSign",
    "ديموكس_اوجمينت_فليب_سيجن_فوروارد": "demucs.augment.FlipSign.forward",
    "ديموكس_اوديو_اس_دتيب_بكم": "demucs.audio.as_dtype_pcm",
    "ديموكس_اوديو_اوديو_ملف": "demucs.audio.AudioFile",
    "ديموكس_اوديو_اوديو_ملف_اقرأ": "demucs.audio.AudioFile.read",
    "ديموكس_اوديو_اوديو_ملف_تشانيلس": "demucs.audio.AudioFile.channels",
    "ديموكس_اوديو_اوديو_ملف_سامبليرات": "demucs.audio.AudioFile.samplerate",
    "ديموكس_اوديو_بريفينت_كليب": "demucs.audio.prevent_clip",
    "ديموكس_اوديو_ساف_اوديو": "demucs.audio.save_audio",
    "ديموكس_اوديو_ف_32_بكم": "demucs.audio.f32_pcm",
    "ديموكس_اوديو_كونفيرت_اوديو": "demucs.audio.convert_audio",
    "ديموكس_اوديو_كونفيرت_اوديو_تشانيلس": "demucs.audio.convert_audio_channels",
    "ديموكس_اوديو_ي_16_بكم": "demucs.audio.i16_pcm",
    "ديموكس_اوديو_ينكود_فمبيج": "demucs.audio.encode_ffmpeg",
    "ديموكس_اوديو_ينكود_مب_3": "demucs.audio.encode_mp3",
    "ديموكس_اوديو_ينكود_واف": "demucs.audio.encode_wav",
    "ديموكس_بريترينيد_أضف_موديل_أعلام": "demucs.pretrained.add_model_flags",
    "ديموكس_بريترينيد_جلب_موديل": "demucs.pretrained.get_model",
    "ديموكس_بريترينيد_جلب_موديل_فروم_ارجس": "demucs.pretrained.get_model_from_args",
    "ديموكس_بريترينيد_جلب_موديل_فروم_سيج": "demucs.pretrained.get_model_from_sig",
    "ديموكس_بريترينيد_ديموكس_ونيتيست": "demucs.pretrained.demucs_unittest",
    "ديموكس_ترانسفورمير_إنشاء_2_د_سين_يمبيدينج": "demucs.transformer.create_2d_sin_embedding",
    "ديموكس_ترانسفورمير_إنشاء_سين_يمبيدينج": "demucs.transformer.create_sin_embedding",
    "ديموكس_ترانسفورمير_إنشاء_سين_يمبيدينج_كاب": "demucs.transformer.create_sin_embedding_cape",
    "ديموكس_ترانسفورمير_جلب_كاوسال_ماسك": "demucs.transformer.get_causal_mask",
    "ديموكس_ترانسفورمير_جلب_ماسك": "demucs.transformer.get_mask",
    "ديموكس_ترانسفورمير_جلب_يليمينتاري_ماسك": "demucs.transformer.get_elementary_mask",
    "ديموكس_ترانسفورمير_ديناميك_سبارس_اتينتيون": "demucs.transformer.dynamic_sparse_attention",
    "ديموكس_ترانسفورمير_سكاليد_دوت_ضرب_اتينتيون": "demucs.transformer.scaled_dot_product_attention",
    "ديموكس_ترانسفورمير_سكاليد_كويري_مفتاح_سوفتماكس": "demucs.transformer.scaled_query_key_softmax",
    "ديموكس_ترانسفورمير_سكاليد_يمبيدينج": "demucs.transformer.ScaledEmbedding",
    "ديموكس_ترانسفورمير_سكاليد_يمبيدينج_فوروارد": "demucs.transformer.ScaledEmbedding.forward",
    "ديموكس_ترانسفورمير_كروس_ترانسفورمير_ينكودير": "demucs.transformer.CrossTransformerEncoder",
    "ديموكس_ترانسفورمير_كروس_ترانسفورمير_ينكودير_فوروارد": "demucs.transformer.CrossTransformerEncoder.forward",
    "ديموكس_ترانسفورمير_كروس_ترانسفورمير_ينكودير_لير": "demucs.transformer.CrossTransformerEncoderLayer",
    "ديموكس_ترانسفورمير_كروس_ترانسفورمير_ينكودير_لير_فوروارد": "demucs.transformer.CrossTransformerEncoderLayer.forward",
    "ديموكس_ترانسفورمير_كروس_ترانسفورمير_ينكودير_ماك_وبتيم_جمّع": "demucs.transformer.CrossTransformerEncoder.make_optim_group",
    "ديموكس_ترانسفورمير_لير_سكال": "demucs.transformer.LayerScale",
    "ديموكس_ترانسفورمير_لير_سكال_فوروارد": "demucs.transformer.LayerScale.forward",
    "ديموكس_ترانسفورمير_مولتيهيد_اتينتيون": "demucs.transformer.MultiheadAttention",
    "ديموكس_ترانسفورمير_مولتيهيد_اتينتيون_فوروارد": "demucs.transformer.MultiheadAttention.forward",
    "ديموكس_ترانسفورمير_مي_ترانسفورمير_ينكودير_لير": "demucs.transformer.MyTransformerEncoderLayer",
    "ديموكس_ترانسفورمير_مي_ترانسفورمير_ينكودير_لير_فوروارد": "demucs.transformer.MyTransformerEncoderLayer.forward",
    "ديموكس_ترانسفورمير_مي_جمّع_نورم": "demucs.transformer.MyGroupNorm",
    "ديموكس_ترانسفورمير_مي_جمّع_نورم_فوروارد": "demucs.transformer.MyGroupNorm.forward",
    "ديموكس_ديموكس_BLSTM": "demucs.demucs.BLSTM",
    "ديموكس_ديموكس_BLSTM_فوروارد": "demucs.demucs.BLSTM.forward",
    "ديموكس_ديموكس_D_كونف": "demucs.demucs.DConv",
    "ديموكس_ديموكس_D_كونف_فوروارد": "demucs.demucs.DConv.forward",
    "ديموكس_ديموكس_ديموكس": "demucs.demucs.Demucs",
    "ديموكس_ديموكس_ديموكس_حمّل_حالة_قاموس": "demucs.demucs.Demucs.load_state_dict",
    "ديموكس_ديموكس_ديموكس_فاليد_طول": "demucs.demucs.Demucs.valid_length",
    "ديموكس_ديموكس_ديموكس_فوروارد": "demucs.demucs.Demucs.forward",
    "ديموكس_ديموكس_ريسكال_كونف": "demucs.demucs.rescale_conv",
    "ديموكس_ديموكس_ريسكال_مودول": "demucs.demucs.rescale_module",
    "ديموكس_ديموكس_لوكال_حالة": "demucs.demucs.LocalState",
    "ديموكس_ديموكس_لوكال_حالة_فوروارد": "demucs.demucs.LocalState.forward",
    "ديموكس_ريبو_أي_موديل_ريبو": "demucs.repo.AnyModelRepo",
    "ديموكس_ريبو_أي_موديل_ريبو_جلب_موديل": "demucs.repo.AnyModelRepo.get_model",
    "ديموكس_ريبو_أي_موديل_ريبو_قائمة_موديل": "demucs.repo.AnyModelRepo.list_model",
    "ديموكس_ريبو_أي_موديل_ريبو_يملك_موديل": "demucs.repo.AnyModelRepo.has_model",
    "ديموكس_ريبو_باج_فقط_ريبو": "demucs.repo.BagOnlyRepo",
    "ديموكس_ريبو_باج_فقط_ريبو_جلب_موديل": "demucs.repo.BagOnlyRepo.get_model",
    "ديموكس_ريبو_باج_فقط_ريبو_سكان": "demucs.repo.BagOnlyRepo.scan",
    "ديموكس_ريبو_باج_فقط_ريبو_قائمة_موديل": "demucs.repo.BagOnlyRepo.list_model",
    "ديموكس_ريبو_باج_فقط_ريبو_يملك_موديل": "demucs.repo.BagOnlyRepo.has_model",
    "ديموكس_ريبو_تشيك_تشيكسوم": "demucs.repo.check_checksum",
    "ديموكس_ريبو_ريموت_ريبو": "demucs.repo.RemoteRepo",
    "ديموكس_ريبو_ريموت_ريبو_جلب_موديل": "demucs.repo.RemoteRepo.get_model",
    "ديموكس_ريبو_ريموت_ريبو_قائمة_موديل": "demucs.repo.RemoteRepo.list_model",
    "ديموكس_ريبو_ريموت_ريبو_يملك_موديل": "demucs.repo.RemoteRepo.has_model",
    "ديموكس_ريبو_لوكال_ريبو": "demucs.repo.LocalRepo",
    "ديموكس_ريبو_لوكال_ريبو_جلب_موديل": "demucs.repo.LocalRepo.get_model",
    "ديموكس_ريبو_لوكال_ريبو_سكان": "demucs.repo.LocalRepo.scan",
    "ديموكس_ريبو_لوكال_ريبو_قائمة_موديل": "demucs.repo.LocalRepo.list_model",
    "ديموكس_ريبو_لوكال_ريبو_يملك_موديل": "demucs.repo.LocalRepo.has_model",
    "ديموكس_ريبو_موديل_فقط_ريبو": "demucs.repo.ModelOnlyRepo",
    "ديموكس_ريبو_موديل_فقط_ريبو_جلب_موديل": "demucs.repo.ModelOnlyRepo.get_model",
    "ديموكس_ريبو_موديل_فقط_ريبو_قائمة_موديل": "demucs.repo.ModelOnlyRepo.list_model",
    "ديموكس_ريبو_موديل_فقط_ريبو_يملك_موديل": "demucs.repo.ModelOnlyRepo.has_model",
    "ديموكس_ريبو_موديل_لودينج_خطأ": "demucs.repo.ModelLoadingError",
    "ديموكس_ريبيتش_ريبيتش": "demucs.repitch.repitch",
    "ديموكس_ريبيتش_ريبيتشيد_غلاف": "demucs.repitch.RepitchedWrapper",
    "ديموكس_سبيك_سبيكترو": "demucs.spec.spectro",
    "ديموكس_سبيك_يسبيكترو": "demucs.spec.ispectro",
    "ديموكس_ستاتيس_انسخ_حالة": "demucs.states.copy_state",
    "ديموكس_ستاتيس_جلب_حالة": "demucs.states.get_state",
    "ديموكس_ستاتيس_جلب_كوانتيزير": "demucs.states.get_quantizer",
    "ديموكس_ستاتيس_حمّل_موديل": "demucs.states.load_model",
    "ديموكس_ستاتيس_ساف_ويث_تشيكسوم": "demucs.states.save_with_checksum",
    "ديموكس_ستاتيس_سواب_حالة": "demucs.states.swap_state",
    "ديموكس_ستاتيس_سيرياليز_موديل": "demucs.states.serialize_model",
    "ديموكس_ستاتيس_ضبط_حالة": "demucs.states.set_state",
    "ديموكس_ستاتيس_كابتور_ينيت": "demucs.states.capture_init",
    "ديموكس_سفد_بوير_يتيراتيون": "demucs.svd.power_iteration",
    "ديموكس_سفد_سفد_بينالتي": "demucs.svd.svd_penalty",
    "ديموكس_سيبارات_جلب_بارسير": "demucs.separate.get_parser",
    "ديموكس_سيبارات_مين": "demucs.separate.main",
    "ديموكس_هتديموكس_HT_ديموكس": "demucs.htdemucs.HTDemucs",
    "ديموكس_هتديموكس_HT_ديموكس_فاليد_طول": "demucs.htdemucs.HTDemucs.valid_length",
    "ديموكس_هتديموكس_HT_ديموكس_فوروارد": "demucs.htdemucs.HTDemucs.forward",
    "ديموكس_هديموكس_H_ديك_لير": "demucs.hdemucs.HDecLayer",
    "ديموكس_هديموكس_H_ديك_لير_فوروارد": "demucs.hdemucs.HDecLayer.forward",
    "ديموكس_هديموكس_H_ديموكس": "demucs.hdemucs.HDemucs",
    "ديموكس_هديموكس_H_ديموكس_فوروارد": "demucs.hdemucs.HDemucs.forward",
    "ديموكس_هديموكس_H_ينك_لير": "demucs.hdemucs.HEncLayer",
    "ديموكس_هديموكس_H_ينك_لير_فوروارد": "demucs.hdemucs.HEncLayer.forward",
    "ديموكس_هديموكس_حشو_1_د": "demucs.hdemucs.pad1d",
    "ديموكس_هديموكس_سكاليد_يمبيدينج": "demucs.hdemucs.ScaledEmbedding",
    "ديموكس_هديموكس_سكاليد_يمبيدينج_فوروارد": "demucs.hdemucs.ScaledEmbedding.forward",
    "ديموكس_هديموكس_مولتي_وراب": "demucs.hdemucs.MultiWrap",
    "ديموكس_هديموكس_مولتي_وراب_فوروارد": "demucs.hdemucs.MultiWrap.forward",
    "ديموكس_هف_جلب_هف_موديل": "demucs.hf.get_hf_model",
    "ديموكس_هف_حمّل_سافيتينسورس_موديل": "demucs.hf.load_safetensors_model",
    "ديموكس_هف_هف_ريبو_اسم": "demucs.hf.hf_repo_name",
    "ديموكس_وتيلس_EMA": "demucs.utils.EMA",
    "ديموكس_وتيلس_بول_متري": "demucs.utils.pull_metric",
    "ديموكس_وتيلس_تيمب_فيليناميس": "demucs.utils.temp_filenames",
    "ديموكس_وتيلس_دومي_بول_يكسيكوتور": "demucs.utils.DummyPoolExecutor",
    "ديموكس_وتيلس_دومي_بول_يكسيكوتور_سوبميت": "demucs.utils.DummyPoolExecutor.submit",
    "ديموكس_وتيلس_دومي_بول_يكسيكوتور_شوتدون": "demucs.utils.DummyPoolExecutor.shutdown",
    "ديموكس_وتيلس_سيزيوف_فمت": "demucs.utils.sizeof_fmt",
    "ديموكس_وتيلس_سينتير_تريم": "demucs.utils.center_trim",
    "ديموكس_وتيلس_عشوائي_سوبسيت": "demucs.utils.random_subset",
    "ديموكس_وتيلس_فاتال": "demucs.utils.fatal",
    "ديموكس_وتيلس_ونفولد": "demucs.utils.unfold",
    "ديموكس_وينير_اتان_2": "demucs.wiener.atan2",
    "ديموكس_وينير_وينير": "demucs.wiener.wiener",
    "ديموكس_وينير_يكسبيكتاتيون_ماكسيميزاتيون": "demucs.wiener.expectation_maximization",
    "ديموكس_يما_موديل_EMA": "demucs.ema.ModelEMA",
    "ديموكس_يما_موديل_EMA_حالة_قاموس": "demucs.ema.ModelEMA.state_dict",
    "ديموكس_يما_موديل_EMA_حدّث": "demucs.ema.ModelEMA.update",
    "ديموكس_يما_موديل_EMA_حمّل_حالة_قاموس": "demucs.ema.ModelEMA.load_state_dict",
    "ديموكس_يما_موديل_EMA_سواب": "demucs.ema.ModelEMA.swap",
}

DEMUCS_CONSTS = {
    "ديموكس_بريترينيد_ROOT_URL": "demucs.pretrained.ROOT_URL",
    "ديموكس_بريترينيد_افتراضي_MODEL": "demucs.pretrained.DEFAULT_MODEL",
    "ديموكس_هف_افتراضي_ناميسباك": "demucs.hf.DEFAULT_NAMESPACE",
}

IMPORT_MODULES = ['demucs', 'demucs.api', 'demucs.apply', 'demucs.audio', 'demucs.augment', 'demucs.demucs', 'demucs.ema', 'demucs.hdemucs', 'demucs.hf', 'demucs.htdemucs', 'demucs.pretrained', 'demucs.repitch', 'demucs.repo', 'demucs.separate', 'demucs.spec', 'demucs.states', 'demucs.svd', 'demucs.transformer', 'demucs.utils', 'demucs.wiener']
IMPORT_CHECK = r"(?<![\w.])(?:demucs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEMUCS_HELP = [
    "# demucs - مكتبة demucs للغة APL",
]

_DEMUCS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _demucs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEMUCS_CONSTS:
        return DEMUCS_CONSTS[word]
    if word in DEMUCS_FUNCS:
        return DEMUCS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEMUCS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEMUCS_TOKEN.sub(_demucs_replace, text)
