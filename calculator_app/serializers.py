from decimal import Decimal
from rest_framework import serializers
from calculator_app.models import OperationHistory

class OperationHistorySerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = OperationHistory
        fields = [
            "id",
            "user",
            "username",
            "left_operand",
            "right_operand",
            "operator",
            "result",
            "created_at",
        ]
        read_only_fields = ["id", "user", "username", "result", "created_at"]


class OperationCalculateSerializer(serializers.Serializer):
    left_operand = serializers.DecimalField(max_digits=12, decimal_places=2)
    right_operand = serializers.DecimalField(max_digits=12, decimal_places=2)
    operator = serializers.ChoiceField(choices=["+", "-", "*", "/"])

    def validate(self, attrs):
        if attrs["operator"] == "/" and attrs["right_operand"] == Decimal("0"):
            raise serializers.ValidationError({"right_operand": "Деление на ноль запрещено."})
        return attrs
