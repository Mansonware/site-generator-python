"""Testes básicos do gerador, sem dependências externas."""
import os
import tempfile
import unittest
from pathlib import Path

import criar_site


class SiteGeneratorTests(unittest.TestCase):
    def setUp(self):
        self.config = {
            "nome": "site-teste",
            "titulo": "Meu Site",
            "subtitulo": "Exemplo",
            "tema": "dark",
            "secoes": ["1", "2", "3"],
            "ano": 2026,
        }

    def test_html_contains_title_and_selected_sections(self):
        html = criar_site.gerar_html(self.config)
        self.assertIn("<title>Meu Site</title>", html)
        self.assertIn('id="sobre"', html)
        self.assertIn('id="servicos"', html)
        self.assertIn('id="contato"', html)
        self.assertNotIn('id="newsletterForm"', html)

    def test_all_themes_generate_html(self):
        for theme in ("dark", "light", "purple", "green"):
            with self.subTest(theme=theme):
                config = dict(self.config, tema=theme)
                self.assertIn("<!DOCTYPE html>", criar_site.gerar_html(config))

    def test_creates_files_and_does_not_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            previous = os.getcwd()
            try:
                os.chdir(directory)
                path = criar_site.criar_site(self.config)
                self.assertTrue(Path(path).is_file())
                self.assertTrue(Path("site-teste/README.md").is_file())
                self.assertFalse(criar_site.criar_site(self.config))
            finally:
                os.chdir(previous)


if __name__ == "__main__":
    unittest.main()
