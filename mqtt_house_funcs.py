"""مولّد تلقائياً — مكتبة mqtt_house لـ APL.

مكتبة mqtt_house للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mqtt_house، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MQTT_HOUSE_FUNCS = {
    "مقت_هاوس_سيتينجس_MQTT_موديل": "mqtt_house.settings.MQTTModel",
    "مقت_هاوس_سيتينجس_إعداد_موديل": "mqtt_house.settings.ConfigModel",
    "مقت_هاوس_سيتينجس_ديفيك_موديل": "mqtt_house.settings.DeviceModel",
    "مقت_هاوس_سيتينجس_وي_في_موديل": "mqtt_house.settings.WiFiModel",
    "مقت_هاوس_سيتينجس_ينتيتي_موديل": "mqtt_house.settings.EntityModel",
    "مقت_هاوس_كلي_ديفيك_ريسيت": "mqtt_house.cli.device.reset",
    "مقت_هاوس_كلي_ديفيك_فيرسيون": "mqtt_house.cli.device.version",
    "مقت_هاوس_كلي_ديفيك_وتا_حدّث": "mqtt_house.cli.device.ota_update",
    "مقت_هاوس_كلي_ديفيك_ينستال": "mqtt_house.cli.device.install",
    "مقت_هاوس_كلي_فيرسيون": "mqtt_house.cli.version",
    "مقت_هاوس_كلي_كونيكتيد_بوردس": "mqtt_house.cli.connected_boards",
    "مقت_هاوس_ليب_وتا_OTA_خطأ": "mqtt_house.lib.ota.OTAError",
    "مقت_هاوس_ليب_وتا_بريبار_حدّث": "mqtt_house.lib.ota.prepare_update",
    "مقت_هاوس_ليب_وتا_بريبار_ديفيك": "mqtt_house.lib.ota.prepare_device",
    "مقت_هاوس_ليب_وتا_جلب_ديفيك_فيرسيون": "mqtt_house.lib.ota.get_device_version",
    "مقت_هاوس_ليب_وتا_جلب_ديفيك_هوست": "mqtt_house.lib.ota.get_device_host",
    "مقت_هاوس_ليب_وتا_ريسيت": "mqtt_house.lib.ota.reset",
    "مقت_هاوس_ليب_وتا_كوميت_حدّث": "mqtt_house.lib.ota.commit_update",
    "مقت_هاوس_ليب_وتا_مينيميس_ملف": "mqtt_house.lib.ota.minimise_file",
    "مقت_هاوس_ليب_وتا_وبلود_فيليس": "mqtt_house.lib.ota.upload_files",
    "مقت_هاوس_ليب_وتا_وبلود_ملف": "mqtt_house.lib.ota.upload_file",
    "مقت_هاوس_ليب_ينستال_جلب_بوردس": "mqtt_house.lib.install.get_boards",
    "مقت_هاوس_ليب_ينستال_ينستال": "mqtt_house.lib.install.install",
    "مقت_هاوس_ميكرو_مقت_هاوس_وتيل_سلوجيفي": "mqtt_house.micro.mqtt_house.util.slugify",
    "مقت_هاوس_ميكرو_مقت_هاوس_ينتيتي_أساس_ينتيتي": "mqtt_house.micro.mqtt_house.entity.base.Entity",
    "مقت_هاوس_ميكرو_مقت_هاوس_ينتيتي_أساس_ينتيتي_بوبليش_إعداد": "mqtt_house.micro.mqtt_house.entity.base.Entity.publish_config",
    "مقت_هاوس_ميكرو_مقت_هاوس_ينتيتي_أساس_ينتيتي_بوبليش_حالة": "mqtt_house.micro.mqtt_house.entity.base.Entity.publish_state",
    "مقت_هاوس_ميكرو_مقت_هاوس_ينتيتي_أساس_ينتيتي_ديسكوفير": "mqtt_house.micro.mqtt_house.entity.base.Entity.discover",
    "مقت_هاوس_ميكرو_مقت_هاوس_ينتيتي_أساس_ينتيتي_سوبسكريب": "mqtt_house.micro.mqtt_house.entity.base.Entity.subscribe",
    "مقت_هاوس_ميكرو_مقت_هاوس_ينتيتي_أساس_ينتيتي_مقت_توبيك": "mqtt_house.micro.mqtt_house.entity.base.Entity.mqtt_topic",
    "مقت_هاوس_ميكرو_مقت_هاوس_ينتيتي_أساس_ينتيتي_ميساج": "mqtt_house.micro.mqtt_house.entity.base.Entity.message",
    "مقت_هاوس_ميكرو_ميكرودوت_HTTP_استثناء": "mqtt_house.micro.microdot.HTTPException",
    "مقت_هاوس_ميكرو_ميكرودوت_URL_باتيرن": "mqtt_house.micro.microdot.URLPattern",
    "مقت_هاوس_ميكرو_ميكرودوت_URL_باتيرن_طابق": "mqtt_house.micro.microdot.URLPattern.match",
    "مقت_هاوس_ميكرو_ميكرودوت_اسينك_بايتات_IO": "mqtt_house.micro.microdot.AsyncBytesIO",
    "مقت_هاوس_ميكرو_ميكرودوت_اسينك_بايتات_IO_اقرأ": "mqtt_house.micro.microdot.AsyncBytesIO.read",
    "مقت_هاوس_ميكرو_ميكرودوت_اسينك_بايتات_IO_اكلوس": "mqtt_house.micro.microdot.AsyncBytesIO.aclose",
    "مقت_هاوس_ميكرو_ميكرودوت_اسينك_بايتات_IO_اوريت": "mqtt_house.micro.microdot.AsyncBytesIO.awrite",
    "مقت_هاوس_ميكرو_ميكرودوت_اسينك_بايتات_IO_ريدلين": "mqtt_house.micro.microdot.AsyncBytesIO.readline",
    "مقت_هاوس_ميكرو_ميكرودوت_اسينك_بايتات_IO_ريدونتيل": "mqtt_house.micro.microdot.AsyncBytesIO.readuntil",
    "مقت_هاوس_ميكرو_ميكرودوت_اسينك_بايتات_IO_ريديكساكتلي": "mqtt_house.micro.microdot.AsyncBytesIO.readexactly",
    "مقت_هاوس_ميكرو_ميكرودوت_برينت_استثناء": "mqtt_house.micro.microdot.print_exception",
    "مقت_هاوس_ميكرو_ميكرودوت_ريسبونس": "mqtt_house.micro.microdot.Response",
    "مقت_هاوس_ميكرو_ميكرودوت_ريسبونس_احذف_كوكي": "mqtt_house.micro.microdot.Response.delete_cookie",
    "مقت_هاوس_ميكرو_ميكرودوت_ريسبونس_اكتب": "mqtt_house.micro.microdot.Response.write",
    "مقت_هاوس_ميكرو_ميكرودوت_ريسبونس_بودي_تكرار": "mqtt_house.micro.microdot.Response.body_iter",
    "مقت_هاوس_ميكرو_ميكرودوت_ريسبونس_ريديريكت": "mqtt_house.micro.microdot.Response.redirect",
    "مقت_هاوس_ميكرو_ميكرودوت_ريسبونس_سيند_ملف": "mqtt_house.micro.microdot.Response.send_file",
    "مقت_هاوس_ميكرو_ميكرودوت_ريسبونس_ضبط_كوكي": "mqtt_house.micro.microdot.Response.set_cookie",
    "مقت_هاوس_ميكرو_ميكرودوت_ريسبونس_كومبليت": "mqtt_house.micro.microdot.Response.complete",
    "مقت_هاوس_ميكرو_ميكرودوت_ريكويست": "mqtt_house.micro.microdot.Request",
    "مقت_هاوس_ميكرو_ميكرودوت_ريكويست_إنشاء": "mqtt_house.micro.microdot.Request.create",
    "مقت_هاوس_ميكرو_ميكرودوت_ريكويست_بعد_ريكويست": "mqtt_house.micro.microdot.Request.after_request",
    "مقت_هاوس_ميكرو_ميكرودوت_مرو": "mqtt_house.micro.microdot.mro",
    "مقت_هاوس_ميكرو_ميكرودوت_مولتي_قاموس": "mqtt_house.micro.microdot.MultiDict",
    "مقت_هاوس_ميكرو_ميكرودوت_مولتي_قاموس_جلب": "mqtt_house.micro.microdot.MultiDict.get",
    "مقت_هاوس_ميكرو_ميكرودوت_مولتي_قاموس_جيتليست": "mqtt_house.micro.microdot.MultiDict.getlist",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت": "mqtt_house.micro.microdot.Microdot",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_ابورت": "mqtt_house.micro.microdot.Microdot.abort",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_احذف": "mqtt_house.micro.microdot.Microdot.delete",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_افتراضي_خيارات_هاندلير": "mqtt_house.micro.microdot.Microdot.default_options_handler",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_باتش": "mqtt_house.micro.microdot.Microdot.patch",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_بدء_سيرفير": "mqtt_house.micro.microdot.Microdot.start_server",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_بعد_خطأ_ريكويست": "mqtt_house.micro.microdot.Microdot.after_error_request",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_بعد_ريكويست": "mqtt_house.micro.microdot.Microdot.after_request",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_بوت": "mqtt_house.micro.microdot.Microdot.put",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_بوست": "mqtt_house.micro.microdot.Microdot.post",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_جد_راوت": "mqtt_house.micro.microdot.Microdot.find_route",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_جلب": "mqtt_house.micro.microdot.Microdot.get",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_ديسباتش_ريكويست": "mqtt_house.micro.microdot.Microdot.dispatch_request",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_راوت": "mqtt_house.micro.microdot.Microdot.route",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_شغّل": "mqtt_house.micro.microdot.Microdot.run",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_شوتدون": "mqtt_house.micro.microdot.Microdot.shutdown",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_قبل_ريكويست": "mqtt_house.micro.microdot.Microdot.before_request",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_ماونت": "mqtt_house.micro.microdot.Microdot.mount",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_هاندل_ريكويست": "mqtt_house.micro.microdot.Microdot.handle_request",
    "مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_يرورهاندلير": "mqtt_house.micro.microdot.Microdot.errorhandler",
    "مقت_هاوس_ميكرو_ميكرودوت_نو_كاس_قاموس": "mqtt_house.micro.microdot.NoCaseDict",
    "مقت_هاوس_ميكرو_ميكرودوت_نو_كاس_قاموس_جلب": "mqtt_house.micro.microdot.NoCaseDict.get",
    "مقت_هاوس_ميكرو_ميكرودوت_نو_كاس_قاموس_حدّث": "mqtt_house.micro.microdot.NoCaseDict.update",
    "مقت_هاوس_ميكرو_ميكرودوت_ورلديكود_بايتات": "mqtt_house.micro.microdot.urldecode_bytes",
    "مقت_هاوس_ميكرو_ميكرودوت_ورلديكود_نص": "mqtt_house.micro.microdot.urldecode_str",
    "مقت_هاوس_ميكرو_ميكرودوت_ورلينكود": "mqtt_house.micro.microdot.urlencode",
    "مقت_هاوس_ميكرو_ميكرودوت_ينفوك_هاندلير": "mqtt_house.micro.microdot.invoke_handler",
    "مقت_هاوس_وتيل_سلوجيفي": "mqtt_house.util.slugify",
}

MQTT_HOUSE_CONSTS = {
}

IMPORT_MODULES = ['mqtt_house', 'mqtt_house.cli', 'mqtt_house.cli.device', 'mqtt_house.lib.install', 'mqtt_house.lib.ota', 'mqtt_house.micro.microdot', 'mqtt_house.micro.mqtt_house.entity.base', 'mqtt_house.micro.mqtt_house.util', 'mqtt_house.settings', 'mqtt_house.util']
IMPORT_CHECK = r"(?<![\w.])(?:mqtt_house)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MQTT_HOUSE_HELP = [
    "# mqtt_house - مكتبة mqtt_house للغة APL",
]

_MQTT_HOUSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mqtt_house_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MQTT_HOUSE_CONSTS:
        return MQTT_HOUSE_CONSTS[word]
    if word in MQTT_HOUSE_FUNCS:
        return MQTT_HOUSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MQTT_HOUSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MQTT_HOUSE_TOKEN.sub(_mqtt_house_replace, text)
