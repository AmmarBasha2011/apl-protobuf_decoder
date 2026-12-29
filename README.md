Last updated: 2026-12-05

# مكتبة protobuf_decoder للغة APL

مكتبة protobuf_decoder للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `protobuf_decoder`.

## التثبيت

```
عمار مكتبة تحميل protobuf_decoder
```

أو من داخل مشروعك:

```apl
استورد protobuf_decoder
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `protobuf_decoder`، فلازم تكون متسطبة:

```
pip install protobuf-decoder
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 35، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_بارسيد_ريسولتس` | `protobuf_decoder.protobuf_decoder.ParsedResults` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_بارسيد_ريسولتس_إلى_قاموس` | `protobuf_decoder.protobuf_decoder.ParsedResults.to_dict` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_بارسيد_نتيجة` | `protobuf_decoder.protobuf_decoder.ParsedResult` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_بارسيد_نتيجة_إلى_قاموس` | `protobuf_decoder.protobuf_decoder.ParsedResult.to_dict` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_بارسير` | `protobuf_decoder.protobuf_decoder.Parser` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_بارسير_بارس` | `protobuf_decoder.protobuf_decoder.Parser.parse` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_بارسير_هل_ميب_نيستيد_بروتوبوف` | `protobuf_decoder.protobuf_decoder.Parser.is_maybe_nested_protobuf` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_بايتات_بوفير` | `protobuf_decoder.protobuf_decoder.BytesBuffer` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_بايتات_بوفير_ألحق` | `protobuf_decoder.protobuf_decoder.BytesBuffer.append` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_بايتات_بوفير_فلوش` | `protobuf_decoder.protobuf_decoder.BytesBuffer.flush` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_ثابت_بيتس_قيمة` | `protobuf_decoder.protobuf_decoder.FixedBitsValue` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_ثابت_بيتس_قيمة_إلى_قاموس` | `protobuf_decoder.protobuf_decoder.FixedBitsValue.to_dict` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_حالة` | `protobuf_decoder.protobuf_decoder.State` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_ريمين_مقطع_ترانساكتيون` | `protobuf_decoder.protobuf_decoder.RemainChunkTransaction` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_ريمين_مقطع_ترانساكتيون_استهلك_مقطع` | `protobuf_decoder.protobuf_decoder.RemainChunkTransaction.consume_chunk` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_ريمين_مقطع_ترانساكتيون_بدء` | `protobuf_decoder.protobuf_decoder.RemainChunkTransaction.start` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_ريمين_مقطع_ترانساكتيون_دون` | `protobuf_decoder.protobuf_decoder.RemainChunkTransaction.done` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_ريمين_مقطع_ترانساكتيون_فلوش_مقطع` | `protobuf_decoder.protobuf_decoder.RemainChunkTransaction.flush_chunk` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_فيتشير` | `protobuf_decoder.protobuf_decoder.Fetcher` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_فيتشير_ابحث` | `protobuf_decoder.protobuf_decoder.Fetcher.seek` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_فيتشير_ضبط_بيانات_طول` | `protobuf_decoder.protobuf_decoder.Fetcher.set_data_length` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_فيتشير_فيتش` | `protobuf_decoder.protobuf_decoder.Fetcher.fetch` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_فيتشير_فيتش_32_بيتس` | `protobuf_decoder.protobuf_decoder.Fetcher.fetch_32bits` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_فيتشير_فيتش_64_بيتس` | `protobuf_decoder.protobuf_decoder.Fetcher.fetch_64bits` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس` | `protobuf_decoder.protobuf_decoder.Utils` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_تشانج_ينديان` | `protobuf_decoder.protobuf_decoder.Utils.change_endian` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_جلب_مقطّع_قائمة` | `protobuf_decoder.protobuf_decoder.Utils.get_chunked_list` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_سانيتيز_ينبوت` | `protobuf_decoder.protobuf_decoder.Utils.sanitize_input` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_شو_بارسيد_ريسولتس` | `protobuf_decoder.protobuf_decoder.Utils.show_parsed_results` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_فاليدات` | `protobuf_decoder.protobuf_decoder.Utils.validate` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_مقطع_إلى_هيكس_نص` | `protobuf_decoder.protobuf_decoder.Utils.chunk_to_hex_string` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_هيكس_نص_إلى_بيناري` | `protobuf_decoder.protobuf_decoder.Utils.hex_string_to_binary` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_هيكس_نص_إلى_ديسيمال` | `protobuf_decoder.protobuf_decoder.Utils.hex_string_to_decimal` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_وتيلس_هيكس_نص_إلى_وتف_8` | `protobuf_decoder.protobuf_decoder.Utils.hex_string_to_utf8` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_وير_نوع` | `protobuf_decoder.protobuf_decoder.WireType` | دالة |
| `بروتوبوف_ديكودير_بروتوبوف_ديكودير_HEX_باتيرن` | `protobuf_decoder.protobuf_decoder.HEX_PATTERN` | ثابت |
