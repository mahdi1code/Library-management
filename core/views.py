from django.shortcuts import render, HttpResponse, get_object_or_404
from django.utils import timezone
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework  import status
from .models import *
from .serializers import * 

# Create your views here.

class BookViewset(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    
    @action(detail = True, methods = ['post', 'get'])
    def borrow(self, request, pk):
        book = get_object_or_404(Book, pk = pk)
        if book.status == 'intrust':
            return Response({'error': 'This book is already borrowed'}, status = status.HTTP_400_BAD_REQUEST)
        
        member_id = request.query_params.get('member')
        member = get_object_or_404(Member, pk = member_id)
        
        if not member_id:
            return Response({'error': 'member is required'}, status = status.HTTP_400_BAD_REQUEST)
        
        borrowed_count =BorrowingRecord.objects.filter(member = member, status = 'onloan').count()
        if borrowed_count >= 3:
            return Response({'error': 'The maximum number of books you can borrow is 3 books.'}, status = status.HTTP_400_BAD_REQUEST)
        
        borrowingRecord = BorrowingRecord.objects.create(
            book = book,
            member_id = member_id,
            borrow_date = timezone.now(),
            status = 'onloan'
            )
        
        book.status = 'intrust'
        book.member = member
        book.save()
        serializer = BorrowingRecordSerializer(borrowingRecord)
        return Response(serializer.data, status = status.HTTP_201_CREATED)
    
    @action(detail = True, methods = ['post', 'get'])
    def return_book(self, request, pk):
        book = get_object_or_404(Book, pk = pk)
        
        if book.status == 'isavailable':
            return Response({'error': 'This book is not borrowed'}, status = status.HTTP_400_BAD_REQUEST)
        
        member_id = request.query_params.get('member')
        
        if not member_id:
            return Response({'erro': 'member is required'}, status = status.HTTP_400_BAD_REQUEST)
        
        Trust_number = BorrowingRecord.objects.filter(
            book = book,
            member_id = member_id,
            status = 'onloan'
        ).last()
        
        if not Trust_number:
            return Response({'erro': 'This member has not borrowed this book'}, status = status.HTTP_400_BAD_REQUEST)
        
        Trust_number.status = 'returned'
        Trust_number.return_date = timezone.now()
        Trust_number.save()
        
        book.status = 'isavailable'
        book.member = None
        book.save()
        
        serializer = BorrowingRecordSerializer(Trust_number)
        return Response(serializer.data, status = status.HTTP_200_OK)
        
class MemberViewset(ModelViewSet):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer
    
    
        
        
    
    

