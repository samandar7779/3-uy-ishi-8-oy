from django.urls import path
from .views import ConstructionCompanyApiView, BuildingApiView, CommentApiView

urlpatterns = [
    path('company/', ConstructionCompanyApiView.as_view()),
    path('company/<int:pk>', ConstructionCompanyApiView.as_view()),
    path('building/<int:pk>', BuildingApiView.as_view()),
    path('building/', BuildingApiView.as_view()),
    path('comment/<int:pk>', CommentApiView.as_view()),
    path('comment/', CommentApiView.as_view()),
]
