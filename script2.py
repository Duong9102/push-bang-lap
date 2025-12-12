def cong(x, y):
    return x + y


def tru(x, y):
    return x - y


def nhan(x, y):
    return x * y


def chia(x, y):
    if y == 0:
        return "Không thể chia cho 0!"
    return x / y


print("Chọn phép tính:")
print("1. Cộng (+)")
print("2. Trừ (-)")
print("3. Nhân (*)")
print("4. Chia (/)")

while True:
    lua_chon = input("Nhập lựa chọn (1/2/3/4): ")

    if lua_chon in ('1', '2', '3', '4'):
        try:
            so1 = float(input("Nhập số thứ nhất: "))
            so2 = float(input("Nhập số thứ hai: "))
        except ValueError:
            print("Vui lòng nhập số hợp lệ.")
            continue

        if lua_chon == '1':
            print(f"{so1} + {so2} = {cong(so1, so2)}")
        elif lua_chon == '2':
            print(f"{so1} - {so2} = {tru(so1, so2)}")
        elif lua_chon == '3':
            print(f"{so1} * {so2} = {nhan(so1, so2)}")
        elif lua_chon == '4':
            print(f"{so1} / {so2} = {chia(so1, so2)}")

        tiep_tuc = input("Bạn có muốn tính tiếp không? (y/n): ")
        if tiep_tuc.lower() != 'y':
            break
    else:
        print("Lựa chọn không hợp lệ")