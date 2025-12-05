from django.contrib.auth.models import BaseUserManager
from django.core.exceptions import ValidationError
import re


class CustomUserManager(BaseUserManager):
    
    
    def _validate_phone_number(self, phone_number, is_superuser=False):
       
        if is_superuser and not phone_number:
            raise ValidationError('Номер телефона обязателен для суперпользователя')
        
        if phone_number:
            
            clean_phone = re.sub(r'[\s\-()]+', '', phone_number)
            
            
            if not re.match(r'^\+?\d{10,15}$', clean_phone):
                raise ValidationError(
                    'Номер телефона должен содержать от 10 до 15 цифр. '
                    'Допустимые форматы: +996000000000 или 0000000000'
                )
    
    def create_user(self, email, password=None, phone_number=None, **extra_fields):
        
        if not email:
            raise ValueError('Email поле является обязательным')
        

        self._validate_phone_number(phone_number, is_superuser=False)
        
        email = self.normalize_email(email)
        user = self.model(email=email, phone_number=phone_number, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, password=None, phone_number=None, **extra_fields):
      
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Суперпользователь должен иметь is_staff=True')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Суперпользователь должен иметь is_superuser=True')
        
       
        self._validate_phone_number(phone_number, is_superuser=True)
        
        return self.create_user(email, password, phone_number, **extra_fields)
