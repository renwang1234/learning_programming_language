a = int(input("請輸入第一個數字: "))
b = int(input("請輸入第二個數字: "))
op = input("請輸入運算 (+ 或 -): ")

if op == "+":
    print("結果:", a + b)
elif op == "-":
    print("結果:", a - b)
else:
    print("不支援的運算")
