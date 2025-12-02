from django.urls import path
from . import views

app_name = 'books'

urlpatterns = [
    path('', views.BookListView.as_view(), name='list'),
    path('add/', views.BookCreateView.as_view(), name='add'),
    path('edit/<int:pk>/', views.BookUpdateView.as_view(), name='edit'),
    path('delete/<int:pk>/', views.BookDeleteView.as_view(), name='delete'),
]
