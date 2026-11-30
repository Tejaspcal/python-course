seaseon1 = [2,3,1]
season2 = ['b', 'c', 'a']
season3 = list(zip(seaseon1, season2))
print(season3,"\n")

list1 = [10, 20, 30, 40]
list2 = [100, 200, 300, 400]

for a, b in zip(list1, list2):
    print(a, b)

stocks = ['GOOG', 'AAPL', 'MSFT', 'AMZN']
prices = [1000, 200, 100, 300]

new_dict = {stock: price for stock, price in zip(stocks, prices)}
print('\n'.format(new_dict))