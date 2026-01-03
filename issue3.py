# Зарплата, ипотека, накопления за год
salary = int(input('Введите заработную плату в месяц: '))
mortgage_persent = int(input('Введите, какой процент(%) уходит на ипотеку: '))
life_persent = int(input('Введите, какой процент(%) уходит на жизнь: '))
mortgage_payment = salary / 100 * mortgage_persent 
life_money = salary / 100 * life_persent
remain = (salary - mortgage_payment - life_money) * 12
print ('Вывод:')
print ('На ипотеку было потрачено: ', mortgage_payment * 12 )
print ('Было накоплено: ', remain)