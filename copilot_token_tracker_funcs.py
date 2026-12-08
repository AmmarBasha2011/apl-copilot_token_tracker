"""مولّد تلقائياً — مكتبة copilot_token_tracker لـ APL.

مكتبة tokentracker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tokentracker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COPILOT_TOKEN_TRACKER_FUNCS = {
    "توكينتراكير_بريسينج_بريسينج_كورينسي": "tokentracker.pricing.pricing_currency",
    "توكينتراكير_بريسينج_بريسينج_مسار_فور": "tokentracker.pricing.pricing_path_for",
    "توكينتراكير_بريسينج_بريميوم_ريكويست_معدل": "tokentracker.pricing.premium_request_rate",
    "توكينتراكير_بريسينج_حمّل_بريسينج": "tokentracker.pricing.load_pricing",
    "توكينتراكير_بريسينج_ديسكريب_كوست_ستراتيجي": "tokentracker.pricing.describe_cost_strategy",
    "توكينتراكير_بريسينج_موديل_بريسينج_فور": "tokentracker.pricing.model_pricing_for",
    "توكينتراكير_بريسينج_نورماليز_بريسينج": "tokentracker.pricing.normalize_pricing",
    "توكينتراكير_بريسينج_يستيمات_إجمالي_كورينسي_اماونت": "tokentracker.pricing.estimate_total_currency_amount",
    "توكينتراكير_بريسينج_يستيمات_كورينسي_اماونت": "tokentracker.pricing.estimate_currency_amount",
    "توكينتراكير_بريسينج_يستيمات_موديل_توكين_كوست": "tokentracker.pricing.estimate_model_token_cost",
    "توكينتراكير_بريسينج_يستيمات_موديل_رو_كورينسي_اماونت": "tokentracker.pricing.estimate_model_row_currency_amount",
    "توكينتراكير_بريسينج_يستيمات_موديل_كورينسي_اماونت": "tokentracker.pricing.estimate_model_currency_amount",
    "توكينتراكير_بريسينج_ينسور_بريسينج_ملف": "tokentracker.pricing.ensure_pricing_file",
    "توكينتراكير_داشبورد_بروجيكت_داشبورد_مسار": "tokentracker.dashboard.project_dashboard_path",
    "توكينتراكير_داشبورد_ريندير_داشبورد": "tokentracker.dashboard.render_dashboard",
    "توكينتراكير_ستوراج_فيتش_ديلي_بريكدون": "tokentracker.storage.fetch_daily_breakdown",
    "توكينتراكير_ستوراج_فيتش_ريبو_بريكدون": "tokentracker.storage.fetch_repo_breakdown",
    "توكينتراكير_ستوراج_فيتش_ريسينت_سيسيونس": "tokentracker.storage.fetch_recent_sessions",
    "توكينتراكير_ستوراج_فيتش_ساورك_بريكدون": "tokentracker.storage.fetch_source_breakdown",
    "توكينتراكير_ستوراج_فيتش_سوماري": "tokentracker.storage.fetch_summary",
    "توكينتراكير_ستوراج_فيتش_سيسيون_كوست_روس": "tokentracker.storage.fetch_session_cost_rows",
    "توكينتراكير_ستوراج_فيتش_موديل_بريكدون": "tokentracker.storage.fetch_model_breakdown",
    "توكينتراكير_ستوراج_كونيكت": "tokentracker.storage.connect",
    "توكينتراكير_ستوراج_وبسيرت_سيسيون": "tokentracker.storage.upsert_session",
    "توكينتراكير_ستوراج_يكسيستينج_سيسيون_متيميس": "tokentracker.storage.existing_session_mtimes",
    "توكينتراكير_فسكود_يمبورتير_بارس_فسكود_سيسيونس": "tokentracker.vscode_importer.parse_vscode_sessions",
    "توكينتراكير_فسكود_يمبورتير_تكرار_كل_فسكود_سيسيونس": "tokentracker.vscode_importer.iter_all_vscode_sessions",
    "توكينتراكير_فسكود_يمبورتير_ديسكوفير_فسكود_دب_باثس": "tokentracker.vscode_importer.discover_vscode_db_paths",
    "توكينتراكير_كلي_تزامن_سيسيونس": "tokentracker.cli.sync_sessions",
    "توكينتراكير_كلي_مين": "tokentracker.cli.main",
    "توكينتراكير_كلي_هاندل_تزامن": "tokentracker.cli.handle_sync",
    "توكينتراكير_كلي_هاندل_داشبورد": "tokentracker.cli.handle_dashboard",
    "توكينتراكير_كلي_هاندل_دوكتور": "tokentracker.cli.handle_doctor",
    "توكينتراكير_كلي_هاندل_سوماري": "tokentracker.cli.handle_summary",
    "توكينتراكير_كلي_هاندل_ونينستال": "tokentracker.cli.handle_uninstall",
    "توكينتراكير_كلي_هاندل_ينستال": "tokentracker.cli.handle_install",
    "توكينتراكير_موديلس_تزامن_نتيجة": "tokentracker.models.SyncResult",
    "توكينتراكير_موديلس_سيسيون_ميتريكس": "tokentracker.models.SessionMetrics",
    "توكينتراكير_موديلس_موديل_ميتريكس": "tokentracker.models.ModelMetrics",
    "توكينتراكير_يمبورتير_بارس_كومبليتيد_سيسيون": "tokentracker.importer.parse_completed_session",
    "توكينتراكير_يمبورتير_تكرار_كومبليتيد_سيسيونس": "tokentracker.importer.iter_completed_sessions",
    "توكينتراكير_يمبورتير_ديسكوفير_سيسيون_فيليس": "tokentracker.importer.discover_session_files",
}

COPILOT_TOKEN_TRACKER_CONSTS = {
    "توكينتراكير_بريسينج_افتراضي_USD_PER_بريميوم_ريكويست": "tokentracker.pricing.DEFAULT_USD_PER_PREMIUM_REQUEST",
    "توكينتراكير_فسكود_يمبورتير_توكينس_PER_CHAR": "tokentracker.vscode_importer.TOKENS_PER_CHAR",
}

IMPORT_MODULES = ['tokentracker', 'tokentracker.cli', 'tokentracker.dashboard', 'tokentracker.importer', 'tokentracker.models', 'tokentracker.pricing', 'tokentracker.storage', 'tokentracker.vscode_importer']
IMPORT_CHECK = r"(?<![\w.])(?:tokentracker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COPILOT_TOKEN_TRACKER_HELP = [
    "# copilot_token_tracker - مكتبة tokentracker للغة APL",
]

_COPILOT_TOKEN_TRACKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _copilot_token_tracker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COPILOT_TOKEN_TRACKER_CONSTS:
        return COPILOT_TOKEN_TRACKER_CONSTS[word]
    if word in COPILOT_TOKEN_TRACKER_FUNCS:
        return COPILOT_TOKEN_TRACKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COPILOT_TOKEN_TRACKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COPILOT_TOKEN_TRACKER_TOKEN.sub(_copilot_token_tracker_replace, text)
