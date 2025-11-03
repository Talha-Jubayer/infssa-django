from rest_framework import serializers
from .models import ContactForm

class ContactFormSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactForm  # Replace with the model associated with your form
        fields = '__all__'  # Or specify which fields to include in the API
