# chargeu.eu — локальное зеркало

Полная статическая копия сайта [https://chargeu.eu](https://chargeu.eu)
(ChargeU — кабели и зарядные станции для EV, WordPress + WooCommerce +
Qtranslate X), снятая через `wget --mirror` и приведённая к Fully
кликабельному состоянию.

## Что сохранено

| | |
|---|---|
| HTML-страниц | 499 |
| Файлов всего | ~1 640 |
| Размер (без .git) | ~80 МБ |
| Языки магазина | en / de / fr |
| Товаров | 24 (WooCommerce) |
| Битых внутренних ссылок | **0** (из 3 137 проверенных) |

## Структура

```
.
├── index.html              # главная https://chargeu.eu/
├── index.html_p_<NN>.html  # страницы по ?p=<id> (WordPress)
├── <slug>/                 # лендинги: air-series, base-series, brand, service...
├── en/ de/ fr/             # разделы WooCommerce-магазина (shop.chargeu.eu)
│   ├── product/            # 24 товара
│   ├── product-category/   # категории
│   ├── cart/ checkout/     # корзина (статично)
│   └── wp-json/            # REST/oembed ответы (JSON)
├── wp-content/             # uploads, темы (betheme, yootheme), плагины, CSS/JS/шрифты
├── wp-includes/            # статика WordPress
├── wp-json/                # REST API (корень)
├── serve.sh                # локальный просмотр
├── check-links.py          # проверка внутренних ссылок
└── mirror.sh               # обновление зеркала
```

## Просмотр

```bash
./serve.sh            # -> http://localhost:8080
```

Ссылки сконвертированы на относительные (`--convert-links`), сайт
открывается статически без PHP. Динамика корзины/поиска WooCommerce
не работает — нормальное ограничение статического зеркала.

## Как строилось зеркало

```bash
wget --mirror --convert-links --adjust-extension --page-requisites \
     --span-hosts --domains=chargeu.eu --no-parent --no-host-directories \
     --restrict-file-names=unix --wait=0.5 --tries=3 --timeout=30 \
     --reject-regex '\.(pdf|zip)$' -e robots=off https://chargeu.eu/
```

wget оставляет три системных дефекта, которые были исправлены скриптами:

1. **Query-строки в именах файлов.** `?p=466` сохранялся как
   `index.html?p=466.html`, а ссылки — URL-encoded (`%3F`). → нормализовано
   в `index.html_p_466.html` и ссылки перепрописаны.
2. **Мусор кнопок корзины.** Обход `?add-to-cart=NNN`, `?remove_item=..&_wpnonce=..`
   плодил ~600 файлов и ссылок. → файлы удалены, ссылки схлопнуты в канонический адрес.
3. **Битые перекрёстные ссылки.** Из `en/ de/ fr/` ссылки на `../../../product/<slug>/`
   вели в безъязычной корень (пустой). → перенаправлены в языковое дерево.
   Плюс удалены 25 пустых промежуточных каталогов и добавлены oembed-заглушки.

## Проверка / обновление

```bash
python3 check-links.py     # битые внутренние ссылки (ожидаем 0)
./mirror.sh                # докачка изменений + перелинковка
git add -A && git commit -m "update mirror"
```

## Источник

- Сайт: https://chargeu.eu (WordPress, WooCommerce, Qtranslate X, темы Betheme/YOOTheme)
- Магазин: shop.chargeu.eu (24 товара, языки en/de/fr)
- Дата снапа: 2026-12-24

## 🌐 Live mirror (GitHub Pages)

**https://kkliuiev.github.io/chargeu-mirror/**

Полная статическая копия www.chargeu.eu. Репо был временно сделан
публичным, т.к. GitHub Pages на бесплатном плане требует public-репо.

Обновить зеркало онлайн:
```
./mirror.sh                       # пересобрать mirror
git add -A && git commit -m "refresh" && git push   # Pages пересоберётся сам
```
