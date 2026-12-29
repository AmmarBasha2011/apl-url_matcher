Last updated: 2026-12-06

# مكتبة url_matcher للغة APL

مكتبة url_matcher للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `url_matcher`.

## التثبيت

```
عمار مكتبة تحميل url_matcher
```

أو من داخل مشروعك:

```apl
استورد url_matcher
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `url_matcher`، فلازم تكون متسطبة:

```
pip install url-matcher
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 26، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ورل_ماتشير_باتيرنس_باتيرن_إلى_ورل` | `url_matcher.patterns.pattern_to_url` | دالة |
| `ورل_ماتشير_باتيرنس_باتيرن_ماتشير` | `url_matcher.patterns.PatternMatcher` | دالة |
| `ورل_ماتشير_باتيرنس_باتيرن_ماتشير_طابق` | `url_matcher.patterns.PatternMatcher.match` | دالة |
| `ورل_ماتشير_باتيرنس_بارس_صف` | `url_matcher.patterns.ParseTuple` | دالة |
| `ورل_ماتشير_باتيرنس_جلب_باتيرن_دومين` | `url_matcher.patterns.get_pattern_domain` | دالة |
| `ورل_ماتشير_باتيرنس_قسّم_دومين_بورت` | `url_matcher.patterns.split_domain_port` | دالة |
| `ورل_ماتشير_باتيرنس_نورماليز_نيتلوك_اند_ستشيما` | `url_matcher.patterns.normalize_netloc_and_schema` | دالة |
| `ورل_ماتشير_باتيرنس_هيرارتشيكال_نص` | `url_matcher.patterns.hierarchical_str` | دالة |
| `ورل_ماتشير_ماتشير_URL_ماتشير` | `url_matcher.matcher.URLMatcher` | دالة |
| `ورل_ماتشير_ماتشير_URL_ماتشير_أضف_ور_حدّث` | `url_matcher.matcher.URLMatcher.add_or_update` | دالة |
| `ورل_ماتشير_ماتشير_URL_ماتشير_احذف` | `url_matcher.matcher.URLMatcher.remove` | دالة |
| `ورل_ماتشير_ماتشير_URL_ماتشير_جلب` | `url_matcher.matcher.URLMatcher.get` | دالة |
| `ورل_ماتشير_ماتشير_URL_ماتشير_طابق` | `url_matcher.matcher.URLMatcher.match` | دالة |
| `ورل_ماتشير_ماتشير_URL_ماتشير_طابق_كل` | `url_matcher.matcher.URLMatcher.match_all` | دالة |
| `ورل_ماتشير_ماتشير_URL_ماتشير_طابق_ونيفيرسال` | `url_matcher.matcher.URLMatcher.match_universal` | دالة |
| `ورل_ماتشير_ماتشير_باتيرنس` | `url_matcher.matcher.Patterns` | دالة |
| `ورل_ماتشير_ماتشير_باتيرنس_جلب_دومينس` | `url_matcher.matcher.Patterns.get_domains` | دالة |
| `ورل_ماتشير_ماتشير_باتيرنس_جلب_ينكلوديس_فور` | `url_matcher.matcher.Patterns.get_includes_for` | دالة |
| `ورل_ماتشير_ماتشير_باتيرنس_جلب_ينكلوديس_ويثاوت_دومين` | `url_matcher.matcher.Patterns.get_includes_without_domain` | دالة |
| `ورل_ماتشير_ماتشير_باتيرنس_كل_ينكلوديس_هاف_دومين` | `url_matcher.matcher.Patterns.all_includes_have_domain` | دالة |
| `ورل_ماتشير_ماتشير_باتيرنس_ماتشير` | `url_matcher.matcher.PatternsMatcher` | دالة |
| `ورل_ماتشير_ماتشير_باتيرنس_ماتشير_طابق` | `url_matcher.matcher.PatternsMatcher.match` | دالة |
| `ورل_ماتشير_ماتشير_باتيرنس_هل_ونيفيرسال_باتيرن` | `url_matcher.matcher.Patterns.is_universal_pattern` | دالة |
| `ورل_ماتشير_ماتشير_تضمين_باتيرنس_ويثاوت_دومين_خطأ` | `url_matcher.matcher.IncludePatternsWithoutDomainError` | دالة |
| `ورل_ماتشير_وتيل_هل_ابسولوت` | `url_matcher.util.is_absolute` | دالة |
| `ورل_ماتشير_يكسامبل_أضف_باتيرنس` | `url_matcher.example.add_patterns` | دالة |
| `ورل_ماتشير_يكسامبل_N_URLS` | `url_matcher.example.N_URLS` | ثابت |
| `ورل_ماتشير_يكسامبل_N_دومينس` | `url_matcher.example.N_DOMAINS` | ثابت |
