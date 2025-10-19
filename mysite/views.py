from django.shortcuts import render, HttpResponse, get_object_or_404

def main_page(request):
    html = "<p>Главная страница!!!</p>"
    return HttpResponse(html)
