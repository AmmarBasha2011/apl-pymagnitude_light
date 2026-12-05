"""مولّد تلقائياً — مكتبة pymagnitude_light لـ APL.

مكتبة pymagnitudelight للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymagnitudelight، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMAGNITUDE_LIGHT_FUNCS = {
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة": "pymagnitudelight.framework.repoze.lru.LRUCache",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة_امسح": "pymagnitudelight.framework.repoze.lru.LRUCache.clear",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة_بوت": "pymagnitudelight.framework.repoze.lru.LRUCache.put",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة_جلب": "pymagnitudelight.framework.repoze.lru.LRUCache.get",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة_ينفاليدات": "pymagnitudelight.framework.repoze.lru.LRUCache.invalidate",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_الأقل_حديثاً_ذاكرة_مؤقتة": "pymagnitudelight.framework.repoze.lru.lru_cache",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة": "pymagnitudelight.framework.repoze.lru.Cache",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_امسح": "pymagnitudelight.framework.repoze.lru.Cache.clear",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_بوت": "pymagnitudelight.framework.repoze.lru.Cache.put",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_جلب": "pymagnitudelight.framework.repoze.lru.Cache.get",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير": "pymagnitudelight.framework.repoze.lru.CacheMaker",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير_امسح": "pymagnitudelight.framework.repoze.lru.CacheMaker.clear",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير_لروكاتش": "pymagnitudelight.framework.repoze.lru.CacheMaker.lrucache",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير_ميمويزيد": "pymagnitudelight.framework.repoze.lru.CacheMaker.memoized",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير_يكسبيرينج_لروكاتش": "pymagnitudelight.framework.repoze.lru.CacheMaker.expiring_lrucache",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ينفاليدات": "pymagnitudelight.framework.repoze.lru.Cache.invalidate",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة": "pymagnitudelight.framework.repoze.lru.UnboundedCache",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة_امسح": "pymagnitudelight.framework.repoze.lru.UnboundedCache.clear",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة_بوت": "pymagnitudelight.framework.repoze.lru.UnboundedCache.put",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة_جلب": "pymagnitudelight.framework.repoze.lru.UnboundedCache.get",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة_ينفاليدات": "pymagnitudelight.framework.repoze.lru.UnboundedCache.invalidate",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة": "pymagnitudelight.framework.repoze.lru.ExpiringLRUCache",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة_امسح": "pymagnitudelight.framework.repoze.lru.ExpiringLRUCache.clear",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة_بوت": "pymagnitudelight.framework.repoze.lru.ExpiringLRUCache.put",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة_جلب": "pymagnitudelight.framework.repoze.lru.ExpiringLRUCache.get",
    "بيماجنيتوديليغت_فراميورك_ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة_ينفاليدات": "pymagnitudelight.framework.repoze.lru.ExpiringLRUCache.invalidate",
    "بيماجنيتوديليغت_فيتوريزير_ماجنيتود": "pymagnitudelight.FeaturizerMagnitude",
    "بيماجنيتوديليغت_كونفيرتير_شاريد_حرف_نجرامس": "pymagnitudelight.converter_shared.char_ngrams",
    "بيماجنيتوديليغت_كونفيرتير_شاريد_فاست_مد_5_ملف": "pymagnitudelight.converter_shared.fast_md5_file",
    "بيماجنيتوديليغت_كونفيرتير_شاريد_مد_5_ملف": "pymagnitudelight.converter_shared.md5_file",
    "بيماجنيتوديليغت_كونفيرتير_شاريد_مفتاح_قائمة": "pymagnitudelight.converter_shared.KeyList",
    "بيماجنيتوديليغت_كونفيرتير_شاريد_نورم_ماتريكس": "pymagnitudelight.converter_shared.norm_matrix",
    "بيماجنيتوديليغت_كونفيرتير_شاريد_يباتش": "pymagnitudelight.converter_shared.ibatch",
    "بيماجنيتوديليغت_كونكاتيناتيد_ماجنيتود": "pymagnitudelight.ConcatenatedMagnitude",
    "بيماجنيتوديليغت_كونكاتيناتيد_ماجنيتود_كويري": "pymagnitudelight.ConcatenatedMagnitude.query",
    "بيماجنيتوديليغت_ماجنيتود": "pymagnitudelight.Magnitude",
    "بيماجنيتوديليغت_ماجنيتود_أغلق": "pymagnitudelight.Magnitude.close",
    "بيماجنيتوديليغت_ماجنيتود_جلب_فيكتورس_ماب": "pymagnitudelight.Magnitude.get_vectors_mmap",
    "بيماجنيتوديليغت_ماجنيتود_جلب_فيكتورس_ماب_باتش_جينيراتور": "pymagnitudelight.Magnitude.get_vectors_mmap_batch_generator",
    "بيماجنيتوديليغت_ماجنيتود_جلب_ميتا_تشونكس": "pymagnitudelight.Magnitude.get_meta_chunks",
    "بيماجنيتوديليغت_ماجنيتود_دويسنت_طابق": "pymagnitudelight.Magnitude.doesnt_match",
    "بيماجنيتوديليغت_ماجنيتود_ديستانك": "pymagnitudelight.Magnitude.distance",
    "بيماجنيتوديليغت_ماجنيتود_سقليت_3_كونيكت": "pymagnitudelight.Magnitude.sqlite3_connect",
    "بيماجنيتوديليغت_ماجنيتود_سيميلاريتي": "pymagnitudelight.Magnitude.similarity",
    "بيماجنيتوديليغت_ماجنيتود_فهرس": "pymagnitudelight.Magnitude.index",
    "بيماجنيتوديليغت_ماجنيتود_كلوسير_ثان": "pymagnitudelight.Magnitude.closer_than",
    "بيماجنيتوديليغت_ماجنيتود_كويري": "pymagnitudelight.Magnitude.query",
    "بيماجنيتوديليغت_ماجنيتود_موست_سيميلار": "pymagnitudelight.Magnitude.most_similar",
    "بيماجنيتوديليغت_ماجنيتود_موست_سيميلار_إلى_جيفين": "pymagnitudelight.Magnitude.most_similar_to_given",
    "بيماجنيتوديليغت_ماجنيتود_موست_سيميلار_كوسمول": "pymagnitudelight.Magnitude.most_similar_cosmul",
    "بيماجنيتوديليغت_ماجنيتود_وتيلس": "pymagnitudelight.MagnitudeUtils",
    "بيماجنيتوديليغت_ماجنيتود_وتيلس_إلى_كاتيجوريكال": "pymagnitudelight.MagnitudeUtils.to_categorical",
    "بيماجنيتوديليغت_ماجنيتود_وتيلس_باتشيفي": "pymagnitudelight.MagnitudeUtils.batchify",
    "بيماجنيتوديليغت_ماجنيتود_وتيلس_فروم_كاتيجوريكال": "pymagnitudelight.MagnitudeUtils.from_categorical",
    "بيماجنيتوديليغت_ماجنيتود_وتيلس_كلاس_ينكودينج": "pymagnitudelight.MagnitudeUtils.class_encoding",
    "بيماجنيتوديليغت_ماجنيتود_ونرول": "pymagnitudelight.Magnitude.unroll",
}

PYMAGNITUDE_LIGHT_CONSTS = {
    "بيماجنيتوديليغت_BOW": "pymagnitudelight.BOW",
    "بيماجنيتوديليغت_EOW": "pymagnitudelight.EOW",
    "بيماجنيتوديليغت_افتراضي_LRU_CACHE_SIZE": "pymagnitudelight.DEFAULT_LRU_CACHE_SIZE",
    "بيماجنيتوديليغت_افتراضي_NGRAM_END": "pymagnitudelight.DEFAULT_NGRAM_END",
    "بيماجنيتوديليغت_كونفيرتير_شاريد_BOW": "pymagnitudelight.converter_shared.BOW",
    "بيماجنيتوديليغت_كونفيرتير_شاريد_EOW": "pymagnitudelight.converter_shared.EOW",
    "بيماجنيتوديليغت_كونفيرتير_شاريد_افتراضي_NGRAM_BEG": "pymagnitudelight.converter_shared.DEFAULT_NGRAM_BEG",
    "بيماجنيتوديليغت_كونفيرتير_شاريد_افتراضي_NGRAM_END": "pymagnitudelight.converter_shared.DEFAULT_NGRAM_END",
    "بيماجنيتوديليغت_كونفيرتير_شاريد_افتراضي_بريسيسيون": "pymagnitudelight.converter_shared.DEFAULT_PRECISION",
    "بيماجنيتوديليغت_كونفيرتير_شاريد_سقليت_TOKEN_سبليتيرس": "pymagnitudelight.converter_shared.SQLITE_TOKEN_SPLITTERS",
    "بيماجنيتوديليغت_كونفيرتير_شاريد_كونفيرتير_فيرسيون": "pymagnitudelight.converter_shared.CONVERTER_VERSION",
    "بيماجنيتوديليغت_كونفيرتير_فيرسيون": "pymagnitudelight.CONVERTER_VERSION",
    "بيماجنيتوديليغت_ماجنيتود_BOW": "pymagnitudelight.Magnitude.BOW",
    "بيماجنيتوديليغت_ماجنيتود_EOW": "pymagnitudelight.Magnitude.EOW",
    "بيماجنيتوديليغت_ماجنيتود_MAX_KEY_طول_FOR_OOV_SIM": "pymagnitudelight.Magnitude.MAX_KEY_LENGTH_FOR_OOV_SIM",
    "بيماجنيتوديليغت_ماجنيتود_MAX_KEY_طول_FOR_STEM": "pymagnitudelight.Magnitude.MAX_KEY_LENGTH_FOR_STEM",
    "بيماجنيتوديليغت_ماجنيتود_NGRAM_BEG": "pymagnitudelight.Magnitude.NGRAM_BEG",
    "بيماجنيتوديليغت_ماجنيتود_NGRAM_END": "pymagnitudelight.Magnitude.NGRAM_END",
    "بيماجنيتوديليغت_ماجنيتود_RARE_CHAR": "pymagnitudelight.Magnitude.RARE_CHAR",
    "بيماجنيتوديليغت_ماجنيتود_سقليت_MAX_فاريابل_رقم": "pymagnitudelight.Magnitude.SQLITE_MAX_VARIABLE_NUMBER",
}

IMPORT_MODULES = ['pymagnitudelight', 'pymagnitudelight.converter_shared', 'pymagnitudelight.framework.repoze.lru']
IMPORT_CHECK = r"(?<![\w.])(?:pymagnitudelight)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMAGNITUDE_LIGHT_HELP = [
    "# pymagnitude_light - مكتبة pymagnitudelight للغة APL",
]

_PYMAGNITUDE_LIGHT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymagnitude_light_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMAGNITUDE_LIGHT_CONSTS:
        return PYMAGNITUDE_LIGHT_CONSTS[word]
    if word in PYMAGNITUDE_LIGHT_FUNCS:
        return PYMAGNITUDE_LIGHT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMAGNITUDE_LIGHT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMAGNITUDE_LIGHT_TOKEN.sub(_pymagnitude_light_replace, text)
