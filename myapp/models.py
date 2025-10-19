from django.db import models

class Organization(models.Model):
    name = models.CharField(
        verbose_name='Наименование',
        max_length=255,
        unique=True,
        help_text='Полное наименование организации'
    )
    address = models.TextField(
        verbose_name='Адрес',
        help_text='Юридический адрес организации'
    )

    def __str__(self):
        return self.name 


class Individual(models.Model):
    last_name = models.CharField(
        verbose_name='Фамилия',
        max_length=100,
    )
    first_name = models.CharField(
        verbose_name='Имя',
        max_length=100,
    )
    middle_name = models.CharField(
        verbose_name='Отчество',
        max_length=100,
        blank=True, 
        null=True,
    )
    passport_series = models.CharField(
        verbose_name='Серия паспорта',
        max_length=4,
    )
    passport_number = models.CharField(
        verbose_name='Номер паспорта',
        max_length=6,
    )
    issued_by = models.TextField(
        verbose_name='Кем выдан',
        help_text='Орган, выдавший паспорт'
    )
    job = models.CharField(
        verbose_name='Должность',
        max_length=100
    ) 
    
    def __str__(self):
        return f"{self.last_name} {self.first_name} {self.middle_name or ''}".strip()


class Product(models.Model):
    name = models.CharField(
        verbose_name='Наименование',
        max_length=255,
        unique=True,
    )

    def __str__(self):
        return self.name 

class Proxy(models.Model):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name='proxies_as_owner',
        verbose_name='Наименование организации',
        help_text='Организация, от имени которой выдана доверенность'
    )
    date_from = models.DateField(
        verbose_name='Действует с'
    )
    date_to = models.DateField(
        verbose_name='Действует по'
    )
    consumer = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name='proxies_as_consumer',
        verbose_name='Наименование потребителя'
    )
    payer = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name='proxies_as_payer',
        verbose_name='Наименование плательщика'
    )
    supplier = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name='proxies_as_supplier',
        verbose_name='Наименование поставщика'
    )
    individual = models.ForeignKey(
        Individual,
        on_delete=models.CASCADE,
        verbose_name='Физическое лицо (получатель доверенности)'
    )

    materials = models.TextField(
        verbose_name='Материальных ценностей по'
    )

    def __str__(self):
        return f"Доверенность от {self.organization.name} [{self.date_from} - {self.date_to}]"

class ProxyItem(models.Model):
    proxy = models.ForeignKey(
        Proxy,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name='Доверенность'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name='Материальная ценность'
    )
    quantity = models.PositiveIntegerField(
        verbose_name='Количество'
    )

    def __str__(self):
        return f"{self.product.name} — {self.quantity} шт."
    


class Order(models.Model):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name='orders_as_owner',
        verbose_name='Наименование организации',
    )

    division = models.CharField(
        verbose_name='Наименование структурного подразделения',
        max_length=255,
    )

    date_create = models.DateField(
        verbose_name='Дата составления'
    )
    date_from = models.DateField(
        verbose_name='Дата начала работы'
    )
    date_to = models.DateField(
        verbose_name='Дата увольнения'
    )

    individual = models.ForeignKey(
        Individual,
        on_delete=models.CASCADE,
        verbose_name='Физическое лицо'
    )
    
    reasons = models.CharField(
        verbose_name='Основание прекращения (расторжения) трудового договора (увольнения)',
        max_length=255,
    )

    doc_reasons = models.CharField(
        verbose_name='Основание (документ, номер, дата)',
        max_length=255,
    )

    def __str__(self):
        return f"Приказ об увольнении от {self.organization.name} [{self.date_create}]"