print ("ຮ້ານໄຊສົມພອນ ໝາກໄມ້ລວມສົດໃຫມ່ບໍ່ແຊບກະຢ່າເຈົ້າ")

print ("1 ຫມາກເເອັບເປີ້ນ 15000 ກີບ/1ໂລ")
print ("2 ຫມາກກ້ວຍ 20000 ກີບ/1ໂລ")
choice = int(input("ເລືອກສິນຄ້າຈ່າາາາ (1 ຫລື 2 ): "))
if  choice == 1:
    product = "Apple"
    price = 15000

elif choice == 2:
     product = "Banana"
     price = 20000 
else:
    print("ລາຍການນີ້ບໍ່ມີ")
    exit()

print ("ເຊີນເລືອກ:", product)
money = int(input("ໃສ່ຈຳນວນເງີນຂອງເຈົ້າ"))

if money < price:
    print("ເງີນບໍ່ພໍສັສ ເພີ່ມອີກ", price - money, "ກີບ")

elif money > price:
    print("ຈ່າຍເງີນລຽບລ້ອຍ ເງີນທ້ອນ", money - price, "ກີບ")
    print("ຂອບໃຈທີ່ອຸດຫນຸນນະຈ່ະ")

else:
    print("ຈ່າຍເງີນຄົບພໍດີຈ່ະ ຂອບໃຈທີ່ອຸດຫນຸນ =-=")