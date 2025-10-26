from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            num1=10.0,
            num2=5.0,
            operation='add',
            result=15.0
        )
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.0)
        self.assertIsNotNone(calculation.timestamp)

    def test_calculation_string_representation(self):
        calculation = Calculation.objects.create(
            num1=10.0,
            num2=5.0,
            operation='add',
            result=15.0
        )
        self.assertEqual(str(calculation), "10.0 add 5.0 = 15.0")
            
    def test_model_validation(self):
        calculation = Calculation(num1=10.0, num2=5.0, operation='invalid')
        with self.assertRaises(ValidationError):
            calculation.full_clean()

    def test_result_blank_and_null(self):
        calculation = Calculation(num1=10.0, num2=5.0, operation='add')
        self.assertIsNone(calculation.result)
        calculation.save() # Save to generate a result
        self.assertIsNotNone(calculation.result) # Should be not None after saving.