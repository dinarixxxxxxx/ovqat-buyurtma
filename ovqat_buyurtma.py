taomlar = {"Osh": 4, "Lag'mon": 3, "Somsa": 1, "Manti": 2 2

balans = 20  # Dollarda


 def menu_korsatish():
     """Menyuni chiqaradi: 1. Taomlar, 2. Buyurtma berish, 3. Balans, 4. Chiqish."""
     print("\n1. Taomlar")
     print("2. Buyurtma berish")
     print("3. Balans")
     print("4. Chiqish")


 def taomlarni_korsatish():
     """Har bir taom nomini va narxini dollarda chiqaradi."""
     for taom, narx in taomlar.items():
         print(f"{taom} - ${narx}")


 def narx_hisoblash(taom):
     """Nechta olishini so'raydi va tanlangan taom bo'yicha umumiy narxni qaytaradi."""
     while True:
         try:
             soni = int(input("Nechta olasiz?"))
             if soni <= 0:
                 print("0 dan katta son kiriting!")
                 continue
             return taomlar[taom] * soni
         except ValueError:
             print("Notoʻgʻri kiritish! Butun son kiriting.")


 def buyurtpa_berish(balans):
     """Taom nomini so'raydi, umumiy narxni hisoblaydi va chiqaradi.
     Balans yetsa narxni ayirib "Buyurtma qabul qilindi!" deydi, yetmasa "Mablag' yetarli emas"
     Taom yo'q bo'lsa "Bunday taom yo'q" deydi. O'zgargan balansni qaytaradi."""
     taom = input("Qaysi taomni buyurtma qilasiz?").strip()
     if taom not in taomlar:
         print("Bunday taom yo'q")
         return balans

     umumiy_narx = narx_hisoblash(taom)
     print(f"Umumiy narx: ${umumiy_narx}")
     if balans >= umumiy_narx:
         balans -= umumiy_narx
         print("Buyurtma qabul qilindi!")
     else:
         print("Mablag' yetarli emas!")

     return balans


 def balansni_korsatish(balans):
     """Mijozning balansini dollarda chiqaradi."""
     print(f"Balansingiz : ${balans}")


 while True:
     menu_korsatish()
     tanlov = input("Tanlovni kiriting: ")

     if tanlov == "1":
         taomlarni_korsatish()
     elif tanlov == "2":
         balans = buyurtpa_berish(balans)
     elif tanlov == "3":
         balansni_korsatish(balans)
     elif tanlov == "4":
         print("Xayr!")
         break
     else:
         print("Bunday amal yoʻq")
