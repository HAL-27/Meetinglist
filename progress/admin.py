from django.contrib import admin
from .models import Team, Staff, Account, Scheme, Status, Project, GasCompany, PowerCompany, Progress

class TeamAdmin(admin.ModelAdmin):
  list_display = ('id', 'name')

class StaffAdmin(admin.ModelAdmin):
  list_display = ('id', 'name_jp', 'team', 'position')

class AccountAdmin(admin.ModelAdmin):
  list_display = ('id', 'company', 'company_site', 'adress', 'gas_supply', 'power_supply')

class SchemeAdmin(admin.ModelAdmin):
  list_display = ('id', 'name')

class StatusAdmin(admin.ModelAdmin):
  list_display = ('id', 'stat', 'up_date')

class ProjectAdmin(admin.ModelAdmin):
  list_display = ('id', 'name', 'machine', 'capacity', 'front', 'front_staff', 'rank', 'profit', 'start_date')

class GasCompanyAdmin(admin.ModelAdmin):
  list_display = ('id', 'name')

class PowerCompanyAdmin(admin.ModelAdmin):
  list_display = ('id', 'name')

class ProgressAdmin(admin.ModelAdmin):
  list_display = ('id', 'up_date', 'memo', 'category')

admin.site.register(Team, TeamAdmin)
admin.site.register(Staff, StaffAdmin)
admin.site.register(Account, AccountAdmin)
admin.site.register(Scheme, SchemeAdmin)
admin.site.register(Status, StatusAdmin)
admin.site.register(Project, ProjectAdmin)
admin.site.register(GasCompany, GasCompanyAdmin)
admin.site.register(PowerCompany, PowerCompanyAdmin)
admin.site.register(Progress, ProgressAdmin)
