"""مولّد تلقائياً — مكتبة cloudconvert لـ APL.

مكتبة cloudconvert للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cloudconvert، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLOUDCONVERT_FUNCS = {
    "كلاودكونفيرت_افتراضي": "cloudconvert.default",
    "كلاودكونفيرت_تاسك_إعادة_محاولة": "cloudconvert.task.Retry",
    "كلاودكونفيرت_تاسك_إعادة_محاولة_إعادة_محاولة": "cloudconvert.task.Retry.retry",
    "كلاودكونفيرت_تاسك_تاسك": "cloudconvert.task.Task",
    "كلاودكونفيرت_تاسك_كانسيل": "cloudconvert.task.Cancel",
    "كلاودكونفيرت_تاسك_كانسيل_كانسيل": "cloudconvert.task.Cancel.cancel",
    "كلاودكونفيرت_تاسك_وبلود": "cloudconvert.task.Upload",
    "كلاودكونفيرت_تاسك_وبلود_وبلود": "cloudconvert.task.Upload.upload",
    "كلاودكونفيرت_جوب_جوب": "cloudconvert.job.Job",
    "كلاودكونفيرت_جوب_جوب_إنشاء": "cloudconvert.job.Job.create",
    "كلاودكونفيرت_ريساورك_إنشاء": "cloudconvert.resource.Create",
    "كلاودكونفيرت_ريساورك_إنشاء_إنشاء": "cloudconvert.resource.Create.create",
    "كلاودكونفيرت_ريساورك_احذف": "cloudconvert.resource.Delete",
    "كلاودكونفيرت_ريساورك_احذف_احذف": "cloudconvert.resource.Delete.delete",
    "كلاودكونفيرت_ريساورك_انتظار": "cloudconvert.resource.Wait",
    "كلاودكونفيرت_ريساورك_انتظار_انتظار": "cloudconvert.resource.Wait.wait",
    "كلاودكونفيرت_ريساورك_جد": "cloudconvert.resource.Find",
    "كلاودكونفيرت_ريساورك_جد_جد": "cloudconvert.resource.Find.find",
    "كلاودكونفيرت_ريساورك_ريساورك": "cloudconvert.resource.Resource",
    "كلاودكونفيرت_ريساورك_ريساورك_إلى_جسون": "cloudconvert.resource.Resource.to_json",
    "كلاودكونفيرت_ريساورك_ريساورك_إلى_قاموس": "cloudconvert.resource.Resource.to_dict",
    "كلاودكونفيرت_ريساورك_ريساورك_جينيرات_ريكويست_يد": "cloudconvert.resource.Resource.generate_request_id",
    "كلاودكونفيرت_ريساورك_ريساورك_سوكسيس": "cloudconvert.resource.Resource.success",
    "كلاودكونفيرت_ريساورك_ريساورك_كونفيرت": "cloudconvert.resource.Resource.convert",
    "كلاودكونفيرت_ريساورك_ريساورك_ميرج": "cloudconvert.resource.Resource.merge",
    "كلاودكونفيرت_ريساورك_ريساورك_هتب_هيديرس": "cloudconvert.resource.Resource.http_headers",
    "كلاودكونفيرت_ريساورك_شو": "cloudconvert.resource.Show",
    "كلاودكونفيرت_ريساورك_شو_شو": "cloudconvert.resource.Show.show",
    "كلاودكونفيرت_ريساورك_قائمة": "cloudconvert.resource.List",
    "كلاودكونفيرت_ريساورك_قائمة_كل": "cloudconvert.resource.List.all",
    "كلاودكونفيرت_سيجنيد_ورل_سيجنيد_ورل": "cloudconvert.signed_url.SignedUrl",
    "كلاودكونفيرت_سيجنيد_ورل_سيجنيد_ورل_سيجن": "cloudconvert.signed_url.SignedUrl.sign",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_افتراضي_كلينت": "cloudconvert.cloudconvertrestclient.default_client",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_دونلود": "cloudconvert.cloudconvertrestclient.download",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_ضبط_إعداد": "cloudconvert.cloudconvertrestclient.set_config",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت": "cloudconvert.cloudconvertrestclient.CloudConvertRestClient",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_احذف": "cloudconvert.cloudconvertrestclient.CloudConvertRestClient.delete",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_افتراضي_تزامن_يندبوينت": "cloudconvert.cloudconvertrestclient.CloudConvertRestClient.default_sync_endpoint",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_افتراضي_يندبوينت": "cloudconvert.cloudconvertrestclient.CloudConvertRestClient.default_endpoint",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_باتش": "cloudconvert.cloudconvertrestclient.CloudConvertRestClient.patch",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_بوت": "cloudconvert.cloudconvertrestclient.CloudConvertRestClient.put",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_بوست": "cloudconvert.cloudconvertrestclient.CloudConvertRestClient.post",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_جلب": "cloudconvert.cloudconvertrestclient.CloudConvertRestClient.get",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_جلب_تزامن": "cloudconvert.cloudconvertrestclient.CloudConvertRestClient.get_sync",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_ريكويست": "cloudconvert.cloudconvertrestclient.CloudConvertRestClient.request",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_هاندل_ريسبونس": "cloudconvert.cloudconvertrestclient.CloudConvertRestClient.handle_response",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_هتب_استدعاء": "cloudconvert.cloudconvertrestclient.CloudConvertRestClient.http_call",
    "كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_هيديرس": "cloudconvert.cloudconvertrestclient.CloudConvertRestClient.headers",
    "كلاودكونفيرت_كونفيجور": "cloudconvert.configure",
    "كلاودكونفيرت_وتيلس_اربط_ورل": "cloudconvert.utils.join_url",
    "كلاودكونفيرت_وتيلس_اربط_ورل_بارامس": "cloudconvert.utils.join_url_params",
    "كلاودكونفيرت_وتيلس_ميرج_قاموس": "cloudconvert.utils.merge_dict",
    "كلاودكونفيرت_وتيلس_ولدير_ثان_27": "cloudconvert.utils.older_than_27",
    "كلاودكونفيرت_ويبهوك_ويبهوك": "cloudconvert.webhook.Webhook",
    "كلاودكونفيرت_ويبهوك_ويبهوك_فيريفي": "cloudconvert.webhook.Webhook.verify",
}

CLOUDCONVERT_CONSTS = {
    "كلاودكونفيرت_إعداد_ساندبوكس_API_KEY": "cloudconvert.config.SANDBOX_API_KEY",
    "كلاودكونفيرت_ينفيرونمينت_فارس_كلاودكونفيرت_API_KEY": "cloudconvert.environment_vars.CLOUDCONVERT_API_KEY",
    "كلاودكونفيرت_ينفيرونمينت_فارس_كلاودكونفيرت_ساندبوكس": "cloudconvert.environment_vars.CLOUDCONVERT_SANDBOX",
}

IMPORT_MODULES = ['cloudconvert', 'cloudconvert.cloudconvertrestclient', 'cloudconvert.config', 'cloudconvert.environment_vars', 'cloudconvert.exceptions.exceptions', 'cloudconvert.job', 'cloudconvert.resource', 'cloudconvert.signed_url', 'cloudconvert.task', 'cloudconvert.utils', 'cloudconvert.webhook']
IMPORT_CHECK = r"(?<![\w.])(?:cloudconvert)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLOUDCONVERT_HELP = [
    "# cloudconvert - مكتبة cloudconvert للغة APL",
]

_CLOUDCONVERT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cloudconvert_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLOUDCONVERT_CONSTS:
        return CLOUDCONVERT_CONSTS[word]
    if word in CLOUDCONVERT_FUNCS:
        return CLOUDCONVERT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLOUDCONVERT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLOUDCONVERT_TOKEN.sub(_cloudconvert_replace, text)
