# VoiceTrigger 🎙

✨ **Lightning-fast module for Hikka Userbot that replaces specific keywords with pre-saved voice messages!** ✨

<div align="center">

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](#)
[![License](https://img.shields.io/badge/license-GNU%20AGPLv3-green.svg)](https://github.com/apcecoc/VoiceTrigger/blob/main/LICENSE)
[![Hikka](https://img.shields.io/badge/Hikka-Module-orange.svg)](https://github.com/hikariatama/Hikka)

</div>

---

<details>
<summary>🇬🇧 English</summary>

## 🌟 Description
VoiceTrigger is a lightning-fast module for Hikka Userbot that replaces specific keywords with pre-saved voice messages using strict exact matching. Enhance your communication by automating voice responses! 🚀✨

## 🚀 Installation
```bash
.dlm https://raw.githubusercontent.com/apcecoc/VoiceTrigger/main/VoiceTrigger.py
```

## 🛠 Commands

### 🎙 Management
| Command | Description |
|---------|-------------|
| `.addvc <keyword>` | Bind a keyword to a voice note (Reply to voice message) |
| `.vclist` | List all currently configured keywords |
| `.delvc <keyword>` | Delete an existing voice trigger |

## 🎨 Features
- ⚡ **Strict Matching** — Case-insensitive exact match only (no triggers on partial matches)
- 🌍 **Multilingual** — Full support for English, Russian, and Spanish
- 🔄 **Auto-Replacement** — Immediately deletes text and sends voice
- 💾 **Native Persistence** — Uses Hikka's internal database and asset storage
- 🛡 **Security** — Only processes outgoing messages from the account owner

## 📋 Usage Examples

### Add Trigger
1. Record or find a voice message.
2. Reply to it with `.addvc hello`.
3. Now, whenever you send "hello", it will be replaced by that voice message!

### List Triggers
```bash
.vclist
```

## 🔧 Technical Details
- **Persistence:** Uses Hikka's internal database for keyword mappings and `store_asset`/`fetch_asset` for voice note storage.
- **Interception:** Utilizes the `watcher` decorator with `out` tag for efficient outgoing message monitoring.
- **Performance:** Asynchronous processing ensures zero lag during message replacement.

## 👨‍💻 Developer
-[<img src="https://raw.githubusercontent.com/maurodesouza/profile-readme-generator/master/src/assets/icons/social/telegram/default.svg" width="16" height="16" /> @apcecoc](https://t.me/apcecoc)

</details>

<details>
<summary>🇷🇺 Русский</summary>

## 🌟 Описание
VoiceTrigger — это молниеносный модуль для Hikka Userbot, который заменяет определенные ключевые слова на заранее сохраненные голосовые сообщения, используя строгое точное соответствие. Сделайте свое общение более живым с помощью автоматических голосовых ответов! 🚀✨

## 🚀 Установка
```bash
.dlm https://raw.githubusercontent.com/apcecoc/VoiceTrigger/main/VoiceTrigger.py
```

## 🛠 Команды

### 🎙 Управление
| Команда | Описание |
|---------|----------|
| `.addvc <слово>` | Привязать слово к голосовому сообщению (Ответ на голос) |
| `.vclist` | Показать список всех активных триггеров |
| `.delvc <слово>` | Удалить существующий голосовой триггер |

## 🎨 Особенности
- ⚡ **Строгое соответствие** — Точное совпадение без учета регистра (никаких ложных срабатываний)
- 🌍 **Многоязычность** — Полная поддержка английского, русского и испанского языков
- 🔄 **Авто-замена** — Мгновенно удаляет текст и отправляет голосовое сообщение
- 💾 **Нативная персистентность** — Использует внутреннюю БД Hikka и хранилище ассетов
- 🛡 **Безопасность** — Обрабатывает только исходящие сообщения владельца аккаунта

## 📋 Примеры использования

### Добавить триггер
1. Запишите или найдите голосовое сообщение.
2. Ответьте на него командой `.addvc привет`.
3. Теперь при отправке слова "привет" оно будет заменено на это голосовое сообщение!

### Список триггеров
```bash
.vclist
```

## 🔧 Технические детали
- **Персистентность:** Использует внутреннюю БД Hikka для маппинга ключевых слов и `store_asset`/`fetch_asset` для хранения голосовых заметок.
- **Перехват:** Использует декоратор `watcher` с тегом `out` для эффективного мониторинга исходящих сообщений.
- **Производительность:** Асинхронная обработка гарантирует отсутствие задержек при замене сообщений.

## 👨‍💻 Разработчик
-[<img src="https://raw.githubusercontent.com/maurodesouza/profile-readme-generator/master/src/assets/icons/social/telegram/default.svg" width="16" height="16" /> @apcecoc](https://t.me/apcecoc)

</details>

<details>
<summary>🇲🇽 Español</summary>

## 🌟 Descripción
VoiceTrigger es un módulo ultrarrápido para Hikka Userbot que reemplaza palabras clave específicas con mensajes de voz guardados previamente, utilizando una coincidencia exacta y estricta. ¡Mejora tu comunicación automatizando las respuestas de voz! 🚀✨

## 🚀 Instalación
```bash
.dlm https://raw.githubusercontent.com/apcecoc/VoiceTrigger/main/VoiceTrigger.py
```

## 🛠 Comandos

### 🎙 Gestión
| Comando | Descripción |
|---------|-------------|
| `.addvc <palabra>` | Vincula una palabra a una nota de voz (Responder a mensaje de voz) |
| `.vclist` | Lista todas las palabras clave configuradas actualmente |
| `.delvc <palabra>` | Elimina un activador de voz existente |

## 🎨 Características
- ⚡ **Coincidencia estricta** — Solo coincidencia exacta sin distinción de mayúsculas/minúsculas
- 🌍 **Multilingüe** — Soporte completo para inglés, ruso y español
- 🔄 **Reemplazo automático** — Elimina inmediatamente el texto y envía la voz
- 💾 **Persistencia nativa** — Utiliza la base de datos interna de Hikka y el almacenamiento de activos
- 🛡 **Seguridad** — Solo procesa mensajes salientes del propietario de la cuenta

## 📋 Ejemplos de Uso

### Añadir activador
1. Graba o busca un mensaje de voz.
2. Responde con `.addvc hola`.
3. ¡Ahora, cada vez que envíes "hola", será reemplazado por ese mensaje de voz!

### Listar activadores
```bash
.vclist
```

## 🔧 Detalles Técnicos
- **Persistencia:** Utiliza la base de datos interna de Hikka para el mapeo de palabras clave y `store_asset`/`fetch_asset` para el almacenamiento de notas de voz.
- **Interceptación:** Utiliza el decorador `watcher` con la etiqueta `out` para un monitoreo eficiente de los mensajes salientes.
- **Rendimiento:** El procesamiento asíncrono garantiza cero retrasos durante el reemplazo del mensaje.

## 👨‍💻 Desarrollador
-[<img src="https://raw.githubusercontent.com/maurodesouza/profile-readme-generator/master/src/assets/icons/social/telegram/default.svg" width="16" height="16" /> @apcecoc](https://t.me/apcecoc)

</details>

---

<div align="center">

### 🤝 Contributing
We welcome contributions! Feel free to submit issues, feature requests, or pull requests.

### 📄 License
This project is licensed under the GNU AGPLv3 License - see the [LICENSE](https://github.com/apcecoc/VoiceTrigger/blob/main/LICENSE) file for details.

</div>
