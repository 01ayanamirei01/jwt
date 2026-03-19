from django.conf import settings
from django.db import models

class OperationHistory(models.Model):
    OPERATOR_CHOICES = [
        ("+", "Сложение"),
        ("-", "Вычитание"),
        ("*", "Умножение"),
        ("/", "Деление"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="operations")
    left_operand = models.DecimalField(max_digits=12, decimal_places=2)
    right_operand = models.DecimalField(max_digits=12, decimal_places=2)
    operator = models.CharField(max_length=1, choices=OPERATOR_CHOICES)
    result = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.username}: {self.left_operand} {self.operator} {self.right_operand} = {self.result}"
