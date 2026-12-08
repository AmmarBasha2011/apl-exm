"""مولّد تلقائياً — مكتبة exm لـ APL.

مكتبة exm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية exm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXM_FUNCS = {
    "يكسم_سيكتيونس_جافا_بروسيس": "exm.sections.java.process",
    "يكسم_سيكتيونس_جافا_ينسور_جافا_فيرسيون": "exm.sections.java.ensureJavaVersion",
    "يكسم_سيكتيونس_مافين_بروسيس": "exm.sections.maven.process",
    "يكسم_سيكتيونس_ينف_بروسيس": "exm.sections.env.process",
    "يكسم_وتيلس_يكسبريسيون_يكسبريسيون_نص": "exm.utils.expression.ExpressionString",
    "يكسم_وتيلس_يكسبريسيون_يكسبريسيون_نص_جلب_يكسبريسيون_فروم_ينف": "exm.utils.expression.ExpressionString.getExpressionFromEnv",
    "يكسم_وتيلس_يكسبريسيون_يكسبريسيون_نص_يفالوات": "exm.utils.expression.ExpressionString.evaluate",
}

EXM_CONSTS = {
    "يكسم_كونست_سكريبت_DIR": "exm.const.SCRIPT_DIR",
}

IMPORT_MODULES = ['exm', 'exm.const', 'exm.sections.env', 'exm.sections.java', 'exm.sections.maven', 'exm.utils.expression']
IMPORT_CHECK = r"(?<![\w.])(?:exm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXM_HELP = [
    "# exm - مكتبة exm للغة APL",
]

_EXM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _exm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXM_CONSTS:
        return EXM_CONSTS[word]
    if word in EXM_FUNCS:
        return EXM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXM_TOKEN.sub(_exm_replace, text)
