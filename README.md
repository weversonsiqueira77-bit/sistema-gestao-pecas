# Sistema de Gestão de Peças, Qualidade e Armazenamento

Aplicação em Python para cadastrar peças, validar critérios de qualidade, organizar peças aprovadas em caixas e gerar relatório consolidado.

## Funcionalidades

- Cadastro de peças com:
  - ID único
  - Peso (g)
  - Cor
  - Comprimento (cm)
- Validação automática de qualidade:
  - Peso permitido: de 95g a 105g
  - Cores permitidas: azul ou verde
  - Comprimento permitido: de 10cm a 20cm
- Classificação da peça em:
  - Aprovada
  - Reprovada (com motivos detalhados)
- Armazenamento de peças aprovadas em caixas com capacidade de 10 peças
- Listagem de peças cadastradas (aprovadas e reprovadas)
- Remoção de peça por ID
- Listagem de caixas fechadas
- Relatório final com totais e motivos de reprovação

## Requisitos

- Python 3.8 ou superior

## Como executar

No terminal, dentro da pasta do projeto, execute:

```bash
python main.py
```

Se o comando acima não funcionar no Windows, tente:

```bash
py main.py
```

## Menu do sistema

Ao iniciar, o sistema exibe as opções:

- `1` Cadastrar nova peça
- `2` Listar peças aprovadas/reprovadas
- `3` Remover peça cadastrada
- `4` Listar caixas fechadas
- `5` Gerar relatório final
- `0` Sair

## Regras de negócio

- O ID da peça deve ser único.
- Peso e comprimento devem ser valores numéricos.
- Somente peças aprovadas entram em caixas.
- A cada 10 peças aprovadas, a caixa atual é fechada automaticamente.
- O relatório final considera:
  - total de peças cadastradas
  - total de peças aprovadas e reprovadas
  - quantidade de caixas fechadas
  - peças restantes na caixa atual
  - contagem de cada motivo de reprovação

## Estrutura do projeto

- `main.py`: código principal do sistema
- `README.md`: documentação de uso
