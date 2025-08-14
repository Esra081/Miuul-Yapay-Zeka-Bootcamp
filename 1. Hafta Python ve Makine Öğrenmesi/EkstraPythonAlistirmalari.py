from cytoolz import remove

#  Görev 2:  Verilen string ifadenin tüm harflerini büyük harfe çeviriniz. Virgül ve nokta yerine space koyunuz,
# kelime kelime ayırınız.

text = "The goal is to turn data into information, and information into insight."


text_upper = text.upper()
text_clean = text_upper.replace(",", " ").replace(".", " ")
words = text_clean.split()

print(words)

#  Görev 3:  Verilen listeye aşağıdaki adımları uygulayınız.

#  Adım1: Verilen listenin eleman sayısına bakınız.
#  Adım2: Sıfırıncı ve onuncu indeksteki elemanları çağırınız.
#  Adım3: Verilen liste üzerinden ["D", "A", "T", "A"] listesi oluşturunuz.
#  Adım4: Sekizinci indeksteki elemanı siliniz.
#  Adım5: Yeni bir eleman ekleyiniz.
#  Adım6: Sekizinci indekse "N" elemanını tekrar ekleyiniz.

lst = ["D","A","T","A","S","C","I","E","N","C","E"]
print(len(lst))

print(lst[0] + lst[10])

print(lst[:4])

lst.pop(8)
print(lst)

lst.append("A")
print(lst)

lst.insert(8, "N")
print(lst)


#  Görev 4:  Verilen sözlük yapısına aşağıdaki adımları uygulayınız.

#  Adım1: Key değerlerine erişiniz.
#  Adım2: Value'lara erişiniz.
#  Adım3: Daisy key'ine ait 12 değerini 13 olarak güncelleyiniz.
#  Adım4: Key değeriAhmet value değeri[Turkey,24] olan yeni bir değer ekleyiniz.
#  Adım5: Antonio'yu dictionary'den siliniz

dict = {'Christian': ["America",18],
        'Daisy': ["England",12],
        'Antonio': ["Spain", 22],
        'Dante':["Italy",25]}

print(dict.keys())
print(dict.values())
dict['Daisy'][1] = 13
dict['Ahmet'] = ['Turkey', 24]
dict.pop('Antonio')


#  Görev 5:Argümanolarakbir liste alan, listenin içerisindeki tek ve çift sayıları ayrı listelere atayan ve bu listeleri
#  return eden fonksiyon yazınız.

l = [2, 13, 18, 93, 22]

def func1(x):
    tek = []
    cift = []
    for i in x:
        if i % 2 == 0:
            cift.append(i)
        else:
            tek.append(i)
    return tek, cift

tek_sayilar, cift_sayilar = func1(l)
print("Tek sayılar:", tek_sayilar)
print("Çift sayılar:", cift_sayilar)


#  Görev 6:Aşağıda verilen listede mühendislik ve tıp fakülterinde dereceye giren öğrencilerin isimleri
#  bulunmaktadır. Sırasıyla ilk üç öğrenci mühendislik fakültesinin başarı sırasını temsil ederken son üç öğrenci de
# tıp fakültesi öğrenci sırasına aittir. Enumarate kullanarak öğrenci derecelerini fakülte özelinde yazdırınız.

ogrenciler = ["Ali", "Veli", "Ayşe", "Talat", "Zeynep", "Ece"]

print("Mühendislik Fakültesi:")
for i, isim in enumerate(ogrenciler[:3], start=1):
    print(f"{i}. {isim}")

print("\nTıp Fakültesi:")
for i, isim in enumerate(ogrenciler[3:], start=1):
    print(f"{i}. {isim}")
# Hem öğrencinin sıra numarasını hem de ismini tek seferde almak için.


# Görev 7:Aşağıda 3 adet liste verilmiştir. Listelerde sırası ile bir dersin kodu, kredisi ve kontenjan bilgileri yer
# almaktadır. Zip kullanarak ders bilgilerini bastırınız.

ders_kodu = ["CMP1005", "PSY1001", "HUK1005", "SEN2204"]
kredi = [3,4,2,4]
kontenjan = [30,75,150,25]

for dk, kr, kont in zip(ders_kodu, kredi, kontenjan):
    print(dk, kr, kont)


#  Görev 8:Aşağıda 2 adet set verilmiştir. Sizden istenilen eğer 1. küme 2. kümeyi kapsiyor ise ortak elemanlarını
#  eğer kapsamıyor ise 2. kümenin 1. kümeden farkını yazdıracak fonksiyonu tanımlamanız beklenmektedir.

kumel = set(["data", "python"])
kume2 = set(["data", "function", "qcut", "lambda", "python", "miuul"])

def kume_kontrol(k1, k2):
    if k1.issuperset(k2):
        print("Ortak elemanlar:", k1.intersection(k2))
    else:
        print("Küme farkı (k2 - k1):", k2.difference(k1))

kumel = set(["data", "python"])
kume2 = set(["data", "function", "qcut", "lambda", "python", "miuul"])

kume_kontrol(kumel, kume2)

