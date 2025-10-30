# API (Views e Endpoints)

Este documento fornece uma visão geral das views e endpoints da aplicação Finanpy. As views são responsáveis por processar as requisições HTTP, interagir com os modelos e renderizar os templates.

O projeto utiliza principalmente **Class-Based Views (CBVs)** do Django, que oferecem uma estrutura organizada e reutilizável para operações CRUD (Create, Read, Update, Delete).

## Endpoints Principais

A seguir estão os principais endpoints planejados para cada app. Note que a implementação detalhada ainda está em andamento.

### Autenticação (`users`)

- **`/login/`**: Página de login de usuários.
  - **View**: `LoginView` (customizada)
  - **Métodos**: `GET`, `POST`

- **`/logout/`**: Realiza o logout do usuário.
  - **View**: `LogoutView` (padrão do Django)
  - **Métodos**: `POST`

- **`/cadastro/`**: Página de cadastro de novos usuários.
  - **View**: `UserCreationView` (customizada)
  - **Métodos**: `GET`, `POST`

### Dashboard

- **`/`** (raiz, após login): Dashboard principal com o resumo financeiro.
  - **View**: `DashboardView`
  - **Métodos**: `GET`

### Contas (`accounts`)

- **`/accounts/`**: Lista todas as contas do usuário.
  - **View**: `AccountListView`
  - **Métodos**: `GET`

- **`/accounts/add/`**: Adiciona uma nova conta.
  - **View**: `AccountCreateView`
  - **Métodos**: `GET`, `POST`

- **`/accounts/<int:pk>/edit/`**: Edita uma conta existente.
  - **View**: `AccountUpdateView`
  - **Métodos**: `GET`, `POST`

- **`/accounts/<int:pk>/delete/`**: Exclui uma conta.
  - **View**: `AccountDeleteView`
  - **Métodos**: `POST`

### Categorias (`categories`)

- **`/categories/`**: Lista todas as categorias.
  - **View**: `CategoryListView`
  - **Métodos**: `GET`

- **`/categories/add/`**: Adiciona uma nova categoria.
  - **View**: `CategoryCreateView`
  - **Métodos**: `GET`, `POST`

- **`/categories/<int:pk>/edit/`**: Edita uma categoria.
  - **View**: `CategoryUpdateView`
  - **Métodos**: `GET`, `POST`

- **`/categories/<int:pk>/delete/`**: Exclui uma categoria.
  - **View**: `CategoryDeleteView`
  - **Métodos**: `POST`

### Transações (`transactions`)

- **`/transactions/`**: Lista todas as transações.
  - **View**: `TransactionListView`
  - **Métodos**: `GET`

- **`/transactions/add/`**: Adiciona uma nova transação.
  - **View**: `TransactionCreateView`
  - **Métodos**: `GET`, `POST`

- **`/transactions/<int:pk>/edit/`**: Edita uma transação.
  - **View**: `TransactionUpdateView`
  - **Métodos**: `GET`, `POST`

- **`/transactions/<int:pk>/delete/`**: Exclui uma transação.
  - **View**: `TransactionDeleteView`
  - **Métodos**: `POST`

*Observação: As URLs exatas e os nomes das views podem variar ligeiramente conforme a implementação avança.*
