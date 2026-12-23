from decimal import Decimal
from django.shortcuts import render
from .models import MenuItem, Order, OrderItem

COUPONS = {
    'SAVE10': Decimal('0.10'),
}


def home(request):
    menu_items = MenuItem.objects.all()
    bill_items = []
    subtotal = Decimal('0.00')
    discount = Decimal('0.00')
    gst = Decimal('0.00')
    total = Decimal('0.00')
    coupon_code = ""
    saved_order = None
    error = ""
    show_bill = False

    if request.method == 'POST':
        raw_coupon = request.POST.get('coupon', '').strip().upper()
        subtotal_int = 0

        for item in menu_items:
            raw_qty = request.POST.get(f"qty_{item.id}", "0").strip()
            qty = int(raw_qty) if raw_qty.isdigit() else 0

            if qty > 0:
                line_total = item.price * qty
                subtotal_int += line_total
                bill_items.append({
                    'name': item.name,
                    'price': item.price,
                    'qty': qty,
                    'line_total': line_total,
                })

        if not bill_items:
            error = "Kam se kam 1 item ki quantity choose karo."
        elif raw_coupon and raw_coupon not in COUPONS:
            error = f"Invalid coupon code '{raw_coupon}'. Use SAVE10 ya blank chhod do."
        else:
            subtotal = Decimal(subtotal_int)
            if raw_coupon:
                coupon_code = raw_coupon
                discount = (subtotal * COUPONS[raw_coupon]).quantize(Decimal('0.01'))

            taxable_amount = subtotal - discount
            gst = (taxable_amount * Decimal('0.05')).quantize(Decimal('0.01'))
            total = taxable_amount + gst

            saved_order = Order.objects.create(
                subtotal=subtotal,
                coupon_code=coupon_code,
                discount=discount,
                gst=gst,
                total=total,
            )
            for s in bill_items:
                OrderItem.objects.create(
                    order=saved_order,
                    item_name=s['name'],
                    price=s['price'],
                    qty=s['qty'],
                    line_total=s['line_total'],
                )
            show_bill = True

    recent_orders = Order.objects.prefetch_related('items').order_by('-created_at')[:5]

    context = {
        'menu_items': menu_items,
        'bill_items': bill_items,
        'subtotal': subtotal,
        'coupon_code': coupon_code,
        'discount': discount,
        'gst': gst,
        'total': total,
        'saved_order': saved_order,
        'recent_orders': recent_orders,
        'error': error,
        'show_bill': show_bill,
    }
    return render(request, 'menu/home.html', context)