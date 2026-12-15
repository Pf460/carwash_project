from django.shortcuts import render

def index(request):
    data = {
        'surname': 'Фролов',
        'name': 'Павел',
        'patronymic': 'Алексеевич',
        'number_of_group': '442',
    }

    return render(request, 'index.html', context=data)
