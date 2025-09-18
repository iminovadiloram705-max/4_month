from django.shortcuts import render
from django.views.generic import ListView, DetailView
from app.main.models import Category, Book

class CategoryLIstView(ListView):
    model = Category
    template_name =' ctegory.html'
    context_object_name = 'cotegory'

class BookListView(ListView):
    model = Book
    template_name = 'book_list.html'
    context_object_name = 'book'

    def get_queryset(self):
        category_id = self.kwrgs['pk']
        return Book.objects.filter(category_id=category_id)

class BookDetailView(DetailView):
    model = Book
    template_name = 'book_detail.html'
    context_object_name = 'book_detail'
    
