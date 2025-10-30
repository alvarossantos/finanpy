# GEMINI.md - Contexto do Projeto Finanpy

## 1. Visão Geral do Projeto

**Finanpy** é um sistema web de **gestão de finanças pessoais** construído com **Python e Django**. O objetivo é fornecer uma ferramenta minimalista e moderna para que os usuários possam controlar suas finanças de forma simples e eficaz.

- **Stack Principal**: Python, Django, SQLite, Django Template Language (DTL) e TailwindCSS.
- **Foco**: Simplicidade, clareza de uso e uma interface de usuário agradável e responsiva.

## 2. Estrutura e Arquitetura

O projeto segue a arquitetura padrão do Django, com uma organização modular baseada em "apps":

- `core`: App central para configurações (`settings.py`) e roteamento principal (`urls.py`).
- `users`: Gerencia o modelo de usuário customizado e a autenticação.
- `profiles`: Armazena dados adicionais do perfil do usuário.
- `accounts`: Modela as contas bancárias.
- `categories`: Gerencia as categorias de transações (receitas/despesas).
- `transactions`: Modela as transações financeiras.

As views são desenvolvidas preferencialmente como **Class-Based Views (CBVs)**, e o frontend é renderizado com **Django Template Language (DTL)** e estilizado com **TailwindCSS**.

## 3. Modelo de Dados (Baseado no PRD)

O esquema do banco de dados (atualmente usando **SQLite**) é projetado da seguinte forma:

```mermaid
erDiagram
    USERS ||--o{ PROFILES : has
    USERS ||--o{ ACCOUNTS : owns
    USERS ||--o{ CATEGORIES : owns
    USERS ||--o{ TRANSACTIONS : makes
    ACCOUNTS ||--o{ TRANSACTIONS : includes
    CATEGORIES ||--o{ TRANSACTIONS : classifies

    USERS {
        int id PK
        string email
        string password
    }

    PROFILES {
        int id PK
        int user_id FK
        string full_name
    }

    ACCOUNTS {
        int id PK
        int user_id FK
        string name
        decimal balance
    }

    CATEGORIES {
        int id PK
        int user_id FK
        string name
        string type
    }

    TRANSACTIONS {
        int id PK
        int user_id FK
        int account_id FK
        int category_id FK
        string description
        decimal amount
        date date
    }
```

## 4. Funcionalidades Principais (Features)

- **Autenticação**: Cadastro e login de usuários com e-mail e senha.
- **Dashboard**: Visão geral do balanço financeiro.
- **CRUD de Contas**: Gerenciamento de contas bancárias/carteiras.
- **CRUD de Categorias**: Gerenciamento de categorias de despesas e receitas.
- **CRUD de Transações**: Registro de entradas e saídas financeiras, associadas a contas e categorias.

## 5. Diretrizes de Desenvolvimento

- **Código Limpo**: Seguir as convenções da **PEP 8**.
- **Estilo Frontend**: Utilizar as classes do **TailwindCSS** diretamente no HTML, seguindo o Design System definido no `PRD.md`.
- **Commits**: Manter um histórico de commits claro e semântico.
- **Documentação**: A pasta `docs/` contém a documentação detalhada e deve ser mantida atualizada.

## 6. Estado Atual do Projeto

O projeto está na fase inicial de desenvolvimento. A estrutura de apps foi criada e as dependências básicas do Django estão configuradas. Os modelos, views e templates ainda precisam ser implementados conforme o `PRD.md`.
