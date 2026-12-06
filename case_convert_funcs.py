"""مولّد تلقائياً — مكتبة case_convert لـ APL.

مكتبة case_convert للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية case_convert، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CASE_CONVERT_FUNCS = {
    "كاس_كونفيرت_مين_باسكال_كاس": "case_convert.main.pascal_case",
    "كاس_كونفيرت_مين_سناك_كاس": "case_convert.main.snake_case",
    "كاس_كونفيرت_مين_كابيتال_كلمة": "case_convert.main.capital_word",
    "كاس_كونفيرت_مين_كاميل_كاس": "case_convert.main.camel_case",
    "كاس_كونفيرت_مين_كيباب_كاس": "case_convert.main.kebab_case",
    "كاس_كونفيرت_مين_وبير_كاس": "case_convert.main.upper_case",
}

CASE_CONVERT_CONSTS = {
}

IMPORT_MODULES = ['case_convert', 'case_convert.main']
IMPORT_CHECK = r"(?<![\w.])(?:case_convert)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CASE_CONVERT_HELP = [
    "# case_convert - مكتبة case_convert للغة APL",
]

_CASE_CONVERT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _case_convert_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CASE_CONVERT_CONSTS:
        return CASE_CONVERT_CONSTS[word]
    if word in CASE_CONVERT_FUNCS:
        return CASE_CONVERT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CASE_CONVERT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CASE_CONVERT_TOKEN.sub(_case_convert_replace, text)
