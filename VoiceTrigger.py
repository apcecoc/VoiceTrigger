__version__ = (1, 0, 0)

#        █████  ██████   ██████ ███████  ██████  ██████   ██████ 
#       ██   ██ ██   ██ ██      ██      ██      ██    ██ ██      
#       ███████ ██████  ██      █████   ██      ██    ██ ██      
#       ██   ██ ██      ██      ██      ██      ██    ██ ██      
#       ██   ██ ██       ██████ ███████  ██████  ██████   ██████

#              © Copyright 2026
#           https://t.me/apcecoc
#
# 🔒      Licensed under the GNU AGPLv3
# 🌐 https://github.com/apcecoc/VoiceTrigger/blob/main/LICENSE

# meta developer: @apcecoc

from .. import loader, utils
from herokutl.tl.types import Message
import logging

logger = logging.getLogger(__name__)

@loader.tds
class VoiceTriggerMod(loader.Module):
    """Voice trigger system: replaces keywords with voice notes"""
    strings = {
        "name": "VoiceTrigger",
        "no_reply": "<b>❌ Reply to a voice message!</b>",
        "no_voice": "<b>❌ This is not a voice message!</b>",
        "added": "<b>✅ Voice trigger added for keyword:</b> <code>{}</code>",
        "deleted": "<b>🗑 Voice trigger deleted for keyword:</b> <code>{}</code>",
        "not_found": "<b>❌ Trigger not found!</b>",
        "triggers_header": "<b>🎙 Voice Triggers:</b>\n",
        "no_triggers": "<b>❌ No voice triggers saved.</b>",
        "usage": "<b>ℹ️ Usage: <code>.addvc <keyword></code> (reply to voice)</b>",
        "del_usage": "<b>ℹ️ Usage: <code>.delvc <keyword></code></b>"
    }

    strings_ru = {
        "name": "VoiceTrigger",
        "no_reply": "<b>❌ Ответь на голосовое сообщение!</b>",
        "no_voice": "<b>❌ Это не голосовое сообщение!</b>",
        "added": "<b>✅ Голосовой триггер добавлен для ключевого слова:</b> <code>{}</code>",
        "deleted": "<b>🗑 Голосовой триггер удален для ключевого слова:</b> <code>{}</code>",
        "not_found": "<b>❌ Триггер не найден!</b>",
        "triggers_header": "<b>🎙 Голосовые триггеры:</b>\n",
        "no_triggers": "<b>❌ Голосовые триггеры не найдены.</b>",
        "usage": "<b>ℹ️ Использование: <code>.addvc <ключевое_слово></code> (ответ на голосовое)</b>",
        "del_usage": "<b>ℹ️ Использование: <code>.delvc <ключевое_слово></code></b>"
    }

    strings_es = {
        "name": "VoiceTrigger",
        "no_reply": "<b>❌ ¡Responde a un mensaje de voz!</b>",
        "no_voice": "<b>❌ ¡Esto no es un mensaje de voz!</b>",
        "added": "<b>✅ Activador de voz añadido para la palabra clave:</b> <code>{}</code>",
        "deleted": "<b>🗑 Activador de voz eliminado para la palabra clave:</b> <code>{}</code>",
        "not_found": "<b>❌ ¡Activador no encontrado!</b>",
        "triggers_header": "<b>🎙 Activadores de voz:</b>\n",
        "no_triggers": "<b>❌ No hay activadores de voz guardados.</b>",
        "usage": "<b>ℹ️ Uso: <code>.addvc <palabra_clave></code> (responder a voz)</b>",
        "del_usage": "<b>ℹ️ Uso: <code>.delvc <palabra_clave></code></b>"
    }

    async def client_ready(self, client, db):
        self._db = db
        self._client = client

    @loader.command(
        ru_doc="<ключевое_слово> - Добавить голосовой триггер (ответ на голосовое)",
        es_doc="<palabra_clave> - Añadir un activador de voz (responder a nota de voz)"
    )
    async def addvc(self, message: Message):
        """<keyword> - Add a voice trigger (reply to voice note)"""
        args = utils.get_args_raw(message)
        if not args:
            await utils.answer(message, self.strings("usage"))
            return

        reply = await message.get_reply_message()
        if not reply:
            await utils.answer(message, self.strings("no_reply"))
            return

        is_voice = False
        if reply.document:
            for attr in reply.document.attributes:
                if hasattr(attr, 'voice') and attr.voice:
                    is_voice = True
                    break
        
        if not is_voice:
            await utils.answer(message, self.strings("no_voice"))
            return

        keyword = args.strip().lower()
        try:
            asset_id = await self._db.store_asset(reply)
            
            triggers = self.get("triggers", {})
            triggers[keyword] = asset_id
            self.set("triggers", triggers)

            await utils.answer(message, self.strings("added").format(keyword))
        except Exception as e:
            logger.exception("Failed to store voice asset")
            await utils.answer(message, f"<b>❌ Error:</b> <code>{utils.escape_html(str(e))}</code>")

    @loader.command(
        ru_doc="<ключевое_слово> - Удалить голосовой триггер",
        es_doc="<palabra_clave> - Eliminar un activador de voz"
    )
    async def delvc(self, message: Message):
        """<keyword> - Delete a voice trigger"""
        args = utils.get_args_raw(message)
        if not args:
            await utils.answer(message, self.strings("del_usage"))
            return

        keyword = args.strip().lower()
        triggers = self.get("triggers", {})
        
        if keyword not in triggers:
            await utils.answer(message, self.strings("not_found"))
            return

        del triggers[keyword]
        self.set("triggers", triggers)
        await utils.answer(message, self.strings("deleted").format(keyword))

    @loader.command(
        ru_doc="Показать список всех голосовых триггеров",
        es_doc="Mostrar lista de todos los activadores de voz"
    )
    async def vclist(self, message: Message):
        """List all voice triggers"""
        triggers = self.get("triggers", {})
        if not triggers:
            await utils.answer(message, self.strings("no_triggers"))
            return

        res = self.strings("triggers_header")
        for k in triggers:
            res += f"▫️ <code>{k}</code>\n"
        
        await utils.answer(message, res)

    @loader.watcher("out")
    async def voice_watcher(self, message: Message):
        if not getattr(message, "raw_text", None):
            return

        text = message.raw_text.strip().lower()
        triggers = self.get("triggers", {})
        
        if text in triggers:
            asset_id = triggers[text]
            try:
                voice_msg = await self._db.fetch_asset(asset_id)
                if not voice_msg:
                    return
                
                await self._client.send_file(
                    message.peer_id,
                    voice_msg.media,
                    voice_note=True,
                    reply_to=message.reply_to_msg_id
                )
                await message.delete()
            except Exception:
                logger.exception("Failed to send triggered voice message")
