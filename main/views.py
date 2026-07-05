from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Category, Command, Maininfo, Possibilities
from django.db.models import Q  # Импортируем Q
from datetime import datetime



def index(request):
    maininfo = Maininfo.objects.all()
    possiblilities = Possibilities.objects.all()
    context = {
        'maininfo': maininfo,
        'possiblilities': possiblilities,
        'year': datetime.now().year
    }
    return render(request, 'main/index.html', context)

def documentation(request):
    categories = Category.objects.all().order_by('priority')
    commands = Command.objects.all()
    maininfo = Maininfo.objects.all()
    possiblilities = Possibilities.objects.all()
    
    # Обработка поиска
    search_query = request.GET.get('search', '')
    if search_query:
        commands = commands.filter(
            Q(name__icontains=search_query) |  # Поиск по названию команды
            Q(description__icontains=search_query) |  # Поиск по описанию
            Q(category__name__icontains=search_query)  # Поиск по названию категории
        )
        # Обновляем категории, чтобы отображать только те, у которых есть команды
        categories = categories.filter(commands__in=commands).distinct()
    
    context = {
        'categories': categories,
        'commands': commands,
        'search_query': search_query,
        'maininfo': maininfo,
        'possiblilities': possiblilities,
    }
    return render(request, 'main/documentation.html', context)

def command_detail(request, command_id):
    command = get_object_or_404(Command, id=command_id)
    data = {
        'name': command.name,
        'description': command.description,
        'example': command.example,
    }
    return JsonResponse(data)