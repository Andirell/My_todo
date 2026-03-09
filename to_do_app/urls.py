from django.urls import path
from .views import get_todos, post_todos, update_todos, delete_todos

urlpatterns = [
    path("todos/get/", get_todos),
    path("todos/create/", post_todos),
    path("todos/update/<int:id>/", update_todos),
    path("todos/delete/<int:id>/", delete_todos),
]