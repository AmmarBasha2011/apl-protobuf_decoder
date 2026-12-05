"""مولّد تلقائياً — مكتبة protobuf_decoder لـ APL.

مكتبة protobuf_decoder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية protobuf_decoder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROTOBUF_DECODER_FUNCS = {
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_بارسيد_ريسولتس": "protobuf_decoder.protobuf_decoder.ParsedResults",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_بارسيد_ريسولتس_إلى_قاموس": "protobuf_decoder.protobuf_decoder.ParsedResults.to_dict",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_بارسيد_نتيجة": "protobuf_decoder.protobuf_decoder.ParsedResult",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_بارسيد_نتيجة_إلى_قاموس": "protobuf_decoder.protobuf_decoder.ParsedResult.to_dict",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_بارسير": "protobuf_decoder.protobuf_decoder.Parser",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_بارسير_بارس": "protobuf_decoder.protobuf_decoder.Parser.parse",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_بارسير_هل_ميب_نيستيد_بروتوبوف": "protobuf_decoder.protobuf_decoder.Parser.is_maybe_nested_protobuf",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_بايتات_بوفير": "protobuf_decoder.protobuf_decoder.BytesBuffer",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_بايتات_بوفير_ألحق": "protobuf_decoder.protobuf_decoder.BytesBuffer.append",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_بايتات_بوفير_فلوش": "protobuf_decoder.protobuf_decoder.BytesBuffer.flush",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_ثابت_بيتس_قيمة": "protobuf_decoder.protobuf_decoder.FixedBitsValue",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_ثابت_بيتس_قيمة_إلى_قاموس": "protobuf_decoder.protobuf_decoder.FixedBitsValue.to_dict",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_حالة": "protobuf_decoder.protobuf_decoder.State",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_ريمين_مقطع_ترانساكتيون": "protobuf_decoder.protobuf_decoder.RemainChunkTransaction",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_ريمين_مقطع_ترانساكتيون_استهلك_مقطع": "protobuf_decoder.protobuf_decoder.RemainChunkTransaction.consume_chunk",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_ريمين_مقطع_ترانساكتيون_بدء": "protobuf_decoder.protobuf_decoder.RemainChunkTransaction.start",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_ريمين_مقطع_ترانساكتيون_دون": "protobuf_decoder.protobuf_decoder.RemainChunkTransaction.done",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_ريمين_مقطع_ترانساكتيون_فلوش_مقطع": "protobuf_decoder.protobuf_decoder.RemainChunkTransaction.flush_chunk",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_فيتشير": "protobuf_decoder.protobuf_decoder.Fetcher",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_فيتشير_ابحث": "protobuf_decoder.protobuf_decoder.Fetcher.seek",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_فيتشير_ضبط_بيانات_طول": "protobuf_decoder.protobuf_decoder.Fetcher.set_data_length",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_فيتشير_فيتش": "protobuf_decoder.protobuf_decoder.Fetcher.fetch",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_فيتشير_فيتش_32_بيتس": "protobuf_decoder.protobuf_decoder.Fetcher.fetch_32bits",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_فيتشير_فيتش_64_بيتس": "protobuf_decoder.protobuf_decoder.Fetcher.fetch_64bits",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس": "protobuf_decoder.protobuf_decoder.Utils",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_تشانج_ينديان": "protobuf_decoder.protobuf_decoder.Utils.change_endian",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_جلب_مقطّع_قائمة": "protobuf_decoder.protobuf_decoder.Utils.get_chunked_list",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_سانيتيز_ينبوت": "protobuf_decoder.protobuf_decoder.Utils.sanitize_input",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_شو_بارسيد_ريسولتس": "protobuf_decoder.protobuf_decoder.Utils.show_parsed_results",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_فاليدات": "protobuf_decoder.protobuf_decoder.Utils.validate",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_مقطع_إلى_هيكس_نص": "protobuf_decoder.protobuf_decoder.Utils.chunk_to_hex_string",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_هيكس_نص_إلى_بيناري": "protobuf_decoder.protobuf_decoder.Utils.hex_string_to_binary",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_هيكس_نص_إلى_ديسيمال": "protobuf_decoder.protobuf_decoder.Utils.hex_string_to_decimal",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_هيكس_نص_إلى_وتف_8": "protobuf_decoder.protobuf_decoder.Utils.hex_string_to_utf8",
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_وير_نوع": "protobuf_decoder.protobuf_decoder.WireType",
}

PROTOBUF_DECODER_CONSTS = {
    "بروتوبوف_ديكودير_بروتوبوف_ديكودير_HEX_باتيرن": "protobuf_decoder.protobuf_decoder.HEX_PATTERN",
}

IMPORT_MODULES = ['protobuf_decoder', 'protobuf_decoder.protobuf_decoder']
IMPORT_CHECK = r"(?<![\w.])(?:protobuf_decoder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROTOBUF_DECODER_HELP = [
    "# protobuf_decoder - مكتبة protobuf_decoder للغة APL",
]

_PROTOBUF_DECODER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _protobuf_decoder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROTOBUF_DECODER_CONSTS:
        return PROTOBUF_DECODER_CONSTS[word]
    if word in PROTOBUF_DECODER_FUNCS:
        return PROTOBUF_DECODER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROTOBUF_DECODER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROTOBUF_DECODER_TOKEN.sub(_protobuf_decoder_replace, text)
