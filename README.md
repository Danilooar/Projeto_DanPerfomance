# 🏃‍♂️ DanPerformance – Monitoramento Pessoal de Performance

DanPerformance é uma aplicação web feita com Django para monitoramento completo de **performance física e nutricional**, criada para centralizar o acompanhamento dos seus treinos, dieta, hábitos e evolução pessoal.

---

## 🧠 Sobre o Projeto


> Este é um **projeto pessoal** desenvolvido por mim, **Danilo Araújo**, com o objetivo de unir duas paixões: **performance física** e **desenvolvimento de software**.  
>
> Criei o DanPerformance como uma ferramenta para acompanhar minha **rotina de treinos, alimentação, hábitos e evolução física**, ajudando também nos meus estudos em **Django** e organização de dados.  
>
> Este projeto é **100% pessoal e não comercial**
---

## ✅ Funcionalidades já implementadas

### 📌 Core
- Autenticação de usuários (login, logout, criar conta)
- Página inicial com front-end preparado para receber resumos
- Página de perfil do usuário

### 🏋️ Treinos
- Registro de treinos com campos adaptáveis para diferentes **modalidades** (corrida, natação, etc.)
- Visualização e listagem por data

### 🍎 Dieta
- CRUD completo para controle nutricional
- Registro de entradas com: **data, calorias, proteínas, carboidratos e gorduras**
- Página com layout bonito e funcional (CSS + HTML)
- Organização por data e visualização da evolução nutricional

---

## 📌 Funcionalidades em desenvolvimento

### 📊 Dashboard e análise
- Gráficos de evolução (por treinos, macros, peso)
- Análise semanal/mensal de ingestão calórica
- Painéis separados por **modalidade esportiva**

### 📅 Registro diário e hábitos
- Nova aba de hábitos (em desenvolvimento)
- Histórico de adesão a hábitos saudáveis
- Integração futura com rotina de treinos/dieta

---

## 🛠️ Tecnologias Utilizadas

- Python 3.11+
- Django 5+
- HTML5, CSS3
- SQLite 00> IREI MIGRAR P/ POSTGREE
- Bootstrap (interface)
- Git + GitHub

---

## 🧪 Como rodar localmente

1. Clone o repositório:

```bash
git clone https://github.com/Danilooar/Projeto_DanPerfomance.git
```
##Acesse a pasta do projeto:
```
cd Projeto_DanPerfomance
```
Crie e ative o ambiente virtual:
```
python -m venv venv
source venv/bin/activate  # ou venv\\Scripts\\activate no Windows
```
Instale as dependências:
```
pip install -r requirements.txt
```

Rode as migrações:
```
python manage.py migrate
```
Inicie o servidor:
```
python manage.py runserver
```



