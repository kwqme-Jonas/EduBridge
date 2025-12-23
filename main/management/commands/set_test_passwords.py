from django.core.management.base import BaseCommand
from main.models import User

class Command(BaseCommand):
    help = 'Set simple passwords for test users'

    def handle(self, *args, **options):
        # Set password "password123" for all users
        users = User.objects.all()
        
        for user in users:
            user.set_password('password123')
            user.save()
            self.stdout.write(f"Set password for: {user.email}")
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully set passwords for {users.count()} users.\n'
                'All users can now login with password: password123'
            )
        )
