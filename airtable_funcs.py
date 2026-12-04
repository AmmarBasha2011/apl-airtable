"""مولّد تلقائياً — مكتبة airtable لـ APL.

مكتبة airtable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية airtable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIRTABLE_FUNCS = {
    "يرتابل_يرتابل_إنشاء_بيلود": "airtable.airtable.create_payload",
    "يرتابل_يرتابل_تابل": "airtable.airtable.Table",
    "يرتابل_يرتابل_تابل_إنشاء": "airtable.airtable.Table.create",
    "يرتابل_يرتابل_تابل_احذف": "airtable.airtable.Table.delete",
    "يرتابل_يرتابل_تابل_جلب": "airtable.airtable.Table.get",
    "يرتابل_يرتابل_تابل_حدّث": "airtable.airtable.Table.update",
    "يرتابل_يرتابل_تابل_حدّث_كل": "airtable.airtable.Table.update_all",
    "يرتابل_يرتابل_تابل_كرر": "airtable.airtable.Table.iterate",
    "يرتابل_يرتابل_تشيك_نص": "airtable.airtable.check_string",
    "يرتابل_يرتابل_تشيك_ينتيجير": "airtable.airtable.check_integer",
    "يرتابل_يرتابل_ريكورد": "airtable.airtable.Record",
    "يرتابل_يرتابل_ريكورد_جلب": "airtable.airtable.Record.get",
    "يرتابل_يرتابل_هل_نوت_نص": "airtable.airtable.IsNotString",
    "يرتابل_يرتابل_هل_نوت_ينتيجير": "airtable.airtable.IsNotInteger",
    "يرتابل_يرتابل_يرتابل": "airtable.airtable.Airtable",
    "يرتابل_يرتابل_يرتابل_إنشاء": "airtable.airtable.Airtable.create",
    "يرتابل_يرتابل_يرتابل_احذف": "airtable.airtable.Airtable.delete",
    "يرتابل_يرتابل_يرتابل_تابل": "airtable.airtable.Airtable.table",
    "يرتابل_يرتابل_يرتابل_جلب": "airtable.airtable.Airtable.get",
    "يرتابل_يرتابل_يرتابل_حدّث": "airtable.airtable.Airtable.update",
    "يرتابل_يرتابل_يرتابل_حدّث_كل": "airtable.airtable.Airtable.update_all",
    "يرتابل_يرتابل_يرتابل_خطأ": "airtable.airtable.AirtableError",
    "يرتابل_يرتابل_يرتابل_كرر": "airtable.airtable.Airtable.iterate",
}

AIRTABLE_CONSTS = {
    "يرتابل_يرتابل_API_URL": "airtable.airtable.API_URL",
    "يرتابل_يرتابل_API_فيرسيون": "airtable.airtable.API_VERSION",
}

IMPORT_MODULES = ['airtable', 'airtable.airtable']
IMPORT_CHECK = r"(?<![\w.])(?:airtable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIRTABLE_HELP = [
    "# airtable - مكتبة airtable للغة APL",
]

_AIRTABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _airtable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIRTABLE_CONSTS:
        return AIRTABLE_CONSTS[word]
    if word in AIRTABLE_FUNCS:
        return AIRTABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIRTABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIRTABLE_TOKEN.sub(_airtable_replace, text)
