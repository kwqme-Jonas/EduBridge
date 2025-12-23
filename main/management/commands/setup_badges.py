# Save as: main/management/commands/setup_my_badges.py

from django.core.management.base import BaseCommand
from main.models import Badge, LevelBadge

class Command(BaseCommand):
    help = 'Create badge entries for your 10-level system'

    def handle(self, *args, **options):
        badge_levels = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
        
        for level in badge_levels:
            badge_name = f"Level {level} Badge"
            
            # Create badge (you'll upload images via admin)
            badge, created = Badge.objects.get_or_create(
                name=badge_name,
                defaults={'icon': f'badges/level{level}.png'}  # Adjust path as needed
            )
            
            if created:
                self.stdout.write(f"Created badge: {badge.name}")
            
            # Create level badge mapping
            level_badge, created = LevelBadge.objects.get_or_create(
                level=level,
                defaults={'badge': badge}
            )
            
            if created:
                self.stdout.write(f"Created level badge mapping: Level {level}")

        self.stdout.write(
            self.style.SUCCESS('Badge structure created! Now upload your badge images via admin.')
        )