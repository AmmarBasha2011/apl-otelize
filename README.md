# مكتبة otelize للغة APL

مكتبة otelize للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `otelize`.

## التثبيت

```
عمار مكتبة تحميل otelize
```

أو من داخل مشروعك:

```apl
استورد otelize
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `otelize`، فلازم تكون متسطبة:

```
pip install otelize
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 11، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وتيليز_ادابتيرس_وتيل_قيمة_كونفيرتير_وتيل_قيمة_كونفيرتير` | `otelize.adapters.otel_value_converter.OtelValueConverter` | دالة |
| `وتيليز_ادابتيرس_وتيل_قيمة_كونفيرتير_وتيل_قيمة_كونفيرتير_إلى_قيمة` | `otelize.adapters.otel_value_converter.OtelValueConverter.to_value` | دالة |
| `وتيليز_ينسترومينتيرس_ديكوراتورس_سبان_فيلير_سبان_فيلير` | `otelize.instrumenters.decorators.span_filler.SpanFiller` | دالة |
| `وتيليز_ينسترومينتيرس_ديكوراتورس_سبان_فيلير_سبان_فيلير_شغّل` | `otelize.instrumenters.decorators.span_filler.SpanFiller.run` | دالة |
| `وتيليز_ينسترومينتيرس_ديكوراتورس_وتيليز_وتيليز` | `otelize.instrumenters.decorators.otelize.otelize` | دالة |
| `وتيليز_ينسترومينتيرس_ورابيرس_وتيليز_كونتيكست_ماناجير_وتيليز_كونتيكست_ماناجير` | `otelize.instrumenters.wrappers.otelize_context_manager.otelize_context_manager` | دالة |
| `وتيليز_ينسترومينتيرس_ورابيرس_وتيليز_يتيرابل_وتيليز_يتيرابل` | `otelize.instrumenters.wrappers.otelize_iterable.otelize_iterable` | دالة |
| `وتيليز_ينفرا_إعداد_إعداد` | `otelize.infra.config.Config` | دالة |
| `وتيليز_ينفرا_إعداد_إعداد_جلب` | `otelize.infra.config.Config.get` | دالة |
| `وتيليز_ينفرا_إعداد_إعداد_سبان_اتريبوت_هل_ريداكتابل` | `otelize.infra.config.Config.span_attribute_is_redactable` | دالة |
| `وتيليز_ينفرا_تراسير_جلب_وتيل_تراسير` | `otelize.infra.tracer.get_otel_tracer` | دالة |
| `وتيليز_ادابتيرس_وتيل_قيمة_كونفيرتير_وتيل_قيمة_كونفيرتير_افتراضي_ريداكتيد_بلاسيهولدير` | `otelize.adapters.otel_value_converter.OtelValueConverter.DEFAULT_REDACTED_PLACEHOLDER` | ثابت |
| `وتيليز_ينفرا_إعداد_إعداد_نوثينج` | `otelize.infra.config.Config.NOTHING` | ثابت |
| `وتيليز_ينفرا_إعداد_إعداد_وتيليز_SPAN_ريتورن_VALUE_IS_ينكلوديد` | `otelize.infra.config.Config.OTELIZE_SPAN_RETURN_VALUE_IS_INCLUDED` | ثابت |
| `وتيليز_ينفرا_إعداد_إعداد_وتيليز_SPAN_ريداكتابل_اتريبوتيس` | `otelize.infra.config.Config.OTELIZE_SPAN_REDACTABLE_ATTRIBUTES` | ثابت |
| `وتيليز_ينفرا_إعداد_إعداد_وتيليز_SPAN_ريداكتابل_اتريبوتيس_REGEX` | `otelize.infra.config.Config.OTELIZE_SPAN_REDACTABLE_ATTRIBUTES_REGEX` | ثابت |
| `وتيليز_ينفرا_إعداد_إعداد_وتيليز_USE_EVENT_اتريبوتيس` | `otelize.infra.config.Config.OTELIZE_USE_EVENT_ATTRIBUTES` | ثابت |
| `وتيليز_ينفرا_إعداد_إعداد_وتيليز_USE_SPAN_اتريبوتيس` | `otelize.infra.config.Config.OTELIZE_USE_SPAN_ATTRIBUTES` | ثابت |
