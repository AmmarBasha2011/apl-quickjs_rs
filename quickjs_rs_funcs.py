"""مولّد تلقائياً — مكتبة quickjs_rs لـ APL.

مكتبة quickjs_rs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية quickjs_rs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QUICKJS_RS_FUNCS = {
    "كويكجس_رس_ترانسفورمس_افتراضي_مودول_ترانسفورم_أعلام": "quickjs_rs.transforms.default_module_transform_flags",
    "كويكجس_رس_ترانسفورمس_ترانسفورم_ساورك": "quickjs_rs.transforms.transform_source",
    "كويكجس_رس_ترانسفورمس_ساورك_ترانسفورم": "quickjs_rs.transforms.SourceTransform",
    "كويكجس_رس_ثريدينج_ثريد_وركير": "quickjs_rs.threading.ThreadWorker",
    "كويكجس_رس_ثريدينج_ثريد_وركير_أغلق": "quickjs_rs.threading.ThreadWorker.close",
    "كويكجس_رس_ثريدينج_ثريد_وركير_اكلوس": "quickjs_rs.threading.ThreadWorker.aclose",
    "كويكجس_رس_ثريدينج_ثريد_وركير_شغّل_اسينك": "quickjs_rs.threading.ThreadWorker.run_async",
    "كويكجس_رس_ثريدينج_ثريد_وركير_شغّل_تزامن": "quickjs_rs.threading.ThreadWorker.run_sync",
    "كويكجس_رس_جلوبالس_جلوبالس": "quickjs_rs.globals.Globals",
    "كويكجس_رس_جلوبالس_جلوبالس_جلب_هاندل": "quickjs_rs.globals.Globals.get_handle",
    "كويكجس_رس_رونتيم_رونتيم": "quickjs_rs.runtime.Runtime",
    "كويكجس_رس_رونتيم_رونتيم_أغلق": "quickjs_rs.runtime.Runtime.close",
    "كويكجس_رس_رونتيم_رونتيم_إنشاء_سنابشوت": "quickjs_rs.runtime.Runtime.create_snapshot",
    "كويكجس_رس_رونتيم_رونتيم_إنشاء_سنابشوت_اسينك": "quickjs_rs.runtime.Runtime.create_snapshot_async",
    "كويكجس_رس_رونتيم_رونتيم_جديد_كونتيكست": "quickjs_rs.runtime.Runtime.new_context",
    "كويكجس_رس_رونتيم_رونتيم_ريستور_سنابشوت": "quickjs_rs.runtime.Runtime.restore_snapshot",
    "كويكجس_رس_رونتيم_رونتيم_شغّل_جك": "quickjs_rs.runtime.Runtime.run_gc",
    "كويكجس_رس_رونتيم_رونتيم_ضبط_مودول_لودير": "quickjs_rs.runtime.Runtime.set_module_loader",
    "كويكجس_رس_رونتيم_رونتيم_ميموري_وساج": "quickjs_rs.runtime.Runtime.memory_usage",
    "كويكجس_رس_سنابشوت_سنابشوت": "quickjs_rs.snapshot.Snapshot",
    "كويكجس_رس_سنابشوت_سنابشوت_إلى_بايتات": "quickjs_rs.snapshot.Snapshot.to_bytes",
    "كويكجس_رس_سنابشوت_سنابشوت_فروم_بايتات": "quickjs_rs.snapshot.Snapshot.from_bytes",
    "كويكجس_رس_كونتيكست_كونتيكست": "quickjs_rs.context.Context",
    "كويكجس_رس_كونتيكست_كونتيكست_أغلق": "quickjs_rs.context.Context.close",
    "كويكجس_رس_كونتيكست_كونتيكست_إنشاء_سنابشوت": "quickjs_rs.context.Context.create_snapshot",
    "كويكجس_رس_كونتيكست_كونتيكست_إنشاء_سنابشوت_اسينك": "quickjs_rs.context.Context.create_snapshot_async",
    "كويكجس_رس_كونتيكست_كونتيكست_ريجيستير": "quickjs_rs.context.Context.register",
    "كويكجس_رس_كونتيكست_كونتيكست_فونكتيون": "quickjs_rs.context.Context.function",
    "كويكجس_رس_كونتيكست_كونتيكست_يفال": "quickjs_rs.context.Context.eval",
    "كويكجس_رس_كونتيكست_كونتيكست_يفال_اسينك": "quickjs_rs.context.Context.eval_async",
    "كويكجس_رس_كونتيكست_كونتيكست_يفال_هاندل": "quickjs_rs.context.Context.eval_handle",
    "كويكجس_رس_كونتيكست_كونتيكست_يفال_هاندل_اسينك": "quickjs_rs.context.Context.eval_handle_async",
    "كويكجس_رس_هاندل_هاندل": "quickjs_rs.handle.Handle",
    "كويكجس_رس_هاندل_هاندل_إلى_بيثون": "quickjs_rs.handle.Handle.to_python",
    "كويكجس_رس_هاندل_هاندل_استدعاء": "quickjs_rs.handle.Handle.call",
    "كويكجس_رس_هاندل_هاندل_استدعاء_ميثود": "quickjs_rs.handle.Handle.call_method",
    "كويكجس_رس_هاندل_هاندل_اويت_بروميس": "quickjs_rs.handle.Handle.await_promise",
    "كويكجس_رس_هاندل_هاندل_جديد": "quickjs_rs.handle.Handle.new",
    "كويكجس_رس_هاندل_هاندل_جلب": "quickjs_rs.handle.Handle.get",
    "كويكجس_رس_هاندل_هاندل_جلب_فهرس": "quickjs_rs.handle.Handle.get_index",
    "كويكجس_رس_هاندل_هاندل_دوب": "quickjs_rs.handle.Handle.dup",
    "كويكجس_رس_هاندل_هاندل_ديسبوس": "quickjs_rs.handle.Handle.dispose",
    "كويكجس_رس_هاندل_هاندل_ضبط": "quickjs_rs.handle.Handle.set",
    "كويكجس_رس_هاندل_هاندل_هل_بروميس": "quickjs_rs.handle.Handle.is_promise",
    "كويكجس_رس_هاندل_هاندل_يملك": "quickjs_rs.handle.Handle.has",
    "كويكجس_رس_يرورس_JS_خطأ": "quickjs_rs.errors.JSError",
    "كويكجس_رس_يرورس_تزامن_يفال_اسينك_استدعاء_خطأ": "quickjs_rs.errors.sync_eval_async_call_error",
    "كويكجس_رس_يرورس_تزامن_يفال_هاندل_اسينك_استدعاء_خطأ": "quickjs_rs.errors.sync_eval_handle_async_call_error",
    "كويكجس_رس_يرورس_ديدلوك_خطأ": "quickjs_rs.errors.DeadlockError",
    "كويكجس_رس_يرورس_كونكورينت_يفال_خطأ": "quickjs_rs.errors.ConcurrentEvalError",
    "كويكجس_رس_يرورس_كويك_JS_خطأ": "quickjs_rs.errors.QuickJSError",
    "كويكجس_رس_يرورس_مارشال_خطأ": "quickjs_rs.errors.MarshalError",
    "كويكجس_رس_يرورس_مهلة_خطأ": "quickjs_rs.errors.TimeoutError",
    "كويكجس_رس_يرورس_ميموري_حد_خطأ": "quickjs_rs.errors.MemoryLimitError",
    "كويكجس_رس_يرورس_هوست_خطأ": "quickjs_rs.errors.HostError",
    "كويكجس_رس_يرورس_هوست_كانسيلاتيون_خطأ": "quickjs_rs.errors.HostCancellationError",
    "كويكجس_رس_يرورس_ينتيروبت_خطأ": "quickjs_rs.errors.InterruptError",
    "كويكجس_رس_يرورس_ينفاليد_هاندل_خطأ": "quickjs_rs.errors.InvalidHandleError",
}

QUICKJS_RS_CONSTS = {
    "كويكجس_رس_ترانسفورمس_ساورك_ترانسفورم_NONE": "quickjs_rs.transforms.SourceTransform.NONE",
    "كويكجس_رس_ترانسفورمس_ساورك_ترانسفورم_STRIP_تيبيسكريبت": "quickjs_rs.transforms.SourceTransform.STRIP_TYPESCRIPT",
    "كويكجس_رس_ترانسفورمس_ساورك_ترانسفورم_TOP_LEVEL_CONST_TO_VAR": "quickjs_rs.transforms.SourceTransform.TOP_LEVEL_CONST_TO_VAR",
    "كويكجس_رس_ترانسفورمس_ساورك_ترانسفورم_ساورك_TS": "quickjs_rs.transforms.SourceTransform.SOURCE_TS",
    "كويكجس_رس_ترانسفورمس_ساورك_ترانسفورم_ساورك_TSX": "quickjs_rs.transforms.SourceTransform.SOURCE_TSX",
    "كويكجس_رس_جلوبالس_TYPE_تشيكينج": "quickjs_rs.globals.TYPE_CHECKING",
    "كويكجس_رس_هاندل_TYPE_تشيكينج": "quickjs_rs.handle.TYPE_CHECKING",
}

IMPORT_MODULES = ['quickjs_rs', 'quickjs_rs.context', 'quickjs_rs.errors', 'quickjs_rs.globals', 'quickjs_rs.handle', 'quickjs_rs.runtime', 'quickjs_rs.snapshot', 'quickjs_rs.threading', 'quickjs_rs.transforms']
IMPORT_CHECK = r"(?<![\w.])(?:quickjs_rs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QUICKJS_RS_HELP = [
    "# quickjs_rs - مكتبة quickjs_rs للغة APL",
]

_QUICKJS_RS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _quickjs_rs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QUICKJS_RS_CONSTS:
        return QUICKJS_RS_CONSTS[word]
    if word in QUICKJS_RS_FUNCS:
        return QUICKJS_RS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QUICKJS_RS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QUICKJS_RS_TOKEN.sub(_quickjs_rs_replace, text)
