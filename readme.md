# b2bflow Challenge — Estágio Python ⚡

Projeto desenvolvido como parte do processo seletivo da **b2bflow**.

Lê contatos cadastrados no **Supabase** e envia mensagens personalizadas via **Z-API** pelo WhatsApp.

---

## Fluxo

```
Supabase (contacts) ──► main.py ──► Z-API ──► WhatsApp
```

---

## Setup

### 1. Pré-requisitos

- Python 3.11+
- Conta no [Supabase](https://supabase.com) (plano gratuito)
- Conta na [Z-API](https://z-api.io) (plano gratuito)

---

### 2. Tabela no Supabase

No painel do Supabase, acesse **SQL Editor** e execute:

```sql
CREATE TABLE contacts (
  id    BIGSERIAL PRIMARY KEY,
  name  TEXT NOT NULL,
  phone TEXT NOT NULL
);

-- Insira contatos de exemplo
INSERT INTO contacts (name, phone) VALUES
  ('José Santos',  '5511999990001'),
  ('Lurdes Valdez', '5511999990002'),
  ('Henry Camargo',  '5511999990003');
```

> O campo `phone` deve estar no formato **DDI + DDD + número** sem espaços ou símbolos (ex.: `5511999990001`).

---

### 3. Variáveis de ambiente

Copie o arquivo de exemplo e preencha com suas credenciais:

```bash
cp .env.example .env
```

| Variável           | Onde encontrar                                              |
|--------------------|-------------------------------------------------------------|
| `SUPABASE_URL`     | Supabase → Settings → API → Project URL                    |
| `SUPABASE_KEY`     | Supabase → Settings → API → anon public key                |
| `SUPABASE_TABLE`   | Nome da tabela (padrão: `contacts`)                         |
| `ZAPI_INSTANCE_ID` | Z-API → Painel → Instância → ID da instância               |
| `ZAPI_TOKEN`       | Z-API → Painel → Instância → Token                         |
| `ZAPI_CLIENT_TOKEN`| Z-API → Painel → Conta → Client Token                      |

---

### 4. Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/b2bflow-challenge.git
cd b2bflow-challenge

# Crie e ative o ambiente virtual
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Instale as dependências
pip install -r requirements.txt
```

---

## Como rodar

```bash
python main.py
```

Os logs aparecerão no terminal e também em `logs/app.log`.

**Saída esperada:**
```
2025-06-03 10:00:00 [INFO] === Iniciando envio de mensagens b2bflow ===
2025-06-03 10:00:01 [INFO] 3 contato(s) encontrado(s).
2025-06-03 10:00:02 [INFO] ✅ Mensagem enviada para João Silva (5511999990001)
2025-06-03 10:00:03 [INFO] ✅ Mensagem enviada para Maria Souza (5511999990002)
2025-06-03 10:00:04 [INFO] ✅ Mensagem enviada para Pedro Lima (5511999990003)
2025-06-03 10:00:04 [INFO] === Concluído: 3 enviado(s), 0 falha(s) ===
```

---

## Estrutura do projeto

```
b2bflow-challenge/
├── src/
│   ├── __init__.py
│   ├── supabase_client.py   # Busca contatos no Supabase
│   └── zapi_client.py       # Envia mensagens via Z-API
├── logs/
│   └── app.log              # Gerado automaticamente
├── main.py                  # Ponto de entrada
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Troubleshooting

**Erro: `/rest/v1/rest/v1/` duplicado na URL**

Se aparecer um erro `404` com a URL duplicada assim:
```
GET https://xxxx.supabase.co/rest/v1/rest/v1/contacts
```

Verifique se o `SUPABASE_URL` no `.env` está **sem barra no final e sem `/rest/v1`**:

```
# ❌ Errado
SUPABASE_URL=https://xxxx.supabase.co/rest/v1/

# ✅ Correto
SUPABASE_URL=https://xxxx.supabase.co
```

---

## Tecnologias

- [Python 3.11+](https://python.org)
- [Supabase Python SDK](https://github.com/supabase-community/supabase-py)
- [Z-API REST API](https://developer.z-api.io)
- [python-dotenv](https://github.com/theskumar/python-dotenv)

## Resultado

![Mensagens recebidas](assets/image_1.jpeg)
![Mensagens recebidas](assets/image_2.png)
