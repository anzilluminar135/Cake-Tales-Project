from django.db import models

import uuid

# Create your models here.

class BaseClass(models.Model):

    uuid = models.UUIDField(default=uuid.uuid4,unique=True)

    active_status = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now=True)

    updated_at = models.DateTimeField(auto_now_add=True)

    class Meta :

        abstract = True

# class CategoryChoices(models.TextChoices):

#     BIRTHDAY_CAKES = 'Birthday Cakes','Birthday Cakes'

#     WEDDING_CAKES = 'Wedding Cakes', 'Wedding Cakes'

#     PLUM_CAKES = 'Plum Cakes', 'Plum Cakes'

#     MUFFINS = 'Muffins','Muffins'

class Category(BaseClass):

    name = models.CharField(max_length=30)

    class Meta :

        verbose_name = 'Categories'

        verbose_name_plural = 'Categories'

    def __str__(self):

        return self.name    


# class  FlavourChoices(models.TextChoices) :

#     VANILA = 'Vanila','Vanila'

#     BLACK_FOREST = 'Black Forest','Black Forest' 

#     WHITE_FOREST = 'White Forest','White Forest' 

#     RED_VELVET = 'Red Velvet','Red Velvet'

class Flavour(BaseClass):

    name = models.CharField(max_length=30)

    class Meta :

        verbose_name = 'Flavours'

        verbose_name_plural = 'Flavours'

    def __str__(self):

        return self.name    


# class WeightChoices(models.TextChoices):

#     ONE_KG = '1 kg', '1kg'

#     TWO_KG = '2 kg', '2kg'

#     FIVE_KG = '5 kg','5kg'

class Weight(BaseClass):

    name = models.CharField(max_length=30)

    class Meta :

        verbose_name = 'Weights'

        verbose_name_plural = 'Weights'

    def __str__(self):

        return self.name    

# class ShapeChoices(models.TextChoices):

#     RECTANGLE = 'Rectangle','Rectangle'

#     ROUND = 'Round', 'Round'

#     HEART = 'Heart', 'Heart'    

class Shape(BaseClass):

    name = models.CharField(max_length=30)

    class Meta :

        verbose_name = 'Shapes'

        verbose_name_plural = 'Shapes'

    def __str__(self):

        return self.name    

class Cake(BaseClass):

    '''
    name

    description

    photo

    category

    flavour

    weight

    shape

    egg_added

    is_available 

    price

    '''


    name = models.CharField(max_length=30)

    description = models.TextField()

    photo = models.ImageField(upload_to='cakes-images')

    category = models.ForeignKey('Category',on_delete=models.CASCADE)

    flavour = models.ForeignKey('Flavour',on_delete=models.CASCADE)

    weight = models.ForeignKey('Weight',on_delete=models.CASCADE)

    shape = models.ForeignKey('Shape',on_delete=models.CASCADE)

    egg_added = models.BooleanField(default=False)

    is_available = models.BooleanField(default=True)

    price = models.FloatField()


    class Meta :

        verbose_name = 'Cakes'

        verbose_name_plural = 'Cakes'

    def __str__(self):

        return self.name    
