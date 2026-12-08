"""مولّد تلقائياً — مكتبة passphera_core لـ APL.

مكتبة passphera_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية passphera_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PASSPHERA_CORE_FUNCS = {
    "باسفيرا_كور_وتيليتيس_تشيك_بروبيرتي_اسم": "passphera_core.utilities.check_property_name",
    "باسفيرا_كور_يكسيبتيونس_ينفاليد_بروبيرتي_اسم_استثناء": "passphera_core.exceptions.InvalidPropertyNameException",
    "باسفيرا_كور_ينتيتيس_جينيراتور": "passphera_core.entities.Generator",
    "باسفيرا_كور_ينتيتيس_جينيراتور_جلب_الجوريثم": "passphera_core.entities.Generator.get_algorithm",
    "باسفيرا_كور_ينتيتيس_جينيراتور_جلب_بروبيرتي": "passphera_core.entities.Generator.get_property",
    "باسفيرا_كور_ينتيتيس_جينيراتور_جلب_بروبيرتيس": "passphera_core.entities.Generator.get_properties",
    "باسفيرا_كور_ينتيتيس_جينيراتور_جلب_تشاراكتير_ريبلاسيمينت": "passphera_core.entities.Generator.get_character_replacement",
    "باسفيرا_كور_ينتيتيس_جينيراتور_جينيرات_باسورد": "passphera_core.entities.Generator.generate_password",
    "باسفيرا_كور_ينتيتيس_جينيراتور_ريسيت_بروبيرتي": "passphera_core.entities.Generator.reset_property",
    "باسفيرا_كور_ينتيتيس_جينيراتور_ريسيت_تشاراكتير_ريبلاسيمينت": "passphera_core.entities.Generator.reset_character_replacement",
    "باسفيرا_كور_ينتيتيس_جينيراتور_ضبط_بروبيرتي": "passphera_core.entities.Generator.set_property",
    "باسفيرا_كور_ينتيتيس_جينيراتور_ضبط_تشاراكتير_ريبلاسيمينت": "passphera_core.entities.Generator.set_character_replacement",
}

PASSPHERA_CORE_CONSTS = {
}

IMPORT_MODULES = ['passphera_core', 'passphera_core.entities', 'passphera_core.exceptions', 'passphera_core.utilities']
IMPORT_CHECK = r"(?<![\w.])(?:passphera_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PASSPHERA_CORE_HELP = [
    "# passphera_core - مكتبة passphera_core للغة APL",
]

_PASSPHERA_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _passphera_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PASSPHERA_CORE_CONSTS:
        return PASSPHERA_CORE_CONSTS[word]
    if word in PASSPHERA_CORE_FUNCS:
        return PASSPHERA_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PASSPHERA_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PASSPHERA_CORE_TOKEN.sub(_passphera_core_replace, text)
