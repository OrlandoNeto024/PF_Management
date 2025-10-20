from django.contrib import admin
from .models import Hierarquia, AgenteFederal, Pagamento
# Register your models here.
@admin.register(Hierarquia)
class HierarquiaAdmin(admin.ModelAdmin):
    list_display = ('salario', 'cargo')

admin.site.register(AgenteFederal)
admin.site.register(Pagamento)