# Half-Life — общий уровень-прототип и повествование, встроенное в архитектуру

**Версия описания:** UWI v1.26

**Предмет:** переход от несвязной амбициозной игры к единому дизайну через один тщательно переработанный уровень, совместную cabal, непрерывное первое лицо и повествование в коридорах Блэк Меса.

**Тип создания:** совместная разработка с центральной итерацией и распределённой сценарной работой.

**Связанное описание мира:** [Half-Life](../../worlds/half-life/README.md) — анализ событий серии; здесь исследуется создание первой игры.

## Создатели и роли

| Участник | Документированная роль | Источник | Статус сведений |
|----------|------------------------|----------|-----------------|
| Гейб Ньюэлл и Майк Харрингтон | Основали Valve и сформулировали цель мира вместо стрелковой галереи | [GameSpot](http://uk.gamespot.com/features/halflife_final/part2.html) | Интервью и история студии |
| Кен Бёрдвелл и небольшая команда прототипа | Создали уровень со всеми игровыми элементами и месяц его итерировали | [GameSpot](http://uk.gamespot.com/features/halflife_final/part22.html) | Производственное свидетельство |
| Cabal из шести представителей разных отделов | Общий дизайн, 200-страничный документ, 30-страничная нарративная схема | [Gamasutra](https://www.gamedeveloper.com/design/the-cabal-valve-s-design-process-for-creating-i-half-life-i-) | История метода |
| Марк Лэйдлоу | Управлял сценарием, связывал архитектуру с повествованием, предложил вводную поездку | [Rock Paper Shotgun](https://www.rockpapershotgun.com/the-narrative-had-to-be-baked-into-the-corridors-marc-laidlaw-on-writing-half-life) | Авторское интервью |
| Бретт Джонсон и команда уровней | Проектировал лабораторию до катастрофы и визуальную грамматику | [Rock Paper Shotgun](https://www.rockpapershotgun.com/the-narrative-had-to-be-baked-into-the-corridors-marc-laidlaw-on-writing-half-life) | Производственная роль |
| Моника Харрингтон и Sierra | Маркетинг и выпуск, включая Game of the Year edition | [PC Gamer](https://www.pcgamer.com/games/fps/theres-an-alternate-universe-where-half-life-disappeared-after-release-valves-first-marketing-strategist-monica-harrington-says-she-helped-navigate-its-way-out-of-early-disaster/) | История выпуска |

## Предшествующие следы и условия

Valve основана в 1996 году бывшими сотрудниками Microsoft. Для первого продукта выбрали horror FPS и лицензировали Quake и Quake II, добавив собственный код; Ньюэлл оценивал долю Valve примерно в 75% итогового движка. Команда Prospero перешла в проект после отмены фэнтезийной RPG.

Источники включали Doom и Quake, «The Mist» Стивена Кинга, эпизод The Outer Limits «The Borderland», Ultima Underworld, Resident Evil 2, Super Mario 64 и визуальную среду Akira. Рабочее название Quiver связано с базой Arrowhead из «The Mist», а Half-Life и λ выбраны за соответствие теме распада.

Ранняя демонстрация 1997 года была успешной по анимации и ИИ, но игра в целом не была весёлой: оружие, противники и уровни не образовывали единства. Дополнительных средств Sierra не дала, и Ньюэлл взял кредит на переработку.

## Хронология создания

| Дата или период | Событие | След | Источник и статус |
|-----------------|---------|------|-------------------|
| 1996 | Основание Valve и выбор лицензированного движка | Техническая основа | [GameSpot](http://uk.gamespot.com/features/halflife_final/part2.html) |
| Начало 1997 | Демонстрация анимации, страха и группового поведения ИИ | Ранний технический прототип | [GameSpot](http://uk.gamespot.com/features/halflife_final/part22.html) |
| Сентябрь 1997 | Признание несвязности и слабых отзывов тестирования | Неудовлетворительная версия | [GameSpot](http://uk.gamespot.com/features/halflife_final/part22.html) |
| Следующий этап | Небольшая команда месяц перерабатывала один уровень со всеми элементами | `D/O[prototype_level]` | [GameSpot](http://uk.gamespot.com/features/halflife_final/part22.html) |
| Следующие шесть месяцев | Cabal: длительные встречи четыре дня в неделю, 200 страниц дизайна и 30 страниц нарратива | Общие документы | [Gamasutra](https://www.gamedeveloper.com/design/the-cabal-valve-s-design-process-for-creating-i-half-life-i-) |
| Период сценария | Лэйдлоу создал вводную поездку после реализации кода поезда другим проектом | Вводная сцена | [Rock Paper Shotgun](https://www.rockpapershotgun.com/the-narrative-had-to-be-baked-into-the-corridors-marc-laidlaw-on-writing-half-life) |
| Период сценария | Отказ от традиционных вставок ради непрерывного первого лица; лаборатория до катастрофы | Непрерывная форма | [Rock Paper Shotgun](https://www.rockpapershotgun.com/the-narrative-had-to-be-baked-into-the-corridors-marc-laidlaw-on-writing-half-life) |
| E3 1998 | Переработанная игра получила Best PC Game и Best Action Game | Публичная версия | Производственная история |
| 19 ноября 1998 | Выпуск игры | `D/O[half_life]` | Дата релиза |
| 1998–2001 | Права на интеллектуальную собственность и онлайн-дистрибуцию возвращены Valve | Правовой контур | [PC Gamer](https://www.pcgamer.com/games/fps/theres-an-alternate-universe-where-half-life-disappeared-after-release-valves-first-marketing-strategist-monica-harrington-says-she-helped-navigate-its-way-out-of-early-disaster/) |
| 1999–2020 | Моды, дополнения, продолжения и Black Mesa | Новые игровые следы | Библиография |
| 2023 | Юбилейное обновление и документальный фильм | Изменённый Steam-релиз и история разработчиков | Производственная библиография |

## Экстернализация мира

Прототипный уровень содержал всё, что должно было быть в игре. Три правила сделали его основой: события вызываются игроком, мир реагирует на действие даже декалью пули, опасность предупреждается заранее. Игрок задаёт темп и получает возможность избежать смерти вместо произвольного наказания.

Cabal собирался по шесть часов четыре дня в неделю. После выбора элементов формировались маленькие cabals для реализации, а состав основного менялся из-за перегрузки. Это была не единая авторская иерархия, а повторяемая совместная проверка дизайна.

Лэйдлоу не диктовал сюжет извне: код поезда другого проекта стал вводной поездкой, а архитектура несла повествование. Непрерывное первое лицо выбрано из-за сроков, но дало одиночество и погружение. Персонажи перестали быть указателями, если уровень сам объяснял направление через визуальную грамматику.

Ранняя версия начиналась уже после катастрофы. Лэйдлоу и Джонсон добавили лабораторию до неё, чтобы события имели основание и контраст. Потеря Visual SourceSafe за несколько месяцев до выпуска уничтожила большую часть технической истории, которую пришлось восстанавливать по компьютерам участников.

## Восприятие и производные произведения

Игрок управляет почти непрерывно и узнаёт историю через место и действие, а не через внешнего рассказчика. Это создаёт локальную модель Блэк Меса через исследование коридоров, а не передаёт готовое понимание Лэйдлоу или cabal.

Моды вроде Counter-Strike, Day of Defeat и Sven Co-op превратили отдельные механизмы в новые игры. Black Mesa пересобрал исходный мир на Source и показал, что он не тождествен одной технической форме.

## Контур UWI

```text
(H[prototype_team] <> D/O[early_game]) -> +D/O[prototype_level]
(H[cabal] <> D/O[prototype_level]) -> +W/O[design_200,narrative_30]
(H[laidlaw,johnson] <> D/O[train_code]) -> +W/O[opening_train]
(H[1..n] <> W/O[design_200,narrative_30]) -> +D/O[half_life]
(H[player] <> D/O[half_life]) => MAY?(+H[player].U/M[black_mesa_local])
(H[modder] <> D/O[half_life]) -> +D/O[counter_strike,day_of_defeat,sven_coop]
(M[black_mesa_local] = M[design_200]) = UNKNOWN
ACCESS?(H[player],H[laidlaw].U) = FALSE
TRANSMIT?(H[laidlaw].U,H[player].U) = FALSE
```

Прототипный уровень не совпадает с игрой целиком, но служит её формообразующим следом. Код поезда, архитектура и моды — новые объекты, а не перенос `U` или неизменного мира.

## Ограничения и открытые вопросы

- Большая часть технической истории потеряна при сбое Visual SourceSafe, поэтому исследование опирается на воспоминания и поздние документы.
- Непрерывное первое лицо выбрано из-за ограничений, а не только как исходный художественный принцип.
- Оценка Лэйдлоу собственной роли скромна и не уменьшает вклад остальных участников.
- Моды и продолжения имеют самостоятельные миры и не подтверждают единый план всей серии.

## Источники

- [GameSpot, история Half-Life](http://uk.gamespot.com/features/halflife_final/part2.html) — ранняя версия и прототип уровня.
- [Gamasutra, The Cabal](https://www.gamedeveloper.com/design/the-cabal-valve-s-design-process-for-creating-i-half-life-i-) — совместный дизайн.
- [Rock Paper Shotgun, интервью Лэйдлоу](https://www.rockpapershotgun.com/the-narrative-had-to-be-baked-into-the-corridors-marc-laidlaw-on-writing-half-life) — архитектура и сценарий.
- [PC Gamer о выпуске](https://www.pcgamer.com/games/fps/theres-an-alternate-universe-where-half-life-disappeared-after-release-valves-first-marketing-strategist-monica-harrington-says-she-helped-navigate-its-way-out-of-early-disaster/) — маркетинг и Game of the Year.
- [Энциклопедическая статья об игре](https://en.wikipedia.org/wiki/Half-Life_(video_game)) — титры и версии.
- [Half-Life в каталоге миров](../../worlds/half-life/README.md) — анализ событий, а не источник истории разработки.
