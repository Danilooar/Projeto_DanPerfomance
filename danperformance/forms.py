
from django import forms
from .models import TreinoBR
from django.core.validators import MinValueValidator, MaxValueValidator

class TreinoForm(forms.ModelForm):
    MODALIDADE_CHOICES = [
        ('musculacao', 'Musculação'),
        ('corrida', 'Corrida'),
        ('bike', 'Ciclismo'),
        ('natacao', 'Natação'),
        ('caminhada', 'Caminhada'),
    ]
    
    MEMBRO_CHOICES = [
        ('peito', 'Peito'),
        ('costas', 'Costas'),
        ('pernas', 'Pernas'),
        ('ombros', 'Ombros'),
        ('braços', 'Braços'),
        ('abdomen', 'Abdômen'),
        ('fullbody', 'Full Body'),
    ]

    modalidade = forms.ChoiceField(
        choices=MODALIDADE_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-select',
            'id': 'id_modalidade'
        }),
        label='Tipo de Treino'
    )
    
    duracao = forms.DurationField(
        widget=forms.TimeInput(attrs={
            'type': 'time',
            'class': 'form-control',
            'step': '300'  # intervalos de 5 minutos
        }),
        help_text='Duração no formato HH:MM',
        label='Duração'
    )
    
    como_sente = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 3,
            'class': 'form-control',
            'placeholder': 'Descreva como se sentiu durante e após o treino...'
        }),
        required=False,
        label='Feedback'
    )

    class Meta:
        model = TreinoBR
        fields = ['modalidade', 'duracao', 'como_sente',
                 'membro', 'exercicios', 'distancia', 'pace', 'frequencia_cardiaca']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Configuração dos campos condicionais
        self.fields['membro'] = forms.ChoiceField(
            choices=[('', '---------')] + self.MEMBRO_CHOICES,
            widget=forms.Select(attrs={
                'class': 'form-select campo-musculacao',
                'style': 'display:none;'
            }),
            required=False,
            label='Grupo Muscular'
        )
        
        self.fields['exercicios'].widget.attrs.update({
            'class': 'form-control campo-musculacao',
            'style': 'display:none;',
            'placeholder': 'Ex: Supino 4x10, Agachamento 3x12...'
        })
        
        self.fields['distancia'].widget.attrs.update({
            'class': 'form-control campo-aerobico',
            'style': 'display:none;',
            'min': '0'
        })
        
        self.fields['pace'].widget.attrs.update({
            'class': 'form-control campo-aerobico',
            'style': 'display:none;',
            'placeholder': 'Ex: 5:30 min/km'
        })
        
        self.fields['frequencia_cardiaca'].widget.attrs.update({
            'class': 'form-control campo-aerobico',
            'style': 'display:none;',
            'min': '40',
            'max': '220'
        })
    
    def clean(self):
        cleaned_data = super().clean()
        modalidade = cleaned_data.get('modalidade')
        
        # Validações condicionais
        if modalidade == 'musculacao':
            if not cleaned_data.get('membro'):
                self.add_error('membro', 'Informe qual grupo muscular foi trabalhado')
            if not cleaned_data.get('exercicios'):
                self.add_error('exercicios', 'Descreva os exercícios realizados')
        else:
            if not cleaned_data.get('distancia'):
                self.add_error('distancia', 'Informe a distância percorrida')
            if cleaned_data.get('frequencia_cardiaca'):
                if cleaned_data['frequencia_cardiaca'] < 40 or cleaned_data['frequencia_cardiaca'] > 220:
                    self.add_error('frequencia_cardiaca', 'Frequência cardíaca inválida (40-220 bpm)')
        
        return cleaned_data