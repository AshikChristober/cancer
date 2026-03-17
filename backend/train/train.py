import os
import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam

# Import your preprocessing
from utils.preprocessing import get_data_generators

# =====================
# CONFIG
# =====================
DATA_DIR = "/home/ashik-christober/Desktop/cancer/lung_cancer/dataset/lung_colon-dataset"
MODEL_DIR = "../models"
MODEL_NAME = "lung_colon_classifier.h5"

IMG_SIZE = (150, 150)
LEARNING_RATE = 1e-4
EPOCHS = 15

os.makedirs(MODEL_DIR, exist_ok=True)

# =====================
# LOAD DATA
# =====================
train_gen, val_gen = get_data_generators(DATA_DIR)

NUM_CLASSES = train_gen.num_classes
print("Number of classes:", NUM_CLASSES)
print("Class indices:", train_gen.class_indices)

# =====================
# BUILD MODEL (TRANSFER LEARNING)
# =====================
base_model = MobileNetV2(
    input_shape=(IMG_SIZE[0], IMG_SIZE[1], 3),
    include_top=False,
    weights="imagenet"
)

# Freeze base model
base_model.trainable = False

x = base_model.output
x = GlobalAveragePooling2D()(x)
x = Dense(256, activation="relu")(x)
x = Dropout(0.5)(x)
outputs = Dense(NUM_CLASSES, activation="softmax")(x)

model = Model(inputs=base_model.input, outputs=outputs)

model.compile(
    optimizer=Adam(learning_rate=LEARNING_RATE),
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# =====================
# TRAIN
# =====================
history = model.fit(
    train_gen,
    validation_data=val_gen,
    epochs=EPOCHS
)

# =====================
# SAVE MODEL
# =====================
model_path = os.path.join(MODEL_DIR, MODEL_NAME)
model.save(model_path)

print(f"\n✅ Model saved at: {model_path}")

