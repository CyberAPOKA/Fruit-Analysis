from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"
DATASETS_DIR = BASE_DIR / "datasets"
TRAINED_MODEL_PATH = MODELS_DIR / "fruit_ripeness_classifier.pt"
DATASET_PATH = DATASETS_DIR / "fruit_ripeness"
DATASET_YAML = BASE_DIR / "app" / "training" / "dataset.yaml"

MODEL_VERSION = "fruit_ripeness_classifier_v1"
COCO_DETECTION_MODEL = "yolo11n.pt"
CLASSIFICATION_BASE_MODEL = "yolo11n-cls.pt"

TRAINING_EPOCHS = 50
TRAINING_IMAGE_SIZE = 224
TRAINING_BATCH_SIZE = 16

MIN_RECOMMENDED_IMAGES_PER_CLASS = 30
IDEAL_IMAGES_PER_CLASS = 100
