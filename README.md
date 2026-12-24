# مكتبة adbuart للغة APL

مكتبة adbuart للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `adbuart`.

## التثبيت

```
عمار مكتبة تحميل adbuart
```

أو من داخل مشروعك:

```apl
استورد adbuart
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `adbuart`، فلازم تكون متسطبة:

```
pip install adbuart
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 60، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ادب_يوارت_كلي_أغلق_فد_يف_ونيد` | `adbuart.cli.close_fd_if_owned` | دالة |
| `ادب_يوارت_كلي_إنشاء_سيملينك` | `adbuart.cli.create_symlink` | دالة |
| `ادب_يوارت_كلي_احذف_سيملينك_يف_ونيد` | `adbuart.cli.remove_symlink_if_owned` | دالة |
| `ادب_يوارت_كلي_ادب` | `adbuart.cli.Adb` | دالة |
| `ادب_يوارت_كلي_ادب_بوبين_شيل_ت` | `adbuart.cli.Adb.popen_shell_t` | دالة |
| `ادب_يوارت_كلي_ادب_سيريال` | `adbuart.cli.AdbSerial` | دالة |
| `ادب_يوارت_كلي_ادب_سيريال_أغلق` | `adbuart.cli.AdbSerial.close` | دالة |
| `ادب_يوارت_كلي_ادب_سيريال_اقرأ` | `adbuart.cli.AdbSerial.read` | دالة |
| `ادب_يوارت_كلي_ادب_سيريال_اكتب` | `adbuart.cli.AdbSerial.write` | دالة |
| `ادب_يوارت_كلي_ادب_سيريال_فلوش` | `adbuart.cli.AdbSerial.flush` | دالة |
| `ادب_يوارت_كلي_ادب_سيريال_كانسيل_اقرأ` | `adbuart.cli.AdbSerial.cancel_read` | دالة |
| `ادب_يوارت_كلي_ادب_شغّل` | `adbuart.cli.Adb.run` | دالة |
| `ادب_يوارت_كلي_ادب_شيل` | `adbuart.cli.Adb.shell` | دالة |
| `ادب_يوارت_كلي_ادب_مينيتيرم` | `adbuart.cli.AdbMiniterm` | دالة |
| `ادب_يوارت_كلي_ادب_مينيتيرم_جلب_هيلب_نص` | `adbuart.cli.AdbMiniterm.get_help_text` | دالة |
| `ادب_يوارت_كلي_ادب_مينيتيرم_ريدير` | `adbuart.cli.AdbMiniterm.reader` | دالة |
| `ادب_يوارت_كلي_ادب_مينيتيرم_هاندل_مينو_مفتاح` | `adbuart.cli.AdbMiniterm.handle_menu_key` | دالة |
| `ادب_يوارت_كلي_ادب_مينيتيرم_وريتير` | `adbuart.cli.AdbMiniterm.writer` | دالة |
| `ادب_يوارت_كلي_اقرأ_مقطع` | `adbuart.cli.read_chunk` | دالة |
| `ادب_يوارت_كلي_اكتب_كل` | `adbuart.cli.write_all` | دالة |
| `ادب_يوارت_كلي_انسخ_افيلابل` | `adbuart.cli.copy_available` | دالة |
| `ادب_يوارت_كلي_بارس_ارجس` | `adbuart.cli.parse_args` | دالة |
| `ادب_يوارت_كلي_باود_سينتشرونيزير` | `adbuart.cli.BaudSynchronizer` | دالة |
| `ادب_يوارت_كلي_باود_سينتشرونيزير_تزامن_نو` | `adbuart.cli.BaudSynchronizer.sync_now` | دالة |
| `ادب_يوارت_كلي_باود_سينتشرونيزير_تزامن_يف_دوي` | `adbuart.cli.BaudSynchronizer.sync_if_due` | دالة |
| `ادب_يوارت_كلي_بريبار_ريموت_وارت` | `adbuart.cli.prepare_remote_uart` | دالة |
| `ادب_يوارت_كلي_بريبار_ريموت_وارت_خطأ` | `adbuart.cli.PrepareRemoteUartError` | دالة |
| `ادب_يوارت_كلي_بريدج_باثس` | `adbuart.cli.BridgePaths` | دالة |
| `ادب_يوارت_كلي_بريدج_رونتيم` | `adbuart.cli.BridgeRuntime` | دالة |
| `ادب_يوارت_كلي_بريدج_رونتيم_تيردون` | `adbuart.cli.BridgeRuntime.teardown` | دالة |
| `ادب_يوارت_كلي_بويلد_ادب_ارجس` | `adbuart.cli.build_adb_args` | دالة |
| `ادب_يوارت_كلي_بويلد_ريموت_كوماند` | `adbuart.cli.build_remote_command` | دالة |
| `ادب_يوارت_كلي_بويلد_ستي_كوماند` | `adbuart.cli.build_stty_command` | دالة |
| `ادب_يوارت_كلي_تزامن_بتي_باود_يف_تشانجيد` | `adbuart.cli.sync_pty_baud_if_changed` | دالة |
| `ادب_يوارت_كلي_تيرمينال_رونتيم` | `adbuart.cli.TerminalRuntime` | دالة |
| `ادب_يوارت_كلي_تيرمينال_رونتيم_تيردون` | `adbuart.cli.TerminalRuntime.teardown` | دالة |
| `ادب_يوارت_كلي_تيرميوس_باود_اسم` | `adbuart.cli.termios_baud_name` | دالة |
| `ادب_يوارت_كلي_جلب_رتوس_وارت_حالة` | `adbuart.cli.get_rtos_uart_state` | دالة |
| `ادب_يوارت_كلي_درين_إلى_يوف` | `adbuart.cli.drain_to_eof` | دالة |
| `ادب_يوارت_كلي_ريبورت_سيسيون_خطأ` | `adbuart.cli.report_session_error` | دالة |
| `ادب_يوارت_كلي_ريستور_رتوس_تسجيل` | `adbuart.cli.restore_rtos_logging` | دالة |
| `ادب_يوارت_كلي_ريسولف_سيريال` | `adbuart.cli.resolve_serial` | دالة |
| `ادب_يوارت_كلي_شغّل_بريدج` | `adbuart.cli.run_bridge` | دالة |
| `ادب_يوارت_كلي_شغّل_تيرمينال` | `adbuart.cli.run_terminal` | دالة |
| `ادب_يوارت_كلي_شغّل_ريموت_كوماندس` | `adbuart.cli.run_remote_commands` | دالة |
| `ادب_يوارت_كلي_شغّل_كمد_بعد` | `adbuart.cli.run_cmd_after` | دالة |
| `ادب_يوارت_كلي_ضبط_راو` | `adbuart.cli.set_raw` | دالة |
| `ادب_يوارت_كلي_ضبط_رتوس_وارت_حالة` | `adbuart.cli.set_rtos_uart_state` | دالة |
| `ادب_يوارت_كلي_ضبط_فد_باود` | `adbuart.cli.set_fd_baud` | دالة |
| `ادب_يوارت_كلي_فاليدات_اسم` | `adbuart.cli.validate_name` | دالة |
| `ادب_يوارت_كلي_فوروارد_لوب` | `adbuart.cli.forward_loop` | دالة |
| `ادب_يوارت_كلي_قائمة_ادب_ديفيك_سيريالس` | `adbuart.cli.list_adb_device_serials` | دالة |
| `ادب_يوارت_كلي_كلينوب_قبل_رونتيم` | `adbuart.cli.cleanup_before_runtime` | دالة |
| `ادب_يوارت_كلي_لوكال_قفل` | `adbuart.cli.LocalLock` | دالة |
| `ادب_يوارت_كلي_لوكال_قفل_اكوير` | `adbuart.cli.LocalLock.acquire` | دالة |
| `ادب_يوارت_كلي_لوكال_قفل_ريليس` | `adbuart.cli.LocalLock.release` | دالة |
| `ادب_يوارت_كلي_لوكال_قفل_هل_هيلد` | `adbuart.cli.LocalLock.is_held` | دالة |
| `ادب_يوارت_كلي_مين` | `adbuart.cli.main` | دالة |
| `ادب_يوارت_كلي_وارن_ستدير` | `adbuart.cli.warn_stderr` | دالة |
| `ادب_يوارت_كلي_ينستال_سيجنال_هاندليرس` | `adbuart.cli.install_signal_handlers` | دالة |
| `ادب_يوارت_كلي_BAUD_SYNC_POLL_MS` | `adbuart.cli.BAUD_SYNC_POLL_MS` | ثابت |
| `ادب_يوارت_كلي_COPY_SIZE` | `adbuart.cli.COPY_SIZE` | ثابت |
| `ادب_يوارت_كلي_PTY_بريدج_سوبورتيد` | `adbuart.cli.PTY_BRIDGE_SUPPORTED` | ثابت |
| `ادب_يوارت_كلي_افتراضي_BAUD` | `adbuart.cli.DEFAULT_BAUD` | ثابت |
| `ادب_يوارت_كلي_افتراضي_CMD_AFTER` | `adbuart.cli.DEFAULT_CMD_AFTER` | ثابت |
| `ادب_يوارت_كلي_افتراضي_CMD_قبل` | `adbuart.cli.DEFAULT_CMD_BEFORE` | ثابت |
| `ادب_يوارت_كلي_افتراضي_ريموت_TTY` | `adbuart.cli.DEFAULT_REMOTE_TTY` | ثابت |
| `ادب_يوارت_كلي_نوافذ_HOST` | `adbuart.cli.WINDOWS_HOST` | ثابت |
