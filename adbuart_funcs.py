"""مولّد تلقائياً — مكتبة adbuart لـ APL.

مكتبة adbuart للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adbuart، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADBUART_FUNCS = {
    "ادب_يوارت_كلي_أغلق_فد_يف_ونيد": "adbuart.cli.close_fd_if_owned",
    "ادب_يوارت_كلي_إنشاء_سيملينك": "adbuart.cli.create_symlink",
    "ادب_يوارت_كلي_احذف_سيملينك_يف_ونيد": "adbuart.cli.remove_symlink_if_owned",
    "ادب_يوارت_كلي_ادب": "adbuart.cli.Adb",
    "ادب_يوارت_كلي_ادب_بوبين_شيل_ت": "adbuart.cli.Adb.popen_shell_t",
    "ادب_يوارت_كلي_ادب_سيريال": "adbuart.cli.AdbSerial",
    "ادب_يوارت_كلي_ادب_سيريال_أغلق": "adbuart.cli.AdbSerial.close",
    "ادب_يوارت_كلي_ادب_سيريال_اقرأ": "adbuart.cli.AdbSerial.read",
    "ادب_يوارت_كلي_ادب_سيريال_اكتب": "adbuart.cli.AdbSerial.write",
    "ادب_يوارت_كلي_ادب_سيريال_فلوش": "adbuart.cli.AdbSerial.flush",
    "ادب_يوارت_كلي_ادب_سيريال_كانسيل_اقرأ": "adbuart.cli.AdbSerial.cancel_read",
    "ادب_يوارت_كلي_ادب_شغّل": "adbuart.cli.Adb.run",
    "ادب_يوارت_كلي_ادب_شيل": "adbuart.cli.Adb.shell",
    "ادب_يوارت_كلي_ادب_مينيتيرم": "adbuart.cli.AdbMiniterm",
    "ادب_يوارت_كلي_ادب_مينيتيرم_جلب_هيلب_نص": "adbuart.cli.AdbMiniterm.get_help_text",
    "ادب_يوارت_كلي_ادب_مينيتيرم_ريدير": "adbuart.cli.AdbMiniterm.reader",
    "ادب_يوارت_كلي_ادب_مينيتيرم_هاندل_مينو_مفتاح": "adbuart.cli.AdbMiniterm.handle_menu_key",
    "ادب_يوارت_كلي_ادب_مينيتيرم_وريتير": "adbuart.cli.AdbMiniterm.writer",
    "ادب_يوارت_كلي_اقرأ_مقطع": "adbuart.cli.read_chunk",
    "ادب_يوارت_كلي_اكتب_كل": "adbuart.cli.write_all",
    "ادب_يوارت_كلي_انسخ_افيلابل": "adbuart.cli.copy_available",
    "ادب_يوارت_كلي_بارس_ارجس": "adbuart.cli.parse_args",
    "ادب_يوارت_كلي_باود_سينتشرونيزير": "adbuart.cli.BaudSynchronizer",
    "ادب_يوارت_كلي_باود_سينتشرونيزير_تزامن_نو": "adbuart.cli.BaudSynchronizer.sync_now",
    "ادب_يوارت_كلي_باود_سينتشرونيزير_تزامن_يف_دوي": "adbuart.cli.BaudSynchronizer.sync_if_due",
    "ادب_يوارت_كلي_بريبار_ريموت_وارت": "adbuart.cli.prepare_remote_uart",
    "ادب_يوارت_كلي_بريبار_ريموت_وارت_خطأ": "adbuart.cli.PrepareRemoteUartError",
    "ادب_يوارت_كلي_بريدج_باثس": "adbuart.cli.BridgePaths",
    "ادب_يوارت_كلي_بريدج_رونتيم": "adbuart.cli.BridgeRuntime",
    "ادب_يوارت_كلي_بريدج_رونتيم_تيردون": "adbuart.cli.BridgeRuntime.teardown",
    "ادب_يوارت_كلي_بويلد_ادب_ارجس": "adbuart.cli.build_adb_args",
    "ادب_يوارت_كلي_بويلد_ريموت_كوماند": "adbuart.cli.build_remote_command",
    "ادب_يوارت_كلي_بويلد_ستي_كوماند": "adbuart.cli.build_stty_command",
    "ادب_يوارت_كلي_تزامن_بتي_باود_يف_تشانجيد": "adbuart.cli.sync_pty_baud_if_changed",
    "ادب_يوارت_كلي_تيرمينال_رونتيم": "adbuart.cli.TerminalRuntime",
    "ادب_يوارت_كلي_تيرمينال_رونتيم_تيردون": "adbuart.cli.TerminalRuntime.teardown",
    "ادب_يوارت_كلي_تيرميوس_باود_اسم": "adbuart.cli.termios_baud_name",
    "ادب_يوارت_كلي_جلب_رتوس_وارت_حالة": "adbuart.cli.get_rtos_uart_state",
    "ادب_يوارت_كلي_درين_إلى_يوف": "adbuart.cli.drain_to_eof",
    "ادب_يوارت_كلي_ريبورت_سيسيون_خطأ": "adbuart.cli.report_session_error",
    "ادب_يوارت_كلي_ريستور_رتوس_تسجيل": "adbuart.cli.restore_rtos_logging",
    "ادب_يوارت_كلي_ريسولف_سيريال": "adbuart.cli.resolve_serial",
    "ادب_يوارت_كلي_شغّل_بريدج": "adbuart.cli.run_bridge",
    "ادب_يوارت_كلي_شغّل_تيرمينال": "adbuart.cli.run_terminal",
    "ادب_يوارت_كلي_شغّل_ريموت_كوماندس": "adbuart.cli.run_remote_commands",
    "ادب_يوارت_كلي_شغّل_كمد_بعد": "adbuart.cli.run_cmd_after",
    "ادب_يوارت_كلي_ضبط_راو": "adbuart.cli.set_raw",
    "ادب_يوارت_كلي_ضبط_رتوس_وارت_حالة": "adbuart.cli.set_rtos_uart_state",
    "ادب_يوارت_كلي_ضبط_فد_باود": "adbuart.cli.set_fd_baud",
    "ادب_يوارت_كلي_فاليدات_اسم": "adbuart.cli.validate_name",
    "ادب_يوارت_كلي_فوروارد_لوب": "adbuart.cli.forward_loop",
    "ادب_يوارت_كلي_قائمة_ادب_ديفيك_سيريالس": "adbuart.cli.list_adb_device_serials",
    "ادب_يوارت_كلي_كلينوب_قبل_رونتيم": "adbuart.cli.cleanup_before_runtime",
    "ادب_يوارت_كلي_لوكال_قفل": "adbuart.cli.LocalLock",
    "ادب_يوارت_كلي_لوكال_قفل_اكوير": "adbuart.cli.LocalLock.acquire",
    "ادب_يوارت_كلي_لوكال_قفل_ريليس": "adbuart.cli.LocalLock.release",
    "ادب_يوارت_كلي_لوكال_قفل_هل_هيلد": "adbuart.cli.LocalLock.is_held",
    "ادب_يوارت_كلي_مين": "adbuart.cli.main",
    "ادب_يوارت_كلي_وارن_ستدير": "adbuart.cli.warn_stderr",
    "ادب_يوارت_كلي_ينستال_سيجنال_هاندليرس": "adbuart.cli.install_signal_handlers",
}

ADBUART_CONSTS = {
    "ادب_يوارت_كلي_BAUD_SYNC_POLL_MS": "adbuart.cli.BAUD_SYNC_POLL_MS",
    "ادب_يوارت_كلي_COPY_SIZE": "adbuart.cli.COPY_SIZE",
    "ادب_يوارت_كلي_PTY_بريدج_سوبورتيد": "adbuart.cli.PTY_BRIDGE_SUPPORTED",
    "ادب_يوارت_كلي_افتراضي_BAUD": "adbuart.cli.DEFAULT_BAUD",
    "ادب_يوارت_كلي_افتراضي_CMD_AFTER": "adbuart.cli.DEFAULT_CMD_AFTER",
    "ادب_يوارت_كلي_افتراضي_CMD_قبل": "adbuart.cli.DEFAULT_CMD_BEFORE",
    "ادب_يوارت_كلي_افتراضي_ريموت_TTY": "adbuart.cli.DEFAULT_REMOTE_TTY",
    "ادب_يوارت_كلي_نوافذ_HOST": "adbuart.cli.WINDOWS_HOST",
}

IMPORT_MODULES = ['adbuart', 'adbuart.cli']
IMPORT_CHECK = r"(?<![\w.])(?:adbuart)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADBUART_HELP = [
    "# adbuart - مكتبة adbuart للغة APL",
]

_ADBUART_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adbuart_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADBUART_CONSTS:
        return ADBUART_CONSTS[word]
    if word in ADBUART_FUNCS:
        return ADBUART_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADBUART_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADBUART_TOKEN.sub(_adbuart_replace, text)
