from django.urls import path

from . import views

urlpatterns = [
    path("hello", views.hello_world_view, name="hello_world"),
    path("", views.hello_python_view, name="hello_python"),
    path("htmlrender", views.hello_html_view, name="hello_html"),
    path("special", views.special_view, name="special"),
    path("helloname/<str:name>", views.hello_path, name="hello_path"),
    path("helloquery", views.hello_query, name="hello_query"),
    path("postexample", views.post_example, name="post_example"),
    path("submit", views.submit_example, name="submit_example"),
    path("submitdjangoform", views.submit_django_form, name="submit_django_form"),
    path("templating", views.template_view, name="templating"),
    path("todos", views.todos_view, name="todos"),
    path("person/<int:person_id>", views.person_details, name="person_details"),
    path("delete_todo/<int:todo_id>", views.delete_todo, name="delete_todo"),
    path("toggle_todo_done/<int:todo_id>", views.toggle_todo_done, name="toggle_todo_done"),
]
