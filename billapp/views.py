
from decimal import Decimal, InvalidOperation
from django.shortcuts import render
from .models import ElectricityBill

def electricity_bill(request):
    context = {}
    if request.method == "POST":
        try:
            customer_name = request.POST.get("customer_name", "").strip()
            address = request.POST.get("address", "").strip()
            units = int(request.POST.get("units", ""))
            if not customer_name or not address or units < 0:
                raise ValueError
            remaining = units
            charges = Decimal("0")
            slabs = [(100, 3), (100, 5), (200, 7), (None, 10)]
            breakdown = []
            for limit, rate in slabs:
                used = remaining if limit is None else min(remaining, limit)
                if used > 0:
                    cost = Decimal(used * rate)
                    charges += cost
                    breakdown.append({"units": used, "rate": rate, "cost": cost})
                    remaining -= used
                if remaining <= 0: break
            fixed = Decimal("100")
            subtotal = charges + fixed
            discount = subtotal * Decimal("0.05") if units < 100 else Decimal("0")
            total = subtotal - discount
            ElectricityBill.objects.create(customer_name=customer_name, address=address, units=units, total_bill=total)
            context = {"customer_name": customer_name, "address": address, "units": units,
                       "breakdown": breakdown, "energy_charge": charges, "fixed_charge": fixed,
                       "discount": discount, "bill": total}
        except (ValueError, TypeError, InvalidOperation):
            context["error"] = "Enter valid customer details and a non-negative whole number of units."
    return render(request, "electricity.html", context)
