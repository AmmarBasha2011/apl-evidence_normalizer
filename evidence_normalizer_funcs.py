"""مولّد تلقائياً — مكتبة evidence_normalizer لـ APL.

مكتبة evidence للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية evidence، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EVIDENCE_NORMALIZER_FUNCS = {
    "يفيدينك_بيانات_ساورسيس_أساس_بيانات_ساورك": "evidence.data_sources.base.DataSource",
    "يفيدينك_بيانات_ساورسيس_أساس_بيانات_ساورك_فورمات_ريسبونس": "evidence.data_sources.base.DataSource.format_response",
    "يفيدينك_بيانات_ساورسيس_أساس_دونلودابل_بيانات_ساورك": "evidence.data_sources.base.DownloadableDataSource",
    "يفيدينك_بيانات_ساورسيس_أساس_دونلودابل_بيانات_ساورك_جلب_ترانسفورميد_بيانات_مسار": "evidence.data_sources.base.DownloadableDataSource.get_transformed_data_path",
    "يفيدينك_بيانات_ساورسيس_أساس_دونلودابل_بيانات_ساورك_دونلود_س_3_بيانات": "evidence.data_sources.base.DownloadableDataSource.download_s3_data",
    "يفيدينك_بيانات_ساورسيس_كانسير_هوتسبوتس_كانسير_هوتسبوتس": "evidence.data_sources.cancer_hotspots.CancerHotspots",
    "يفيدينك_بيانات_ساورسيس_كانسير_هوتسبوتس_كانسير_هوتسبوتس_دونلود_س_3_بيانات": "evidence.data_sources.cancer_hotspots.CancerHotspots.download_s3_data",
    "يفيدينك_بيانات_ساورسيس_كانسير_هوتسبوتس_كانسير_هوتسبوتس_موتاتيون_هوتسبوتس": "evidence.data_sources.cancer_hotspots.CancerHotspots.mutation_hotspots",
    "يفيدينك_بيانات_ساورسيس_كبيوبورتال_C_بيو_بورتال": "evidence.data_sources.cbioportal.CBioPortal",
    "يفيدينك_بيانات_ساورسيس_كبيوبورتال_C_بيو_بورتال_دونلود_س_3_بيانات": "evidence.data_sources.cbioportal.CBioPortal.download_s3_data",
    "يفيدينك_بيانات_ساورسيس_كبيوبورتال_C_بيو_بورتال_كانسير_أنواع_سوماري": "evidence.data_sources.cbioportal.CBioPortal.cancer_types_summary",
    "يفيدينك_ديف_يتل_كبيوبورتال_C_بيو_بورتال_ETL": "evidence.dev.etl.cbioportal.CBioPortalETL",
    "يفيدينك_ديف_يتل_كبيوبورتال_C_بيو_بورتال_ETL_إنشاء_كاس_ليستس_دف": "evidence.dev.etl.cbioportal.CBioPortalETL.create_case_lists_df",
    "يفيدينك_ديف_يتل_كبيوبورتال_C_بيو_بورتال_ETL_إنشاء_موتاتيونس_دف": "evidence.dev.etl.cbioportal.CBioPortalETL.create_mutations_df",
    "يفيدينك_ديف_يتل_كبيوبورتال_C_بيو_بورتال_ETL_ترانسفورم_بيانات": "evidence.dev.etl.cbioportal.CBioPortalETL.transform_data",
    "يفيدينك_ديف_يتل_كبيوبورتال_C_بيو_بورتال_ETL_خطأ": "evidence.dev.etl.cbioportal.CBioPortalETLError",
    "يفيدينك_ديف_يتل_كبيوبورتال_C_بيو_بورتال_ETL_دونلود_بيانات": "evidence.dev.etl.cbioportal.CBioPortalETL.download_data",
    "يفيدينك_ستشيماس_أساس": "evidence.schemas.Base",
    "يفيدينك_ستشيماس_ريسبونس": "evidence.schemas.Response",
    "يفيدينك_ستشيماس_ساورسيس": "evidence.schemas.Sources",
    "يفيدينك_ستشيماس_ساورك_بيانات_نوع": "evidence.schemas.SourceDataType",
    "يفيدينك_ستشيماس_ساورك_ميتا": "evidence.schemas.SourceMeta",
}

EVIDENCE_NORMALIZER_CONSTS = {
    "يفيدينك_ستشيماس_ساورسيس_كانسير_هوتسبوتس": "evidence.schemas.Sources.CANCER_HOTSPOTS",
    "يفيدينك_ستشيماس_ساورسيس_كبيوبورتال": "evidence.schemas.Sources.CBIOPORTAL",
    "يفيدينك_ستشيماس_ساورك_بيانات_نوع_كانسير_هوتسبوتس": "evidence.schemas.SourceDataType.CANCER_HOTSPOTS",
    "يفيدينك_ستشيماس_ساورك_بيانات_نوع_كبيوبورتال_CASE_LISTS": "evidence.schemas.SourceDataType.CBIOPORTAL_CASE_LISTS",
    "يفيدينك_ستشيماس_ساورك_بيانات_نوع_كبيوبورتال_موتاتيونس": "evidence.schemas.SourceDataType.CBIOPORTAL_MUTATIONS",
}

IMPORT_MODULES = ['evidence', 'evidence.data_sources.base', 'evidence.data_sources.cancer_hotspots', 'evidence.data_sources.cbioportal', 'evidence.dev.etl.cbioportal', 'evidence.schemas']
IMPORT_CHECK = r"(?<![\w.])(?:evidence)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EVIDENCE_NORMALIZER_HELP = [
    "# evidence_normalizer - مكتبة evidence للغة APL",
]

_EVIDENCE_NORMALIZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _evidence_normalizer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EVIDENCE_NORMALIZER_CONSTS:
        return EVIDENCE_NORMALIZER_CONSTS[word]
    if word in EVIDENCE_NORMALIZER_FUNCS:
        return EVIDENCE_NORMALIZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EVIDENCE_NORMALIZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EVIDENCE_NORMALIZER_TOKEN.sub(_evidence_normalizer_replace, text)
