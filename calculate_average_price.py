import total_sum

def average_sales(data):
    average_sales = 0
    for sale in data:
        average_sales = total_sum.total_sales(data)/len(data)
    return round(average_sales,2)
