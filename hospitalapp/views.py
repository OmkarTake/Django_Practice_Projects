
from django.shortcuts import render
from .models import PatientBill
from decimal import Decimal, InvalidOperation


def hospital_home(request):

    context = {}

    if request.method == "POST":

        try:
            # Get patient details
            patient_id = request.POST.get("patient_id")
            patient_name = request.POST.get("patient_name")

            # Get hospital charges
            consultation = Decimal(request.POST.get("consultation"))
            medicine = Decimal(request.POST.get("medicine"))
            laboratory = Decimal(request.POST.get("laboratory"))

            stay_days = int(request.POST.get("stay_days"))

            # Validate input
            if not patient_id or not patient_name.strip():
                raise ValueError("Patient ID and name are required.")

            if min(consultation, medicine, laboratory) < 0 or stay_days < 0:
                raise ValueError("Charges and stay days cannot be negative.")

            # Calculate room charges
            room_charges = Decimal(stay_days) * Decimal("2000")

            # Calculate subtotal
            subtotal = consultation + medicine + laboratory + room_charges

            # Calculate discount
            if stay_days > 5:
                discount = subtotal * Decimal("0.10")
            else:
                discount = Decimal("0.00")

            # Calculate final bill
            total_bill = subtotal - discount

            # Save patient bill in database
            PatientBill.objects.create(
                patient_id=patient_id,
                patient_name=patient_name,
                consultation_charges=consultation,
                medicine_charges=medicine,
                laboratory_charges=laboratory,
                stay_days=stay_days,
                room_charges=room_charges,
                discount=discount,
                total_bill=total_bill
            )

            # Send bill details to HTML
            context = {
                "patient_id": patient_id,
                "patient_name": patient_name,
                "consultation": consultation,
                "medicine": medicine,
                "laboratory": laboratory,
                "stay_days": stay_days,
                "room_charges": room_charges,
                "subtotal": subtotal,
                "discount": discount,
                "total_bill": total_bill,
                "success": True
            }

        except (InvalidOperation, ValueError, TypeError):
            context["error"] = "Please enter valid, non-negative values."

    return render(request, "hospital_bill.html", context)

def show_patients(request):

    patients = PatientBill.objects.all()

    return render(request, "patients.html", {
        "patients": patients
    })