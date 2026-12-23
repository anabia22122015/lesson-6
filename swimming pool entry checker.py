print("=== swimming pool entry checker ===")
age = int (input("how old are you?"))
can_swim = input("can you swim in 25 meters? (yes/no):").strip().lower()
adult_here = input("is there an adult with you ? (yes/no):").strip().lower()

print()
print(" === entry decision === ")
print("-" * 32)

if age < 4:
    print("age group : Toddler")
elif age < 12:
    print("age group : child")
elif age < 18:
    print("age group : teen")
else:
    print("age group adult")

if can_swim == "yes" and adult_here == "yes" :
    print("deep pool  :  allowed - you can swim and an adult is with you")

if age < 12 or can_swim == "no":
    print("shallow end  :  stay in the shallow end today")

if not (adult_here == "yes") :
    print("reminder  :  no adult with you - tell the lifegaurd")

if can_swim != "yes" and can_swim != "no":
    print("input error  :  please answer the swimming question with yes or no")   