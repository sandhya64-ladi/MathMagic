from django.shortcuts import render
from .models import Calculation

def calculator_view(request):
    result = ''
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
                if n2 == 0:
                    result = 'Cannot divide by zero!'
                else:
                    result = n1/n2;

            # Save to table
            Calculation.objects.create(num1=num1, num2=num2, operation=operation, result=str(result))

        except ValueError:
            error = "Invalid input."

    history = Calculation.objects.all().order_by('-timestamp')  # Recent first

    return render(request, 'index.html', {
        'result': result,
        'history': history
    })

def table_view(request):
    calculations = Calculation.objects.all().order_by('-timestamp')
    return render(request, 'table.html', {'calculations': calculations})