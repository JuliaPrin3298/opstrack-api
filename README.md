# Guia Prático de Configuração do Pre-Commit

Este repositório contém a estrutura recomendada para configurar e utilizar hooks de **pre-commit** com **Flake8** em projetos Python, garantindo a padronização e a qualidade do código antes de cada commit.

---

## 🛠️ Pré-requisitos e Dependências

As dependências de desenvolvimento do projeto estão separadas no arquivo `requirements-dev.txt`.

### 1. Criar e ativar o ambiente virtual (opcional, mas recomendado)

```bash
python -m venv venv
# No Windows (PowerShell):
.\venv\Scripts\Activate
# No Linux/macOS:
source venv/bin/activate
```

### 2. Instalar as dependências de desenvolvimento

Instale o `pre-commit` e o `flake8` utilizando o arquivo de dependências de desenvolvimento:

```bash
pip install -r requirements-dev.txt
```

*(Caso utilize o projeto em produção, instale também as dependências principais com `pip install -r requirements.txt`).*

---

## ⚙️ Configuração do Pre-Commit

Com as dependências instaladas, é necessário ativar os hooks do Git na raiz do repositório:

```bash
pre-commit install
```

> **Nota:** Esse comando vincula o arquivo `.pre-commit-config.yaml` aos hooks internos do Git. A partir desse momento, toda vez que você executar `git commit`, as verificações do Flake8 serão executadas automaticamente.

---

## 🧪 Como Testar e Executar

### Execução Automática
Ao tentar realizar um commit, o `pre-commit` irá validar os arquivos modificados automaticamente:

```bash
git add .
git commit -m "feat: sua mensagem de commit"
```

Se o `flake8` encontrar erros de formatação ou estilo, o commit será **bloqueado** até que as inconsistências sejam corrigidas.

### Execução Manual
Para testar todos os arquivos do repositório manualmente sem precisar criar um commit:

```bash
pre-commit run --all-files
```

---

## 📁 Estrutura de Arquivos

* `.pre-commit-config.yaml` — Configuração dos hooks do pre-commit.
* `.flake8` — Regras de estilo e linting do Flake8.
* `requirements.txt` — Dependências do projeto.
* `requirements-dev.txt` — Dependências de desenvolvimento (`pre-commit`, `flake8`).
* `main.py` / `utils.py` — Código-fonte do projeto.
