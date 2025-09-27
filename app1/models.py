from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
from random import randint

class shortenedURL(models.Model):
    ID = models.CharField(max_length=9 , primary_key=True)
    Owner = models.ForeignKey(User,on_delete=models.CASCADE,default=None)
    URL = models.CharField(max_length=200 , blank=False)
    
    @staticmethod
    def generateNewID()-> str:
        newID = ""
        sizeID = settings.LENGTH_ID
        while True:
            while len(newID) < sizeID:
                if randint(0,1): #If it generates 1 is ALPHABET 
                    num = randint(0,25)
                    charToAdd = chr(ord("a") + num)
                else: #Else is number
                    charToAdd = str(randint(0,9))
                newID+= charToAdd
            if not shortenedURL.objects.filter(ID=newID).exists():
                break
        return newID
    
    def __str__(self):
        return f"{self.Owner} ({self.ID}) -> {self.URL}" 
    
    def save(self, *args, **kwargs):
        if not self.ID:
            self.ID = self.generateNewID()
        
        super().save(*args, **kwargs)
