from .views import krish, list, add, update, delete  , detele
from django.urls import path
urlpatterns = [
    path('', krish , name = 'krish'),
    path('list', list , name = 'list'),
    path('add', add , name = 'add'),
    path('update/<int:id>', update , name = 'update'),
    path('delete/<int:id>', delete , name = 'delete'),
    path("detele/<int:id>", detele , name = "detele"),
]