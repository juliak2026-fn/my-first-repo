# this file calculate total sum of all products
def total_sales(data): 
    total_sales = 0
    for sale in data:
        total_sales = total_sales + sale
    return round(total_sales,2)