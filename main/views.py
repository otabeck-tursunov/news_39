from django.shortcuts import render
from django.views import View

from .models import *


class HomeView(View):
    def get(self, request):
        top_articles = Article.objects.order_by('-important', '-views')
        top_articles = [a for a in top_articles] * 4
        context = {
            'top_articles': top_articles[:9],
        }

        return render(request, 'index.html', context)
