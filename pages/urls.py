from django.urls import path
from .views import HomePageView, ListPageView, CreatePageView, DeletePageView, EditPageView

urlpatterns = [
    path('', HomePageView.as_view(), name="home"),
    path('post/<int:pk>/', ListPageView.as_view(), name="post_detail"),
    path('post/new/', CreatePageView.as_view(), name="post_new"),
    path('post/<int:pk>/delete/', DeletePageView.as_view(), name="post_delete"),
    path('post/<int:pk>/edit/', EditPageView.as_view(), name="post_edit"),
]
