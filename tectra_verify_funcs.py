"""مولّد تلقائياً — مكتبة tectra_verify لـ APL.

مكتبة tectra_verify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tectra_verify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TECTRA_VERIFY_FUNCS = {
    "تيكترا_فيريفي_فيريفي_فيريفي_يماج": "tectra_verify.verify.verify_image",
    "تيكترا_فيريفي_ميركل_فيريفي_ميركل_بروف": "tectra_verify.merkle.verify_merkle_proof",
    "تيكترا_فيريفي_هاشينج_كومبوت_بيرسيبتوال_هاش": "tectra_verify.hashing.compute_perceptual_hash",
    "تيكترا_فيريفي_هاشينج_كومبوت_شا_256": "tectra_verify.hashing.compute_sha256",
    "تيكترا_فيريفي_هاشينج_كومبوت_هاشيس": "tectra_verify.hashing.compute_hashes",
    "تيكترا_فيريفي_هاشينج_هامينج_ديستانك": "tectra_verify.hashing.hamming_distance",
    "تيكترا_فيريفي_واتيرمارك_يكستراكت_واتيرمارك": "tectra_verify.watermark.extract_watermark",
}

TECTRA_VERIFY_CONSTS = {
    "تيكترا_فيريفي_فيريفي_افتراضي_API_URL": "tectra_verify.verify.DEFAULT_API_URL",
    "تيكترا_فيريفي_كلي_افتراضي_API_URL": "tectra_verify.cli.DEFAULT_API_URL",
}

IMPORT_MODULES = ['tectra_verify', 'tectra_verify.cli', 'tectra_verify.hashing', 'tectra_verify.merkle', 'tectra_verify.verify', 'tectra_verify.watermark']
IMPORT_CHECK = r"(?<![\w.])(?:tectra_verify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TECTRA_VERIFY_HELP = [
    "# tectra_verify - مكتبة tectra_verify للغة APL",
]

_TECTRA_VERIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tectra_verify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TECTRA_VERIFY_CONSTS:
        return TECTRA_VERIFY_CONSTS[word]
    if word in TECTRA_VERIFY_FUNCS:
        return TECTRA_VERIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TECTRA_VERIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TECTRA_VERIFY_TOKEN.sub(_tectra_verify_replace, text)
