# مكتبة mqtt_house للغة APL

مكتبة mqtt_house للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mqtt_house`.

## التثبيت

```
عمار مكتبة تحميل mqtt_house
```

أو من داخل مشروعك:

```apl
استورد mqtt_house
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mqtt_house`، فلازم تكون متسطبة:

```
pip install mqtt-house
```

## الكلمات اللي بتضيفها

**85 عنصراً عربياً** (الدوال: 85، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مقت_هاوس_سيتينجس_MQTT_موديل` | `mqtt_house.settings.MQTTModel` | دالة |
| `مقت_هاوس_سيتينجس_إعداد_موديل` | `mqtt_house.settings.ConfigModel` | دالة |
| `مقت_هاوس_سيتينجس_ديفيك_موديل` | `mqtt_house.settings.DeviceModel` | دالة |
| `مقت_هاوس_سيتينجس_وي_في_موديل` | `mqtt_house.settings.WiFiModel` | دالة |
| `مقت_هاوس_سيتينجس_ينتيتي_موديل` | `mqtt_house.settings.EntityModel` | دالة |
| `مقت_هاوس_كلي_ديفيك_ريسيت` | `mqtt_house.cli.device.reset` | دالة |
| `مقت_هاوس_كلي_ديفيك_فيرسيون` | `mqtt_house.cli.device.version` | دالة |
| `مقت_هاوس_كلي_ديفيك_وتا_حدّث` | `mqtt_house.cli.device.ota_update` | دالة |
| `مقت_هاوس_كلي_ديفيك_ينستال` | `mqtt_house.cli.device.install` | دالة |
| `مقت_هاوس_كلي_فيرسيون` | `mqtt_house.cli.version` | دالة |
| `مقت_هاوس_كلي_كونيكتيد_بوردس` | `mqtt_house.cli.connected_boards` | دالة |
| `مقت_هاوس_ليب_وتا_OTA_خطأ` | `mqtt_house.lib.ota.OTAError` | دالة |
| `مقت_هاوس_ليب_وتا_بريبار_حدّث` | `mqtt_house.lib.ota.prepare_update` | دالة |
| `مقت_هاوس_ليب_وتا_بريبار_ديفيك` | `mqtt_house.lib.ota.prepare_device` | دالة |
| `مقت_هاوس_ليب_وتا_جلب_ديفيك_فيرسيون` | `mqtt_house.lib.ota.get_device_version` | دالة |
| `مقت_هاوس_ليب_وتا_جلب_ديفيك_هوست` | `mqtt_house.lib.ota.get_device_host` | دالة |
| `مقت_هاوس_ليب_وتا_ريسيت` | `mqtt_house.lib.ota.reset` | دالة |
| `مقت_هاوس_ليب_وتا_كوميت_حدّث` | `mqtt_house.lib.ota.commit_update` | دالة |
| `مقت_هاوس_ليب_وتا_مينيميس_ملف` | `mqtt_house.lib.ota.minimise_file` | دالة |
| `مقت_هاوس_ليب_وتا_وبلود_فيليس` | `mqtt_house.lib.ota.upload_files` | دالة |
| `مقت_هاوس_ليب_وتا_وبلود_ملف` | `mqtt_house.lib.ota.upload_file` | دالة |
| `مقت_هاوس_ليب_ينستال_جلب_بوردس` | `mqtt_house.lib.install.get_boards` | دالة |
| `مقت_هاوس_ليب_ينستال_ينستال` | `mqtt_house.lib.install.install` | دالة |
| `مقت_هاوس_ميكرو_مقت_هاوس_وتيل_سلوجيفي` | `mqtt_house.micro.mqtt_house.util.slugify` | دالة |
| `مقت_هاوس_ميكرو_مقت_هاوس_ينتيتي_أساس_ينتيتي` | `mqtt_house.micro.mqtt_house.entity.base.Entity` | دالة |
| `مقت_هاوس_ميكرو_مقت_هاوس_ينتيتي_أساس_ينتيتي_بوبليش_إعداد` | `mqtt_house.micro.mqtt_house.entity.base.Entity.publish_config` | دالة |
| `مقت_هاوس_ميكرو_مقت_هاوس_ينتيتي_أساس_ينتيتي_بوبليش_حالة` | `mqtt_house.micro.mqtt_house.entity.base.Entity.publish_state` | دالة |
| `مقت_هاوس_ميكرو_مقت_هاوس_ينتيتي_أساس_ينتيتي_ديسكوفير` | `mqtt_house.micro.mqtt_house.entity.base.Entity.discover` | دالة |
| `مقت_هاوس_ميكرو_مقت_هاوس_ينتيتي_أساس_ينتيتي_سوبسكريب` | `mqtt_house.micro.mqtt_house.entity.base.Entity.subscribe` | دالة |
| `مقت_هاوس_ميكرو_مقت_هاوس_ينتيتي_أساس_ينتيتي_مقت_توبيك` | `mqtt_house.micro.mqtt_house.entity.base.Entity.mqtt_topic` | دالة |
| `مقت_هاوس_ميكرو_مقت_هاوس_ينتيتي_أساس_ينتيتي_ميساج` | `mqtt_house.micro.mqtt_house.entity.base.Entity.message` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_HTTP_استثناء` | `mqtt_house.micro.microdot.HTTPException` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_URL_باتيرن` | `mqtt_house.micro.microdot.URLPattern` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_URL_باتيرن_طابق` | `mqtt_house.micro.microdot.URLPattern.match` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_اسينك_بايتات_IO` | `mqtt_house.micro.microdot.AsyncBytesIO` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_اسينك_بايتات_IO_اقرأ` | `mqtt_house.micro.microdot.AsyncBytesIO.read` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_اسينك_بايتات_IO_اكلوس` | `mqtt_house.micro.microdot.AsyncBytesIO.aclose` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_اسينك_بايتات_IO_اوريت` | `mqtt_house.micro.microdot.AsyncBytesIO.awrite` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_اسينك_بايتات_IO_ريدلين` | `mqtt_house.micro.microdot.AsyncBytesIO.readline` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_اسينك_بايتات_IO_ريدونتيل` | `mqtt_house.micro.microdot.AsyncBytesIO.readuntil` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_اسينك_بايتات_IO_ريديكساكتلي` | `mqtt_house.micro.microdot.AsyncBytesIO.readexactly` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_برينت_استثناء` | `mqtt_house.micro.microdot.print_exception` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ريسبونس` | `mqtt_house.micro.microdot.Response` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ريسبونس_احذف_كوكي` | `mqtt_house.micro.microdot.Response.delete_cookie` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ريسبونس_اكتب` | `mqtt_house.micro.microdot.Response.write` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ريسبونس_بودي_تكرار` | `mqtt_house.micro.microdot.Response.body_iter` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ريسبونس_ريديريكت` | `mqtt_house.micro.microdot.Response.redirect` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ريسبونس_سيند_ملف` | `mqtt_house.micro.microdot.Response.send_file` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ريسبونس_ضبط_كوكي` | `mqtt_house.micro.microdot.Response.set_cookie` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ريسبونس_كومبليت` | `mqtt_house.micro.microdot.Response.complete` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ريكويست` | `mqtt_house.micro.microdot.Request` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ريكويست_إنشاء` | `mqtt_house.micro.microdot.Request.create` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ريكويست_بعد_ريكويست` | `mqtt_house.micro.microdot.Request.after_request` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_مرو` | `mqtt_house.micro.microdot.mro` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_مولتي_قاموس` | `mqtt_house.micro.microdot.MultiDict` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_مولتي_قاموس_جلب` | `mqtt_house.micro.microdot.MultiDict.get` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_مولتي_قاموس_جيتليست` | `mqtt_house.micro.microdot.MultiDict.getlist` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت` | `mqtt_house.micro.microdot.Microdot` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_ابورت` | `mqtt_house.micro.microdot.Microdot.abort` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_احذف` | `mqtt_house.micro.microdot.Microdot.delete` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_افتراضي_خيارات_هاندلير` | `mqtt_house.micro.microdot.Microdot.default_options_handler` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_باتش` | `mqtt_house.micro.microdot.Microdot.patch` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_بدء_سيرفير` | `mqtt_house.micro.microdot.Microdot.start_server` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_بعد_خطأ_ريكويست` | `mqtt_house.micro.microdot.Microdot.after_error_request` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_بعد_ريكويست` | `mqtt_house.micro.microdot.Microdot.after_request` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_بوت` | `mqtt_house.micro.microdot.Microdot.put` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_بوست` | `mqtt_house.micro.microdot.Microdot.post` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_جد_راوت` | `mqtt_house.micro.microdot.Microdot.find_route` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_جلب` | `mqtt_house.micro.microdot.Microdot.get` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_ديسباتش_ريكويست` | `mqtt_house.micro.microdot.Microdot.dispatch_request` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_راوت` | `mqtt_house.micro.microdot.Microdot.route` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_شغّل` | `mqtt_house.micro.microdot.Microdot.run` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_شوتدون` | `mqtt_house.micro.microdot.Microdot.shutdown` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_قبل_ريكويست` | `mqtt_house.micro.microdot.Microdot.before_request` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_ماونت` | `mqtt_house.micro.microdot.Microdot.mount` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_هاندل_ريكويست` | `mqtt_house.micro.microdot.Microdot.handle_request` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ميكرودوت_يرورهاندلير` | `mqtt_house.micro.microdot.Microdot.errorhandler` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_نو_كاس_قاموس` | `mqtt_house.micro.microdot.NoCaseDict` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_نو_كاس_قاموس_جلب` | `mqtt_house.micro.microdot.NoCaseDict.get` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_نو_كاس_قاموس_حدّث` | `mqtt_house.micro.microdot.NoCaseDict.update` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ورلديكود_بايتات` | `mqtt_house.micro.microdot.urldecode_bytes` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ورلديكود_نص` | `mqtt_house.micro.microdot.urldecode_str` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ورلينكود` | `mqtt_house.micro.microdot.urlencode` | دالة |
| `مقت_هاوس_ميكرو_ميكرودوت_ينفوك_هاندلير` | `mqtt_house.micro.microdot.invoke_handler` | دالة |
| `مقت_هاوس_وتيل_سلوجيفي` | `mqtt_house.util.slugify` | دالة |
