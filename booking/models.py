from django.db import models

class Service(models.Model):
    service_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100, unique=True, verbose_name="Название услуги")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена услуги")
    time = models.IntegerField(verbose_name="Время оказания услуги" , help_text="Время услуги в минутах")

    def __str__(self):
        return f'{self.title} {self.price} {self.time}'

class Box(models.Model):
    box_id = models.AutoField(primary_key=True)
    number = models.IntegerField(help_text="Номер бокса")

    TYPE_CHOICES = [
        ('car', 'Легковой'),
        ('truck', 'Грузовой')
    ]

    type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='car', blank=True, verbose_name="Тип Бокса")
    def __str__(self):
        return f'{self.number} {self.type}'

class Order(models.Model):
    order_id = models.AutoField(primary_key=True)
    datetime = models.DateTimeField(verbose_name="Дата/Время")
    service = models.ForeignKey(Service, on_delete=models.CASCADE, verbose_name="Услуга")
    box = models.ForeignKey(Box, on_delete=models.CASCADE, verbose_name="Бокс")
    name_client = models.CharField(max_length=100, verbose_name="Имя клиента")
    phone = models.CharField(max_length=20, verbose_name="Номер телефона клиента")

    def __str__(self):
        return f'{self.name_client} {self.phone} {self.datetime} {self.box} {self.service}'