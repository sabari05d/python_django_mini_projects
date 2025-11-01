from django.shortcuts import render
from datetime import datetime


def home(request):
    return render(request, 'home.html')


def calculator(request):
    result = None

    if request.method == 'POST':
        num1 = request.POST.get('num1')
        num2 = request.POST.get('num2')
        operation = request.POST.get('operation')

        try:
            n1 = float(num1)
            n2 = float(num2)

            if operation == 'add':
                result = n1 + n2
            elif operation == 'subtract':
                result = n1 - n2
            elif operation == 'multiply':
                result = n1 * n2
            elif operation == 'divide':
                result = n1 / n2 if n2 != 0 else 'Cannot divide by zero'
        except ValueError:
            result = 'Invalid input'

    return render(request, 'calculator.html', {'result': result})


def ageCalculator(request):
    result = None

    if request.method == 'POST':
        user_date = request.POST.get('date')
        now = datetime.now()

        if user_date:
            birth_date = datetime.strptime(user_date, "%Y-%m-%d")
            age = now.year - birth_date.year - \
                ((now.month, now.day) < (birth_date.month, birth_date.day))
            result = str(age) + ' years old'

    return render(request, 'agecalculator.html', {'result': result})
