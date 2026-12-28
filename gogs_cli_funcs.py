"""مولّد تلقائياً — مكتبة gogs_cli لـ APL.

مكتبة gogs_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gogs_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GOGS_CLI_FUNCS = {
    "مكتبة_جوجس_كلي_CLI": "gogs_cli.gogs_cli.CLI",
    "مكتبة_جوجس_كلي_CLI_إنشاء_بارسير": "gogs_cli.gogs_cli.CLI.create_parser",
    "مكتبة_جوجس_كلي_CLI_إنشاء_ريبوسيتوري": "gogs_cli.gogs_cli.CLI.create_repository",
    "مكتبة_جوجس_كلي_CLI_احذف_ريبوسيتوري": "gogs_cli.gogs_cli.CLI.delete_repository",
    "مكتبة_جوجس_كلي_CLI_حدّث_إعداد_فروم_ارجس": "gogs_cli.gogs_cli.CLI.update_config_from_args",
    "مكتبة_جوجس_كلي_CLI_شغّل_اسينك": "gogs_cli.gogs_cli.CLI.run_async",
    "مكتبة_جوجس_كلي_CLI_شغّل_تزامن": "gogs_cli.gogs_cli.CLI.run_sync",
    "مكتبة_جوجس_كلي_CLI_قائمة_ريبوسيتوريس": "gogs_cli.gogs_cli.CLI.list_repositories",
    "مكتبة_جوجس_كلي_CLI_كلون_ريبوسيتوري": "gogs_cli.gogs_cli.CLI.clone_repository",
    "مكتبة_جوجس_كلي_CLI_ميجرات_ريبوسيتوري": "gogs_cli.gogs_cli.CLI.migrate_repository",
    "مكتبة_جوجس_كلي_CLI_هاندل_إعداد_كوماند": "gogs_cli.gogs_cli.CLI.handle_config_command",
    "مكتبة_جوجس_كلي_CLI_هاندل_ريبو_كوماند": "gogs_cli.gogs_cli.CLI.handle_repo_command",
    "مكتبة_جوجس_كلي_CLI_هاندل_وسير_كوماند": "gogs_cli.gogs_cli.CLI.handle_user_command",
    "مكتبة_جوجس_كلي_جوجس_API": "gogs_cli.gogs_cli.GogsAPI",
    "مكتبة_جوجس_كلي_جوجس_API_أغلق": "gogs_cli.gogs_cli.GogsAPI.close",
    "مكتبة_جوجس_كلي_جوجس_API_إنشاء_ريبوسيتوري": "gogs_cli.gogs_cli.GogsAPI.create_repository",
    "مكتبة_جوجس_كلي_جوجس_API_احذف_ريبوسيتوري": "gogs_cli.gogs_cli.GogsAPI.delete_repository",
    "مكتبة_جوجس_كلي_جوجس_API_جلب_ريبوسيتوري_معلومات": "gogs_cli.gogs_cli.GogsAPI.get_repository_info",
    "مكتبة_جوجس_كلي_جوجس_API_جلب_سيسيون": "gogs_cli.gogs_cli.GogsAPI.get_session",
    "مكتبة_جوجس_كلي_جوجس_API_جلب_كورينت_وسير": "gogs_cli.gogs_cli.GogsAPI.get_current_user",
    "مكتبة_جوجس_كلي_جوجس_API_قائمة_ريبوسيتوريس": "gogs_cli.gogs_cli.GogsAPI.list_repositories",
    "مكتبة_جوجس_كلي_جوجس_API_ميجرات_ريبوسيتوري": "gogs_cli.gogs_cli.GogsAPI.migrate_repository",
    "مكتبة_جوجس_كلي_جوجس_إعداد": "gogs_cli.gogs_cli.GogsConfig",
    "مكتبة_جوجس_كلي_جيت_وبيراتيونس": "gogs_cli.gogs_cli.GitOperations",
    "مكتبة_جوجس_كلي_جيت_وبيراتيونس_تشيك_جيت_افيلابل": "gogs_cli.gogs_cli.GitOperations.check_git_available",
    "مكتبة_جوجس_كلي_جيت_وبيراتيونس_كلون_ريبوسيتوري": "gogs_cli.gogs_cli.GitOperations.clone_repository",
    "مكتبة_جوجس_كلي_كوستوم_ريتش_هيلب_فورماتير": "gogs_cli.gogs_cli.CustomRichHelpFormatter",
    "مكتبة_جوجس_كلي_مين": "gogs_cli.gogs_cli.main",
}

GOGS_CLI_CONSTS = {
    "مكتبة_جوجس_كلي_RICH_افيلابل": "gogs_cli.gogs_cli.RICH_AVAILABLE",
    "مكتبة_جوجس_كلي_إعداد_افيلابل": "gogs_cli.gogs_cli.CONFIG_AVAILABLE",
    "مكتبة_جوجس_كلي_كليبورد_افيلابل": "gogs_cli.gogs_cli.CLIPBOARD_AVAILABLE",
}

IMPORT_MODULES = ['gogs_cli', 'gogs_cli.gogs_cli']
IMPORT_CHECK = r"(?<![\w.])(?:gogs_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GOGS_CLI_HELP = [
    "# gogs_cli - مكتبة gogs_cli للغة APL",
]

_GOGS_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gogs_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GOGS_CLI_CONSTS:
        return GOGS_CLI_CONSTS[word]
    if word in GOGS_CLI_FUNCS:
        return GOGS_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GOGS_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GOGS_CLI_TOKEN.sub(_gogs_cli_replace, text)
