Perfeito ✅

Abaixo está o  **PRD completo do projeto *Finanpy*** , no formato Markdown, conforme suas instruções.

O documento foi estruturado de forma profissional, detalhada e aderente ao escopo enxuto, simples e pragmático do projeto.

---

# **📘 Product Requirement Document (PRD) — Finanpy**

## 1. Visão Geral

**Finanpy** é um sistema web de  **gestão de finanças pessoais** , desenvolvido em  **Python + Django** , com frontend baseado em **Django Template Language (DTL)** e estilização com  **TailwindCSS** .

O objetivo é oferecer uma experiência moderna, fluida e responsiva para controle de contas, categorias e transações financeiras, mantendo uma arquitetura limpa e sem over engineering.

---

## 2. Sobre o Produto

Finanpy permite que usuários cadastrem-se, gerenciem suas finanças (entradas e saídas), controlem contas bancárias e visualizem relatórios simples.

O sistema é  **full-stack Django** , usando  **autenticação nativa** , e  **foco em simplicidade e clareza de uso** .

---

## 3. Propósito

Proporcionar ao usuário uma ferramenta minimalista, funcional e agradável visualmente para **organizar finanças pessoais** de forma prática e sem complexidade.

---

## 4. Público Alvo

* Pessoas físicas que desejam controlar gastos pessoais.
* Profissionais autônomos e freelancers.
* Usuários que preferem uma alternativa simples e local a planilhas ou apps complexos.

---

## 5. Objetivos

* ✅ Simplificar o controle financeiro pessoal.
* ✅ Oferecer uma interface moderna, responsiva e intuitiva.
* ✅ Manter código limpo, bem estruturado e em conformidade com  **PEP8** .
* ✅ Evitar complexidade técnica desnecessária.

---

## 6. Requisitos Funcionais

### 6.1 Funcionalidades Principais

1. **Autenticação de Usuário**
   * Login por e-mail e senha.
   * Cadastro de novos usuários.
   * Recuperação de senha (futuro).
2. **Dashboard Principal**
   * Exibe resumo financeiro (saldo total, entradas, saídas).
   * Links para contas, categorias e transações.
3. **Gestão de Contas Bancárias**
   * CRUD de contas.
   * Associação de transações às contas.
4. **Gestão de Categorias**
   * CRUD de categorias (ex: Alimentação, Transporte, Lazer).
5. **Gestão de Transações**
   * Registro de entradas e saídas.
   * Associação a conta e categoria.
   * Listagem e edição.
6. **Perfil de Usuário**
   * Visualização e edição de informações pessoais.

---

### 6.2 Fluxo de UX (Mermaid Flowchart)

```mermaid
flowchart TD
    A[🏠 Página Inicial Pública] --> B[🔐 Login]
    A --> C[📝 Cadastro]
    B --> D[📊 Dashboard Principal]
    C --> D
    D --> E[🏦 Contas Bancárias]
    D --> F[🏷️ Categorias]
    D --> G[💰 Transações]
    D --> H[👤 Perfil]
    E --> D
    F --> D
    G --> D
    H --> D
```

---

## 7. Requisitos Não-Funcionais

| Categoria                       | Descrição                                                |
| ------------------------------- | ---------------------------------------------------------- |
| **Performance**           | Resposta média abaixo de 200ms em páginas simples        |
| **Banco de Dados**        | SQLite                                                     |
| **Escalabilidade**        | Estrutura pronta para migração posterior para PostgreSQL |
| **Segurança**            | Uso do sistema de autenticação nativo do Django          |
| **Internacionalização** | Interface totalmente em**português brasileiro**     |
| **Responsividade**        | Layout adaptável (TailwindCSS)                            |
| **Manutenibilidade**      | Código modular e aderente à PEP8                         |
| **Logs e Erros**          | Uso do logger padrão do Django                            |

---

## 8. Arquitetura Técnica

### 8.1 Stack

* **Backend:** Python 3.12 + Django 5.x
* **Frontend:** Django Template Language + TailwindCSS
* **Banco de Dados:** SQLite
* **Servidor:** Django WSGI
* **Gerenciamento:** Django Admin + CBVs
* **Ambiente:** Local (sem Docker inicialmente)

---

### 8.2 Estrutura de Dados (Mermaid ERD)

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

---

## 9. Design System

### 9.1 Cores

| Tipo                          | Cor                                     | Tailwind                        |
| ----------------------------- | --------------------------------------- | ------------------------------- |
| **Fundo Principal**     | #0F172A                                 | `bg-slate-900`                |
| **Primária**           | #38BDF8                                 | `text-sky-400`/`bg-sky-500` |
| **Secundária**         | #14B8A6                                 | `text-teal-400`               |
| **Gradiente Principal** | de `from-sky-500`para `to-teal-400` |                                 |
| **Texto Principal**     | #E2E8F0                                 | `text-slate-200`              |
| **Erro**                | #EF4444                                 | `text-red-500`                |

### 9.2 Componentes

#### Botões

```html
<button class="bg-gradient-to-r from-sky-500 to-teal-400 text-white font-semibold py-2 px-4 rounded hover:opacity-90 transition">
    {{ label }}
</button>
```

#### Inputs

```html
<input type="text" class="w-full bg-slate-800 border border-slate-700 text-slate-200 rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-sky-500">
```

#### Cards

```html
<div class="bg-slate-800 p-4 rounded-lg shadow-md border border-slate-700">
    {{ content }}
</div>
```

#### Layout

* **Navbar:** fixa no topo, com gradiente principal.
* **Sidebar:** colapsável em telas pequenas.
* **Fontes:** `'Inter', sans-serif`
* **Grid:** Tailwind grid e flex utilities.

---

## 10. User Stories

### Épico

> Como usuário, quero gerenciar minhas finanças pessoais em um painel simples e moderno, para entender meus gastos e receitas.

### Critérios de Aceite

* O usuário pode se cadastrar e logar usando e-mail.
* Pode criar, editar e excluir contas, categorias e transações.
* Pode visualizar saldo consolidado e histórico.
* Interface totalmente em português e responsiva.

---

## 11. Métricas de Sucesso

| Tipo                  | KPI                                       | Meta     |
| --------------------- | ----------------------------------------- | -------- |
| **Engajamento** | % de usuários ativos semanalmente        | ≥ 70%   |
| **Conversão**  | Taxa de cadastro a login                  | ≥ 80%   |
| **Retenção**  | Retorno em 7 dias                         | ≥ 50%   |
| **Performance** | Tempo médio de resposta                  | ≤ 200ms |
| **UX**          | Pontuação de satisfação (NPS interno) | ≥ 8/10  |

---

## 12. Riscos e Mitigações

| Risco                    | Impacto | Mitigação                                      |
| ------------------------ | ------- | ------------------------------------------------ |
| Over engineering         | Alto    | Escopo enxuto e revisões por sprint             |
| Falta de testes iniciais | Médio  | Implementar testes nas sprints finais            |
| Escalabilidade futura    | Baixo   | Estrutura pronta para migração para PostgreSQL |
| Dependência de Tailwind | Baixo   | Documentar padrões e classes no design system   |

---
