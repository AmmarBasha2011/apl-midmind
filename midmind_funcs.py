"""مولّد تلقائياً — مكتبة midmind لـ APL.

مكتبة midmind للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية midmind، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MIDMIND_FUNCS = {
    "ميدميند_برومبت_بويلدير_برومبت_بويلدير": "midmind.prompt_builder.PromptBuilder",
    "ميدميند_برومبت_بويلدير_برومبت_بويلدير_بويلد": "midmind.prompt_builder.PromptBuilder.build",
    "ميدميند_برومبت_بويلدير_برومبت_بويلدير_ضبط_تاسك": "midmind.prompt_builder.PromptBuilder.set_task",
    "ميدميند_برومبت_بويلدير_برومبت_بويلدير_ضبط_كونتيكست": "midmind.prompt_builder.PromptBuilder.set_context",
    "ميدميند_برومبت_بويلدير_برومبت_بويلدير_ضبط_ينستروكتيونس": "midmind.prompt_builder.PromptBuilder.set_instructions",
    "ميدميند_برومبت_تيمبلاتيس_برومبت_تيمبلاتيس": "midmind.prompt_templates.PromptTemplates",
    "ميدميند_برومبت_تيمبلاتيس_برومبت_تيمبلاتيس_ريسونينج": "midmind.prompt_templates.PromptTemplates.reasoning",
    "ميدميند_برومبت_تيمبلاتيس_برومبت_تيمبلاتيس_سوماريزاتيون": "midmind.prompt_templates.PromptTemplates.summarization",
    "ميدميند_برومبت_تيمبلاتيس_برومبت_تيمبلاتيس_كلاسيفيكاتيون": "midmind.prompt_templates.PromptTemplates.classification",
    "ميدميند_برومبت_فاليداتور_برومبت_فاليداتور": "midmind.prompt_validator.PromptValidator",
    "ميدميند_برومبت_فاليداتور_برومبت_فاليداتور_تشيك_طول": "midmind.prompt_validator.PromptValidator.check_length",
    "ميدميند_برومبت_فاليداتور_برومبت_فاليداتور_فاليدات": "midmind.prompt_validator.PromptValidator.validate",
    "ميدميند_برومبت_فاليداتور_برومبت_فاليداتور_يملك_ينستروكتيون": "midmind.prompt_validator.PromptValidator.has_instruction",
}

MIDMIND_CONSTS = {
}

IMPORT_MODULES = ['midmind', 'midmind.prompt_builder', 'midmind.prompt_templates', 'midmind.prompt_validator']
IMPORT_CHECK = r"(?<![\w.])(?:midmind)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MIDMIND_HELP = [
    "# midmind - مكتبة midmind للغة APL",
]

_MIDMIND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _midmind_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MIDMIND_CONSTS:
        return MIDMIND_CONSTS[word]
    if word in MIDMIND_FUNCS:
        return MIDMIND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MIDMIND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MIDMIND_TOKEN.sub(_midmind_replace, text)
