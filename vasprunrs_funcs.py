"""مولّد تلقائياً — مكتبة vasprunrs لـ APL.

مكتبة vasprunrs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vasprunrs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VASPRUNRS_FUNCS = {
    "فاسبرونرس_بيماتجين_فاسبرونرس": "vasprunrs.pymatgen.Vasprunrs",
    "فاسبرونرس_بيماتجين_فاسبرونرس_جلب_باند_ستروكتور": "vasprunrs.pymatgen.Vasprunrs.get_band_structure",
    "فاسبرونرس_بيماتجين_فاسبرونرس_جلب_تراجيكتوري": "vasprunrs.pymatgen.Vasprunrs.get_trajectory",
    "فاسبرونرس_بيماتجين_فاسبرونرس_جلب_كومبليت_دوس": "vasprunrs.pymatgen.Vasprunrs.get_complete_dos",
    "فاسبرونرس_بيماتجين_فاسبرونرس_جلب_كومبوتيد_ينتري": "vasprunrs.pymatgen.Vasprunrs.get_computed_entry",
    "فاسبرونرس_بيماتجين_فاسبرونرس_كالكولات_يفيرمي": "vasprunrs.pymatgen.Vasprunrs.calculate_efermi",
}

VASPRUNRS_CONSTS = {
    "فاسبرونرس_بيماتجين_TYPE_تشيكينج": "vasprunrs.pymatgen.TYPE_CHECKING",
}

IMPORT_MODULES = ['vasprunrs', 'vasprunrs.pymatgen']
IMPORT_CHECK = r"(?<![\w.])(?:vasprunrs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VASPRUNRS_HELP = [
    "# vasprunrs - مكتبة vasprunrs للغة APL",
]

_VASPRUNRS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vasprunrs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VASPRUNRS_CONSTS:
        return VASPRUNRS_CONSTS[word]
    if word in VASPRUNRS_FUNCS:
        return VASPRUNRS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VASPRUNRS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VASPRUNRS_TOKEN.sub(_vasprunrs_replace, text)
