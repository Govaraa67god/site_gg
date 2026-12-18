from .models import stock


class Cart:

    def __init__(self, request):
        self.session = request.session

        cart = self.session.get('cart')

        if not cart:
            cart = self.session['cart'] = {}

        self.cart = cart

    def add(self, product):
        product_id = str(product.id)

        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity': 1,
                'price': str(product.price)
            }

        else:
            self.cart[product_id]['quantity'] += 1

        self.save()

    def save(self):
        self.session['cart'] = self.cart
        self.session.modified = True

    def __iter__(self):

        product_ids = list(self.cart.keys())

        products = stock.objects.filter(id__in=product_ids)

        products_dict = {
            str(product.id): product
            for product in products
        }

        # حذف محصولاتی که دیگر در دیتابیس وجود ندارند
        for product_id in list(self.cart.keys()):

            if product_id not in products_dict:
                del self.cart[product_id]

        self.save()

        # ارسال اطلاعات محصولات به قالب HTML
        for product_id, item in self.cart.items():

            product = products_dict[product_id]

            yield {
                'product': product,
                'quantity': item['quantity'],
                'price': item['price']
            }

    def remove(self, product):

        product_id = str(product.id)

        if product_id in self.cart:
            del self.cart[product_id]

        self.save()