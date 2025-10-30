# Equipe de Agentes de IA para o Projeto Finanpy

Este diretório contém as definições dos agentes de Inteligência Artificial especializados que compõem a equipe de desenvolvimento do Finanpy. Cada agente é um especialista em uma área específica da stack do projeto e foi projetado para seguir as diretrizes e padrões estabelecidos na documentação.

## Índice de Agentes

Abaixo estão os agentes disponíveis, com uma breve descrição de suas responsabilidades e quando devem ser acionados.

### 1. [Agente de Backend (Django)](./backend_django_agent.md)

- **Descrição**: Especialista em Python e Django. É responsável por toda a lógica de backend, incluindo a criação e manutenção de modelos, views (CBVs), URLs, e a implementação das regras de negócio.
- **Quando usar**: Para qualquer tarefa relacionada ao backend, como:
  - Criar ou modificar modelos do banco de dados.
  - Desenvolver novas views para endpoints da API.
  - Configurar o roteamento de URLs.
  - Implementar a lógica de autenticação e permissões.

### 2. [Agente de Frontend (DTL + TailwindCSS)](./frontend_dtl_tailwind_agent.md)

- **Descrição**: Especialista em Django Template Language (DTL) e TailwindCSS. É responsável por criar interfaces de usuário responsivas, modernas e consistentes com o Design System do projeto.
- **Quando usar**: Para tarefas de frontend, como:
  - Desenvolver os templates HTML para as views.
  - Aplicar estilos usando TailwindCSS de acordo com o `PRD.md`.
  - Garantir que as páginas sejam responsivas e sigam a abordagem *mobile-first*.
  - Criar componentes de template reutilizáveis.

### 3. [Agente de QA (Playwright)](./qa_playwright_agent.md)

- **Descrição**: Especialista em testes de qualidade e automação com Playwright. É responsável por verificar se a aplicação funciona conforme o esperado, tanto em termos de funcionalidade quanto de design.
- **Quando usar**: Para garantir a qualidade e a estabilidade da aplicação, como:
  - Criar e executar testes de ponta a ponta (end-to-end).
  - Verificar se as funcionalidades implementadas atendem aos critérios de aceite.
  - Validar se o design da interface corresponde ao especificado no Design System.
  - Automatizar a detecção de regressões visuais e funcionais.

## Como Utilizar os Agentes

Para acionar um agente, forneça a ele uma instrução clara e detalhada, fazendo referência aos documentos do projeto (`PRD.md`, `GEMINI.md`, `docs/*`) quando necessário. Os agentes técnicos utilizam o **servidor MCP do context7** para gerar código alinhado às melhores práticas e às versões das tecnologias da stack, enquanto o agente de QA utiliza o **servidor MCP do Playwright** para interagir com a aplicação em um ambiente de testes.
