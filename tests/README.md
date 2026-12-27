# Проверка сборки · Reproducing the checks

Python 3.10+ · запуск из корня репозитория / run from the repository root.

| Команда / Command | Что проверяет / Scope | Зависимости / Dependencies |
|---|---|---|
| `python3 tests/check.py` | Счётчики, карточки, коды, галереи, архив и ссылки / counts, mappings, galleries, archive and local links | Standard library |
| `python3 tests/pilot.py` | 96 синтетических случаев / 96 generated browser cases | Playwright, Chromium |
| `python3 tests/gallery.py` | Обе галереи, изображения и фильтры / both galleries, images and filters | Playwright, Chromium |
| `python3 tests/files_test.py` | Две версии SVG, PPTX и PDF / file comparison fixtures | LibreOffice CLI, PyMuPDF |
| `python3 tools/package.py` | Пересборка ZIP / rebuild the bilingual ZIP | Standard library |
| `python3 tools/english.py` | Английская галерея из русской разметки и 50 подписей / rebuild English gallery | Beautiful Soup |
| `python3 tools/brand.py` | Исходники обложек / render cover assets | Onest Regular + Bold, fontconfig, FontTools, CairoSVG |

Для браузерного теста можно передать путь к Chromium через переменную окружения `CHROME`. Результаты пишутся в `tests/pilot` и `tests/file-cases`. Повторный запуск обновит тестовые файлы. Сценарии вызывают только подготовленные локальные страницы. Обращения к ИИ не нужны.

The browser test uses Playwright’s Chromium by default. Set `CHROME` to an installed Chromium executable if needed. The tests write generated cases under `tests/pilot` and `tests/file-cases`. Reruns replace these fixtures. No AI service is needed. The expected failures and repairs are scripted, so passing these tests cannot establish the quality of autonomous design review.
