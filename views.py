from django.shortcuts import render, get_object_or_404
from django.db.models import Sum
from .models import Uniforme, Categorie
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

@login_required
def dashboard(request):
    total_articles = Uniforme.objects.aggregate(total=Sum('quantite'))['total'] or 0
    total_references = Uniforme.objects.count()
    alertes_stock = Uniforme.objects.filter(quantite__lt=5).select_related('categorie').order_by('quantite')
    
    context = {
        'total_articles': total_articles,
        'total_references': total_references,
        'alertes_stock': alertes_stock,
    }
    return render(request, 'inventory/dashboard.html', context)

@login_required
def stock_list(request):
    uniformes = Uniforme.objects.all().select_related('categorie').order_by('categorie__libelle', 'type_tenue')
    context = {
        'uniformes': uniformes,
    }
    return render(request, 'inventory/stock_list.html', context)

@login_required
def product_detail(request, pk):
    uniforme = get_object_or_404(Uniforme, pk=pk)
    context = {
        'uniforme': uniforme,
    }
    return render(request, 'inventory/product_detail.html', context)

class UniformeCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Uniforme
    fields = ['type_tenue', 'taille', 'couleur', 'quantite', 'categorie']
    template_name = 'inventory/uniforme_form.html'
    success_url = reverse_lazy('inventory:stock_list')
    
    def test_func(self):
        return self.request.user.is_staff

class UniformeUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Uniforme
    fields = ['type_tenue', 'taille', 'couleur', 'quantite', 'categorie']
    template_name = 'inventory/uniforme_form.html'
    success_url = reverse_lazy('inventory:stock_list')
    
    def test_func(self):
        return self.request.user.is_staff

class UniformeDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Uniforme
    template_name = 'inventory/uniforme_confirm_delete.html'
    success_url = reverse_lazy('inventory:stock_list')
    
    def test_func(self):
        return self.request.user.is_staff

from django.shortcuts import redirect

@login_required
def increment_stock(request, pk):
    if request.method == "POST":
        uniforme = get_object_or_404(Uniforme, pk=pk)
        uniforme.quantite += 1
        uniforme.save()
    return redirect('inventory:product_detail', pk=pk)

@login_required
def decrement_stock(request, pk):
    if request.method == "POST":
        uniforme = get_object_or_404(Uniforme, pk=pk)
        if uniforme.quantite > 0:
            uniforme.quantite -= 1
            uniforme.save()
    return redirect('inventory:product_detail', pk=pk)
