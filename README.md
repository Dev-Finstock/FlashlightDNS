# FlashlightDNS 1.0.0

**Created by LASER Software**

A simple, lightweight utility for connecting to public encrypted DNS servers on Android. Built with Python and Kivy.

## Features
* **Lightweight & Fast:** Minimal storage footprint and ultra-low RAM usage in the background.
* **Network Diagnostics:** Displays connection type, ISP (Provider), country, region, city, local/public IPv4/IPv6 addresses, and approximate coordinates.
* **Encrypted DNS:** Supports DNS-over-TLS (DoT) with automatic fallback to standard UDP DNS for unstable or slow mobile networks.
* **Color-Coded Terminal UI:** Clean, easy-to-read interface with quick command controls (`start`, `1-4`, `0`).

## Supported DNS Servers
1. **Comss.one DNS** — Fast Russian servers with built-in SNI proxy for bypassing geo-restrictions.
2. **Quad9** — High reliability and security against malicious domains.
3. **Xbox DNS** — Optimized for gaming services and bypassing regional blocks.
4. **Control D** — Fast unfiltered DNS resolver.

## How to Use
1. Launch **FlashlightDNS** on your Android device.
2. Type `start` and press Enter to load network diagnostics and the server list.
3. Enter a number from `1` to `4` to connect to your chosen DNS server.
4. Once connected (`done`), the local DNS proxy runs in the background on `127.0.0.1` (port `10553` or next available). Use a local VPN/DNS app (such as *PersonalDNSfilter* or *Nebulo*) to route device traffic to this local address.
5. Enter `0` at any time to stop the DNS proxy.

## License
This project is open-source and free to use. When creating derivative works, you must credit **LASER Software** as the original author. Commercial distribution or claiming authorship is prohibited.

---

# FlashlightDNS 1.0.0 (Русская версия)

**Создано LASER Software**

Простая и сверхлегкая утилита для подключения к публичным DNS-серверам на Android. Написана на Python с использованием Kivy.

## Возможности
* **Минимальный вес:** Занимает минимум места и почти не расходует оперативную память (ОЗУ) в фоновом режиме.
* **Диагностика сети:** Показывает тип подключения, провайдера, страну, регион, город, локальный и публичный IP-адреса (IPv4/IPv6), а также координаты узла связи.
* **Надежное соединение:** Использует шифрованный протокол DNS-over-TLS (DoT) с автоматическим переходом на быстрый UDP-запрос при слабом мобильном интернете.
* **Удобный интерфейс:** Цветовая индикация статусов и простое управление командами (`start`, `1-4`, `0`).

## Поддерживаемые DNS-серверы
1. **Comss.one DNS** — Быстрые серверы с встроенным SNI-прокси для обхода геоблокировок.
2. **Quad9** — Высокая стабильность работы и защита от вредоносных сайтов.
3. **Xbox DNS** — Оптимизирован для игровых сервисов и обхода региональных ограничений.
4. **Control D** — Быстрый DNS без фильтрации.

## Как пользоваться
1. Запустите **FlashlightDNS** на вашем Android-устройстве.
2. Введите `start` и нажмите Enter, чтобы загрузить информацию о сети и список серверов.
3. Введите цифру от `1` до `4` для подключения к выбранному DNS.
4. После успешного подключения (`done`) локальный DNS-прокси запустится в фоне на адресе `127.0.0.1` (порт `10553` или следующий свободный). Укажите этот адрес в любом локальном DNS-клиенте без root-прав (например, *PersonalDNSfilter* или *Nebulo*), чтобы направить трафик телефона через прокси.
5. Введите `0` в любой момент, чтобы отключить DNS.

## Лицензия
Проект является бесплатным и открытым. 
