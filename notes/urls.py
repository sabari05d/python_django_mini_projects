from django.urls import path
from . import views
urlpatterns = [
    path('', views.notes, name="notes"),
    path('delete/<int:id>', views.delete, name="delete")
]
