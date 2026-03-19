from decimal import Decimal
from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, permissions, status, viewsets
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response

from calculator_app.models import OperationHistory
from calculator_app.permissions import IsAdminOrOwnerReadOnly
from calculator_app.serializers import OperationCalculateSerializer, OperationHistorySerializer


def perform_operation(left_operand, right_operand, operator):
    if operator == "+":
        return left_operand + right_operand
    if operator == "-":
        return left_operand - right_operand
    if operator == "*":
        return left_operand * right_operand
    if operator == "/":
        return left_operand / right_operand
    raise ValueError("Неизвестная операция")


def calculator_page(request):
    return render(request, "calculator_app/index.html")


class OperationHistoryViewSet(viewsets.ModelViewSet):
    serializer_class = OperationHistorySerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrOwnerReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["operator", "created_at", "user"]
    search_fields = ["operator", "user__username", "result"]
    ordering_fields = ["created_at", "result", "left_operand", "right_operand"]

    def get_queryset(self):
        queryset = OperationHistory.objects.select_related("user")
        if self.request.user.is_staff:
            return queryset
        return queryset.filter(user=self.request.user)

    @action(detail=False, methods=["post"], url_path="calculate")
    def calculate(self, request):
        serializer = OperationCalculateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        left_operand = serializer.validated_data["left_operand"]
        right_operand = serializer.validated_data["right_operand"]
        operator = serializer.validated_data["operator"]

        result = perform_operation(left_operand, right_operand, operator)
        operation = OperationHistory.objects.create(
            user=request.user,
            left_operand=left_operand,
            right_operand=right_operand,
            operator=operator,
            result=result,
        )
        return Response(OperationHistorySerializer(operation).data, status=status.HTTP_201_CREATED)

    def perform_update(self, serializer):
        if not self.request.user.is_staff:
            raise permissions.PermissionDenied("Только администратор может изменять историю.")
        left_operand = serializer.validated_data.get("left_operand", serializer.instance.left_operand)
        right_operand = serializer.validated_data.get("right_operand", serializer.instance.right_operand)
        operator = serializer.validated_data.get("operator", serializer.instance.operator)
        if operator == "/" and right_operand == Decimal("0"):
            raise permissions.PermissionDenied("Деление на ноль запрещено.")
        serializer.save(result=perform_operation(left_operand, right_operand, operator))

    def perform_destroy(self, instance):
        if not self.request.user.is_staff:
            raise permissions.PermissionDenied("Только администратор может удалять историю.")
        instance.delete()
