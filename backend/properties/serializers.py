from rest_framework import serializers
from .models import Property

class PropertySerializer(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = ['area', 'room', 'parking', 'warehouse', 'elevator', 'neighborhood', 'price']
        read_only_fields = ['price'] #<-- not to ask the user for a price. dude this was a headache while testing in swagger.