from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json
import time

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)

    def test_calculation_list_create_view_post_add_positive(self):
        url = reverse('calculation-list-create')
        data = {'num1': 5.25, 'num2': 3.75, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 9.0)

    def test_calculation_list_create_view_post_add_negative_and_zero(self):
        url = reverse('calculation-list-create')
        data1 = {'num1': -10.5, 'num2': 2.5, 'operation': 'add'}
        response1 = self.client.post(url, data1, format='json')
        self.assertEqual(response1.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response1.data['result'], -8.0)

        data2 = {'num1': 7.0, 'num2': 0.0, 'operation': 'add'}
        response2 = self.client.post(url, data2, format='json')
        self.assertEqual(response2.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response2.data['result'], 7.0)

    def test_calculation_list_create_view_post_add_invalid_operand_type(self):
        url = reverse('calculation-list-create')
        data = {'num1': 'abc', 'num2': 10.0, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_calculation_list_create_view_post_add_missing_operands(self):
        url = reverse('calculation-list-create')
        data1 = {'num1': 5.0, 'operation': 'add'}
        response1 = self.client.post(url, data1, format='json')
        self.assertEqual(response1.status_code, status.HTTP_400_BAD_REQUEST)

        data2 = {'operation': 'add'}
        response2 = self.client.post(url, data2, format='json')
        self.assertEqual(response2.status_code, status.HTTP_400_BAD_REQUEST)

    def test_calculation_list_create_view_post_subtract_positive(self):
        url = reverse('calculation-list-create')
        data = {'num1': 10.5, 'num2': 3.2, 'operation': 'subtract'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 7.3)

    def test_calculation_list_create_view_post_subtract_negative_and_zero(self):
        url = reverse('calculation-list-create')
        data1 = {'num1': 5.0, 'num2': 12.5, 'operation': 'subtract'}
        response1 = self.client.post(url, data1, format='json')
        self.assertEqual(response1.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response1.data['result'], -7.5)

        data2 = {'num1': 15.0, 'num2': 0.0, 'operation': 'subtract'}
        response2 = self.client.post(url, data2, format='json')
        self.assertEqual(response2.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response2.data['result'], 15.0)

        data3 = {'num1': -2.5, 'num2': -5.0, 'operation': 'subtract'}
        response3 = self.client.post(url, data3, format='json')
        self.assertEqual(response3.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response3.data['result'], 2.5)

    def test_calculation_list_create_view_post_subtract_invalid_operand_type(self):
        url = reverse('calculation-list-create')
        data1 = {'num1': 'invalid_text', 'num2': 10.0, 'operation': 'subtract'}
        response1 = self.client.post(url, data1, format='json')
        self.assertEqual(response1.status_code, status.HTTP_400_BAD_REQUEST)

        data2 = {'num1': 5.0, 'num2': {'value': 10.0}, 'operation': 'subtract'}
        response2 = self.client.post(url, data2, format='json')
        self.assertEqual(response2.status_code, status.HTTP_400_BAD_REQUEST)

    def test_calculation_list_create_view_post_subtract_insufficient_operands(self):
        url = reverse('calculation-list-create')
        data1 = {'num1': 5.0, 'operation': 'subtract'}
        response1 = self.client.post(url, data1, format='json')
        self.assertEqual(response1.status_code, status.HTTP_400_BAD_REQUEST)

        data2 = {'operation': 'subtract'}
        response2 = self.client.post(url, data2, format='json')
        self.assertEqual(response2.status_code, status.HTTP_400_BAD_REQUEST)

    def test_calculation_list_create_view_post_multiply_positive_normal(self):
        url = reverse('calculation-list-create')
        data = {'num1': 5.5, 'num2': 2.0, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 11.0)

    def test_calculation_list_create_view_post_multiply_mixed_signed(self):
        url = reverse('calculation-list-create')
        data = {'num1': -3.0, 'num2': 4.5, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -13.5)

    def test_calculation_list_create_view_post_multiply_invalid_operand_type(self):
        url = reverse('calculation-list-create')
        data = {'num1': 'abc', 'num2': 2.0, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_calculation_list_create_view_post_multiply_missing_operand(self):
        url = reverse('calculation-list-create')
        data = {'num1': 10.0, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_calculation_list_create_view_post_divide_positive(self):
        url = reverse('calculation-list-create')
        data = {'num1': 10.5, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.25)

    def test_calculation_list_create_view_post_divide_negative_and_zero(self):
        url = reverse('calculation-list-create')
        data1 = {'num1': -7.5, 'num2': 2.5, 'operation': 'divide'}
        response1 = self.client.post(url, data1, format='json')
        self.assertEqual(response1.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response1.data['result'], -3.0)

        data2 = {'num1': 0.0, 'num2': -5.0, 'operation': 'divide'}
        response2 = self.client.post(url, data2, format='json')
        self.assertEqual(response2.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response2.data['result'], 0.0)

    def test_calculation_list_create_view_post_divide_by_zero(self):
        url = reverse('calculation-list-create')
        data = {'num1': 15.0, 'num2': 0.0, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        
    def test_calculation_list_create_view_post_divide_invalid_operand_type(self):
        url = reverse('calculation-list-create')
        data = {'num1': 'invalid_number', 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_calculation_list_create_view_list(self):
        url = reverse('calculation-list-create')
        Calculation.objects.create(num1=10.0, num2=5.0, operation='add', result=15.0)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_calculation_retrieve_update_destroy_view_get(self):
        calculation = Calculation.objects.create(num1=10.0, num2=5.0, operation='add', result=15.0)
        url = reverse('calculation-retrieve-update-destroy', kwargs={'pk': calculation.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 10.0)

    def test_calculation_retrieve_update_destroy_view_update(self):
        calculation = Calculation.objects.create(num1=10.0, num2=5.0, operation='add', result=15.0)
        url = reverse('calculation-retrieve-update-destroy', kwargs={'pk': calculation.pk})
        data = {'num1': 20.0, 'num2': 10.0, 'operation': 'multiply'}
        response = self.client.put(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 20.0)
        self.assertEqual(response.data['num2'], 10.0)
        self.assertEqual(response.data['operation'], 'multiply')

        updated_calculation = Calculation.objects.get(pk=calculation.pk)
        self.assertEqual(updated_calculation.result, 200.0)

    def test_calculation_retrieve_update_destroy_view_destroy(self):
        calculation = Calculation.objects.create(num1=10.0, num2=5.0, operation='add', result=15.0)
        url = reverse('calculation-retrieve-update-destroy', kwargs={'pk': calculation.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Calculation.objects.filter(pk=calculation.pk).exists())