"""مولّد تلقائياً — مكتبة rotating_proxies لـ APL.

مكتبة rotating_proxies للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rotating_proxies، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROTATING_PROXIES_FUNCS = {
    "روتاتينج_بروكسيز_انتهاء_بروكسي_حالة": "rotating_proxies.expire.ProxyState",
    "روتاتينج_بروكسيز_انتهاء_بروكسيس": "rotating_proxies.expire.Proxies",
    "روتاتينج_بروكسيز_انتهاء_بروكسيس_جلب_بروكسي": "rotating_proxies.expire.Proxies.get_proxy",
    "روتاتينج_بروكسيز_انتهاء_بروكسيس_جلب_عشوائي": "rotating_proxies.expire.Proxies.get_random",
    "روتاتينج_بروكسيز_انتهاء_بروكسيس_ريسيت": "rotating_proxies.expire.Proxies.reset",
    "روتاتينج_بروكسيز_انتهاء_بروكسيس_رينيمات": "rotating_proxies.expire.Proxies.reanimate",
    "روتاتينج_بروكسيز_انتهاء_بروكسيس_مارك_جود": "rotating_proxies.expire.Proxies.mark_good",
    "روتاتينج_بروكسيز_انتهاء_بروكسيس_مارك_ديد": "rotating_proxies.expire.Proxies.mark_dead",
    "روتاتينج_بروكسيز_انتهاء_يكسب_باكوف": "rotating_proxies.expire.exp_backoff",
    "روتاتينج_بروكسيز_انتهاء_يكسب_باكوف_فول_تذبذب": "rotating_proxies.expire.exp_backoff_full_jitter",
    "روتاتينج_بروكسيز_وتيلس_يكستراكت_بروكسي_هوستبورت": "rotating_proxies.utils.extract_proxy_hostport",
}

ROTATING_PROXIES_CONSTS = {
}

IMPORT_MODULES = ['rotating_proxies', 'rotating_proxies.expire', 'rotating_proxies.utils']
IMPORT_CHECK = r"(?<![\w.])(?:rotating_proxies)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROTATING_PROXIES_HELP = [
    "# rotating_proxies - مكتبة rotating_proxies للغة APL",
]

_ROTATING_PROXIES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rotating_proxies_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROTATING_PROXIES_CONSTS:
        return ROTATING_PROXIES_CONSTS[word]
    if word in ROTATING_PROXIES_FUNCS:
        return ROTATING_PROXIES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROTATING_PROXIES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROTATING_PROXIES_TOKEN.sub(_rotating_proxies_replace, text)
