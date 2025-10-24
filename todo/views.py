
from django.http import HttpResponse
from .models import Post

def show_posts(request):
    posts = Post.objects.all()
    for post in posts:
        print(post.title)  # bu terminalda chiqadi
    return HttpResponse("Barcha postlarning sarlavhalari konsolga chiqarildi!")
