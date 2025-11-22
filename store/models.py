from django.db import models

# Create your models here.
class Product(models.Model):
    
    productid = models.IntegerField(
        db_column="ProductID",
        primary_key=True
    )

    name =models.CharField(
        db_column="Name",
        max_length=50
    )

    productnumber= models.CharField(
        db_column="ProductNumber",
        max_length=50
    )

    productweight = models.CharField(
        db_column="Weight",
        max_length=50
    )

    class Meta:
        managed = False
        db_table = "[SalesLT].[Product]"

    
    def __str__(self):
        return f"{self.name} ({self.productnumber})"

