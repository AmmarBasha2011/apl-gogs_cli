Last updated: 2026-12-28

# مكتبة gogs_cli للغة APL

مكتبة gogs_cli للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gogs_cli`.

## التثبيت

```
عمار مكتبة تحميل gogs_cli
```

أو من داخل مشروعك:

```apl
استورد gogs_cli
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gogs_cli`، فلازم تكون متسطبة:

```
pip install gogs-cli
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 28، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_جوجس_كلي_CLI` | `gogs_cli.gogs_cli.CLI` | دالة |
| `مكتبة_جوجس_كلي_CLI_إنشاء_بارسير` | `gogs_cli.gogs_cli.CLI.create_parser` | دالة |
| `مكتبة_جوجس_كلي_CLI_إنشاء_ريبوسيتوري` | `gogs_cli.gogs_cli.CLI.create_repository` | دالة |
| `مكتبة_جوجس_كلي_CLI_احذف_ريبوسيتوري` | `gogs_cli.gogs_cli.CLI.delete_repository` | دالة |
| `مكتبة_جوجس_كلي_CLI_حدّث_إعداد_فروم_ارجس` | `gogs_cli.gogs_cli.CLI.update_config_from_args` | دالة |
| `مكتبة_جوجس_كلي_CLI_شغّل_اسينك` | `gogs_cli.gogs_cli.CLI.run_async` | دالة |
| `مكتبة_جوجس_كلي_CLI_شغّل_تزامن` | `gogs_cli.gogs_cli.CLI.run_sync` | دالة |
| `مكتبة_جوجس_كلي_CLI_قائمة_ريبوسيتوريس` | `gogs_cli.gogs_cli.CLI.list_repositories` | دالة |
| `مكتبة_جوجس_كلي_CLI_كلون_ريبوسيتوري` | `gogs_cli.gogs_cli.CLI.clone_repository` | دالة |
| `مكتبة_جوجس_كلي_CLI_ميجرات_ريبوسيتوري` | `gogs_cli.gogs_cli.CLI.migrate_repository` | دالة |
| `مكتبة_جوجس_كلي_CLI_هاندل_إعداد_كوماند` | `gogs_cli.gogs_cli.CLI.handle_config_command` | دالة |
| `مكتبة_جوجس_كلي_CLI_هاندل_ريبو_كوماند` | `gogs_cli.gogs_cli.CLI.handle_repo_command` | دالة |
| `مكتبة_جوجس_كلي_CLI_هاندل_وسير_كوماند` | `gogs_cli.gogs_cli.CLI.handle_user_command` | دالة |
| `مكتبة_جوجس_كلي_جوجس_API` | `gogs_cli.gogs_cli.GogsAPI` | دالة |
| `مكتبة_جوجس_كلي_جوجس_API_أغلق` | `gogs_cli.gogs_cli.GogsAPI.close` | دالة |
| `مكتبة_جوجس_كلي_جوجس_API_إنشاء_ريبوسيتوري` | `gogs_cli.gogs_cli.GogsAPI.create_repository` | دالة |
| `مكتبة_جوجس_كلي_جوجس_API_احذف_ريبوسيتوري` | `gogs_cli.gogs_cli.GogsAPI.delete_repository` | دالة |
| `مكتبة_جوجس_كلي_جوجس_API_جلب_ريبوسيتوري_معلومات` | `gogs_cli.gogs_cli.GogsAPI.get_repository_info` | دالة |
| `مكتبة_جوجس_كلي_جوجس_API_جلب_سيسيون` | `gogs_cli.gogs_cli.GogsAPI.get_session` | دالة |
| `مكتبة_جوجس_كلي_جوجس_API_جلب_كورينت_وسير` | `gogs_cli.gogs_cli.GogsAPI.get_current_user` | دالة |
| `مكتبة_جوجس_كلي_جوجس_API_قائمة_ريبوسيتوريس` | `gogs_cli.gogs_cli.GogsAPI.list_repositories` | دالة |
| `مكتبة_جوجس_كلي_جوجس_API_ميجرات_ريبوسيتوري` | `gogs_cli.gogs_cli.GogsAPI.migrate_repository` | دالة |
| `مكتبة_جوجس_كلي_جوجس_إعداد` | `gogs_cli.gogs_cli.GogsConfig` | دالة |
| `مكتبة_جوجس_كلي_جيت_وبيراتيونس` | `gogs_cli.gogs_cli.GitOperations` | دالة |
| `مكتبة_جوجس_كلي_جيت_وبيراتيونس_تشيك_جيت_افيلابل` | `gogs_cli.gogs_cli.GitOperations.check_git_available` | دالة |
| `مكتبة_جوجس_كلي_جيت_وبيراتيونس_كلون_ريبوسيتوري` | `gogs_cli.gogs_cli.GitOperations.clone_repository` | دالة |
| `مكتبة_جوجس_كلي_كوستوم_ريتش_هيلب_فورماتير` | `gogs_cli.gogs_cli.CustomRichHelpFormatter` | دالة |
| `مكتبة_جوجس_كلي_مين` | `gogs_cli.gogs_cli.main` | دالة |
| `مكتبة_جوجس_كلي_RICH_افيلابل` | `gogs_cli.gogs_cli.RICH_AVAILABLE` | ثابت |
| `مكتبة_جوجس_كلي_إعداد_افيلابل` | `gogs_cli.gogs_cli.CONFIG_AVAILABLE` | ثابت |
| `مكتبة_جوجس_كلي_كليبورد_افيلابل` | `gogs_cli.gogs_cli.CLIPBOARD_AVAILABLE` | ثابت |
