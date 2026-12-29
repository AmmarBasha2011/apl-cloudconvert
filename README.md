Last updated: 2026-12-05

# مكتبة cloudconvert للغة APL

مكتبة cloudconvert للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cloudconvert`.

## التثبيت

```
عمار مكتبة تحميل cloudconvert
```

أو من داخل مشروعك:

```apl
استورد cloudconvert
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cloudconvert`، فلازم تكون متسطبة:

```
pip install cloudconvert
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 55، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلاودكونفيرت_افتراضي` | `cloudconvert.default` | دالة |
| `كلاودكونفيرت_تاسك_إعادة_محاولة` | `cloudconvert.task.Retry` | دالة |
| `كلاودكونفيرت_تاسك_إعادة_محاولة_إعادة_محاولة` | `cloudconvert.task.Retry.retry` | دالة |
| `كلاودكونفيرت_تاسك_تاسك` | `cloudconvert.task.Task` | دالة |
| `كلاودكونفيرت_تاسك_كانسيل` | `cloudconvert.task.Cancel` | دالة |
| `كلاودكونفيرت_تاسك_كانسيل_كانسيل` | `cloudconvert.task.Cancel.cancel` | دالة |
| `كلاودكونفيرت_تاسك_وبلود` | `cloudconvert.task.Upload` | دالة |
| `كلاودكونفيرت_تاسك_وبلود_وبلود` | `cloudconvert.task.Upload.upload` | دالة |
| `كلاودكونفيرت_جوب_جوب` | `cloudconvert.job.Job` | دالة |
| `كلاودكونفيرت_جوب_جوب_إنشاء` | `cloudconvert.job.Job.create` | دالة |
| `كلاودكونفيرت_ريساورك_إنشاء` | `cloudconvert.resource.Create` | دالة |
| `كلاودكونفيرت_ريساورك_إنشاء_إنشاء` | `cloudconvert.resource.Create.create` | دالة |
| `كلاودكونفيرت_ريساورك_احذف` | `cloudconvert.resource.Delete` | دالة |
| `كلاودكونفيرت_ريساورك_احذف_احذف` | `cloudconvert.resource.Delete.delete` | دالة |
| `كلاودكونفيرت_ريساورك_انتظار` | `cloudconvert.resource.Wait` | دالة |
| `كلاودكونفيرت_ريساورك_انتظار_انتظار` | `cloudconvert.resource.Wait.wait` | دالة |
| `كلاودكونفيرت_ريساورك_جد` | `cloudconvert.resource.Find` | دالة |
| `كلاودكونفيرت_ريساورك_جد_جد` | `cloudconvert.resource.Find.find` | دالة |
| `كلاودكونفيرت_ريساورك_ريساورك` | `cloudconvert.resource.Resource` | دالة |
| `كلاودكونفيرت_ريساورك_ريساورك_إلى_جسون` | `cloudconvert.resource.Resource.to_json` | دالة |
| `كلاودكونفيرت_ريساورك_ريساورك_إلى_قاموس` | `cloudconvert.resource.Resource.to_dict` | دالة |
| `كلاودكونفيرت_ريساورك_ريساورك_جينيرات_ريكويست_يد` | `cloudconvert.resource.Resource.generate_request_id` | دالة |
| `كلاودكونفيرت_ريساورك_ريساورك_سوكسيس` | `cloudconvert.resource.Resource.success` | دالة |
| `كلاودكونفيرت_ريساورك_ريساورك_كونفيرت` | `cloudconvert.resource.Resource.convert` | دالة |
| `كلاودكونفيرت_ريساورك_ريساورك_ميرج` | `cloudconvert.resource.Resource.merge` | دالة |
| `كلاودكونفيرت_ريساورك_ريساورك_هتب_هيديرس` | `cloudconvert.resource.Resource.http_headers` | دالة |
| `كلاودكونفيرت_ريساورك_شو` | `cloudconvert.resource.Show` | دالة |
| `كلاودكونفيرت_ريساورك_شو_شو` | `cloudconvert.resource.Show.show` | دالة |
| `كلاودكونفيرت_ريساورك_قائمة` | `cloudconvert.resource.List` | دالة |
| `كلاودكونفيرت_ريساورك_قائمة_كل` | `cloudconvert.resource.List.all` | دالة |
| `كلاودكونفيرت_سيجنيد_ورل_سيجنيد_ورل` | `cloudconvert.signed_url.SignedUrl` | دالة |
| `كلاودكونفيرت_سيجنيد_ورل_سيجنيد_ورل_سيجن` | `cloudconvert.signed_url.SignedUrl.sign` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_افتراضي_كلينت` | `cloudconvert.cloudconvertrestclient.default_client` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_دونلود` | `cloudconvert.cloudconvertrestclient.download` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_ضبط_إعداد` | `cloudconvert.cloudconvertrestclient.set_config` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت` | `cloudconvert.cloudconvertrestclient.CloudConvertRestClient` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_احذف` | `cloudconvert.cloudconvertrestclient.CloudConvertRestClient.delete` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_افتراضي_تزامن_يندبوينت` | `cloudconvert.cloudconvertrestclient.CloudConvertRestClient.default_sync_endpoint` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_افتراضي_يندبوينت` | `cloudconvert.cloudconvertrestclient.CloudConvertRestClient.default_endpoint` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_باتش` | `cloudconvert.cloudconvertrestclient.CloudConvertRestClient.patch` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_بوت` | `cloudconvert.cloudconvertrestclient.CloudConvertRestClient.put` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_بوست` | `cloudconvert.cloudconvertrestclient.CloudConvertRestClient.post` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_جلب` | `cloudconvert.cloudconvertrestclient.CloudConvertRestClient.get` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_جلب_تزامن` | `cloudconvert.cloudconvertrestclient.CloudConvertRestClient.get_sync` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_ريكويست` | `cloudconvert.cloudconvertrestclient.CloudConvertRestClient.request` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_هاندل_ريسبونس` | `cloudconvert.cloudconvertrestclient.CloudConvertRestClient.handle_response` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_هتب_استدعاء` | `cloudconvert.cloudconvertrestclient.CloudConvertRestClient.http_call` | دالة |
| `كلاودكونفيرت_كلاودكونفيرتريستكلينت_كلاود_كونفيرت_ريست_كلينت_هيديرس` | `cloudconvert.cloudconvertrestclient.CloudConvertRestClient.headers` | دالة |
| `كلاودكونفيرت_كونفيجور` | `cloudconvert.configure` | دالة |
| `كلاودكونفيرت_وتيلس_اربط_ورل` | `cloudconvert.utils.join_url` | دالة |
| `كلاودكونفيرت_وتيلس_اربط_ورل_بارامس` | `cloudconvert.utils.join_url_params` | دالة |
| `كلاودكونفيرت_وتيلس_ميرج_قاموس` | `cloudconvert.utils.merge_dict` | دالة |
| `كلاودكونفيرت_وتيلس_ولدير_ثان_27` | `cloudconvert.utils.older_than_27` | دالة |
| `كلاودكونفيرت_ويبهوك_ويبهوك` | `cloudconvert.webhook.Webhook` | دالة |
| `كلاودكونفيرت_ويبهوك_ويبهوك_فيريفي` | `cloudconvert.webhook.Webhook.verify` | دالة |
| `كلاودكونفيرت_إعداد_ساندبوكس_API_KEY` | `cloudconvert.config.SANDBOX_API_KEY` | ثابت |
| `كلاودكونفيرت_ينفيرونمينت_فارس_كلاودكونفيرت_API_KEY` | `cloudconvert.environment_vars.CLOUDCONVERT_API_KEY` | ثابت |
| `كلاودكونفيرت_ينفيرونمينت_فارس_كلاودكونفيرت_ساندبوكس` | `cloudconvert.environment_vars.CLOUDCONVERT_SANDBOX` | ثابت |
