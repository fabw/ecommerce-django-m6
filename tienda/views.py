from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import TemplateView
from .forms import RegistroUsuarioForm


class InicioView(TemplateView):
    template_name = 'inicio.html'


class ProductosView(LoginRequiredMixin, TemplateView):
    template_name = 'productos.html'


class AdminPanelView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = 'admin_panel.html'
    raise_exception = True

    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser


def registro(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)

        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('productos')
    else:
        form = RegistroUsuarioForm()

    return render(request, 'registro.html', {
        'form': form
    })