from django.shortcuts import render

# Create your views here.
def index(request):

    menus = ['순대국밥', '김치볶음밥', '10층']
    context = {
        'menus': menus,
    }

    return render (request, "books/index.html", context)

def detail(request, menu):
    context = {
        'menu': menu,
    }
    return render (request, 'books/detail.html', context)

# 답지 2가지

# 1. form 태그 활용
# input과 함깨 활용
# action 쪽으로 요청 전달

# 2. variable routing
# 주소 자체에 정보를 포함시키자