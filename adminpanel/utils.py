from .models import Trigger, Template
from .services import send_whatsapp, send_email


def fire_trigger(trigger_name, user_phone, user_email, user_name="User"):
    try:
        trigger = Trigger.objects.get(name=trigger_name)
    except Trigger.DoesNotExist:
        print(f"Trigger '{trigger_name}' not found")
        return

    templates = Template.objects.filter(trigger=trigger, is_active=True)

    for t in templates:
        message = t.content.replace("{name}", user_name)

        if t.channel == 'whatsapp':
            phone = user_phone.replace("+", "").replace(" ", "")
            if not phone.startswith("91"):
                phone = "91" + phone
            send_whatsapp(phone, message)

        elif t.channel == 'email':
            send_email(user_email, t.subject or "Notification", message)