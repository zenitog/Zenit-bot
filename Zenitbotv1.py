# import asyncio
import random
import discord
from discord.ext import commands

# Configuration & State Management
OWNER_ID = 1419542639354843256  # Tera Discord User ID set kar diya hai
whitelisted_users = {OWNER_ID}
first_time_users = set()

# Control flags & tasks storage
active_tasks = {
    "spam": False,
    "fastspam": False,
    "spam2": False,
    "fastspam2": False,
    "customspam": False,
    "fastcustomspam": False,
    "picspam": False,
    "fastpicspam": False,
}

current_pic_url = None
current_fast_pic_url = None

# --- SPAM DATA LISTS ---
BASE_SPAM_MESSAGES = [
    "# 𓆩 🔸𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩 🔸𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩 🔸𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩 🔸𓆪",
    "# 𓆩🈸𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈸𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩🈸𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈸𓆪",
    "# 𓆩🈷️𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈷️𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩🈷️𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈷️𓆪",
    "# 𓆩🈺𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈺𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩🈺𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈺𓆪",
    "# 𓆩🈸𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈸𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩🈸𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈸𓆪,",
    "# 𓆩🈚𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈚𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩🈚𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈚𓆪",
    "# 𓆩🈶𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈶𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩🈶𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈶𓆪",
    "# 𓆩🉑𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🉑𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩🉑𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🉑𓆪",
    "# 𓆩🈲𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈲𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩🈲𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈲𓆪",
    "# 𓆩🈹𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈹𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ 𓆩🈹𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈹𓆪",
    "# 𓆩🈵𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈵𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩🈵𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈵𓆪",
    "# 𓆩🈴𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈴𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩🈴𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🈴𓆪",
    "# 𓆩㊗️𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ?? #s?? #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩㊗️𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩㊗️𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩㊗️𓆪",
    "# 𓆩㊙️𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩㊙️𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩㊙️𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩㊙️𓆪",
    "# 𓆩🉐𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🉐𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩🉐𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🉐𓆪",
    "# 𓆩⛔𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩⛔𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩⛔𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩⛔𓆪",
    "# 𓆩🚫𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🚫𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩🚫𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🚫𓆪",
    "# 𓆩⭕𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩⭕𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩⭕𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩⭕𓆪",
    "# 𓆩⛎𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩⛎𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩⛎𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩⛎𓆪",
    "# 𓆩♓𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♓𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩♓𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♓𓆪",
    "# 𓆩♒𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ??ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♒𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩♒𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♒𓆪",
    "# 𓆩♑𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #ᴋ𝗢 #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♑𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩♑𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♑𓆪",
    "# 𓆩♐𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♐𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩♐𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♐𓆪",
    "# 𓆩♏𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♏𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩♏𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♏𓆪",
    "# 𓆩♎𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♎𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩♎𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♎𓆪",
    "# 𓆩♍𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♍𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩♍𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♍𓆪",
    "# 𓆩♌𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♌𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩♌𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♌𓆪",
    "# 𓆩♋𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♋𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩♋𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♋𓆪",
    "# 𓆩♊𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♊𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩♊𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♊𓆪",
    "# 𓆩♉𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♉𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩♉𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♉𓆪",
    "# 𓆩♈𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♈𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩♈𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩♈𓆪",
    "# 𓆩🧭𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🧭𓆪~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~𓆩🧭𓆪##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 #𝗥ɴ𝗗l⃠𝗖ᴇ #𝗟ᴀ𝗗ᴄ𝗘 #ɪ𝗦 #s𝗘 #𝗧ᴇ𝗭 #𝗧ᴏ #𝗧ᴇ𝗥ɪ #𝗔ᴍ𝗠ᴀ #𝗖ʜ𝗨ᴅ𝗧ɪ #𝗛ᴀ𝗜I⃠ 𓆩🧭𓆪",
    "8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ😎᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ😏᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ🤩᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ🥳᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ😜᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ😝᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ🤟᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ👊᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ✌️᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ🤙᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ💯᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ🔥᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ⚡᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ🌪️᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ☄️᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ🌈᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ🌊᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ❄️᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ🌋᭄ 8===========D",
"8===========D ##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏᴀ𝗞 𝐓ᴍᴋ𝐗 𝐌ᴀ𝐈 ᥬ🌍᭄ 8===========D"
]

SPAM2_MESSAGES = [
    (
        "『{ph}』 ɴᴇᴡ ɢᴇɴ ᴘɪʟʟᴀ ⃖‹🤍›⃗, "
        "『{ph}』 ᴍᴀᴅᴀʀᴄʜᴏᴅ ᴋᴀ bᴀᴄᴄʜᴀ ⃖‹🤍›⃗, "
        "『{ph}』 ʀᴀɴᴅɪ ᴋᴀ pɪʟʟᴀ ⃖‹🤍›⃗, "
        "『{ph}』 ʙʜᴏꜱᴀᴅɪᴋᴇ ᴋᴀ aᴜʟᴀᴅ ⃖‹🤍›⃗, "
        "『{ph}』 ɢᴀʀɪʙ ᴋᴀ sʜᴀᴋʟ ⃖‹🤍›⃗, "
        "『{ph}』 ʙʜɪᴋʜᴀʀɪ sᴀᴀʟᴀ ⃖‹🤍›⃗, "
        "『{ph}』 ʟᴀɴᴅ ᴋᴇ bᴀᴀʟ ⃖‹🤍›⃗, "
        "『{ph}』 ᴄʜᴜᴛɪʏᴀ sᴀᴀʟᴀ ⃖‹🤍›⃗, "
        "『{ph}』 ᴋᴀᴀʟɪ sʜᴀᴋʟ ᴋᴀ bʜᴀɪʏᴀ ⃖‹🤍›⃗, "
        "『{ph}』 ᴛᴇʀɪ ᴍᴀᴀ ᴋᴏ ᴄʜᴏᴅᴜ ⃖‹🤍›⃗, "
        "『{ph}』 ɴᴇᴡ ɢᴇɴ ᴘɪʟʟᴀ ⃖‹🤍›⃗, "
        "『{ph}』 ᴍᴀᴅᴀʀᴄʜᴏᴅ ᴋᴀ bᴀᴄᴄʜ🇦 ⃖‹🤍›⃗, "
        "『{ph}』 ʀᴀɴᴅɪ ᴋᴀ pɪʟʟᴀ ⃖‹🤍›⃗, "
        "『{ph}』 ʙʜᴏꜱᴀᴅɪᴋᴇ ᴋᴀ aᴜʟᴀᴅ ⃖‹🤍›⃗, "
        "『{ph}』 ɢᴀʀɪʙ ᴋᴀ sʜᴀᴋʟ ⃖‹🤍›⃗, "
        "『{ph}』 ʙʜɪᴋʜᴀʀɪ sᴀᴀʟᴀ ⃖‹🤍›⃗"
    ),
    (
        "『{ph}』 ɴᴇᴡ ɢᴇɴ ᴘɪʟʟᴀ ⃖‹🖤›⃗, "
        "『{ph}』 ᴍᴀᴅᴀʀᴄʜᴏᴅ ᴋᴀ bᴀᴄᴄʜᴀ ⃖‹🖤›⃗, "
        "『{ph}』 ʀᴀɴᴅɪ ᴋᴀ pɪʟʟᴀ ⃖‹🖤›⃗, "
        "『{ph}』 ʙʜᴏꜱᴀᴅɪᴋᴇ ᴋᴀ aᴜʟᴀᴅ ⃖‹🖤›⃗, "
        "『{ph}』 ɢᴀʀɪʙ ᴋᴀ sʜᴀᴋʟ ⃖‹🖤›⃗, "
        "『{ph}』 ʙʜɪᴋʜᴀʀɪ sᴀᴀʟᴀ ⃖‹🖤›⃗, "
        "『{ph}』 ʟᴀɴᴅ ᴋᴇ bᴀᴀʟ ⃖‹🖤›⃗, "
        "『{ph}』 ᴄʜᴜᴛɪʏᴀ sᴀᴀʟᴀ ⃖‹🖤›⃗, "
        "『{ph}』 ᴋᴀᴀʟɪ sʜᴀᴋʟ ᴋᴀ bʜᴀɪʏᴀ ⃖‹🖤›⃗, "
        "『{ph}』 ᴛᴇʀɪ ᴍᴀᴀ ᴋᴏ ᴄʜᴏᴅᴜ ⃖‹🖤›⃗, "
        "『{ph}』 ɴᴇᴡ ɢᴇɴ ᴘɪʟʟᴀ ⃖‹🖤›⃗, "
        "『{ph}』 ᴍᴀᴅᴀʀᴄʜᴏᴅ ᴋᴀ bᴀᴄᴄʜᴀ ⃖‹🖤›⃗, "
        "『{ph}』 ʀᴀɴᴅɪ ᴋᴀ pɪʟʟᴀ ⃖‹🖤›⃗, "
        "『{ph}』 ʙʜᴏꜱᴀᴅɪᴋᴇ ᴋᴀ aᴜʟᴀᴅ ⃖‹🖤›⃗, "
        "『{ph}』 ɢᴀʀɪʙ ᴋᴀ sʜᴀᴋʟ ⃖‹🖤›⃗, "
        "『{ph}』 ʙʜɪᴋʜᴀʀɪ sᴀᴀʟᴀ ⃖‹🖤›⃗"
    ),
    (
        "『{ph}』 ɴᴇᴡ ɢᴇɴ ᴘɪʟʟᴀ ⃖‹💜›⃗, "
        "『{ph}』 ᴍᴀᴅᴀʀᴄʜᴏᴅ ᴋᴀ bᴀᴄᴄʜᴀ ⃖‹💜›⃗, "
        "『{ph}』 ʀᴀɴᴅɪ ᴋᴀ pɪʟʟᴀ ⃖‹💜›⃗, "
        "『{ph}』 ʙʜᴏꜱᴀᴅɪᴋᴇ ᴋᴀ aᴜʟᴀᴅ ⃖‹💜›⃗, "
        "『{ph}』 ɢᴀʀɪʙ ᴋᴀ sʜᴀᴋʟ ⃖‹💜›⃗, "
        "『{ph}』 ʙʜɪᴋʜᴀʀɪ sᴀᴀʟᴀ ⃖‹💜›⃗, "
        "『{ph}』 ʟᴀɴᴅ ᴋᴇ bᴀᴀʟ ⃖‹💜›⃗, "
        "『{ph}』 ᴄʜᴜᴛɪʏᴀ sᴀᴀʟᴀ ⃖‹💜›⃗, "
        "『{ph}』 ᴋᴀᴀʟɪ sʜᴀᴋʟ ᴋᴀ bʜᴀɪʏ🇦 ⃖‹💜›⃗, "
        "『{ph}』 ᴛᴇʀɪ ᴍᴀᴀ ᴋᴏ ᴄʜᴏᴅᴜ ⃖‹💜›⃗, "
        "『{ph}』 ɴᴇᴡ ɢᴇɴ ᴘɪʟʟ🇦 ⃖‹💜›⃗, "
        "『{ph}』 ᴍᴀᴅᴀʀᴄʜᴏᴅ ᴋᴀ bᴀᴄᴄʜᴀ ⃖‹💜›⃗, "
        "『{ph}』 ʀᴀɴᴅɪ ᴋᴀ pɪʟʟᴀ ⃖‹💜›⃗, "
        "『{ph}』 ʙʜᴏꜱᴀᴅɪᴋᴇ ᴋᴀ aᴜʟᴀᴅ ⃖‹💜›⃗, "
        "『{ph}』 ɢᴀʀɪʙ ᴋᴀ sʜᴀᴋʟ ⃖‹💜›⃗, "
        "『{ph}』 ʙʜɪᴋʜᴀʀɪ sᴀᴀʟᴀ ⃖‹💜›⃗"
    )
]

def create_bot():
    intents = discord.Intents.default()
    intents.message_content = True
    intents.guilds = True
    intents.members = True

    bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

    def has_access(ctx):
        return ctx.author.id in whitelisted_users

    @bot.event
    async def on_ready():
        print(f"Logged in as {bot.user} (ID: {bot.user.id})")

    @bot.check
    async def check_first_time_usage(ctx):
        if not has_access(ctx):
            return True
        if ctx.author.id in whitelisted_users and ctx.author.id != OWNER_ID:
            if ctx.author.id not in first_time_users:
                first_time_users.add(ctx.author.id)
                await ctx.send(f"𝗭𝗘𝗡𝗜𝗧 𝗕𝗔𝗔𝗣 𝗞𝗔 𝗕𝗢𝗧 𝗨𝗦𝗘 𝗞𝗔𝗥𝗘𝗚𝗔 😂 {ctx.author.mention}")
        return True

    # --- UPDATED HELP MENU ---
    @bot.command(name="help")
    async def zenit_menu(ctx):
        if not has_access(ctx): return
        menu_text = (
            "╔══════════════════════════════════════════════════════╗\n"
            "║            👑 ⚡ 𝒁𝑬𝑵𝑰𝑻 𝑩𝑶𝑻 𝐕𝟏 ⚡ 👑             ║\n"
            "║         💀 『 Rule The Chat • No Mercy 』 💀       ║\n"
            "╠══════════════════════════════════════════════════════╣\n"
            "║ 🛠️ GENERAL                                         ║\n"
            "║ 📖 !help                 ➜ Command List              ║\n"
            "║ 📡 !ping                 ➜ Check Latency             ║\n"
            "║ 💚 !status               ➜ Bot Status                ║\n"
            "║ 👥 !showusers            ➜ Authorized Users          ║\n"
            "╠══════════════════════════════════════════════════════╣\n"
            "║ 📢 SPAM TOOLS (Delay: 0.05s)                       ║\n"
            "║ 💬 !spam <user>          ➜ Spam Target               ║\n"
            "║ ⚡ !spam2 <user>         ➜ Spam2 Target              ║\n"
            "║ ✍️ !customspam <text>    ➜ Custom Spam               ║\n"
            "║ 🖼️ !picspam <url>        ➜ Image Spam                ║\n"
            "╠══════════════════════════════════════════════════════╣\n"
            "║ 🚀 FAST SPAM TOOLS (Delay: 0.0001s)                ║\n"
            "║ ⚡ !fastspam <user>      ➜ Fast Spam Target          ║\n"
            "║ ⚡ !fastspam2 <user>     ➜ Fast Spam2 Target         ║\n"
            "║ ✍️ !fastcustomspam <text>➜ Fast Custom Spam          ║\n"
            "║ 🖼️ !fastpicspam <url>    ➜ Fast Image Spam           ║\n"
            "╠══════════════════════════════════════════════════════╣\n"
            "║ 🛑 STOP COMMANDS                                   ║\n"
            "║ 🛑 !stopspam             !stopfastspam               ║\n"
            "║ 🛑 !stopspam2            !stopfastspam2              ║\n"
            "║ 🛑 !stopcustomspam       !stopfastcustomspam         ║\n"
            "║ 🛑 !stoppicspam          !stopfastpicspam            ║\n"
            "╠══════════════════════════════════════════════════════╣\n"
            "║ 👑 OWNER                                           ║\n"
            "║ 🔓 !access @user         ➜ Grant Access              ║\n"
            "║ 🔒 !removeaccess @user   ➜ Revoke Access             ║\n"
            "╠══════════════════════════════════════════════════════╣\n"
            "║          ⚡ 👑 ZENIT • BEYOND LIMITS 👑 ⚡          ║\n"
            "╚══════════════════════════════════════════════════════╝"
        )
        await ctx.send(f"```{menu_text}```")

    # --- NORMAL SPAM (0.05s) ---
    @bot.command(name="spam")
    async def zspam(ctx, *, target: str):
        if not has_access(ctx): return
        active_tasks["spam"] = True
        await ctx.send(f"⚡ Started Spam targeting: `{target}`")
        while active_tasks["spam"]:
            try:
                base_msg = random.choice(BASE_SPAM_MESSAGES)
                final_msg = base_msg.replace("##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏ𝗔𝗞", target)
                await ctx.send(final_msg[:2000])
                await asyncio.sleep(0.05)
            except Exception:
                await asyncio.sleep(0.05)

    @bot.command(name="stopspam")
    async def zstopspam(ctx):
        if not has_access(ctx): return
        active_tasks["spam"] = False
        await ctx.send("🛑 Stopped Spam.")

    # --- FAST SPAM (0.0001s) ---
    @bot.command(name="fastspam")
    async def zfastspam(ctx, *, target: str):
        if not has_access(ctx): return
        active_tasks["fastspam"] = True
        await ctx.send(f"🚀 Started Fast Spam targeting: `{target}`")
        while active_tasks["fastspam"]:
            try:
                base_msg = random.choice(BASE_SPAM_MESSAGES)
                final_msg = base_msg.replace("##𝗗ʀᴀ𝗩ɪ𝗢ɴ#𝗩ɪ𝗗ʜ𝗔ʏ𝗔𝗞", target)
                await ctx.send(final_msg[:2000])
                await asyncio.sleep(0.0001)
            except Exception:
                await asyncio.sleep(0.0001)

    @bot.command(name="stopfastspam")
    async def zstopfastspam(ctx):
        if not has_access(ctx): return
        active_tasks["fastspam"] = False
        await ctx.send("🛑 Stopped Fast Spam.")

    # --- NORMAL SPAM 2 (0.05s) ---
    @bot.command(name="spam2")
    async def zspam2(ctx, *, target: str):
        if not has_access(ctx): return
        active_tasks["spam2"] = True
        await ctx.send(f"⚡ Started Spam2 targeting: `{target}`")
        while active_tasks["spam2"]:
            try:
                template = random.choice(SPAM2_MESSAGES)
                payload = template.replace("{ph}", target)
                await ctx.send(payload[:2000])
                await asyncio.sleep(0.05)
            except Exception:
                await asyncio.sleep(0.05)

    @bot.command(name="stopspam2")
    async def zstopspam2(ctx):
        if not has_access(ctx): return
        active_tasks["spam2"] = False
        await ctx.send("🛑 Stopped Spam2.")

    # --- FAST SPAM 2 (0.0001s) ---
    @bot.command(name="fastspam2")
    async def zfastspam2(ctx, *, target: str):
        if not has_access(ctx): return
        active_tasks["fastspam2"] = True
        await ctx.send(f"🚀 Started Fast Spam2 targeting: `{target}`")
        while active_tasks["fastspam2"]:
            try:
                template = random.choice(SPAM2_MESSAGES)
                payload = template.replace("{ph}", target)
                await ctx.send(payload[:2000])
                await asyncio.sleep(0.0001)
            except Exception:
                await asyncio.sleep(0.0001)

    @bot.command(name="stopfastspam2")
    async def zstopfastspam2(ctx):
        if not has_access(ctx): return
        active_tasks["fastspam2"] = False
        await ctx.send("🛑 Stopped Fast Spam2.")

    # --- CUSTOM SPAM (0.05s) ---
    @bot.command(name="customspam")
    async def zcustomspam(ctx, *, text: str):
        if not has_access(ctx): return
        active_tasks["customspam"] = True
        await ctx.send(f"⚡ Started Custom Spam.")
        while active_tasks["customspam"]:
            try:
                await ctx.send(text)
                await asyncio.sleep(0.05)
            except Exception:
                await asyncio.sleep(0.05)

    @bot.command(name="stopcustomspam")
    async def zstopcustomspam(ctx):
        if not has_access(ctx): return
        active_tasks["customspam"] = False
        await ctx.send("🛑 Stopped Custom Spam.")

    # --- FAST CUSTOM SPAM (0.0001s) ---
    @bot.command(name="fastcustomspam")
    async def zfastcustomspam(ctx, *, text: str):
        if not has_access(ctx): return
        active_tasks["fastcustomspam"] = True
        await ctx.send(f"🚀 Started Fast Custom Spam.")
        while active_tasks["fastcustomspam"]:
            try:
                await ctx.send(text)
                await asyncio.sleep(0.0001)
            except Exception:
                await asyncio.sleep(0.0001)

    @bot.command(name="stopfastcustomspam")
    async def zstopfastcustomspam(ctx):
        if not has_access(ctx): return
        active_tasks["fastcustomspam"] = False
        await ctx.send("🛑 Stopped Fast Custom Spam.")

    # --- PICTURE SPAM (0.05s) ---
    @bot.command(name="picspam")
    async def zpicspam(ctx, url: str):
        if not has_access(ctx): return
        global current_pic_url
        current_pic_url = url
        active_tasks["picspam"] = True
        await ctx.send(f"⚡ Started Picture Spam with URL.")
        while active_tasks["picspam"] and current_pic_url:
            try:
                await ctx.send(current_pic_url)
                await asyncio.sleep(0.05)
            except Exception:
                await asyncio.sleep(0.05)

    @bot.command(name="stoppicspam")
    async def zstoppicspam(ctx):
        if not has_access(ctx): return
        active_tasks["picspam"] = False
        await ctx.send("🛑 Stopped Picture Spam.")

    # --- FAST PICTURE SPAM (0.0001s) ---
    @bot.command(name="fastpicspam")
    async def zfastpicspam(ctx, url: str):
        if not has_access(ctx): return
        global current_fast_pic_url
        current_fast_pic_url = url
        active_tasks["fastpicspam"] = True
        await ctx.send(f"🚀 Started Fast Picture Spam with URL.")
        while active_tasks["fastpicspam"] and current_fast_pic_url:
            try:
                await ctx.send(current_fast_pic_url)
                await asyncio.sleep(0.0001)
            except Exception:
                await asyncio.sleep(0.0001)

    @bot.command(name="stopfastpicspam")
    async def zstopfastpicspam(ctx):
        if not has_access(ctx): return
        active_tasks["fastpicspam"] = False
        await ctx.send("🛑 Stopped Fast Picture Spam.")

    # --- UTILITY COMMANDS ---
    @bot.command(name="ping")
    async def zping(ctx):
        if not has_access(ctx): return
        await ctx.send(f"Pong! 🏓 Latency: {round(bot.latency * 1000)}ms")

    @bot.command(name="status")
    async def zstatus(ctx):
        if not has_access(ctx): return
        active_count = sum(1 for k, v in active_tasks.items() if v)
        await ctx.send(f"⚡ **ZENIT Status**: Active Tasks: {active_count} | Latency: {round(bot.latency * 1000)}ms")

    @bot.command(name="showusers")
    async def zshowusers(ctx):
        if not has_access(ctx): return
        users_list = ", ".join([str(uid) for uid in whitelisted_users])
        await ctx.send(f"🔐 **Authorized Users ID:** {users_list}")

    # --- ACCESS MANAGEMENT ---
    @bot.command(name="access")
    @commands.check(lambda ctx: ctx.author.id == OWNER_ID)
    async def zaccess(ctx, member: discord.Member):
        whitelisted_users.add(member.id)
        await ctx.send(f"𝗦𝗛𝗥𝗜 𝗭𝗘𝗡𝗜𝗧 𝗗𝗔𝗗𝗗𝗬 𝗡𝗘 𝗔𝗣𝗡𝗘 𝗕𝗘𝗧𝗘 {member.mention} 𝗞𝗢 𝗔𝗖𝗖𝗘𝗦𝗦 𝗗𝗘𝗗𝗜𝗬𝗔 😂")

    @bot.command(name="removeaccess")
    @commands.check(lambda ctx: ctx.author.id == OWNER_ID)
    async def removeaccess(ctx, member: discord.Member):
        if member.id == OWNER_ID:
            await ctx.send("❌ You cannot remove the main owner!")
            return
        whitelisted_users.discard(member.id)
        first_time_users.discard(member.id)
        await ctx.reply(f"𝗔𝗨𝗥 𝗞𝗔𝗥 𝗕𝗔𝗞𝗖𝗛𝗢𝗗𝗜 🤡 {member.mention}")

    return bot

# --- MULTI-TOKEN RUNNER ---
TOKENS = [
  #  "",
    # Yahan aur bhi tokens daal sakta hai comma laga kar
]

async def main():
    bots = [create_bot() for _ in TOKENS]
    await asyncio.gather(*(bot.start(token) for bot, token in zip(bots, TOKENS)))

if __name__ == "__main__":
    asyncio.run(main())Zenit-bot
