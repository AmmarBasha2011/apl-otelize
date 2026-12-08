"""مولّد تلقائياً — مكتبة otelize لـ APL.

مكتبة otelize للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية otelize، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OTELIZE_FUNCS = {
    "وتيليز_ادابتيرس_وتيل_قيمة_كونفيرتير_وتيل_قيمة_كونفيرتير": "otelize.adapters.otel_value_converter.OtelValueConverter",
    "وتيليز_ادابتيرس_وتيل_قيمة_كونفيرتير_وتيل_قيمة_كونفيرتير_إلى_قيمة": "otelize.adapters.otel_value_converter.OtelValueConverter.to_value",
    "وتيليز_ينسترومينتيرس_ديكوراتورس_سبان_فيلير_سبان_فيلير": "otelize.instrumenters.decorators.span_filler.SpanFiller",
    "وتيليز_ينسترومينتيرس_ديكوراتورس_سبان_فيلير_سبان_فيلير_شغّل": "otelize.instrumenters.decorators.span_filler.SpanFiller.run",
    "وتيليز_ينسترومينتيرس_ديكوراتورس_وتيليز_وتيليز": "otelize.instrumenters.decorators.otelize.otelize",
    "وتيليز_ينسترومينتيرس_ورابيرس_وتيليز_كونتيكست_ماناجير_وتيليز_كونتيكست_ماناجير": "otelize.instrumenters.wrappers.otelize_context_manager.otelize_context_manager",
    "وتيليز_ينسترومينتيرس_ورابيرس_وتيليز_يتيرابل_وتيليز_يتيرابل": "otelize.instrumenters.wrappers.otelize_iterable.otelize_iterable",
    "وتيليز_ينفرا_إعداد_إعداد": "otelize.infra.config.Config",
    "وتيليز_ينفرا_إعداد_إعداد_جلب": "otelize.infra.config.Config.get",
    "وتيليز_ينفرا_إعداد_إعداد_سبان_اتريبوت_هل_ريداكتابل": "otelize.infra.config.Config.span_attribute_is_redactable",
    "وتيليز_ينفرا_تراسير_جلب_وتيل_تراسير": "otelize.infra.tracer.get_otel_tracer",
}

OTELIZE_CONSTS = {
    "وتيليز_ادابتيرس_وتيل_قيمة_كونفيرتير_وتيل_قيمة_كونفيرتير_افتراضي_ريداكتيد_بلاسيهولدير": "otelize.adapters.otel_value_converter.OtelValueConverter.DEFAULT_REDACTED_PLACEHOLDER",
    "وتيليز_ينفرا_إعداد_إعداد_نوثينج": "otelize.infra.config.Config.NOTHING",
    "وتيليز_ينفرا_إعداد_إعداد_وتيليز_SPAN_ريتورن_VALUE_IS_ينكلوديد": "otelize.infra.config.Config.OTELIZE_SPAN_RETURN_VALUE_IS_INCLUDED",
    "وتيليز_ينفرا_إعداد_إعداد_وتيليز_SPAN_ريداكتابل_اتريبوتيس": "otelize.infra.config.Config.OTELIZE_SPAN_REDACTABLE_ATTRIBUTES",
    "وتيليز_ينفرا_إعداد_إعداد_وتيليز_SPAN_ريداكتابل_اتريبوتيس_REGEX": "otelize.infra.config.Config.OTELIZE_SPAN_REDACTABLE_ATTRIBUTES_REGEX",
    "وتيليز_ينفرا_إعداد_إعداد_وتيليز_USE_EVENT_اتريبوتيس": "otelize.infra.config.Config.OTELIZE_USE_EVENT_ATTRIBUTES",
    "وتيليز_ينفرا_إعداد_إعداد_وتيليز_USE_SPAN_اتريبوتيس": "otelize.infra.config.Config.OTELIZE_USE_SPAN_ATTRIBUTES",
}

IMPORT_MODULES = ['otelize', 'otelize.adapters.otel_value_converter', 'otelize.infra.config', 'otelize.infra.tracer', 'otelize.instrumenters.decorators.otelize', 'otelize.instrumenters.decorators.span_filler', 'otelize.instrumenters.wrappers.otelize_context_manager', 'otelize.instrumenters.wrappers.otelize_iterable']
IMPORT_CHECK = r"(?<![\w.])(?:otelize)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OTELIZE_HELP = [
    "# otelize - مكتبة otelize للغة APL",
]

_OTELIZE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _otelize_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OTELIZE_CONSTS:
        return OTELIZE_CONSTS[word]
    if word in OTELIZE_FUNCS:
        return OTELIZE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OTELIZE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OTELIZE_TOKEN.sub(_otelize_replace, text)
