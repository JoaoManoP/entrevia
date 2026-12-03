![Entrevia — gestão integrada](docs/capa.png)

# Entrevia

Um caderno de operação para acompanhar quem está cuidando de cada pedido, em que situação ele se encontra e qual é a próxima ação. A demonstração inclui espaços de empresa, estudos e vida pessoal.

## Operação com banco de dados

O módulo de serviços roda em um servidor Python e grava as ordens em SQLite. Cada pessoa entra com credenciais próprias. Pessoas cadastradas na mesma equipe compartilham a fila e podem assumir ordens. O histórico registra autor, horário, situação, responsável e próxima ação.

### Executar o piloto local

Com Python 3.11 ou superior, abra um terminal na pasta do projeto:

```sh
cd operacao
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# No PowerShell, use .venv/Scripts/Activate.ps1
python -m pip install -r requirements.txt
python app.py atendimento oficina
python app.py tecnico oficina
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Abra http://127.0.0.1:8000 e entre pelo diálogo de autenticação do navegador. Abra uma ordem com cliente, serviço e próxima ação. Em outro perfil do navegador, entre como tecnico e atualize a ordem. A fila é recarregada ao abrir a página ou fechar uma ficha. Uma edição desatualizada gera aviso para reabrir a ordem.

Os usuários são provisionados pelo operador do servidor. Use nomes de login ASCII. O banco fica em ~/.entrevia/operacao.db; ENTREVIA_DB permite definir outro caminho. Para copiar a base do piloto, encerre o servidor antes da cópia. Para uso em rede, configure HTTPS, restrição de tentativas de login e backup no servidor. A autenticação HTTP Basic depende de HTTPS fora de localhost. Esta etapa entrega execução local; o GitHub Pages continua servindo a demonstração estática.

## Experimentar a demonstração

Abra o arquivo index.html em um navegador moderno. A aplicação é autocontida e funciona sem instalação. Para servir por HTTP, execute `python -m http.server 8000` na pasta do projeto e acesse localhost na porta 8000.

1. Abra **Armários sob medida** e confira a peça que impede a montagem.
2. Atualize a próxima ação, marque **Em andamento** e salve. Confira a mudança pelo filtro.
3. Troque para **Estudos** e crie uma revisão com responsável e próxima ação.
4. Recarregue a página para conferir a persistência no mesmo navegador.

## Publicação

A página inicial está na raiz. No GitHub Pages, selecione a publicação por branch e a pasta raiz da branch main.

## Escopo

Esta versão usa dados fictícios e armazenamento local do navegador. As áreas organizam registros. Na versão de demonstração, os registros são individuais. Reserva de estoque, conciliação financeira e ordens geradas a partir de orçamento estão no [planejamento](ROADMAP.md).
