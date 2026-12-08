"""مولّد تلقائياً — مكتبة python_okreport لـ APL.

مكتبة okreport للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية okreport، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_OKREPORT_FUNCS = {
    "وكريبورت_باراجراف": "okreport.Paragraph",
    "وكريبورت_باراجراف_بارس": "okreport.Paragraph.parse",
    "وكريبورت_ريبورت": "okreport.Report",
    "وكريبورت_ريبورت_جلب_تيمبلات": "okreport.Report.get_template",
    "وكريبورت_ريبورت_ريندير": "okreport.Report.render",
    "وكريبورت_فار": "okreport.Var",
    "وكريبورت_فار_بارس": "okreport.Var.parse",
    "وكريبورت_يماج": "okreport.Image",
    "وكريبورت_يماج_بارس": "okreport.Image.parse",
    "وكريبورت_يماج_جلب_ملف": "okreport.Image.get_file",
}

PYTHON_OKREPORT_CONSTS = {
}

IMPORT_MODULES = ['okreport']
IMPORT_CHECK = r"(?<![\w.])(?:okreport)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_OKREPORT_HELP = [
    "# python_okreport - مكتبة okreport للغة APL",
]

_PYTHON_OKREPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_okreport_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_OKREPORT_CONSTS:
        return PYTHON_OKREPORT_CONSTS[word]
    if word in PYTHON_OKREPORT_FUNCS:
        return PYTHON_OKREPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_OKREPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_OKREPORT_TOKEN.sub(_python_okreport_replace, text)
