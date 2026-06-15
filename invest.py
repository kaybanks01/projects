p = 1000
r = 0.07

a_10 = p * (1 + r) ** 10
a_20 = p * (1 + r) ** 20
a_30 = p * (1 + r) ** 30


print("After 10 years:", round(a_10, 2))
print("After 20 years:", round(a_20, 2))
print("After 30 years:", round(a_30, 2))