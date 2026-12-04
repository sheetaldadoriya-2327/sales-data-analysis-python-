file = open("order_data_100_rows.csv","r")
lines = file.readlines()
print (lines)
newdata = []
for line in lines[1:]:
  field = line.strip().split(",")
  field[5] = int(field[5])
  field[6] = float(field[6].replace("₹", ""))
  newdata.append(field)
  print(newdata)
  #Query first
  total_revenue = 0
  for row in newdata:
    quantity = row[5]
    price = row[6]
    total_revenue += quantity * price
    print("total revenue: ₹", total_revenue)
    #Query second
    toal_orders = len(newdata)
    print("total numbers of orders ",toal_orders)
     #Query third
    total_quantity = 0

    for row in newdata:
      total_quantity += row[5]
      print("total quantity sold:",total_quantity)
       #Query fourth
    category_revenue = {}
    for row in newdata:
      category = row[4]
      revenue = row[5]*row[6]
      if category in category_revenue:
        category_revenue[category] += revenue
      else:
       category_revenue[category] = revenue
    print("revenue by category",category_revenue)
    for cat, rev in category_revenue.items():
        print(f" {cat}: ₹{rev}")
 #Query fivth
    product_revenue = {}
    for row in newdata:
      product = row[4]
      revenue = row[5]*row[6]
      if product in product_revenue:
        product_revenue[product] += revenue
      else:
       product_revenue[product] = revenue
    print("revenue by product",product_revenue)
    for pro, rev in product_revenue.items():
        print(f" {pro}: ₹{rev}")
 #Query six
  product_quantity ={}
  for row in newdata:
    product = row[3]
    quantity = row[5]
    if product in product_quantity:
      product_quantity[product] += quantity
    else:
      product_quantity[product] = quantity
  highest_sold = None
  max_quantity = 0
  for product, qty in product_quantity.items():
    if qty > max_quantity:
      max_quantity = qty 
      highest_sold = product     
      print("Highest sold product: ", highest_sold,"\nquantity sold: ", max_quantity)   
  #Query seventh
customer_revenue = {}
for row in newdata:
  customer = row[2]
  revenue = row[5]*row[6]
  if customer in customer_revenue:
    customer_revenue[customer] += revenue
  else:
    customer_revenue[customer] = revenue
top_customer = None
max_revenue = 0
for cust, rev in customer_revenue.items():
  if rev>max_revenue:
    max_revenue = rev
    top_customer = cust
print("top customer: ", top_customer,"\n max revenue:₹", max_revenue)
 #Query Eight
daily_revenue = {}
for row in newdata:
  date = row[1]
  revenue = row[5]*row[6]
  if date in daily_revenue:
    daily_revenue[date] += revenue
  else:
    daily_revenue[date] = revenue
print("daily revenue")
for date,rev in daily_revenue.items():
  print(f"{date}:{rev}")
  #Query Nine
from datetime import datetime
start = input("Enter Start Date (YYYY-MM-DD)")
end = input("Enter End Date")
start_date = datetime.strptime(start,"%Y-%m-%d")
end_date = datetime.strptime(end,"%Y-%m-%d")
total_dateRev = 0
for row in newdata:
  order_date = datetime.strptime(row[1],"%Y-%m-%d")
  if start_date <= order_date <= end_date:
    total_dateRev += row[5]*row[6]
print("revenue from", start,"and",end,"is ₹", total_dateRev)

#Query Ten
elecfile = open("electricals.csv","w")
elecfile.write("orderid,date,customer,product,category,quantity,price\n")
for row in newdata:
   if row[4] == "Electronics":
     row_str = ",".join([str(item)for item in row])
     elecfile.write(row_str + "\n")
elecfile.close()
print("all electrical items saved top electrical.csv")
 
 
 