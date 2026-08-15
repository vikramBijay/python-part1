# ¿shopping cart program 

items=[]
prices=[]
total=0

# check 
while True:
    item = input('enter the items you bought or Q to exit: ').strip().lower()

    if item=='q':
        print('exiting...')
        break
    else:
        price= float(input(f'enter the price for {item}: $'))

        if price <= 0:
            print('price cant be zero or less then zero')
            continue

        items.append(item)
        prices.append(price)

# display item n price 

print('---------YOUR CART---------')

for item, price in zip(items, prices):
    print(f'{item:<15} ${price:.2f}')
for p in prices:
    price+=p
print(f'your total amount is ${price:.2f}')   

