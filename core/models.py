from django.db import models
from datetime import timedelta
from django.utils import timezone

# Create your models here.

class Book(models.Model):
    
    STATUS_CHOICES = [
        ('intrust', 'به امانت گرفته شده'),
        ('isavailable', 'موجود هست')
    ]
    
    title = models.CharField(max_length = 255)
    author = models.CharField(max_length = 255)
    inventory = models.IntegerField()
    member = models.ForeignKey('Member', on_delete = models.CASCADE, null = True, blank = True, related_name = 'books_member')
    status = models.CharField(max_length = 40, choices = STATUS_CHOICES, default = 'isavailable')
    
    def __str__(self) -> str:
        return self.title
    
    
class Member(models.Model):
    
    ROLE_CHOICES = [
       ('student', 'دانشجو'),
       ('teacher', 'استاد'),
       ('public', 'عموم')
    ]
    
    fullname = models.CharField(max_length = 255)
    email = models.EmailField(unique = True, default = 'mahdi@gmail.com')
    role = models.CharField(max_length = 40, choices = ROLE_CHOICES, default = 'student')
    
    def __str__(self) -> str:
        return self.fullname
    
def to_weels_later():
    return timezone.now() + timedelta(days = 14)
 
class BorrowingRecord(models.Model):
    
    STATUS_CHOICES = [
        ('onloan', 'امانت داده شده'),
        ('returned', 'برگشت داده شده')
    ]
    
    book = models.ForeignKey(Book, on_delete = models.CASCADE, related_name = 'Borrowed_books')
    member = models.ForeignKey(Member, on_delete = models.CASCADE, related_name = 'Borrowed_member')
    borrow_date = models.DateTimeField(default = timezone.now)
    return_date = models.DateTimeField(default = to_weels_later)
    status = models.CharField(max_length = 40, choices = STATUS_CHOICES, default = 'onloan')
    

    