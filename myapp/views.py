from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.urls import reverse
import logging
from django.http import Http404
from django.core.paginator import Paginator
from .models import Post
from .forms import ContactForm

# posts = [
#     {"id": 1, "title": "post 1", "content": "content of post 1"},
#     {"id": 2, "title": "post 2", "content": "content of post 2"},
#     {"id": 3, "title": "post 3", "content": "content of post 3"},
#     {"id": 4, "title": "post 4", "content": "content of post 4"},
#     {"id": 5, "title": "post 5", "content": "content of post 5"},
# ]

logger = logging.getLogger(__name__)

def index(request):
    
    blog_title = "Latest blog"
    all_posts = Post.objects.all()

    # paginator
    paginator = Paginator(all_posts, 5)
    page_num = request.GET.get('page')
    page_object = paginator.get_page(page_num)

    return render(request, "blog/index.html", {"blog_title": blog_title, "page_object": page_object})


def detail(request, slug):
    try:
        post = Post.objects.get(slug=slug)

    except Post.DoesNotExist:
        raise Http404("post does not exist")

    return render(request, "blog/detail.html", {"post": post})


def new_url_view(request):
    return HttpResponse("this is new url")


def old_url_redirect(request):
    return redirect(reverse("blog:new_url"))


def contact_viwe(request):

    form = ContactForm()
    name = ""
    email = ""
    message = ""

    if request.method == 'POST':
        form = ContactForm(request.POST)
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        if form.is_valid():
            logger.debug( 
                f"POST DATA IS {form.cleaned_data['name']} "
                f"{form.cleaned_data['email']} "
                f"{form.cleaned_data['message']}"
            )
        else:
            logger.debug('form validation failure')

    return render(request, 'blog/contact.html', {"form": form, "name": name, "email": email, "message": message})