from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q
from .models import Movie, Category


def movie_list(request):
    movies = Movie.objects.all()
    categories = Category.objects.all()

    # Поиск
    query = request.GET.get('q')
    if query:
        movies = movies.filter(title__icontains=query)

    # Фильтрация по категории
    category_id = request.GET.get('category') or request.resolver_match.kwargs.get('category_id')
    if category_id:
        movies = movies.filter(category_id=category_id)

    # Фильтрация по году
    year = request.GET.get('year')
    if year:
        movies = movies.filter(year=year)

    context = {
        'movies': movies,
        'categories': categories,
        'selected_category': category_id,
        'search_query': query,
        'selected_year': year,
    }
    return render(request, 'movie_list.html', context)


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


def profile(request):
    return render(request, 'profile.html')