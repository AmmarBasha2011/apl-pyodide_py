"""مولّد تلقائياً — مكتبة pyodide_py لـ APL.

مكتبة pyodide للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyodide، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYODIDE_PY_FUNCS = {
    "بيوديد_في_إلى_جس": "pyodide.ffi.to_js",
    "بيوديد_في_إنشاء_بروكسي": "pyodide.ffi.create_proxy",
    "بيوديد_في_إنشاء_ونك_كالابل": "pyodide.ffi.create_once_callable",
    "بيوديد_في_جس_اري": "pyodide.ffi.JsArray",
    "بيوديد_في_جس_اري_أدرج": "pyodide.ffi.JsArray.insert",
    "بيوديد_في_جس_اري_ألحق": "pyodide.ffi.JsArray.append",
    "بيوديد_في_جس_اري_إلى_بي": "pyodide.ffi.JsArray.to_py",
    "بيوديد_في_جس_اري_احذف": "pyodide.ffi.JsArray.remove",
    "بيوديد_في_جس_اري_اسحب": "pyodide.ffi.JsArray.pop",
    "بيوديد_في_جس_اري_اعكس": "pyodide.ffi.JsArray.reverse",
    "بيوديد_في_جس_اري_بوش": "pyodide.ffi.JsArray.push",
    "بيوديد_في_جس_اري_عدد": "pyodide.ffi.JsArray.count",
    "بيوديد_في_جس_اري_فهرس": "pyodide.ffi.JsArray.index",
    "بيوديد_في_جس_اري_مدّد": "pyodide.ffi.JsArray.extend",
    "بيوديد_في_جس_استثناء": "pyodide.ffi.JsException",
    "بيوديد_في_جس_استثناء_جديد": "pyodide.ffi.JsException.new",
    "بيوديد_في_جس_اسينك_جينيراتور": "pyodide.ffi.JsAsyncGenerator",
    "بيوديد_في_جس_اسينك_جينيراتور_اثرو": "pyodide.ffi.JsAsyncGenerator.athrow",
    "بيوديد_في_جس_اسينك_جينيراتور_اسيند": "pyodide.ffi.JsAsyncGenerator.asend",
    "بيوديد_في_جس_اسينك_جينيراتور_اكلوس": "pyodide.ffi.JsAsyncGenerator.aclose",
    "بيوديد_في_جس_اسينك_مكرر": "pyodide.ffi.JsAsyncIterator",
    "بيوديد_في_جس_اسينك_يتيرابل": "pyodide.ffi.JsAsyncIterable",
    "بيوديد_في_جس_بروكسي": "pyodide.ffi.JsProxy",
    "بيوديد_في_جس_بروكسي_إلى_بي": "pyodide.ffi.JsProxy.to_py",
    "بيوديد_في_جس_بروكسي_اس_وبجيكت_طبّق": "pyodide.ffi.JsProxy.as_object_map",
    "بيوديد_في_جس_بروكسي_جديد": "pyodide.ffi.JsProxy.new",
    "بيوديد_في_جس_بروكسي_وبجيكت_قيم": "pyodide.ffi.JsProxy.object_values",
    "بيوديد_في_جس_بروكسي_وبجيكت_مفاتيح": "pyodide.ffi.JsProxy.object_keys",
    "بيوديد_في_جس_بروكسي_وبجيكت_ينتريس": "pyodide.ffi.JsProxy.object_entries",
    "بيوديد_في_جس_بروميس": "pyodide.ffi.JsPromise",
    "بيوديد_في_جس_بروميس_ثين": "pyodide.ffi.JsPromise.then",
    "بيوديد_في_جس_بروميس_فينالي": "pyodide.ffi.JsPromise.finally_",
    "بيوديد_في_جس_بروميس_كاتش": "pyodide.ffi.JsPromise.catch",
    "بيوديد_في_جس_بوفير": "pyodide.ffi.JsBuffer",
    "بيوديد_في_جس_بوفير_إلى_بايتات": "pyodide.ffi.JsBuffer.to_bytes",
    "بيوديد_في_جس_بوفير_إلى_ملف": "pyodide.ffi.JsBuffer.to_file",
    "بيوديد_في_جس_بوفير_إلى_ميموريفيو": "pyodide.ffi.JsBuffer.to_memoryview",
    "بيوديد_في_جس_بوفير_إلى_نص": "pyodide.ffi.JsBuffer.to_string",
    "بيوديد_في_جس_بوفير_اسيجن": "pyodide.ffi.JsBuffer.assign",
    "بيوديد_في_جس_بوفير_اسيجن_إلى": "pyodide.ffi.JsBuffer.assign_to",
    "بيوديد_في_جس_بوفير_فروم_ملف": "pyodide.ffi.JsBuffer.from_file",
    "بيوديد_في_جس_تيبيد_اري": "pyodide.ffi.JsTypedArray",
    "بيوديد_في_جس_تيبيد_اري_سوباري": "pyodide.ffi.JsTypedArray.subarray",
    "بيوديد_في_جس_جينيراتور": "pyodide.ffi.JsGenerator",
    "بيوديد_في_جس_جينيراتور_أغلق": "pyodide.ffi.JsGenerator.close",
    "بيوديد_في_جس_جينيراتور_ثرو": "pyodide.ffi.JsGenerator.throw",
    "بيوديد_في_جس_جينيراتور_سيند": "pyodide.ffi.JsGenerator.send",
    "بيوديد_في_جس_داوبل_بروكسي": "pyodide.ffi.JsDoubleProxy",
    "بيوديد_في_جس_داوبل_بروكسي_ديستروي": "pyodide.ffi.JsDoubleProxy.destroy",
    "بيوديد_في_جس_داوبل_بروكسي_ونوراب": "pyodide.ffi.JsDoubleProxy.unwrap",
    "بيوديد_في_جس_دوم_يليمينت": "pyodide.ffi.JsDomElement",
    "بيوديد_في_جس_دوم_يليمينت_أضف_يفينت_ليستينير": "pyodide.ffi.JsDomElement.addEventListener",
    "بيوديد_في_جس_دوم_يليمينت_ألحق_تشيلد": "pyodide.ffi.JsDomElement.appendChild",
    "بيوديد_في_جس_دوم_يليمينت_احذف_يفينت_ليستينير": "pyodide.ffi.JsDomElement.removeEventListener",
    "بيوديد_في_جس_طبّق": "pyodide.ffi.JsMap",
    "بيوديد_في_جس_طبّق_جلب": "pyodide.ffi.JsMap.get",
    "بيوديد_في_جس_طبّق_عناصر": "pyodide.ffi.JsMap.items",
    "بيوديد_في_جس_طبّق_قيم": "pyodide.ffi.JsMap.values",
    "بيوديد_في_جس_طبّق_مفاتيح": "pyodide.ffi.JsMap.keys",
    "بيوديد_في_جس_فيتش_ريسبونس": "pyodide.ffi.JsFetchResponse",
    "بيوديد_في_جس_فيتش_ريسبونس_اري_بوفير": "pyodide.ffi.JsFetchResponse.arrayBuffer",
    "بيوديد_في_جس_فيتش_ريسبونس_جسون": "pyodide.ffi.JsFetchResponse.json",
    "بيوديد_في_جس_فيتش_ريسبونس_كلون": "pyodide.ffi.JsFetchResponse.clone",
    "بيوديد_في_جس_فيتش_ريسبونس_نص": "pyodide.ffi.JsFetchResponse.text",
    "بيوديد_في_جس_كالابل": "pyodide.ffi.JsCallable",
    "بيوديد_في_جس_مكرر": "pyodide.ffi.JsIterator",
    "بيوديد_في_جس_موتابل_طبّق": "pyodide.ffi.JsMutableMap",
    "بيوديد_في_جس_موتابل_طبّق_اسحب": "pyodide.ffi.JsMutableMap.pop",
    "بيوديد_في_جس_موتابل_طبّق_اسحب_عنصراً": "pyodide.ffi.JsMutableMap.popitem",
    "بيوديد_في_جس_موتابل_طبّق_امسح": "pyodide.ffi.JsMutableMap.clear",
    "بيوديد_في_جس_موتابل_طبّق_حدّث": "pyodide.ffi.JsMutableMap.update",
    "بيوديد_في_جس_موتابل_طبّق_ضبط_افتراضي": "pyodide.ffi.JsMutableMap.setdefault",
    "بيوديد_في_جس_يتيرابل": "pyodide.ffi.JsIterable",
    "بيوديد_في_ديستروي_بروكسيس": "pyodide.ffi.destroy_proxies",
    "بيوديد_في_كونفيرسيون_خطأ": "pyodide.ffi.ConversionError",
    "بيوديد_في_ورابيرس_DUMMY_ديسترويابل": "pyodide.ffi.wrappers.DUMMY_DESTROYABLE",
    "بيوديد_في_ورابيرس_DUMMY_ديسترويابل_ديستروي": "pyodide.ffi.wrappers.DUMMY_DESTROYABLE.destroy",
    "بيوديد_في_ورابيرس_أضف_يفينت_ليستينير": "pyodide.ffi.wrappers.add_event_listener",
    "بيوديد_في_ورابيرس_احذف_يفينت_ليستينير": "pyodide.ffi.wrappers.remove_event_listener",
    "بيوديد_في_ورابيرس_امسح_مهلة": "pyodide.ffi.wrappers.clear_timeout",
    "بيوديد_في_ورابيرس_امسح_ينتيرفال": "pyodide.ffi.wrappers.clear_interval",
    "بيوديد_في_ورابيرس_ديسترويابل": "pyodide.ffi.wrappers.Destroyable",
    "بيوديد_في_ورابيرس_ديسترويابل_ديستروي": "pyodide.ffi.wrappers.Destroyable.destroy",
    "بيوديد_في_ورابيرس_ضبط_مهلة": "pyodide.ffi.wrappers.set_timeout",
    "بيوديد_في_ورابيرس_ضبط_ينتيرفال": "pyodide.ffi.wrappers.set_interval",
    "بيوديد_في_ينتيرنال_خطأ": "pyodide.ffi.InternalError",
    "بيوديد_كود_شغّل_جس": "pyodide.code.run_js",
    "بيوديد_كونسول_بيوديد_كونسول": "pyodide.console.PyodideConsole",
    "بيوديد_كونسول_بيوديد_كونسول_رونكود": "pyodide.console.PyodideConsole.runcode",
    "بيوديد_كونسول_ريبر_شورتين": "pyodide.console.repr_shorten",
    "بيوديد_كونسول_ريديريكت_ستدين": "pyodide.console.redirect_stdin",
    "بيوديد_كونسول_شورتين": "pyodide.console.shorten",
    "بيوديد_كونسول_كونسول": "pyodide.console.Console",
    "بيوديد_كونسول_كونسول_بوش": "pyodide.console.Console.push",
    "بيوديد_كونسول_كونسول_بيرسيستينت_ريديريكت_ستريمس": "pyodide.console.Console.persistent_redirect_streams",
    "بيوديد_كونسول_كونسول_بيرسيستينت_ريستور_ستريمس": "pyodide.console.Console.persistent_restore_streams",
    "بيوديد_كونسول_كونسول_رونساورك": "pyodide.console.Console.runsource",
    "بيوديد_كونسول_كونسول_رونكود": "pyodide.console.Console.runcode",
    "بيوديد_كونسول_كونسول_ريديريكت_ستريمس": "pyodide.console.Console.redirect_streams",
    "بيوديد_كونسول_كونسول_فوتور": "pyodide.console.ConsoleFuture",
    "بيوديد_كونسول_كونسول_فورماتراسيباك": "pyodide.console.Console.formattraceback",
    "بيوديد_كونسول_كونسول_فورماتسينتاكسيرور": "pyodide.console.Console.formatsyntaxerror",
    "بيوديد_كونسول_كونسول_كومبليت": "pyodide.console.Console.complete",
    "بيوديد_كونسول_كونسول_نوم_فراميس_إلى_كيب": "pyodide.console.Console.num_frames_to_keep",
    "بيوديد_هتب_افتح_ورل": "pyodide.http.open_url",
    "بيوديد_هتب_بيفيتش": "pyodide.http.pyfetch",
    "بيوديد_هتب_فيتش_ريسبونس": "pyodide.http.FetchResponse",
    "بيوديد_هتب_فيتش_ريسبونس_بايتات": "pyodide.http.FetchResponse.bytes",
    "بيوديد_هتب_فيتش_ريسبونس_بوفير": "pyodide.http.FetchResponse.buffer",
    "بيوديد_هتب_فيتش_ريسبونس_جسون": "pyodide.http.FetchResponse.json",
    "بيوديد_هتب_فيتش_ريسبونس_ريس_فور_ستاتوس": "pyodide.http.FetchResponse.raise_for_status",
    "بيوديد_هتب_فيتش_ريسبونس_كلون": "pyodide.http.FetchResponse.clone",
    "بيوديد_هتب_فيتش_ريسبونس_ميموريفيو": "pyodide.http.FetchResponse.memoryview",
    "بيوديد_هتب_فيتش_ريسبونس_نص": "pyodide.http.FetchResponse.string",
    "بيوديد_هتب_فيتش_ريسبونس_نص_2": "pyodide.http.FetchResponse.text",
    "بيوديد_هتب_فيتش_ريسبونس_ونباك_ارتشيف": "pyodide.http.FetchResponse.unpack_archive",
    "بيوديد_ويبلوب_بيوديد_تاسك": "pyodide.webloop.PyodideTask",
    "بيوديد_ويبلوب_بيوديد_فوتور": "pyodide.webloop.PyodideFuture",
    "بيوديد_ويبلوب_بيوديد_فوتور_ثين": "pyodide.webloop.PyodideFuture.then",
    "بيوديد_ويبلوب_بيوديد_فوتور_سينسيفي": "pyodide.webloop.PyodideFuture.syncify",
    "بيوديد_ويبلوب_بيوديد_فوتور_فينالي": "pyodide.webloop.PyodideFuture.finally_",
    "بيوديد_ويبلوب_بيوديد_فوتور_كاتش": "pyodide.webloop.PyodideFuture.catch",
    "بيوديد_ويبلوب_ويب_لوب": "pyodide.webloop.WebLoop",
    "بيوديد_ويبلوب_ويب_لوب_أغلق": "pyodide.webloop.WebLoop.close",
    "بيوديد_ويبلوب_ويب_لوب_إنشاء_تاسك": "pyodide.webloop.WebLoop.create_task",
    "بيوديد_ويبلوب_ويب_لوب_إنشاء_فوتور": "pyodide.webloop.WebLoop.create_future",
    "بيوديد_ويبلوب_ويب_لوب_استدعاء_استثناء_هاندلير": "pyodide.webloop.WebLoop.call_exception_handler",
    "بيوديد_ويبلوب_ويب_لوب_استدعاء_سون": "pyodide.webloop.WebLoop.call_soon",
    "بيوديد_ويبلوب_ويب_لوب_استدعاء_سون_ثريدساف": "pyodide.webloop.WebLoop.call_soon_threadsafe",
    "بيوديد_ويبلوب_ويب_لوب_استدعاء_عند": "pyodide.webloop.WebLoop.call_at",
    "بيوديد_ويبلوب_ويب_لوب_استدعاء_لاتير": "pyodide.webloop.WebLoop.call_later",
    "بيوديد_ويبلوب_ويب_لوب_افتراضي_استثناء_هاندلير": "pyodide.webloop.WebLoop.default_exception_handler",
    "بيوديد_ويبلوب_ويب_لوب_بوليسي": "pyodide.webloop.WebLoopPolicy",
    "بيوديد_ويبلوب_ويب_لوب_بوليسي_جديد_يفينت_لوب": "pyodide.webloop.WebLoopPolicy.new_event_loop",
    "بيوديد_ويبلوب_ويب_لوب_بوليسي_جلب_يفينت_لوب": "pyodide.webloop.WebLoopPolicy.get_event_loop",
    "بيوديد_ويبلوب_ويب_لوب_بوليسي_ضبط_يفينت_لوب": "pyodide.webloop.WebLoopPolicy.set_event_loop",
    "بيوديد_ويبلوب_ويب_لوب_جلب_استثناء_هاندلير": "pyodide.webloop.WebLoop.get_exception_handler",
    "بيوديد_ويبلوب_ويب_لوب_جلب_تاسك_فاكتوري": "pyodide.webloop.WebLoop.get_task_factory",
    "بيوديد_ويبلوب_ويب_لوب_جلب_ديبوج": "pyodide.webloop.WebLoop.get_debug",
    "بيوديد_ويبلوب_ويب_لوب_شغّل_فوريفير": "pyodide.webloop.WebLoop.run_forever",
    "بيوديد_ويبلوب_ويب_لوب_شغّل_ونتيل_كومبليت": "pyodide.webloop.WebLoop.run_until_complete",
    "بيوديد_ويبلوب_ويب_لوب_شغّل_ين_يكسيكوتور": "pyodide.webloop.WebLoop.run_in_executor",
    "بيوديد_ويبلوب_ويب_لوب_ضبط_استثناء_هاندلير": "pyodide.webloop.WebLoop.set_exception_handler",
    "بيوديد_ويبلوب_ويب_لوب_ضبط_تاسك_فاكتوري": "pyodide.webloop.WebLoop.set_task_factory",
    "بيوديد_ويبلوب_ويب_لوب_هل_رونينج": "pyodide.webloop.WebLoop.is_running",
    "بيوديد_ويبلوب_ويب_لوب_هل_كلوسيد": "pyodide.webloop.WebLoop.is_closed",
    "بيوديد_ويبلوب_ويب_لوب_وقت": "pyodide.webloop.WebLoop.time",
}

PYODIDE_PY_CONSTS = {
    "بيوديد_في_IN_بروسير": "pyodide.ffi.IN_BROWSER",
    "بيوديد_في_ورابيرس_IN_بروسير": "pyodide.ffi.wrappers.IN_BROWSER",
    "بيوديد_كونسول_بانير": "pyodide.console.BANNER",
    "بيوديد_كونسول_سينتاكس_ERROR": "pyodide.console.SYNTAX_ERROR",
    "بيوديد_كونسول_كومبليت": "pyodide.console.COMPLETE",
    "بيوديد_كونسول_ينكومبليت": "pyodide.console.INCOMPLETE",
    "بيوديد_هتب_IN_بروسير": "pyodide.http.IN_BROWSER",
    "بيوديد_ويبلوب_IN_بروسير": "pyodide.webloop.IN_BROWSER",
}

IMPORT_MODULES = ['pyodide', 'pyodide.code', 'pyodide.console', 'pyodide.ffi', 'pyodide.ffi.wrappers', 'pyodide.http', 'pyodide.webloop']
IMPORT_CHECK = r"(?<![\w.])(?:pyodide)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYODIDE_PY_HELP = [
    "# pyodide_py - مكتبة pyodide للغة APL",
]

_PYODIDE_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyodide_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYODIDE_PY_CONSTS:
        return PYODIDE_PY_CONSTS[word]
    if word in PYODIDE_PY_FUNCS:
        return PYODIDE_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYODIDE_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYODIDE_PY_TOKEN.sub(_pyodide_py_replace, text)
