---
name: трекинг списка страниц
description: обходит список URL и собирает таблицу цен
---

## Список отслеживаемых URL

- https://www.tennis-point.com/products/asics-solution-speed-ff-4-clay-court-shoe-men-black-neon-green-p0000002470301
- https://www.tennis-point.com/products/asics-solution-swift-ff-2-clay-court-shoe-men-petrol-cream-a0000002390303
- https://www.tennis-point.com/products/asics-gel-resolution-x-clay-court-shoe-men-dark-blue-mint-p0000001280310
- https://www.tennis-point.com/products/asics-gel-dedicate-9-clay-court-shoe-men-dark-blue-white-p0000008340302
- https://www.tennis-point.com/products/asics-solution-speed-ff-4-clay-court-shoe-men-mint-dark-blue-p0000001261111

## Главный сценарий

1. Для каждого URL в порядке списка вызови навык `extract-price` и передай ему один URL. Используй возвращённый объект с полями `regular_price`, `sale_price`, `has_credit`. Извлечение цен, пересчёт валюты и определение рассрочки выполняет `extract-price`.
2. Собери результаты в единую таблицу прогона. Для каждого товара добавь одну строку с исходным URL и значениями из объекта.

| URL | regular_price | sale_price | has_credit |
| --- | --- | --- | --- |

## Запись прогона в GitHub

Зафиксируй дату начала прогона в часовом поясе пользователя. После сбора всех строк преобразуй таблицу в JSON. Содержимое файла — JSON-массив с одной строкой на товар в порядке списка URL. Каждая строка — объект с полями `url` (исходный URL), `regular_price` (число в рублях), `sale_price` (число в рублях или `null`, если скидки нет) и `has_credit` (булево значение).

Через GitHub MCP вызови `create_or_update_file` для записи в корень репозитория `alexsandrostepanov/tracker-data`, ветка `main`. Передай путь `YYYY-MM-DD.json` с датой прогона, JSON как текст и сообщение коммита `Record tracker run YYYY-MM-DD`. Один вызов записи создаёт отдельный коммит. Используй MCP напрямую, без локального `git clone` и `git push`.

Перед записью проверь файл за эту дату в целевой ветке через `get_file_contents`. Если файл существует, передай его текущий blob SHA для обновления. Если файла за эту дату ещё нет, создай его без SHA. Если GitHub сообщает о конфликте SHA, сообщи о конфликте и сохрани собранную таблицу в ответе.

Если для какого-либо URL не удалось получить объект цены, покажи доступные результаты и укажи проблемный URL. Выполняй запись только после сбора полной таблицы. После успешной записи верни таблицу и ссылку на коммит. При ошибке записи верни таблицу и сообщение GitHub MCP.
