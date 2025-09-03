from googletrans import Translator as GoogleTranslator
from config import SUPPORTED_LANGUAGES

class Translator:
    def __init__(self):
        self.translator = GoogleTranslator()

    def translate(self, text, target_language):
        if target_language not in SUPPORTED_LANGUAGES:
            raise ValueError(f"Unsupported language: {target_language}")

        if target_language == 'en':
            return text

        translated = self.translator.translate(text, dest=target_language)
        return translated.text

    def get_available_languages(self):
        # Return the supported languages with their display names
        language_names = {
            'en': 'English',
            'hi': 'Hindi',
            'bn': 'Bengali',
            'ta': 'Tamil',
            'te': 'Telugu'
        }
        return [{'code': lang, 'name': language_names[lang]} for lang in SUPPORTED_LANGUAGES]