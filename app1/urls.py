from django.urls import path
from .views import RegisterationForm,alldata,Errorgatdata
urlpatterns = [
    path('getallemp',RegisterationForm.as_view()),
    path('fbvall',alldata),
    path('csrf', Errorgatdata.as_view())
]