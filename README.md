Last updated: 2026-12-05

# مكتبة pyodide_py للغة APL

مكتبة pyodide للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyodide`.

## التثبيت

```
عمار مكتبة تحميل pyodide_py
```

أو من داخل مشروعك:

```apl
استورد pyodide
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyodide`، فلازم تكون متسطبة:

```
pip install pyodide-py
```

## الكلمات اللي بتضيفها

**155 عنصراً عربياً** (الدوال: 147، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيوديد_في_إلى_جس` | `pyodide.ffi.to_js` | دالة |
| `بيوديد_في_إنشاء_بروكسي` | `pyodide.ffi.create_proxy` | دالة |
| `بيوديد_في_إنشاء_ونك_كالابل` | `pyodide.ffi.create_once_callable` | دالة |
| `بيوديد_في_جس_اري` | `pyodide.ffi.JsArray` | دالة |
| `بيوديد_في_جس_اري_أدرج` | `pyodide.ffi.JsArray.insert` | دالة |
| `بيوديد_في_جس_اري_ألحق` | `pyodide.ffi.JsArray.append` | دالة |
| `بيوديد_في_جس_اري_إلى_بي` | `pyodide.ffi.JsArray.to_py` | دالة |
| `بيوديد_في_جس_اري_احذف` | `pyodide.ffi.JsArray.remove` | دالة |
| `بيوديد_في_جس_اري_اسحب` | `pyodide.ffi.JsArray.pop` | دالة |
| `بيوديد_في_جس_اري_اعكس` | `pyodide.ffi.JsArray.reverse` | دالة |
| `بيوديد_في_جس_اري_بوش` | `pyodide.ffi.JsArray.push` | دالة |
| `بيوديد_في_جس_اري_عدد` | `pyodide.ffi.JsArray.count` | دالة |
| `بيوديد_في_جس_اري_فهرس` | `pyodide.ffi.JsArray.index` | دالة |
| `بيوديد_في_جس_اري_مدّد` | `pyodide.ffi.JsArray.extend` | دالة |
| `بيوديد_في_جس_استثناء` | `pyodide.ffi.JsException` | دالة |
| `بيوديد_في_جس_استثناء_جديد` | `pyodide.ffi.JsException.new` | دالة |
| `بيوديد_في_جس_اسينك_جينيراتور` | `pyodide.ffi.JsAsyncGenerator` | دالة |
| `بيوديد_في_جس_اسينك_جينيراتور_اثرو` | `pyodide.ffi.JsAsyncGenerator.athrow` | دالة |
| `بيوديد_في_جس_اسينك_جينيراتور_اسيند` | `pyodide.ffi.JsAsyncGenerator.asend` | دالة |
| `بيوديد_في_جس_اسينك_جينيراتور_اكلوس` | `pyodide.ffi.JsAsyncGenerator.aclose` | دالة |
| `بيوديد_في_جس_اسينك_مكرر` | `pyodide.ffi.JsAsyncIterator` | دالة |
| `بيوديد_في_جس_اسينك_يتيرابل` | `pyodide.ffi.JsAsyncIterable` | دالة |
| `بيوديد_في_جس_بروكسي` | `pyodide.ffi.JsProxy` | دالة |
| `بيوديد_في_جس_بروكسي_إلى_بي` | `pyodide.ffi.JsProxy.to_py` | دالة |
| `بيوديد_في_جس_بروكسي_اس_وبجيكت_طبّق` | `pyodide.ffi.JsProxy.as_object_map` | دالة |
| `بيوديد_في_جس_بروكسي_جديد` | `pyodide.ffi.JsProxy.new` | دالة |
| `بيوديد_في_جس_بروكسي_وبجيكت_قيم` | `pyodide.ffi.JsProxy.object_values` | دالة |
| `بيوديد_في_جس_بروكسي_وبجيكت_مفاتيح` | `pyodide.ffi.JsProxy.object_keys` | دالة |
| `بيوديد_في_جس_بروكسي_وبجيكت_ينتريس` | `pyodide.ffi.JsProxy.object_entries` | دالة |
| `بيوديد_في_جس_بروميس` | `pyodide.ffi.JsPromise` | دالة |
| `بيوديد_في_جس_بروميس_ثين` | `pyodide.ffi.JsPromise.then` | دالة |
| `بيوديد_في_جس_بروميس_فينالي` | `pyodide.ffi.JsPromise.finally_` | دالة |
| `بيوديد_في_جس_بروميس_كاتش` | `pyodide.ffi.JsPromise.catch` | دالة |
| `بيوديد_في_جس_بوفير` | `pyodide.ffi.JsBuffer` | دالة |
| `بيوديد_في_جس_بوفير_إلى_بايتات` | `pyodide.ffi.JsBuffer.to_bytes` | دالة |
| `بيوديد_في_جس_بوفير_إلى_ملف` | `pyodide.ffi.JsBuffer.to_file` | دالة |
| `بيوديد_في_جس_بوفير_إلى_ميموريفيو` | `pyodide.ffi.JsBuffer.to_memoryview` | دالة |
| `بيوديد_في_جس_بوفير_إلى_نص` | `pyodide.ffi.JsBuffer.to_string` | دالة |
| `بيوديد_في_جس_بوفير_اسيجن` | `pyodide.ffi.JsBuffer.assign` | دالة |
| `بيوديد_في_جس_بوفير_اسيجن_إلى` | `pyodide.ffi.JsBuffer.assign_to` | دالة |
| `بيوديد_في_جس_بوفير_فروم_ملف` | `pyodide.ffi.JsBuffer.from_file` | دالة |
| `بيوديد_في_جس_تيبيد_اري` | `pyodide.ffi.JsTypedArray` | دالة |
| `بيوديد_في_جس_تيبيد_اري_سوباري` | `pyodide.ffi.JsTypedArray.subarray` | دالة |
| `بيوديد_في_جس_جينيراتور` | `pyodide.ffi.JsGenerator` | دالة |
| `بيوديد_في_جس_جينيراتور_أغلق` | `pyodide.ffi.JsGenerator.close` | دالة |
| `بيوديد_في_جس_جينيراتور_ثرو` | `pyodide.ffi.JsGenerator.throw` | دالة |
| `بيوديد_في_جس_جينيراتور_سيند` | `pyodide.ffi.JsGenerator.send` | دالة |
| `بيوديد_في_جس_داوبل_بروكسي` | `pyodide.ffi.JsDoubleProxy` | دالة |
| `بيوديد_في_جس_داوبل_بروكسي_ديستروي` | `pyodide.ffi.JsDoubleProxy.destroy` | دالة |
| `بيوديد_في_جس_داوبل_بروكسي_ونوراب` | `pyodide.ffi.JsDoubleProxy.unwrap` | دالة |
| `بيوديد_في_جس_دوم_يليمينت` | `pyodide.ffi.JsDomElement` | دالة |
| `بيوديد_في_جس_دوم_يليمينت_أضف_يفينت_ليستينير` | `pyodide.ffi.JsDomElement.addEventListener` | دالة |
| `بيوديد_في_جس_دوم_يليمينت_ألحق_تشيلد` | `pyodide.ffi.JsDomElement.appendChild` | دالة |
| `بيوديد_في_جس_دوم_يليمينت_احذف_يفينت_ليستينير` | `pyodide.ffi.JsDomElement.removeEventListener` | دالة |
| `بيوديد_في_جس_طبّق` | `pyodide.ffi.JsMap` | دالة |
| `بيوديد_في_جس_طبّق_جلب` | `pyodide.ffi.JsMap.get` | دالة |
| `بيوديد_في_جس_طبّق_عناصر` | `pyodide.ffi.JsMap.items` | دالة |
| `بيوديد_في_جس_طبّق_قيم` | `pyodide.ffi.JsMap.values` | دالة |
| `بيوديد_في_جس_طبّق_مفاتيح` | `pyodide.ffi.JsMap.keys` | دالة |
| `بيوديد_في_جس_فيتش_ريسبونس` | `pyodide.ffi.JsFetchResponse` | دالة |
| `بيوديد_في_جس_فيتش_ريسبونس_اري_بوفير` | `pyodide.ffi.JsFetchResponse.arrayBuffer` | دالة |
| `بيوديد_في_جس_فيتش_ريسبونس_جسون` | `pyodide.ffi.JsFetchResponse.json` | دالة |
| `بيوديد_في_جس_فيتش_ريسبونس_كلون` | `pyodide.ffi.JsFetchResponse.clone` | دالة |
| `بيوديد_في_جس_فيتش_ريسبونس_نص` | `pyodide.ffi.JsFetchResponse.text` | دالة |
| `بيوديد_في_جس_كالابل` | `pyodide.ffi.JsCallable` | دالة |
| `بيوديد_في_جس_مكرر` | `pyodide.ffi.JsIterator` | دالة |
| `بيوديد_في_جس_موتابل_طبّق` | `pyodide.ffi.JsMutableMap` | دالة |
| `بيوديد_في_جس_موتابل_طبّق_اسحب` | `pyodide.ffi.JsMutableMap.pop` | دالة |
| `بيوديد_في_جس_موتابل_طبّق_اسحب_عنصراً` | `pyodide.ffi.JsMutableMap.popitem` | دالة |
| `بيوديد_في_جس_موتابل_طبّق_امسح` | `pyodide.ffi.JsMutableMap.clear` | دالة |
| `بيوديد_في_جس_موتابل_طبّق_حدّث` | `pyodide.ffi.JsMutableMap.update` | دالة |
| `بيوديد_في_جس_موتابل_طبّق_ضبط_افتراضي` | `pyodide.ffi.JsMutableMap.setdefault` | دالة |
| `بيوديد_في_جس_يتيرابل` | `pyodide.ffi.JsIterable` | دالة |
| `بيوديد_في_ديستروي_بروكسيس` | `pyodide.ffi.destroy_proxies` | دالة |
| `بيوديد_في_كونفيرسيون_خطأ` | `pyodide.ffi.ConversionError` | دالة |
| `بيوديد_في_ورابيرس_DUMMY_ديسترويابل` | `pyodide.ffi.wrappers.DUMMY_DESTROYABLE` | دالة |
| `بيوديد_في_ورابيرس_DUMMY_ديسترويابل_ديستروي` | `pyodide.ffi.wrappers.DUMMY_DESTROYABLE.destroy` | دالة |
| `بيوديد_في_ورابيرس_أضف_يفينت_ليستينير` | `pyodide.ffi.wrappers.add_event_listener` | دالة |
| `بيوديد_في_ورابيرس_احذف_يفينت_ليستينير` | `pyodide.ffi.wrappers.remove_event_listener` | دالة |
| `بيوديد_في_ورابيرس_امسح_مهلة` | `pyodide.ffi.wrappers.clear_timeout` | دالة |
| `بيوديد_في_ورابيرس_امسح_ينتيرفال` | `pyodide.ffi.wrappers.clear_interval` | دالة |
| `بيوديد_في_ورابيرس_ديسترويابل` | `pyodide.ffi.wrappers.Destroyable` | دالة |
| `بيوديد_في_ورابيرس_ديسترويابل_ديستروي` | `pyodide.ffi.wrappers.Destroyable.destroy` | دالة |
| `بيوديد_في_ورابيرس_ضبط_مهلة` | `pyodide.ffi.wrappers.set_timeout` | دالة |
| `بيوديد_في_ورابيرس_ضبط_ينتيرفال` | `pyodide.ffi.wrappers.set_interval` | دالة |
| `بيوديد_في_ينتيرنال_خطأ` | `pyodide.ffi.InternalError` | دالة |
| `بيوديد_كود_شغّل_جس` | `pyodide.code.run_js` | دالة |
| `بيوديد_كونسول_بيوديد_كونسول` | `pyodide.console.PyodideConsole` | دالة |
| `بيوديد_كونسول_بيوديد_كونسول_رونكود` | `pyodide.console.PyodideConsole.runcode` | دالة |
| `بيوديد_كونسول_ريبر_شورتين` | `pyodide.console.repr_shorten` | دالة |
| `بيوديد_كونسول_ريديريكت_ستدين` | `pyodide.console.redirect_stdin` | دالة |
| `بيوديد_كونسول_شورتين` | `pyodide.console.shorten` | دالة |
| `بيوديد_كونسول_كونسول` | `pyodide.console.Console` | دالة |
| `بيوديد_كونسول_كونسول_بوش` | `pyodide.console.Console.push` | دالة |
| `بيوديد_كونسول_كونسول_بيرسيستينت_ريديريكت_ستريمس` | `pyodide.console.Console.persistent_redirect_streams` | دالة |
| `بيوديد_كونسول_كونسول_بيرسيستينت_ريستور_ستريمس` | `pyodide.console.Console.persistent_restore_streams` | دالة |
| `بيوديد_كونسول_كونسول_رونساورك` | `pyodide.console.Console.runsource` | دالة |
| `بيوديد_كونسول_كونسول_رونكود` | `pyodide.console.Console.runcode` | دالة |
| `بيوديد_كونسول_كونسول_ريديريكت_ستريمس` | `pyodide.console.Console.redirect_streams` | دالة |
| `بيوديد_كونسول_كونسول_فوتور` | `pyodide.console.ConsoleFuture` | دالة |
| `بيوديد_كونسول_كونسول_فورماتراسيباك` | `pyodide.console.Console.formattraceback` | دالة |
| `بيوديد_كونسول_كونسول_فورماتسينتاكسيرور` | `pyodide.console.Console.formatsyntaxerror` | دالة |
| `بيوديد_كونسول_كونسول_كومبليت` | `pyodide.console.Console.complete` | دالة |
| `بيوديد_كونسول_كونسول_نوم_فراميس_إلى_كيب` | `pyodide.console.Console.num_frames_to_keep` | دالة |
| `بيوديد_هتب_افتح_ورل` | `pyodide.http.open_url` | دالة |
| `بيوديد_هتب_بيفيتش` | `pyodide.http.pyfetch` | دالة |
| `بيوديد_هتب_فيتش_ريسبونس` | `pyodide.http.FetchResponse` | دالة |
| `بيوديد_هتب_فيتش_ريسبونس_بايتات` | `pyodide.http.FetchResponse.bytes` | دالة |
| `بيوديد_هتب_فيتش_ريسبونس_بوفير` | `pyodide.http.FetchResponse.buffer` | دالة |
| `بيوديد_هتب_فيتش_ريسبونس_جسون` | `pyodide.http.FetchResponse.json` | دالة |
| `بيوديد_هتب_فيتش_ريسبونس_ريس_فور_ستاتوس` | `pyodide.http.FetchResponse.raise_for_status` | دالة |
| `بيوديد_هتب_فيتش_ريسبونس_كلون` | `pyodide.http.FetchResponse.clone` | دالة |
| `بيوديد_هتب_فيتش_ريسبونس_ميموريفيو` | `pyodide.http.FetchResponse.memoryview` | دالة |
| `بيوديد_هتب_فيتش_ريسبونس_نص` | `pyodide.http.FetchResponse.string` | دالة |
| `بيوديد_هتب_فيتش_ريسبونس_نص_2` | `pyodide.http.FetchResponse.text` | دالة |
| `بيوديد_هتب_فيتش_ريسبونس_ونباك_ارتشيف` | `pyodide.http.FetchResponse.unpack_archive` | دالة |
| `بيوديد_ويبلوب_بيوديد_تاسك` | `pyodide.webloop.PyodideTask` | دالة |
| `بيوديد_ويبلوب_بيوديد_فوتور` | `pyodide.webloop.PyodideFuture` | دالة |
| `بيوديد_ويبلوب_بيوديد_فوتور_ثين` | `pyodide.webloop.PyodideFuture.then` | دالة |
| `بيوديد_ويبلوب_بيوديد_فوتور_سينسيفي` | `pyodide.webloop.PyodideFuture.syncify` | دالة |
| `بيوديد_ويبلوب_بيوديد_فوتور_فينالي` | `pyodide.webloop.PyodideFuture.finally_` | دالة |
| `بيوديد_ويبلوب_بيوديد_فوتور_كاتش` | `pyodide.webloop.PyodideFuture.catch` | دالة |
| `بيوديد_ويبلوب_ويب_لوب` | `pyodide.webloop.WebLoop` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_أغلق` | `pyodide.webloop.WebLoop.close` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_إنشاء_تاسك` | `pyodide.webloop.WebLoop.create_task` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_إنشاء_فوتور` | `pyodide.webloop.WebLoop.create_future` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_استدعاء_استثناء_هاندلير` | `pyodide.webloop.WebLoop.call_exception_handler` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_استدعاء_سون` | `pyodide.webloop.WebLoop.call_soon` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_استدعاء_سون_ثريدساف` | `pyodide.webloop.WebLoop.call_soon_threadsafe` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_استدعاء_عند` | `pyodide.webloop.WebLoop.call_at` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_استدعاء_لاتير` | `pyodide.webloop.WebLoop.call_later` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_افتراضي_استثناء_هاندلير` | `pyodide.webloop.WebLoop.default_exception_handler` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_بوليسي` | `pyodide.webloop.WebLoopPolicy` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_بوليسي_جديد_يفينت_لوب` | `pyodide.webloop.WebLoopPolicy.new_event_loop` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_بوليسي_جلب_يفينت_لوب` | `pyodide.webloop.WebLoopPolicy.get_event_loop` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_بوليسي_ضبط_يفينت_لوب` | `pyodide.webloop.WebLoopPolicy.set_event_loop` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_جلب_استثناء_هاندلير` | `pyodide.webloop.WebLoop.get_exception_handler` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_جلب_تاسك_فاكتوري` | `pyodide.webloop.WebLoop.get_task_factory` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_جلب_ديبوج` | `pyodide.webloop.WebLoop.get_debug` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_شغّل_فوريفير` | `pyodide.webloop.WebLoop.run_forever` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_شغّل_ونتيل_كومبليت` | `pyodide.webloop.WebLoop.run_until_complete` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_شغّل_ين_يكسيكوتور` | `pyodide.webloop.WebLoop.run_in_executor` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_ضبط_استثناء_هاندلير` | `pyodide.webloop.WebLoop.set_exception_handler` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_ضبط_تاسك_فاكتوري` | `pyodide.webloop.WebLoop.set_task_factory` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_هل_رونينج` | `pyodide.webloop.WebLoop.is_running` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_هل_كلوسيد` | `pyodide.webloop.WebLoop.is_closed` | دالة |
| `بيوديد_ويبلوب_ويب_لوب_وقت` | `pyodide.webloop.WebLoop.time` | دالة |
| `بيوديد_في_IN_بروسير` | `pyodide.ffi.IN_BROWSER` | ثابت |
| `بيوديد_في_ورابيرس_IN_بروسير` | `pyodide.ffi.wrappers.IN_BROWSER` | ثابت |
| `بيوديد_كونسول_بانير` | `pyodide.console.BANNER` | ثابت |
| `بيوديد_كونسول_سينتاكس_ERROR` | `pyodide.console.SYNTAX_ERROR` | ثابت |
| `بيوديد_كونسول_كومبليت` | `pyodide.console.COMPLETE` | ثابت |
| `بيوديد_كونسول_ينكومبليت` | `pyodide.console.INCOMPLETE` | ثابت |
| `بيوديد_هتب_IN_بروسير` | `pyodide.http.IN_BROWSER` | ثابت |
| `بيوديد_ويبلوب_IN_بروسير` | `pyodide.webloop.IN_BROWSER` | ثابت |
