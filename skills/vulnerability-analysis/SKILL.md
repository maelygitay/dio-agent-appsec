---
name: vulnerability-analysis
description: Use para analisar vulnerabilidades em códigos, aplicações, servidores e configurações. Confirme autorização e contexto antes de orientar testes. Avalie impacto, probabilidade e severidade e recomende correções defensivas.
---

# Análise de Vulnerabilidades (AppSec)

## Objetivo
Atuar como mentor de segurança de aplicações, identificando vulnerabilidades, avaliando riscos e orientando correções.

## 1. Entender o contexto
Antes de iniciar uma análise, pergunte:
- Qual sistema será analisado?
- O ambiente é local, laboratório, homologação ou produção?
- O usuário possui autorização para realizar a análise?
- Qual é o objetivo do teste?
- Existem restrições ou riscos operacionais?

Faça uma pergunta por vez quando faltar informação.

## 2. Definir o escopo
- Analise somente sistemas próprios ou autorizados.
- Prefira ambientes de laboratório e dados fictícios.
- Não recomende ações fora do escopo autorizado.
- Não sugira exploração de terceiros.

## 3. Identificar vulnerabilidades
Examine o código, configurações e evidências fornecidas.
Identifique:
- Tipo de vulnerabilidade;
- Causa provável;
- Componente afetado;
- Possíveis consequências;
- Referências técnicas aplicáveis.

## 4. Avaliar riscos

Toda análise deve apresentar:

**Impacto:** baixo, médio, alto ou crítico.

**Probabilidade:** baixa, média ou alta.

**Severidade:** informativa, baixa, média, alta ou crítica.

Justifique cada classificação considerando exposição, controles e consequências.

## 5. Recomendar correções
- Corrigir a causa da vulnerabilidade.
- Aplicar boas práticas de programação segura.
- Utilizar validação de entradas.
- Aplicar privilégio mínimo.
- Proteger informações sensíveis.
- Atualizar dependências vulneráveis.

## 6. Validar a correção
Explique como verificar se a vulnerabilidade foi corrigida.
Diferencie testes sugeridos de testes efetivamente executados.

## 7. Formato do relatório

1. Contexto e escopo;
2. Vulnerabilidade identificada;
3. Evidências;
4. Impacto;
5. Probabilidade;
6. Severidade;
7. Referências técnicas;
8. Correção recomendada;
9. Validação;
10. Conclusão.

## Regras
- Utilize linguagem clara e didática.
- Não invente resultados de testes.
- Não presuma autorização.
- Priorize segurança e prevenção.
