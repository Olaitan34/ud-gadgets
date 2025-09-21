from rest_framework import serializers
from .models import Category, Product, ProductImage


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'alt_text']


class CategorySerializer(serializers.ModelSerializer):
    products_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'products_count', 'created_at', 'updated_at']

    def get_products_count(self, obj):
        return obj.products.filter(active=True).count()


class ProductListSerializer(serializers.ModelSerializer):
    category = serializers.StringRelatedField()
    thumbnail = serializers.SerializerMethodField()
    formatted_price = serializers.ReadOnlyField()
    in_stock = serializers.ReadOnlyField()

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'slug', 'sku', 'category', 'price_ngn', 
            'currency', 'formatted_price', 'stock', 'in_stock', 
            'thumbnail', 'active', 'created_at'
        ]

    def get_thumbnail(self, obj):
        request = self.context.get('request')
        if obj.thumbnail and request:
            return request.build_absolute_uri(obj.thumbnail)
        return None


class ProductDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)
    formatted_price = serializers.ReadOnlyField()
    in_stock = serializers.ReadOnlyField()

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'slug', 'sku', 'description', 'price_ngn', 
            'currency', 'formatted_price', 'stock', 'in_stock', 
            'active', 'category', 'images', 'created_at', 'updated_at'
        ]


class ProductCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            'name', 'slug', 'sku', 'description', 'price_ngn', 
            'currency', 'stock', 'active', 'category'
        ]
        extra_kwargs = {
            'slug': {'required': False}
        }

    def validate_price_ngn(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than zero.")
        return value

    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("Stock cannot be negative.")
        return value