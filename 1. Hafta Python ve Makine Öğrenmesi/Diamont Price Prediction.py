import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from Demos.win32cred_demo import target

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, RocCurveDisplay
from sklearn.model_selection import train_test_split

sns.set_theme()

# veri setinin yüklenmesi ve özelliklerini inceleme

df = sns.load_dataset("diamonds")
print(df.head())
print(df.describe())

# keşifsel veri analizi (EDA)

sns.scatterplot(x="carat", y="price", data=df , alpha=0.5)
plt.title("Elmas Karat Ağırlığı ve Fiyat İlişkisi")
plt.xlabel("Carat")
plt.ylabel("Price")
plt.show()

# basit lineer regresyon modeli

X = df[['carat']]  #bağımsız değişken
y = df['price']  #bağımlı değişken

model = LinearRegression()
model.fit(X, y)

print(f"Model sabiti ( b): {model.intercept_:.2f}")
print(f"Katsayı ( w): {model.coef_[0]:.2f}")

# regresyon doğrusunun görselleştirilmesi

# scatter plot üzerine modelin tahmin doğrusunu ekliyoruz


sns.regplot(x="carat", y="price", data=df, ci=None, line_kws={"color": "red"})
plt.title(f"price = {model.intercept_:.2f} + {model.coef_[0]:.2f} * carat = {model.coef_[1]:.2f}")
plt.xlabel("Carat")
plt.ylabel("Price")
plt.show()

y_pred = model.predict(X)

mse = mean_squared_error(y, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y, y_pred)

print(f"MSE: {mse:.2f}")
print(f"RMSE: {rmse:.2f}")
print(f"R2: {r2:.2f}")

# yeni bir gözlem üzerinden tahmin

yeni_elmas = [[1.5]] # 1.5 karatlık elmas
tahmini_fiyat=model.predict(yeni_elmas)[0]
print(f"Tahmini Fiyat: {tahmini_fiyat}")


# diyabet tahmini

from sklearn.model_selection import train_test_split, cross_validate
from sklearn.preprocessing import RobustScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, roc_auc_score, confusion_matrix, classification_report

# yardımcı fonksiyonlar

# outlier tespiti eldeki verilerle arasında uçuk fark olan verileri almıyoruz sanıırm
def outlier_thresholds(df, col, q1=0.05, q3=0.95):
    q1_val = df[col].quantile(q1)
    q3_val = df[col].quantile(q3)
    iqr = q3_val - q1_val
    low_limit = q1_val - 1.5 * iqr
    up_limit = q3_val + 1.5 * iqr
    return low_limit, up_limit


# ortalama atamak veya sınır değerlerle değştirmek
def replace_with_thresholds(df, col):
    low, up = outlier_thresholds(df, col)
    df[col] = np.where(df[col] < low, low, np.where(df[col] > up, up, df[col]))

#görselleştirmek için
def plot_confusion_matrix(y_true, y_pred):
    acc = round(accuracy_score(y_true, y_pred), 2)
    cm = confusion_matrix(y_true, y_pred)
    sns.heatmap(cm, annot=True, fmt="d")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.title(f"Accuracy: {acc}")


# veri yükleme ve ilk inceleme

df =pd.read_csv("C:/Users/Esra/Desktop/Esra/datasets/diabetes.csv")
print(df.head())

target = "Outcome"
features = [col for col in df.columns if col != target]


# eksik aykırı değer işleme

for col in features:
    replace_with_thresholds(df, col)

# ölçekleme
scaler = RobustScaler()
df[features] = scaler.fit_transform(df[features])

# modelleme
X = df[features]
y = df[target]

log_model = LogisticRegression().fit(X, y)
y_pred = log_model.predict(X)
y_prob = log_model.predict_proba(X)[:,1]

# başarı değerlendirmesi
print("Training Classification Report:\n", classification_report(y, y_pred))
plot_confusion_matrix(y, y_pred)
print("ROC AUC Score: ", roc_auc_score(y, y_prob))

#holdout doğrulama
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

log_model = LogisticRegression().fit(X_train, y_train)
y_pred = log_model.predict(X_test)
y_prob = log_model.predict_proba(X_test)[:,1]

print("Training Classification Report:\n", classification_report(y_test, y_pred))
RocCurveDisplay.from_estimator(log_model, X_test, y_test)
plt.plot([0, 1], [0, 1], 'k--')
plt.title('ROC CURVE (Test Set')
plt.show()
print("ROC AUC Score: ", roc_auc_score(y_test, y_prob))


# FOLD CROSS VALİDATİON
cv_results = cross_validate(log_model, X, y, cv=10,
                            scoring=['accuracy', "precision", "recall", "f1", 'test_roc_auc'])

print("CV Accuracy: ", cv_results['test_accuracy'].mean())
print("CV Precision: ", cv_results['test_precision'].mean())
print("CV Recall: ", cv_results['test_recall'].mean())
print("CV F1: ", cv_results['test_f1'].mean())
print("CV AUC Score: ", cv_results['test_roc_auc'].mean())


# yeni gözlem üzerinden tahmin
new_sample = X.sample(1, random_state=45)
prediction = log_model.predict(new_sample)
print(prediction)



# CART

import warnings
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import pydotplus
from sklearn.tree import DecisionTreeClassifier, export_graphviz, export_graphviz
from sklearn.metrics import accuracy_score, roc_auc_score, confusion_matrix, classification_report
from sklearn.model_selection import train_test_split, GridSearchCV, cross_val_score
from skompiler import skompile
from graphviz import Source


warnings.filterwarnings("ignore", category=Warning)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 500)

# veri yğükleme ve ön işleme
df = pd.read_csv(r"C:\Users\Esra\Desktop\Esra\datasets\diabetes.csv")
print(df.shape)
print(df.head())
Y = df["Outcome"]
X = df.drop("Outcome", axis=1)

# modelleme : temel CART

model = DecisionTreeClassifier(random_state=1).fit(X, Y)
y_pred = model.predict(X)
y_prob = model.predict_proba(X)[:,1]

print("Confusion Matrix:\n", classification_report(Y, y_pred))
print("ROC AUC Score: ", roc_auc_score(Y, y_prob))


#holdout yöntemi ile değerlendirme

X_train, X_test, y_train, y_test = train_test_split(X, Y, test_size=0.2, random_state=42)
model = DecisionTreeClassifier(random_state=1).fit(X_train, y_train)

# EĞİTİM VERİSİ DEĞERLENDİRME
y_train_pred = model.predict(X_train)
y_train_prob = model.predict_proba(X_train)[:,1]
print("Train Score: ", classification_report(y_train, y_train_pred))
print("Train ROC AUC Score: ", roc_auc_score(y_train, y_train_prob))

# TEST VERİSİ DEĞERLENDİRME
y_test_pred = model.predict(X_test)
y_test_prob = model.predict_proba(X_test)[:,1]
print("Test Score: ", classification_report(y_test, y_test_pred))
print("Test ROC AUC Score: ", roc_auc_score(y_test, y_test_prob))

# CROSS VALİDATİON CV

cv_model = DecisionTreeClassifier(random_state=17)
cv_results = cross_validate(cv_model, X, Y, cv=5, scoring=['accuracy', "precision", "recall", "f1", 'test_roc_auc'])
print("CV Accuracy: ", cv_results['test_accuracy'].mean())
print("CV F1: ", cv_results['test_precision'].mean())
print("CV AUC Score: ", cv_results['test_roc_auc'].mean())

#HİPERPARAMETRE OPTİMİZASYONU


params = {"max_depth": range(1, 11), "min_samples_split": range(2, 20)}
grid = GridSearchCV(model, params, cv=5, n_jobs=-1, verbose=1).fit(X, Y)

print("Best Parameters:", grid.best_params_)
print("Best CV Score:", grid.best_score_)


#final model

final

#özellik önem grafiği

#validation curve

#karar ağacını görselleştirme

#karar kurallarını ve kodlarını çıkarma

