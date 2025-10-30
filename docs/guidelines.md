# Diretrizes e Padrões do Projeto

Este documento descreve as diretrizes, padrões e convenções adotadas no projeto Finanpy para garantir um código limpo, consistente e de fácil manutenção.

## 1. Estrutura do Projeto

O projeto segue a estrutura padrão do Django, com uma separação clara de responsabilidades em "apps" modulares:

- **`core`**: App principal, responsável pelas configurações globais (`settings.py`), roteamento principal (`urls.py`) e pontos de entrada do servidor (`asgi.py`, `wsgi.py`).

- **Apps de Funcionalidade**: Cada app representa uma entidade de domínio específica:
  - `users`: Gerencia o modelo de usuário customizado e a autenticação.
  - `profiles`: Armazena informações adicionais do perfil do usuário.
  - `accounts`: Modela as contas bancárias do usuário.
  - `categories`: Define as categorias de transações (receitas e despesas).
  - `transactions`: Modela as transações financeiras.

- **`venv`**: Diretório do ambiente virtual do Python, contendo as dependências do projeto.

- **`docs`**: Contém toda a documentação do projeto.

## 2. Convenções de Código

- **Estilo de Código**: O código Python deve seguir rigorosamente as convenções da **PEP 8**.
- **Nomenclatura**:
  - **Modelos**: Nomes em `PascalCase` no singular (ex: `Transaction`, `UserProfile`).
  - **Views**: Nomes em `PascalCase` para Class-Based Views (CBVs) (ex: `TransactionListView`).
  - **Templates**: Nomes em `snake_case` (ex: `transaction_list.html`).
  - **URLs**: Nomes de rotas em `snake_case` (ex: `transaction-list`).
- **Comentários**: Comentários devem ser usados para explicar o *porquê* de uma lógica complexa, não o *o quê*. O código deve ser o mais autoexplicativo possível.

## 3. Arquitetura e Padrões

- **Arquitetura**: O projeto adota uma arquitetura **full-stack com Django**, utilizando o **Django Template Language (DTL)** para a renderização do frontend.
- **Views**: Damos preferência ao uso de **Class-Based Views (CBVs)** por sua reutilização e estrutura organizada (`ListView`, `CreateView`, `UpdateView`, `DeleteView`).
- **Modelos**: Os modelos devem ser concisos e representar claramente as entidades de dados. A lógica de negócios complexa deve ser evitada nos modelos.
- **Templates**: Os templates são estilizados com **TailwindCSS**. Componentes reutilizáveis devem ser criados como `includes` para manter o código DRY (Don't Repeat Yourself).

## 4. Frontend

- **Estilização**: **TailwindCSS** é a única framework de CSS utilizada. As classes devem ser aplicadas diretamente no HTML.
- **Responsividade**: O layout deve ser construído com uma abordagem *mobile-first*, garantindo a adaptabilidade em diferentes tamanhos de tela.
- **Componentes**: Componentes de UI comuns (botões, cards, inputs) seguem o **Design System** definido no `PRD.md` para manter a consistência visual.

## 5. Banco de Dados

- **Banco de Dados**: Utilizamos **SQLite** para desenvolvimento local devido à sua simplicidade.
- **Migrations**: Qualquer alteração nos modelos (`models.py`) deve ser acompanhada pela criação de um novo arquivo de migração (`python manage.py makemigrations`) e sua aplicação (`python manage.py migrate`).
