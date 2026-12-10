salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен
total_spend = 0
current_spend = spend

for i in range(1, months+1):
    total_spend += current_spend
    current_spend *= (1 + increase)

money_capital = total_spend - salary * months
print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", int(money_capital))
