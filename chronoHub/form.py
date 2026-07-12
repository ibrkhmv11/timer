from django.forms import ModelForm
from .models import ChronoHub

class ChronoHubForm(ModelForm):
    class Meta:
        model = ChronoHub         # ChronoHub uchun model yaratadi
        fields = '__all__'        # qaysi fieldlar uchun yaratishini bildiradi masalan bunda hammasi uchun
                                  # [" " , " "] faqat 2 tasi olinsa mana shunday yoziladi
