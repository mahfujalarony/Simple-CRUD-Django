from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Category, Product


class ProductViewsTestCase(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Electronics')
        self.product = Product.objects.create(
            name='Phone',
            category=self.category,
            price=Decimal('12000.00'),
            stock=10,
        )

    def test_product_list_page_loads(self):
        response = self.client.get(reverse('product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Phone')

    def test_add_product_creates_new_record(self):
        response = self.client.post(
            reverse('add_product'),
            {
                'name': 'Laptop',
                'category': self.category.id,
                'price': '90000.00',
                'stock': 5,
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Product.objects.filter(name='Laptop').exists())

    def test_edit_product_updates_existing_record(self):
        response = self.client.post(
            reverse('edit_product', args=[self.product.id]),
            {
                'name': 'Updated Phone',
                'category': self.category.id,
                'price': '15000.00',
                'stock': 7,
            },
        )
        self.assertEqual(response.status_code, 302)
        self.product.refresh_from_db()
        self.assertEqual(self.product.name, 'Updated Phone')
        self.assertEqual(self.product.stock, 7)

    def test_delete_product_removes_record(self):
        response = self.client.post(
            reverse('product_list'),
            {'delete_id': self.product.id},
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Product.objects.filter(id=self.product.id).exists())

    def test_create_category_route_creates_category(self):
        response = self.client.post(
            reverse('create_category'),
            {'name': 'Groceries'},
        )
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('create_category'))
        self.assertTrue(Category.objects.filter(name='Groceries').exists())

    def test_create_category_page_shows_existing_categories(self):
        Category.objects.create(name='Books')
        response = self.client.get(reverse('create_category'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Electronics')
        self.assertContains(response, 'Books')

    def test_add_product_page_accepts_preselected_category(self):
        response = self.client.get(f"{reverse('add_product')}?category={self.category.id}")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['selected_category_id'], str(self.category.id))
