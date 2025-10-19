from django.urls import path
from . import views


urlpatterns = [
    # ------------------------- Главная ---------------------------
    path("", views.IndexView.as_view(), name="index"),

    # ------------------------- Организации ---------------------------
    path("organizations/add/", views.OrganizationCreateView.as_view(), name="organization_add"),
    path("organizations/<int:pk>/edit/", views.OrganizationUpdateView.as_view(), name="organization_edit"),
    path("organizations/<int:pk>/delete/", views.OrganizationDeleteView.as_view(), name="organization_delete"),
    path("organizations/", views.OrganizationListView.as_view(), name="organization_list"),

    # ------------------------- Физические лица ---------------------------
    path("individuals/add/", views.IndividualCreateView.as_view(), name="individual_add"),
    path("individuals/<int:pk>/edit/", views.IndividualUpdateView.as_view(), name="individual_edit"),
    path("individual/<int:pk>/delete/", views.IndividualDeleteView.as_view(), name="individual_delete"),
    path("individuals/", views.IndividualListView.as_view(), name="individual_list"),

    # ------------------- Товары ----------------------------------------
    path("products/add/", views.ProductCreateView.as_view(), name="product_add"),
    path("products/<int:pk>/edit/", views.ProductUpdateView.as_view(), name="product_edit"),
    path("product/<int:pk>/delete/", views.ProductDeleteView.as_view(), name="product_delete"),
    path("products/", views.ProductListView.as_view(), name="product_list"),

    # ------------------- Доверенности ---------------------------
    path("proxies/add/", views.ProxyCreateView.as_view(), name="proxy_add"),
    path("proxies/<int:pk>/print/", views.ProxyPrintView.as_view(), name="proxy_print"),
    path("proxies/<int:pk>/edit/", views.ProxyUpdateView.as_view(), name="proxy_edit"),
    path("proxies/<int:pk>/delete/", views.ProxyDeleteView.as_view(), name="proxy_delete"),
    path("proxies/", views.ProxyListView.as_view(), name="proxy_list"),

    # ------------------- Приказы об увольнении ---------------------------
    path("orders/add/", views.OrderCreateView.as_view(), name="order_add"),
    path("orders/<int:pk>/print/", views.OrderPrintView.as_view(), name="order_print"),
    path("orders/<int:pk>/edit/", views.OrderUpdateView.as_view(), name="order_edit"),
    path("orders/<int:pk>/delete/", views.OrderDeleteView.as_view(), name="order_delete"),
    path("orders/", views.OrderListView.as_view(), name="order_list"),
]
