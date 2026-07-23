from django.urls import path
from .views import BookListView, book_list

urlpatterns = [
    path('books/', BookListView.as_view(), name='book_list_pagination'),   # Vazifa 1
    path('search/', book_list, name='book_search'),                        # Vazifa 2
]
