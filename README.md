## Lógica Modal S5 Multiagente

Esse projeto implementa um sat-solver para lógica modal multiagente no sistema S5 pelo método de tradução para fórmulas proposicionais.

## Dependências

O projeto utiliza as bibliotecas z3 e lark para python. Elas podem ser instaladas rodando no terminal:

```bash
pip intall z3-solver
pip install lark
```

## Referência

O código é baseado na pasta S5 do repositório https://github.com/pablofcastro/KhSAT

O projeto original fornece a implementação do sat-solver para a lógica modal na restrição monoagente.
Esse repositório fez modificações no código fonte original para incluir a lógica multiagente, substituindo os operadores A e E por K agent e B agent.

## Execução

A execução pode ser feita diretamente no terminal executando
```bash
python s5_solver.py -i "{input formula}"
python s5_solver.py -f arquivo
```

## Testes

A execução de todos os casos de teste pode ser feita executando

```bash
python s5_solver_testes.py
```
## Licença

O projeto está disponibilizado segundo a licença GPL V3.0 License.
