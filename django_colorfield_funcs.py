"""مولّد تلقائياً — مكتبة django_colorfield لـ APL.

مكتبة colorfield للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية colorfield، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_COLORFIELD_FUNCS = {
    "كولورفيلد_سيرياليزيرس_كولور_فيلد": "colorfield.serializers.ColorField",
    "كولورفيلد_سيرياليزيرس_كولور_فيلد_إلى_ينتيرنال_قيمة": "colorfield.serializers.ColorField.to_internal_value",
    "كولورفيلد_وتيلس_جلب_عشوائي_نص": "colorfield.utils.get_random_string",
    "كولورفيلد_وتيلس_جلب_يماج_باكجراوند_كولور": "colorfield.utils.get_image_background_color",
    "كولورفيلد_وتيلس_جلب_يماج_ملف_باكجراوند_كولور": "colorfield.utils.get_image_file_background_color",
}

DJANGO_COLORFIELD_CONSTS = {
}

IMPORT_MODULES = ['colorfield', 'colorfield.serializers', 'colorfield.utils']
IMPORT_CHECK = r"(?<![\w.])(?:colorfield)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_COLORFIELD_HELP = [
    "# django_colorfield - مكتبة colorfield للغة APL",
]

_DJANGO_COLORFIELD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_colorfield_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_COLORFIELD_CONSTS:
        return DJANGO_COLORFIELD_CONSTS[word]
    if word in DJANGO_COLORFIELD_FUNCS:
        return DJANGO_COLORFIELD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_COLORFIELD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_COLORFIELD_TOKEN.sub(_django_colorfield_replace, text)
