from django.views.generic import ListView, DetailView, TemplateView, RedirectView
from .models import Maqola

# 2.1 va 2.5, 2.6 topshiriqlar uchun ListView
class MaqolaList(ListView):
    model = Maqola
    template_name = 'royxat.html'
    context_object_name = 'maqolalar'

    # 2.5 get_context_data() orqali qo'shimcha ma'lumot yuborish
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['jami'] = Maqola.objects.count()
        context['sarlavha'] = 'Barcha Maqolalar'
        return context

    # 2.6 get_queryset() orqali faqat chop etilganlarini eng yangisidan boshlab chiqarish
    def get_queryset(self):
        return Maqola.objects.filter(chop_etilgan=True).order_by('-sana')


# 2.2 topshiriq uchun DetailView
class MaqolaDetail(DetailView):
    model = Maqola
    template_name = 'detail.html'
    context_object_name = 'maqola'


# 2.3 topshiriq uchun TemplateView
class BizHaqimizda(TemplateView):
    template_name = 'about.html'


# 2.4 topshiriq uchun RedirectView
class EskiBlog(RedirectView):
    pattern_name = 'royxat'