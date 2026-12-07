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

Собранная таблица — будущая запись прогона.
