# forms
# ВСЁ В ЭТОМ ФАЙЛИКЕ ЭТО СОДЕРЖИМОЕ ВИЗУАЛЬНОЙ ФОРМЫ ДЛЯ ПОДЕЛИТЬСЯ, КОММЕНТАРИЕВ И Т.Д.
from django import forms

from .models import Comment  # импортировал класс модели (таблицы БД с комментарием)


class EmailPostForm(forms.Form):
    # перечисляем что можно вводить на форме
    name = forms.CharField(max_length=25)  # char - символ
    email = forms.EmailField()  # тип данных email
    to = forms.EmailField()
    comments = forms.CharField(
        required=False,  # по умолчанию true
        widget=forms.Textarea  # textarea - множество строк
    )


class CommentPostForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["name", "email", "body"]   # что я буду указывать для комментария