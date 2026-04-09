from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class FitnessEntry(models.Model):
    GENDER_CHOICES = [
        ('M', 'Kişi'),
        ('F', 'Qadın'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='fitness_entries')
    date = models.DateTimeField(default=timezone.now)

    # Əsas ölçülər (cm & kg)
    height = models.FloatField(help_text="Boy (cm)")
    weight = models.FloatField(help_text="Çəki (kg)")
    neck = models.FloatField(help_text="Boyun ölçüsü (cm)")
    waist = models.FloatField(help_text="Bel ölçüsü (cm)")
    shoulder = models.FloatField(help_text="Çiyin ölçüsü (cm)")
    hip = models.FloatField(null=True, blank=True, help_text="Kalça ölçüsü (cm) - Qadınlar üçün")
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default='M')

    # İxtiyari əlavə ölçülər
    chest = models.FloatField(null=True, blank=True, help_text="Sinə ölçüsü (cm)")
    arm = models.FloatField(null=True, blank=True, help_text="Qol (bicep) ölçüsü (cm)")
    forearm = models.FloatField(null=True, blank=True, help_text="Ön qol (ön bicep) ölçüsü (cm)")
    wrist = models.FloatField(null=True, blank=True, help_text="Bilək ölçüsü (cm)")
    thigh = models.FloatField(null=True, blank=True, help_text="But (uyluk) ölçüsü (cm)")
    calf = models.FloatField(null=True, blank=True, help_text="Baldır ölçüsü (cm)")

    # Calculated results
    bf_percentage = models.FloatField(null=True, blank=True, help_text="Yağ faizi (%)")
    lbm = models.FloatField(null=True, blank=True, help_text="Yağsız Bədən Kütləsi (kg)")
    vtaper = models.FloatField(null=True, blank=True, help_text="V-Taper nisbəti")
    bmi = models.FloatField(null=True, blank=True, help_text="Bədən Kütlə İndeksi")

    class Meta:
        ordering = ['-date']
        verbose_name = "Fitness Ölçüsü"
        verbose_name_plural = "Fitness Ölçüləri"

    def __str__(self):
        return f"{self.user.username} - {self.date.strftime('%d.%m.%Y')} | BF: {self.bf_percentage:.1f}%"

    def get_bf_category(self):
        """Yağ faizi kateqoriyasını qaytarır"""
        if self.bf_percentage is None:
            return "Naməlum"
        bf = self.bf_percentage
        if self.gender == 'M':
            if bf < 6:
                return "Əsas Yağ"
            elif bf < 14:
                return "Atletik"
            elif bf < 18:
                return "Fit"
            elif bf < 25:
                return "Orta"
            else:
                return "Artıq Çəkili"
        else:
            if bf < 14:
                return "Əsas Yağ"
            elif bf < 21:
                return "Atletik"
            elif bf < 25:
                return "Fit"
            elif bf < 32:
                return "Orta"
            else:
                return "Artıq Çəkili"

    def get_vtaper_label(self):
        """V-Taper nisbəti üçün qiymətləndirmə"""
        if self.vtaper is None:
            return "Naməlum"
        r = self.vtaper
        if r >= 1.618:
            return "🏆 Qızıl Nisbət!"
        elif r >= 1.5:
            return "💪 Əla V-Taper!"
        elif r >= 1.4:
            return "✅ Yaxşı V-Taper"
        elif r >= 1.3:
            return "👍 Orta V-Taper"
        else:
            return "📈 İnkişaf lazımdır"

    def get_bmi_category(self):
        """BMI kateqoriyası"""
        if self.bmi is None:
            return "Naməlum"
        bmi = self.bmi
        if bmi < 18.5:
            return "Zəif çəki"
        elif bmi < 25:
            return "Normal"
        elif bmi < 30:
            return "Artıq çəki"
        else:
            return "Obezlik"

    def get_bf_color(self):
        """Yağ faizi üçün rəng kodu"""
        cat = self.get_bf_category()
        colors = {
            "Əsas Yağ": "#ff4444",
            "Atletik": "#00e5ff",
            "Fit": "#39ff14",
            "Orta": "#ffaa00",
            "Artıq Çəkili": "#ff4444",
        }
        return colors.get(cat, "#888")


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True)
    goal = models.CharField(max_length=200, blank=True, help_text="Fitness hədəfiniz")
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} Profili"
