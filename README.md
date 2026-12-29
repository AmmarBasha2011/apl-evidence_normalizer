Last updated: 2026-12-08

# مكتبة evidence_normalizer للغة APL

مكتبة evidence للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `evidence`.

## التثبيت

```
عمار مكتبة تحميل evidence_normalizer
```

أو من داخل مشروعك:

```apl
استورد evidence
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `evidence`، فلازم تكون متسطبة:

```
pip install evidence-normalizer
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 22، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يفيدينك_بيانات_ساورسيس_أساس_بيانات_ساورك` | `evidence.data_sources.base.DataSource` | دالة |
| `يفيدينك_بيانات_ساورسيس_أساس_بيانات_ساورك_فورمات_ريسبونس` | `evidence.data_sources.base.DataSource.format_response` | دالة |
| `يفيدينك_بيانات_ساورسيس_أساس_دونلودابل_بيانات_ساورك` | `evidence.data_sources.base.DownloadableDataSource` | دالة |
| `يفيدينك_بيانات_ساورسيس_أساس_دونلودابل_بيانات_ساورك_جلب_ترانسفورميد_بيانات_مسار` | `evidence.data_sources.base.DownloadableDataSource.get_transformed_data_path` | دالة |
| `يفيدينك_بيانات_ساورسيس_أساس_دونلودابل_بيانات_ساورك_دونلود_س_3_بيانات` | `evidence.data_sources.base.DownloadableDataSource.download_s3_data` | دالة |
| `يفيدينك_بيانات_ساورسيس_كانسير_هوتسبوتس_كانسير_هوتسبوتس` | `evidence.data_sources.cancer_hotspots.CancerHotspots` | دالة |
| `يفيدينك_بيانات_ساورسيس_كانسير_هوتسبوتس_كانسير_هوتسبوتس_دونلود_س_3_بيانات` | `evidence.data_sources.cancer_hotspots.CancerHotspots.download_s3_data` | دالة |
| `يفيدينك_بيانات_ساورسيس_كانسير_هوتسبوتس_كانسير_هوتسبوتس_موتاتيون_هوتسبوتس` | `evidence.data_sources.cancer_hotspots.CancerHotspots.mutation_hotspots` | دالة |
| `يفيدينك_بيانات_ساورسيس_كبيوبورتال_C_بيو_بورتال` | `evidence.data_sources.cbioportal.CBioPortal` | دالة |
| `يفيدينك_بيانات_ساورسيس_كبيوبورتال_C_بيو_بورتال_دونلود_س_3_بيانات` | `evidence.data_sources.cbioportal.CBioPortal.download_s3_data` | دالة |
| `يفيدينك_بيانات_ساورسيس_كبيوبورتال_C_بيو_بورتال_كانسير_أنواع_سوماري` | `evidence.data_sources.cbioportal.CBioPortal.cancer_types_summary` | دالة |
| `يفيدينك_ديف_يتل_كبيوبورتال_C_بيو_بورتال_ETL` | `evidence.dev.etl.cbioportal.CBioPortalETL` | دالة |
| `يفيدينك_ديف_يتل_كبيوبورتال_C_بيو_بورتال_ETL_إنشاء_كاس_ليستس_دف` | `evidence.dev.etl.cbioportal.CBioPortalETL.create_case_lists_df` | دالة |
| `يفيدينك_ديف_يتل_كبيوبورتال_C_بيو_بورتال_ETL_إنشاء_موتاتيونس_دف` | `evidence.dev.etl.cbioportal.CBioPortalETL.create_mutations_df` | دالة |
| `يفيدينك_ديف_يتل_كبيوبورتال_C_بيو_بورتال_ETL_ترانسفورم_بيانات` | `evidence.dev.etl.cbioportal.CBioPortalETL.transform_data` | دالة |
| `يفيدينك_ديف_يتل_كبيوبورتال_C_بيو_بورتال_ETL_خطأ` | `evidence.dev.etl.cbioportal.CBioPortalETLError` | دالة |
| `يفيدينك_ديف_يتل_كبيوبورتال_C_بيو_بورتال_ETL_دونلود_بيانات` | `evidence.dev.etl.cbioportal.CBioPortalETL.download_data` | دالة |
| `يفيدينك_ستشيماس_أساس` | `evidence.schemas.Base` | دالة |
| `يفيدينك_ستشيماس_ريسبونس` | `evidence.schemas.Response` | دالة |
| `يفيدينك_ستشيماس_ساورسيس` | `evidence.schemas.Sources` | دالة |
| `يفيدينك_ستشيماس_ساورك_بيانات_نوع` | `evidence.schemas.SourceDataType` | دالة |
| `يفيدينك_ستشيماس_ساورك_ميتا` | `evidence.schemas.SourceMeta` | دالة |
| `يفيدينك_ستشيماس_ساورسيس_كانسير_هوتسبوتس` | `evidence.schemas.Sources.CANCER_HOTSPOTS` | ثابت |
| `يفيدينك_ستشيماس_ساورسيس_كبيوبورتال` | `evidence.schemas.Sources.CBIOPORTAL` | ثابت |
| `يفيدينك_ستشيماس_ساورك_بيانات_نوع_كانسير_هوتسبوتس` | `evidence.schemas.SourceDataType.CANCER_HOTSPOTS` | ثابت |
| `يفيدينك_ستشيماس_ساورك_بيانات_نوع_كبيوبورتال_CASE_LISTS` | `evidence.schemas.SourceDataType.CBIOPORTAL_CASE_LISTS` | ثابت |
| `يفيدينك_ستشيماس_ساورك_بيانات_نوع_كبيوبورتال_موتاتيونس` | `evidence.schemas.SourceDataType.CBIOPORTAL_MUTATIONS` | ثابت |
