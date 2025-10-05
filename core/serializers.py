from rest_framework import serializers
from .models import *

class BookSerializer(serializers.ModelSerializer):
        
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'inventory', 'status']

class MemberSerializer(serializers.ModelSerializer):
    
    books =BookSerializer(many = True, read_only = True, source = 'books_member')
    
    class Meta:
        model = Member
        fields = ['id', 'fullname', 'email', 'role', 'books']
        
class BorrowingRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = BorrowingRecord
        fields = ['id', 'book', 'member', 'borrow_date', 'return_date', 'status']
        read_only_fields = ['id', 'book', 'borrow_date', 'return_date', 'status']