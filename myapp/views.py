from django.urls import reverse_lazy
from django.views.generic import (
    TemplateView, ListView, CreateView, UpdateView, DeleteView, DetailView
)
from django.forms import inlineformset_factory

from .models import Organization, Individual, Product, Proxy, ProxyItem, Order
from .forms import (
    OrganizationForm, IndividualForm, ProductForm,
    ProxyForm, ProxyItemForm, OrderForm
)

# ---------------- INDEX ----------------
class IndexView(TemplateView):
    template_name = "docs/base.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


# ---------------- ORGANIZATION ----------------
class OrganizationListView(ListView):
    model = Organization
    template_name = "docs/lists/organization_list.html"
    context_object_name = "organizations"


class OrganizationCreateView(CreateView):
    model = Organization
    form_class = OrganizationForm
    template_name = "docs/form.html"
    success_url = reverse_lazy("organization_list")
    extra_context = {"title": "Добавить организацию"}


class OrganizationUpdateView(UpdateView):
    model = Organization
    form_class = OrganizationForm
    template_name = "docs/form.html"
    success_url = reverse_lazy("organization_list")
    extra_context = {"title": "Редактировать организацию"}


class OrganizationDeleteView(DeleteView):
    model = Organization
    template_name = "docs/forms/confirm_delete.html"
    success_url = reverse_lazy("organization_list")
    extra_context = {
        "title": "Удалить организацию",
        "textname": "организацию",
        "back_url": "organization_list",
    }


# ---------------- INDIVIDUAL ----------------
class IndividualListView(ListView):
    model = Individual
    template_name = "docs/lists/individual_list.html"
    context_object_name = "individuals"


class IndividualCreateView(CreateView):
    model = Individual
    form_class = IndividualForm
    template_name = "docs/form.html"
    success_url = reverse_lazy("individual_list")
    extra_context = {"title": "Добавить физическое лицо"}


class IndividualUpdateView(UpdateView):
    model = Individual
    form_class = IndividualForm
    template_name = "docs/form.html"
    success_url = reverse_lazy("individual_list")
    extra_context = {"title": "Редактировать физическое лицо"}


class IndividualDeleteView(DeleteView):
    model = Individual
    template_name = "docs/forms/confirm_delete.html"
    success_url = reverse_lazy("individual_list")
    extra_context = {
        "title": "Удалить физическое лицо",
        "textname": "физическое лицо",
        "back_url": "individual_list",
    }


# ---------------- PRODUCT ----------------
class ProductListView(ListView):
    model = Product
    template_name = "docs/lists/product_list.html"
    context_object_name = "products"


class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = "docs/form.html"
    success_url = reverse_lazy("product_list")
    extra_context = {"title": "Добавить товар"}


class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = "docs/form.html"
    success_url = reverse_lazy("product_list")
    extra_context = {"title": "Редактировать товар"}


class ProductDeleteView(DeleteView):
    model = Product
    template_name = "docs/forms/confirm_delete.html"
    success_url = reverse_lazy("product_list")
    extra_context = {
        "title": "Удалить товар",
        "textname": "товар",
        "back_url": "product_list",
    }


# ---------------- PROXY ----------------
ProxyItemFormSet = inlineformset_factory(
    Proxy, ProxyItem, form=ProxyItemForm, extra=1, can_delete=True
)

class ProxyListView(ListView):
    model = Proxy
    template_name = "docs/lists/proxy_list.html"
    context_object_name = "proxies"


class ProxyCreateView(CreateView):
    model = Proxy
    form_class = ProxyForm
    template_name = "docs/forms/proxy_form.html"
    success_url = reverse_lazy("proxy_list")
    extra_context = {"title": "Добавить доверенность"}

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        data["formset"] = ProxyItemFormSet(self.request.POST or None)
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        formset = context["formset"]
        if formset.is_valid():
            self.object = form.save()
            formset.instance = self.object
            formset.save()
            return super().form_valid(form)
        return self.render_to_response(self.get_context_data(form=form))


class ProxyUpdateView(UpdateView):
    model = Proxy
    form_class = ProxyForm
    template_name = "docs/forms/proxy_form.html"
    success_url = reverse_lazy("proxy_list")
    extra_context = {"title": "Редактировать доверенность"}

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        data["formset"] = ProxyItemFormSet(
            self.request.POST or None, instance=self.object
        )
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        formset = context["formset"]
        if formset.is_valid():
            self.object = form.save()
            formset.save()
            return super().form_valid(form)
        return self.render_to_response(self.get_context_data(form=form))


class ProxyDeleteView(DeleteView):
    model = Proxy
    template_name = "docs/forms/confirm_delete.html"
    success_url = reverse_lazy("proxy_list")
    extra_context = {
        "title": "Удалить доверенность",
        "textname": 'документ "Доверенность"',
        "back_url": "proxy_list",
    }


class ProxyPrintView(DetailView):
    model = Proxy
    template_name = "docs/lists/proxy-print.html"
    context_object_name = "proxy"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["individual"] = self.object.individual
        return context


# ---------------- ORDER ----------------
class OrderListView(ListView):
    model = Order
    template_name = "docs/lists/order_list.html"
    context_object_name = "orders"


class OrderCreateView(CreateView):
    model = Order
    form_class = OrderForm
    template_name = "docs/forms/order_form.html"
    success_url = reverse_lazy("order_list")
    extra_context = {"title": "Добавить приказ об увольнении"}


class OrderUpdateView(UpdateView):
    model = Order
    form_class = OrderForm
    template_name = "docs/forms/order_form.html"
    success_url = reverse_lazy("order_list")
    extra_context = {"title": "Редактировать приказ об увольнении"}


class OrderDeleteView(DeleteView):
    model = Order
    template_name = "docs/forms/confirm_delete.html"
    success_url = reverse_lazy("order_list")
    extra_context = {
        "title": "Удалить приказ об увольнении",
        "textname": 'документ "Приказ об увольнении (расторжении) трудового договора"',
        "back_url": "order_list",
    }


class OrderPrintView(DetailView):
    model = Order
    template_name = "docs/lists/order-print.html"
    context_object_name = "order"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["individual"] = self.object.individual
        return context
