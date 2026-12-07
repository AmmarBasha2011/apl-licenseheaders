"""مولّد تلقائياً — مكتبة licenseheaders لـ APL.

مكتبة licenseheaders للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية licenseheaders، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LICENSEHEADERS_FUNCS = {
    "ليسينسيهيديرس_افتح_اس_وريتابل": "licenseheaders.open_as_writable",
    "ليسينسيهيديرس_افتح_اس_وريتيبل": "licenseheaders.OpenAsWriteable",
    "ليسينسيهيديرس_اقرأ_تيمبلات": "licenseheaders.read_template",
    "ليسينسيهيديرس_اقرأ_ملف": "licenseheaders.read_file",
    "ليسينسيهيديرس_اقرأ_نوع_سيتينجس": "licenseheaders.read_type_settings",
    "ليسينسيهيديرس_بارس_كوماند_سطر": "licenseheaders.parse_command_line",
    "ليسينسيهيديرس_جلب_باثس": "licenseheaders.get_paths",
    "ليسينسيهيديرس_جلب_فيليس": "licenseheaders.get_files",
    "ليسينسيهيديرس_حدّث_ك_ستيل_كومينتس": "licenseheaders.update_c_style_comments",
    "ليسينسيهيديرس_فور_نوع": "licenseheaders.for_type",
    "ليسينسيهيديرس_قاموس_ارجس": "licenseheaders.DictArgs",
    "ليسينسيهيديرس_ماك_باكوب": "licenseheaders.make_backup",
    "ليسينسيهيديرس_مين": "licenseheaders.main",
}

LICENSEHEADERS_CONSTS = {
}

IMPORT_MODULES = ['licenseheaders']
IMPORT_CHECK = r"(?<![\w.])(?:licenseheaders)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LICENSEHEADERS_HELP = [
    "# licenseheaders - مكتبة licenseheaders للغة APL",
]

_LICENSEHEADERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _licenseheaders_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LICENSEHEADERS_CONSTS:
        return LICENSEHEADERS_CONSTS[word]
    if word in LICENSEHEADERS_FUNCS:
        return LICENSEHEADERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LICENSEHEADERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LICENSEHEADERS_TOKEN.sub(_licenseheaders_replace, text)
