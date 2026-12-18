"""مولّد تلقائياً — مكتبة foursight_core لـ APL.

مكتبة foursight_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية foursight_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FOURSIGHT_CORE_FUNCS = {
    "فورسايت_كور_باكاج_باكاج_ديبلوي": "foursight_core.package.PackageDeploy",
    "فورسايت_كور_باكاج_مين": "foursight_core.package.main",
    "فورسايت_كور_بوتو_س_3_بوتو_س_3_ريساورك": "foursight_core.boto_s3.boto_s3_resource",
    "فورسايت_كور_بوتو_س_3_بوتو_س_3_كلينت": "foursight_core.boto_s3.boto_s3_client",
    "فورسايت_كور_بوتو_سقس_بوتو_سقس_ريساورك": "foursight_core.boto_sqs.boto_sqs_resource",
    "فورسايت_كور_بوتو_سقس_بوتو_سقس_كلينت": "foursight_core.boto_sqs.boto_sqs_client",
    "فورسايت_كور_بوكيتس_بوكيتس": "foursight_core.buckets.Buckets",
    "فورسايت_كور_بوكيتس_بوكيتس_إنشاء_بوكيتس": "foursight_core.buckets.Buckets.create_buckets",
    "فورسايت_كور_بوكيتس_بوكيتس_ف_ورل": "foursight_core.buckets.Buckets.ff_url",
    "فورسايت_كور_بوكيتس_بوكيتس_ف_ينف": "foursight_core.buckets.Buckets.ff_env",
    "فورسايت_كور_بوكيتس_بوكيتس_كونفيجور_ينف_بوكيت": "foursight_core.buckets.Buckets.configure_env_bucket",
    "فورسايت_كور_بوكيتس_بوكيتس_يس_ورل": "foursight_core.buckets.Buckets.es_url",
    "فورسايت_كور_بوكيتس_مين": "foursight_core.buckets.main",
    "فورسايت_كور_تشيك_ستشيما_تشيك_ستشيما": "foursight_core.check_schema.CheckSchema",
    "فورسايت_كور_تشيك_ستشيما_تشيك_ستشيما_إنشاء_بلاسيهولدير_تشيك": "foursight_core.check_schema.CheckSchema.create_placeholder_check",
    "فورسايت_كور_تشيك_ستشيما_تشيك_ستشيما_إنشاء_ويد": "foursight_core.check_schema.CheckSchema.create_uuid",
    "فورسايت_كور_تشيكس_هيلبيرس_سيس_وتيلس_بارس_تاريخ_ووقت_إلى_وتك": "foursight_core.checks.helpers.sys_utils.parse_datetime_to_utc",
    "فورسايت_كور_تشيكس_هيلبيرس_سيس_وتيلس_كات_ينديسيس": "foursight_core.checks.helpers.sys_utils.cat_indices",
    "فورسايت_كور_تشيكس_هيلبيرس_سيس_وتيلس_ويب_بويلد_ينديسيس": "foursight_core.checks.helpers.sys_utils.wipe_build_indices",
    "فورسايت_كور_تشيكس_هيلبيرس_ورانجلير_وتيلس_آخر_موديفيد_فروم": "foursight_core.checks.helpers.wrangler_utils.last_modified_from",
    "فورسايت_كور_تشيكس_هيلبيرس_ورانجلير_وتيلس_مد_تابل_ماكير": "foursight_core.checks.helpers.wrangler_utils.md_table_maker",
    "فورسايت_كور_تشيكس_هيلبيرس_ورانجلير_وتيلس_مد_سيل_ماكير": "foursight_core.checks.helpers.wrangler_utils.md_cell_maker",
    "فورسايت_كور_ديبلوي_ديبلوي": "foursight_core.deploy.Deploy",
    "فورسايت_كور_ديبلوي_ديبلوي_بويلد_إعداد": "foursight_core.deploy.Deploy.build_config",
    "فورسايت_كور_ديبلوي_ديبلوي_بويلد_إعداد_اند_باكاج": "foursight_core.deploy.Deploy.build_config_and_package",
    "فورسايت_كور_ديبلوي_ديبلوي_بويلد_إعداد_اند_ديبلوي": "foursight_core.deploy.Deploy.build_config_and_deploy",
    "فورسايت_كور_ديبلوي_ديبلوي_جلب_إعداد_فيليباث": "foursight_core.deploy.Deploy.get_config_filepath",
    "فورسايت_كور_ديبلوي_سوبروسيس_استدعاء": "foursight_core.deploy.subprocess_call",
    "فورسايت_كور_ديبلوي_مين": "foursight_core.deploy.main",
    "فورسايت_كور_س_3_كونيكتيون_S_3_كونيكتيون": "foursight_core.s3_connection.S3Connection",
    "فورسايت_كور_س_3_كونيكتيون_S_3_كونيكتيون_إنشاء_بوكيت": "foursight_core.s3_connection.S3Connection.create_bucket",
    "فورسايت_كور_س_3_كونيكتيون_S_3_كونيكتيون_احذف_مفاتيح": "foursight_core.s3_connection.S3Connection.delete_keys",
    "فورسايت_كور_س_3_كونيكتيون_S_3_كونيكتيون_بوت_وبجيكت": "foursight_core.s3_connection.S3Connection.put_object",
    "فورسايت_كور_س_3_كونيكتيون_S_3_كونيكتيون_تيست_كونيكتيون": "foursight_core.s3_connection.S3Connection.test_connection",
    "فورسايت_كور_س_3_كونيكتيون_S_3_كونيكتيون_جلب_حجم": "foursight_core.s3_connection.S3Connection.get_size",
    "فورسايت_كور_س_3_كونيكتيون_S_3_كونيكتيون_جلب_حجم_بايتات": "foursight_core.s3_connection.S3Connection.get_size_bytes",
    "فورسايت_كور_س_3_كونيكتيون_S_3_كونيكتيون_جلب_كل_وبجيكتس": "foursight_core.s3_connection.S3Connection.get_all_objects",
    "فورسايت_كور_س_3_كونيكتيون_S_3_كونيكتيون_جلب_وبجيكت": "foursight_core.s3_connection.S3Connection.get_object",
    "فورسايت_كور_س_3_كونيكتيون_S_3_كونيكتيون_قائمة_كل_مفاتيح": "foursight_core.s3_connection.S3Connection.list_all_keys",
    "فورسايت_كور_س_3_كونيكتيون_S_3_كونيكتيون_قائمة_كل_مفاتيح_و_بريفيكس": "foursight_core.s3_connection.S3Connection.list_all_keys_w_prefix",
    "فورسايت_كور_ستاج_ستاج": "foursight_core.stage.Stage",
    "فورسايت_كور_ستاج_ستاج_جلب_رونير_اسم": "foursight_core.stage.Stage.get_runner_name",
    "فورسايت_كور_ستاج_ستاج_جلب_ستاج": "foursight_core.stage.Stage.get_stage",
    "فورسايت_كور_ستاج_ستاج_جلب_ستاج_فروم_ينف_فاريابل": "foursight_core.stage.Stage.get_stage_from_env_variable",
    "فورسايت_كور_ستاج_ستاج_جلب_كويوي_اسم": "foursight_core.stage.Stage.get_queue_name",
    "فورسايت_كور_ستاج_ستاج_هل_ستاج_برود": "foursight_core.stage.Stage.is_stage_prod",
    "فورسايت_كور_سقس_وتيلس_SQS": "foursight_core.sqs_utils.SQS",
    "فورسايت_كور_سقس_وتيلس_SQS_احذف_ميساج_اند_بروبوجات": "foursight_core.sqs_utils.SQS.delete_message_and_propogate",
    "فورسايت_كور_سقس_وتيلس_SQS_جلب_سقس_اتريبوتيس": "foursight_core.sqs_utils.SQS.get_sqs_attributes",
    "فورسايت_كور_سقس_وتيلس_SQS_جلب_سقس_كويوي": "foursight_core.sqs_utils.SQS.get_sqs_queue",
    "فورسايت_كور_سقس_وتيلس_SQS_ريكوفير_ميساج_اند_بروبوجات": "foursight_core.sqs_utils.SQS.recover_message_and_propogate",
    "فورسايت_كور_سقس_وتيلس_SQS_سيند_سقس_ميساجيس": "foursight_core.sqs_utils.SQS.send_sqs_messages",
    "فورسايت_كور_سقس_وتيلس_SQS_ينفوك_تشيك_رونير": "foursight_core.sqs_utils.SQS.invoke_check_runner",
    "فورسايت_كور_شغّل_نتيجة_اكتيون_نتيجة": "foursight_core.run_result.ActionResult",
    "فورسايت_كور_شغّل_نتيجة_اكتيون_نتيجة_جلب_اسوسياتيد_تشيك_نتيجة": "foursight_core.run_result.ActionResult.get_associated_check_result",
    "فورسايت_كور_شغّل_نتيجة_اكتيون_نتيجة_ستور_نتيجة": "foursight_core.run_result.ActionResult.store_result",
    "فورسايت_كور_شغّل_نتيجة_اكتيون_نتيجة_فاليدات": "foursight_core.run_result.ActionResult.validate",
    "فورسايت_كور_شغّل_نتيجة_اكتيون_نتيجة_فورمات_نتيجة": "foursight_core.run_result.ActionResult.format_result",
    "فورسايت_كور_شغّل_نتيجة_تشيك_نتيجة": "foursight_core.run_result.CheckResult",
    "فورسايت_كور_شغّل_نتيجة_تشيك_نتيجة_ستور_نتيجة": "foursight_core.run_result.CheckResult.store_result",
    "فورسايت_كور_شغّل_نتيجة_تشيك_نتيجة_فاليدات": "foursight_core.run_result.CheckResult.validate",
    "فورسايت_كور_شغّل_نتيجة_تشيك_نتيجة_فورمات_نتيجة": "foursight_core.run_result.CheckResult.format_result",
    "فورسايت_كور_شغّل_نتيجة_جلب_كلوسيست": "foursight_core.run_result.get_closest",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة": "foursight_core.run_result.RunResult",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_احذف_ريسولتس": "foursight_core.run_result.RunResult.delete_results",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_بوت_وبجيكت": "foursight_core.run_result.RunResult.put_object",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_جلب_بريماري_نتيجة": "foursight_core.run_result.RunResult.get_primary_result",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_جلب_س_3_وبجيكت": "foursight_core.run_result.RunResult.get_s3_object",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_جلب_كل_ريسولتس": "foursight_core.run_result.RunResult.get_all_results",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_جلب_كلوسيست_نتيجة": "foursight_core.run_result.RunResult.get_closest_result",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_جلب_لاتيست_نتيجة": "foursight_core.run_result.RunResult.get_latest_result",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_جلب_نتيجة_حسب_ويد": "foursight_core.run_result.RunResult.get_result_by_uuid",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_جلب_نتيجة_هيستوري": "foursight_core.run_result.RunResult.get_result_history",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_جلب_وبجيكت": "foursight_core.run_result.RunResult.get_object",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_جلب_يس_وبجيكت": "foursight_core.run_result.RunResult.get_es_object",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_دومبس_جسون": "foursight_core.run_result.RunResult.dumps_json",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_ريكورد_شغّل_معلومات": "foursight_core.run_result.RunResult.record_run_info",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_ستور_فورماتيد_نتيجة": "foursight_core.run_result.RunResult.store_formatted_result",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_ضبط_بريفيكس": "foursight_core.run_result.RunResult.set_prefix",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_فاليدات": "foursight_core.run_result.RunResult.validate",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_فيلينام_إلى_تاريخ_ووقت": "foursight_core.run_result.RunResult.filename_to_datetime",
    "فورسايت_كور_شغّل_نتيجة_شغّل_نتيجة_قائمة_مفاتيح": "foursight_core.run_result.RunResult.list_keys",
    "فورسايت_كور_فس_كونيكتيون_FS_كونيكتيون": "foursight_core.fs_connection.FSConnection",
    "فورسايت_كور_فس_كونيكتيون_FS_كونيكتيون_بوت_وبجيكت": "foursight_core.fs_connection.FSConnection.put_object",
    "فورسايت_كور_فس_كونيكتيون_FS_كونيكتيون_تيست_يس_كونيكتيون": "foursight_core.fs_connection.FSConnection.test_es_connection",
    "فورسايت_كور_فس_كونيكتيون_FS_كونيكتيون_جلب_ريديس_أساس": "foursight_core.fs_connection.FSConnection.get_redis_base",
    "فورسايت_كور_فس_كونيكتيون_FS_كونيكتيون_جلب_وبجيكت": "foursight_core.fs_connection.FSConnection.get_object",
    "فورسايت_كور_فس_كونيكتيون_FS_كونيكتيون_ريديس_معلومات": "foursight_core.fs_connection.FSConnection.redis_info",
    "فورسايت_كور_فس_كونيكتيون_FS_كونيكتيون_يس_معلومات": "foursight_core.fs_connection.FSConnection.es_info",
    "فورسايت_كور_فس_كونيكتيون_FS_كونيكتيون_يس_هيلث": "foursight_core.fs_connection.FSConnection.es_health",
    "فورسايت_كور_كابتوريد_اوتبوت_كابتوريد_اوتبوت": "foursight_core.captured_output.captured_output",
    "فورسايت_كور_كابتوريد_اوتبوت_ونكابتوريد_اوتبوت": "foursight_core.captured_output.uncaptured_output",
    "فورسايت_كور_مجرد_كونيكتيون_مجرد_كونيكتيون": "foursight_core.abstract_connection.AbstractConnection",
    "فورسايت_كور_مجرد_كونيكتيون_مجرد_كونيكتيون_احذف_مفاتيح": "foursight_core.abstract_connection.AbstractConnection.delete_keys",
    "فورسايت_كور_مجرد_كونيكتيون_مجرد_كونيكتيون_بوت_وبجيكت": "foursight_core.abstract_connection.AbstractConnection.put_object",
    "فورسايت_كور_مجرد_كونيكتيون_مجرد_كونيكتيون_تيست_كونيكتيون": "foursight_core.abstract_connection.AbstractConnection.test_connection",
    "فورسايت_كور_مجرد_كونيكتيون_مجرد_كونيكتيون_جلب_حجم": "foursight_core.abstract_connection.AbstractConnection.get_size",
    "فورسايت_كور_مجرد_كونيكتيون_مجرد_كونيكتيون_جلب_حجم_بايتات": "foursight_core.abstract_connection.AbstractConnection.get_size_bytes",
    "فورسايت_كور_مجرد_كونيكتيون_مجرد_كونيكتيون_جلب_كل_وبجيكتس": "foursight_core.abstract_connection.AbstractConnection.get_all_objects",
    "فورسايت_كور_مجرد_كونيكتيون_مجرد_كونيكتيون_جلب_وبجيكت": "foursight_core.abstract_connection.AbstractConnection.get_object",
    "فورسايت_كور_مجرد_كونيكتيون_مجرد_كونيكتيون_قائمة_كل_مفاتيح": "foursight_core.abstract_connection.AbstractConnection.list_all_keys",
    "فورسايت_كور_مجرد_كونيكتيون_مجرد_كونيكتيون_قائمة_كل_مفاتيح_و_بريفيكس": "foursight_core.abstract_connection.AbstractConnection.list_all_keys_w_prefix",
    "فورسايت_كور_يدينتيتي_ابلي_يدينتيتي_جلوبالي": "foursight_core.identity.apply_identity_globally",
    "فورسايت_كور_يدينتيتي_ابلي_يدينتيتي_ينفيرونمينت_فاريابليس": "foursight_core.identity.apply_identity_environment_variables",
    "فورسايت_كور_يدينتيتي_جد_تشيك_رونير_لامبدا_اسم": "foursight_core.identity.find_check_runner_lambda_name",
    "فورسايت_كور_يدينتيتي_جد_لامبدا_ناميس": "foursight_core.identity.find_lambda_names",
    "فورسايت_كور_يدينتيتي_جلب_ستاك_اسم_فروم_ينفيرونمينت_فاريابل": "foursight_core.identity.get_stack_name_from_environment_variable",
    "فورسايت_كور_يدينتيتي_ضبط_اوث_0_ينفيرونمينت_فاريابل": "foursight_core.identity.set_auth0_environment_variable",
    "فورسايت_كور_يدينتيتي_ضبط_تشيك_رونير_لامبدا_ينفيرونمينت_فاريابل": "foursight_core.identity.set_check_runner_lambda_environment_variable",
    "فورسايت_كور_يدينتيتي_ضبط_ريديس_هوست_ينفيرونمينت_فاريابل": "foursight_core.identity.set_redis_host_environment_variable",
    "فورسايت_كور_يدينتيتي_ضبط_يلاستيكسيرتش_هوست_ينفيرونمينت_فاريابل": "foursight_core.identity.set_elasticsearch_host_environment_variable",
    "فورسايت_كور_يدينتيتي_فيريفي_ردس_اسم_ينفيرونمينت_فاريابل_يكسيستس": "foursight_core.identity.verify_rds_name_environment_variable_exists",
    "فورسايت_كور_يدينتيتي_فيريفي_يدينتيتي_اسم_ينفيرونمينت_فاريابل_يكسيستس": "foursight_core.identity.verify_identity_name_environment_variable_exists",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون": "foursight_core.es_connection.ESConnection",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_إنشاء_فهرس": "foursight_core.es_connection.ESConnection.create_index",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_احذف_فهرس": "foursight_core.es_connection.ESConnection.delete_index",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_احذف_مفاتيح": "foursight_core.es_connection.ESConnection.delete_keys",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_بوت_وبجيكت": "foursight_core.es_connection.ESConnection.put_object",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_تيست_كونيكتيون": "foursight_core.es_connection.ESConnection.test_connection",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_جلب_حجم": "foursight_core.es_connection.ESConnection.get_size",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_جلب_حجم_بايتات": "foursight_core.es_connection.ESConnection.get_size_bytes",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_جلب_كل_وبجيكتس": "foursight_core.es_connection.ESConnection.get_all_objects",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_جلب_مين_باج_تشيكس": "foursight_core.es_connection.ESConnection.get_main_page_checks",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_جلب_نتيجة_هيستوري": "foursight_core.es_connection.ESConnection.get_result_history",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_جلب_هيتس_إجمالي": "foursight_core.es_connection.ESConnection.get_hits_total",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_جلب_وبجيكت": "foursight_core.es_connection.ESConnection.get_object",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_حمّل_جسون": "foursight_core.es_connection.ESConnection.load_json",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_حمّل_مابينج": "foursight_core.es_connection.ESConnection.load_mapping",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_ريفريش_فهرس": "foursight_core.es_connection.ESConnection.refresh_index",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_سيرتش": "foursight_core.es_connection.ESConnection.search",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_فهرس_يكسيستس": "foursight_core.es_connection.ESConnection.index_exists",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_قائمة_كل_مفاتيح": "foursight_core.es_connection.ESConnection.list_all_keys",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_قائمة_كل_مفاتيح_و_بريفيكس": "foursight_core.es_connection.ESConnection.list_all_keys_w_prefix",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_معلومات": "foursight_core.es_connection.ESConnection.info",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_هيلث": "foursight_core.es_connection.ESConnection.health",
    "فورسايت_كور_يس_كونيكتيون_يلاستيكسيرتش_استثناء": "foursight_core.es_connection.ElasticsearchException",
    "فورسايت_كور_يكسيبتيونس_باد_تشيك_سيتوب": "foursight_core.exceptions.BadCheckSetup",
    "فورسايت_كور_يكسيبتيونس_باد_تشيك_ور_اكتيون": "foursight_core.exceptions.BadCheckOrAction",
    "فورسايت_كور_يكسيبتيونس_ميسينج_فاورسيغت_بريفيكس_استثناء": "foursight_core.exceptions.MissingFoursightPrefixException",
    "فورسايت_كور_ينفيرونمينت_ينفيرونمينت": "foursight_core.environment.Environment",
    "فورسايت_كور_ينفيرونمينت_ينفيرونمينت_جلب_سيليكتيد_ينفيرونمينت_ناميس": "foursight_core.environment.Environment.get_selected_environment_names",
    "فورسايت_كور_ينفيرونمينت_ينفيرونمينت_جلب_ينف_بوكيت_اسم": "foursight_core.environment.Environment.get_env_bucket_name",
    "فورسايت_كور_ينفيرونمينت_ينفيرونمينت_جلب_ينفيرونمينت_اند_بوكيت_معلومات": "foursight_core.environment.Environment.get_environment_and_bucket_info",
    "فورسايت_كور_ينفيرونمينت_ينفيرونمينت_جلب_ينفيرونمينت_اند_بوكيت_معلومات_ين_باتش": "foursight_core.environment.Environment.get_environment_and_bucket_info_in_batch",
    "فورسايت_كور_ينفيرونمينت_ينفيرونمينت_جلب_ينفيرونمينت_معلومات_فروم_س_3": "foursight_core.environment.Environment.get_environment_info_from_s3",
    "فورسايت_كور_ينفيرونمينت_ينفيرونمينت_قائمة_فاليد_ستشيدول_ينفيرونمينت_ناميس": "foursight_core.environment.Environment.list_valid_schedule_environment_names",
    "فورسايت_كور_ينفيرونمينت_ينفيرونمينت_قائمة_فريد_ينفيرونمينت_ناميس": "foursight_core.environment.Environment.list_unique_environment_names",
    "فورسايت_كور_ينفيرونمينت_ينفيرونمينت_قائمة_ينفيرونمينت_ناميس": "foursight_core.environment.Environment.list_environment_names",
    "فورسايت_كور_ينفيرونمينت_ينفيرونمينت_هل_فاليد_ينفيرونمينت_اسم": "foursight_core.environment.Environment.is_valid_environment_name",
}

FOURSIGHT_CORE_CONSTS = {
    "فورسايت_كور_تشيك_ستشيما_تشيك_ستشيما_UUID_فورمات": "foursight_core.check_schema.CheckSchema.UUID_FORMAT",
    "فورسايت_كور_ديبلوي_ديبلوي_افتراضي_لامبدا_مهلة": "foursight_core.deploy.Deploy.DEFAULT_LAMBDA_TIMEOUT",
    "فورسايت_كور_راوت_بريفيكسيس_ROUTE_EMPTY_بريفيكس": "foursight_core.route_prefixes.ROUTE_EMPTY_PREFIX",
    "فورسايت_كور_راوت_بريفيكسيس_ROUTE_بريفيكس": "foursight_core.route_prefixes.ROUTE_PREFIX",
    "فورسايت_كور_راوت_بريفيكسيس_ROUTE_بريفيكس_يكسبليسيت": "foursight_core.route_prefixes.ROUTE_PREFIX_EXPLICIT",
    "فورسايت_كور_راوت_بريفيكسيس_تشاليك_LOCAL": "foursight_core.route_prefixes.CHALICE_LOCAL",
    "فورسايت_كور_ستاج_ستاج_ينكاتش_رونير_NAME": "foursight_core.stage.Stage.ENCACHE_RUNNER_NAME",
    "فورسايت_كور_يدينتيتي_جلوبال_ابليكاتيون_كونفيجوراتيون": "foursight_core.identity.GLOBAL_APPLICATION_CONFIGURATION",
    "فورسايت_كور_يس_كونيكتيون_ES_كونيكتيون_ES_سيرتش_SIZE": "foursight_core.es_connection.ESConnection.ES_SEARCH_SIZE",
}

IMPORT_MODULES = ['foursight_core', 'foursight_core.abstract_connection', 'foursight_core.boto_s3', 'foursight_core.boto_sqs', 'foursight_core.buckets', 'foursight_core.captured_output', 'foursight_core.check_schema', 'foursight_core.checks.helpers.sys_utils', 'foursight_core.checks.helpers.wrangler_utils', 'foursight_core.deploy', 'foursight_core.environment', 'foursight_core.es_connection', 'foursight_core.exceptions', 'foursight_core.fs_connection', 'foursight_core.identity', 'foursight_core.package', 'foursight_core.route_prefixes', 'foursight_core.run_result', 'foursight_core.s3_connection', 'foursight_core.sqs_utils', 'foursight_core.stage']
IMPORT_CHECK = r"(?<![\w.])(?:foursight_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FOURSIGHT_CORE_HELP = [
    "# foursight_core - مكتبة foursight_core للغة APL",
]

_FOURSIGHT_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _foursight_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FOURSIGHT_CORE_CONSTS:
        return FOURSIGHT_CORE_CONSTS[word]
    if word in FOURSIGHT_CORE_FUNCS:
        return FOURSIGHT_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FOURSIGHT_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FOURSIGHT_CORE_TOKEN.sub(_foursight_core_replace, text)
