# api/management/commands/create_sample_data.py
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from api.models import Product, UserProfile

class Command(BaseCommand):
    help = 'Create sample data for the application'

    def handle(self, *args, **options):
        # Create superuser
        user, created = User.objects.get_or_create(
            username='admin',
            defaults={'email': 'admin@example.com', 'is_staff': True, 'is_superuser': True}
        )
        if created:
            user.set_password('admin123')
            user.save()
            self.stdout.write(self.style.SUCCESS('Superuser created'))

        # Create user profile for admin
        profile, created = UserProfile.objects.get_or_create(
            user=user, 
            defaults={'role': 'admin'}
        )
        if created:
            self.stdout.write(self.style.SUCCESS('Admin profile created'))

        # Create sample products
        products = [
            {'name': 'Laptop', 'description': 'High-performance laptop', 'price': 750000.00},
             {'name': 'Smartphone', 'description': 'Latest smartphone', 'price': 300000.00},
            {'name': 'Headphones', 'description': 'Wireless headphones', 'price': 30000.00},
        ]

        for product_data in products:
            product, created = Product.objects.get_or_create(
                name=product_data['name'],
                defaults=product_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Product {product.name} created'))

        self.stdout.write(self.style.SUCCESS('Sample data created successfully!'))