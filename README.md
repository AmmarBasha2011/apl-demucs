# مكتبة demucs للغة APL

مكتبة demucs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `demucs`.

## التثبيت

```
عمار مكتبة تحميل demucs
```

أو من داخل مشروعك:

```apl
استورد demucs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `demucs`، فلازم تكون متسطبة:

```
pip install demucs
```

## الكلمات اللي بتضيفها

**158 عنصراً عربياً** (الدوال: 155، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديموكس_ابلي_ابلي_موديل` | `demucs.apply.apply_model` | دالة |
| `ديموكس_ابلي_باج_من_موديلس` | `demucs.apply.BagOfModels` | دالة |
| `ديموكس_ابلي_باج_من_موديلس_فوروارد` | `demucs.apply.BagOfModels.forward` | دالة |
| `ديموكس_ابلي_تينسور_مقطع` | `demucs.apply.TensorChunk` | دالة |
| `ديموكس_ابلي_تينسور_مقطع_2` | `demucs.apply.tensor_chunk` | دالة |
| `ديموكس_ابلي_تينسور_مقطع_باديد` | `demucs.apply.TensorChunk.padded` | دالة |
| `ديموكس_ابي_حمّل_اوديو_خطأ` | `demucs.api.LoadAudioError` | دالة |
| `ديموكس_ابي_حمّل_موديل_خطأ` | `demucs.api.LoadModelError` | دالة |
| `ديموكس_ابي_سيباراتور` | `demucs.api.Separator` | دالة |
| `ديموكس_ابي_سيباراتور_حدّث_باراميتير` | `demucs.api.Separator.update_parameter` | دالة |
| `ديموكس_ابي_سيباراتور_سيبارات_اوديو_ملف` | `demucs.api.Separator.separate_audio_file` | دالة |
| `ديموكس_ابي_سيباراتور_سيبارات_تينسور` | `demucs.api.Separator.separate_tensor` | دالة |
| `ديموكس_ابي_قائمة_موديلس` | `demucs.api.list_models` | دالة |
| `ديموكس_اوجمينت_ريميكس` | `demucs.augment.Remix` | دالة |
| `ديموكس_اوجمينت_ريميكس_فوروارد` | `demucs.augment.Remix.forward` | دالة |
| `ديموكس_اوجمينت_سكال` | `demucs.augment.Scale` | دالة |
| `ديموكس_اوجمينت_سكال_فوروارد` | `demucs.augment.Scale.forward` | دالة |
| `ديموكس_اوجمينت_شيفت` | `demucs.augment.Shift` | دالة |
| `ديموكس_اوجمينت_شيفت_فوروارد` | `demucs.augment.Shift.forward` | دالة |
| `ديموكس_اوجمينت_فليب_تشانيلس` | `demucs.augment.FlipChannels` | دالة |
| `ديموكس_اوجمينت_فليب_تشانيلس_فوروارد` | `demucs.augment.FlipChannels.forward` | دالة |
| `ديموكس_اوجمينت_فليب_سيجن` | `demucs.augment.FlipSign` | دالة |
| `ديموكس_اوجمينت_فليب_سيجن_فوروارد` | `demucs.augment.FlipSign.forward` | دالة |
| `ديموكس_اوديو_اس_دتيب_بكم` | `demucs.audio.as_dtype_pcm` | دالة |
| `ديموكس_اوديو_اوديو_ملف` | `demucs.audio.AudioFile` | دالة |
| `ديموكس_اوديو_اوديو_ملف_اقرأ` | `demucs.audio.AudioFile.read` | دالة |
| `ديموكس_اوديو_اوديو_ملف_تشانيلس` | `demucs.audio.AudioFile.channels` | دالة |
| `ديموكس_اوديو_اوديو_ملف_سامبليرات` | `demucs.audio.AudioFile.samplerate` | دالة |
| `ديموكس_اوديو_بريفينت_كليب` | `demucs.audio.prevent_clip` | دالة |
| `ديموكس_اوديو_ساف_اوديو` | `demucs.audio.save_audio` | دالة |
| `ديموكس_اوديو_ف_32_بكم` | `demucs.audio.f32_pcm` | دالة |
| `ديموكس_اوديو_كونفيرت_اوديو` | `demucs.audio.convert_audio` | دالة |
| `ديموكس_اوديو_كونفيرت_اوديو_تشانيلس` | `demucs.audio.convert_audio_channels` | دالة |
| `ديموكس_اوديو_ي_16_بكم` | `demucs.audio.i16_pcm` | دالة |
| `ديموكس_اوديو_ينكود_فمبيج` | `demucs.audio.encode_ffmpeg` | دالة |
| `ديموكس_اوديو_ينكود_مب_3` | `demucs.audio.encode_mp3` | دالة |
| `ديموكس_اوديو_ينكود_واف` | `demucs.audio.encode_wav` | دالة |
| `ديموكس_بريترينيد_أضف_موديل_أعلام` | `demucs.pretrained.add_model_flags` | دالة |
| `ديموكس_بريترينيد_جلب_موديل` | `demucs.pretrained.get_model` | دالة |
| `ديموكس_بريترينيد_جلب_موديل_فروم_ارجس` | `demucs.pretrained.get_model_from_args` | دالة |
| `ديموكس_بريترينيد_جلب_موديل_فروم_سيج` | `demucs.pretrained.get_model_from_sig` | دالة |
| `ديموكس_بريترينيد_ديموكس_ونيتيست` | `demucs.pretrained.demucs_unittest` | دالة |
| `ديموكس_ترانسفورمير_إنشاء_2_د_سين_يمبيدينج` | `demucs.transformer.create_2d_sin_embedding` | دالة |
| `ديموكس_ترانسفورمير_إنشاء_سين_يمبيدينج` | `demucs.transformer.create_sin_embedding` | دالة |
| `ديموكس_ترانسفورمير_إنشاء_سين_يمبيدينج_كاب` | `demucs.transformer.create_sin_embedding_cape` | دالة |
| `ديموكس_ترانسفورمير_جلب_كاوسال_ماسك` | `demucs.transformer.get_causal_mask` | دالة |
| `ديموكس_ترانسفورمير_جلب_ماسك` | `demucs.transformer.get_mask` | دالة |
| `ديموكس_ترانسفورمير_جلب_يليمينتاري_ماسك` | `demucs.transformer.get_elementary_mask` | دالة |
| `ديموكس_ترانسفورمير_ديناميك_سبارس_اتينتيون` | `demucs.transformer.dynamic_sparse_attention` | دالة |
| `ديموكس_ترانسفورمير_سكاليد_دوت_ضرب_اتينتيون` | `demucs.transformer.scaled_dot_product_attention` | دالة |
| `ديموكس_ترانسفورمير_سكاليد_كويري_مفتاح_سوفتماكس` | `demucs.transformer.scaled_query_key_softmax` | دالة |
| `ديموكس_ترانسفورمير_سكاليد_يمبيدينج` | `demucs.transformer.ScaledEmbedding` | دالة |
| `ديموكس_ترانسفورمير_سكاليد_يمبيدينج_فوروارد` | `demucs.transformer.ScaledEmbedding.forward` | دالة |
| `ديموكس_ترانسفورمير_كروس_ترانسفورمير_ينكودير` | `demucs.transformer.CrossTransformerEncoder` | دالة |
| `ديموكس_ترانسفورمير_كروس_ترانسفورمير_ينكودير_فوروارد` | `demucs.transformer.CrossTransformerEncoder.forward` | دالة |
| `ديموكس_ترانسفورمير_كروس_ترانسفورمير_ينكودير_لير` | `demucs.transformer.CrossTransformerEncoderLayer` | دالة |
| `ديموكس_ترانسفورمير_كروس_ترانسفورمير_ينكودير_لير_فوروارد` | `demucs.transformer.CrossTransformerEncoderLayer.forward` | دالة |
| `ديموكس_ترانسفورمير_كروس_ترانسفورمير_ينكودير_ماك_وبتيم_جمّع` | `demucs.transformer.CrossTransformerEncoder.make_optim_group` | دالة |
| `ديموكس_ترانسفورمير_لير_سكال` | `demucs.transformer.LayerScale` | دالة |
| `ديموكس_ترانسفورمير_لير_سكال_فوروارد` | `demucs.transformer.LayerScale.forward` | دالة |
| `ديموكس_ترانسفورمير_مولتيهيد_اتينتيون` | `demucs.transformer.MultiheadAttention` | دالة |
| `ديموكس_ترانسفورمير_مولتيهيد_اتينتيون_فوروارد` | `demucs.transformer.MultiheadAttention.forward` | دالة |
| `ديموكس_ترانسفورمير_مي_ترانسفورمير_ينكودير_لير` | `demucs.transformer.MyTransformerEncoderLayer` | دالة |
| `ديموكس_ترانسفورمير_مي_ترانسفورمير_ينكودير_لير_فوروارد` | `demucs.transformer.MyTransformerEncoderLayer.forward` | دالة |
| `ديموكس_ترانسفورمير_مي_جمّع_نورم` | `demucs.transformer.MyGroupNorm` | دالة |
| `ديموكس_ترانسفورمير_مي_جمّع_نورم_فوروارد` | `demucs.transformer.MyGroupNorm.forward` | دالة |
| `ديموكس_ديموكس_BLSTM` | `demucs.demucs.BLSTM` | دالة |
| `ديموكس_ديموكس_BLSTM_فوروارد` | `demucs.demucs.BLSTM.forward` | دالة |
| `ديموكس_ديموكس_D_كونف` | `demucs.demucs.DConv` | دالة |
| `ديموكس_ديموكس_D_كونف_فوروارد` | `demucs.demucs.DConv.forward` | دالة |
| `ديموكس_ديموكس_ديموكس` | `demucs.demucs.Demucs` | دالة |
| `ديموكس_ديموكس_ديموكس_حمّل_حالة_قاموس` | `demucs.demucs.Demucs.load_state_dict` | دالة |
| `ديموكس_ديموكس_ديموكس_فاليد_طول` | `demucs.demucs.Demucs.valid_length` | دالة |
| `ديموكس_ديموكس_ديموكس_فوروارد` | `demucs.demucs.Demucs.forward` | دالة |
| `ديموكس_ديموكس_ريسكال_كونف` | `demucs.demucs.rescale_conv` | دالة |
| `ديموكس_ديموكس_ريسكال_مودول` | `demucs.demucs.rescale_module` | دالة |
| `ديموكس_ديموكس_لوكال_حالة` | `demucs.demucs.LocalState` | دالة |
| `ديموكس_ديموكس_لوكال_حالة_فوروارد` | `demucs.demucs.LocalState.forward` | دالة |
| `ديموكس_ريبو_أي_موديل_ريبو` | `demucs.repo.AnyModelRepo` | دالة |
| `ديموكس_ريبو_أي_موديل_ريبو_جلب_موديل` | `demucs.repo.AnyModelRepo.get_model` | دالة |
| `ديموكس_ريبو_أي_موديل_ريبو_قائمة_موديل` | `demucs.repo.AnyModelRepo.list_model` | دالة |
| `ديموكس_ريبو_أي_موديل_ريبو_يملك_موديل` | `demucs.repo.AnyModelRepo.has_model` | دالة |
| `ديموكس_ريبو_باج_فقط_ريبو` | `demucs.repo.BagOnlyRepo` | دالة |
| `ديموكس_ريبو_باج_فقط_ريبو_جلب_موديل` | `demucs.repo.BagOnlyRepo.get_model` | دالة |
| `ديموكس_ريبو_باج_فقط_ريبو_سكان` | `demucs.repo.BagOnlyRepo.scan` | دالة |
| `ديموكس_ريبو_باج_فقط_ريبو_قائمة_موديل` | `demucs.repo.BagOnlyRepo.list_model` | دالة |
| `ديموكس_ريبو_باج_فقط_ريبو_يملك_موديل` | `demucs.repo.BagOnlyRepo.has_model` | دالة |
| `ديموكس_ريبو_تشيك_تشيكسوم` | `demucs.repo.check_checksum` | دالة |
| `ديموكس_ريبو_ريموت_ريبو` | `demucs.repo.RemoteRepo` | دالة |
| `ديموكس_ريبو_ريموت_ريبو_جلب_موديل` | `demucs.repo.RemoteRepo.get_model` | دالة |
| `ديموكس_ريبو_ريموت_ريبو_قائمة_موديل` | `demucs.repo.RemoteRepo.list_model` | دالة |
| `ديموكس_ريبو_ريموت_ريبو_يملك_موديل` | `demucs.repo.RemoteRepo.has_model` | دالة |
| `ديموكس_ريبو_لوكال_ريبو` | `demucs.repo.LocalRepo` | دالة |
| `ديموكس_ريبو_لوكال_ريبو_جلب_موديل` | `demucs.repo.LocalRepo.get_model` | دالة |
| `ديموكس_ريبو_لوكال_ريبو_سكان` | `demucs.repo.LocalRepo.scan` | دالة |
| `ديموكس_ريبو_لوكال_ريبو_قائمة_موديل` | `demucs.repo.LocalRepo.list_model` | دالة |
| `ديموكس_ريبو_لوكال_ريبو_يملك_موديل` | `demucs.repo.LocalRepo.has_model` | دالة |
| `ديموكس_ريبو_موديل_فقط_ريبو` | `demucs.repo.ModelOnlyRepo` | دالة |
| `ديموكس_ريبو_موديل_فقط_ريبو_جلب_موديل` | `demucs.repo.ModelOnlyRepo.get_model` | دالة |
| `ديموكس_ريبو_موديل_فقط_ريبو_قائمة_موديل` | `demucs.repo.ModelOnlyRepo.list_model` | دالة |
| `ديموكس_ريبو_موديل_فقط_ريبو_يملك_موديل` | `demucs.repo.ModelOnlyRepo.has_model` | دالة |
| `ديموكس_ريبو_موديل_لودينج_خطأ` | `demucs.repo.ModelLoadingError` | دالة |
| `ديموكس_ريبيتش_ريبيتش` | `demucs.repitch.repitch` | دالة |
| `ديموكس_ريبيتش_ريبيتشيد_غلاف` | `demucs.repitch.RepitchedWrapper` | دالة |
| `ديموكس_سبيك_سبيكترو` | `demucs.spec.spectro` | دالة |
| `ديموكس_سبيك_يسبيكترو` | `demucs.spec.ispectro` | دالة |
| `ديموكس_ستاتيس_انسخ_حالة` | `demucs.states.copy_state` | دالة |
| `ديموكس_ستاتيس_جلب_حالة` | `demucs.states.get_state` | دالة |
| `ديموكس_ستاتيس_جلب_كوانتيزير` | `demucs.states.get_quantizer` | دالة |
| `ديموكس_ستاتيس_حمّل_موديل` | `demucs.states.load_model` | دالة |
| `ديموكس_ستاتيس_ساف_ويث_تشيكسوم` | `demucs.states.save_with_checksum` | دالة |
| `ديموكس_ستاتيس_سواب_حالة` | `demucs.states.swap_state` | دالة |
| `ديموكس_ستاتيس_سيرياليز_موديل` | `demucs.states.serialize_model` | دالة |
| `ديموكس_ستاتيس_ضبط_حالة` | `demucs.states.set_state` | دالة |
| `ديموكس_ستاتيس_كابتور_ينيت` | `demucs.states.capture_init` | دالة |
| `ديموكس_سفد_بوير_يتيراتيون` | `demucs.svd.power_iteration` | دالة |
| `ديموكس_سفد_سفد_بينالتي` | `demucs.svd.svd_penalty` | دالة |
| `ديموكس_سيبارات_جلب_بارسير` | `demucs.separate.get_parser` | دالة |
| `ديموكس_سيبارات_مين` | `demucs.separate.main` | دالة |
| `ديموكس_هتديموكس_HT_ديموكس` | `demucs.htdemucs.HTDemucs` | دالة |
| `ديموكس_هتديموكس_HT_ديموكس_فاليد_طول` | `demucs.htdemucs.HTDemucs.valid_length` | دالة |
| `ديموكس_هتديموكس_HT_ديموكس_فوروارد` | `demucs.htdemucs.HTDemucs.forward` | دالة |
| `ديموكس_هديموكس_H_ديك_لير` | `demucs.hdemucs.HDecLayer` | دالة |
| `ديموكس_هديموكس_H_ديك_لير_فوروارد` | `demucs.hdemucs.HDecLayer.forward` | دالة |
| `ديموكس_هديموكس_H_ديموكس` | `demucs.hdemucs.HDemucs` | دالة |
| `ديموكس_هديموكس_H_ديموكس_فوروارد` | `demucs.hdemucs.HDemucs.forward` | دالة |
| `ديموكس_هديموكس_H_ينك_لير` | `demucs.hdemucs.HEncLayer` | دالة |
| `ديموكس_هديموكس_H_ينك_لير_فوروارد` | `demucs.hdemucs.HEncLayer.forward` | دالة |
| `ديموكس_هديموكس_حشو_1_د` | `demucs.hdemucs.pad1d` | دالة |
| `ديموكس_هديموكس_سكاليد_يمبيدينج` | `demucs.hdemucs.ScaledEmbedding` | دالة |
| `ديموكس_هديموكس_سكاليد_يمبيدينج_فوروارد` | `demucs.hdemucs.ScaledEmbedding.forward` | دالة |
| `ديموكس_هديموكس_مولتي_وراب` | `demucs.hdemucs.MultiWrap` | دالة |
| `ديموكس_هديموكس_مولتي_وراب_فوروارد` | `demucs.hdemucs.MultiWrap.forward` | دالة |
| `ديموكس_هف_جلب_هف_موديل` | `demucs.hf.get_hf_model` | دالة |
| `ديموكس_هف_حمّل_سافيتينسورس_موديل` | `demucs.hf.load_safetensors_model` | دالة |
| `ديموكس_هف_هف_ريبو_اسم` | `demucs.hf.hf_repo_name` | دالة |
| `ديموكس_وتيلس_EMA` | `demucs.utils.EMA` | دالة |
| `ديموكس_وتيلس_بول_متري` | `demucs.utils.pull_metric` | دالة |
| `ديموكس_وتيلس_تيمب_فيليناميس` | `demucs.utils.temp_filenames` | دالة |
| `ديموكس_وتيلس_دومي_بول_يكسيكوتور` | `demucs.utils.DummyPoolExecutor` | دالة |
| `ديموكس_وتيلس_دومي_بول_يكسيكوتور_سوبميت` | `demucs.utils.DummyPoolExecutor.submit` | دالة |
| `ديموكس_وتيلس_دومي_بول_يكسيكوتور_شوتدون` | `demucs.utils.DummyPoolExecutor.shutdown` | دالة |
| `ديموكس_وتيلس_سيزيوف_فمت` | `demucs.utils.sizeof_fmt` | دالة |
| `ديموكس_وتيلس_سينتير_تريم` | `demucs.utils.center_trim` | دالة |
| `ديموكس_وتيلس_عشوائي_سوبسيت` | `demucs.utils.random_subset` | دالة |
| `ديموكس_وتيلس_فاتال` | `demucs.utils.fatal` | دالة |
| `ديموكس_وتيلس_ونفولد` | `demucs.utils.unfold` | دالة |
| `ديموكس_وينير_اتان_2` | `demucs.wiener.atan2` | دالة |
| `ديموكس_وينير_وينير` | `demucs.wiener.wiener` | دالة |
| `ديموكس_وينير_يكسبيكتاتيون_ماكسيميزاتيون` | `demucs.wiener.expectation_maximization` | دالة |
| `ديموكس_يما_موديل_EMA` | `demucs.ema.ModelEMA` | دالة |
| `ديموكس_يما_موديل_EMA_حالة_قاموس` | `demucs.ema.ModelEMA.state_dict` | دالة |
| `ديموكس_يما_موديل_EMA_حدّث` | `demucs.ema.ModelEMA.update` | دالة |
| `ديموكس_يما_موديل_EMA_حمّل_حالة_قاموس` | `demucs.ema.ModelEMA.load_state_dict` | دالة |
| `ديموكس_يما_موديل_EMA_سواب` | `demucs.ema.ModelEMA.swap` | دالة |
| `ديموكس_بريترينيد_ROOT_URL` | `demucs.pretrained.ROOT_URL` | ثابت |
| `ديموكس_بريترينيد_افتراضي_MODEL` | `demucs.pretrained.DEFAULT_MODEL` | ثابت |
| `ديموكس_هف_افتراضي_ناميسباك` | `demucs.hf.DEFAULT_NAMESPACE` | ثابت |
