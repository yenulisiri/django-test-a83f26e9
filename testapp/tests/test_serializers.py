from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
            
    def test_serializer_valid_data(self):
        data = {'num1': 10.0, 'num2': 5.0, 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.0)

    def test_serializer_invalid_data_missing_fields(self):
        data = {'num1': 10.0}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], 'Both num1 and num2 are required.')

    def test_serializer_invalid_data_divide_by_zero(self):
        data = {'num1': 10.0, 'num2': 0.0, 'operation': 'divide'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], 'Division by zero is not allowed.')

    def test_serializer_create_method(self):
        data = {'num1': 10.0, 'num2': 5.0, 'operation': 'multiply'}
        serializer = CalculationSerializer(data=data)
        serializer.is_valid()
        calculation = serializer.create(serializer.validated_data)
        self.assertEqual(calculation.result, 50.0)