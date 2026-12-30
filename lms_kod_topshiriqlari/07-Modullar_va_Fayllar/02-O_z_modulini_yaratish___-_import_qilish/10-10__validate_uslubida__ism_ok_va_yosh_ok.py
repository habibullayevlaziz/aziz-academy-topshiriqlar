def ism_ok(ism):
    return len(ism) >= 2 and ism.isalpha()
def yosh_ok(yosh):
    return 7 <= yosh <= 100
ism = input()
yosh = int(input())
print(ism_ok(ism))
print(yosh_ok(yosh))
if ism_ok(ism) and yosh_ok(yosh):
    print("Qabul qilindi")
else:
    print("Xato")