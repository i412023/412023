usageInput = input("請輸入本期用電數 (度): ").strip()
season = input("請輸入季節 (1:夏月/0:非夏月): ").strip()

try:
    usage = float(usageInput)
    
except ValueError:
     print("輸入錯誤，請輸入數字。")
else:
    if usage < 0:
        raise ValueError("用電數不能為負數。")
    elif season not in ["1", "0"]:
        raise ValueError("季節輸入無效。請輸入 1 (夏月) 或 0 (非夏月)。")
    else:
        if season == "1":
            if usage <= 120:
                price_120 = 1.78
                price_330 = 2.55
                price_500 = 3.80
                price_700 = 5.14
                price_1000 = 6.44
                price_over_1000 = 8.86
            else:
                price_120 = 1.78
                price_330 = 2.26
                price_500 = 3.13
                price_700 = 4.24
                price_1000 = 5.27
                price_over_1000 = 7.03

            if usage <= 120:
                total = usage * price_120
            elif usage <= 330:
                total = (120 * price_120 
                        + (usage - 120) * price_330
                    )
            elif usage <= 500:
                total = (
                    120 * price_120 
                    + 210 * price_330
                    + (usage - 330) * price_500
                )
            elif usage <= 700:
                total = (
                    120 * price_120
                    + 210 * price_330
                    + 170 * price_500 
                    + (usage - 500) * price_700
                )
            elif usage <= 1000:
                total = (
                    120 * price_120
                    + 210 * price_330
                    + 170 * price_500
                    + 200 * price_700
                    + ((usage - 700) * price_1000)
                )
            else:
                total = (
                    120 * price_120
                    + 210 * price_330
                    + 170 * price_500
                    + 200 * price_700
                    + 300 * price_1000
                    + ((usage - 1000) * price_over_1000)
                )
            season_name = "夏月" if season == "1" else "非夏月"
            print(f"計費季節: {season_name}")
            print(f"本期用電: {usage:.2f} 度")
            print(f"應繳電費: 約 {total:.0f} 元")