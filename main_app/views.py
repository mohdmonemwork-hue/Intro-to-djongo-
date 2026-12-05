from django.shortcuts import render, redirect
from .models import Book, Review
from .forms import BookForm
from .forms import BookForm, ReviewForm
from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required


# Create your views here.

def homepage(request):
    return render(request, 'homepage.html')

def all_books(request):
    books = Book.objects.all()
    return render(request, 'all_books.html', {'books': books})


def book_details(request, id):
    book = Book.objects.get(id=id)
    review_form = ReviewForm()
    reviews = book.review_set.all()
    return render(request, 'book_details.html', {'book': book, 'review_form': review_form, 'reviews': reviews})


@login_required
def create_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            book = form.save(commit=False)
            book.owner = request.user
            book.save()
            return redirect('/books')
    form = BookForm()
    return render(request, 'book_form.html', {'form': form})

@login_required
def update_book(request, id):
    book = Book.objects.get(id=id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            book = form.save()
            return redirect(f'/books/{book.id}/')
    form = BookForm(instance=book)
    return render(request, 'book_form.html', {'form': form})

@login_required
def delete_book(request, id):
    book = Book.objects.get(id=id)
    if request.method == 'POST':
        book.delete()
    return redirect('/books/')


@login_required
def add_review(request, id):
    book = Book.objects.get(id=id)
    if request.method == 'POST':
        form = ReviewForm(request.POST)

        if form.is_valid():
            review = form.save(commit=False)
            review.book = book
            review.save()
    return redirect(f'/books/{book.id}/')

@login_required
def update_review(request, id):
    review = Review.objects.get(id=id)
    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)

        if form.is_valid():
            review = form.save()
            return redirect(f'/books/{review.book.id}/')
    form = ReviewForm(instance=review)
    return render(request, 'review_form.html', {'form': form})

@login_required
def delete_review(request, id):
    review = Review.objects.get(id=id)
    book_id = review.book.id
    if request.method == 'POST':
        review.delete()
    return redirect(f'/books/{book_id}/')



class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/auth/login"