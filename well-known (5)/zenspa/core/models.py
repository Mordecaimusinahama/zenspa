from django.db import models

class CompanyInfo(models.Model):
    name = models.CharField(max_length=200, default="Mwedzi")
    address = models.TextField(default="Harare, Zimbabwe")
    phone = models.CharField(max_length=20, default="+263786907732")
    business_hours = models.CharField(max_length=100, default="24/7 Digital Support")
    email = models.EmailField(default="hello@mwedzi.co.zw")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Company Info"