total_revenue = 0
high_revenue_days = 0

for day in range(1, 8):
    revenue = int(input(f"Nhập doanh thu ngày {day}: "))
    
    total_revenue += revenue
    
    if revenue >= 5000000:
        high_revenue_days += 1

average_revenue = total_revenue / 7

print("Tổng doanh thu cả tuần:", total_revenue, "VND")
print("Doanh thu trung bình mỗi ngày:", average_revenue, "VND")
print("Số ngày doanh thu từ 5,000,000 VND trở lên:", high_revenue_days)