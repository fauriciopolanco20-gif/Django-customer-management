import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from customers.models import Customer, Employee
from django.contrib.auth.models import User

print("="*60)
print("SISTEMA DE GESTIÓN DE CLIENTES - ESTADO DE LA BD")
print("="*60)

print("\n📊 ESTADÍSTICAS:")
print(f"  • Total de Clientes: {Customer.objects.count()}")
print(f"  • Total de Empleados: {Employee.objects.count()}")
print(f"  • Total de Usuarios: {User.objects.count()}")

print("\n👥 EMPLEADOS:")
for emp in Employee.objects.all():
    print(f"  • {emp.name} ({emp.get_role_display()}) - {emp.customer_count} clientes asignados")

print("\n🔖 CLIENTES:")
for customer in Customer.objects.all():
    emp_name = customer.employee.name if customer.employee else "Sin asignar"
    print(f"  • {customer.name}")
    print(f"    Email: {customer.email}")
    print(f"    Teléfono: {customer.phone}")
    print(f"    Empleado: {emp_name}")
    print(f"    Creado: {customer.created_at.strftime('%Y-%m-%d %H:%M')}")

print("\n🔐 USUARIOS DEL SISTEMA:")
for user in User.objects.all():
    print(f"  • {user.username} (Admin: {user.is_staff})")

print("\n" + "="*60)
print("✅ Base de datos PostgreSQL funcionando correctamente")
print("="*60)
