# chargeu.eu — локальное зеркало

Полная статическая копия сайта [https://chargeu.eu](https://chargeu.eu) (ChargeU —
кабели и зарядные станции для EV), снятая через `wget --mirror`.

## Структура

```
.
├── index.html          # главная (https://chargeu.eu/)
├── en/ de/ fr/         # разделы WooCommerce-магазина (shop.chargeu.eu)
├── wp-content/         # uploads, плагины, темы (CSS/JS/картинки/шрифты)
├── wp-includes/        # статика WordPress
├── wp-json/            # REST API ответы (JSON)
├── mirror.sh           # скрипт обновления зеркала
├── check-links.py      # проверка битых внутренних ссылок
└── serve.sh            # локальный просмотр
```

## Просмотр

```bash
./serve.sh
# -> http://localhost:8080
```

Ссылки уже сконвертированы wget'ом (`--convert-links`) на относительные,
сайт открывается статически, без PHP. Динамика (корзина, поиск WooCommerce)
работать не будет — это нормальное ограничение статического зеркала.

## Обновление зеркала

```bash
./mirror.sh        # добирает новые/изменённые файлы (wget -N + перелинковка)
git add -A && git commit -m "update mirror"
```

## Источник

- Сайт: https://chargeu.eu (WordPress, WooCommerce, Qtranslate X)
- Магазин: shop.chargeu.eu (24 товара, языки en/de/fr)
- Дата снапа: 2026-12-24
- Инструмент: `wget --mirror --convert-links --adjust-extension --page-requisites`

## Заметки

- Файлы с query-строками сохранены как `index.html?<query>.html`
- `?add-to-cart=` страницы — артефакты обхода ссылок «купить», можно удалить:
  `find . -name '*add-to-cart*' -delete`
- Лог зеркалирования: `wget.log` (в git не попадает)
