from rest_framework import serializers
from market_app.models import Market, Seller, Product


class MarketSerializer(serializers.ModelSerializer):

    sellers = serializers.HyperlinkedRelatedField(
        many=True, read_only=True, view_name="seller-detail")

    class Meta:
        model = Market
        fields = ['id', 'name', 'location',
                  'description', 'net_worth', 'sellers']

    def validate_name(self, value):
        errors = []

        if 'X' in value:
            errors.append("No X in Location")
        if 'Y' in value:
            errors.append("No Y in Location")

        if errors:
            raise serializers.ValidationError(errors)
        return value


class MarketHyperlinkedSerializer(MarketSerializer, serializers.HyperlinkedModelSerializer):
    def __init__(self, *args, **kwargs):
        fields = kwargs.pop('fields', None)

        super().__init__(*args, **kwargs)

        if fields is not None:
            allowed = set(fields)
            existing = set(self.fields)
            for field_name in existing - allowed:
                self.fields.pop(field_name)

    class Meta:
        model = Market
        fields = ['id', 'url', 'name', 'location', 'description', 'net_worth']


class SellerSerializer(serializers.ModelSerializer):
    markets = serializers.HyperlinkedRelatedField(
        many=True, read_only=True, view_name="market-detail")
    market_ids = serializers.PrimaryKeyRelatedField(
        queryset=Market.objects.all(), many=True, source='markets')

    market_count = serializers.SerializerMethodField()

    class Meta:
        model = Seller
        fields = ["id", "name", "contact_info",
                  "market_count", "market_ids", "markets"]

    def get_market_count(self, obj):
        return obj.markets.count()


class SellerHyperlinkSerializer(SellerSerializer, serializers.HyperlinkedModelSerializer):
    def __init__(self, *args, **kwargs):
        fields = kwargs.pop('fields', None)

        super().__init__(*args, **kwargs)

        if fields is not None:
            allowed = set(fields)
            existing = set(self.fields)
            for field_name in existing - allowed:
                self.fields.pop(field_name)

    class Meta:
        model = Seller
        fields = ["id", "url", "name", "contact_info",
                  "market_count", "market_ids", "markets"]


class ProductSerializer(serializers.ModelSerializer):

    market = serializers.HyperlinkedRelatedField(
        read_only=True, view_name="market-detail")
    market_id = serializers.PrimaryKeyRelatedField(
        queryset=Market.objects.all(), source='market')
    seller = serializers.HyperlinkedRelatedField(
        read_only=True, view_name="seller-detail")
    seller_id = serializers.PrimaryKeyRelatedField(
        queryset=Seller.objects.all(), source='seller')

    class Meta:
        model = Product
        fields = ["id", "name", "description", "price",
                  "market_id", "seller_id", "seller", "market"]


class ProductHyperlinkSerializer(ProductSerializer, serializers.HyperlinkedModelSerializer):
    def __init__(self, *args, **kwargs):
        fields = kwargs.pop('fields', None)

        super().__init__(*args, **kwargs)

        if fields is not None:
            allowed = set(fields)
            existing = set(self.fields)
            for field_name in existing - allowed:
                self.fields.pop(field_name)

    class Meta:
        model = Product
        fields = ["id", "url", "name", "description", "price",
                  "market_id", "seller_id", "seller", "market"]
