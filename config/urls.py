from django.contrib import admin  # <-- BU QATOR QO'SHILDI
from django.urls import path
from main.views import MaqolaList, MaqolaDetail, BizHaqimizda, EskiBlog

urlpatterns = [
    path('admin/', admin.site.urls),  # <-- BU QATOR HAM QO'SHILDI
    path('', MaqolaList.as_view(), name='royxat'),
    path('<int:pk>/', MaqolaDetail.as_view(), name='detail'),
    path('about/', BizHaqimizda.as_view(), name='about'),
    path('eski-blog/', EskiBlog.as_view()),
]