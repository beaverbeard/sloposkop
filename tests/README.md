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

## Локальная проверка без изменения сайта

```sh
out=$(mktemp -d)
python3 tools/package.py --out "$out/sloposkop.zip"
python3 tests/check.py --archive "$out/sloposkop.zip"
```

По умолчанию сборщик и проверка используют архив из `docs/downloads`. На этапе подготовки версии он может отличаться от рабочих файлов.

## Перед каждым выпуском

1. Выполните `python3 tools/corpus.py --counts`. Сверьте номер версии из SKILL.md, реестр первого обзора, уникальные ID источников второго, карточки, наблюдения, механизмы, правила и обе серии примеров.
2. При изменении состава работ заново проверьте пересечения между обзорами и убедитесь, что одну работу не приняли дважды под разными адресами. Сверьте отсеянных кандидатов и повторные чтения с отчётом по отбору. Эти показатели в поле `audit` проверяются вручную. Публичный индекс содержит только принятые материалы.
3. Обновите русское и английское описания и методику. Для полос с цифрами используйте `python3 tools/brand.py`. Проверьте числа, подписи и обе темы. Убедитесь, что сравнивались именно те версии, о которых говорится в описании.
4. Сравните вывод `python3 tools/corpus.py --snapshot` с [подтверждёнными цифрами](../research/review.json). После проверки перенесите в него поля `counts`, `sha256` и `numbers`. Обновите `audit` по отчёту. Смена номера версии требует повторного подтверждения, даже когда цифры прежние.
5. Запустите `python3 tools/corpus.py`. Проверка встроена в сборку перед записью ZIP и в `tests/check.py`. Она выявляет расхождения с принятой редакцией. Смысл формулировок и качество исследований проверяет редактор.

## Примеры 51–60

`python3 tools/examples/render.py` отрисовывает учебные макеты в Chromium и вызывает встроенный `mark.py` для PNG и HTML. Передайте отдельные номера через пробел для выборочной перерисовки. Нужны Playwright, Chromium и шрифты Onest и Liberation. Для проверки меток запустите `python3 tests/examples.py`. Отдельный выпуск скилла не требует включать галерею в ZIP.

## Release check

Run `python3 tools/corpus.py --counts` for current totals. Before every version, check the two source lists for overlapping works, verify the screening and rereading figures against the audit, and review both READMEs and the figures in both themes. Compare `python3 tools/corpus.py --snapshot` with `research/review.json` and update the reviewed fields only after verification. Packaging checks the version, evidence, numbers and artwork before writing the ZIP. Run `python3 tests/examples.py` to check the annotated examples.
