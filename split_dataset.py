import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
import os

# 1. Cargar dataset
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['target'] = iris.target

print("Dataset cargado:")
print(df.head())

# 2. Crear carpeta /splits
os.makedirs("splits", exist_ok=True)

# 3. Parámetros
test_size = 0.2
random_seed = 42

# 4. Dividir dataset
train, test = train_test_split(df, test_size=test_size, random_state=random_seed)

print("\nTamaño train:", train.shape)
print("Tamaño test:", test.shape)

# 5. Guardar archivos
train.to_csv("splits/train.csv", index=False)
test.to_csv("splits/test.csv", index=False)

print("\nArchivos guardados en la carpeta 'splits'")