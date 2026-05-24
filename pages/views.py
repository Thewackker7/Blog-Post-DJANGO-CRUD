from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, DeleteView, UpdateView
# Create your views here.
from .models import Post

from django.urls import reverse_lazy


class HomePageView(ListView):
    model = Post
    template_name = 'home.html'
    context_object_name = "Post_object"


class ListPageView(DetailView):
    model = Post
    template_name = 'post_detail.html'
    context_object_name = "Post_object"


class CreatePageView(CreateView):
    model = Post
    template_name = 'post_new.html'
    fields = "__all__"
    success_url = reverse_lazy('home')


class DeletePageView(DeleteView):
    model = Post
    template_name = 'post_delete.html'
    success_url = reverse_lazy('home')


class EditPageView(UpdateView):
    model = Post
    template_name = 'post_edit.html'
    fields = ["title", "body"]
    success_url = reverse_lazy('home')
