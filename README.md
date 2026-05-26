# Adult Income Prediction - Modelos y Simulación II

## Integrantes

- Ray Guao Bolaño
- Juan Miguel López
- Cristian David Rodríguez

## Video de presentación

https://youtu.be/KwpJVNQedy0

## Descripción

Este proyecto evalúa diferentes modelos de clasificación supervisada para predecir si una persona tiene ingresos anuales menores o iguales a 50K dólares o superiores a 50K dólares usando el dataset Adult del UCI Machine Learning Repository.

**Dataset:** 48,842 instancias · 14 variables predictoras · Clasificación binaria (≤50K vs >50K)

## Contenido del repositorio

| Archivo | Descripción |
|---------|-------------|
| `notebooks/01_adult_analysis.ipynb` | Análisis exploratorio del dataset: distribuciones, valores faltantes, correlaciones y decisiones de preprocesamiento. |
| `notebooks/02_adult_training_evaluation.ipynb` | Entrenamiento y evaluación de 8 modelos (LR, KNN, RF, DT, SVM, MLP, XGBoost, CatBoost) con SMOTE y GridSearchCV. |
| `notebooks/03_adult_dimensionality_reduction.ipynb` | Análisis individual de variables (MI, ANOVA, PBC), PCA y UMAP sobre los datos originales. |
| `notebooks/04_adult_dr_optimization.ipynb` | Re-entrenamiento con GridSearchCV de los 2 mejores modelos sobre los espacios PCA y UMAP. |
| `Informe/` | Informe final del proyecto en formato PDF (IEEE). |
| `results/tables/` | Tablas generadas durante la experimentación. |
| `results/figures/` | Figuras usadas en el informe y generadas en las notebooks. |

## Modelos evaluados

1. Regresión Logística (LR)
2. K-Nearest Neighbors (KNN)
3. Árbol de Decisión (DT)
4. Random Forest (RF)
5. Support Vector Machine (SVM)
6. Red Neuronal Artificial (MLP)
7. XGBoost
8. CatBoost

## Metodología

- **Validación:** StratifiedKFold (k=5) para preservar la proporción de clases
- **Desbalance:** SMOTE en niveles progresivos (baseline, 5%, 10%, 15%) evaluado antes de GridSearchCV
- **Tuning:** GridSearchCV con scoring F1-macro
- **Métricas:** F1-score, AUC-ROC, Accuracy, Precision, Recall — con intervalos de confianza al 95%
- **Reducción de dimensión:** PCA (criterio 95% varianza) + UMAP (búsqueda de n_components óptimo)

## Instalación y ejecución

Clonar el repositorio:

```bash
git clone https://github.com/JuanLopez5/Proyecto-ModelosII-20261.git
cd Proyecto-ModelosII-20261
```

Abrir los notebooks en orden. Cada notebook incluye una celda inicial con `%pip install` para instalar las dependencias necesarias. También se pueden ejecutar en Google Colab.

**Orden de ejecución:**

```
01_adult_analysis.ipynb
        ↓
02_adult_training_evaluation.ipynb
        ↓
03_adult_dimensionality_reduction.ipynb
        ↓
04_adult_dr_optimization.ipynb
```
