from django.contrib import admin
from .models import Author, Book, Reader, Loan


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ["name", "country"]
    search_fields = ["name"]


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ["title", "author", "publication_year"]
    search_fields = ["title"]


@admin.register(Reader)
class ReaderAdmin(admin.ModelAdmin):
    list_display = ["name", "email"]
    search_fields = ["name"]


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ["reader", "book", "loan_date", "return_date"]
    search_fields = ["reader__name", "book__title"]