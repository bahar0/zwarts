from django.test import TestCase
from decimal import Decimal
from .models import Product

class ProductSearchTestCase(TestCase):
    TARGET_PRICE  = Decimal("500.00")

    @classmethod
    def setUpTestData(cls) -> None:
        """
            I would use factoryboy here 
        """
        Product.objects.create(
            name="Nigerian Royal Mask",
            origin="Nigeria",
            origin_code="NG",
            price=Decimal("450.00"),
            category="Masks"
        )
        Product.objects.create(
            name="Antique Vase",
            origin="Egypt",
            origin_code="EG",
            price=Decimal("1200.00"),
            category="Art"
        )

    def test_complex_query_execution(self) -> None:
        query: str = "Nigerian mask under 500"
        results = Product.objects.search(query)

        self.assertEqual(results.count(), 1, "Should find exactly one Nigerian mask under 500")
        
        product: Product = results.first()
        self.assertEqual(product.origin_code, "NG")
        self.assertLess(product.price, self.TARGET_PRICE)

    def test_empty_query_returns_all(self) -> None:
        self.assertEqual(Product.objects.search("").count(), 2)