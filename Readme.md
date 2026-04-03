# Sistema de Formas de Pagamento

Programa em Python que calcula o valor final de uma compra de acordo
com a forma de pagamento escolhida, aplicando descontos ou juros conforme a opção.

| Forma de Pagamento      | Condição              |
|-------------------------|-----------------------|
| À vista dinheiro/cheque | 10% de desconto       |
| À vista cartão          | 5% de desconto        |
| 2x no cartão            | Sem juros             |
| 3x ou mais no cartão    | 20% de juros          |

## Exemplo de uso
```
Digite o preço das compras: R$ 700

꒰1꒱ → Sua compra de R$700.00 vai custar R$630.00 no final.
꒰4꒱ → Quantas parcelas? 6
Sua compra será parcelada em 6x de R$140.00 no cartão COM JUROS.
Sua compra de R$700.00 vai custar R$840.00 no final.
```