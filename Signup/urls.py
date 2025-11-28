from django.urls import path
from .views import SignList, SignDetail

urlpatterns = [
    path("",SignList.as_view() ),
    path("<int:pk>/", SignDetail.as_view())
]