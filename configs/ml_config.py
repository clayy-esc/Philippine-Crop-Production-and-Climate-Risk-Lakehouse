"""

Machine Learning (train, evaluate, batch inference)

input                   gold.ml_features
output                  ml.ml_predictions
model                   ml.ml_model (Unity Catalog Model Registry, alias: champion)

"""

from configs.model_config import CATALOG, GOLD_ML_FEATURES_TABLE

FEATURE_TABLE = GOLD_ML_FEATURES_TABLE
PREDICTIONS_TABLE = f'{CATALOG}.ml.ml_predictions'

MODEL_NAME = 'ml_model'
REGISTERED_MODEL_NAME = f'{CATALOG}.ml.{MODEL_NAME}'
MODEL_ALIAS = 'champion'

# What the model predicts: the production of the next quarter
LABEL_COL = 'next_quarter_production'

# What the model learns from: the production of the four earlier quarters, the season and the climate
FEATURE_COLS = [
    'production_lag_1', 'production_lag_2', 'production_lag_3', 'production_lag_4',
    'quarter_num',
    'temperature_2m_mean', 'precipitation_sum', 'rainfall_deviation_pct', 'temperature_anomaly_c',
    'climate_stress', 'oni_index',
    'enso_phase_la_nina', 'enso_phase_neutral',
]