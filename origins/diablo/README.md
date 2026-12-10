# Diablo — от пошагового roguelike к боевой системе реального времени и Battle.net

**Версия описания:** UWI v1.26

**Предмет:** создание Diablo из идей Дэвида Бревика, изменение игры по требованию Blizzard, быстрый переход в реальное время и позднее добавление сетевой инфраструктуры.

**Тип создания:** совместная разработка Condor/Blizzard North и Blizzard с изменением исходной концепции.

**Связанное описание мира:** [Diablo](../../worlds/diablo/README.md) — анализ событий серии; здесь исследуется создание первой игры.

## Создатели и роли

| Участник | Документированная роль | Источник | Статус сведений |
|----------|------------------------|----------|-----------------|
| Дэвид Бревик | Сформулировал игру из D&D и roguelike, руководил программной реализацией, быстро собрал прототип реального времени | [Ars Technica](https://arstechnica.com/gaming/2020/08/war-stories-how-diablo-was-almost-a-turn-based-strategy-game/) | Авторские воспоминания |
| Эрих и Макс Шефер | Сооснователи Condor Games вместе с Бревиком; участвовали в дизайне и визуальной работе | [GameSpot](http://gamespot.com/gamespot/features/pc/blizzard/p2_06.html) | История студии и титры |
| Аллен Адхам и Пат Уайатт | Оценили предложение Condor и предложили сотрудничество после Warcraft | [Ars Technica](https://arstechnica.com/gaming/2020/08/war-stories-how-diablo-was-almost-a-turn-based-strategy-game/) | История переговоров |
| Blizzard | Потребовала реальное время и мультиплеер, издала игру, разрабатывала Battle.net | [Ars Technica](https://arstechnica.com/gaming/2020/08/war-stories-how-diablo-was-almost-a-turn-based-strategy-game/) | Производственная история |
| Майк О’Брайен и сотрудники Irvine | Создали сетевой код и связь с Battle.net в последние месяцы | [Ars Technica](https://arstechnica.com/gaming/2020/08/war-stories-how-diablo-was-almost-a-turn-based-strategy-game/) | Участие в позднем производственном этапе |
| Мэтт Уэлмен, Крис Метцен и другие авторы | Создали музыку, сценарные и визуальные материалы | Титры игры | Опубликованные роли |
| Кинематографическая команда | Предложила финал, отличный от исходного плана Бревика | [Ars Technica](https://arstechnica.com/gaming/2020/08/war-stories-how-diablo-was-almost-a-turn-based-strategy-game/) | Авторское воспоминание о разногласии |

## Предшествующие следы и условия

Бревик познакомился с братьями Шефер в FM Waves, и в 1993 году они основали Condor Games. Замысел Diablo соединял Dungeons & Dragons и roguelike, особенно Angband; название было связано с домом семьи Бревика рядом с Mount Diablo.

Главным требованием была скорость входа. Спортивные игры вроде NHL '94 позволяли начать сразу, тогда как компьютерные RPG требовали десятков ответов и письменной биографии персонажа. Бревик хотел сохранить случайность Moria, Nethack и Rogue, но добавить быстрый консольный интерфейс, расширенную добычу и меньше ограничений снаряжения.

На CES 1994 большинство издателей отвечало, что RPG умерли. Адхам попросил подождать до выхода Warcraft, после чего Blizzard предложила контракт при двух существенных изменениях: реальное время и мультиплеер.

## Хронология создания

| Дата или период | Событие | След | Источник и статус |
|-----------------|---------|------|-------------------|
| 1993 | Основание Condor Games Бревиком и Шеферами | Организация команды | [GameSpot](http://gamespot.com/gamespot/features/pc/blizzard/p2_06.html) |
| 1994 | Предложения издателям на CES и отказы | Питч roguelike с современной графикой и звуком | [Ars Technica](https://arstechnica.com/gaming/2020/08/war-stories-how-diablo-was-almost-a-turn-based-strategy-game/) |
| Январь 1995 | Blizzard предложила сотрудничество при переходе к реальному времени и мультиплееру | Изменённые условия и контракт | [Ars Technica](https://arstechnica.com/gaming/2020/08/war-stories-how-diablo-was-almost-a-turn-based-strategy-game/) |
| Один уикенд 1995 года | Бревик собрал основу реального времени после голосования команды | Новый технический прототип | [Ars Technica](https://arstechnica.com/gaming/2020/08/war-stories-how-diablo-was-almost-a-turn-based-strategy-game/) |
| 1995–1996 | Работа с долгами, переход Condor в Blizzard и переименование в Blizzard North | Организационные изменения | [Ars Technica](https://arstechnica.com/gaming/2020/08/war-stories-how-diablo-was-almost-a-turn-based-strategy-game/) |
| Последние шесть месяцев | Сотрудники Irvine создали сетевой код и интеграцию Battle.net | `D/O[multiplayer,battlenet]` | [Ars Technica](https://arstechnica.com/gaming/2020/08/war-stories-how-diablo-was-almost-a-turn-based-strategy-game/) |
| Декабрь 1996 — январь 1997 | Поставки магазинам и широкая доступность | `D/O[diablo]` | История выпуска: даты различаются |
| 1997 | Hellfire от Synergistic Software | Отдельное дополнение | Библиография |
| 1998 | PlayStation-версия с прямым управлением и локальной кооперацией | Платформенная адаптация | Библиография |
| 2019 | Цифровой выпуск GOG с небольшими улучшениями | Новая форма распространения | [Blizzard](https://news.blizzard.com/en-us/diablo3/22887361/diablo-now-available-on-gog-com) |

## Экстернализация мира

Переход к реальному времени не занял ожидаемого длительного срока: Бревик начал эксперимент в пятницу и показал основу системы в понедельник. Команда некоторое время скрывала скорость изменения от Blizzard, затем приняла её как новое техническое состояние игры.

Сетевая часть не была готова изначально. Когда сотрудники Irvine приехали для интеграции Battle.net, они обнаружили отсутствие самого мультиплеерного кода. Майк О’Брайен и другие участники создали его за последние месяцы. Поэтому игра и сетевая инфраструктура имеют разные производственные линии, хотя публично воспринимаются вместе.

Финал был предложен кинематографической командой и отклонялся от плана Бревика. Он сначала не принимал его, но через несколько дней изменил оценку. Это подтверждает независимость художественных решений от исходного сценарного контура.

Shareware Diablo Spawn открывал только часть подземелья и ограничивал классы и персонажей. PlayStation-версия изменила управление и добавила локальную кооперацию, поэтому платформенные следы не тождественны.

## Восприятие и производные произведения

Игрок shareware получал урезанную версию мира, а сетевой игрок — дополнительный контур взаимодействия через Battle.net. Поздние продолжения пересматривают судьбы героев первой игры, но не изменяют уже испытанный игроком опыт.

Продажи декабря 1996 и широкий выпуск января 1997 объясняют разные датировки. Выбор одной даты не должен стирать другую форму распространения.

## Контур UWI

```text
H[brevik] -> +H[brevik].U/M[diablo]
H[brevik] -> +D/O[turn_based_prototype]
(H[brevik] <> W/O[blizzard_requirements]) -> +D/O[realtime_prototype]
(H[1..n] <> D/O[realtime_prototype]) -> +D/O[diablo_singleplayer]
(H[mike_obrien_team] <> D/O[diablo_singleplayer]) -> +D/O[multiplayer,battlenet]
(H[player] <> D/O[diablo_singleplayer,multiplayer]) => MAY?(+H[player].U/M[diablo_local])
(H[cinematic_team] <> W/O[story_outline]) -> ~W/O[ending]
(M[diablo] = M[diablo_local]) = UNKNOWN
ACCESS?(H[player],H[brevik].U) = FALSE
TRANSMIT?(H[brevik].U,H[player].U) = FALSE
```

`W/O[blizzard_requirements]` обозначает зафиксированные условия сотрудничества, а не понимание Blizzard. Одиночная игра, сетевой код, финал и платформенные версии различаются как отдельные следы.

## Ограничения и открытые вопросы

- История одного уикенда — воспоминание Бревика, а не независимая запись рабочего времени всей команды.
- Декабрьские поставки и январский широкий выпуск дают две допустимые даты появления игры.
- Титры не показывают полное распределение сценарных решений между Condor, Irvine и кинематографической командой.
- Продолжения и дополнения разных студий не отождествляются с производством оригинала.

## Источники

- [Ars Technica, история разработки](https://arstechnica.com/gaming/2020/08/war-stories-how-diablo-was-almost-a-turn-based-strategy-game/) — переход в реальное время и Battle.net.
- [GameSpot, история Blizzard](http://gamespot.com/gamespot/features/pc/blizzard/p2_06.html) — Condor и ранняя концепция.
- [Eurogamer о возникновении action RPG](http://www.eurogamer.net/articles/2016-04-28-the-moment-diablo-and-the-action-rpg-genre-were-born) — интерфейс и влияние игры.
- [Blizzard о выпуске GOG](https://news.blizzard.com/en-us/diablo3/22887361/diablo-now-available-on-gog-com) — последующая цифровая форма.
- [Энциклопедическая статья об игре](https://en.wikipedia.org/wiki/Diablo_(video_game)) — титры, выпуск и версии.
- [Diablo в каталоге миров](../../worlds/diablo/README.md) — анализ событий, а не источник истории разработки.
