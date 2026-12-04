# Nome do projeto

> Substitua este título e esta descrição pelas informações do seu projeto.

Descreva brevemente o objetivo da aplicação, o problema que ela resolve e o
público ao qual se destina.

## Tecnologias

- Vue.js 3;
- Vite;
- Vue Router;
- Bootstrap 5;
- Bootstrap Icons;
- Axios;
- FastAPI e SQLite.

## Pré-requisitos

Antes de iniciar, verifique se estão instalados:

- [Node.js](https://nodejs.org/);
- npm;
- [Git](https://git-scm.com/);
- [Visual Studio Code](https://code.visualstudio.com/), recomendado.

O projeto utiliza o Node.js `22.18.0`, definido no arquivo `.nvmrc`.

```bash
node --version
npm --version
git --version
```

Caso utilize NVM no Linux ou macOS:

```bash
nvm install
nvm use
```

No Windows com `nvm-windows`:

```powershell
nvm install 22.18.0
nvm use 22.18.0
```

## Instalação

Clone o repositório:

```bash
git clone URL-DO-REPOSITORIO
```

Acesse o diretório e instale as dependências:

```bash
cd nome-do-projeto
npm install
```

## Execução

Inicie o servidor de desenvolvimento:

```bash
npm run dev
```

O terminal apresentará o endereço local da aplicação, normalmente:

```text
http://localhost:5173
```

Outros comandos disponíveis:

```bash
npm run format
npm run lint
npm run build
npm run preview
```

## API FastAPI

A API fica na pasta `backend` e utiliza SQLite. Na primeira inicialização, o
banco `backend/hotel_pet.db` é criado com os tutores e pets de exemplo do
arquivo `db.json`.

Crie e ative um ambiente virtual e instale as dependências:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Inicie a API a partir da pasta `backend`:

```powershell
python -m uvicorn app.main:app --reload
```

A API estará em `http://localhost:8000`; a documentação interativa fica em
`http://localhost:8000/docs`.

| Método | Endpoint | Operação |
| --- | --- | --- |
| `GET` | `/tutores` | Listar tutores (`listartutores`) |
| `GET` | `/pets` | Listar pets (`listarpets`) |
| `GET` | `/tutores/{id}` | Consultar tutor por ID (`consultartutor`) |
| `GET` | `/pets/{id}` | Consultar pet por ID (`consultarpet`) |

Os caminhos `/listartutores`, `/listarpets`, `/consultartutor/{id}` e
`/consultarpet/{id}` também estão disponíveis com os nomes literais da
atividade.

Os pets possuem uma chave estrangeira `tutor_id` ligada à tabela `tutores`.
Na resposta JSON, ela é apresentada como `tutorId`, mantendo o formato do
`db.json`. IDs inexistentes retornam HTTP `404`.

## Estrutura do projeto

A aplicação organiza páginas, componentes, serviços, rotas e estilos por
responsabilidade.

Consulte o [guia de estrutura do projeto](./docs/estrutura-projeto.md).

## Documentação

- [Como utilizar o template](./docs/como-utilizar-template.md);
- [Estrutura do projeto](./docs/estrutura-projeto.md);
- [Guia de padronização do código](./docs/guia-padronizacao-codigo.md);
- [Validação do projeto](./docs/validacao-template.md).

## Contribuição

Para contribuir:

1. faça um fork, caso não possua acesso direto ao repositório;
2. clone o repositório ou seu fork;
3. crie uma branch para a alteração;
4. desenvolva e teste a funcionalidade;
5. execute a formatação, o lint e o build;
6. crie um commit com uma mensagem descritiva;
7. envie a branch ao GitHub;
8. abra um Pull Request.

```bash
git switch -c feat/nome-da-funcionalidade
npm run format
npm run lint
npm run build
git add .
git commit -m "feat: adiciona nova funcionalidade"
git push origin feat/nome-da-funcionalidade
```

## Origem do template

Este projeto foi iniciado a partir do
[Template Vue.js com Bootstrap](https://github.com/ifc-dev-web2/tec-vue-bootstrap-template),
desenvolvido pelo
[Prof. Cristofer Sousa](https://github.com/cristofersousa) para atividades de
Desenvolvimento Web do Instituto Federal Catarinense — Campus Araquari.

## Licença

Consulte os termos de utilização no arquivo [LICENSE](LICENSE).
