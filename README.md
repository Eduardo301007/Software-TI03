# 🏫 Sistema de Gestão Escolar

Sistema desktop desenvolvido em Python para gestão administrativa de uma 
instituição de ensino, com interface gráfica e banco de dados relacional. 
Projeto acadêmico desenvolvido durante o curso técnico de Informática (Senac-SP).

## 📋 Sobre o projeto

O sistema permite o gerenciamento de alunos, funcionários e produtos de uma 
escola, com autenticação de usuários e controle de acesso diferenciado por 
perfil (Aluno, Funcionário e Secretaria). Cada perfil possui permissões e 
telas específicas de acordo com seu nível de acesso.

## ⚙️ Funcionalidades

- 🔐 **Login com autenticação** por e-mail e senha
- 👥 **Controle de acesso por perfil**: Aluno, Funcionário e Secretaria
- 📚 **Gestão de alunos**: cadastro e consulta de dados acadêmicos
- 👷 **Gestão de funcionários**: cadastro, cargos e informações de trabalhadores
- 🛒 **Módulo de vendas**: controle de produtos e transações
- 🗄️ **Banco de dados relacional** (MySQL) para armazenamento de todas as informações

## 🛠️ Tecnologias utilizadas

- **Python** — linguagem principal do projeto
- **Tkinter** — construção da interface gráfica (GUI)
- **MySQL** — banco de dados relacional
- **mysql-connector-python** — integração entre Python e MySQL

## 📁 Estrutura do projeto

| Arquivo | Responsabilidade |
|---|---|
| `login.py` | Tela de login e autenticação de usuários |
| `boasvindas.py` | Tela de boas-vindas após login |
| `descricao.py` | Descrição/detalhamento de dados |
| `niveldeacesso_alunos.py` | Tela e permissões do perfil Aluno |
| `niveldeacesso_funcionarios.py` | Tela e permissões do perfil Funcionário |
| `niveldeacesso_secretaria.py` | Tela e permissões do perfil Secretaria |
| `tabela_alunos.py` | Gestão da tabela de alunos |
| `tabela_cargos.py` | Gestão da tabela de cargos |
| `tabela_produtos.py` | Gestão da tabela de produtos |
| `tabela_secretaria.py` | Gestão da tabela da secretaria |
| `tabela_trabalhador.py` | Gestão da tabela de trabalhadores |
| `vender.py` | Módulo de vendas |

## 🚀 Como executar

1. Clone o repositório:
```bash
   git clone https://github.com/Eduardo301007/Software-TI03.git
```
2. Instale as dependências:
```bash
   pip install mysql-connector-python
```
3. Configure um banco de dados MySQL local chamado `escola` com as tabelas 
   correspondentes (aluno, trabalhadores, secretaria, etc.)
4. Ajuste as credenciais de conexão no arquivo `login.py` conforme seu ambiente
5. Execute o sistema:
```bash
   python login.py
```

## 📌 Aprendizados e próximos passos

Este projeto foi minha primeira experiência integrando uma aplicação Python 
com banco de dados relacional e interface gráfica completa. Próximos passos 
que pretendo aplicar:

- [ ] Mover credenciais do banco de dados para variáveis de ambiente (`.env`)
- [ ] Substituir caminhos de arquivo fixos por caminhos relativos
- [ ] Adicionar validações de formulário mais robustas
- [ ] Criptografar senhas armazenadas no banco

## 👨‍💻 Autor

**Eduardo Santos**  
Estudante de Análise e Desenvolvimento de Sistemas — Fatec-SP  
[LinkedIn](https://www.linkedin.com/in/eduardosantos-183989340) | [GitHub](https://github.com/Eduardo301007)
