from blog.models import Post

post = Post.objects.get(id=3)

post.tags.add("ai", "soccer")

"""
python manage.py shell
exit()
"""