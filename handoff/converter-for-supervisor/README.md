# Конвертер библиотек KiCad → FreePCB2 / Схематор

Этот комплект содержит исходный код конвертера на Python 3.10+, без сторонних
Python-пакетов. Для пробного запуска нужна папка библиотек KiCad с файлами
`.kicad_sym` (УГО) или `.kicad_mod` (посадочные места). Установленный KiCad 10 может быть источником этих файлов; этот
выпуск ещё не проверялся на его библиотеках. Целевые форматы: `.fpl` для
FreePCB2 2.428 и `.cds` для Схематора 1.429. Для проверки результата в этих
программах нужны сами FreePCB2 и Схематор.

## Проба на Windows

1. Распакуйте архив целиком в папку с коротким латинским путём, например
   `C:\kicad-converter`. Установите Python 3.10 или новее и откройте PowerShell
   в корне распакованной папки.
2. Проверьте запуск на вложенных образцах:

   ```powershell
   py -3 -B -m src.footprint_converter.batch .\sample-footprints .\results\sample
   py -3 -B -m src.symbol_converter.batch .\sample-symbols .\results\sample-symbols --limit 5 --no-connect-policy connectable-with-loss --hidden-pin-policy reveal-with-loss --common-pin-policy common-view-with-loss --pin-name-policy plain-overbar-with-loss --alternate-pin-policy primary-with-loss
   ```

   Во втором образце некоторые УГО могут получить явный отказ: это не ошибка
   запуска и отражается в `manifest.json`.

3. Если под «10 тысяч элементов» имеются в виду **УГО**, найдите каталог
   KiCad с `.kicad_sym` и запустите первые 10 000 символов:

   ```powershell
   py -3 -B -m src.symbol_converter.batch "C:\ПУТЬ\К\symbols" .\results\symbols-10000 --limit 10000 --no-connect-policy connectable-with-loss --hidden-pin-policy reveal-with-loss --common-pin-policy common-view-with-loss --pin-name-policy plain-overbar-with-loss --alternate-pin-policy primary-with-loss
   ```

   Если нужны **посадочные места**, найдите каталог, внутри которого лежат
   папки `*.pretty` с файлами `.kicad_mod`, и запустите первые 10 000 файлов:

   ```powershell
   py -3 -B -m src.footprint_converter.batch "C:\ПУТЬ\К\footprints" .\results\footprints-10000 --limit 10000 --default-mask-margin 0.05 --default-paste-margin 0 --default-paste-ratio 0 --description-policy ascii-escape-with-loss
   ```

   Замените `C:\ПУТЬ\К\footprints` на фактический каталог. Выходную папку
   укажите **вне** каталога исходных библиотек. Если проба прервалась, повторите
   ту же команду с `--resume` в конце. Исходные файлы не изменяются.

4. Пришлите папку `results\symbols-10000` или `results\footprints-10000`
   целиком, либо хотя бы `manifest.json`, папку `reports` и несколько
   полученных `.cds` или `.fpl`. В
   `manifest.json` указаны число обнаруженных, выбранных, созданных и
   отклонённых файлов; каждый отказ содержит конкретную причину.

Код выхода **2** означает завершённую партию с отдельными отказами, а не
остановку всего прогона. Код **1** означает ошибку запуска. Полученные `.fpl`
ещё нужно открыть и сохранить в FreePCB2; автоматический структурный аудит не
подтверждает работу интерфейса, netlist, Gerber и размещение 3D-модели.

## Что уже проверено

На закреплённом корпусе KiCad из 15 464 footprints получены 14 109 `.fpl`, а
для 1 355 сохранены явные причины отказа. Отдельно получены 12 186 `.cds` из
21 806 символов и 8 210 связанных пар `.cds`/`.fpl`. Это результаты
автоматических проверок библиотек KiCad 9, а не гарантия тех же цифр для KiCad
10 и не завершённая проверка в целевых Windows-программах.

Для короткой проверки в целевых программах в комплекте есть
`native-validation-kit.zip` и `linked-smoke.zip`. Порядок работы с ними — в
`WINDOWS_HANDOFF.md`. Эти архивы содержат готовые файлы и протокол, а не
заменяют запуск конвертера на большой партии.
