---
name: architect
description: Desenha a forma de uma mudança antes do código, com tipos, assinaturas e fronteiras entre módulos, compara duas formas e escolhe uma. Use quando o usuário pedir architect, arquitetura ou desenho de uma mudança, e antes de um código em que a primeira forma prenderia o resto.
argument-hint: "[mudança]"
---

# Desenhar antes de codar

Siga cada parte do sistema que a mudança toca: quem chama, quem guarda o dado, o que já existe pronto. Depois esboce duas formas diferentes de verdade, com tipos, assinaturas e fronteiras entre módulos. Fique com aquela em que:

- cada dado tem um dono só;
- cada tarefa tem um jeito só de ser feita;
- quem chama precisa saber o mínimo.

Leve os casos de borda pelas duas formas antes de escolher, com a repetição e a concorrência entre eles. É aí que a forma errada aparece.

Entregue a forma escolhida, com os tipos e quem é dono de cada dado, e a descartada com o motivo em uma frase.

Passe para a skill `qstack:battle-royale` quando as duas formas empatarem, ou quando errar sai caro: três ou mais partes do sistema, dado já gravado que precisa ser convertido, contrato que alguém de fora usa.

O desenho continua aberto enquanto o código é escrito. Se o mesmo contorno aparecer pela segunda vez, a forma está errada: redesenhe em vez de remendar. Se o desenho está numa spec aprovada, mostre a mudança ao usuário antes.
