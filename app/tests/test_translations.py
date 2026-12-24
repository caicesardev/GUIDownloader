import re
import unittest
import xml.etree.ElementTree as ElementTree
from pathlib import Path

from src.models.language import Language

TRANSLATIONS_DIRECTORY = Path(__file__).parent.parent / "translations"
PLACEHOLDER_PATTERN = re.compile(r"\{\w+\}")
TRANSLATED_LANGUAGES = [language for language in Language if language not in (Language.SYSTEM, Language.ENGLISH)]


class LanguageMatchTest(unittest.TestCase):
    def test_uses_the_first_supported_system_language(self) -> None:
        self.assertIs(Language.best_match(["es-MX", "en-US"]), Language.SPANISH)
        self.assertIs(Language.best_match(["ca-ES", "fr"]), Language.FRENCH)
        self.assertIs(Language.best_match(["en-GB", "es-ES"]), Language.ENGLISH)

    def test_shares_portuguese_between_regions(self) -> None:
        self.assertIs(Language.best_match(["pt-PT"]), Language.PORTUGUESE)

    def test_falls_back_to_english(self) -> None:
        self.assertIs(Language.best_match(["ja-JP"]), Language.ENGLISH)


class TranslationFilesTest(unittest.TestCase):
    def test_every_language_is_complete_and_keeps_placeholders(self) -> None:
        for language in TRANSLATED_LANGUAGES:
            document = ElementTree.parse(TRANSLATIONS_DIRECTORY / f"app_{language.code}.ts")
            for message in document.iter("message"):
                source = message.findtext("source") or ""
                translation = message.find("translation")
                with self.subTest(language=language.code, source=source):
                    self.assertIsNone(translation.get("type"))
                    self.assertTrue(translation.text)
                    self.assertEqual(
                        PLACEHOLDER_PATTERN.findall(source), PLACEHOLDER_PATTERN.findall(translation.text)
                    )


if __name__ == "__main__":
    unittest.main()
