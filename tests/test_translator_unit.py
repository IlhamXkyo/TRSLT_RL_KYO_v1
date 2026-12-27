import sys
import types
import unittest

# Stub optional external deps so pure helper logic runs without audio hardware
if "speech_recognition" not in sys.modules:
    sr_stub = types.ModuleType("speech_recognition")
    sr_stub.Recognizer = lambda: types.SimpleNamespace(energy_threshold=0, dynamic_energy_threshold=True)
    sys.modules["speech_recognition"] = sr_stub
if "deep_translator" not in sys.modules:
    dt_stub = types.ModuleType("deep_translator")
    dt_stub.GoogleTranslator = object
    dt_stub.MyMemoryTranslator = object
    sys.modules["deep_translator"] = dt_stub

from speech_translator import SpeechTranslator, STT_LANG_MAP


class TestTranslatorUnit(unittest.TestCase):
    def setUp(self):
        self.translator = SpeechTranslator()

    def test_lang_map_includes_asia_codes(self):
        self.assertEqual(STT_LANG_MAP["ja"], "ja-JP")
        self.assertEqual(STT_LANG_MAP["ko"], "ko-KR")
        self.assertEqual(STT_LANG_MAP["ru"], "ru-RU")
        self.assertEqual(STT_LANG_MAP["zh"], "zh-CN")

    def test_is_error_response(self):
        self.assertTrue(self.translator.is_error_response(""))
        self.assertTrue(self.translator.is_error_response("Error 500 server error"))
        self.assertTrue(self.translator.is_error_response("<!DOCTYPE html><html>"))
        self.assertFalse(self.translator.is_error_response("Halo dunia"))


if __name__ == "__main__":
    unittest.main()
