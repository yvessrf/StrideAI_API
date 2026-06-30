#  StrideAI API

O **StrideAI** é uma API assíncrona de alta performance desenvolvida para atletas e entusiastas de corrida de rua. O sistema gerencia treinos de corrida, calcula métricas de desempenho (como a conversão automática de pace decimal para o formato tradicional de minutos/segundos) e integra de forma assíncrona com o **Google Gemini 2.5** para fornecer feedbacks e análises fisiológicas personalizadas baseadas nos dados de distância, tempo e frequência cardíaca (BPM).

##  Tecnologias Utilizadas

* **FastAPI:** Framework Python moderno, de alta performance (baseado em Starlette e Pydantic) com suporte nativo a operações assíncronas.
* **SQLModel / SQLAlchemy:** ORM moderno que unifica modelos de banco de dados e schemas de validação.
* **PostgreSQL:** Banco de dados relacional robusto utilizado para persistência e agregações analíticas.
* **Google GenAI SDK:** Integração oficial com o modelo `gemini-2.5-flash` para geração de IA generativa em tempo real.
* **JWT (JSON Web Tokens):** Sistema de autenticação e autorização seguro baseado em OAuth2.
* **Docker & Docker Compose:** Containerização completa da aplicação e do banco de dados para garantir portabilidade e consistência ambiental.

---

## Arquitetura e Padrões de Projeto (Design Patterns)

O projeto foi construído seguindo princípios de **Clean Architecture** e **SOLID**, garantindo o desacoplamento de infraestrutura e facilitando a manutenção e a escalabilidade do sistema.

### Camadas do Sistema

* **Routers (Camada de Apresentação):** Endpoints HTTP puros que recebem requisições, validam payloads via Pydantic e injetam dependências de segurança (JWT). Esta camada não possui regras de negócio ou lógica de persistência.
* **Services (Camada de Domínio / Regras de Negócio):** Centraliza toda a inteligência da aplicação. É onde os cálculos matemáticos complexos ocorrem e onde as chamadas assíncronas para os provedores de IA são coordenadas.
* **Repositories (Camada de Acesso a Dados):** Isolamento da persistência através do *Repository Pattern*, garantindo que as regras de negócio fiquem agnósticas à infraestrutura do banco de dados.
* **Models / Schemas (Camada de Entidades):** Separação entre entidades de persistência no banco (SQLModel) e contratos de entrada/saída de dados da API (Pydantic), utilizando propriedades computadas dinamicamente para formatação.

---

## Principais Diferenciais Técnicos (Foco em Produção)

* **Otimização de Queries (Agregações no PostgreSQL):** O endpoint de estatísticas (`/workouts/stats`) processa métricas volumosas diretamente na camada do banco utilizando funções nativas (`SUM`, `AVG`, `COUNT`), evitando gargalos de memória na API (Memory Bloat).
* **Tratamento de Exceções e Resiliência:** Validação rígida de payloads para evitar falhas críticas de runtime, como erros de divisão por zero (`ZeroDivisionError`) no cálculo do ritmo de corrida.
* **Concorrência Assíncrona:** Arquitetura 100% `async/await` desde a recepção da rota, passando pela sessão do banco de dados (`AsyncSession`), até a requisição HTTP externa para os servidores do Google Gen

## Como Rodar o Projeto

### Pré-requisitos
* Docker instalado
* Docker Compose instalado
* Uma chave de API do Google AI Studio (`GEMINI_API_KEY`)

### Passo a Passo

1. Clone o repositório para sua máquina local:
   ```bash
   git clone [https://github.com/yvessrf/strideai-api.git](https://github.com/yvessrf/strideai-api.git)
   cd strideai-api