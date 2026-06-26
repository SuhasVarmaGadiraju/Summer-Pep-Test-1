def getMaxProfit(pnl, k):
    max_profit = pnl[0]
    for i in range(len(pnl)):
        total = 0
        for j in range(i, min(i + k, len(pnl))):
            total += pnl[j]
            if total > max_profit:
                max_profit = total
    return max_profit
pnl = [4, 3, -2, 9, -4, 2, 7]
k = 6 
print(getMaxProfit(pnl, k))