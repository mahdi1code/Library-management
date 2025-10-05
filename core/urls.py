from django.urls import path
from rest_framework_nested import routers
from . import views

router = routers.DefaultRouter()
router.register('books', views.BookViewset, basename = 'books')
router.register('members', views.MemberViewset, basename = 'members')



urlpatterns = router.urls 
