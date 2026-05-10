from django.shortcuts import render
from datetime import datetime



def song_en(request):
    context = {
        "text": "We are the champions, my friends And we'll keep on fighting till the end",
        "author": "Queen - We Are The Champions"
    }
    return render(request, 'song.html', context)


def song_fr(request):
    context = {
        "text": "Nous sommes les champions, mes amis",
        "author": "Queen - We Are The Champions"
    }
    return render(request, 'song.html', context)


def song_de(request):
    context = {
        "text": "Wir sind die Champions, meine Freunde",
        "author": "Queen - We Are The Champions"
    }
    return render(request, 'song.html', context)


def song_es(request):
    context = {
        "text": "Somos los campeones, mis amigos",
        "author": "Queen - We Are The Champions"
    }
    return render(request, 'song.html', context)

def home(request):
    return render(request, 'car.html', {
        'title': 'Головна',
        'text': 'Ласкаво просимо на сайт про автомобілі'
    })


def toyota(request):
    return render(request, 'car.html', {
        'title': 'Toyota',
        'text': 'Toyota — японський виробник автомобілів.'
    })


def honda(request):
    return render(request, 'car.html', {
        'title': 'Honda',
        'text': 'Honda — популярна японська компанія.'
    })


def renault(request):
    return render(request, 'car.html', {
        'title': 'Renault',
        'text': 'Renault — французький виробник автомобілів.'
    })

def current_day(request):
    days = {
        0: ("Понеділок", "lightblue"),
        1: ("Вівторок", "lightgreen"),
        2: ("Середа", "lightyellow"),
        3: ("Четвер", "orange"),
        4: ("П'ятниця", "pink"),
        5: ("Субота", "violet"),
        6: ("Неділя", "lightgray"),
    }

    today = datetime.today().weekday()

    context = {
        "day": days[today][0],
        "color": days[today][1]
    }

    return render(request, 'day.html', context)

def headphones(request):
    model = request.GET.get('model')

    data = {
        'budslive': {
            'name': 'Samsung Galaxy Buds Live',
            'info': 'Бездротові навушники Samsung.'
        },

        'airpods': {
            'name': 'Apple AirPods',
            'info': 'Популярні навушники від Apple.'
        }
    }

    headphone = data.get(model)

    return render(request, 'headphones.html', {
        'headphone': headphone
    })