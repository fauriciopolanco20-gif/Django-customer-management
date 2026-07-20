from django.db import models


class Employee(models.Model):
    """
    Employee model representing an employee in the system.
    Employees can be assigned to multiple customers.
    """
    ROLE_CHOICES = [
        ('MANAGER', 'Manager'),
        ('SALES', 'Sales Representative'),
        ('SUPPORT', 'Customer Support'),
        ('ADMIN', 'Administrator'),
    ]

    name = models.CharField(max_length=200)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Employee'
        verbose_name_plural = 'Employees'

    def __str__(self):
        return f"{self.name} ({self.get_role_display()})"

    @property
    def customer_count(self):
        """Return the number of customers assigned to this employee."""
        return self.customers.count()
