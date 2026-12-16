# HairFlow
HairFlow é uma solução para salão de cabelo com fluxos organizados para agendamento e organização de agenda.

## 1. Projeto

**Pré-Requisitos:**
- Docker & Docker Compose
- Make

### 1.1 Sobre o ambiente

Este projeto visa constituir três serviços para gerenciamento do produto final:
- Banco de dados `PostgreSQL` na sua versão 16. (`Done!`)
- Backend (API) com uso FastAPI com versão do Python 3.15. (`Done!`)
- Frontend (WEB) com uso do VueJs com a versão do node 22 (`Loading ...`). 

### 1.2 Sobre a construção do projeto

Foi identificado, a partir dos requisitos compatilhados algumas funcionalidades importante para o projeto.
A primeira e mais importante, é o fluxo de agendamento. Foi pensado em como seria o comportamento das telas sem pensar em código!

![Fluxo de negócio](docs/images/flow_schedule.png)

A partir desse entendimento, foi rascunhado um exemplo de como seria esse fluxo de forma usual e simples para o cliente.

![Telas de agendamento](docs/images/inital_pages.png)

Assim, obtivemos um diagrama de sequência da solução para criação de agendamentos:

![Diagrama de sequência](docs/images/fluxo_criar_agendamento.png)

E, a solução de sugestão de alteração para os agendamentos semanais ficaram em uma solução segregada. Pois, levamos em conta que é sugestão.

![Diagrama de sequência](docs/images/fluxo_sugestao_alterar_agendamento.png)

A segunda parte a ser tratada, foi o fluxo de alteração juntamente com o fluxo de detalhes. 

![Fluxo de negócio 2](docs/images/flow_reschedule.png)

Após isso tive o pensamento do seguinte esboço para compor a tela.

![Telas de reagendamento](docs/images/fluxo_ver_alterar_agendamento.png)

E, assim levantei o diagrama de sequência para compor essa funcionalidade.

![Diagrama de sequência](docs/images/fluxo_alterar_agendamento.png)

Sobre a parte operacional, segue o esboço da solução usual.

![Telas de operacional](docs/images/flow_operacional.png)


### 1.3 Sobre o modelo de dados

Foi pensado para esse projeto um modelo de dados onde fosse possível contemplar Cliente, Profissional, Produto, Agenda e Ordem de Serviço.

![Modelo de dados](docs/images/modelagem_dados.png)

### 1.4 Sobre o Backend

O backend foi construido como um sistema modular, onde são divididas as funcionalidades por modulos de Conta, Operacional, e de Agendamento. 

A ideia de utilizar essa estrutura é possíbilitar que a aplicação escale e possa se segragar mais facilmente em um futuro onde o projeto tende a crescer e facilmente pode virar microserviços.

```shell
.
├── bin
│   └── entrypoint.sh
└── src
    ├── alembic.ini
    ├── hairflow
    │   ├── core
    │   │   ├── database.py
    │   │   ├── models.py
    │   │   ├── security.py
    │   │   ├── seeds.py
    │   │   └── settings.py
    │   ├── __init__.py
    │   ├── main.py
    │   └── modules
    │       └── operations
    │           ├── controllers
    │           │   ├── schemas
    │           │   │   ├── hairdresser_schema.py
    │           │   │   └── product_schema.py
    │           │   └── v1
    │           │       ├── hairdresser_controller.py
    │           │       └── product_controller.py
    │           ├── domain
    │           │   ├── hairdresser_domain.py
    │           │   └── product_domain.py
    │           ├── factories
    │           │   ├── hairdresser_factory.py
    │           │   └── product_factory.py
    │           ├── __init__.py
    │           ├── repositories
    │           │   ├── hairdresser_repository.py
    │           │   └── product_repository.py
    │           └── services
    │               ├── hairdressers
    │               │   ├── creator_service.py
    │               │   └── lister_all_service.py
    │               └── products
    │                   ├── creator_service.py
    │                   └── lister_all_service.py
    ├── migrations
    │   ├── env.py
    │   ├── README
    │   ├── script.py.mako
    │   └── versions
    │       └── 0001_d4131ab8ef10_create_hairflow_tables.py
    ├── pyproject.toml
    └── requirements.txt
```

- Cada modulo, tem sua estrutura em `domain -> factory -> repository -> service -> controller`, assim deixando o maximo possível desacoplado.
- Em `core` podemos ver o que é de uso universal, como a estrutura de `models` o relacionamento do banco de dados que é compartilhada entre todos.
- Mesmo que os modulos usem o mesmo modelo, cada um tem sua implementação.

### 1.6 Sobre o Frontend

O projeto não foi construidos as telas, ainda em fase de desenvolvimento :(.

### 1.5 Sobre o Ambiente

Antes de subir o projeto `Banco de dados` e `Backend`, faça a seguinte configuração:

```shell
cd api/srv
mv .env.example .env
```

Agora, após criar o arquivo .env no projeto, garanta que tem a varivel do banco de dados nele:

```
# .env
DATABASE_URL = 'postgresql+asyncpg://docker:password@hairflow_db:5432/hairflow'
```

Vou deixar exposto aqui, pois o ambiente não é produtivo, e para fins de auxilio no setup deixo exposto a `env`.

Agora, garanta em retornar a raiz desse projeto, já que percorremos até `cd api/src/`. E rode o comando:

```shell
make up
```

Após isso, espere a API subir e rode o comando `Seed`

```shell
make seed
```

Ele irá criar Produtos, Profissional e um Usuário. Caso queira criar seu próprio usuário, use a doc em `http://localhost:3030/docs#/`

