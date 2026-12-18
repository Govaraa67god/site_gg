from django.core.management.base import BaseCommand
from site_man.models import stock


class Command(BaseCommand):

    help = 'Add 50 demo products'

    def handle(self, *args, **kwargs):

        products = [

            # PLAYSTATION CONSOLES

            ('PlayStation 5 Slim', 32000000, 12, 'Sony PS5 Slim Console'),
            ('PlayStation 5 Digital', 29000000, 8, 'PS5 Digital Edition'),
            ('PlayStation 5 Pro', 45000000, 5, 'Sony PS5 Pro Console'),
            ('PlayStation 4 Pro', 18000000, 10, 'PS4 Pro Console'),
            ('PlayStation 4 Slim', 14000000, 15, 'PS4 Slim Console'),
            ('Xbox Series X', 35000000, 7, 'Microsoft Xbox Series X'),
            ('Xbox Series S', 19000000, 9, 'Microsoft Xbox Series S'),
            ('Nintendo Switch OLED', 22000000, 6, 'Nintendo Switch OLED'),
            ('Nintendo Switch Lite', 14000000, 11, 'Nintendo Switch Lite'),
            ('Steam Deck OLED', 42000000, 4, 'Portable Gaming Console'),

            # CONTROLLERS

            ('DualSense White', 3500000, 20, 'PS5 Wireless Controller'),
            ('DualSense Black', 3700000, 18, 'Black PS5 Controller'),
            ('DualSense Red', 3900000, 12, 'Red PS5 Controller'),
            ('DualSense Blue', 3900000, 14, 'Blue PS5 Controller'),
            ('DualShock 4 Black', 2200000, 25, 'PS4 Wireless Controller'),
            ('DualShock 4 Blue', 2300000, 15, 'Blue PS4 Controller'),
            ('Xbox Wireless Controller', 3200000, 10, 'Xbox Controller'),
            ('Xbox Elite Controller', 8500000, 5, 'Xbox Elite Controller'),
            ('Nintendo Pro Controller', 4500000, 8, 'Nintendo Controller'),
            ('Gaming Controller RGB', 1800000, 20, 'RGB Gaming Controller'),

            # HEADSETS

            ('HyperX Cloud II', 5500000, 8, 'Gaming Headset'),
            ('HyperX Cloud Alpha', 6500000, 7, 'Professional Gaming Headset'),
            ('Razer BlackShark V2', 7000000, 6, 'Razer Gaming Headset'),
            ('Logitech G733', 8500000, 5, 'Wireless Gaming Headset'),
            ('SteelSeries Arctis 7', 9000000, 4, 'Wireless Headset'),
            ('Sony Pulse 3D', 4800000, 10, 'PS5 Gaming Headset'),
            ('Razer Kraken', 4200000, 9, 'Gaming Headset'),
            ('Corsair HS80', 7500000, 5, 'Corsair Wireless Headset'),
            ('JBL Quantum 400', 3800000, 12, 'JBL Gaming Headset'),
            ('Logitech G435', 3500000, 15, 'Lightweight Gaming Headset'),

            # GAMES

            ('Spider-Man 2 PS5', 3200000, 10, 'Marvel Spider-Man 2'),
            ('God of War Ragnarok', 2800000, 12, 'God of War Ragnarok'),
            ('The Last of Us Part II', 2500000, 8, 'The Last of Us Part II'),
            ('Gran Turismo 7', 2700000, 7, 'Racing Simulator'),
            ('Horizon Forbidden West', 2600000, 9, 'Horizon Forbidden West'),
            ('Ghost of Tsushima', 2400000, 11, 'Ghost of Tsushima'),
            ('Elden Ring', 2900000, 6, 'Elden Ring Game'),
            ('Mortal Kombat 1', 2500000, 10, 'Mortal Kombat 1'),
            ('Resident Evil 4', 2600000, 8, 'Resident Evil 4 Remake'),
            ('GTA V', 1800000, 15, 'Grand Theft Auto V'),

            # GAMING ACCESSORIES

            ('Gaming Monitor 27 Inch', 18000000, 5, '27 Inch Gaming Monitor'),
            ('Gaming Monitor 32 Inch', 25000000, 4, '32 Inch Gaming Monitor'),
            ('Gaming Keyboard RGB', 4500000, 10, 'RGB Mechanical Keyboard'),
            ('Gaming Mouse RGB', 2200000, 15, 'RGB Gaming Mouse'),
            ('Gaming Mouse Pad XL', 900000, 20, 'Large Gaming Mouse Pad'),
            ('PS5 Cooling Stand', 1800000, 12, 'PS5 Cooling Stand'),
            ('PS5 Charging Station', 1500000, 14, 'DualSense Charging Station'),
            ('Gaming Chair', 12000000, 4, 'Ergonomic Gaming Chair'),
            ('External SSD 1TB', 7500000, 8, 'Portable SSD 1TB'),
            ('Gaming Desk', 9500000, 3, 'Professional Gaming Desk'),

        ]

        created = 0

        for name, price, quantity, description in products:

            product, is_created = stock.objects.get_or_create(
                name=name,
                defaults={
                    'price': price,
                    'stock': quantity,
                    'status': '1',
                    'Discount': False,
                    'discription': description,
                }
            )

            if is_created:
                created += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'{created} demo products added successfully!'
            )
        )