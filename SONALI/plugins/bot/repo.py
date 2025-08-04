from pyrogram import filters
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from SONALI import app
from config import BOT_USERNAME
from SONALI.utils.errors import capture_err
import httpx 
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

start_txt = """
✰ 𝗪ᴇʟᴄᴏᴍᴇ ᴛᴏ 𝗧ᴇᴀᴍ 𝗣ᴜʀᴠɪ 𝗥ᴇᴘᴏs ✰
 
✰ 𝗥ᴇᴘᴏ ᴛᴏ 𝗡ʜɪ 𝗠ɪʟᴇɢᴀ 𝗬ʜᴀ
 
✰ 𝗣ᴀʜʟᴇ 𝗣ᴀᴘᴀ 𝗕ᴏʟ 𝗥ᴇᴘᴏ 𝗢ᴡɴᴇʀ ᴋᴏ 

✰ || @Hoty_Crush ||
 
✰ 𝗥ᴜɴ 24x7 𝗟ᴀɢ 𝗙ʀᴇᴇ 𝗪ɪᴛʜᴏᴜᴛ 𝗦ᴛᴏᴘ
 
"""




@app.on_message(filters.command("repo"))
async def start(_, msg):
    buttons = [
        [ 
          InlineKeyboardButton("𝗔ᴅᴅ ᴍᴇ 𝗠ᴀʙʏ", url=f"https://t.me/{BOT_USERNAME}?startgroup=true")
        ],
        [
          InlineKeyboardButton("𝁘ໍ🪶 𝐂།ꝛυֆ𝚮 𓂃ֶꪳ", url="https://t.me/Hoty_Crush"),
          InlineKeyboardButton("𐄁𐀔𐄁⎯꯭᪱᪰᪴᪳ꙶꙻ ᭡፝֟𝐌 ι န ᰻⃪ ι ι .𓂃ֶꪳ𖹭", url="https://t.me/Hoty_Mishi"),
          ],
               [
                InlineKeyboardButton("𝁘ໍ🪶 𝘾𝙧𝙪𝙨𝙝 𝙑𝙞𝙗𝙚𝙨 𓂃ֶꪳ", url=f"https://t.me/Crush_Vibes"),
],
[
InlineKeyboardButton("𝗠ᴀɪɴ 𝗕ᴏᴛ", url=f"https://t.me/MishiMusicBot"),

        ]]
    
    reply_markup = InlineKeyboardMarkup(buttons)
    
    await msg.reply_photo(
        photo="https://files.catbox.moe/hnoxf9.jpg",
        caption=start_txt,
        reply_markup=reply_markup
    )
