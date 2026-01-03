from django.db import models
from django.contrib.auth.models import User


class Location(models.Model):
    TYPE_CHOICES = [
        ("COFRE", "Cofre"),
        ("POSTO", "Posto"),
        ("ESCRITORIO", "Escritório"),
        ("MANUTENCAO", "Manutenção"),
    ]
    name = models.CharField(max_length=120, unique=True)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)

    def __str__(self):
        return f"{self.name} ({self.type})"


class Agent(models.Model):
    STATUS_CHOICES = [
        ("ATIVO", "Ativo"),
        ("AFASTADO", "Afastado"),
        ("DEMITIDO", "Demitido"),
    ]
    full_name = models.CharField(max_length=160)
    document_id = models.CharField(max_length=80, blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="ATIVO")

    def __str__(self):
        return self.full_name


class Weapon(models.Model):
    WEAPON_TYPE_CHOICES = [
        ("PISTOLA", "Pistola"),
        ("RIFLE", "Rifle"),
        ("SHOTGUN", "Shotgun"),
        ("OUTRO", "Outro"),
    ]
    STATUS_CHOICES = [
        ("DISPONIVEL", "Disponível"),
        ("EM_USO", "Em uso"),
        ("EM_MANUTENCAO", "Em manutenção"),
        ("BAIXADA", "Baixada"),
        ("EXTRAVIADA", "Extraviada"),
    ]

    weapon_type = models.CharField(max_length=20, choices=WEAPON_TYPE_CHOICES)
    brand = models.CharField(max_length=80, blank=True, null=True)
    model = models.CharField(max_length=80, blank=True, null=True)
    caliber = models.CharField(max_length=40, blank=True, null=True)
    serial_number = models.CharField(max_length=120, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="DISPONIVEL")
    current_location = models.ForeignKey(Location, on_delete=models.PROTECT, null=True, blank=True)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.weapon_type} - {self.serial_number}"


class WeaponMovement(models.Model):
    MOVEMENT_CHOICES = [
        ("ENTREGA", "Entrega"),
        ("DEVOLUCAO", "Devolução"),
        ("TRANSFERENCIA", "Transferência"),
        ("MANUTENCAO", "Manutenção"),
        ("RETORNO_MANUTENCAO", "Retorno Manutenção"),
        ("BAIXA", "Baixa"),
        ("AJUSTE", "Ajuste"),
    ]

    weapon = models.ForeignKey(Weapon, on_delete=models.PROTECT)
    movement_type = models.CharField(max_length=30, choices=MOVEMENT_CHOICES)

    from_location = models.ForeignKey(Location, on_delete=models.PROTECT, related_name="mov_from_loc", null=True, blank=True)
    to_location = models.ForeignKey(Location, on_delete=models.PROTECT, related_name="mov_to_loc", null=True, blank=True)

    from_agent = models.ForeignKey(Agent, on_delete=models.PROTECT, related_name="mov_from_agent", null=True, blank=True)
    to_agent = models.ForeignKey(Agent, on_delete=models.PROTECT, related_name="mov_to_agent", null=True, blank=True)

    movement_date = models.DateTimeField(auto_now_add=True)
    authorized_by = models.ForeignKey(User, on_delete=models.PROTECT)

    observations = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.movement_type} - {self.weapon.serial_number}"