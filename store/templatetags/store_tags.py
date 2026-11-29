from django import template
register=template.Library()
@register.filter
def discount(product):
    if not product.original_price: return 0
    return round((product.original_price-product.price)*100/product.original_price)
