<div align="center">
  <img src="icon.png" alt="FlashlightDNS Logo" width="128" height="128">
  <h1>FlashlightDNS</h1>
  <p><b>Lightweight, ultra-fast SmartDNS client & custom local DPI Bypass tool for Android</b></p>
  <p>Created by <b>LASER Software</b> • Version <b>1.0.0</b></p>
</div>

---

### Overview

**FlashlightDNS** is a minimalist, high-performance console-style networking utility written in pure Python and Kivy. Designed to run smoothly even on older or low-RAM Android devices, it combines encrypted **DNS-over-TLS (DoT)** routing with our custom built-in **M1V1super (Model 1 Version 1 Super)** local **TLS Fragmenter (DPI Bypass)** to ensure fast, private, and unrestricted access to the web without relying on heavy third-party VPN apps or external servers.

---

### Key Features

* **Custom Built-in DPI Bypass — `M1V1super` (`mv11s`):** Powered by our proprietary **M1V1super (Model 1 Version 1 Super)** local **TLS ClientHello Fragmenter** (`127.0.0.1:10808`) paired with **Control D Uncensored SmartDNS (with AdBlock)** to bypass Deep Packet Inspection at full connection speed.
* **11 Pre-configured DNS Providers:** Instant switching between SmartDNS, Ad-blocking, and privacy-focused resolvers (`Comss.one`, `Control D`, `Xbox DNS`, `AdGuard`, `Cloudflare`, `Quad9`, `Mullvad`, `Google`, `OpenDNS`, `NextDNS`, `Yandex Safe`).
* **Double Verification Handshake:** Every connection undergoes a two-step packet verification (`1/2` -> `2/2`) with a 20-second timeout tolerance before binding local ports.
* **Integrity Boot Check:** Verifies core runtime modules, DNS/DPI endpoints, and loopback bindings upon startup.
* **Comprehensive Device & Network Telemetry:** Displays real-time hardware stats (device model, Android API, battery level/temp, free RAM), cellular radio generation (`5G NR / 4G LTE / 3G`), cell tower ID (`CID / TAC / PLMN`), Wi-Fi status, ISP/ASN, IPv4/IPv6, and geolocation.
* **Instant Privacy Mode (`hide network info`):** Masks all sensitive device and IP telemetry on screen with a single command.
* **Zero-Bloat Architecture:** Uses pure Python standard sockets and aggressive garbage collection (`gc`) for minimal memory footprint.

---

### Available Commands

| Command | Description |
| :--- | :--- |
| `start` | Initializes telemetry scan and opens the main connection menu |
| `1` – `11` | Connects to the selected DNS-over-TLS server (`127.0.0.1:10553`) |
| `M1V1super` or `mv11s` | Activates our custom **M1V1super (Model 1 Version 1 Super)** DPI Bypass + Control D SmartDNS |
| `0` | Safely stops the active DNS / DPI Bypass proxy and returns to the menu |
| `hide network info` | Instantly redacts all sensitive network and hardware telemetry on screen |
| `clear console` | Clears the terminal screen and resets the session |
| `exit` | Closes all active sockets and cleanly exits the application |

---

### How to Use on Android

1. Launch **FlashlightDNS** and type `start` in the top input bar.
2. **For Custom DPI Bypass (`M1V1super` / `mv11s`):**
   * Enter `mv11s` (or `M1V1super`) and wait for `Double Verification PASSED (2/2)`.
   * Open your Android **Wi-Fi Settings** -> Modify current network -> **Advanced** -> **Proxy: Manual**.
   * Set Proxy hostname to **`127.0.0.1`** and Proxy port to **`10808`**.
3. **For Standard Encrypted DNS (`1`–`11`):**
   * Select any server number (`1`–`11`) to start the local DoT resolver on **`127.0.0.1:10553`**.
   * Route device DNS traffic to `127.0.0.1:10553` using any local DNS forwarder (such as *Nebulo* or *PersonalDNSfilter*).

---

### License & Terms of Use

* **Free to Use:** Anyone is free to download, install, and use **FlashlightDNS** completely free of charge.
* **Modifications & Derivative Works:** Modifying the source code, creating custom builds/addons, and developing new applications based on this project are **allowed**, provided that:
  1. You credit the original author (**LASER Software**) in your app's credits/about section or repository description and and leave the standard screensaver (or make your own with the LASER Software logo).
  2. You include a clear notice stating: **"Based on FlashlightDNS"**.

---

### Disclaimer

This project is created purely as a **hobbyist / enthusiast tool** intended solely for **enhancing personal network privacy** and educational diagnostics. The author (**LASER Software**) bears no responsibility for how third parties use or modify this software.
