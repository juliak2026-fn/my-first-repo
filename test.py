# this is testing file

import csv
import total_sum
import calculate_average_price

sales_list = []

with open("products/product_info.csv", mode="r", newline="", encoding="utf-8") as file:
  reader = csv.reader(file)
  next(reader) #fara cap de tabel
  
  for row in reader:
    row_total = int(row[1])*float(row[2])
    sales_list.append(row_total)

total_sales = total_sum.total_sales(sales_list)
print(f"Vanzarile totale sunt: {total_sales}")

avg_price = calculate_average_price.average_sales(sales_list)
print(f"Pretul mediu este: {avg_price}")

#print("testing...")