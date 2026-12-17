"""

Medallion Architecture (Bronze, Silver, Gold)

catalog                 crop_catalog
schema                  source, bronze, silver, gold, ml
volume                  source.dataset
table                   bronze.crop_production, bronze.weather
                        silver.crop_production, silver.weather, silver.crop_production_weather
                        gold.crop_production, gold.dim_province, gold.dim_crop, gold.crop_forecast_features
                        ml.crop_production_predictions

"""

CATALOG = 'crop_catalog'
SCHEMAS = ['source', 'bronze', 'silver', 'gold', 'ml']

SOURCE_VOLUME_SCHEMA = 'source'
SOURCE_VOLUME_NAME = 'dataset'
SOURCE_VOLUME_PATH = f'/Volumes/{CATALOG}/{SOURCE_VOLUME_SCHEMA}/{SOURCE_VOLUME_NAME}'

CROP_FILE_NAME = 'crop_trend.csv'
CROP_FILE_PATH = f'{SOURCE_VOLUME_PATH}/{CROP_FILE_NAME}'

WEATHER_FILE_NAME = 'province_weather_quarterly.csv'
WEATHER_FILE_PATH = f'{SOURCE_VOLUME_PATH}/{WEATHER_FILE_NAME}'

# Tables (catalog.schema.table)
BRONZE_CROP_TABLE = f'{CATALOG}.bronze.crop_production'
BRONZE_WEATHER_TABLE = f'{CATALOG}.bronze.weather'

SILVER_CROP_TABLE = f'{CATALOG}.silver.crop_production'
SILVER_WEATHER_TABLE = f'{CATALOG}.silver.weather'
SILVER_CROP_WEATHER_TABLE = f'{CATALOG}.silver.crop_production_weather'

GOLD_CROP_TABLE = f'{CATALOG}.gold.crop_production'
GOLD_DIM_PROVINCE_TABLE = f'{CATALOG}.gold.dim_province'
GOLD_DIM_CROP_TABLE = f'{CATALOG}.gold.dim_crop'
GOLD_FEATURES_TABLE = f'{CATALOG}.gold.crop_forecast_features'

# Business rules
CROP_KEY_COLS = ['province', 'crop', 'year', 'quarter']
WEATHER_KEY_COLS = ['province', 'year', 'quarter']
VALID_QUARTERS = ['Q1', 'Q2', 'Q3', 'Q4']
VALID_CROP_GROUPS = ['PALAY', 'CORN', 'OTHER']