# U2A4 - División Train/Test de un Dataset

## 📌 Descripción
Este proyecto consiste en aplicar una partición de datos (train/test) a un dataset abierto, con el objetivo de preparar los datos para el entrenamiento y evaluación de modelos de inteligencia artificial.

---

## ¿Qué son los splits?

Los *splits* de un dataset son divisiones de los datos en subconjuntos, generalmente:

- **Train (entrenamiento):** se usa para entrenar el modelo.
- **Test (prueba):** se usa para evaluar su rendimiento.

Esto es importante porque permite medir qué tan bien funciona un modelo con datos nuevos, evitando el sobreajuste (*overfitting*).

---

## Dataset utilizado

- **Nombre:** Iris Dataset  
- **Fuente:** https://archive.ics.uci.edu/ml/datasets/iris  
- **Repositorio original:** :contentReference[oaicite:0]{index=0}  

---

## Configuración del experimento

- **Proporción de división:** 80% entrenamiento / 20% prueba  
- **Semilla utilizada:** 42  
- **Método:** División aleatoria con `train_test_split` de `scikit-learn`  

---

## Estructura del proyecto

---

## 💻 Tecnologías usadas

- Python  
- pandas  
- scikit-learn  

---

## Cómo ejecutar

1. Instalar dependencias

2. Ejecutar el script

3. Los archivos generados se guardarán en la carpeta `/splits`

---

## Autor

- Cinthia Garcia Garcia

---

## 📎 Notas

Se utilizó una semilla fija para garantizar la reproducibilidad de los resultados.