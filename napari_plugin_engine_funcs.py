"""مولّد تلقائياً — مكتبة napari_plugin_engine لـ APL.

مكتبة napari_plugin_engine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية napari_plugin_engine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NAPARI_PLUGIN_ENGINE_FUNCS = {
    "ناباري_بلوجين_ينجين_ديست_جلب_ديست": "napari_plugin_engine.dist.get_dist",
    "ناباري_بلوجين_ينجين_ديست_جلب_فيرسيون": "napari_plugin_engine.dist.get_version",
    "ناباري_بلوجين_ينجين_ديست_جلب_ميتاداتا": "napari_plugin_engine.dist.get_metadata",
    "ناباري_بلوجين_ينجين_ديست_ستاندارد_ميتاداتا": "napari_plugin_engine.dist.standard_metadata",
    "ناباري_بلوجين_ينجين_كاليرس_هوك_نتيجة": "napari_plugin_engine.callers.HookResult",
    "ناباري_بلوجين_ينجين_كاليرس_هوك_نتيجة_فروم_استدعاء": "napari_plugin_engine.callers.HookResult.from_call",
    "ناباري_بلوجين_ينجين_كاليرس_هوك_نتيجة_فورك_نتيجة": "napari_plugin_engine.callers.HookResult.force_result",
    "ناباري_بلوجين_ينجين_ماركيرس_هوك_سبيسيفيكاتيون_ماركير": "napari_plugin_engine.markers.HookSpecificationMarker",
    "ناباري_بلوجين_ينجين_ماركيرس_هوك_يمبليمينتاتيون_ماركير": "napari_plugin_engine.markers.HookImplementationMarker",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير": "napari_plugin_engine.manager.PluginManager",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_أضف_هوكال_مونيتورينج": "napari_plugin_engine.manager.PluginManager.add_hookcall_monitoring",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_أضف_هوكسبيكس": "napari_plugin_engine.manager.PluginManager.add_hookspecs",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_برون": "napari_plugin_engine.manager.PluginManager.prune",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_بلوجين_معلومات": "napari_plugin_engine.manager.PluginManager.plugin_info",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_تشيك_بيندينج": "napari_plugin_engine.manager.PluginManager.check_pending",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_تكرار_افيلابل": "napari_plugin_engine.manager.PluginManager.iter_available",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_جلب_اسم": "napari_plugin_engine.manager.PluginManager.get_name",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_جلب_ستاندارد_ميتاداتا": "napari_plugin_engine.manager.PluginManager.get_standard_metadata",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_جلب_ميتاداتا": "napari_plugin_engine.manager.PluginManager.get_metadata",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_جلب_هوكاليرس": "napari_plugin_engine.manager.PluginManager.get_hookcallers",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_جلب_يرورس": "napari_plugin_engine.manager.PluginManager.get_errors",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_ديسكوفير": "napari_plugin_engine.manager.PluginManager.discover",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_ديسكوفيري_بلوكيد": "napari_plugin_engine.manager.PluginManager.discovery_blocked",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_ريجيستير": "napari_plugin_engine.manager.PluginManager.register",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_ضبط_بلوكيد": "napari_plugin_engine.manager.PluginManager.set_blocked",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_قائمة_بلوجين_ميتاداتا": "napari_plugin_engine.manager.PluginManager.list_plugin_metadata",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_هل_بلوكيد": "napari_plugin_engine.manager.PluginManager.is_blocked",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_هل_ريجيستيريد": "napari_plugin_engine.manager.PluginManager.is_registered",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_ونريجيستير": "napari_plugin_engine.manager.PluginManager.unregister",
    "ناباري_بلوجين_ينجين_ماناجير_بلوجين_ماناجير_ينابل_تراسينج": "napari_plugin_engine.manager.PluginManager.enable_tracing",
    "ناباري_بلوجين_ينجين_ماناجير_تكرار_افيلابل_بلوجينس": "napari_plugin_engine.manager.iter_available_plugins",
    "ناباري_بلوجين_ينجين_ماناجير_تكرار_يمبليمينتاتيونس": "napari_plugin_engine.manager.iter_implementations",
    "ناباري_بلوجين_ينجين_ماناجير_تيمب_مسار_اديتيونس": "napari_plugin_engine.manager.temp_path_additions",
    "ناباري_بلوجين_ينجين_ماناجير_جلب_كانونيكال_اسم": "napari_plugin_engine.manager.get_canonical_name",
    "ناباري_بلوجين_ينجين_ماناجير_حمّل": "napari_plugin_engine.manager.load",
    "ناباري_بلوجين_ينجين_ماناجير_ينسور_ناميسباك": "napari_plugin_engine.manager.ensure_namespace",
    "ناباري_بلوجين_ينجين_هوكس_هوك_كالير": "napari_plugin_engine.hooks.HookCaller",
    "ناباري_بلوجين_ينجين_هوكس_هوك_كالير_استدعاء_هيستوريك": "napari_plugin_engine.hooks.HookCaller.call_historic",
    "ناباري_بلوجين_ينجين_هوكس_هوك_كالير_استدعاء_ويث_نتيجة_وبج": "napari_plugin_engine.hooks.HookCaller.call_with_result_obj",
    "ناباري_بلوجين_ينجين_هوكس_هوك_كالير_استدعاء_يكسترا": "napari_plugin_engine.hooks.HookCaller.call_extra",
    "ناباري_بلوجين_ينجين_هوكس_هوك_كالير_برينج_إلى_فرونت": "napari_plugin_engine.hooks.HookCaller.bring_to_front",
    "ناباري_بلوجين_ينجين_هوكس_هوك_كالير_جلب_بلوجين_يمبليمينتاتيون": "napari_plugin_engine.hooks.HookCaller.get_plugin_implementation",
    "ناباري_بلوجين_ينجين_هوكس_هوك_كالير_جلب_هوكيمبلس": "napari_plugin_engine.hooks.HookCaller.get_hookimpls",
    "ناباري_بلوجين_ينجين_هوكس_هوك_كالير_ديسابل_بلوجين": "napari_plugin_engine.hooks.HookCaller.disable_plugin",
    "ناباري_بلوجين_ينجين_هوكس_هوك_كالير_ضبط_سبيسيفيكاتيون": "napari_plugin_engine.hooks.HookCaller.set_specification",
    "ناباري_بلوجين_ينجين_هوكس_هوك_كالير_فهرس": "napari_plugin_engine.hooks.HookCaller.index",
    "ناباري_بلوجين_ينجين_هوكس_هوك_كالير_هل_هيستوريك": "napari_plugin_engine.hooks.HookCaller.is_historic",
    "ناباري_بلوجين_ينجين_هوكس_هوك_كالير_يملك_سبيك": "napari_plugin_engine.hooks.HookCaller.has_spec",
    "ناباري_بلوجين_ينجين_هوكس_هوك_كالير_ينابل_بلوجين": "napari_plugin_engine.hooks.HookCaller.enable_plugin",
    "ناباري_بلوجين_ينجين_يكسيبتيونس_بلوجين_استدعاء_خطأ": "napari_plugin_engine.exceptions.PluginCallError",
    "ناباري_بلوجين_ينجين_يكسيبتيونس_بلوجين_خطأ": "napari_plugin_engine.exceptions.PluginError",
    "ناباري_بلوجين_ينجين_يكسيبتيونس_بلوجين_خطأ_جلب": "napari_plugin_engine.exceptions.PluginError.get",
    "ناباري_بلوجين_ينجين_يكسيبتيونس_بلوجين_خطأ_سجل": "napari_plugin_engine.exceptions.PluginError.log",
    "ناباري_بلوجين_ينجين_يكسيبتيونس_بلوجين_خطأ_فورمات": "napari_plugin_engine.exceptions.PluginError.format",
    "ناباري_بلوجين_ينجين_يكسيبتيونس_بلوجين_خطأ_معلومات": "napari_plugin_engine.exceptions.PluginError.info",
    "ناباري_بلوجين_ينجين_يكسيبتيونس_بلوجين_ريجيستراتيون_خطأ": "napari_plugin_engine.exceptions.PluginRegistrationError",
    "ناباري_بلوجين_ينجين_يكسيبتيونس_بلوجين_فاليداتيون_خطأ": "napari_plugin_engine.exceptions.PluginValidationError",
    "ناباري_بلوجين_ينجين_يكسيبتيونس_بلوجين_يمبليمينتاتيون_خطأ": "napari_plugin_engine.exceptions.PluginImplementationError",
    "ناباري_بلوجين_ينجين_يكسيبتيونس_بلوجين_يمبورت_خطأ": "napari_plugin_engine.exceptions.PluginImportError",
    "ناباري_بلوجين_ينجين_يكسيبتيونس_هوك_استدعاء_خطأ": "napari_plugin_engine.exceptions.HookCallError",
    "ناباري_بلوجين_ينجين_يكسيبتيونس_يمبتي": "napari_plugin_engine.exceptions.Empty",
    "ناباري_بلوجين_ينجين_يمبليمينتاتيون_فارناميس": "napari_plugin_engine.implementation.varnames",
    "ناباري_بلوجين_ينجين_يمبليمينتاتيون_هوك_سبيسيفيكاتيون": "napari_plugin_engine.implementation.HookSpecification",
    "ناباري_بلوجين_ينجين_يمبليمينتاتيون_هوك_سبيسيفيكاتيون_فورمات_تاج": "napari_plugin_engine.implementation.HookSpecification.format_tag",
    "ناباري_بلوجين_ينجين_يمبليمينتاتيون_هوك_يمبليمينتاتيون": "napari_plugin_engine.implementation.HookImplementation",
    "ناباري_بلوجين_ينجين_يمبليمينتاتيون_هوك_يمبليمينتاتيون_فورمات_تاج": "napari_plugin_engine.implementation.HookImplementation.format_tag",
}

NAPARI_PLUGIN_ENGINE_CONSTS = {
    "ناباري_بلوجين_ينجين_يكسيبتيونس_TYPE_تشيكينج": "napari_plugin_engine.exceptions.TYPE_CHECKING",
    "ناباري_بلوجين_ينجين_يمبليمينتاتيون_هوك_سبيسيفيكاتيون_TAG_سوفيكس": "napari_plugin_engine.implementation.HookSpecification.TAG_SUFFIX",
    "ناباري_بلوجين_ينجين_يمبليمينتاتيون_هوك_يمبليمينتاتيون_TAG_سوفيكس": "napari_plugin_engine.implementation.HookImplementation.TAG_SUFFIX",
}

IMPORT_MODULES = ['napari_plugin_engine', 'napari_plugin_engine.callers', 'napari_plugin_engine.dist', 'napari_plugin_engine.exceptions', 'napari_plugin_engine.hooks', 'napari_plugin_engine.implementation', 'napari_plugin_engine.manager', 'napari_plugin_engine.markers']
IMPORT_CHECK = r"(?<![\w.])(?:napari_plugin_engine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NAPARI_PLUGIN_ENGINE_HELP = [
    "# napari_plugin_engine - مكتبة napari_plugin_engine للغة APL",
]

_NAPARI_PLUGIN_ENGINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _napari_plugin_engine_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NAPARI_PLUGIN_ENGINE_CONSTS:
        return NAPARI_PLUGIN_ENGINE_CONSTS[word]
    if word in NAPARI_PLUGIN_ENGINE_FUNCS:
        return NAPARI_PLUGIN_ENGINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NAPARI_PLUGIN_ENGINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NAPARI_PLUGIN_ENGINE_TOKEN.sub(_napari_plugin_engine_replace, text)
