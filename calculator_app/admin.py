from django.contrib import admin
from calculator_app.models import OperationHistory

@admin.register(OperationHistory)
class OperationHistoryAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "left_operand", "operator", "right_operand", "result", "created_at")
    list_filter = ("operator", "created_at", "user")
    search_fields = ("user__username", "left_operand", "right_operand", "result")
