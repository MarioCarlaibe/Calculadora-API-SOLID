# Calculadora API SOLID

Evolução da Calculadora API com os princípios de Responsabilidade Única (SRP) e Aberto/Fechado (OCP) do módulo 7 da formação Python da Rocketseat. A API mantém as rotas das quatro calculadoras. A pasta `exercicios/` contém as duas soluções do [template oficial](https://github.com/rocketseat-education/py-desafio-modulo-7-template).

## Como executar

Abra o Git Bash na pasta `Calculadora-API-SOLID`. Com o `uv` instalado, crie a `.venv` com Python 3.12, instale as dependências e inicie a aplicação:

```bash
uv venv --python 3.12 --seed
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python run.py
```

Se você já tiver o Python 3.12 ou superior selecionado no terminal, pode usar `python -m venv .venv` no primeiro passo. No PowerShell, o comando de ativação é `.\.venv\Scripts\Activate.ps1`. No Linux ou macOS, use `source .venv/bin/activate`.

O servidor sobe em `http://127.0.0.1:3000`. Para encerrar, pressione `Ctrl+C`.

## Como testar a rota

Com o servidor rodando, abra outro terminal e envie a requisição:

```bash
curl -i -X POST http://127.0.0.1:3000/calculator/4 \
  -H 'Content-Type: application/json' \
  -d '{"numbers": [10, 20, 30]}'
```

A rota segue o padrão `/calculator/4` das aulas e também aceita `POST /calculator_4`. A resposta tem status `200` e mantém a estrutura das calculadoras anteriores:

```json
{
  "data": {
    "Calculator": 4,
    "result": 20
  }
}
```

| Status | Quando acontece |
| --- | --- |
| `400` | Corpo ausente, JSON inválido ou objeto sem o campo `numbers`. |
| `422` | `numbers` não é uma lista, está vazia ou contém algum valor que não é um número finito. |

A lista aceita inteiros e decimais, inclusive negativos. Booleanos e textos são rejeitados. A média é retornada sem arredondamento forçado.

## Testes automatizados

Com a `.venv` ativa, execute:

```bash
python -m pytest -v
```

Os testes cobrem as calculadoras, as respostas de erro, os exercícios e a integração de uma nova calculadora de exemplo com a função de rota compartilhada.

## Onde entram SRP e OCP

- **SRP.** `NumbersValidator` concentra as regras da lista de entrada. O `Calculator4` usa a lista validada para calcular a média, a factory monta a calculadora e a camada de rotas transforma o resultado e os erros em respostas HTTP.
- **OCP.** `calculator_view()` recebe uma factory e delega a execução ao objeto que ela cria. Para adicionar uma operação, implemente `calculate(request)`, crie a factory e registre a nova URL no Blueprint. O fluxo compartilhado e as calculadoras existentes podem ser reaproveitados como estão.

O Flask atende as rotas, o NumPy continua sendo usado pelas calculadoras 2 e 3, e o pytest executa os testes.

## Exercícios do template oficial

- **SRP (`exercicios/srp.py`).** O `TaskHandler` do template reunia conexão, CRUD de tarefas, notificações e relatórios. A solução separa essas responsabilidades em classes. O cadastro usa memória, e a conexão e os envios são simulados no terminal.
- **OCP (`exercicios/ocp.py`).** `AprovaExame` usa a interface `Exame`. As regras de amostra apta e imagem legível são condições demonstrativas de cada tipo. O teste adiciona uma classe de ultrassom e usa o mesmo aprovador.

Com a `.venv` ativa, você pode rodar os exemplos diretamente:

```bash
python -m exercicios.srp
python -m exercicios.ocp
```
