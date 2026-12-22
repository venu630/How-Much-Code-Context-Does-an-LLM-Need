    for i in range(1, length+1):
        while True:
            n = input()
            try:
                _validate_numeric(n)
                result.append(int(n))
                break
            except ValueError:
                print("入力値に誤りがあります。再入力してください。")
                continue
