from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

from people.models import Charachter, Starship

# Create your views here.
def get_people_list(request):
    template_name = 'people.html'
    people_list = Charachter.objects.all()
    print(people_list[0].pk)

    context = {'people_list': people_list}
    return render(request, template_name, context)


def get_character_info(request, pk):
    template_name = 'character.html'
    data = Charachter.objects.get(pk=pk)
    ships = data.starships.all()
    context = {'character': data, 'starships': ships}
    return render(request, template_name, context)


def get_ship_info(request, pk):
    template_name = 'ship.html'
    data = Starship.objects.get(pk=pk)
    context = {'starship': data}
    return render(request, template_name, context)

