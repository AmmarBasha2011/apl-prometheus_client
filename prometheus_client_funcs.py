"""مولّد تلقائياً — مكتبة prometheus_client لـ APL.

مقاييس المراقبة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prometheus_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROMETHEUS_CLIENT_FUNCS = {
    "بروميثيوس_اسجي_ماك_اسجي_اب": "prometheus_client.asgi.make_asgi_app",
    "بروميثيوس_بارسير_بارس_لابيلس": "prometheus_client.parser.parse_labels",
    "بروميثيوس_بارسير_ريبلاك_يسكاب_تسلسل": "prometheus_client.parser.replace_escape_sequence",
    "بروميثيوس_بارسير_نص_فد_إلى_متري_فاميليس": "prometheus_client.parser.text_fd_to_metric_families",
    "بروميثيوس_بارسير_نص_نص_إلى_متري_فاميليس": "prometheus_client.parser.text_string_to_metric_families",
    "بروميثيوس_بروسيس_كوليكتور_بروسيس_كوليكتور": "prometheus_client.process_collector.ProcessCollector",
    "بروميثيوس_بروسيس_كوليكتور_بروسيس_كوليكتور_كوليكت": "prometheus_client.process_collector.ProcessCollector.collect",
    "بروميثيوس_بريدج_جرافيت_جرافيت_بريدج": "prometheus_client.bridge.graphite.GraphiteBridge",
    "بروميثيوس_بريدج_جرافيت_جرافيت_بريدج_بدء": "prometheus_client.bridge.graphite.GraphiteBridge.start",
    "بروميثيوس_بريدج_جرافيت_جرافيت_بريدج_بوش": "prometheus_client.bridge.graphite.GraphiteBridge.push",
    "بروميثيوس_بلاتفورم_كوليكتور_بلاتفورم_كوليكتور": "prometheus_client.platform_collector.PlatformCollector",
    "بروميثيوس_بلاتفورم_كوليكتور_بلاتفورم_كوليكتور_كوليكت": "prometheus_client.platform_collector.PlatformCollector.collect",
    "بروميثيوس_جك_كوليكتور_GC_كوليكتور": "prometheus_client.gc_collector.GCCollector",
    "بروميثيوس_جك_كوليكتور_GC_كوليكتور_كوليكت": "prometheus_client.gc_collector.GCCollector.collect",
    "بروميثيوس_دجانجو_يكسبوسيتيون_بروميثيوس_دجانجو_عرض": "prometheus_client.django.exposition.PrometheusDjangoView",
    "بروميثيوس_دجانجو_يكسبوسيتيون_بروميثيوس_دجانجو_عرض_جلب": "prometheus_client.django.exposition.PrometheusDjangoView.get",
    "بروميثيوس_دجانجو_يكسبوسيتيون_بروميثيوس_دجانجو_عرض_خيارات": "prometheus_client.django.exposition.PrometheusDjangoView.options",
    "بروميثيوس_ريجيستري_دوبليكات_تيميسيريس": "prometheus_client.registry.DuplicateTimeseries",
    "بروميثيوس_ريجيستري_ريستريكتيد_ريجيستري": "prometheus_client.registry.RestrictedRegistry",
    "بروميثيوس_ريجيستري_ريستريكتيد_ريجيستري_كوليكت": "prometheus_client.registry.RestrictedRegistry.collect",
    "بروميثيوس_ريجيستري_كوليكتور": "prometheus_client.registry.Collector",
    "بروميثيوس_ريجيستري_كوليكتور_ريجيستري": "prometheus_client.registry.CollectorRegistry",
    "بروميثيوس_ريجيستري_كوليكتور_ريجيستري_جلب_تارجيت_معلومات": "prometheus_client.registry.CollectorRegistry.get_target_info",
    "بروميثيوس_ريجيستري_كوليكتور_ريجيستري_جلب_عينة_قيمة": "prometheus_client.registry.CollectorRegistry.get_sample_value",
    "بروميثيوس_ريجيستري_كوليكتور_ريجيستري_ريجيستير": "prometheus_client.registry.CollectorRegistry.register",
    "بروميثيوس_ريجيستري_كوليكتور_ريجيستري_ريستريكتيد_ريجيستري": "prometheus_client.registry.CollectorRegistry.restricted_registry",
    "بروميثيوس_ريجيستري_كوليكتور_ريجيستري_ضبط_تارجيت_معلومات": "prometheus_client.registry.CollectorRegistry.set_target_info",
    "بروميثيوس_ريجيستري_كوليكتور_ريجيستري_كوليكت": "prometheus_client.registry.CollectorRegistry.collect",
    "بروميثيوس_ريجيستري_كوليكتور_ريجيستري_ونريجيستير": "prometheus_client.registry.CollectorRegistry.unregister",
    "بروميثيوس_ريجيستري_كوليكتور_كوليكت": "prometheus_client.registry.Collector.collect",
    "بروميثيوس_سامبليس_بوكيت_سبان": "prometheus_client.samples.BucketSpan",
    "بروميثيوس_سامبليس_تيميستامب": "prometheus_client.samples.Timestamp",
    "بروميثيوس_سامبليس_عينة": "prometheus_client.samples.Sample",
    "بروميثيوس_سامبليس_ناتيف_هيستوجرام": "prometheus_client.samples.NativeHistogram",
    "بروميثيوس_سامبليس_يكسيمبلار": "prometheus_client.samples.Exemplar",
    "بروميثيوس_فاليداتيون_جلب_ليجاسي_فاليداتيون": "prometheus_client.validation.get_legacy_validation",
    "بروميثيوس_فاليداتيون_ديسابل_ليجاسي_فاليداتيون": "prometheus_client.validation.disable_legacy_validation",
    "بروميثيوس_فاليداتيون_ينابل_ليجاسي_فاليداتيون": "prometheus_client.validation.enable_legacy_validation",
    "بروميثيوس_قيم_أغلق_كل_مولتيبروسيس_فيليس": "prometheus_client.values.close_all_multiprocess_files",
    "بروميثيوس_قيم_جلب_قيمة_كلاس": "prometheus_client.values.get_value_class",
    "بروميثيوس_قيم_موتيكس_قيمة": "prometheus_client.values.MutexValue",
    "بروميثيوس_قيم_موتيكس_قيمة_جلب": "prometheus_client.values.MutexValue.get",
    "بروميثيوس_قيم_موتيكس_قيمة_جلب_يكسيمبلار": "prometheus_client.values.MutexValue.get_exemplar",
    "بروميثيوس_قيم_موتيكس_قيمة_ضبط": "prometheus_client.values.MutexValue.set",
    "بروميثيوس_قيم_موتيكس_قيمة_ضبط_يكسيمبلار": "prometheus_client.values.MutexValue.set_exemplar",
    "بروميثيوس_قيم_موتيكس_قيمة_ينك": "prometheus_client.values.MutexValue.inc",
    "بروميثيوس_قيم_مولتي_بروسيس_قيمة": "prometheus_client.values.MultiProcessValue",
    "بروميثيوس_كونتيكست_ماناجيرس_استثناء_كاونتير": "prometheus_client.context_managers.ExceptionCounter",
    "بروميثيوس_كونتيكست_ماناجيرس_تيمير": "prometheus_client.context_managers.Timer",
    "بروميثيوس_كونتيكست_ماناجيرس_تيمير_لابيلس": "prometheus_client.context_managers.Timer.labels",
    "بروميثيوس_كونتيكست_ماناجيرس_ينبروجريس_تراكير": "prometheus_client.context_managers.InprogressTracker",
    "بروميثيوس_ماب_قاموس_ماب_مفتاح": "prometheus_client.mmap_dict.mmap_key",
    "بروميثيوس_ماب_قاموس_مابيد_قاموس": "prometheus_client.mmap_dict.MmapedDict",
    "بروميثيوس_ماب_قاموس_مابيد_قاموس_أغلق": "prometheus_client.mmap_dict.MmapedDict.close",
    "بروميثيوس_ماب_قاموس_مابيد_قاموس_اقرأ_قيمة": "prometheus_client.mmap_dict.MmapedDict.read_value",
    "بروميثيوس_ماب_قاموس_مابيد_قاموس_اقرأ_كل_قيم": "prometheus_client.mmap_dict.MmapedDict.read_all_values",
    "بروميثيوس_ماب_قاموس_مابيد_قاموس_اقرأ_كل_قيم_فروم_ملف": "prometheus_client.mmap_dict.MmapedDict.read_all_values_from_file",
    "بروميثيوس_ماب_قاموس_مابيد_قاموس_اكتب_قيمة": "prometheus_client.mmap_dict.MmapedDict.write_value",
    "بروميثيوس_مزخرف_ألحق": "prometheus_client.decorator.append",
    "بروميثيوس_مزخرف_ارج_سبيك": "prometheus_client.decorator.ArgSpec",
    "بروميثيوس_مزخرف_جلب_ينيت": "prometheus_client.decorator.get_init",
    "بروميثيوس_مزخرف_جيتارجسبيك": "prometheus_client.decorator.getargspec",
    "بروميثيوس_مزخرف_ديسباتش_عند": "prometheus_client.decorator.dispatch_on",
    "بروميثيوس_مزخرف_ديكورات": "prometheus_client.decorator.decorate",
    "بروميثيوس_مزخرف_فونكتيون_ماكير": "prometheus_client.decorator.FunctionMaker",
    "بروميثيوس_مزخرف_فونكتيون_ماكير_إنشاء": "prometheus_client.decorator.FunctionMaker.create",
    "بروميثيوس_مزخرف_فونكتيون_ماكير_حدّث": "prometheus_client.decorator.FunctionMaker.update",
    "بروميثيوس_مزخرف_فونكتيون_ماكير_ماك": "prometheus_client.decorator.FunctionMaker.make",
    "بروميثيوس_مزخرف_كونتيكست_ماناجير": "prometheus_client.decorator.ContextManager",
    "بروميثيوس_مزخرف_كونتيكستماناجير": "prometheus_client.decorator.contextmanager",
    "بروميثيوس_مزخرف_مزخرف": "prometheus_client.decorator.decorator",
    "بروميثيوس_مولتيبروسيس_مارك_بروسيس_ديد": "prometheus_client.multiprocess.mark_process_dead",
    "بروميثيوس_مولتيبروسيس_مولتي_بروسيس_كوليكتور": "prometheus_client.multiprocess.MultiProcessCollector",
    "بروميثيوس_مولتيبروسيس_مولتي_بروسيس_كوليكتور_كوليكت": "prometheus_client.multiprocess.MultiProcessCollector.collect",
    "بروميثيوس_مولتيبروسيس_مولتي_بروسيس_كوليكتور_ميرج": "prometheus_client.multiprocess.MultiProcessCollector.merge",
    "بروميثيوس_ميتريكس_جاوج": "prometheus_client.metrics.Gauge",
    "بروميثيوس_ميتريكس_جاوج_تراك_ينبروجريس": "prometheus_client.metrics.Gauge.track_inprogress",
    "بروميثيوس_ميتريكس_جاوج_ديك": "prometheus_client.metrics.Gauge.dec",
    "بروميثيوس_ميتريكس_جاوج_ضبط": "prometheus_client.metrics.Gauge.set",
    "بروميثيوس_ميتريكس_جاوج_ضبط_إلى_كورينت_وقت": "prometheus_client.metrics.Gauge.set_to_current_time",
    "بروميثيوس_ميتريكس_جاوج_ضبط_فونكتيون": "prometheus_client.metrics.Gauge.set_function",
    "بروميثيوس_ميتريكس_جاوج_وقت": "prometheus_client.metrics.Gauge.time",
    "بروميثيوس_ميتريكس_جاوج_ينك": "prometheus_client.metrics.Gauge.inc",
    "بروميثيوس_ميتريكس_ديسابل_كريتيد_ميتريكس": "prometheus_client.metrics.disable_created_metrics",
    "بروميثيوس_ميتريكس_سوماري": "prometheus_client.metrics.Summary",
    "بروميثيوس_ميتريكس_سوماري_وبسيرف": "prometheus_client.metrics.Summary.observe",
    "بروميثيوس_ميتريكس_سوماري_وقت": "prometheus_client.metrics.Summary.time",
    "بروميثيوس_ميتريكس_كاونتير": "prometheus_client.metrics.Counter",
    "بروميثيوس_ميتريكس_كاونتير_ريسيت": "prometheus_client.metrics.Counter.reset",
    "بروميثيوس_ميتريكس_كاونتير_عدد_يكسيبتيونس": "prometheus_client.metrics.Counter.count_exceptions",
    "بروميثيوس_ميتريكس_كاونتير_ينك": "prometheus_client.metrics.Counter.inc",
    "بروميثيوس_ميتريكس_كور_جاوج_متري_فاميلي": "prometheus_client.metrics_core.GaugeMetricFamily",
    "بروميثيوس_ميتريكس_كور_جاوج_متري_فاميلي_أضف_متري": "prometheus_client.metrics_core.GaugeMetricFamily.add_metric",
    "بروميثيوس_ميتريكس_كور_جاوج_هيستوجرام_متري_فاميلي": "prometheus_client.metrics_core.GaugeHistogramMetricFamily",
    "بروميثيوس_ميتريكس_كور_جاوج_هيستوجرام_متري_فاميلي_أضف_متري": "prometheus_client.metrics_core.GaugeHistogramMetricFamily.add_metric",
    "بروميثيوس_ميتريكس_كور_حالة_ضبط_متري_فاميلي": "prometheus_client.metrics_core.StateSetMetricFamily",
    "بروميثيوس_ميتريكس_كور_حالة_ضبط_متري_فاميلي_أضف_متري": "prometheus_client.metrics_core.StateSetMetricFamily.add_metric",
    "بروميثيوس_ميتريكس_كور_سوماري_متري_فاميلي": "prometheus_client.metrics_core.SummaryMetricFamily",
    "بروميثيوس_ميتريكس_كور_سوماري_متري_فاميلي_أضف_متري": "prometheus_client.metrics_core.SummaryMetricFamily.add_metric",
    "بروميثيوس_ميتريكس_كور_كاونتير_متري_فاميلي": "prometheus_client.metrics_core.CounterMetricFamily",
    "بروميثيوس_ميتريكس_كور_كاونتير_متري_فاميلي_أضف_متري": "prometheus_client.metrics_core.CounterMetricFamily.add_metric",
    "بروميثيوس_ميتريكس_كور_متري": "prometheus_client.metrics_core.Metric",
    "بروميثيوس_ميتريكس_كور_متري_أضف_عينة": "prometheus_client.metrics_core.Metric.add_sample",
    "بروميثيوس_ميتريكس_كور_معلومات_متري_فاميلي": "prometheus_client.metrics_core.InfoMetricFamily",
    "بروميثيوس_ميتريكس_كور_معلومات_متري_فاميلي_أضف_متري": "prometheus_client.metrics_core.InfoMetricFamily.add_metric",
    "بروميثيوس_ميتريكس_كور_هيستوجرام_متري_فاميلي": "prometheus_client.metrics_core.HistogramMetricFamily",
    "بروميثيوس_ميتريكس_كور_هيستوجرام_متري_فاميلي_أضف_متري": "prometheus_client.metrics_core.HistogramMetricFamily.add_metric",
    "بروميثيوس_ميتريكس_كور_ونكنون_متري_فاميلي": "prometheus_client.metrics_core.UnknownMetricFamily",
    "بروميثيوس_ميتريكس_كور_ونكنون_متري_فاميلي_أضف_متري": "prometheus_client.metrics_core.UnknownMetricFamily.add_metric",
    "بروميثيوس_ميتريكس_متري_غلاف_أساس": "prometheus_client.metrics.MetricWrapperBase",
    "بروميثيوس_ميتريكس_متري_غلاف_أساس_احذف": "prometheus_client.metrics.MetricWrapperBase.remove",
    "بروميثيوس_ميتريكس_متري_غلاف_أساس_احذف_حسب_لابيلس": "prometheus_client.metrics.MetricWrapperBase.remove_by_labels",
    "بروميثيوس_ميتريكس_متري_غلاف_أساس_امسح": "prometheus_client.metrics.MetricWrapperBase.clear",
    "بروميثيوس_ميتريكس_متري_غلاف_أساس_ديسكريب": "prometheus_client.metrics.MetricWrapperBase.describe",
    "بروميثيوس_ميتريكس_متري_غلاف_أساس_كوليكت": "prometheus_client.metrics.MetricWrapperBase.collect",
    "بروميثيوس_ميتريكس_متري_غلاف_أساس_لابيلس": "prometheus_client.metrics.MetricWrapperBase.labels",
    "بروميثيوس_ميتريكس_معلومات": "prometheus_client.metrics.Info",
    "بروميثيوس_ميتريكس_معلومات_معلومات": "prometheus_client.metrics.Info.info",
    "بروميثيوس_ميتريكس_هيستوجرام": "prometheus_client.metrics.Histogram",
    "بروميثيوس_ميتريكس_هيستوجرام_وبسيرف": "prometheus_client.metrics.Histogram.observe",
    "بروميثيوس_ميتريكس_هيستوجرام_وقت": "prometheus_client.metrics.Histogram.time",
    "بروميثيوس_ميتريكس_ينابل_كريتيد_ميتريكس": "prometheus_client.metrics.enable_created_metrics",
    "بروميثيوس_ميتريكس_ينوم": "prometheus_client.metrics.Enum",
    "بروميثيوس_ميتريكس_ينوم_حالة": "prometheus_client.metrics.Enum.state",
    "بروميثيوس_وبينميتريكس_بارسير_نص_فد_إلى_متري_فاميليس": "prometheus_client.openmetrics.parser.text_fd_to_metric_families",
    "بروميثيوس_وبينميتريكس_بارسير_نص_نص_إلى_متري_فاميليس": "prometheus_client.openmetrics.parser.text_string_to_metric_families",
    "بروميثيوس_وبينميتريكس_يكسبوسيتيون_جينيرات_لاتيست": "prometheus_client.openmetrics.exposition.generate_latest",
    "بروميثيوس_وبينميتريكس_يكسبوسيتيون_يسكاب_لابيل_اسم": "prometheus_client.openmetrics.exposition.escape_label_name",
    "بروميثيوس_وبينميتريكس_يكسبوسيتيون_يسكاب_متري_اسم": "prometheus_client.openmetrics.exposition.escape_metric_name",
    "بروميثيوس_وتيلس_بارس_فيرسيون": "prometheus_client.utils.parse_version",
    "بروميثيوس_وتيلس_عشري_إلى_جو_نص": "prometheus_client.utils.floatToGoString",
    "بروميثيوس_يكسبوسيتيون_احذف_فروم_جاتيوي": "prometheus_client.exposition.delete_from_gateway",
    "بروميثيوس_يكسبوسيتيون_افتراضي_هاندلير": "prometheus_client.exposition.default_handler",
    "بروميثيوس_يكسبوسيتيون_اكتب_إلى_تيكستفيل": "prometheus_client.exposition.write_to_textfile",
    "بروميثيوس_يكسبوسيتيون_باسثراوغ_ريديريكت_هاندلير": "prometheus_client.exposition.passthrough_redirect_handler",
    "بروميثيوس_يكسبوسيتيون_باسيك_اوث_هاندلير": "prometheus_client.exposition.basic_auth_handler",
    "بروميثيوس_يكسبوسيتيون_بدء_وسجي_سيرفير": "prometheus_client.exposition.start_wsgi_server",
    "بروميثيوس_يكسبوسيتيون_بوش_إلى_جاتيوي": "prometheus_client.exposition.push_to_gateway",
    "بروميثيوس_يكسبوسيتيون_بوشاد_إلى_جاتيوي": "prometheus_client.exposition.pushadd_to_gateway",
    "بروميثيوس_يكسبوسيتيون_تشوس_ينكودير": "prometheus_client.exposition.choose_encoder",
    "بروميثيوس_يكسبوسيتيون_تلس_اوث_هاندلير": "prometheus_client.exposition.tls_auth_handler",
    "بروميثيوس_يكسبوسيتيون_ثريدينج_WSGI_سيرفير": "prometheus_client.exposition.ThreadingWSGIServer",
    "بروميثيوس_يكسبوسيتيون_جزيب_اكسيبتيد": "prometheus_client.exposition.gzip_accepted",
    "بروميثيوس_يكسبوسيتيون_جينيرات_لاتيست": "prometheus_client.exposition.generate_latest",
    "بروميثيوس_يكسبوسيتيون_ماك_وسجي_اب": "prometheus_client.exposition.make_wsgi_app",
    "بروميثيوس_يكسبوسيتيون_ميتريكس_هاندلير": "prometheus_client.exposition.MetricsHandler",
    "بروميثيوس_يكسبوسيتيون_ميتريكس_هاندلير_دو_GET": "prometheus_client.exposition.MetricsHandler.do_GET",
    "بروميثيوس_يكسبوسيتيون_ميتريكس_هاندلير_سجل_ميساج": "prometheus_client.exposition.MetricsHandler.log_message",
    "بروميثيوس_يكسبوسيتيون_ميتريكس_هاندلير_فاكتوري": "prometheus_client.exposition.MetricsHandler.factory",
    "بروميثيوس_يكسبوسيتيون_ينستانك_يب_جراوبينج_مفتاح": "prometheus_client.exposition.instance_ip_grouping_key",
    "بروميثيوس_يوهتب_يكسبوسيتيون_ماك_يوهتب_هاندلير": "prometheus_client.aiohttp.exposition.make_aiohttp_handler",
}

PROMETHEUS_CLIENT_CONSTS = {
    "بروميثيوس_كونتيكست_ماناجيرس_TYPE_تشيكينج": "prometheus_client.context_managers.TYPE_CHECKING",
    "بروميثيوس_كونتينت_TYPE_PLAIN_0_0_4": "prometheus_client.CONTENT_TYPE_PLAIN_0_0_4",
    "بروميثيوس_كونتينت_TYPE_PLAIN_1_0_0": "prometheus_client.CONTENT_TYPE_PLAIN_1_0_0",
    "بروميثيوس_كونتينت_TYPE_لاتيست": "prometheus_client.CONTENT_TYPE_LATEST",
    "بروميثيوس_ميتريكس_INF": "prometheus_client.metrics.INF",
    "بروميثيوس_وبينميتريكس_يكسبوسيتيون_DOTS": "prometheus_client.openmetrics.exposition.DOTS",
    "بروميثيوس_وبينميتريكس_يكسبوسيتيون_الوتف8": "prometheus_client.openmetrics.exposition.ALLOWUTF8",
    "بروميثيوس_وبينميتريكس_يكسبوسيتيون_قيم": "prometheus_client.openmetrics.exposition.VALUES",
    "بروميثيوس_وبينميتريكس_يكسبوسيتيون_كونتينت_TYPE_لاتيست": "prometheus_client.openmetrics.exposition.CONTENT_TYPE_LATEST",
    "بروميثيوس_وبينميتريكس_يكسبوسيتيون_كونتينت_TYPE_لاتيست_2_0": "prometheus_client.openmetrics.exposition.CONTENT_TYPE_LATEST_2_0",
    "بروميثيوس_وبينميتريكس_يكسبوسيتيون_ونديرسكوريس": "prometheus_client.openmetrics.exposition.UNDERSCORES",
    "بروميثيوس_وبينميتريكس_يكسبوسيتيون_يسكابينج_هيدير_TAG": "prometheus_client.openmetrics.exposition.ESCAPING_HEADER_TAG",
    "بروميثيوس_وتيلس_INF": "prometheus_client.utils.INF",
    "بروميثيوس_وتيلس_MINUS_INF": "prometheus_client.utils.MINUS_INF",
    "بروميثيوس_يكسبوسيتيون_سنابي_افيلابل": "prometheus_client.exposition.SNAPPY_AVAILABLE",
    "بروميثيوس_يكسبوسيتيون_كونتينت_TYPE_PLAIN_0_0_4": "prometheus_client.exposition.CONTENT_TYPE_PLAIN_0_0_4",
    "بروميثيوس_يكسبوسيتيون_كونتينت_TYPE_PLAIN_1_0_0": "prometheus_client.exposition.CONTENT_TYPE_PLAIN_1_0_0",
    "بروميثيوس_يكسبوسيتيون_كونتينت_TYPE_لاتيست": "prometheus_client.exposition.CONTENT_TYPE_LATEST",
}

IMPORT_MODULES = ['prometheus_client', 'prometheus_client.aiohttp.exposition', 'prometheus_client.asgi', 'prometheus_client.bridge.graphite', 'prometheus_client.context_managers', 'prometheus_client.decorator', 'prometheus_client.django.exposition', 'prometheus_client.exposition', 'prometheus_client.gc_collector', 'prometheus_client.metrics', 'prometheus_client.metrics_core', 'prometheus_client.mmap_dict', 'prometheus_client.multiprocess', 'prometheus_client.openmetrics.exposition', 'prometheus_client.openmetrics.parser', 'prometheus_client.parser', 'prometheus_client.platform_collector', 'prometheus_client.process_collector', 'prometheus_client.registry', 'prometheus_client.samples', 'prometheus_client.utils', 'prometheus_client.validation', 'prometheus_client.values']
IMPORT_CHECK = r"(?<![\w.])(?:prometheus_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROMETHEUS_CLIENT_HELP = [
    "# prometheus_client - مقاييس المراقبة",
]

_PROMETHEUS_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prometheus_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROMETHEUS_CLIENT_CONSTS:
        return PROMETHEUS_CLIENT_CONSTS[word]
    if word in PROMETHEUS_CLIENT_FUNCS:
        return PROMETHEUS_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROMETHEUS_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROMETHEUS_CLIENT_TOKEN.sub(_prometheus_client_replace, text)
