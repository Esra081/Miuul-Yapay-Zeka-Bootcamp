#####################################
# Python Temelleri - Ödev Scripti
#####################################

# Soru 1:
# Bir integer, bir float ve bir complex sayı tanımlayın.
# Bu sayıların türlerini yazdırın ve aralarında 1-2 işlem yapın.

a = 7
b = 3.14
c = 2 + 3j

print(a+b)
print(a*c)

# Soru 2:
# İsminizi içeren bir string değişkeni oluşturun.
# Bu stringin ilk ve son karakterini yazdırın. Ayrıca tüm harfleri büyük yaparak ekrana yazdırın.

# Soru 2 çözümü
isim = "Esra"   # string olarak isim

print(isim[0])
print(isim[-1])
print(isim.upper())


# Soru 3:
# Aşağıdaki string içinde "veri" kelimesi geçiyor mu kontrol edin.
# Ardından bu stringi boşluklardan bölerek liste haline getirin.

sentence = "Veri bilimi yapay zeka ile birleştiğinde güçlü sonuçlar doğurabilir."

print("veri" in sentence)
print("veri" in sentence.lower())
print(sentence.split())


# Soru 4:
# İçerisinde 3 farklı türde veri bulunan bir liste oluşturun.
# Listenin uzunluğunu, ilk ve son elemanını yazdırın.
# Ardından bu listeye yeni bir eleman ekleyin ve ikinci elemanı silin.

list1 = [True, 5 , "esra"]
print(len(list1))
list1.append(False)
print(list1)



# Soru 5:
# 2 parametre alan bir fonksiyon yazın. Bu fonksiyon, aldığı iki sayının ortalamasını dönsün.

def ort_alma(num1,num2):
    return (num1 + num2)/2
print(ort_alma(2,3))



# Soru 6:
# Kullanıcının yaşına göre mesaj yazdıran bir fonksiyon yazın:
# 18'den küçükse "Çok gençsin!", 18-40 arasıysa "Harika bir yaştasın!", 40'tan büyükse "Deneyim önemli!" mesajını yazdırsın.

def yas_mesaj(yas):
    if yas < 18:
        print("Çok gençsin!")
    elif 18 <= yas <= 40:
        print("Harika bir yaştasın!")
    else:
        print("Deneyim önemli!")

yas_mesaj(45)
yas_mesaj(40)
yas_mesaj(16)





# Soru 7:
# İçerisinde sayılar olan bir liste içindeki sayıları dolaşarak 2 katını ekrana yazdırın (for döngüsü ile).

list1 = ["1","2","3","4","5","6","7","8","9"]
for i in list1:
    print(int(i)*2)




# Soru 8:
# 1'den başlayarak 20 dahil olacak şekilde çift sayıları yazdırın (while döngüsü ile).
n = 1

while n <= 20:
    if n % 2 == 0:
        print(n)
    n += 1


# Soru 9:
# Bir çalışanın haftalık maaşını hesaplayan bir fonksiyon yazın.
# Saatlik ücreti ve haftalık toplam çalışma saati parametre olarak alınsın.
# Haftada 40 saatten fazla çalıştıysa, fazla saatler için %50 zamlı ücret ödensin (mesai).
# Örnek: 45 saat çalışan biri için 5 saatlik mesai uygulanmalı.

def haftalik_maas(saatlik_ucret, toplam_saat):
    normal_saat = min(toplam_saat, 40)
    mesai_saat = max(toplam_saat - 40, 0)

    maas = (normal_saat * saatlik_ucret) + (mesai_saat * saatlik_ucret * 1.5)
    return maas


print("Haftalık maaş: ", haftalik_maas(100, 45))


