###########################!!! 1 !!!####################################

# musbet_ededler = 0
# ededi_orta = 0
# ededlerin_cemi = 0
# ededlerin_sayi = 0

# numbers = [18,2,-5,0,10,-3]
# for i in numbers:
#     ededlerin_cemi += i
#     ededlerin_sayi += 1
#     if i > 0:
#         musbet_ededler += 1
#         ededi_orta = ededlerin_cemi / ededlerin_sayi

# print(f"SiyahIda {musbet_ededler} ədəd müsbət ədəd var. Onların ədədi ortası: {ededi_orta} onlarin cəmi: {ededlerin_cemi}")


###########################!!! 2 !!!####################################

# numbers = [18,2,-5,0,10,-3]

# number = int(input("Zəhmət olmasa bir ədəd daxil edin: "))  
# if number in numbers:
#     print(numbers.index(number))
# else:
#     print("-1") 


###########################!!! 3 !!!####################################
        
# numbers = [18,2,-5,0,10,-3,55,98,-23]
# cüt_siyahisi = []
# tək_siyahisi = []
# for i in numbers:
#     if i % 2 == 0:
#         cüt_siyahisi.append(i)
#     else:
#         tək_siyahisi.append(i)

# print(f"Cüt ədədlər: {cüt_siyahisi}")
# print(f"Tək ədədlər: {tək_siyahisi}")

###########################!!! 4 !!!####################################

# azerbaycan_sait = ['a', 'e', 'ə', 'i', 'ı', 'o', 'ö', 'u', 'ü']
# azerbaycan_samit = ['b', 'c', 'ç', 'd', 'f', 'g', 'ğ', 'h', 'j', 'k', 'q', 'l', 'm', 'n', 'p', 'r', 's', 'ş', 't', 'v', 'y', 'z']

# sait_say = 0
# samit_say = 0

# sentence = "Salam dünya, burada pythonla kod yazırıq. Dərsdə 2 uşaq var."

# for i in sentence.lower():
#     if i in azerbaycan_sait:
#         sait_say += 1
#     elif i in azerbaycan_samit:
#         samit_say += 1

# print(f"Cumlede {sait_say} sait ve {samit_say} samit herf var.")


###########################!!! 5 !!!####################################

# word = ("Entartainment")

# if word.lower() == word.lower()[::-1]:
#     print(f"'{word}' sözü palindromdur.")
# else:
#     print(f"'{word}' sözü palindrom deyil.")