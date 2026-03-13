# RELATÓRIO DA ETAPA 9 — Revisão Cruzada e Harmonização

**Documento analisado:** estudo_melhorado.docx (5.906 linhas extraídas)
**Data:** 12 de março de 2026

---

## 9.1 VERIFICAÇÃO DE CONSISTÊNCIA NUMÉRICA

### ERROS CRÍTICOS

**1. Razão Na:K molar vs massa (Seção 3.6.1, linha ~3713)**
- **Erro:** "A razão molar Na:K do sachet (87 mmol : 31 mmol = 1,67:1)" — INCORRETO
- **Correto:** 87 mmol ÷ 31 mmol = **2,8:1** (razão molar). A razão 1,67:1 é a razão em MASSA (2000 mg ÷ 1200 mg).
- **Impacto:** Confusão conceitual grave entre razão mássica e molar.
- **Ação:** Corrigir para "A razão molar Na:K do sachet (87 mmol : 31 mmol ≈ 2,8:1)".

**2. Osmolaridade total do sachê (Seção 3.6.3, linhas ~3964-3970)**
- **Erro:** Cálculo de ânions como "~130-140 mOsm", resultando em total "~275-290 mOsm" e "550-580 mOsm/L" em 500 mL.
- **Correto:** Pela eletroneutralidade, ânions = 176 mEq (= 176 mOsm se monovalentes). Total correto = **~323 mOsm**. Em 500 mL = **646 mOsm/L**.
- **Impacto:** Inconsistência com seção 3.8 que usa 323 mOsm e 646 mOsm/L (valores corretos).
- **Ação:** Recalcular ânions como ~176 mOsm, total ~323 mOsm, 500 mL = 646 mOsm/L, 1L = 323 mOsm/L.

### INCONSISTÊNCIAS MENORES

**3. Potássio AI — valores divergentes**
- Algumas seções citam AI de 3.900 mg/dia (IOM 2005, valor antigo para K com Na/Cl/Sulfato).
- Outras citam 2.600-3.400 mg/dia (NASEM 2019, atualizado).
- **Ação:** Padronizar para NASEM 2019 (2.600-3.400 mg/dia) com nota de que o valor anterior era 4.700 mg/dia (IOM 2005).

**4. K mmol — arredondamento inconsistente**
- 1200 mg ÷ 39,1 g/mol = 30,69 mmol → aparece como "30,7 mmol" e "31 mmol" alternadamente.
- **Ação:** Padronizar como "30,7 mmol" (preciso) com "~31 mmol" apenas em contextos aproximados.

**5. Mg mmol — erro pontual**
- Uma ocorrência de "16,4 mmol" em vez de "16,5 mmol" (400 ÷ 24,3 = 16,46).
- **Ação:** Corrigir para 16,5 mmol.

---

## 9.2 ANÁLISE DE REDUNDÂNCIAS

### REDUNDÂNCIAS A ELIMINAR/REDUZIR

**1. SGLT-1/ausência de glicose** (repetido em 3.4.1, 3.7.1.3, 3.8)
- A seção 3.4.1 contém a discussão mais completa (mecanismo, impacto na absorção, vias alternativas).
- **Ação:** Manter 3.4.1 como referência principal. Reduzir 3.7.1.3 a remissão cruzada: "Conforme discutido na seção 3.4.1...". Manter 3.8 com foco específico no impacto osmótico.

**2. NHE3/ENaC — vias alternativas** (repetido em 3.4.1, 3.7.2.1, 3.8)
- **Ação:** Manter discussão mecanística em 3.4.1 e 3.7.2.1. Reduzir 3.8 a resumo com remissão cruzada.

**3. Valores DRI/AI/UL** (repetidos verbalmente em múltiplas seções)
- Tabela centralizada existe na seção 3.6.
- **Ação:** Nas demais seções, substituir repetições por "conforme Tabela X, seção 3.6".

**4. Bolland — risco CV do cálcio (HR 1,31)**
- Mencionado duas vezes na seção 3.6 em contextos próximos.
- **Ação:** Consolidar em menção única na discussão principal de segurança do cálcio.

### REDUNDÂNCIAS ACEITÁVEIS (sem ação)

- **Keto flu**: adequadamente referenciado entre seções.
- **Síndrome de realimentação**: discussão dual apropriada (jejum + Mounjaro).
- **Mg efeito laxante**: menções em 3.3 (Mounjaro) e 3.8 (osmolaridade) com contextos distintos.

---

## 9.3 VERIFICAÇÃO DE COMPLIANCE COM GUARDRAILS

**RESULTADO: CONFORME** — O artigo atende todos os requisitos dos guardrails.

### Declarações obrigatórias verificadas (todas presentes):
1. ✅ Conflito de interesse comercial declarado (Apêndice A)
2. ✅ Ausência de ECR com formulação específica (Apêndice B)
3. ✅ Evidência predominantemente indireta declarada (Apêndice C)
4. ✅ Ausência de glicose vs ORS mencionada em múltiplas seções
5. ✅ Mg acima do UL suplementar (400 mg vs 350 mg) discutido
6. ✅ Populações de risco com ressalvas (renal, cardíaco, pediátrico, gestante)
7. ✅ Interações medicamentosas mencionadas (diuréticos, IECA, BRA, levotiroxina, fluoroquinolonas)
8. ✅ Recomendação de estudos clínicos futuros na conclusão
9. ✅ Limitações da revisão narrativa apresentadas

### Termos proibidos:
- Nenhum termo da lista de proibidos encontrado em contexto afirmativo.
- Termos como "detox" aparecem apenas em contexto educativo/negativo (correto).

### Marcadores de evidência:
- 369 marcadores [EVIDÊNCIA DIRETA] e [EVIDÊNCIA INDIRETA] ao longo do texto.

---

## 9.4 UNIFICAÇÃO DE REFERÊNCIAS ABNT

### ERRO IDENTIFICADO

**1. Referência Heaney duplicada com título incorreto** ✅ CORRIGIDO
- Entrada 1: "HEANEY, R. P. Absorbability of calcium sources: the science and the claims" — TÍTULO INCORRETO para PMID 15585791.
- Entrada 2: "HEANEY, R. P. Functional indices of vitamin D status..." — TÍTULO CORRETO (confirmado via PubMed).
- **Verificação:** PMID 15585791 corresponde a "Functional indices of vitamin D status and ramifications of vitamin D deficiency" (AJCN, v.80, n.6 Suppl, p.1706S-1709S, 2004). O título "Absorbability of calcium sources" não existe como publicação de Heaney nessas coordenadas.
- **Correção aplicada:** Título corrigido na primeira entrada, duplicata removida.

### FORMATAÇÃO

- Referências seguem formato ABNT (NBR 6023) consistentemente.
- Algumas referências carecem de DOI (não obrigatório pela ABNT, mas recomendável).
- Ordem alfabética respeitada, com exceção de algumas entradas no final da lista que foram adicionadas posteriormente (Convertino, Elliott, Han, Houghton, etc.) — estas precisam ser reordenadas.

### REFERÊNCIAS FORA DE ORDEM ALFABÉTICA

As seguintes referências (linhas ~5808-5878) estão posicionadas APÓS a ordem alfabética principal e precisam ser integradas em posição correta:
- CONVERTINO (1996) → entre CIFTCI e DAS
- ELLIOTT (1990) → entre DYŃKA e EZPELETA
- HAN (2021) → entre GRÖBER e GRUNDLER
- HOUGHTON (2007) → entre HOFER e HEW-BUTLER
- MIŠÁNIK (2023) → entre MEDINA e MEJÍAS-PEÑA
- MORAN, A. W. (2019) → entre MORAN, G. W. e MOUILLOT
- NALIN (2004) → entre NALIN (1968) e O'REILLY
- PERITORE-GALVE (2023) → entre PALMER e PARDO
- RAUTANEN (1998) → entre REBER e ROWE
- SAWKA (2007) → entre SAVIGNANO e SCHUCHARDT
- SUZUKI (2025) → entre SPASOVSKI e TONG
- TAN (2015) → entre TONG e VERONESE
- TE LOO (2004) → entre TAN e TONG
- YIN (2014) → entre YANG e referências Z

---

## RESUMO DE AÇÕES CORRETIVAS

| # | Tipo | Seção | Correção | Prioridade |
|---|------|-------|----------|-----------|
| 1 | Numérico | 3.6.1 | Corrigir razão Na:K de "1,67:1" para "2,8:1" no contexto molar | CRÍTICA |
| 2 | Numérico | 3.6.3 | Recalcular ânions (176 mOsm) e total (323 mOsm) | CRÍTICA |
| 3 | Numérico | Várias | Padronizar K AI para NASEM 2019 | ALTA |
| 4 | Numérico | Várias | Padronizar K mmol (30,7 vs 31) | MÉDIA |
| 5 | Numérico | Pontual | Corrigir Mg 16,4→16,5 mmol | BAIXA |
| 6 | Redundância | 3.7.1.3 | Reduzir SGLT-1, adicionar remissão cruzada | ALTA |
| 7 | Redundância | 3.8 | Reduzir NHE3/ENaC, adicionar remissão cruzada | ALTA |
| 8 | Redundância | Várias | Adicionar remissões cruzadas para DRI | MÉDIA |
| 9 | Redundância | 3.6 | Consolidar Bolland HR 1,31 | MÉDIA |
| 10 | Referência | Refs | Resolver duplicata Heaney 2004 | ALTA |
| 11 | Referência | Refs | Reordenar referências fora de ordem alfabética | ALTA |
