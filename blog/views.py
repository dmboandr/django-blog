from django.shortcuts import render, HttpResponse, get_object_or_404
from .models import Post
from taggit.models import Tag


# импортируем инструмент paginator (класс)
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

# импортируем инструмент для email form и comment form
from .forms import EmailPostForm, CommentPostForm
from django.core.mail import send_mail  # функция для отправки по почте

# используем инструмент для оформления HTTP-запросов типа POST
from django.views.decorators.http import require_POST

"""
pip uninstall django-taggit
pip install django-taggit==5.0.1
"""

# Create your views here.

# html = ""
# for post in posts:
#     html += (f"<h1>{post.title}</h1>"
#              f"<p>{post.body}</p>")
#
# return HttpResponse(html)

# МЫ СОЗДАЕМ VIEWS через функции (function-based pattern)
# есть возможность создавать VIEWS через классы (class-based pattern)

# ЧТО ОТОБРАЖАТЬ, КОГДА МЫ ПЕРЕХОДИМ НА /blog/ (главную страницу)
def post_list(request, tag_slug=None):
    # список всех постов (запись в базе данных, созданная через админку)
    posts = Post.objects.all()  # обращение к базе данных [object, object]
    # kak zlogno izuchat django  https://mysite.ru/blog/kak-slogno-izuchat-django/
    #post_list = Post.publish.all()
    tag = None
    if tag_slug:
        tag = get_object_or_404(Tag, slug=tag_slug)
        posts = posts.filter(tags__in=[tag])

    # создаем объект Paginator
    paginator = Paginator(posts, 4)  # указывается список объектов и количество объектов на старницу
    page_number = request.GET.get("page", 1)
    try:  # try except else finally
        posts = paginator.page(page_number)  # формируем для страницы
    except EmptyPage:  # отслеживаем ошибку EmptyPage
        posts = paginator.page(paginator.num_pages)  # возвращай последнюю
    except PageNotAnInteger:  # отслеживаем ошибку PageNotAnInteger
        posts = paginator.page(1)  # возвращай первую

    # возвращаем отрисованную страницу с шаблоном, на который передаем список постов
    return render(request, "blog/post/list.html", {"posts": posts, "tag": tag})


# ЧТО ОТОБРАЖАТЬ, КОГДА ПЕРЕХОДИМ НА ОТДЕЛЬНО ВЗЯТЫЙ ПОСТ
def post_detail(request, year, month, day, slug):
    post = get_object_or_404(
        Post,
        slug=slug,
        publish__year=year,
        publish__month=month,
        publish__day=day,
    )
    comments = post.comments.filter(active=True)
    form = CommentPostForm()

    return render(request, "blog/post/detail.html", {"post": post,
                                                    "form": form,
                                                    "comments": comments})


def surprise(request):
    return render(request, "blog/post/surprise.html")


# у django есть инструмент для оформления действия "поделиться"
def post_share(request, post_id):
    post = get_object_or_404(
        Post,
        id=post_id,
        #status=Post.Status.PUBLISHED
    )
    # http-запросы: POST, GET
    sent = False
    # GET-получение данных от сервера POST-отправка данных на сервер
    if request.method == "POST":
        form = EmailPostForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data  # словарь
            # ... здесь будет обращение к email
            post_url = request.build_absolute_uri(post.get_absolute_url())
            subject = (f"{cd['name']} {cd['email']}"
                       f"рекомендует вам почитать пост {post.title}")

            message = (f"Проверьте пост {post.title} по ссылке {post_url}")

            send_mail(
                subject=subject,
                message=message,
                from_email=None,
                recipient_list=[cd["to"]]
            )
            sent = True

    else:
        form = EmailPostForm()

    return render(request, "blog/post/share.html", {"post": post,
                                                    "form": form,
                                                    "sent": sent})


# декоратор - это возможность изменять поведение функции
# без внесения изменения в код функции
@require_POST  # декоратор
def post_comment(request, post_id):
    post = get_object_or_404(
        Post,
        id=post_id
    )
    comment = None
    form = CommentPostForm(data=request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.save()
    return render(request, "blog/post/detail.html",
                                {"post": post,
                                "form": form,
                                "comment": comment}
                  )