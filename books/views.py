from django.db.models import Q
from django.shortcuts import render
from django.views.generic import ListView
from .models import Book


# ------------------------------------------------------------
# VAZIFA 1 (7-slayd) — Pagination
# 1. BookListView (ListView) yaratildi, paginate_by = 5
# 2. books_pagination.html'da kitoblar {% for %} bilan ro'yxat qilinadi
# 3. page_obj bilan «Oldingi / Keyingi» tugmalari qo'shiladi
# 4. ?page=2 orqali sahifalash tekshiriladi
# ------------------------------------------------------------
class BookListView(ListView):
    model = Book
    template_name = 'books_pagination.html'
    context_object_name = 'books'
    paginate_by = 5


# ------------------------------------------------------------
# VAZIFA 2 (13-slayd) — Qidiruv (Q obyektlari)
# 1. books_search.html'da method="get" forma, input name="q"
# 2. views.py'da request.GET.get('q') o'qiladi
# 3. Q bilan title YOKI author bo'yicha filter qilinadi
# 4. {% empty %} bilan «Topilmadi» xabari ko'rsatiladi
# ------------------------------------------------------------
def book_list(request):
    q = request.GET.get('q', '')
    books = Book.objects.all()
    if q:
        books = books.filter(
            Q(title__icontains=q) |
            Q(author__icontains=q)
        )
    return render(request, 'books_search.html', {'books': books, 'q': q})
