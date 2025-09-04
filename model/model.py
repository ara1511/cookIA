# model/model.py
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models 



class RecipeNeuralNetwork:
    def __init__(self, input_dim, output_dim):
        self.input_dim = input_dim
        self.output_dim = output_dim
        self.model = self._build_model()
    
    def _build_model(self):
        """Red neuronal más sofisticada"""
        model = models.Sequential([
            # Primera capa con más neuronas
            layers.Dense(256, activation='relu', input_shape=(self.input_dim,)),
            layers.BatchNormalization(),
            layers.Dropout(0.3),
            
            # Segunda capa
            layers.Dense(128, activation='relu'),
            layers.BatchNormalization(),
            layers.Dropout(0.3),
            
            # Tercera capa
            layers.Dense(64, activation='relu'),
            layers.Dropout(0.2),
            
            # Capa final
            layers.Dense(self.output_dim, activation='softmax')
        ])
        
        model.compile(
            optimizer=tf.keras.optimizers.Adam(learning_rate=0.0005),
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy', 'top_k_categorical_accuracy']
        )
        
        return model
    
    def train(self, X, y, epochs=200, batch_size=8, validation_split=0.2):
        """Entrenamiento mejorado"""
        callbacks = [
            tf.keras.callbacks.EarlyStopping(
                monitor='val_loss',
                patience=20,
                restore_best_weights=True,
                verbose=1
            ),
            tf.keras.callbacks.ReduceLROnPlateau(
                monitor='val_loss',
                factor=0.5,
                patience=10,
                min_lr=0.0001,
                verbose=1
            )
        ]
        
        history = self.model.fit(
            X, y,
            epochs=epochs,
            batch_size=batch_size,
            validation_split=validation_split,
            callbacks=callbacks,
            verbose=1
        )
        
        return history
    
    def predict_top_k(self, X, k=3):
        """Predicción de top K recetas más probables"""
        predictions = self.model.predict(X, verbose=0)
        top_k_indices = np.argsort(predictions[0])[::-1][:k]
        top_k_probs = predictions[0][top_k_indices]
        
        return top_k_indices, top_k_probs