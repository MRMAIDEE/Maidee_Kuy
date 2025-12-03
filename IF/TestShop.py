print  ("່ຮ້ານ ຊັນເດ ຂາຍອາວຸດຊີວະພາບ")
print  ("່1. ປຸ້ຍຕາພໍ່ໃຫຍ່ ຊັນເດ 150000ກີບ/ເປົາ")
print  ("່2. ປຸ້ຍຕາພໍ່ໃຫຍ່ ຈີ່ມມີ່250000/ເປົາ")

choice = int(input("ເລືອກເລີຍຈ່ະ ພໍ່ແມ່ພີ່ນ້ອງ ປອງປາຍ (1 ຫລື 2): "))

if  choice == 1:
    product = "ປຸ້ຍພໍ່ໃຫຍ່ ຊັນເດ"
    price = 150000

elif choice == 2:
     product = "ປຸ້ຍພໍ່ໃຫຍ່ ຈີ່ມມີ່"
     price = 250000

else:
     print ("ລາຍການນີ້ບໍ່ມີໄອສັສ")
     exit()
    
print ("ເຊີນເລືອກເລີຍຈ່ະ:", product )

Money =int(input("ໃສ່ຈຳນວນເງີນຂອງເຈົ້າ"))


if Money < price:
     print("ຈ່າຍໃຫ້ພໍແດ່ສັສ", Money - price,"ກີບ")

elif Money > price:
     
     print("ຈ່າຍມາເກີນສັສ ທ້ອນຄືນ", price - Money,"ກີບ")
     prin("ຂອບໃຈມາກໆ =-=")

else:
     print("ຈ່າຍເງີນພໍດີຈ່ະ ຂອບໃຈຫຼາຍໆ =-=")

