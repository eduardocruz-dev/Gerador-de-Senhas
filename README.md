# Gerador de Senhas

Aplicativo desktop Windows para gerar, salvar e consultar credenciais
localmente. Ele foi criado com Python e PySide6, não depende de servidor e
mantém as senhas salvas em um banco SQLite protegido por criptografia Fernet.

## Funcionalidades

- Geração de senhas com tamanho entre 4 e 128 caracteres.
- Letras minúsculas e números sempre disponíveis.
- Opções para incluir letras maiúsculas e caracteres especiais (`!@#$%?&`).
- Salvamento de site, login e senha.
- Consulta e filtro por site.
- Edição de login e senha já cadastrados.
- Cópia da senha selecionada para a área de transferência.
- Exclusão de registros com confirmação.

## Requisitos

- Windows com suporte ao DPAPI.
- Python 3.14 ou superior.
- Dependências listadas em `requirements.txt`.

## Instalação e execução

No PowerShell, a partir da raiz do projeto:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python app.py
```

O banco e a chave de criptografia são criados automaticamente na primeira
execução.

## Criar o executável Windows

Com o ambiente virtual ativado, instale o PyInstaller e execute o script de
build a partir da raiz do projeto:

```powershell
python -m pip install pyinstaller
python build.py
```

O executável será criado em `dist/GeradorSenhas.exe`. O processo inclui a
pasta `interface/`, mas não inclui `database/`, o banco, a chave ou os logs.
Esses arquivos são criados ou usados ao lado do executável em tempo de
execução. As pastas `build/` e `dist/` são artefatos locais e não devem ser
versionadas.

## Como usar

1. Abra a aba **Gerador de Senhas**.
2. Informe o site e o login.
3. Escolha o tamanho e, se quiser, habilite letras maiúsculas e caracteres
   especiais.
4. Clique em **Gerar Senha** e depois em **Salvar**.
5. Na aba **Senhas Cadastradas**, pesquise, selecione e edite registros ou
   use **Copiar Senha** e **Deletar**.

Se o tamanho ficar vazio ou inválido, o gerador usa 12 caracteres. Para salvar
um registro, site, login e senha precisam estar preenchidos.

## Segurança e armazenamento

Os dados ficam somente no computador local:

| Arquivo | Finalidade |
| --- | --- |
| `database/gerador_senhas.db` | Banco SQLite com os registros. |
| `database/gerador_senhas.key` | Chave Fernet protegida pelo Windows DPAPI. |
| `gerador_senhas.log` | Log de operações e erros. |

As senhas são geradas com `secrets`, armazenadas criptografadas e
descriptografadas apenas para exibição e cópia. A chave Fernet é protegida
com o DPAPI antes de ser salva no arquivo `.key`; ela não fica mais em texto
Fernet puro no disco.

### Backup e migração da chave

Antes da primeira execução desta versão, faça uma cópia do arquivo
`database/gerador_senhas.key` atual em um cofre ou backup criptografado. Não
salve essa cópia no Git, em uma pasta pública ou em um serviço sem criptografia.

Na primeira execução, uma chave Fernet antiga é automaticamente convertida
para um blob protegido pelo DPAPI sem trocar a chave nem recriptografar o
banco. Depois da conversão, faça backup conjunto de
`database/gerador_senhas.db` e `database/gerador_senhas.key`. Esse backup pode
ser restaurado na mesma instalação/conta do Windows; o blob DPAPI não é um
formato portátil para outro computador.

Para recuperar os dados em outro computador, mantenha também uma cópia de
recuperação da chave Fernet em um cofre criptografado separado. Sem a chave,
as senhas salvas não podem ser recuperadas. Não compartilhe nem versione
qualquer cópia da chave.

## Estrutura do projeto

```text
app.py                    # Ponto de entrada e inicialização do banco
view/gerador.py           # Janela principal e regras da interface
database/database.py      # SQLite, CRUD e criptografia Fernet
components/components.py  # Caixas de mensagem e confirmação
build.py                  # Geração do executável com PyInstaller
interface/ui/main.ui     # Layout visual criado no Qt Designer
interface/main.py         # Interface Python gerada a partir do .ui
interface/icons/          # Ícones usados pela aplicação
requirements.txt          # Dependências de execução
pyproject.toml            # Metadados e dependências do projeto
tests/                    # Testes de criptografia e build
```

### Fluxo principal

`app.py` prepara a pasta `database/`, cria a tabela se necessário e abre a
janela `Gerador_Senhas`. A janela usa `Database` para executar as operações de
salvar, listar, pesquisar, atualizar e excluir. Antes de gravar, a senha passa
por Fernet; ao ler, ela é descriptografada para a tabela. A chave Fernet é
protegida e recuperada pelo DPAPI do Windows.

## Desenvolvimento

Para executar os testes automatizados:

```powershell
python -m unittest discover -s tests -v
```

Para verificar se os módulos Python compilam sem erros:

```powershell
python -m compileall app.py build.py components database interface view tests
```

Os testes cobrem a proteção DPAPI da chave Fernet, a recuperação de senhas
após reabrir o banco, a migração de chaves antigas e a limpeza segura dos
artefatos de build. Também é recomendável abrir o aplicativo e testar a
geração, o salvamento, a pesquisa, a edição, a cópia e a exclusão de um
registro de teste.

Se o layout for alterado no Qt Designer, edite `interface/ui/main.ui` e gere
novamente `interface/main.py`:

```powershell
pyside6-uic interface/ui/main.ui -o interface/main.py
```

## Licença

Este projeto está licenciado sob a licença MIT. Consulte o arquivo
[`LICENSE`](LICENSE) para ver os termos completos.
