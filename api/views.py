from rest_framework import viewsets, generics, permissions, pagination, response, views
from django.db.models import Q
from .models import Category, News, Image, Audio, Subcategory, Source
from .serializers import NewsSerializer, CategorySerializer, ImageSerializer, AudioSerializer, SubcategorySerializer, SourceSerializer, StaffSearchSerializer
from .utils import filter_data, filter_for_staff

class Pagination(pagination.PageNumberPagination):
    page_size = 11
    page_size_query_param = 'limit'
    page_query_param = 'page'
    max_page_size = 24



class BiggerPagination(pagination.PageNumberPagination):
    page_size = 24


class NewsViewSet(viewsets.ModelViewSet):
    serializer_class = NewsSerializer
    permission_classes = [permissions.IsAdminUser]
    pagination_class = Pagination

    def get_queryset(self):
        return filter_data(self.request, News.objects.all())

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return super().get_permissions()
    
    def paginate_queryset(self, queryset):
        user = self.request.user

        # если запрос делат админ то вренуть весь список без пагинации
        if user.is_staff or user.is_superuser:
            return None
        
        return super().paginate_queryset(queryset)


    def retrieve(self, request, *args, **kwargs):
        news = self.get_object()
        news.views = news.views + 1
        news.save()
        serializer = self.get_serializer(news)
        return response.Response(serializer.data)
    
    
class CategoryList(generics.ListAPIView):
    queryset = Category.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = CategorySerializer


class SubcategoryList(generics.ListAPIView):
    queryset = Subcategory.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = SubcategorySerializer


class SourceList(generics.ListAPIView):
    queryset = Source.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = SourceSerializer


class ImageViewSet(viewsets.ModelViewSet):
    queryset = Image.objects.all()
    serializer_class = ImageSerializer
    permission_classes = [permissions.IsAdminUser]
    pagination_class = Pagination


class PinnedList(generics.ListAPIView): 
    serializer_class = NewsSerializer
    permission_classes = [permissions.AllowAny]
     
    def get_queryset(self):
        return News.objects.filter(isPinned=True)


class AudioViewSet(viewsets.ModelViewSet):
    queryset = Audio.objects.all()
    serializer_class = AudioSerializer
    permission_classes = [permissions.IsAdminUser]
    pagination_class = Pagination


class SearchList(generics.ListAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = NewsSerializer # SearchResultSerializer
    pagination_class = Pagination
    
    def get_queryset(self):
        # fields = ["title", "short_title", "desc", "content", "views","preview", "created_at"]
        searchBy = self.request.query_params.get("searchBy", "")
        news_queryset = News.objects.filter(Q(title__icontains=searchBy) | Q(desc__icontains=searchBy)) #.values(*fields)
        # article_queryset = Article.objects.filter(Q(title__icontains=searchBy) | Q(desc__icontains=searchBy)).values(*fields)
        # album_queryset = Album.objects.filter(Q(title__icontains=searchBy) | Q(desc__icontains=searchBy)).values(*fields)
        # queryset = news_queryset.union(article_queryset, album_queryset)
        queryset = news_queryset
        queryset.order_by("-created_at")

        return queryset
    

class IsAdminCheck(views.APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        return response.Response({"message": "Allow"})
    

class Staffsearch(generics.ListAPIView):
    permission_classes = [permissions.IsAdminUser]
    serializer_class = StaffSearchSerializer
    pagination_class = Pagination

    def get_queryset(self):
        news_queryset = News.objects.all()
        images_queryset = Image.objects.all()
        audios_queryset = Audio.objects.all()
        data = filter_for_staff(
            self.request,
            news_queryset=news_queryset,
            images_queryset=images_queryset,
            audios_queryset=audios_queryset,
        )
        return data