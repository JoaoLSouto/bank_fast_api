# Padrões do Projeto

Este projeto segue os padrões e convenções do repositório [digitalinnovationone/trilha-python-dio](https://github.com/digitalinnovationone/trilha-python-dio).

## Estrutura do Projeto

```
src/
├── config.py                    # Configurações centralizadas (Settings)
├── database.py                  # Setup do banco de dados (databases + SQLAlchemy)
├── exceptions.py                # Exceções customizadas
├── security.py                  # JWT e autenticação com HTTPBearer
├── main.py                      # FastAPI app principal com lifespan
│
├── controllers/                 # Rotas (endpoints da API)
│   ├── auth.py                 # POST /auth/register, POST /auth/token
│   ├── account.py              # POST /accounts, GET /accounts, GET /accounts/{id}/statement
│   └── transaction.py          # POST /transactions/accounts/{id}
│
├── services/                    # Lógica de negócio (CRUD e validações)
│   ├── user.py                 # UserService (create, authenticate, get_by_username)
│   ├── account.py              # AccountService (create, read_all, read_by_id, update_balance)
│   └── transaction.py          # TransactionService (create, read_all)
│
├── views/                       # Schemas de resposta (response models)
│   ├── user.py                 # UserOut
│   ├── account.py              # AccountOut, StatementOut, TransactionOut
│   └── transaction.py          # TransactionOut
│
├── schemas/                     # Schemas de entrada (request models)
│   ├── user.py                 # UserCreate
│   ├── account.py              # AccountIn
│   └── transaction.py          # TransactionIn
│
└── models/                      # Modelos de banco de dados (SQLAlchemy Tables)
    ├── user.py                 # users table
    ├── account.py              # accounts table
    └── transaction.py          # transactions table
```

## Padrões Implementados

### 1. **Banco de Dados**
- Usa a biblioteca `databases` com driver `aiosqlite` para operações async
- SQLAlchemy Table-based (não ORM) para maior controle e melhor performance
- Metadata centralizado em `database.py`
- Migrations com Alembic

### 2. **Autenticação**
- JWT (JSON Web Tokens) para stateless authentication
- HTTPBearer scheme para headers `Authorization: Bearer <token>`
- Função `login_required` como dependency para proteger endpoints
- `sign_jwt()` e `decode_jwt()` para gerar e validar tokens

### 3. **Separação de Responsabilidades**
- **Controllers**: Lidam com requests/responses e HTTP
- **Services**: Contêm lógica de negócio e acessam database
- **Views**: Schemas de resposta (response models)
- **Schemas**: Schemas de entrada (request models)
- **Models**: Definições de tabelas do banco

### 4. **Exceções Customizadas**
```python
AccountNotFoundError
InsufficientBalanceError
UserNotFoundError
InvalidCredentialsError
BusinessError
```

### 5. **Configuração**
- Usa `pydantic-settings` com arquivo `.env`
- Variáveis: `DATABASE_URL`, `ENVIRONMENT`, `SECRET_KEY`, `ACCESS_TOKEN_EXPIRE_MINUTES`

### 6. **FastAPI Features**
- Lifespan context manager para startup/shutdown
- CORS Middleware habilitado
- Exception handlers customizados
- OpenAPI tags para organizar endpoints
- Type hints em tudo

## Como Usar

### Instalar dependências
```bash
pip install -r requirements.txt
```

### Executar aplicação
```bash
uvicorn src.main:app --reload
```

### Acessar documentação
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Fluxo de Negócio

1. Usuário registra-se: `POST /auth/register`
2. Usuário faz login: `POST /auth/token` → recebe JWT
3. Com o JWT no header, pode:
   - Criar conta: `POST /accounts`
   - Listar contas: `GET /accounts`
   - Fazer transação: `POST /transactions/accounts/{id}`
   - Ver extrato: `GET /accounts/{id}/statement`

## Detalhes de Implementação

### Password Hashing
- Usa `passlib` com `bcrypt` para hash seguro de senhas
- Verificação com `verify_password()`

### Validação de Transações
- Depósitos: sempre aceitos (valor positivo)
- Saques: requerem saldo suficiente
- Valores sempre positivos (Pydantic `condecimal`)
- Tipo limitado a literal `["deposit", "withdraw"]`

### Response Models
- Separação clara entre `views/` (responses) e `schemas/` (requests)
- Usa `BaseModel.model_validate()` para converter Records do database
- Suporta datetime com timezone awareness
- Decimal para valores monetários

## Diferenças do Código Original

| Aspecto | Original | Adaptado |
|---------|----------|----------|
| Pasta de código | `app/` | `src/` |
| ORM | SQLAlchemy ORM | SQLAlchemy Tables |
| Database driver | aiosqlite | databases + aiosqlite |
| Password | sem hash específico | passlib + bcrypt |
| Gestão de dependências | requirements.txt | pyproject.toml + requirements.txt |
| Estrutura | plana | controllers/services/views/schemas/models |
| Schemas | únicos | separados (views vs schemas) |
