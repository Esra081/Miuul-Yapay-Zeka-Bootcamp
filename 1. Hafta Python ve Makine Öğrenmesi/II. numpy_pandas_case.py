###############################
# Numpy & Pandas - Ödev Soruları
###############################

import numpy as np
import pandas as pd
import seaborn as sns
import pandas as pd
import numpy as np

###############################
# Soru 1:
# 1D ve 2D array'ler oluşturun.
# Bu array’lerin boyut, eleman sayısı ve şekil bilgilerini yazdırın.
arr1d = np.array([1,2,3,4,5])
arr2d = np.array([[1,2,3,4,5],
                 [6,7,8,9,10]])
print(arr1d.ndim)
print(arr1d.size)
print(arr1d.shape)

print(arr2d.ndim)
print(arr2d.size)
print(arr2d.shape)



###############################
# Soru 2:
# 5 elemanlı rastgele sayılardan oluşan bir array oluşturun.
# Elemanların ortalamasını, standart sapmasını ve medyanını bulun.
arr1 = np.random.randint(0, 10, size=5)
print(np.mean(arr1))
print(np.std(arr1))
print(np.median(arr1))



###############################
# Soru 3:
# 0 ile 1 arasında 10 eşit aralıklı sayı üretin.
# Bu sayılardan 0.5'ten büyük olanları filtreleyip yazdırın.
arr2 = np.arange(0,1.1,0.1)
print(arr2[arr2 > 0.5])


###############################
# Soru 4:
# Pandas Series kullanarak öğrencilerin yaşlarını tutan bir seri oluşturun.
# Yaş ortalamasını ve en küçük yaşı bulun.
arr3 = np.array([18, 20, 22, 19, 25])
ser = pd.Series(arr3)

print("Yaş ortalaması:", ser.mean())
print("En küçük yaş:", ser.min())


###############################
# Soru 5:
# seaborn içerisinden "diamonds" veri setini alın.
# Sadece "carat" ve "price" sütunlarını içeren ilk 5 satırı yazdırın.

import seaborn as sns

df = sns.load_dataset("diamonds")
print(df[["carat", "price"]].head())




###############################
# Soru 6:
# Fiyatı 15.000’den fazla olan kaç elmas var?
print((df[df["price"] > 15000]).shape[0])




###############################
# Soru 7:
# “cut” sütunundaki her bir kesim tipi için ortalama fiyatı(price) hesaplayın.
df.groupby("cut")["price"].mean()



###############################
# Soru 8:
# pivot_table kullanarak her “cut” tipi için hem ortalama “carat” hem de “price” değerlerini gösterin.
df.pivot_table(index="cut", values=["carat", "price"], aggfunc="mean")

###############################
# Soru 9:
# “color” sütununda kaç farklı renk olduğunu bulun. Her bir rengin kaç kez geçtiğini de yazdırın.
print("Farklı renk sayısı:", df["color"].nunique())
print("Her rengin sayısı:\n", df["color"].value_counts())


###############################
# Soru 10:
# “cut” ve “clarity” kombinasyonlarına göre ortalama fiyatları hesaplayın.
print(df.groupby(["cut", "clarity"])["price"].mean())
