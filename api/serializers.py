from rest_framework import serializers
from .models import Category, Subcategory, News, Image, Audio, Source
from .utils import save_image, save_preview


class SubcategorySerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Subcategory
        fields = ["id", "title", "title_uz", "category", "slug"]


class CategorySerializer(serializers.ModelSerializer):
    subcategories = SubcategorySerializer(many=True)

    class Meta:
        model = Category
        fields = ["id", "title", "title_uz", "slug", "subcategories"]


class SourceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Source
        fields = ["id", "title", "image"]


class NewsSerializer(serializers.ModelSerializer):
    category = serializers.StringRelatedField(read_only=True)
    category_choose = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source="category",
        write_only=True
    )
    category_uz = serializers.SerializerMethodField(method_name="get_category_uz")
    categery_slug = serializers.SerializerMethodField(method_name="get_categery_slug")

    subcategory = serializers.StringRelatedField(read_only=True)
    subcategory_choose = serializers.PrimaryKeyRelatedField(
        queryset=Subcategory.objects.all(),
        source="subcategory",
        write_only=True,
        required=False
    )
    subcategory_slug = serializers.SerializerMethodField(method_name="get_subcategory_slug")

    source = SourceSerializer(read_only=True)
    source_choose = serializers.PrimaryKeyRelatedField(
        queryset=Source.objects.all(),
        source="source",
        write_only=True,
        required=False,
        allow_null=True
    )

    def create(self, validated_data):
        input_image_first = validated_data.pop("main_image")
        input_image_second = validated_data.pop("second_image", None)
        input_image_third = validated_data.pop("third_image", None)

        preview = save_preview(input_image_first)
        main_image = save_image(input_image_first)
        validated_data.update({ "preview": preview })
        validated_data.update({ "main_image": main_image })

        if input_image_second is not None: 
            second_image = save_image(input_image_second)
            validated_data.update({ "second_image": second_image })

        if input_image_third is not None:  
            third_image = save_image(input_image_third)
            validated_data.update({ "third_image": third_image })

        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        input_image_first = validated_data.pop("main_image", None)
        input_image_second = validated_data.pop("second_image", None)
        input_image_third = validated_data.pop("third_image", None)

        if input_image_first is not None:
            preview = save_preview(input_image_first)
            validated_data.update({ "preview": preview })
            main_image = save_image(input_image_first)
            validated_data.update({ "main_image": main_image })

        if input_image_second is not None: 
            second_image = save_image(input_image_second)
            validated_data.update({ "second_image": second_image })

        if input_image_third is not None:  
            third_image = save_image(input_image_third)
            validated_data.update({ "third_image": third_image })

        return super().update(instance, validated_data)


    def get_category_uz(self, obj):
        return obj.category.title_uz or None
    
    def get_categery_slug(self, obj):
        return obj.category.slug
    
    def get_subcategory_slug(self, obj):
        if obj.subcategory is not None:
            return obj.subcategory.slug
        return None

    class Meta:
        model = News
        fields = ["id", "title", "title_uz", "short_title", "short_title_uz", "category", "categery_slug", "category_uz", "subcategory", "subcategory_slug", "source", "source_link", "source_choose", "desc", "desc_uz", "content", "content_uz", "views", "preview", "main_image", "second_image", "third_image", "created_at", "category_choose", "subcategory_choose", "video", "isPinned"]
        read_only_fields = ["views", "created_at", "categery_slug", "category_uz", "subcategory_slug", "preview", "soruce"]


class ImageSerializer(serializers.ModelSerializer):
    
    def create(self, validated_data):
        input_image = validated_data.pop("image")
        file = save_image(input_image=input_image)
        validated_data.update({"image": file})

        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        input_image = validated_data.pop("preview", None)
        
        if input_image is not None:
            file = save_image(input_image)
            validated_data.update({ "preview": file })

        return super().update(instance, validated_data)

    class Meta:
        model = Image
        fields = ["id", "title", "image", "created_at"]
        read_only_fields = ["created_at"]


class AudioSerializer(serializers.ModelSerializer):

    class Meta:
        model = Audio
        fields = ["id", "title", "audio", "created_at"]
        read_only_fields = ["created_at"]


class StaffSearchSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    image = serializers.ImageField(allow_null=True)
    audio = serializers.FileField(allow_null=True)
    created_at = serializers.DateTimeField()
    type = serializers.CharField()