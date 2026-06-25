from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView
from .swagger_settings import urlpatterns as urls_swagger
from . import views
from django.urls import path


router = DefaultRouter()
router.register("news", viewset=views.NewsViewSet, basename="news")
router.register("images", viewset=views.ImageViewSet, basename="images")
router.register("audios", viewset=views.AudioViewSet, basename="audios")

patterns = [
    path("login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("categories/", views.CategoryList.as_view(), name="categories_list"),
    path("subcategories/", views.SubcategoryList.as_view(), name="subcategories_list"),
    path("sources/", views.SourceList.as_view(), name="sources_list"),
    path("search/", views.SearchList.as_view(), name="search_list"),
    path("pinnednews/", views.PinnedList.as_view(), name="pinned_news"),
    path("isadmin/", views.IsAdminCheck.as_view(), name="is_admin"),
    path("staffsearch/", views.Staffsearch.as_view(), name="staff_search")
]

urlpatterns = patterns + router.urls + urls_swagger