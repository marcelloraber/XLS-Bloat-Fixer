# Recuperador de Arquivos XLSX (Bloat Fixer)

Este utilitário foi criado para recuperar arquivos do Excel (`.xlsx`) que se tornaram extremamente lentos, pesados ou que travam ao abrir devido ao acúmulo de milhares de objetos invisíveis (formas, caixas de texto, etc.), um problema conhecido como **Object Bloat**.

O script identifica arquivos de desenho internos (`xl/drawings/*.xml`) que estão anormalmente grandes (muitas vezes >100MB descompactados) e os substitui por uma estrutura de desenho vazia. Isso remove os objetos problemáticos enquanto mantém todos os dados, fórmulas e formatação das células intactos.

## Como Usar

### Pré-requisitos
- Python 3.x instalado.

### Execução
Para limpar um arquivo, abra o terminal na pasta do script e execute:

```bash
python3 xlsx_cleaner.py "nome_do_arquivo.xlsx"
```

### Opções
Você também pode especificar um nome para o arquivo de saída:
```bash
python3 xlsx_cleaner.py "entrada.xlsx" -o "saida_limpa.xlsx"
```

## Observação
Este processo remove **todos** os desenhos, imagens e formas da planilha para garantir a recuperação. Se o arquivo possuía gráficos ou imagens importantes, eles precisarão ser reinseridos manualmente na versão recuperada.
