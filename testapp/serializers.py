from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'num1', 'num2', 'operation', 'result', 'timestamp']
        read_only_fields = ['id', 'result', 'timestamp']

    def validate(self, data):
        """
        Check that num1 and num2 are always present.
        """
        if 'num1' not in data or 'num2' not in data:
            raise serializers.ValidationError("Both num1 and num2 are required.")
        return data

    def create(self, validated_data):
        num1 = validated_data['num1']
        num2 = validated_data['num2']
        operation = validated_data['operation']

        try:
            if operation == 'add':
                result = num1 + num2
            elif operation == 'subtract':
                result = num1 - num2
            elif operation == 'multiply':
                result = num1 * num2
            elif operation == 'divide':
                if num2 == 0:
                    raise serializers.ValidationError("Division by zero is not allowed.")
                result = num1 / num2
            else:
                raise serializers.ValidationError("Invalid operation.")
        except Exception as e:
            raise serializers.ValidationError(str(e))

        validated_data['result'] = result
        return Calculation.objects.create(**validated_data)