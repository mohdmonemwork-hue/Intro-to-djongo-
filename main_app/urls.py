from django.urls import path
from . import views


urlpatterns = [
   path('home/', views.homepage),
   path('books/', views.all_books),
   path('books/<int:id>/', views.book_details),
   path('books/create/', views.create_book),
   path('books/<int:id>/edit/', views.update_book),
   path('books/<int:id>/delete/', views.delete_book),
   path('books/<int:id>/reviews/create/', views.add_review),
   path('reviews/<int:id>/edit/', views.update_review),
   path('reviews/<int:id>/delete/', views.delete_review),
   path('sign-up/', views.SignUpView.as_view()),

]