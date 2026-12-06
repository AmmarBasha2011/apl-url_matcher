"""مولّد تلقائياً — مكتبة url_matcher لـ APL.

مكتبة url_matcher للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية url_matcher، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

URL_MATCHER_FUNCS = {
    "ورل_ماتشير_باتيرنس_باتيرن_إلى_ورل": "url_matcher.patterns.pattern_to_url",
    "ورل_ماتشير_باتيرنس_باتيرن_ماتشير": "url_matcher.patterns.PatternMatcher",
    "ورل_ماتشير_باتيرنس_باتيرن_ماتشير_طابق": "url_matcher.patterns.PatternMatcher.match",
    "ورل_ماتشير_باتيرنس_بارس_صف": "url_matcher.patterns.ParseTuple",
    "ورل_ماتشير_باتيرنس_جلب_باتيرن_دومين": "url_matcher.patterns.get_pattern_domain",
    "ورل_ماتشير_باتيرنس_قسّم_دومين_بورت": "url_matcher.patterns.split_domain_port",
    "ورل_ماتشير_باتيرنس_نورماليز_نيتلوك_اند_ستشيما": "url_matcher.patterns.normalize_netloc_and_schema",
    "ورل_ماتشير_باتيرنس_هيرارتشيكال_نص": "url_matcher.patterns.hierarchical_str",
    "ورل_ماتشير_ماتشير_URL_ماتشير": "url_matcher.matcher.URLMatcher",
    "ورل_ماتشير_ماتشير_URL_ماتشير_أضف_ور_حدّث": "url_matcher.matcher.URLMatcher.add_or_update",
    "ورل_ماتشير_ماتشير_URL_ماتشير_احذف": "url_matcher.matcher.URLMatcher.remove",
    "ورل_ماتشير_ماتشير_URL_ماتشير_جلب": "url_matcher.matcher.URLMatcher.get",
    "ورل_ماتشير_ماتشير_URL_ماتشير_طابق": "url_matcher.matcher.URLMatcher.match",
    "ورل_ماتشير_ماتشير_URL_ماتشير_طابق_كل": "url_matcher.matcher.URLMatcher.match_all",
    "ورل_ماتشير_ماتشير_URL_ماتشير_طابق_ونيفيرسال": "url_matcher.matcher.URLMatcher.match_universal",
    "ورل_ماتشير_ماتشير_باتيرنس": "url_matcher.matcher.Patterns",
    "ورل_ماتشير_ماتشير_باتيرنس_جلب_دومينس": "url_matcher.matcher.Patterns.get_domains",
    "ورل_ماتشير_ماتشير_باتيرنس_جلب_ينكلوديس_فور": "url_matcher.matcher.Patterns.get_includes_for",
    "ورل_ماتشير_ماتشير_باتيرنس_جلب_ينكلوديس_ويثاوت_دومين": "url_matcher.matcher.Patterns.get_includes_without_domain",
    "ورل_ماتشير_ماتشير_باتيرنس_كل_ينكلوديس_هاف_دومين": "url_matcher.matcher.Patterns.all_includes_have_domain",
    "ورل_ماتشير_ماتشير_باتيرنس_ماتشير": "url_matcher.matcher.PatternsMatcher",
    "ورل_ماتشير_ماتشير_باتيرنس_ماتشير_طابق": "url_matcher.matcher.PatternsMatcher.match",
    "ورل_ماتشير_ماتشير_باتيرنس_هل_ونيفيرسال_باتيرن": "url_matcher.matcher.Patterns.is_universal_pattern",
    "ورل_ماتشير_ماتشير_تضمين_باتيرنس_ويثاوت_دومين_خطأ": "url_matcher.matcher.IncludePatternsWithoutDomainError",
    "ورل_ماتشير_وتيل_هل_ابسولوت": "url_matcher.util.is_absolute",
    "ورل_ماتشير_يكسامبل_أضف_باتيرنس": "url_matcher.example.add_patterns",
}

URL_MATCHER_CONSTS = {
    "ورل_ماتشير_يكسامبل_N_URLS": "url_matcher.example.N_URLS",
    "ورل_ماتشير_يكسامبل_N_دومينس": "url_matcher.example.N_DOMAINS",
}

IMPORT_MODULES = ['url_matcher', 'url_matcher.example', 'url_matcher.matcher', 'url_matcher.patterns', 'url_matcher.util']
IMPORT_CHECK = r"(?<![\w.])(?:url_matcher)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

URL_MATCHER_HELP = [
    "# url_matcher - مكتبة url_matcher للغة APL",
]

_URL_MATCHER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _url_matcher_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in URL_MATCHER_CONSTS:
        return URL_MATCHER_CONSTS[word]
    if word in URL_MATCHER_FUNCS:
        return URL_MATCHER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def URL_MATCHER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _URL_MATCHER_TOKEN.sub(_url_matcher_replace, text)
