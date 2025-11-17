# Sector Education

Sistema de gerenciamento educacional desenvolvido com Django para administração de alunos e cursos.

## 📋 Pré-requisitos

- Python 3.8 ou superior
- Django 4.2.25 ou superior

## 🚀 Como executar o projeto

### 1. Clone ou navegue até o diretório do projeto

```bash
cd /home/johnny/Documentos/sector-education
```

### 2. Instale as dependências (se necessário)

```bash
pip install django
```

### 3. Execute as migrações do banco de dados

```bash
python3 manage.py makemigrations
python3 manage.py migrate
```

### 4. Crie um superusuário (caso ainda não exista)

```bash
python3 manage.py createsuperuser
```

**Credenciais padrão já configuradas:**
- **Usuário:** admin
- **Senha:** admin123
- **Email:** admin@example.com

### 5. Inicie o servidor de desenvolvimento

```bash
python3 manage.py runserver
```

O servidor estará disponível em: **http://127.0.0.1:8000/**

### 6. Para parar o servidor

Pressione **Ctrl + C** no terminal

---

## 🌐 Rotas e Páginas Disponíveis

### Painel Administrativo

**URL:** http://127.0.0.1:8000/admin/

**Descrição:** Interface administrativa completa do Django para gerenciar:
- Cadastro, edição e exclusão de **Alunos**
- Cadastro, edição e exclusão de **Cursos**
- Relacionamento entre alunos e cursos (matrícula)
- Gerenciamento de usuários e permissões

**Credenciais de acesso:**
- Usuário: `admin`
- Senha: `admin123`

**Funcionalidades:**
- Busca de alunos por nome, sobrenome ou email
- Busca de cursos por título
- Associação de múltiplos cursos a um aluno
- Visualização de alunos matriculados em cada curso

---

### Lista de Alunos

**URL:** http://127.0.0.1:8000/alunos/

**Descrição:** Página pública que exibe todos os alunos cadastrados no sistema.

**Informações exibidas:**
- Nome completo do aluno
- Email de contato
- Lista de cursos em que está matriculado
- Contador de alunos cadastrados

**Funcionalidades:**
- Link de navegação para a lista de cursos
- Exibição organizada com estilo visual (fundo verde claro)
- Mensagem quando não há alunos cadastrados

---

### Lista de Cursos

**URL:** http://127.0.0.1:8000/cursos/

**Descrição:** Página pública que exibe todos os cursos oferecidos.

**Informações exibidas:**
- Título do curso
- Descrição do curso (ou mensagem padrão se não houver)
- Total de alunos matriculados em cada curso

**Funcionalidades:**
- Link de navegação para a lista de alunos
- Exibição organizada com estilo visual (fundo azul claro)
- Mensagem quando não há cursos cadastrados

---

## 📁 Estrutura do Projeto

```
sector-education/
├── config/                      # Configurações do Django
│   ├── __init__.py
│   ├── settings.py             # Configurações principais do projeto
│   ├── urls.py                 # URLs principais do projeto
│   └── wsgi.py                 # Configuração WSGI
│
├── core/                        # Aplicação principal
│   ├── migrations/             # Migrações do banco de dados
│   ├── __init__.py
│   ├── admin.py                # Configuração do painel admin
│   ├── apps.py                 # Configuração da aplicação
│   ├── models.py               # Modelos: Aluno e Curso
│   ├── urls.py                 # URLs da aplicação core
│   └── views.py                # Views: AlunoListView e CursoListView
│
├── templates/                   # Templates HTML
│   └── core/
│       ├── lista_alunos.html   # Template da lista de alunos
│       └── lista_cursos.html   # Template da lista de cursos
│
├── db.sqlite3                   # Banco de dados SQLite
├── manage.py                    # Script de gerenciamento Django
└── README.md                    # Este arquivo
```

---

## 🗄️ Modelos de Dados

### Curso
- **titulo** (CharField): Título do curso (máx. 200 caracteres)
- **descricao** (TextField): Descrição do curso (opcional)

### Aluno
- **nome** (CharField): Primeiro nome (máx. 100 caracteres)
- **sobrenome** (CharField): Sobrenome (máx. 100 caracteres)
- **email** (EmailField): Email único do aluno
- **cursos** (ManyToManyField): Relacionamento com os cursos matriculados

**Relacionamento:** Um aluno pode estar matriculado em vários cursos, e um curso pode ter vários alunos (Many-to-Many).

---

## 🛠️ Comandos Úteis

### Criar migrações após alterar modelos
```bash
python3 manage.py makemigrations
```

### Aplicar migrações ao banco de dados
```bash
python3 manage.py migrate
```

### Criar um novo superusuário
```bash
python3 manage.py createsuperuser
```

### Acessar o shell interativo do Django
```bash
python3 manage.py shell
```

### Verificar problemas no projeto
```bash
python3 manage.py check
```

### Executar testes
```bash
python3 manage.py test
```

### Coletar arquivos estáticos (produção)
```bash
python3 manage.py collectstatic
```

---

## 📝 Fluxo de Uso Recomendado

1. **Acesse o painel administrativo** (http://127.0.0.1:8000/admin/)
2. **Cadastre alguns cursos** através do admin
3. **Cadastre alguns alunos** através do admin
4. **Associe alunos aos cursos** usando a interface de edição de alunos
5. **Visualize a lista de alunos** (http://127.0.0.1:8000/alunos/)
6. **Visualize a lista de cursos** (http://127.0.0.1:8000/cursos/)

---

## 🎨 Características Visuais

- **Interface limpa e responsiva** com estilos CSS inline
- **Cores diferenciadas** para facilitar identificação:
  - Alunos: fundo verde claro (#f0fff0)
  - Cursos: fundo azul claro (#f0f8ff)
- **Links de navegação** entre páginas de alunos e cursos
- **Fonte sans-serif** para melhor legibilidade
- **Espaçamento adequado** entre elementos

---

## ⚙️ Configurações

### Idioma e Fuso Horário
- **Idioma:** Português do Brasil (pt-br)
- **Fuso horário:** America/Sao_Paulo

### Banco de Dados
- **Tipo:** SQLite3
- **Arquivo:** db.sqlite3 (na raiz do projeto)

### Modo Debug
- **DEBUG = True** (apenas para desenvolvimento)
- ⚠️ **Altere para False em produção**

---

## 📌 Observações

- Este projeto está configurado para **ambiente de desenvolvimento**
- A SECRET_KEY deve ser alterada em produção
- O banco SQLite é adequado para desenvolvimento, mas considere PostgreSQL ou MySQL para produção
- Certifique-se de criar um backup do banco de dados periodicamente

---

## 📄 Licença

Este projeto é de uso educacional.

---

## 👤 Autor

Desenvolvido como sistema de gerenciamento educacional.
