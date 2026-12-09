# Homework 1

ФИО: Виноградов Дмитрий Михайлович  
Группа: 402

## Выполненные задачи

- BA1C — Reverse Complement (`reverse_complement.py`)
- BA1N — Neighbors (`neighbors.py`)
- BA1J — Frequent Words with Mismatches and Reverse Complements (`frequent_kmers.py`)

## Git commands

- `git clone URL` — клонировать репозиторий 
- `git status` — проверить состояние рабочей директории и индекса
- `git diff` — посмотреть изменения, ещё не добавленные в индекс
- `git add FILE` — добавить изменения файла в индекс
- `git commit -m "MESSAGE"` — создать коммит 
- `git push` — отправить коммиты в
- `git push origin BRANCH` — отправить указанную ветку в репозиторий `origin`
- `git push -u origin BRANCH` — отправить ветку и связать её с удалённой веткой
- `git log --oneline` — посмотреть краткую историю коммитов
- `git log --oneline --graph --all` — посмотреть историю всех веток и их слияний
- `git branch` — показать список веток
- `git branch NAME` — создать локальную ветку
- `git switch NAME` — перейти в другую ветку
- `git switch -c NAME` — создать ветку и сразу перейти в неё
- `git merge BRANCH` — слить указанную ветку с текущей
- `git merge --no-ff BRANCH -m "MESSAGE"` — выполнить слияние с созданием отдельного merge
- `git revert -m 1 HASH` — отменить изменения merge-коммита относительно его первого родителя
- `git revert HASH` — создать коммит, отменяющий изменения указанного обычного коммита
- `git branch -d NAME` — удалить локальную ветку
- `git push origin --delete NAME` — удалить ветку на GitHub


## Branching and revert

### Состояние после первого слияния

После слияния `testing` в `HW1` в папке `HW1` оказались три файла:

- `README.md` со справочником Git-команд, добавленным в ветке `HW1`
- `reverse_complement.py` с функцией обратного комплемента
- `neighbors.py` с функциями поиска соседей и вычисления расстояния Хэмминга, добавленными в ветке `testing`

### Состояние после отмены слияния

Команда `git revert -m 1 HASH` создала новый коммит, который отменил изменения
первого слияния относительно его первого родителя — ветки `HW1`
Файл `neighbors.py` исчез из `HW1` и сохранился в `testing`
Файлы `README.md` и `reverse_complement.py` остались в `HW1`

### Результат повторного слияния

1. **Какой результат я ожидал?**  
   Я ожидал, что в `HW1` появится новый файл `frequent_kmers.py` и восстановится
   `neighbors.py`

2. **Что произошло на самом деле?**  
   Слияние прошло без конфликто и в `HW1` появился `frequent_kmers.py`,
   а `neighbors.py` нет

3. **Почему `neighbors.py` не восстановился?**  
   Коммит, добавивший `neighbors.py`, уже вошёл в историю `HW1` при первом
   слиянии. Команда `git revert -m 1` отменила добавление файла, но сохранила
   первый merge-коммит в истории. При повторном слиянии Git перенёс новое
   изменение из `testing` — добавление `frequent_kmers.py`

4. **Какой командой я восстановил файл?**  
   Я выполнил `git revert <>` и эта команда
   отменила предыдущий revert и вернула `neighbors.py`
