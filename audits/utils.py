from .models import AuditLog

def create_audit_log(user, action, description):
    AuditLog.objects.create(
        user=user,
        action=action,
        description=description
    )
