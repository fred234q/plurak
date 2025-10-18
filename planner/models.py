from django.db import models

# Create your models here.
class Order(models.Model):
    id = models.IntegerField(max_length=8, primary_key=True)
    amount = models.IntegerField(max_length=6)
    material = models.ForeignKey("Material", related_name="orders", on_delete=models.CASCADE)
    # production_code = something something calculations at top
    # mht = maybe
    # filler = maybe later
    # carton_maker = maybe later

    def __str__(self):
        return id

class Material(models.Model):
    id = models.IntegerField(max_length=6, primary_key=True)
    recipe = models.ForeignKey("Recipe", related_name="materials", on_delete=models.CASCADE)
    tub = models.ForeignKey("Tub", related_name="materials", on_delete=models.CASCADE)
    lid = models.ForeignKey("Lid", related_name="materials", on_delete=models.CASCADE)
    foil = models.ForeignKey("Foil", related_name="materials", on_delete=models.CASCADE)
    size = models.IntegerField(max_length=2)

class Recipe(models.Model):
    id = models.IntegerField(max_length=3, primary_key=True)
    name = models.CharField(max_length=50)

    def __str__(self):
        return id

class Tub(models.Model):
    id = models.IntegerField(max_length=7, primary_key=True)
    size = models.IntegerField(max_length=4)
    name = models.CharField(max_length=50)
    box_size = models.IntegerField(max_length=4)

    def __str__(self):
        return id

class Lid(models.Model):
    id = models.IntegerField(max_length=7, primary_key=True)
    name = models.CharField(max_length=50)
    box_size = models.IntegerField(max_length=4) # Edit default to Superfos?

    def __str__(self):
        return id

class Foil(models.Model):
    id = models.IntegerField(max_length=7, primary_key=True)
    name = models.CharField(max_length=50)
    box_size = models.IntegerField(max_length=4) # Set default?

    def __str__(self):
        return id