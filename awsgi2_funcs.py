"""مولّد تلقائياً — مكتبة awsgi2 لـ APL.

مكتبة awsgi2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية awsgi2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AWSGI2_FUNCS = {
    "اوسجي_2_أساس_بدء_ريسبونس": "awsgi2.base.StartResponse",
    "اوسجي_2_أساس_بدء_ريسبونس_بويلد_بودي": "awsgi2.base.StartResponse.build_body",
    "اوسجي_2_أساس_بدء_ريسبونس_ريسبونس": "awsgi2.base.StartResponse.response",
    "اوسجي_2_أساس_بدء_ريسبونس_وس_بيناري_ريسبونس": "awsgi2.base.StartResponse.use_binary_response",
    "اوسجي_2_غلاف_ريسبونس": "awsgi2.wrapper.response",
    "اوسجي_2_وتيليتيس_كلين_مسار_نص": "awsgi2.utilities.clean_path_string",
    "اوسجي_2_وتيليتيس_كونفيرت_ب_64": "awsgi2.utilities.convert_b64",
    "اوسجي_2_وسجينف_ينفيرون": "awsgi2.wsgienv.environ",
    "اوسجي_2_يمبل_بدء_ريسبونس_ELB": "awsgi2.impl.StartResponseELB",
    "اوسجي_2_يمبل_بدء_ريسبونس_ELB_ريسبونس": "awsgi2.impl.StartResponseELB.response",
    "اوسجي_2_يمبل_بدء_ريسبونس_GW": "awsgi2.impl.StartResponseGW",
    "اوسجي_2_يمبل_بدء_ريسبونس_GW_ريسبونس": "awsgi2.impl.StartResponseGW.response",
    "اوسجي_2_يمبل_سيليكت_يمبل": "awsgi2.impl.select_impl",
}

AWSGI2_CONSTS = {
    "اوسجي_2_غلاف_TYPE_تشيكينج": "awsgi2.wrapper.TYPE_CHECKING",
    "اوسجي_2_وسجينف_TYPE_تشيكينج": "awsgi2.wsgienv.TYPE_CHECKING",
    "اوسجي_2_يمبل_TYPE_تشيكينج": "awsgi2.impl.TYPE_CHECKING",
}

IMPORT_MODULES = ['awsgi2', 'awsgi2.base', 'awsgi2.impl', 'awsgi2.utilities', 'awsgi2.wrapper', 'awsgi2.wsgienv']
IMPORT_CHECK = r"(?<![\w.])(?:awsgi2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AWSGI2_HELP = [
    "# awsgi2 - مكتبة awsgi2 للغة APL",
]

_AWSGI2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _awsgi2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AWSGI2_CONSTS:
        return AWSGI2_CONSTS[word]
    if word in AWSGI2_FUNCS:
        return AWSGI2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AWSGI2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AWSGI2_TOKEN.sub(_awsgi2_replace, text)
