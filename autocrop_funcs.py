"""مولّد تلقائياً — مكتبة autocrop لـ APL.

مكتبة autocrop للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية autocrop، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUTOCROP_FUNCS = {
    "مكتبة_اليجنمينت_اليجن_فاك": "autocrop.alignment.align_face",
    "مكتبة_اليجنمينت_ترانسفورم_بوكس": "autocrop.alignment.transform_box",
    "مكتبة_اليجنمينت_ي_انجل": "autocrop.alignment.eye_angle",
    "مكتبة_اوتوكروب_افتح_ملف": "autocrop.autocrop.open_file",
    "مكتبة_اوتوكروب_بجر_إلى_ربج": "autocrop.autocrop.bgr_to_rbg",
    "مكتبة_اوتوكروب_بيرب": "autocrop.autocrop.perp",
    "مكتبة_اوتوكروب_تشيك_بوسيتيف_سكالار": "autocrop.autocrop.check_positive_scalar",
    "مكتبة_اوتوكروب_ديتيكتور_كولور_يماج": "autocrop.autocrop.detector_color_image",
    "مكتبة_اوتوكروب_ديستانك": "autocrop.autocrop.distance",
    "مكتبة_اوتوكروب_فاك_ديتيكتور": "autocrop.autocrop.FaceDetector",
    "مكتبة_اوتوكروب_فاك_ديتيكتور_ديتيكت": "autocrop.autocrop.FaceDetector.detect",
    "مكتبة_اوتوكروب_كروبير": "autocrop.autocrop.Cropper",
    "مكتبة_اوتوكروب_كروبير_كروب": "autocrop.autocrop.Cropper.crop",
    "مكتبة_اوتوكروب_يماج_اقرأ_خطأ": "autocrop.autocrop.ImageReadError",
    "مكتبة_اوتوكروب_ينتيرسيكت": "autocrop.autocrop.intersect",
    "مكتبة_تيمينج_مارك_يمبورتس_كومبليت": "autocrop.timing.mark_imports_complete",
    "مكتبة_تيمينج_يمبورت_ثوانٍ": "autocrop.timing.import_seconds",
    "مكتبة_دياجنوستيكس_اليجنمينت_دياجنوستيكس": "autocrop.diagnostics.AlignmentDiagnostics",
    "مكتبة_دياجنوستيكس_بوينت": "autocrop.diagnostics.Point",
    "مكتبة_دياجنوستيكس_ديتيكتور_دياجنوستيكس": "autocrop.diagnostics.DetectorDiagnostics",
    "مكتبة_دياجنوستيكس_ديتيكتيد_فاك": "autocrop.diagnostics.DetectedFace",
    "مكتبة_دياجنوستيكس_ريكتانجل": "autocrop.diagnostics.Rectangle",
    "مكتبة_دياجنوستيكس_كروب_دياجنوستيكس": "autocrop.diagnostics.CropDiagnostics",
    "مكتبة_دياجنوستيكس_كروب_نتيجة": "autocrop.diagnostics.CropResult",
    "مكتبة_دياجنوستيكس_يماج_حجم": "autocrop.diagnostics.ImageSize",
    "مكتبة_ريبورتينج_اكتب": "autocrop.reporting.write",
    "مكتبة_ريبورتينج_ريبورت_خطأ": "autocrop.reporting.report_error",
    "مكتبة_ريبورتينج_سام_ملف": "autocrop.reporting.same_file",
    "مكتبة_ريبورتينج_فاليدات_ديستيناتيون": "autocrop.reporting.validate_destination",
    "مكتبة_ريبورتينج_كلي_ريبورت": "autocrop.reporting.CliReport",
    "مكتبة_ريبورتينج_كلي_ريبورت_إلى_قاموس": "autocrop.reporting.CliReport.to_dict",
    "مكتبة_كلي_ارجومينت_بارسير": "autocrop.cli.ArgumentParser",
    "مكتبة_كلي_ارجومينت_بارسير_خطأ": "autocrop.cli.ArgumentParser.error",
    "مكتبة_كلي_اقرأ_ينبوت_ملف": "autocrop.cli.read_input_file",
    "مكتبة_كلي_اوتبوت": "autocrop.cli.output",
    "مكتبة_كلي_اوتبوت_بايتات": "autocrop.cli.output_bytes",
    "مكتبة_كلي_اوتبوت_فورمات": "autocrop.cli.output_format",
    "مكتبة_كلي_بارس_ارجس": "autocrop.cli.parse_args",
    "مكتبة_كلي_برينت_فيربوس": "autocrop.cli.print_verbose",
    "مكتبة_كلي_حجم": "autocrop.cli.size",
    "مكتبة_كلي_ريسولف_ملف_اوتبوت": "autocrop.cli.resolve_file_output",
    "مكتبة_كلي_شغّل_سينجل_ملف_نمط": "autocrop.cli.run_single_file_mode",
    "مكتبة_كلي_شغّل_كروب": "autocrop.cli.run_crop",
    "مكتبة_كلي_فاليدات_اوتبوت_يكستينسيون": "autocrop.cli.validate_output_extension",
    "مكتبة_كلي_فينيش_تيمينجس": "autocrop.cli.finish_timings",
    "مكتبة_كلي_فينيش_ريبورت": "autocrop.cli.finish_report",
    "مكتبة_كلي_كروب_ستدين_إلى_ستداوت": "autocrop.cli.crop_stdin_to_stdout",
    "مكتبة_كلي_كروب_ملف_إلى_اوتبوت": "autocrop.cli.crop_file_to_output",
    "مكتبة_كلي_كروبير_اري_فروم_بيلو_يماج": "autocrop.cli.cropper_array_from_pillow_image",
    "مكتبة_كلي_كلي_ارجومينتس": "autocrop.cli.CliArguments",
    "مكتبة_كلي_كلي_خطأ": "autocrop.cli.CliError",
    "مكتبة_كلي_كوماند_سطر_ينتيرفاك": "autocrop.cli.command_line_interface",
    "مكتبة_كلي_ميسور": "autocrop.cli.measure",
    "مكتبة_كلي_يماج_فور_فورمات": "autocrop.cli.image_for_format",
    "مكتبة_كلي_يمبتي_تيمينجس": "autocrop.cli.empty_timings",
    "مكتبة_كلي_ينبوت_مسار": "autocrop.cli.input_path",
    "مكتبة_ميجراتيون_تشيك_كروب_ارجومينتس": "autocrop.migration.check_crop_arguments",
    "مكتبة_ميجراتيون_تشيك_كونستروكتور_ارجومينتس": "autocrop.migration.check_constructor_arguments",
    "مكتبة_ميجراتيون_ريموفيد_خيار_ميساج": "autocrop.migration.removed_option_message",
    "مكتبة_ميجراتيون_ريموفيد_كلي_خيار": "autocrop.migration.removed_cli_option",
    "مكتبة_ميجراتيون_ريموفيد_مودول_اتريبوت": "autocrop.migration.removed_module_attribute",
    "مكتبة_ميجراتيون_ميجراتيون_ميساج": "autocrop.migration.migration_message",
    "مكتبة_يونيت_ديكود_ديتيكتيونس": "autocrop.yunet.decode_detections",
    "مكتبة_يونيت_يو_نيت_ديتيكتور": "autocrop.yunet.YuNetDetector",
    "مكتبة_يونيت_يو_نيت_ديتيكتور_ديتيكت": "autocrop.yunet.YuNetDetector.detect",
}

AUTOCROP_CONSTS = {
    "مكتبة_تيمينج_يمبورت_START": "autocrop.timing.IMPORT_START",
    "مكتبة_كلي_ورينتاتيون_EXIF_TAG": "autocrop.cli.ORIENTATION_EXIF_TAG",
    "مكتبة_كونستانتس_YUNET_MODEL": "autocrop.constants.YUNET_MODEL",
    "مكتبة_ميجراتيون_FAQ_URL": "autocrop.migration.FAQ_URL",
    "مكتبة_يونيت_YUNET_MODEL": "autocrop.yunet.YUNET_MODEL",
}

IMPORT_MODULES = ['autocrop', 'autocrop.alignment', 'autocrop.autocrop', 'autocrop.cli', 'autocrop.constants', 'autocrop.diagnostics', 'autocrop.migration', 'autocrop.reporting', 'autocrop.timing', 'autocrop.yunet']
IMPORT_CHECK = r"(?<![\w.])(?:autocrop)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUTOCROP_HELP = [
    "# autocrop - مكتبة autocrop للغة APL",
]

_AUTOCROP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _autocrop_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUTOCROP_CONSTS:
        return AUTOCROP_CONSTS[word]
    if word in AUTOCROP_FUNCS:
        return AUTOCROP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUTOCROP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUTOCROP_TOKEN.sub(_autocrop_replace, text)
