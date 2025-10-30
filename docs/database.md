# Esquema do Banco de Dados

Este documento detalha a estrutura do banco de dados do Finanpy, descrevendo cada modelo e seus relacionamentos. O diagrama ERD (Entidade-Relacionamento) serve como uma referência visual para a arquitetura dos dados.

## Diagrama de Entidade-Relacionamento (ERD)

O diagrama abaixo ilustra as principais entidades do sistema e como elas se conectam.

erDiagram

    USERS {
        int id PK
        string email
        string password
        datetime created_at
        datetime updated_at
    }

    PROFILES {
        int id PK
        string full_name
        string phone
        int user_id FK
        datetime created_at
        datetime updated_at
    }

    ACCOUNTS {
        int id PK
        string name
        decimal balance
        int user_id FK
        datetime created_at
        datetime updated_at
    }

    CATEGORIES {
        int id PK
        string name
        string type  // entrada ou saída
        int user_id FK
        datetime created_at
        datetime updated_at
    }

    TRANSACTIONS {
        int id PK
        string description
        decimal amount
        date date
        int account_id FK
        int category_id FK
        int user_id FK
        datetime created_at
        datetime updated_at
    }

    USERS ||--o{ PROFILES : has
    USERS ||--o{ ACCOUNTS : owns
    USERS ||--o{ CATEGORIES : owns
    USERS ||--o{ TRANSACTIONS : makes
    ACCOUNTS ||--o{ TRANSACTIONS : includes
    CATEGORIES ||--o{ TRANSACTIONS : classifies

## Descrição dos Modelos

### 1. `User` (App: `users`)

Representa um usuário do sistema. É o modelo de autenticação principal, customizado para usar o e-mail como campo de login.

- **`email`**: E-mail único do usuário (usado para login).
- **`password`**: Senha hash para autenticação.

### 2. `Profile` (App: `profiles`)

Armazena informações adicionais e não obrigatórias sobre o usuário.

- **`user`**: Relacionamento `OneToOne` com o modelo `User`.
- **`full_name`**: Nome completo do usuário.
- **`phone`**: Número de telefone.

### 3. `Account` (App: `accounts`)

Representa uma conta bancária ou carteira do usuário (ex: "Carteira", "Conta Corrente").

- **`user`**: Relacionamento `ForeignKey` com o modelo `User`, indicando o proprietário da conta.
- **`name`**: Nome da conta.
- **`balance`**: Saldo atual da conta.

### 4. `Category` (App: `categories`)

Define as categorias para classificar as transações.

- **`user`**: Relacionamento `ForeignKey` com o modelo `User`.
- **`name`**: Nome da categoria (ex: "Alimentação", "Salário").
- **`type`**: Tipo da categoria, podendo ser "entrada" (receita) ou "saída" (despesa).

### 5. `Transaction` (App: `transactions`)

Modela uma transação financeira, que pode ser uma entrada ou uma saída.

- **`user`**: Relacionamento `ForeignKey` com o modelo `User`.
- **`account`**: Relacionamento `ForeignKey` com o modelo `Account`, indicando de qual conta a transação faz parte.
- **`category`**: Relacionamento `ForeignKey` com o modelo `Category`, classificando a transação.
- **`description`**: Descrição da transação.
- **`amount`**: Valor da transação.
- **`date`**: Data em que a transação ocorreu.
