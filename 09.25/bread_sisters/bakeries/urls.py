from django.urls import path
from . import views

app_name = "bakeries"
urlpatterns = [
    path('', views.index, name = 'index'),
    path("<int:id>/", views.detail, name = 'detail'),
    path("create/", views.create, name = 'create' ),
    path('<int:id>/delete/', views.delete, name='delete'),
    path('<int:id>/update/', views.update, name='update'),
]
    # ---------- 테스트
    # path("test/", views.test, name = "test"),


# 위치 통일을 위해서 <int:id>는 delete 앞으로
