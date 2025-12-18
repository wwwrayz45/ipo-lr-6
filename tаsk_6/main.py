from random import randint
index = 0
comb = 0
list = []
main_input = int(input("введите число: "))
num_list = [[randint(-10, 10) for i in range(4)] for i in range(20)]
for i in range(len(num_list)):
    for j in range(i, len(num_list)):
        list.append((num_list[i], num_list[j]))
        comb += 1
        if sum(num_list[i]) + sum(num_list[j]) < main_input:
            index += 1
print(list)
print( "______________________________________________________________________________")
print("количество пар < чья сумма меньше заданного пользователем значения ", index)
print("количество пар : ", comb)