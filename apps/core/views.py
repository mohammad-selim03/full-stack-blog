from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView
from apps.blog.models import Post, Category


class HomeView(ListView):
    """Home page view with latest blog posts"""
    model = Post
    template_name = 'core/home.html'
    context_object_name = 'posts'
    paginate_by = 6

    def get_queryset(self):
        return Post.objects.filter(status='published').select_related('author', 'category')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['featured_posts'] = Post.objects.filter(
            status='published'
        ).order_by('-views')[:3]
        return context


class AboutView(TemplateView):
    """About page view"""
    template_name = 'core/about.html'


class ContactView(TemplateView):
    """Contact page view"""
    template_name = 'core/contact.html'
