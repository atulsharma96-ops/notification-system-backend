from django.db import models

# Create your models here.

class Trigger(models.Model):
    name = models.CharField(max_length=100, unique=True)  # e.g. "Login", "Logout"

    def __str__(self):
        return self.name


class Template(models.Model):
    CHANNEL_CHOICES = [
        ('whatsapp', 'WhatsApp'),
        ('email', 'Email'),
        ('webpush', 'Web Push'),
    ]

    trigger = models.ForeignKey(Trigger, on_delete=models.CASCADE, related_name='templates')
    channel = models.CharField(max_length=20, choices=CHANNEL_CHOICES)
    subject = models.CharField(max_length=200, blank=True, null=True)  # sirf email ke liye
    content = models.TextField()  # message body
    is_active = models.BooleanField(default=False)

    class Meta:
        unique_together = ('trigger', 'channel')  # ek trigger ka ek channel pe ek hi template

    def __str__(self):
        return f"{self.trigger.name} - {self.channel}"