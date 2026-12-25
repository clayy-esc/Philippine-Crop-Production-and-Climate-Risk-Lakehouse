"""

Medallion Architecture (Bronze, Silver, Gold)

catalog                 crop_catalog
schema                  source, bronze, silver, gold, ml
volume                  source.dataset
table                   bronze.crop, bronze.climate
                        silver.crop, silver.climate, silver.crop_vs_climate
                        gold.crop, gold.dim_province, gold.dim_crop, gold.ml_features
                        ml.ml_predictions

"""

CATALOG = 'crop_catalog'
SCHEMAS = ['source', 'bronze', 'silver', 'gold', 'ml']

SOURCE_VOLUME_SCHEMA = 'source'
SOURCE_VOLUME_NAME = 'dataset'
SOURCE_VOLUME_PATH = f'/Volumes/{CATALOG}/{SOURCE_VOLUME_SCHEMA}/{SOURCE_VOLUME_NAME}'

CROP_FILE_NAME = 'crop.csv'
CROP_FILE_PATH = f'{SOURCE_VOLUME_PATH}/{CROP_FILE_NAME}'

CLIMATE_FILE_NAME = 'climate.csv'
CLIMATE_FILE_PATH = f'{SOURCE_VOLUME_PATH}/{CLIMATE_FILE_NAME}'

# Tables (catalog.schema.table)
BRONZE_CROP_TABLE = f'{CATALOG}.bronze.crop'
BRONZE_CLIMATE_TABLE = f'{CATALOG}.bronze.climate'

SILVER_CROP_TABLE = f'{CATALOG}.silver.crop'
SILVER_CLIMATE_TABLE = f'{CATALOG}.silver.climate'
SILVER_CROP_VS_CLIMATE_TABLE = f'{CATALOG}.silver.crop_vs_climate'

GOLD_CROP_TABLE = f'{CATALOG}.gold.crop'
GOLD_DIM_PROVINCE_TABLE = f'{CATALOG}.gold.dim_province'
GOLD_DIM_CROP_TABLE = f'{CATALOG}.gold.dim_crop'
GOLD_ML_FEATURES_TABLE = f'{CATALOG}.gold.ml_features'

# One crop row = one province + crop + year + quarter. One climate row = one province + year + quarter.
CROP_KEY_COLS = ['province', 'crop', 'year', 'quarter']
CLIMATE_KEY_COLS = ['province', 'year', 'quarter']

# The values a row is allowed to have. The Silver notebooks list the values that exist in the data
# before they filter, so you can check these lists yourself.
VALID_QUARTERS = ['Q1', 'Q2', 'Q3', 'Q4']
VALID_CROP_GROUPS = ['PALAY', 'CORN', 'OTHER']