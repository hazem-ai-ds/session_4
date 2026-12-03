



order = [ {

    "id": 101,
    "customer": "Ahmed",
    "city": "Alexandria",
     "items": [
        {"name": "Keyboard", "quantity": 1, "price": 700},
        {"name": "Mouse", "quantity": 2, "price": 250}
    ]
},

{

     "id": 102,
     "customer": "Sara",
     "city": "Cairo",
     "items": [
            {"name": "Headphones", "quantity": 1, "price": 900}
        ]
},
{
    "id": 103,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "USB Cable", "quantity": 3, "price": 100}
        ]
},
{
   "id": 104,
        "customer": "Omar",
        "city": "Giza",
        "items": [
            {"name": "Mouse", "quantity": 1, "price": 250},
            {"name": "Monitor", "quantity": 1, "price": 3500}
        ]  
},
{
     "id": 105,
        "customer": "Mona",
        "city": "Cairo",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "USB Cable", "quantity": 2, "price": 100}
        ]
}
]




unique_customers = {o["customer"] for o in order}
print(unique_customers)
print(len(unique_customers))


unique_cities = {c["city"] for c in order}
print(unique_cities)
print(len(unique_cities))


unique_products = {item["name"] for o in order for item in o["items"]}
print(unique_products)
print(len(unique_products))



order_summary = [  (o["id"],o["customer"],o["city"])   for o in order ]

for order_id, customer, city in order_summary:
    print(order_id, customer, city)




total=0
for o in order:
    for item in o["items"]:
        print(item["quantity"] * item["price"])
        total+= item["quantity"] * item["price"]




order_prices = {}
for o in order:
    total = 0

    for item in o["items"]:
        total += item["quantity"] * item["price"]

    order_prices[o["id"]] = total

print(order_prices)





print(order_prices.values())
total_price = sum(order_prices.values())
print(total_price)




customer_spending = {}

for o in order:
    customer = o["customer"]
    total = order_prices[o["id"]]
    customer_spending[customer] = customer_spending.get(customer, 0) + total

print(customer_spending)



expensive_orders = [ order_id for order_id in order_prices  if order_prices[order_id] > 1000]

cairo_orders = [  o["id"]   for o in order if o["city"] == "Cairo"]

high_spending_customers = {customer: total for customer, total in customer_spending.items() if total>1000 }



sorted_spending = sorted( customer_spending.items(), key=lambda x: x[1], reverse=True)
for rank, (customer, total) in enumerate(sorted_spending, start=1):
    print(rank, customer, total)








