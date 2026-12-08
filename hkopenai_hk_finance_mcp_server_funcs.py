"""مولّد تلقائياً — مكتبة hkopenai_hk_finance_mcp_server لـ APL.

مكتبة hkopenai للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hkopenai، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HKOPENAI_HK_FINANCE_MCP_SERVER_FUNCS = {
    "هكوبيني_هك_فينانك_مكب_سيرفير_اب_إنشاء_مكب_سيرفير": "hkopenai.hk_finance_mcp_server.app.create_mcp_server",
    "هكوبيني_هك_فينانك_مكب_سيرفير_اب_مين": "hkopenai.hk_finance_mcp_server.app.main",
    "هكوبيني_هك_فينانك_مكب_سيرفير_تول_بوسينيس_ريج_جلب_بوسينيس_إحصاءات": "hkopenai.hk_finance_mcp_server.tool_business_reg.get_business_stats",
    "هكوبيني_هك_فينانك_مكب_سيرفير_تول_بوسينيس_ريج_فيتش_بوسينيس_ريتورنس_بيانات": "hkopenai.hk_finance_mcp_server.tool_business_reg.fetch_business_returns_data",
    "هكوبيني_هك_فينانك_مكب_سيرفير_تول_كريديت_كارد_جلب_كريديت_كارد_إحصاءات": "hkopenai.hk_finance_mcp_server.tool_credit_card.get_credit_card_stats",
    "هكوبيني_هك_فينانك_مكب_سيرفير_تول_كريديت_كارد_جلب_كريديت_كارد_هوتلينيس": "hkopenai.hk_finance_mcp_server.tool_credit_card.get_credit_card_hotlines",
    "هكوبيني_هك_فينانك_مكب_سيرفير_تول_كريديت_كارد_فيتش_كريديت_كارد_بيانات": "hkopenai.hk_finance_mcp_server.tool_credit_card.fetch_credit_card_data",
    "هكوبيني_هك_فينانك_مكب_سيرفير_تول_كريديت_كارد_فيتش_كريديت_كارد_هوتلينيس": "hkopenai.hk_finance_mcp_server.tool_credit_card.fetch_credit_card_hotlines",
    "هكوبيني_هك_فينانك_مكب_سيرفير_تول_كوين_كارت_جلب_كوين_كارت_ستشيدول": "hkopenai.hk_finance_mcp_server.tool_coin_cart.get_coin_cart_schedule",
    "هكوبيني_هك_فينانك_مكب_سيرفير_تول_كوين_كارت_فيتش_كوين_كارت_ستشيدول": "hkopenai.hk_finance_mcp_server.tool_coin_cart.fetch_coin_cart_schedule",
    "هكوبيني_هك_فينانك_مكب_سيرفير_تول_نيج_ريسيدينت_مورتجاج_جلب_نيج_يكويتي_إحصاءات": "hkopenai.hk_finance_mcp_server.tool_neg_resident_mortgage.get_neg_equity_stats",
    "هكوبيني_هك_فينانك_مكب_سيرفير_تول_نيج_ريسيدينت_مورتجاج_فيتش_نيج_يكويتي_بيانات": "hkopenai.hk_finance_mcp_server.tool_neg_resident_mortgage.fetch_neg_equity_data",
    "هكوبيني_هك_فينانك_مكب_سيرفير_تول_هكما_تيندير_جلب_تيندير_ينفيتاتيونس": "hkopenai.hk_finance_mcp_server.tool_hkma_tender.get_tender_invitations",
    "هكوبيني_هك_فينانك_مكب_سيرفير_تول_هكما_تيندير_فيتش_تيندير_ينفيتاتيونس": "hkopenai.hk_finance_mcp_server.tool_hkma_tender.fetch_tender_invitations",
}

HKOPENAI_HK_FINANCE_MCP_SERVER_CONSTS = {
}

IMPORT_MODULES = ['hkopenai', 'hkopenai.hk_finance_mcp_server.app', 'hkopenai.hk_finance_mcp_server.tool_business_reg', 'hkopenai.hk_finance_mcp_server.tool_coin_cart', 'hkopenai.hk_finance_mcp_server.tool_credit_card', 'hkopenai.hk_finance_mcp_server.tool_hkma_tender', 'hkopenai.hk_finance_mcp_server.tool_neg_resident_mortgage']
IMPORT_CHECK = r"(?<![\w.])(?:hkopenai)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HKOPENAI_HK_FINANCE_MCP_SERVER_HELP = [
    "# hkopenai_hk_finance_mcp_server - مكتبة hkopenai للغة APL",
]

_HKOPENAI_HK_FINANCE_MCP_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hkopenai_hk_finance_mcp_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HKOPENAI_HK_FINANCE_MCP_SERVER_CONSTS:
        return HKOPENAI_HK_FINANCE_MCP_SERVER_CONSTS[word]
    if word in HKOPENAI_HK_FINANCE_MCP_SERVER_FUNCS:
        return HKOPENAI_HK_FINANCE_MCP_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HKOPENAI_HK_FINANCE_MCP_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HKOPENAI_HK_FINANCE_MCP_SERVER_TOKEN.sub(_hkopenai_hk_finance_mcp_server_replace, text)
