from django import forms
from .models import Proxy, ProxyItem, Organization, Individual, Product, Order


class OrganizationForm(forms.ModelForm):
    class Meta:
        model = Organization
        fields = ['name', 'address']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class IndividualForm(forms.ModelForm):
    class Meta:
        model = Individual
        fields = ['last_name', 'first_name', 'middle_name', 'passport_series', 'passport_number', 'issued_by', 'job']
        widgets = {
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'middle_name': forms.TextInput(attrs={'class': 'form-control'}),
            'passport_series': forms.TextInput(attrs={'class': 'form-control'}),
            'passport_number': forms.TextInput(attrs={'class': 'form-control'}),
            'issued_by': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'job': forms.TextInput(attrs={'class': 'form-control'}),
        }


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
        }


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['organization', 'division', 'date_create', 'date_from', 'date_to', 'individual', 'reasons', 'doc_reasons']
        widgets = {
            'date_create': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'date_from': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'date_to': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'organization': forms.Select(attrs={'class': 'form-select'}),
            'division': forms.TextInput(attrs={'class': 'form-control'}),
            'individual': forms.Select(attrs={'class': 'form-select'}),
            'reasons': forms.TextInput(attrs={'class': 'form-control'}),
            'doc_reasons': forms.TextInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'organization': 'Наименование организации',
            'division': 'Наименование структурного подразделения',
            'date_create': "Дата составления",
            'date_from': 'Дата начала работы',
            'date_to': 'Дата увольнения',
            'individual': 'ФИО',
            'reasons': 'Основание прекращения (расторжения) трудового договора (увольнения)',
            'doc_reasons': 'Основание (документ, номер, дата)',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        select_fields = ['organization', 'individual']
        for field_name in select_fields:
            self.fields[field_name].empty_label = "Выберите вариант из списка"

        error_messages = {
            'organization': {'required': 'Выберите организацию из списка'},
            'date_create': {'required': 'Укажите дату составления', 'invalid': 'Некорректная дата составления'},
            'date_from': {'required': 'Укажите дату начала действия', 'invalid': 'Некорректная дата начала'},
            'date_to': {'required': 'Укажите дату окончания действия', 'invalid': 'Некорректная дата окончания'},
            'individual': {'required': 'Выберите получателя доверенности'},
            'reasons': {'required': 'Укажите основание прекращения договора'},
            'doc_reasons': {'required': 'Укажите документ, номер и дату'},
        }
        
        for field, messages in error_messages.items():
            self.fields[field].error_messages.update(messages)


class ProxyForm(forms.ModelForm):
    class Meta:
        model = Proxy
        fields = ['organization', 'date_from', 'date_to', 'consumer', 'payer', 'supplier', 'individual', 'materials']
        widgets = {
            'date_from': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'date_to': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'organization': forms.Select(attrs={'class': 'form-select'}),
            'consumer': forms.Select(attrs={'class': 'form-select'}),
            'payer': forms.Select(attrs={'class': 'form-select'}),
            'supplier': forms.Select(attrs={'class': 'form-select'}),
            'individual': forms.Select(attrs={'class': 'form-select'}),
            'materials': forms.TextInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'organization': 'Организация-доверитель',
            'date_from': 'Дата начала действия',
            'date_to': 'Дата окончания действия',
            'consumer': 'Потребитель',
            'payer': 'Плательщик',
            'supplier': 'Поставщик',
            'individual': 'Получатель доверенности',
            'materials': 'Материальных ценностей по (указать номер и дату документа)',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        select_fields = ['organization', 'consumer', 'payer', 'supplier', 'individual']
        for field_name in select_fields:
            self.fields[field_name].empty_label = "Выберите вариант из списка"

        error_messages = {
            'organization': {'required': 'Пожалуйста, выберите организацию из списка'},
            'date_from': {'required': 'Укажите корректную дату начала действия'},
            'date_to': {'required': 'Укажите корректную дату окончания действия'},
            'consumer': {'required': 'Пожалуйста, выберите потребителя из списка'},
            'payer': {'required': 'Пожалуйста, выберите плательщика из списка'},
            'supplier': {'required': 'Пожалуйста, выберите поставщика из списка'},
            'individual': {'required': 'Пожалуйста, выберите получателя доверенности из списка'},
        }
        
        for field, messages in error_messages.items():
            self.fields[field].error_messages.update(messages)


class ProxyItemForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['product'].empty_label = "Выберите вариант из списка"
        
    class Meta:
        model = ProxyItem
        fields = ['product', 'quantity']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-select'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }
        labels = {
            'product': 'Материальная ценность',
            'quantity': 'Количество',
        }
