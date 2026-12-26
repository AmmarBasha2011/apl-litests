"""مولّد تلقائياً — مكتبة litests لـ APL.

مكتبة litests للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية litests، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LITESTS_FUNCS = {
    "مكتبة_ادابتير_أساس_ادابتير": "litests.adapter.base.Adapter",
    "مكتبة_ادابتير_أساس_ادابتير_إيقاف_ريسبونس": "litests.adapter.base.Adapter.stop_response",
    "مكتبة_ادابتير_أساس_ادابتير_هاندل_ريسبونس": "litests.adapter.base.Adapter.handle_response",
    "مكتبة_ادابتير_هتب_تشات_ريكويست": "litests.adapter.http.ChatRequest",
    "مكتبة_ادابتير_هتب_تشات_ريكويست_إلى_ستس_ريكويست": "litests.adapter.http.ChatRequest.to_sts_request",
    "مكتبة_ادابتير_هتب_تشات_مقطع_ريسبونس": "litests.adapter.http.ChatChunkResponse",
    "مكتبة_ادابتير_هتب_ملف": "litests.adapter.http.File",
    "مكتبة_ادابتير_هتب_هتب_ادابتير": "litests.adapter.http.HttpAdapter",
    "مكتبة_ادابتير_هتب_هتب_ادابتير_إيقاف_ريسبونس": "litests.adapter.http.HttpAdapter.stop_response",
    "مكتبة_ادابتير_هتب_هتب_ادابتير_جلب_ابي_راوتير": "litests.adapter.http.HttpAdapter.get_api_router",
    "مكتبة_ادابتير_هتب_هتب_ادابتير_هاندل_ريسبونس": "litests.adapter.http.HttpAdapter.handle_response",
    "مكتبة_ادابتير_ويبسوكيت_ويب_سوكيت_ادابتير": "litests.adapter.websocket.WebSocketAdapter",
    "مكتبة_ادابتير_ويبسوكيت_ويب_سوكيت_ادابتير_بروسيس_ويبسوكيت": "litests.adapter.websocket.WebSocketAdapter.process_websocket",
    "مكتبة_ادابتير_ويبسوكيت_ويب_سوكيت_ادابتير_جلب_ويبسوكيت_راوتير": "litests.adapter.websocket.WebSocketAdapter.get_websocket_router",
    "مكتبة_ادابتير_ويبسوكيت_ويب_سوكيت_سيسيون_بيانات": "litests.adapter.websocket.WebSocketSessionData",
    "مكتبة_بيبيلين_ليت_STS": "litests.pipeline.LiteSTS",
    "مكتبة_بيبيلين_ليت_STS_إيقاف_ريسبونس_افتراضي": "litests.pipeline.LiteSTS.stop_response_default",
    "مكتبة_بيبيلين_ليت_STS_بروسيس_اوديو_سامبليس": "litests.pipeline.LiteSTS.process_audio_samples",
    "مكتبة_بيبيلين_ليت_STS_بروسيس_لم_مقطع": "litests.pipeline.LiteSTS.process_llm_chunk",
    "مكتبة_بيبيلين_ليت_STS_بروسيس_لم_مقطع_افتراضي": "litests.pipeline.LiteSTS.process_llm_chunk_default",
    "مكتبة_بيبيلين_ليت_STS_شوتدون": "litests.pipeline.LiteSTS.shutdown",
    "مكتبة_بيبيلين_ليت_STS_عند_فينيش": "litests.pipeline.LiteSTS.on_finish",
    "مكتبة_بيبيلين_ليت_STS_عند_فينيش_افتراضي": "litests.pipeline.LiteSTS.on_finish_default",
    "مكتبة_بيبيلين_ليت_STS_عند_قبل_تس": "litests.pipeline.LiteSTS.on_before_tts",
    "مكتبة_بيبيلين_ليت_STS_عند_قبل_تس_افتراضي": "litests.pipeline.LiteSTS.on_before_tts_default",
    "مكتبة_بيبيلين_ليت_STS_عند_قبل_لم": "litests.pipeline.LiteSTS.on_before_llm",
    "مكتبة_بيبيلين_ليت_STS_عند_قبل_لم_افتراضي": "litests.pipeline.LiteSTS.on_before_llm_default",
    "مكتبة_بيبيلين_ليت_STS_فيناليز": "litests.pipeline.LiteSTS.finalize",
    "مكتبة_بيبيلين_ليت_STS_هاندل_ريسبونس_افتراضي": "litests.pipeline.LiteSTS.handle_response_default",
    "مكتبة_بيبيلين_ليت_STS_هل_اواك": "litests.pipeline.LiteSTS.is_awake",
    "مكتبة_بيبيلين_ليت_STS_هل_ترانساكتيون_اكتيف": "litests.pipeline.LiteSTS.is_transaction_active",
    "مكتبة_بيبيلين_ليت_STS_ينفوك": "litests.pipeline.LiteSTS.invoke",
    "مكتبة_بيرفورمانك_ريكوردير_أساس_بيرفورمانك_ريكورد": "litests.performance_recorder.base.PerformanceRecord",
    "مكتبة_بيرفورمانك_ريكوردير_أساس_بيرفورمانك_ريكوردير": "litests.performance_recorder.base.PerformanceRecorder",
    "مكتبة_بيرفورمانك_ريكوردير_أساس_بيرفورمانك_ريكوردير_أغلق": "litests.performance_recorder.base.PerformanceRecorder.close",
    "مكتبة_بيرفورمانك_ريكوردير_أساس_بيرفورمانك_ريكوردير_ريكورد": "litests.performance_recorder.base.PerformanceRecorder.record",
    "مكتبة_بيرفورمانك_ريكوردير_سقليت_SQ_ليت_بيرفورمانك_ريكوردير": "litests.performance_recorder.sqlite.SQLitePerformanceRecorder",
    "مكتبة_بيرفورمانك_ريكوردير_سقليت_SQ_ليت_بيرفورمانك_ريكوردير_أدرج_ريكورد": "litests.performance_recorder.sqlite.SQLitePerformanceRecorder.insert_record",
    "مكتبة_بيرفورمانك_ريكوردير_سقليت_SQ_ليت_بيرفورمانك_ريكوردير_أغلق": "litests.performance_recorder.sqlite.SQLitePerformanceRecorder.close",
    "مكتبة_بيرفورمانك_ريكوردير_سقليت_SQ_ليت_بيرفورمانك_ريكوردير_بدء_وركير": "litests.performance_recorder.sqlite.SQLitePerformanceRecorder.start_worker",
    "مكتبة_بيرفورمانك_ريكوردير_سقليت_SQ_ليت_بيرفورمانك_ريكوردير_ريكورد": "litests.performance_recorder.sqlite.SQLitePerformanceRecorder.record",
    "مكتبة_بيرفورمانك_ريكوردير_سقليت_SQ_ليت_بيرفورمانك_ريكوردير_ينيت_دب": "litests.performance_recorder.sqlite.SQLitePerformanceRecorder.init_db",
    "مكتبة_تس_أساس_سبيتش_سينثيسيزير": "litests.tts.base.SpeechSynthesizer",
    "مكتبة_تس_أساس_سبيتش_سينثيسيزير_أغلق": "litests.tts.base.SpeechSynthesizer.close",
    "مكتبة_تس_أساس_سبيتش_سينثيسيزير_بارس_ستيل": "litests.tts.base.SpeechSynthesizer.parse_style",
    "مكتبة_تس_أساس_سبيتش_سينثيسيزير_دومي": "litests.tts.base.SpeechSynthesizerDummy",
    "مكتبة_تس_أساس_سبيتش_سينثيسيزير_دومي_سينثيسيز": "litests.tts.base.SpeechSynthesizerDummy.synthesize",
    "مكتبة_تس_أساس_سبيتش_سينثيسيزير_سينثيسيز": "litests.tts.base.SpeechSynthesizer.synthesize",
    "مكتبة_تس_ازور_ازور_سبيتش_سينثيسيزير": "litests.tts.azure.AzureSpeechSynthesizer",
    "مكتبة_تس_ازور_ازور_سبيتش_سينثيسيزير_سينثيسيز": "litests.tts.azure.AzureSpeechSynthesizer.synthesize",
    "مكتبة_تس_جوجل_جوجل_سبيتش_سينثيسيزير": "litests.tts.google.GoogleSpeechSynthesizer",
    "مكتبة_تس_جوجل_جوجل_سبيتش_سينثيسيزير_سينثيسيز": "litests.tts.google.GoogleSpeechSynthesizer.synthesize",
    "مكتبة_تس_سبيتش_جاتيوي_سبيتش_جاتيوي_سبيتش_سينثيسيزير": "litests.tts.speech_gateway.SpeechGatewaySpeechSynthesizer",
    "مكتبة_تس_سبيتش_جاتيوي_سبيتش_جاتيوي_سبيتش_سينثيسيزير_سينثيسيز": "litests.tts.speech_gateway.SpeechGatewaySpeechSynthesizer.synthesize",
    "مكتبة_تس_فويسيفوكس_فويسيفوكس_سبيتش_سينثيسيزير": "litests.tts.voicevox.VoicevoxSpeechSynthesizer",
    "مكتبة_تس_فويسيفوكس_فويسيفوكس_سبيتش_سينثيسيزير_جلب_اوديو_كويري": "litests.tts.voicevox.VoicevoxSpeechSynthesizer.get_audio_query",
    "مكتبة_تس_فويسيفوكس_فويسيفوكس_سبيتش_سينثيسيزير_سينثيسيز": "litests.tts.voicevox.VoicevoxSpeechSynthesizer.synthesize",
    "مكتبة_تس_وبيني_افتح_AI_سبيتش_سينثيسيزير": "litests.tts.openai.OpenAISpeechSynthesizer",
    "مكتبة_تس_وبيني_افتح_AI_سبيتش_سينثيسيزير_سينثيسيز": "litests.tts.openai.OpenAISpeechSynthesizer.synthesize",
    "مكتبة_ست_أساس_سبيتش_ريكوجنيزير": "litests.stt.base.SpeechRecognizer",
    "مكتبة_ست_أساس_سبيتش_ريكوجنيزير_أغلق": "litests.stt.base.SpeechRecognizer.close",
    "مكتبة_ست_أساس_سبيتش_ريكوجنيزير_ترانسكريب": "litests.stt.base.SpeechRecognizer.transcribe",
    "مكتبة_ست_أساس_سبيتش_ريكوجنيزير_دومي": "litests.stt.base.SpeechRecognizerDummy",
    "مكتبة_ست_أساس_سبيتش_ريكوجنيزير_دومي_ترانسكريب": "litests.stt.base.SpeechRecognizerDummy.transcribe",
    "مكتبة_ست_ازور_ازور_سبيتش_ريكوجنيزير": "litests.stt.azure.AzureSpeechRecognizer",
    "مكتبة_ست_ازور_ازور_سبيتش_ريكوجنيزير_إلى_واف_ملف": "litests.stt.azure.AzureSpeechRecognizer.to_wave_file",
    "مكتبة_ست_ازور_ازور_سبيتش_ريكوجنيزير_ترانسكريب": "litests.stt.azure.AzureSpeechRecognizer.transcribe",
    "مكتبة_ست_ازور_ازور_سبيتش_ريكوجنيزير_ترانسكريب_فاست": "litests.stt.azure.AzureSpeechRecognizer.transcribe_fast",
    "مكتبة_ست_ازور_ازور_سبيتش_ريكوجنيزير_ترانسكريب_كلاسيك": "litests.stt.azure.AzureSpeechRecognizer.transcribe_classic",
    "مكتبة_ست_جوجل_جوجل_سبيتش_ريكوجنيزير": "litests.stt.google.GoogleSpeechRecognizer",
    "مكتبة_ست_جوجل_جوجل_سبيتش_ريكوجنيزير_ترانسكريب": "litests.stt.google.GoogleSpeechRecognizer.transcribe",
    "مكتبة_ست_وبيني_افتح_AI_سبيتش_ريكوجنيزير": "litests.stt.openai.OpenAISpeechRecognizer",
    "مكتبة_ست_وبيني_افتح_AI_سبيتش_ريكوجنيزير_إلى_واف_ملف": "litests.stt.openai.OpenAISpeechRecognizer.to_wave_file",
    "مكتبة_ست_وبيني_افتح_AI_سبيتش_ريكوجنيزير_ترانسكريب": "litests.stt.openai.OpenAISpeechRecognizer.transcribe",
    "مكتبة_فاد_أساس_سبيتش_ديتيكتور": "litests.vad.base.SpeechDetector",
    "مكتبة_فاد_أساس_سبيتش_ديتيكتور_بروسيس_تدفق": "litests.vad.base.SpeechDetector.process_stream",
    "مكتبة_فاد_أساس_سبيتش_ديتيكتور_بروسيس_سامبليس": "litests.vad.base.SpeechDetector.process_samples",
    "مكتبة_فاد_أساس_سبيتش_ديتيكتور_دومي": "litests.vad.base.SpeechDetectorDummy",
    "مكتبة_فاد_أساس_سبيتش_ديتيكتور_دومي_بروسيس_تدفق": "litests.vad.base.SpeechDetectorDummy.process_stream",
    "مكتبة_فاد_أساس_سبيتش_ديتيكتور_دومي_بروسيس_سامبليس": "litests.vad.base.SpeechDetectorDummy.process_samples",
    "مكتبة_فاد_أساس_سبيتش_ديتيكتور_دومي_فيناليز_سيسيون": "litests.vad.base.SpeechDetectorDummy.finalize_session",
    "مكتبة_فاد_أساس_سبيتش_ديتيكتور_عند_سبيتش_ديتيكتيد": "litests.vad.base.SpeechDetector.on_speech_detected",
    "مكتبة_فاد_أساس_سبيتش_ديتيكتور_عند_سبيتش_ديتيكتيد_افتراضي": "litests.vad.base.SpeechDetector.on_speech_detected_default",
    "مكتبة_فاد_أساس_سبيتش_ديتيكتور_فيناليز_سيسيون": "litests.vad.base.SpeechDetector.finalize_session",
    "مكتبة_فاد_ستاندارد_ريكوردينج_سيسيون": "litests.vad.standard.RecordingSession",
    "مكتبة_فاد_ستاندارد_ريكوردينج_سيسيون_ريسيت": "litests.vad.standard.RecordingSession.reset",
    "مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور": "litests.vad.standard.StandardSpeechDetector",
    "مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_احذف_سيسيون": "litests.vad.standard.StandardSpeechDetector.delete_session",
    "مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_بروسيس_تدفق": "litests.vad.standard.StandardSpeechDetector.process_stream",
    "مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_بروسيس_سامبليس": "litests.vad.standard.StandardSpeechDetector.process_samples",
    "مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_جلب_سيسيون": "litests.vad.standard.StandardSpeechDetector.get_session",
    "مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_جلب_سيسيون_بيانات": "litests.vad.standard.StandardSpeechDetector.get_session_data",
    "مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_ريسيت_سيسيون": "litests.vad.standard.StandardSpeechDetector.reset_session",
    "مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_ضبط_سيسيون_بيانات": "litests.vad.standard.StandardSpeechDetector.set_session_data",
    "مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_ضبط_فولوم_دب_ثريشولد": "litests.vad.standard.StandardSpeechDetector.set_volume_db_threshold",
    "مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_فيناليز_سيسيون": "litests.vad.standard.StandardSpeechDetector.finalize_session",
    "مكتبة_فاد_ستاندارد_ستاندارد_سبيتش_ديتيكتور_يكسيكوت_عند_سبيتش_ديتيكتيد": "litests.vad.standard.StandardSpeechDetector.execute_on_speech_detected",
    "مكتبة_فويك_ريكوردير_أساس_ريسبونس_فويسيس": "litests.voice_recorder.base.ResponseVoices",
    "مكتبة_فويك_ريكوردير_أساس_ريكويست_فويك": "litests.voice_recorder.base.RequestVoice",
    "مكتبة_فويك_ريكوردير_أساس_فويك": "litests.voice_recorder.base.Voice",
    "مكتبة_فويك_ريكوردير_أساس_فويك_ريكوردير": "litests.voice_recorder.base.VoiceRecorder",
    "مكتبة_فويك_ريكوردير_أساس_فويك_ريكوردير_إلى_يكستينسيون": "litests.voice_recorder.base.VoiceRecorder.to_extension",
    "مكتبة_فويك_ريكوردير_أساس_فويك_ريكوردير_إنشاء_واف_هيدير": "litests.voice_recorder.base.VoiceRecorder.create_wav_header",
    "مكتبة_فويك_ريكوردير_أساس_فويك_ريكوردير_إيقاف": "litests.voice_recorder.base.VoiceRecorder.stop",
    "مكتبة_فويك_ريكوردير_أساس_فويك_ريكوردير_ريكورد": "litests.voice_recorder.base.VoiceRecorder.record",
    "مكتبة_فويك_ريكوردير_أساس_فويك_ريكوردير_ساف_فويك": "litests.voice_recorder.base.VoiceRecorder.save_voice",
    "مكتبة_فويك_ريكوردير_ازور_ستوراج_ازور_بلوب_فويك_ريكوردير": "litests.voice_recorder.azure_storage.AzureBlobVoiceRecorder",
    "مكتبة_فويك_ريكوردير_ازور_ستوراج_ازور_بلوب_فويك_ريكوردير_أغلق": "litests.voice_recorder.azure_storage.AzureBlobVoiceRecorder.close",
    "مكتبة_فويك_ريكوردير_ازور_ستوراج_ازور_بلوب_فويك_ريكوردير_ساف_فويك": "litests.voice_recorder.azure_storage.AzureBlobVoiceRecorder.save_voice",
    "مكتبة_فويك_ريكوردير_ملف_ملف_فويك_ريكوردير": "litests.voice_recorder.file.FileVoiceRecorder",
    "مكتبة_فويك_ريكوردير_ملف_ملف_فويك_ريكوردير_ساف_فويك": "litests.voice_recorder.file.FileVoiceRecorder.save_voice",
    "مكتبة_لم_أساس_LLM_ريسبونس": "litests.llm.base.LLMResponse",
    "مكتبة_لم_أساس_LLM_سيرفيك": "litests.llm.base.LLMService",
    "مكتبة_لم_أساس_LLM_سيرفيك_احذف_كونترول_تاجس": "litests.llm.base.LLMService.remove_control_tags",
    "مكتبة_لم_أساس_LLM_سيرفيك_تشات_تدفق": "litests.llm.base.LLMService.chat_stream",
    "مكتبة_لم_أساس_LLM_سيرفيك_تول": "litests.llm.base.LLMService.tool",
    "مكتبة_لم_أساس_LLM_سيرفيك_جلب_ديناميك_تولس": "litests.llm.base.LLMService.get_dynamic_tools",
    "مكتبة_لم_أساس_LLM_سيرفيك_جلب_ديناميك_تولس_افتراضي": "litests.llm.base.LLMService.get_dynamic_tools_default",
    "مكتبة_لم_أساس_LLM_سيرفيك_جلب_سيستيم_برومبت": "litests.llm.base.LLMService.get_system_prompt",
    "مكتبة_لم_أساس_LLM_سيرفيك_جلب_لم_تدفق_ريسبونس": "litests.llm.base.LLMService.get_llm_stream_response",
    "مكتبة_لم_أساس_LLM_سيرفيك_حدّث_كونتيكست": "litests.llm.base.LLMService.update_context",
    "مكتبة_لم_أساس_LLM_سيرفيك_ريبلاك_آخر_خيار_قسّم_حرف": "litests.llm.base.LLMService.replace_last_option_split_char",
    "مكتبة_لم_أساس_LLM_سيرفيك_ريكويست_صفّي": "litests.llm.base.LLMService.request_filter",
    "مكتبة_لم_أساس_LLM_سيرفيك_ريكويست_صفّي_افتراضي": "litests.llm.base.LLMService.request_filter_default",
    "مكتبة_لم_أساس_LLM_سيرفيك_عند_قبل_تول_كالس": "litests.llm.base.LLMService.on_before_tool_calls",
    "مكتبة_لم_أساس_LLM_سيرفيك_عند_قبل_تول_كالس_افتراضي": "litests.llm.base.LLMService.on_before_tool_calls_default",
    "مكتبة_لم_أساس_LLM_سيرفيك_كومبوس_ميساجيس": "litests.llm.base.LLMService.compose_messages",
    "مكتبة_لم_أساس_LLM_سيرفيك_يكسيكوت_تول": "litests.llm.base.LLMService.execute_tool",
    "مكتبة_لم_أساس_تول": "litests.llm.base.Tool",
    "مكتبة_لم_أساس_تول_استدعاء": "litests.llm.base.ToolCall",
    "مكتبة_لم_تشاتجبت_تشات_GPT_سيرفيك": "litests.llm.chatgpt.ChatGPTService",
    "مكتبة_لم_تشاتجبت_تشات_GPT_سيرفيك_تول": "litests.llm.chatgpt.ChatGPTService.tool",
    "مكتبة_لم_تشاتجبت_تشات_GPT_سيرفيك_جلب_ديناميك_تولس_افتراضي": "litests.llm.chatgpt.ChatGPTService.get_dynamic_tools_default",
    "مكتبة_لم_تشاتجبت_تشات_GPT_سيرفيك_جلب_لم_تدفق_ريسبونس": "litests.llm.chatgpt.ChatGPTService.get_llm_stream_response",
    "مكتبة_لم_تشاتجبت_تشات_GPT_سيرفيك_حدّث_كونتيكست": "litests.llm.chatgpt.ChatGPTService.update_context",
    "مكتبة_لم_تشاتجبت_تشات_GPT_سيرفيك_كومبوس_ميساجيس": "litests.llm.chatgpt.ChatGPTService.compose_messages",
    "مكتبة_لم_جيميني_جيميني_سيرفيك": "litests.llm.gemini.GeminiService",
    "مكتبة_لم_جيميني_جيميني_سيرفيك_بريفليغت": "litests.llm.gemini.GeminiService.preflight",
    "مكتبة_لم_جيميني_جيميني_سيرفيك_تول": "litests.llm.gemini.GeminiService.tool",
    "مكتبة_لم_جيميني_جيميني_سيرفيك_جلب_ديناميك_تولس_افتراضي": "litests.llm.gemini.GeminiService.get_dynamic_tools_default",
    "مكتبة_لم_جيميني_جيميني_سيرفيك_جلب_لم_تدفق_ريسبونس": "litests.llm.gemini.GeminiService.get_llm_stream_response",
    "مكتبة_لم_جيميني_جيميني_سيرفيك_حدّث_كونتيكست": "litests.llm.gemini.GeminiService.update_context",
    "مكتبة_لم_جيميني_جيميني_سيرفيك_دونلود_يماج": "litests.llm.gemini.GeminiService.download_image",
    "مكتبة_لم_جيميني_جيميني_سيرفيك_كومبوس_ميساجيس": "litests.llm.gemini.GeminiService.compose_messages",
    "مكتبة_لم_ديفي_ديفي_سيرفيك": "litests.llm.dify.DifyService",
    "مكتبة_لم_ديفي_ديفي_سيرفيك_جلب_لم_تدفق_ريسبونس": "litests.llm.dify.DifyService.get_llm_stream_response",
    "مكتبة_لم_ديفي_ديفي_سيرفيك_حدّث_كونتيكست": "litests.llm.dify.DifyService.update_context",
    "مكتبة_لم_ديفي_ديفي_سيرفيك_كومبوس_ميساجيس": "litests.llm.dify.DifyService.compose_messages",
    "مكتبة_لم_كونتيكست_ماناجير_أساس_SQ_ليت_كونتيكست_ماناجير": "litests.llm.context_manager.base.SQLiteContextManager",
    "مكتبة_لم_كونتيكست_ماناجير_أساس_SQ_ليت_كونتيكست_ماناجير_أضف_هيستوريس": "litests.llm.context_manager.base.SQLiteContextManager.add_histories",
    "مكتبة_لم_كونتيكست_ماناجير_أساس_SQ_ليت_كونتيكست_ماناجير_جلب_آخر_كريتيد_عند": "litests.llm.context_manager.base.SQLiteContextManager.get_last_created_at",
    "مكتبة_لم_كونتيكست_ماناجير_أساس_SQ_ليت_كونتيكست_ماناجير_جلب_هيستوريس": "litests.llm.context_manager.base.SQLiteContextManager.get_histories",
    "مكتبة_لم_كونتيكست_ماناجير_أساس_SQ_ليت_كونتيكست_ماناجير_ينيت_دب": "litests.llm.context_manager.base.SQLiteContextManager.init_db",
    "مكتبة_لم_كونتيكست_ماناجير_أساس_كونتيكست_ماناجير": "litests.llm.context_manager.base.ContextManager",
    "مكتبة_لم_كونتيكست_ماناجير_أساس_كونتيكست_ماناجير_أضف_هيستوريس": "litests.llm.context_manager.base.ContextManager.add_histories",
    "مكتبة_لم_كونتيكست_ماناجير_أساس_كونتيكست_ماناجير_جلب_آخر_كريتيد_عند": "litests.llm.context_manager.base.ContextManager.get_last_created_at",
    "مكتبة_لم_كونتيكست_ماناجير_أساس_كونتيكست_ماناجير_جلب_هيستوريس": "litests.llm.context_manager.base.ContextManager.get_histories",
    "مكتبة_لم_ليتيلم_ليت_LLM_سيرفيك": "litests.llm.litellm.LiteLLMService",
    "مكتبة_لم_ليتيلم_ليت_LLM_سيرفيك_تول": "litests.llm.litellm.LiteLLMService.tool",
    "مكتبة_لم_ليتيلم_ليت_LLM_سيرفيك_جلب_ديناميك_تولس_افتراضي": "litests.llm.litellm.LiteLLMService.get_dynamic_tools_default",
    "مكتبة_لم_ليتيلم_ليت_LLM_سيرفيك_جلب_لم_تدفق_ريسبونس": "litests.llm.litellm.LiteLLMService.get_llm_stream_response",
    "مكتبة_لم_ليتيلم_ليت_LLM_سيرفيك_حدّث_كونتيكست": "litests.llm.litellm.LiteLLMService.update_context",
    "مكتبة_لم_ليتيلم_ليت_LLM_سيرفيك_كومبوس_ميساجيس": "litests.llm.litellm.LiteLLMService.compose_messages",
    "مكتبة_موديلس_STS_ريسبونس": "litests.models.STSResponse",
    "مكتبة_موديلس_STS_ريكويست": "litests.models.STSRequest",
}

LITESTS_CONSTS = {
}

IMPORT_MODULES = ['litests', 'litests.adapter.base', 'litests.adapter.http', 'litests.adapter.websocket', 'litests.llm.base', 'litests.llm.chatgpt', 'litests.llm.context_manager.base', 'litests.llm.dify', 'litests.llm.gemini', 'litests.llm.litellm', 'litests.models', 'litests.performance_recorder.base', 'litests.performance_recorder.sqlite', 'litests.pipeline', 'litests.stt.azure', 'litests.stt.base', 'litests.stt.google', 'litests.stt.openai', 'litests.tts.azure', 'litests.tts.base', 'litests.tts.google', 'litests.tts.openai', 'litests.tts.speech_gateway', 'litests.tts.voicevox', 'litests.vad.base', 'litests.vad.standard', 'litests.voice_recorder.azure_storage', 'litests.voice_recorder.base', 'litests.voice_recorder.file']
IMPORT_CHECK = r"(?<![\w.])(?:litests)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LITESTS_HELP = [
    "# litests - مكتبة litests للغة APL",
]

_LITESTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _litests_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LITESTS_CONSTS:
        return LITESTS_CONSTS[word]
    if word in LITESTS_FUNCS:
        return LITESTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LITESTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LITESTS_TOKEN.sub(_litests_replace, text)
