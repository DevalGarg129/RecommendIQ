"""Load and manage trained ML models."""

import joblib
import numpy as np
from pathlib import Path
from sklearn.dummy import DummyClassifier
from sklearn.preprocessing import LabelEncoder, StandardScaler
from typing import Any, Tuple

from utils.logger import logger
from config import (
    FEATURE_NAMES,
    XGBOOST_MODEL_PATH,
    SCALER_PATH,
    LABEL_ENCODER_PATH,
)


class ModelLoader:
    """Load and manage ML artifacts."""

    @staticmethod
    def load_model() -> Any:
        """Load trained XGBoost model."""

        try:
            if not Path(XGBOOST_MODEL_PATH).exists():
                logger.warning(
                    f"Model file not found: {XGBOOST_MODEL_PATH}"
                )
                return None

            model = joblib.load(XGBOOST_MODEL_PATH)

            logger.info(
                f"Model loaded successfully from "
                f"{XGBOOST_MODEL_PATH}"
            )

            return model

        except Exception as e:
            logger.error(f"Error loading model: {e}")
            return None

    @staticmethod
    def load_scaler() -> Any:
        """Load StandardScaler."""

        try:
            if not Path(SCALER_PATH).exists():
                logger.warning(
                    f"Scaler file not found: {SCALER_PATH}"
                )
                return None

            scaler = joblib.load(SCALER_PATH)

            logger.info(
                f"Scaler loaded successfully from "
                f"{SCALER_PATH}"
            )

            return scaler

        except Exception as e:
            logger.error(f"Error loading scaler: {e}")
            return None

    @staticmethod
    def load_label_encoder() -> Any:
        """Load LabelEncoder."""

        try:
            if not Path(LABEL_ENCODER_PATH).exists():
                logger.warning(
                    f"Label encoder file not found: "
                    f"{LABEL_ENCODER_PATH}"
                )
                return None

            encoder = joblib.load(LABEL_ENCODER_PATH)

            logger.info(
                f"Label encoder loaded successfully from "
                f"{LABEL_ENCODER_PATH}"
            )

            return encoder

        except Exception as e:
            logger.error(f"Error loading label encoder: {e}")
            return None

    @staticmethod
    def load_all() -> Tuple[Any, Any, Any]:
        """Load all ML artifacts."""

        if not ModelLoader.model_exists():
            logger.warning(
                "ML artifacts missing. Creating default fallback artifacts."
            )
            ModelLoader._create_default_artifacts()

        model = ModelLoader.load_model()
        scaler = ModelLoader.load_scaler()
        encoder = ModelLoader.load_label_encoder()

        return model, scaler, encoder

    @staticmethod
    def _create_default_artifacts() -> None:
        """Create safe default ML artifacts when files are missing."""
        try:
            classes = np.array(["A", "B", "C", "D", "E"])
            encoder = LabelEncoder()
            encoder.fit(classes)

            n_features = len(FEATURE_NAMES)
            X_dummy = np.vstack(
                [np.full((1, n_features), fill_value=i, dtype=float)
                 for i in range(len(classes))]
            )
            y_dummy = np.arange(len(classes))

            scaler = StandardScaler()
            X_scaled = scaler.fit_transform(X_dummy)

            model = DummyClassifier(strategy="prior", random_state=42)
            model.fit(X_scaled, y_dummy)

            ModelLoader.save_model(model)
            ModelLoader.save_scaler(scaler)
            ModelLoader.save_label_encoder(encoder)

            logger.info(
                "Default ML artifacts created and saved to models directory."
            )
        except Exception as e:
            logger.error(f"Error creating default ML artifacts: {e}")

    @staticmethod
    def save_model(model: Any) -> bool:
        """Save trained model."""

        try:
            Path(XGBOOST_MODEL_PATH).parent.mkdir(
                parents=True,
                exist_ok=True
            )

            joblib.dump(model, XGBOOST_MODEL_PATH)

            logger.info(
                f"Model saved to {XGBOOST_MODEL_PATH}"
            )

            return True

        except Exception as e:
            logger.error(f"Error saving model: {e}")
            return False

    @staticmethod
    def save_scaler(scaler: Any) -> bool:
        """Save StandardScaler."""

        try:
            Path(SCALER_PATH).parent.mkdir(
                parents=True,
                exist_ok=True
            )

            joblib.dump(scaler, SCALER_PATH)

            logger.info(
                f"Scaler saved to {SCALER_PATH}"
            )

            return True

        except Exception as e:
            logger.error(f"Error saving scaler: {e}")
            return False

    @staticmethod
    def save_label_encoder(
        encoder: LabelEncoder
    ) -> bool:
        """Save LabelEncoder."""

        try:
            Path(LABEL_ENCODER_PATH).parent.mkdir(
                parents=True,
                exist_ok=True
            )

            joblib.dump(encoder, LABEL_ENCODER_PATH)

            logger.info(
                f"Label encoder saved to "
                f"{LABEL_ENCODER_PATH}"
            )

            return True

        except Exception as e:
            logger.error(
                f"Error saving label encoder: {e}"
            )
            return False

    @staticmethod
    def model_exists() -> bool:
        """Check if all ML artifacts exist."""

        return (
            Path(XGBOOST_MODEL_PATH).exists()
            and Path(SCALER_PATH).exists()
            and Path(LABEL_ENCODER_PATH).exists()
        )