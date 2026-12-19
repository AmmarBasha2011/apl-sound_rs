"""مولّد تلقائياً — مكتبة sound_rs لـ APL.

مكتبة sound_rs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sound_rs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOUND_RS_FUNCS = {
    "ساوند_آر_إس_ساوند_رس_اربط": "sound_rs.sound_rs.join",
    "ساوند_آر_إس_ساوند_رس_اكتب": "sound_rs.sound_rs.write",
    "ساوند_آر_إس_ساوند_رس_اكتب_بايتات": "sound_rs.sound_rs.write_bytes",
    "ساوند_آر_إس_ساوند_رس_بروب": "sound_rs.sound_rs.probe",
    "ساوند_آر_إس_ساوند_رس_بلي_اري": "sound_rs.sound_rs.play_array",
    "ساوند_آر_إس_ساوند_رس_بلي_اوديو": "sound_rs.sound_rs.play_audio",
    "ساوند_آر_إس_ساوند_رس_بلي_سين_واف": "sound_rs.sound_rs.play_sine_wave",
    "ساوند_آر_إس_ساوند_رس_بيك": "sound_rs.sound_rs.peak",
    "ساوند_آر_إس_ساوند_رس_تريم": "sound_rs.sound_rs.trim",
    "ساوند_آر_إس_ساوند_رس_جلب_اوديو_معلومات": "sound_rs.sound_rs.get_audio_info",
    "ساوند_آر_إس_ساوند_رس_جين": "sound_rs.sound_rs.gain",
    "ساوند_آر_إس_ساوند_رس_حمّل": "sound_rs.sound_rs.load",
    "ساوند_آر_إس_ساوند_رس_حمّل_بايتات": "sound_rs.sound_rs.load_bytes",
    "ساوند_آر_إس_ساوند_رس_حمّل_كثير": "sound_rs.sound_rs.load_many",
    "ساوند_آر_إس_ساوند_رس_خطأ": "sound_rs.SoundRsError",
    "ساوند_آر_إس_ساوند_رس_رمس": "sound_rs.sound_rs.rms",
    "ساوند_آر_إس_ساوند_رس_فاد": "sound_rs.sound_rs.fade",
    "ساوند_آر_إس_ساوند_رس_قائمة_ديفيسيس": "sound_rs.sound_rs.list_devices",
    "ساوند_آر_إس_ساوند_رس_قائمة_ينبوت_ديفيسيس": "sound_rs.sound_rs.list_input_devices",
    "ساوند_آر_إس_ساوند_رس_كلي": "sound_rs.sound_rs.cli",
    "ساوند_آر_إس_ساوند_رس_نورماليز": "sound_rs.sound_rs.normalize",
    "ساوند_آر_إس_ساوند_رس_هل_سوبورتيد_فورمات": "sound_rs.sound_rs.is_supported_format",
}

SOUND_RS_CONSTS = {
}

IMPORT_MODULES = ['sound_rs', 'sound_rs.sound_rs']
IMPORT_CHECK = r"(?<![\w.])(?:sound_rs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOUND_RS_HELP = [
    "# sound_rs - مكتبة sound_rs للغة APL",
]

_SOUND_RS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sound_rs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOUND_RS_CONSTS:
        return SOUND_RS_CONSTS[word]
    if word in SOUND_RS_FUNCS:
        return SOUND_RS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOUND_RS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOUND_RS_TOKEN.sub(_sound_rs_replace, text)
