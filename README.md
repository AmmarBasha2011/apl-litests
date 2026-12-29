Last updated: 2026-12-26

# مكتبة litests للغة APL

مكتبة litests للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `litests`.

## التثبيت

```
عمار مكتبة تحميل litests
```

أو من داخل مشروعك:

```apl
استورد litests
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `litests`، فلازم تكون متسطبة:

```
pip install litests
```

## الكلمات اللي بتضيفها

**165 عنصراً عربياً** (الدوال: 165، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_ادابتير_أساس_ادابتير` | `litests.adapter.base.Adapter` | دالة |
| `مكتبة_ادابتير_أساس_ادابتير_إيقاف_ريسبونس` | `litests.adapter.base.Adapter.stop_response` | دالة |
| `مكتبة_ادابتير_أساس_ادابتير_هاندل_ريسبونس` | `litests.adapter.base.Adapter.handle_response` | دالة |
| `مكتبة_ادابتير_هتب_تشات_ريكويست` | `litests.adapter.http.ChatRequest` | دالة |
| `مكتبة_ادابتير_هتب_تشات_ريكويست_إلى_ستس_ريكويست` | `litests.adapter.http.ChatRequest.to_sts_request` | دالة |
| `مكتبة_ادابتير_هتب_تشات_مقطع_ريسبونس` | `litests.adapter.http.ChatChunkResponse` | دالة |
| `مكتبة_ادابتير_هتب_ملف` | `litests.adapter.http.File` | دالة |
| `مكتبة_ادابتير_هتب_هتب_ادابتير` | `litests.adapter.http.HttpAdapter` | دالة |
| `مكتبة_ادابتير_هتب_هتب_ادابتير_إيقاف_ريسبونس` | `litests.adapter.http.HttpAdapter.stop_response` | دالة |
| `مكتبة_ادابتير_هتب_هتب_ادابتير_جلب_ابي_راوتير` | `litests.adapter.http.HttpAdapter.get_api_router` | دالة |
| `مكتبة_ادابتير_هتب_هتب_ادابتير_هاندل_ريسبونس` | `litests.adapter.http.HttpAdapter.handle_response` | دالة |
| `مكتبة_ادابتير_ويبسوكيت_ويب_سوكيت_ادابتير` | `litests.adapter.websocket.WebSocketAdapter` | دالة |
| `مكتبة_ادابتير_ويبسوكيت_ويب_سوكيت_ادابتير_بروسيس_ويبسوكيت` | `litests.adapter.websocket.WebSocketAdapter.process_websocket` | دالة |
| `مكتبة_ادابتير_ويبسوكيت_ويب_سوكيت_ادابتير_جلب_ويبسوكيت_راوتير` | `litests.adapter.websocket.WebSocketAdapter.get_websocket_router` | دالة |
| `مكتبة_ادابتير_ويبسوكيت_ويب_سوكيت_سيسيون_بيانات` | `litests.adapter.websocket.WebSocketSessionData` | دالة |
| `مكتبة_بيبيلين_ليت_STS` | `litests.pipeline.LiteSTS` | دالة |
| `مكتبة_بيبيلين_ليت_STS_إيقاف_ريسبونس_افتراضي` | `litests.pipeline.LiteSTS.stop_response_default` | دالة |
| `مكتبة_بيبيلين_ليت_STS_بروسيس_اوديو_سامبليس` | `litests.pipeline.LiteSTS.process_audio_samples` | دالة |
| `مكتبة_بيبيلين_ليت_STS_بروسيس_لم_مقطع` | `litests.pipeline.LiteSTS.process_llm_chunk` | دالة |
| `مكتبة_بيبيلين_ليت_STS_بروسيس_لم_مقطع_افتراضي` | `litests.pipeline.LiteSTS.process_llm_chunk_default` | دالة |
| `مكتبة_بيبيلين_ليت_STS_شوتدون` | `litests.pipeline.LiteSTS.shutdown` | دالة |
| `مكتبة_بيبيلين_ليت_STS_عند_فينيش` | `litests.pipeline.LiteSTS.on_finish` | دالة |
| `مكتبة_بيبيلين_ليت_STS_عند_فينيش_افتراضي` | `litests.pipeline.LiteSTS.on_finish_default` | دالة |
| `مكتبة_بيبيلين_ليت_STS_عند_قبل_تس` | `litests.pipeline.LiteSTS.on_before_tts` | دالة |
| `مكتبة_بيبيلين_ليت_STS_عند_قبل_تس_افتراضي` | `litests.pipeline.LiteSTS.on_before_tts_default` | دالة |
| `مكتبة_بيبيلين_ليت_STS_عند_قبل_لم` | `litests.pipeline.LiteSTS.on_before_llm` | دالة |
| `مكتبة_بيبيلين_ليت_STS_عند_قبل_لم_افتراضي` | `litests.pipeline.LiteSTS.on_before_llm_default` | دالة |
| `مكتبة_بيبيلين_ليت_STS_فيناليز` | `litests.pipeline.LiteSTS.finalize` | دالة |
| `مكتبة_بيبيلين_ليت_STS_هاندل_ريسبونس_افتراضي` | `litests.pipeline.LiteSTS.handle_response_default` | دالة |
| `مكتبة_بيبيلين_ليت_STS_هل_اواك` | `litests.pipeline.LiteSTS.is_awake` | دالة |
| `مكتبة_بيبيلين_ليت_STS_هل_ترانساكتيون_اكتيف` | `litests.pipeline.LiteSTS.is_transaction_active` | دالة |
| `مكتبة_بيبيلين_ليت_STS_ينفوك` | `litests.pipeline.LiteSTS.invoke` | دالة |
| `مكتبة_بيرفورمانك_ريكوردير_أساس_بيرفورمانك_ريكورد` | `litests.performance_recorder.base.PerformanceRecord` | دالة |
| `مكتبة_بيرفورمانك_ريكوردير_أساس_بيرفورمانك_ريكوردير` | `litests.performance_recorder.base.PerformanceRecorder` | دالة |
| `مكتبة_بيرفورمانك_ريكوردير_أساس_بيرفورمانك_ريكوردير_أغلق` | `litests.performance_recorder.base.PerformanceRecorder.close` | دالة |
| `مكتبة_بيرفورمانك_ريكوردير_أساس_بيرفورمانك_ريكوردير_ريكورد` | `litests.performance_recorder.base.PerformanceRecorder.record` | دالة |
| `مكتبة_بيرفورمانك_ريكوردير_سقليت_SQ_ليت_بيرفورمانك_ريكوردير` | `litests.performance_recorder.sqlite.SQLitePerformanceRecorder` | دالة |
| `مكتبة_بيرفورمانك_ريكوردير_سقليت_SQ_ليت_بيرفورمانك_ريكوردير_أدرج_ريكورد` | `litests.performance_recorder.sqlite.SQLitePerformanceRecorder.insert_record` | دالة |
| `مكتبة_بيرفورمانك_ريكوردير_سقليت_SQ_ليت_بيرفورمانك_ريكوردير_أغلق` | `litests.performance_recorder.sqlite.SQLitePerformanceRecorder.close` | دالة |
| `مكتبة_بيرفورمانك_ريكوردير_سقليت_SQ_ليت_بيرفورمانك_ريكوردير_بدء_وركير` | `litests.performance_recorder.sqlite.SQLitePerformanceRecorder.start_worker` | دالة |
| `مكتبة_بيرفورمانك_ريكوردير_سقليت_SQ_ليت_بيرفورمانك_ريكوردير_ريكورد` | `litests.performance_recorder.sqlite.SQLitePerformanceRecorder.record` | دالة |
| `مكتبة_بيرفورمانك_ريكوردير_سقليت_SQ_ليت_بيرفورمانك_ريكوردير_ينيت_دب` | `litests.performance_recorder.sqlite.SQLitePerformanceRecorder.init_db` | دالة |
| `مكتبة_تس_أساس_سبيتش_سينثيسيزير` | `litests.tts.base.SpeechSynthesizer` | دالة |
| `مكتبة_تس_أساس_سبيتش_سينثيسيزير_أغلق` | `litests.tts.base.SpeechSynthesizer.close` | دالة |
| `مكتبة_تس_أساس_سبيتش_سينثيسيزير_بارس_ستيل` | `litests.tts.base.SpeechSynthesizer.parse_style` | دالة |
| `مكتبة_تس_أساس_سبيتش_سينثيسيزير_دومي` | `litests.tts.base.SpeechSynthesizerDummy` | دالة |
| `مكتبة_تس_أساس_سبيتش_سينثيسيزير_دومي_سينثيسيز` | `litests.tts.base.SpeechSynthesizerDummy.synthesize` | دالة |
| `مكتبة_تس_أساس_سبيتش_سينثيسيزير_سينثيسيز` | `litests.tts.base.SpeechSynthesizer.synthesize` | دالة |
| `مكتبة_تس_ازور_ازور_سبيتش_سينثيسيزير` | `litests.tts.azure.AzureSpeechSynthesizer` | دالة |
| `مكتبة_تس_ازور_ازور_سبيتش_سينثيسيزير_سينثيسيز` | `litests.tts.azure.AzureSpeechSynthesizer.synthesize` | دالة |
| `مكتبة_تس_جوجل_جوجل_سبيتش_سينثيسيزير` | `litests.tts.google.GoogleSpeechSynthesizer` | دالة |
| `مكتبة_تس_جوجل_جوجل_سبيتش_سينثيسيزير_سينثيسيز` | `litests.tts.google.GoogleSpeechSynthesizer.synthesize` | دالة |
| `مكتبة_تس_سبيتش_جاتيوي_سبيتش_جاتيوي_سبيتش_سينثيسيزير` | `litests.tts.speech_gateway.SpeechGatewaySpeechSynthesizer` | دالة |
| `مكتبة_تس_سبيتش_جاتيوي_سبيتش_جاتيوي_سبيتش_سينثيسيزير_سينثيسيز` | `litests.tts.speech_gateway.SpeechGatewaySpeechSynthesizer.synthesize` | دالة |
| `مكتبة_تس_فويسيفوكس_فويسيفوكس_سبيتش_سينثيسيزير` | `litests.tts.voicevox.VoicevoxSpeechSynthesizer` | دالة |
| `مكتبة_تس_فويسيفوكس_فويسيفوكس_سبيتش_سينثيسيزير_جلب_اوديو_كويري` | `litests.tts.voicevox.VoicevoxSpeechSynthesizer.get_audio_query` | دالة |
| `مكتبة_تس_فويسيفوكس_فويسيفوكس_سبيتش_سينثيسيزير_سينثيسيز` | `litests.tts.voicevox.VoicevoxSpeechSynthesizer.synthesize` | دالة |
| `مكتبة_تس_وبيني_افتح_AI_سبيتش_سينثيسيزير` | `litests.tts.openai.OpenAISpeechSynthesizer` | دالة |
| `مكتبة_تس_وبيني_افتح_AI_سبيتش_سينثيسيزير_سينثيسيز` | `litests.tts.openai.OpenAISpeechSynthesizer.synthesize` | دالة |
| `مكتبة_ست_أساس_سبيتش_ريكوجنيزير` | `litests.stt.base.SpeechRecognizer` | دالة |
| `مكتبة_ست_أساس_سبيتش_ريكوجنيزير_أغلق` | `litests.stt.base.SpeechRecognizer.close` | دالة |
| `مكتبة_ست_أساس_سبيتش_ريكوجنيزير_ترانسكريب` | `litests.stt.base.SpeechRecognizer.transcribe` | دالة |
| `مكتبة_ست_أساس_سبيتش_ريكوجنيزير_دومي` | `litests.stt.base.SpeechRecognizerDummy` | دالة |
| `مكتبة_ست_أساس_سبيتش_ريكوجنيزير_دومي_ترانسكريب` | `litests.stt.base.SpeechRecognizerDummy.transcribe` | دالة |
| `مكتبة_ست_ازور_ازور_سبيتش_ريكوجنيزير` | `litests.stt.azure.AzureSpeechRecognizer` | دالة |
| `مكتبة_ست_ازور_ازور_سبيتش_ريكوجنيزير_إلى_واف_ملف` | `litests.stt.azure.AzureSpeechRecognizer.to_wave_file` | دالة |
| `مكتبة_ست_ازور_ازور_سبيتش_ريكوجنيزير_ترانسكريب` | `litests.stt.azure.AzureSpeechRecognizer.transcribe` | دالة |
| `مكتبة_ست_ازور_ازور_سبيتش_ريكوجنيزير_ترانسكريب_فاست` | `litests.stt.azure.AzureSpeechRecognizer.transcribe_fast` | دالة |
| `مكتبة_ست_ازور_ازور_سبيتش_ريكوجنيزير_ترانسكريب_كلاسيك` | `litests.stt.azure.AzureSpeechRecognizer.transcribe_classic` | دالة |
| `مكتبة_ست_جوجل_جوجل_سبيتش_ريكوجنيزير` | `litests.stt.google.GoogleSpeechRecognizer` | دالة |
| `مكتبة_ست_جوجل_جوجل_سبيتش_ريكوجنيزير_ترانسكريب` | `litests.stt.google.GoogleSpeechRecognizer.transcribe` | دالة |
| `مكتبة_ست_وبيني_افتح_AI_سبيتش_ريكوجنيزير` | `litests.stt.openai.OpenAISpeechRecognizer` | دالة |
| `مكتبة_ست_وبيني_افتح_AI_سبيتش_ريكوجنيزير_إلى_واف_ملف` | `litests.stt.openai.OpenAISpeechRecognizer.to_wave_file` | دالة |
| `مكتبة_ست_وبيني_افتح_AI_سبيتش_ريكوجنيزير_ترانسكريب` | `litests.stt.openai.OpenAISpeechRecognizer.transcribe` | دالة |
| `مكتبة_فاد_أساس_سبيتش_ديتيكتور` | `litests.vad.base.SpeechDetector` | دالة |
| `مكتبة_فاد_أساس_سبيتش_ديتيكتور_بروسيس_تدفق` | `litests.vad.base.SpeechDetector.process_stream` | دالة |
| `مكتبة_فاد_أساس_سبيتش_ديتيكتور_بروسيس_سامبليس` | `litests.vad.base.SpeechDetector.process_samples` | دالة |
| `مكتبة_فاد_أساس_سبيتش_ديتيكتور_دومي` | `litests.vad.base.SpeechDetectorDummy` | دالة |
| `مكتبة_فاد_أساس_سبيتش_ديتيكتور_دومي_بروسيس_تدفق` | `litests.vad.base.SpeechDetectorDummy.process_stream` | دالة |
| `مكتبة_فاد_أساس_سبيتش_ديتيكتور_دومي_بروسيس_سامبليس` | `litests.vad.base.SpeechDetectorDummy.process_samples` | دالة |
| `مكتبة_فاد_أساس_سبيتش_ديتيكتور_دومي_فيناليز_سيسيون` | `litests.vad.base.SpeechDetectorDummy.finalize_session` | دالة |
| `مكتبة_فاد_أساس_سبيتش_ديتيكتور_عند_سبيتش_ديتيكتيد` | `litests.vad.base.SpeechDetector.on_speech_detected` | دالة |
| `مكتبة_فاد_أساس_سبيتش_ديتيكتور_عند_سبيتش_ديتيكتيد_افتراضي` | `litests.vad.base.SpeechDetector.on_speech_detected_default` | دالة |
| `مكتبة_فاد_أساس_سبيتش_ديتيكتور_فيناليز_سيسيون` | `litests.vad.base.SpeechDetector.finalize_session` | دالة |
| `مكتبة_فاد_ستاندارد_ريكوردينج_سيسيون` | `litests.vad.standard.RecordingSession` | دالة |
| `مكتبة_فاد_ستاندارد_ريكوردينج_سيسيون_ريسيت` | `litests.vad.standard.RecordingSession.reset` | دالة |
| `مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور` | `litests.vad.standard.StandardSpeechDetector` | دالة |
| `مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_احذف_سيسيون` | `litests.vad.standard.StandardSpeechDetector.delete_session` | دالة |
| `مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_بروسيس_تدفق` | `litests.vad.standard.StandardSpeechDetector.process_stream` | دالة |
| `مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_بروسيس_سامبليس` | `litests.vad.standard.StandardSpeechDetector.process_samples` | دالة |
| `مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_جلب_سيسيون` | `litests.vad.standard.StandardSpeechDetector.get_session` | دالة |
| `مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_جلب_سيسيون_بيانات` | `litests.vad.standard.StandardSpeechDetector.get_session_data` | دالة |
| `مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_ريسيت_سيسيون` | `litests.vad.standard.StandardSpeechDetector.reset_session` | دالة |
| `مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_ضبط_سيسيون_بيانات` | `litests.vad.standard.StandardSpeechDetector.set_session_data` | دالة |
| `مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_ضبط_فولوم_دب_ثريشولد` | `litests.vad.standard.StandardSpeechDetector.set_volume_db_threshold` | دالة |
| `مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_فيناليز_سيسيون` | `litests.vad.standard.StandardSpeechDetector.finalize_session` | دالة |
| `مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_يكسيكوت_عند_سبيتش_ديتيكتيد` | `litests.vad.standard.StandardSpeechDetector.execute_on_speech_detected` | دالة |
| `مكتبة_فويك_ريكوردير_أساس_ريسبونس_فويسيس` | `litests.voice_recorder.base.ResponseVoices` | دالة |
| `مكتبة_فويك_ريكوردير_أساس_ريكويست_فويك` | `litests.voice_recorder.base.RequestVoice` | دالة |
| `مكتبة_فويك_ريكوردير_أساس_فويك` | `litests.voice_recorder.base.Voice` | دالة |
| `مكتبة_فويك_ريكوردير_أساس_فويك_ريكوردير` | `litests.voice_recorder.base.VoiceRecorder` | دالة |
| `مكتبة_فويك_ريكوردير_أساس_فويك_ريكوردير_إلى_يكستينسيون` | `litests.voice_recorder.base.VoiceRecorder.to_extension` | دالة |
| `مكتبة_فويك_ريكوردير_أساس_فويك_ريكوردير_إنشاء_واف_هيدير` | `litests.voice_recorder.base.VoiceRecorder.create_wav_header` | دالة |
| `مكتبة_فويك_ريكوردير_أساس_فويك_ريكوردير_إيقاف` | `litests.voice_recorder.base.VoiceRecorder.stop` | دالة |
| `مكتبة_فويك_ريكوردير_أساس_فويك_ريكوردير_ريكورد` | `litests.voice_recorder.base.VoiceRecorder.record` | دالة |
| `مكتبة_فويك_ريكوردير_أساس_فويك_ريكوردير_ساف_فويك` | `litests.voice_recorder.base.VoiceRecorder.save_voice` | دالة |
| `مكتبة_فويك_ريكوردير_ازور_ستوراج_ازور_بلوب_فويك_ريكوردير` | `litests.voice_recorder.azure_storage.AzureBlobVoiceRecorder` | دالة |
| `مكتبة_فويك_ريكوردير_ازور_ستوراج_ازور_بلوب_فويك_ريكوردير_أغلق` | `litests.voice_recorder.azure_storage.AzureBlobVoiceRecorder.close` | دالة |
| `مكتبة_فويك_ريكوردير_ازور_ستوراج_ازور_بلوب_فويك_ريكوردير_ساف_فويك` | `litests.voice_recorder.azure_storage.AzureBlobVoiceRecorder.save_voice` | دالة |
| `مكتبة_فويك_ريكوردير_ملف_ملف_فويك_ريكوردير` | `litests.voice_recorder.file.FileVoiceRecorder` | دالة |
| `مكتبة_فويك_ريكوردير_ملف_ملف_فويك_ريكوردير_ساف_فويك` | `litests.voice_recorder.file.FileVoiceRecorder.save_voice` | دالة |
| `مكتبة_لم_أساس_LLM_ريسبونس` | `litests.llm.base.LLMResponse` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك` | `litests.llm.base.LLMService` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_احذف_كونترول_تاجس` | `litests.llm.base.LLMService.remove_control_tags` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_تشات_تدفق` | `litests.llm.base.LLMService.chat_stream` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_تول` | `litests.llm.base.LLMService.tool` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_جلب_ديناميك_تولس` | `litests.llm.base.LLMService.get_dynamic_tools` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_جلب_ديناميك_تولس_افتراضي` | `litests.llm.base.LLMService.get_dynamic_tools_default` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_جلب_سيستيم_برومبت` | `litests.llm.base.LLMService.get_system_prompt` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_جلب_لم_تدفق_ريسبونس` | `litests.llm.base.LLMService.get_llm_stream_response` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_حدّث_كونتيكست` | `litests.llm.base.LLMService.update_context` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_ريبلاك_آخر_خيار_قسّم_حرف` | `litests.llm.base.LLMService.replace_last_option_split_char` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_ريكويست_صفّي` | `litests.llm.base.LLMService.request_filter` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_ريكويست_صفّي_افتراضي` | `litests.llm.base.LLMService.request_filter_default` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_عند_قبل_تول_كالس` | `litests.llm.base.LLMService.on_before_tool_calls` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_عند_قبل_تول_كالس_افتراضي` | `litests.llm.base.LLMService.on_before_tool_calls_default` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_كومبوس_ميساجيس` | `litests.llm.base.LLMService.compose_messages` | دالة |
| `مكتبة_لم_أساس_LLM_سيرفيك_يكسيكوت_تول` | `litests.llm.base.LLMService.execute_tool` | دالة |
| `مكتبة_لم_أساس_تول` | `litests.llm.base.Tool` | دالة |
| `مكتبة_لم_أساس_تول_استدعاء` | `litests.llm.base.ToolCall` | دالة |
| `مكتبة_لم_تشاتجبت_تشات_GPT_سيرفيك` | `litests.llm.chatgpt.ChatGPTService` | دالة |
| `مكتبة_لم_تشاتجبت_تشات_GPT_سيرفيك_تول` | `litests.llm.chatgpt.ChatGPTService.tool` | دالة |
| `مكتبة_لم_تشاتجبت_تشات_GPT_سيرفيك_جلب_ديناميك_تولس_افتراضي` | `litests.llm.chatgpt.ChatGPTService.get_dynamic_tools_default` | دالة |
| `مكتبة_لم_تشاتجبت_تشات_GPT_سيرفيك_جلب_لم_تدفق_ريسبونس` | `litests.llm.chatgpt.ChatGPTService.get_llm_stream_response` | دالة |
| `مكتبة_لم_تشاتجبت_تشات_GPT_سيرفيك_حدّث_كونتيكست` | `litests.llm.chatgpt.ChatGPTService.update_context` | دالة |
| `مكتبة_لم_تشاتجبت_تشات_GPT_سيرفيك_كومبوس_ميساجيس` | `litests.llm.chatgpt.ChatGPTService.compose_messages` | دالة |
| `مكتبة_لم_جيميني_جيميني_سيرفيك` | `litests.llm.gemini.GeminiService` | دالة |
| `مكتبة_لم_جيميني_جيميني_سيرفيك_بريفليغت` | `litests.llm.gemini.GeminiService.preflight` | دالة |
| `مكتبة_لم_جيميني_جيميني_سيرفيك_تول` | `litests.llm.gemini.GeminiService.tool` | دالة |
| `مكتبة_لم_جيميني_جيميني_سيرفيك_جلب_ديناميك_تولس_افتراضي` | `litests.llm.gemini.GeminiService.get_dynamic_tools_default` | دالة |
| `مكتبة_لم_جيميني_جيميني_سيرفيك_جلب_لم_تدفق_ريسبونس` | `litests.llm.gemini.GeminiService.get_llm_stream_response` | دالة |
| `مكتبة_لم_جيميني_جيميني_سيرفيك_حدّث_كونتيكست` | `litests.llm.gemini.GeminiService.update_context` | دالة |
| `مكتبة_لم_جيميني_جيميني_سيرفيك_دونلود_يماج` | `litests.llm.gemini.GeminiService.download_image` | دالة |
| `مكتبة_لم_جيميني_جيميني_سيرفيك_كومبوس_ميساجيس` | `litests.llm.gemini.GeminiService.compose_messages` | دالة |
| `مكتبة_لم_ديفي_ديفي_سيرفيك` | `litests.llm.dify.DifyService` | دالة |
| `مكتبة_لم_ديفي_ديفي_سيرفيك_جلب_لم_تدفق_ريسبونس` | `litests.llm.dify.DifyService.get_llm_stream_response` | دالة |
| `مكتبة_لم_ديفي_ديفي_سيرفيك_حدّث_كونتيكست` | `litests.llm.dify.DifyService.update_context` | دالة |
| `مكتبة_لم_ديفي_ديفي_سيرفيك_كومبوس_ميساجيس` | `litests.llm.dify.DifyService.compose_messages` | دالة |
| `مكتبة_لم_كونتيكست_ماناجير_أساس_SQ_ليت_كونتيكست_ماناجير` | `litests.llm.context_manager.base.SQLiteContextManager` | دالة |
| `مكتبة_لم_كونتيكست_ماناجير_أساس_SQ_ليت_كونتيكست_ماناجير_أضف_هيستوريس` | `litests.llm.context_manager.base.SQLiteContextManager.add_histories` | دالة |
| `مكتبة_لم_كونتيكست_ماناجير_أساس_SQ_ليت_كونتيكست_ماناجير_جلب_آخر_كريتيد_عند` | `litests.llm.context_manager.base.SQLiteContextManager.get_last_created_at` | دالة |
| `مكتبة_لم_كونتيكست_ماناجير_أساس_SQ_ليت_كونتيكست_ماناجير_جلب_هيستوريس` | `litests.llm.context_manager.base.SQLiteContextManager.get_histories` | دالة |
| `مكتبة_لم_كونتيكست_ماناجير_أساس_SQ_ليت_كونتيكست_ماناجير_ينيت_دب` | `litests.llm.context_manager.base.SQLiteContextManager.init_db` | دالة |
| `مكتبة_لم_كونتيكست_ماناجير_أساس_كونتيكست_ماناجير` | `litests.llm.context_manager.base.ContextManager` | دالة |
| `مكتبة_لم_كونتيكست_ماناجير_أساس_كونتيكست_ماناجير_أضف_هيستوريس` | `litests.llm.context_manager.base.ContextManager.add_histories` | دالة |
| `مكتبة_لم_كونتيكست_ماناجير_أساس_كونتيكست_ماناجير_جلب_آخر_كريتيد_عند` | `litests.llm.context_manager.base.ContextManager.get_last_created_at` | دالة |
| `مكتبة_لم_كونتيكست_ماناجير_أساس_كونتيكست_ماناجير_جلب_هيستوريس` | `litests.llm.context_manager.base.ContextManager.get_histories` | دالة |
| `مكتبة_لم_ليتيلم_ليت_LLM_سيرفيك` | `litests.llm.litellm.LiteLLMService` | دالة |
| `مكتبة_لم_ليتيلم_ليت_LLM_سيرفيك_تول` | `litests.llm.litellm.LiteLLMService.tool` | دالة |
| `مكتبة_لم_ليتيلم_ليت_LLM_سيرفيك_جلب_ديناميك_تولس_افتراضي` | `litests.llm.litellm.LiteLLMService.get_dynamic_tools_default` | دالة |
| `مكتبة_لم_ليتيلم_ليت_LLM_سيرفيك_جلب_لم_تدفق_ريسبونس` | `litests.llm.litellm.LiteLLMService.get_llm_stream_response` | دالة |
| `مكتبة_لم_ليتيلم_ليت_LLM_سيرفيك_حدّث_كونتيكست` | `litests.llm.litellm.LiteLLMService.update_context` | دالة |
| `مكتبة_لم_ليتيلم_ليت_LLM_سيرفيك_كومبوس_ميساجيس` | `litests.llm.litellm.LiteLLMService.compose_messages` | دالة |
| `مكتبة_موديلس_STS_ريسبونس` | `litests.models.STSResponse` | دالة |
| `مكتبة_موديلس_STS_ريكويست` | `litests.models.STSRequest` | دالة |
