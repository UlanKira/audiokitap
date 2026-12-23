# Аудиокітап

Одностраничный сайт: читает казахский текст с фото (кириллица и төте жазу) и озвучивает его через Gemini.
Ключ вводится на странице и хранится только в браузере, как и вся история.

Исходник: `src/src.html`, сборка: `src/build.py`.

Внутри: tesseract.js и tesseract.js-core 7.0.0, модели `uig` и `kaz` из tessdata_fast (Apache-2.0); @breezystack/lamejs 1.2.7 (LGPL-3.0); основы слов из hunspell-kk 1.1 (MPL-1.1/LGPL-2.1/GPL-2).
