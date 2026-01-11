## Funcionalidades Implementadas

### Aluno

* Criar aluno
* Listar alunos
* Visualizar treinos vinculados a um aluno

### Instrutor

* Criar instrutor
* Listar instrutores

### Treino

* Aluno pode criar seus próprios treinos
* Instrutor pode criar treinos para um aluno
* Instrutor pode vincular treinos a alunos
* Listar todos os treinos cadastrados

---

## Persistência de Dados

Todos os dados do sistema são persistidos no arquivo:

```
data/dados_academia.json
```

Esse arquivo armazena:

* Alunos
* Instrutores
* Treinos
* Relacionamento entre alunos e treinos

A persistência é feita no **servidor**, garantindo que os dados permaneçam mesmo após a reinicialização da aplicação.

---

## Como Executar o Projeto

### 1️ Criar ambiente virtual

```bash
python -m venv .venv
```

### 2️ Ativar ambiente virtual

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / Mac**

```bash
source .venv/bin/activate
```

### 3️ Instalar dependências (usando uv)

```bash
uv pip install
uv sync
```

### 4️ Iniciar o servidor FastAPI

```bash
uvicorn app.main:app --reload
```

A API ficará disponível em:

```
http://127.0.0.1:8000
```

Documentação automática (Swagger):

```
http://127.0.0.1:8000/docs
```

---

## Executar Cliente Python

```bash
cd clients/python_client
python client_python.py
```

---

## Executar Cliente Java

```bash
cd clients/java_client
javac ClienteAcademia.java
java ClienteAcademia
```
