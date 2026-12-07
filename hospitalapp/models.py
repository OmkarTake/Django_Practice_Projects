from django.db import models

class PatientBill(models.Model):

    patient_id = models.CharField(max_length=20)

    patient_name = models.CharField(max_length=100)

    consultation_charges = models.DecimalField(
        max_digits=10, decimal_places=2
    )

    medicine_charges = models.DecimalField(
        max_digits=10, decimal_places=2
    )

    laboratory_charges = models.DecimalField(
        max_digits=10, decimal_places=2
    )

    stay_days = models.PositiveIntegerField()

    room_charges = models.DecimalField(
        max_digits=10, decimal_places=2
    )

    discount = models.DecimalField(
        max_digits=10, decimal_places=2
    )

    total_bill = models.DecimalField(
        max_digits=10, decimal_places=2
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.patient_name