import re
import typing as t
from django.db import models
from django.db.models import Q

import re
from django.db import models
from django.db.models import Q

if t.TYPE_CHECKING:
    from .models import Product

_T = t.TypeVar("_T", bound="Product")

class ProductQuerySet(models.QuerySet[_T]):

    def search(self, query_str: str) -> t.Self:
        if not query_str:
            return self

        qs  = self
        
        range_match: re.Match | None= re.search(
            r'between\s+(\d+(?:\.\d+)?)\s+and\s+(\d+(?:\.\d+)?)', 
            query_str, 
            re.IGNORECASE
        )
        if range_match:
            min_p, max_p = range_match.groups()
            qs = qs.filter(price__range=(min_p, max_p))
            query_str = re.sub(range_match.group(0), '', query_str, flags=re.IGNORECASE)

        above_match = re.search(r'(?:above|more than|over)\s+(\d+(?:\.\d+)?)', query_str, re.IGNORECASE)
        if above_match:
            qs = qs.filter(price__gt=above_match.group(1))
            query_str = re.sub(above_match.group(0), '', query_str, flags=re.IGNORECASE)

        under_match = re.search(r'(?:under|below|less than)\s+(\d+(?:\.\d+)?)', query_str, re.IGNORECASE)
        if under_match:
            qs = qs.filter(price__lt=under_match.group(1))
            query_str = re.sub(under_match.group(0), '', query_str, flags=re.IGNORECASE)

        words: list[str] = [w for w in query_str.strip().split() if len(w) >= 3]
        
        for word in words:
            qs = qs.filter(
                Q(name__icontains=word) | 
                Q(origin__icontains=word) | 
                Q(style__icontains=word) |
                Q(category__icontains=word) |
                Q(origin_code__iexact=word)
            )
            
        return qs

class ProductManager(models.Manager.from_queryset(ProductQuerySet)):
    def search(self, query_str: str) -> ProductQuerySet["Product"]:
        return self.get_queryset().search(query_str)