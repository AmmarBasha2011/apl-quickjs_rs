# مكتبة quickjs_rs للغة APL

مكتبة quickjs_rs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `quickjs_rs`.

## التثبيت

```
عمار مكتبة تحميل quickjs_rs
```

أو من داخل مشروعك:

```apl
استورد quickjs_rs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `quickjs_rs`، فلازم تكون متسطبة:

```
pip install quickjs-rs
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 58، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كويكجس_رس_ترانسفورمس_افتراضي_مودول_ترانسفورم_أعلام` | `quickjs_rs.transforms.default_module_transform_flags` | دالة |
| `كويكجس_رس_ترانسفورمس_ترانسفورم_ساورك` | `quickjs_rs.transforms.transform_source` | دالة |
| `كويكجس_رس_ترانسفورمس_ساورك_ترانسفورم` | `quickjs_rs.transforms.SourceTransform` | دالة |
| `كويكجس_رس_ثريدينج_ثريد_وركير` | `quickjs_rs.threading.ThreadWorker` | دالة |
| `كويكجس_رس_ثريدينج_ثريد_وركير_أغلق` | `quickjs_rs.threading.ThreadWorker.close` | دالة |
| `كويكجس_رس_ثريدينج_ثريد_وركير_اكلوس` | `quickjs_rs.threading.ThreadWorker.aclose` | دالة |
| `كويكجس_رس_ثريدينج_ثريد_وركير_شغّل_اسينك` | `quickjs_rs.threading.ThreadWorker.run_async` | دالة |
| `كويكجس_رس_ثريدينج_ثريد_وركير_شغّل_تزامن` | `quickjs_rs.threading.ThreadWorker.run_sync` | دالة |
| `كويكجس_رس_جلوبالس_جلوبالس` | `quickjs_rs.globals.Globals` | دالة |
| `كويكجس_رس_جلوبالس_جلوبالس_جلب_هاندل` | `quickjs_rs.globals.Globals.get_handle` | دالة |
| `كويكجس_رس_رونتيم_رونتيم` | `quickjs_rs.runtime.Runtime` | دالة |
| `كويكجس_رس_رونتيم_رونتيم_أغلق` | `quickjs_rs.runtime.Runtime.close` | دالة |
| `كويكجس_رس_رونتيم_رونتيم_إنشاء_سنابشوت` | `quickjs_rs.runtime.Runtime.create_snapshot` | دالة |
| `كويكجس_رس_رونتيم_رونتيم_إنشاء_سنابشوت_اسينك` | `quickjs_rs.runtime.Runtime.create_snapshot_async` | دالة |
| `كويكجس_رس_رونتيم_رونتيم_جديد_كونتيكست` | `quickjs_rs.runtime.Runtime.new_context` | دالة |
| `كويكجس_رس_رونتيم_رونتيم_ريستور_سنابشوت` | `quickjs_rs.runtime.Runtime.restore_snapshot` | دالة |
| `كويكجس_رس_رونتيم_رونتيم_شغّل_جك` | `quickjs_rs.runtime.Runtime.run_gc` | دالة |
| `كويكجس_رس_رونتيم_رونتيم_ضبط_مودول_لودير` | `quickjs_rs.runtime.Runtime.set_module_loader` | دالة |
| `كويكجس_رس_رونتيم_رونتيم_ميموري_وساج` | `quickjs_rs.runtime.Runtime.memory_usage` | دالة |
| `كويكجس_رس_سنابشوت_سنابشوت` | `quickjs_rs.snapshot.Snapshot` | دالة |
| `كويكجس_رس_سنابشوت_سنابشوت_إلى_بايتات` | `quickjs_rs.snapshot.Snapshot.to_bytes` | دالة |
| `كويكجس_رس_سنابشوت_سنابشوت_فروم_بايتات` | `quickjs_rs.snapshot.Snapshot.from_bytes` | دالة |
| `كويكجس_رس_كونتيكست_كونتيكست` | `quickjs_rs.context.Context` | دالة |
| `كويكجس_رس_كونتيكست_كونتيكست_أغلق` | `quickjs_rs.context.Context.close` | دالة |
| `كويكجس_رس_كونتيكست_كونتيكست_إنشاء_سنابشوت` | `quickjs_rs.context.Context.create_snapshot` | دالة |
| `كويكجس_رس_كونتيكست_كونتيكست_إنشاء_سنابشوت_اسينك` | `quickjs_rs.context.Context.create_snapshot_async` | دالة |
| `كويكجس_رس_كونتيكست_كونتيكست_ريجيستير` | `quickjs_rs.context.Context.register` | دالة |
| `كويكجس_رس_كونتيكست_كونتيكست_فونكتيون` | `quickjs_rs.context.Context.function` | دالة |
| `كويكجس_رس_كونتيكست_كونتيكست_يفال` | `quickjs_rs.context.Context.eval` | دالة |
| `كويكجس_رس_كونتيكست_كونتيكست_يفال_اسينك` | `quickjs_rs.context.Context.eval_async` | دالة |
| `كويكجس_رس_كونتيكست_كونتيكست_يفال_هاندل` | `quickjs_rs.context.Context.eval_handle` | دالة |
| `كويكجس_رس_كونتيكست_كونتيكست_يفال_هاندل_اسينك` | `quickjs_rs.context.Context.eval_handle_async` | دالة |
| `كويكجس_رس_هاندل_هاندل` | `quickjs_rs.handle.Handle` | دالة |
| `كويكجس_رس_هاندل_هاندل_إلى_بيثون` | `quickjs_rs.handle.Handle.to_python` | دالة |
| `كويكجس_رس_هاندل_هاندل_استدعاء` | `quickjs_rs.handle.Handle.call` | دالة |
| `كويكجس_رس_هاندل_هاندل_استدعاء_ميثود` | `quickjs_rs.handle.Handle.call_method` | دالة |
| `كويكجس_رس_هاندل_هاندل_اويت_بروميس` | `quickjs_rs.handle.Handle.await_promise` | دالة |
| `كويكجس_رس_هاندل_هاندل_جديد` | `quickjs_rs.handle.Handle.new` | دالة |
| `كويكجس_رس_هاندل_هاندل_جلب` | `quickjs_rs.handle.Handle.get` | دالة |
| `كويكجس_رس_هاندل_هاندل_جلب_فهرس` | `quickjs_rs.handle.Handle.get_index` | دالة |
| `كويكجس_رس_هاندل_هاندل_دوب` | `quickjs_rs.handle.Handle.dup` | دالة |
| `كويكجس_رس_هاندل_هاندل_ديسبوس` | `quickjs_rs.handle.Handle.dispose` | دالة |
| `كويكجس_رس_هاندل_هاندل_ضبط` | `quickjs_rs.handle.Handle.set` | دالة |
| `كويكجس_رس_هاندل_هاندل_هل_بروميس` | `quickjs_rs.handle.Handle.is_promise` | دالة |
| `كويكجس_رس_هاندل_هاندل_يملك` | `quickjs_rs.handle.Handle.has` | دالة |
| `كويكجس_رس_يرورس_JS_خطأ` | `quickjs_rs.errors.JSError` | دالة |
| `كويكجس_رس_يرورس_تزامن_يفال_اسينك_استدعاء_خطأ` | `quickjs_rs.errors.sync_eval_async_call_error` | دالة |
| `كويكجس_رس_يرورس_تزامن_يفال_هاندل_اسينك_استدعاء_خطأ` | `quickjs_rs.errors.sync_eval_handle_async_call_error` | دالة |
| `كويكجس_رس_يرورس_ديدلوك_خطأ` | `quickjs_rs.errors.DeadlockError` | دالة |
| `كويكجس_رس_يرورس_كونكورينت_يفال_خطأ` | `quickjs_rs.errors.ConcurrentEvalError` | دالة |
| `كويكجس_رس_يرورس_كويك_JS_خطأ` | `quickjs_rs.errors.QuickJSError` | دالة |
| `كويكجس_رس_يرورس_مارشال_خطأ` | `quickjs_rs.errors.MarshalError` | دالة |
| `كويكجس_رس_يرورس_مهلة_خطأ` | `quickjs_rs.errors.TimeoutError` | دالة |
| `كويكجس_رس_يرورس_ميموري_حد_خطأ` | `quickjs_rs.errors.MemoryLimitError` | دالة |
| `كويكجس_رس_يرورس_هوست_خطأ` | `quickjs_rs.errors.HostError` | دالة |
| `كويكجس_رس_يرورس_هوست_كانسيلاتيون_خطأ` | `quickjs_rs.errors.HostCancellationError` | دالة |
| `كويكجس_رس_يرورس_ينتيروبت_خطأ` | `quickjs_rs.errors.InterruptError` | دالة |
| `كويكجس_رس_يرورس_ينفاليد_هاندل_خطأ` | `quickjs_rs.errors.InvalidHandleError` | دالة |
| `كويكجس_رس_ترانسفورمس_ساورك_ترانسفورم_NONE` | `quickjs_rs.transforms.SourceTransform.NONE` | ثابت |
| `كويكجس_رس_ترانسفورمس_ساورك_ترانسفورم_STRIP_تيبيسكريبت` | `quickjs_rs.transforms.SourceTransform.STRIP_TYPESCRIPT` | ثابت |
| `كويكجس_رس_ترانسفورمس_ساورك_ترانسفورم_TOP_LEVEL_CONST_TO_VAR` | `quickjs_rs.transforms.SourceTransform.TOP_LEVEL_CONST_TO_VAR` | ثابت |
| `كويكجس_رس_ترانسفورمس_ساورك_ترانسفورم_ساورك_TS` | `quickjs_rs.transforms.SourceTransform.SOURCE_TS` | ثابت |
| `كويكجس_رس_ترانسفورمس_ساورك_ترانسفورم_ساورك_TSX` | `quickjs_rs.transforms.SourceTransform.SOURCE_TSX` | ثابت |
| `كويكجس_رس_جلوبالس_TYPE_تشيكينج` | `quickjs_rs.globals.TYPE_CHECKING` | ثابت |
| `كويكجس_رس_هاندل_TYPE_تشيكينج` | `quickjs_rs.handle.TYPE_CHECKING` | ثابت |
