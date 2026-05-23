import os
os.system('color')  # 啟動 Windows 顏色支援

# 定義顏色與樣式變數
BOLD = '\033[1m'      # 加粗
GREEN = '\033[92m'     # 綠色 (適合 "Add" 或 "Success")
YELLOW = '\033[93m'    # 黃色 (適合 "Menu" 或 "Warning")
RED = '\033[91m'       # 紅色 (適合 "Delete" 或 "Exit")
CYAN = '\033[96m'      # 青色 (適合選單標題)
RESET = '\033[0m'      # 重置 (一定要加，不然之後的字都會變色)

"""
第五題:nested-loop-practice 最終完整挑戰題
主題：門市一週營收分析報表產生器
--------owo--------

你現在是一間飲料店的小小資料分析助理。

公司有 5 間門市，每間門市都有 7 天的營收資料。
這次你不只要印出每天營收，還要完成一份簡單的一週營收分析報表。

報表需要包含：

1. 每日營收明細
2. 各門市一週總營收
3. 各門市平均每日營收
4. 各門市最高營收日
5. 各門市整體表現判斷
6. 各門市營運建議
7. 全公司單日最高營收紀錄
8. 全公司一週總營收


已知資料：

stores = ["高雄店", "台南店", "台中店", "台北店", "桃園店"]

days = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]

revenues = [
    [3200, 4100, 3900, 5200, 4800, 6100, 5900],  # 高雄店
    [2800, 3000, 3500, 3100, 2900, 4200, 4000],  # 台南店
    [4500, 4700, 4600, 4900, 5100, 6500, 6800],  # 台中店
    [5200, 5600, 5400, 6100, 5900, 7600, 7200],  # 台北店
    [3600, 3800, 4000, 4200, 3900, 5300, 5100]   # 桃園店
]


題目要求：

請使用巢狀迴圈完成以下功能：


1. 印出每間門市每天的營收

預期格式：

高雄店 星期一 營收:3200 元
高雄店 星期二 營收:4100 元
高雄店 星期三 營收:3900 元
高雄店 星期四 營收:5200 元
高雄店 星期五 營收:4800 元
高雄店 星期六 營收:6100 元
高雄店 星期日 營收:5900 元


2. 每間門市印完 7 天營收後，印出該門市的一週總營收

預期格式：

高雄店 一週總營收:33200 元


3. 印出該門市的平均每日營收

計算方式：

平均每日營收 = 一週總營收 / 天數

預期格式：

高雄店 平均每日營收:4742.86 元(注意:主管看報表通常不想看到一堆無限循環小數。)


4. 找出每間門市「營收最高的一天」

預期格式：

高雄店 最高營收日:星期六，營收:6100 元


5. 判斷每間門市的整體表現

判斷規則：

一週總營收 >= 40000:表現: 優秀!
一週總營收 >= 30000:表現: 正常
一週總營收 < 30000: 需要改善

6. 根據平均每日營收給出營運建議

判斷規則：

平均每日營收 >= 5700:建議:可考慮加強備料與人力配置
平均每日營收 >= 4300:建議:維持目前營運策略
平均每日營收 < 4300:建議:需要檢討活動、產品或人流問題


7. 找出全公司「單日最高營收紀錄」

也就是從所有門市、所有日期中，找出最高的一筆營收。

如果有多筆相同的最高營收，請以最先出現的門市與日期為主。

預期格式：

全公司單日最高營收：台北店 星期六 7600 元


8. 找出全公司一週總營收

預期格式：

全公司一週總營收:166700 元

(注意:主管希望能一眼看出哪邊ok,哪邊有問題要特別注意或那些店表現很好)#我的解法:用顏色讓報表一眼可看出分別

限制：

1. 請使用巢狀迴圈
2. 請使用 range(len(...))
3. 先不要使用 sum()
4. 先不要使用 max()
5. 先不要使用 min()
6. 先不要使用 enumerate()
7. 先不要使用 zip()
8. 先不要使用 pandas
9. 先不要使用函式 function
"""

stores = ["高雄店", "台南店", "台中店", "台北店", "桃園店", "日本分店1"]

days = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]

revenues = [
    [3200, 4100, 3900, 5200, 4800, 6100, 5900],  # 高雄店
    [2800, 3000, 3500, 3100, 2900, 4200, 4000],  # 台南店
    [4500, 4700, 4600, 4900, 5100, 6500, 6800],  # 台中店
    [5200, 5600, 5400, 6100, 5900, 7600, 7200],  # 台北店
    [3600, 3800, 4000, 4200, 3900, 5300, 5100],  # 桃園店
    [5000, 5000, 5000, 6000, 5000, 7600, 7600],  # 日本分店1
]

company_total = 0
company_max_revenue = revenues[0][0]
company_max_store_index = 0
company_max_day_index = 0

print()
for store_index in range(len(stores)):
    store_total = 0
    store_average = 0
    store_max_revenue = revenues[store_index][0]
    store_max_day_index = 0

    for day_index in range(len(days)):
        print(
            f"{stores[store_index]} {days[day_index]} 營收:{revenues[store_index][day_index]} 元")
        store_total += revenues[store_index][day_index]

        # 門市自己的最高營收
        if store_max_revenue < revenues[store_index][day_index]:
            store_max_revenue = revenues[store_index][day_index]
            store_max_day_index = day_index

        # 全公司單日最高營收比較部分
        if company_max_revenue < revenues[store_index][day_index]:
            company_max_revenue = revenues[store_index][day_index]
            company_max_store_index = store_index
            company_max_day_index = day_index

    print(f"{stores[store_index]} 一週總營收:{store_total} 元")

    store_average = store_total / len(days)
    print(f"{stores[store_index]} 平均每日營收:{store_average:.2f} 元")

    print(
        f"{stores[store_index]} 最高營收日:{days[store_max_day_index]}, 營收:{store_max_revenue} 元")

    # 判斷門市的整體表現
    if store_total >= 40000:
        print(f"{stores[store_index]}表現: {BOLD}{YELLOW}優秀!{RESET}")
    elif store_total >= 30000:
        print(f"{stores[store_index]}表現: {BOLD}{GREEN}正常{RESET}")
    elif store_total < 30000:
        print(f"{stores[store_index]}表現: {BOLD}{RED}需要改善{RESET}")

    # 根據營收平均的營運建議:
    if store_average >= 5700:
        print(f"{stores[store_index]} {BOLD}{YELLOW}建議:可考慮加強備料與人力配置{RESET}")
    elif store_average >= 4300:
        print(f"{stores[store_index]} {BOLD}{GREEN}建議：維持目前營運策略{RESET}")
    elif store_average < 4300:
        print(f"{stores[store_index]} {BOLD}{RED}建議:需要檢討活動、產品或人流問題{RESET}")

    company_total += store_total

    print()


# 全公司單日最高營收印出部分
print(
    f"{BOLD}{YELLOW}全公司單日最高營收：{stores[company_max_store_index]} {days[company_max_day_index]} {revenues[company_max_store_index][company_max_day_index]} 元{RESET}")
# 找出全公司有哪些店、哪些日子「等於」全公司最高營收，並全部印出,一般實際經營公司不會只想到到其中之一,而是要看到全部最高的都要列出,所以額外多做一個比較全部同樣最高列出的功能
for store_index in range(len(stores)):
    for day_index in range(len(days)):
        if revenues[store_index][day_index] == company_max_revenue:
            print(
                f"{BOLD}{CYAN}同樣營收最高的門市跟日期: {stores[store_index]} {days[day_index]}{RESET}")

print()
print(f"全公司一週總營收:{company_total} 元")
