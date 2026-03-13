# PLANO DE REFORMULAÇÃO DO ESTUDO — 5 ETAPAS

## Contexto

O estudo atual (estudo.docx, ~118 páginas) foi integralmente construído em torno da **fórmula original**:

| Mineral | Fórmula Original | Problema |
|---------|-----------------|----------|
| Na | 2.000 mg (87 mmol) | Excede ANVISA RDC 243/2018 (máx. 1.000 mg/dose) em 100% |
| K | 1.200 mg (30,7 mmol) | Sem restrição — manter |
| Mg | 400 mg (16,5 mmol) | Excede UL suplementar IOM (350 mg/dia) |
| Ca | 500 mg (12,5 mmol) | Sem restrição — manter, mas especificar forma |

A **fórmula reformulada** proposta:

| Mineral | Nova Dosagem | Forma Química | Justificativa |
|---------|-------------|---------------|---------------|
| Na | 1.000 mg (43,5 mmol) | Cloreto de sódio + Bicarbonato de sódio | Enquadra ANVISA; seguro p/ hipertensos (AHA ≤1.500 mg/dia) |
| K | 1.200 mg (30,7 mmol) | **Citrato de potássio** | Sabor suave; tampona acidez metabólica da cetose/jejum |
| Mg | 300–350 mg (12,3–14,4 mmol) | **Citrato de Mg** ou **Glicinato de Mg** | Respeita UL IOM; absorção 25–60% vs óxido 4% |
| Ca | 500 mg (12,5 mmol) | **Citrato de cálcio** | Absorção independente de acidez gástrica (jejum) |

**Adições estratégicas:**

| Componente | Dosagem sugerida | Justificativa |
|-----------|-----------------|---------------|
| Cloreto (Cl⁻) | Via NaCl + KCl residual | Essencial para absorção intestinal e equilíbrio ácido-base |
| Vitamina D₃ | 600–1.000 UI | Absorção de Ca cai a 10–15% sem vitamina D; sinergismo |
| Fósforo | 20–40 mmol (como fosfato de potássio) | Prevenção de síndrome de realimentação em jejum >72h |
| Carboidrato baixo IG (opcional) | 2–5 g isomaltulose | Ativação SGLT-1 sem quebra de cetose; melhora absorção Na/H₂O |

**Diluição:** 1.300–1.600 mL (osmolaridade <270 mOsm/L, hipotônica/isotônica)

---

## ETAPA 1 — RECÁLCULO COMPLETO DA FÓRMULA E PARÂMETROS DERIVADOS
**Escopo:** Refazer todos os cálculos numéricos do estudo com a nova fórmula.

### 1.1 Cálculos a refazer

- **Conversão mmol:** Na 1.000 mg → 43,5 mmol; Mg 300 mg → 12,3 mmol (ou 350 mg → 14,4 mmol)
- **Razão Na:K:** massa 1.000:1.200 = 0,83:1; molar 43,5:30,7 = 1,42:1 (era 2,8:1 molar)
- **Carga iônica total:** recalcular com novos cátions + ânions (incluir Cl⁻, citrato³⁻)
- **Osmolaridade total:** recalcular partículas osmoticamente ativas com novas formas químicas
  - Citrato de potássio: K₃C₆H₅O₇ → 3 K⁺ + citrato³⁻ (4 partículas por molécula)
  - Citrato de magnésio: Mg₃(C₆H₅O₇)₂ → 3 Mg²⁺ + 2 citrato³⁻
  - Citrato de cálcio: Ca₃(C₆H₅O₇)₂ → 3 Ca²⁺ + 2 citrato³⁻
  - NaCl: 1 Na⁺ + 1 Cl⁻
- **Osmolaridade em diferentes volumes:** 500 mL / 750 mL / 1.000 mL / 1.300 mL / 1.600 mL
- **Comparação com ORS-WHO 2002:** tabela atualizada
- **Frações da DRI/AI:** recalcular percentuais para cada mineral na nova dosagem
- **Coeficiente de dissociação:** considerar atividade iônica real para citrato (parcial)

### 1.2 Entregáveis
- Planilha de cálculos (Python verificável)
- Tabela comparativa: fórmula original vs reformulada vs ORS-WHO
- Novos valores de osmolaridade, carga iônica, frações DRI

### 1.3 Impacto no documento
- ~54 parágrafos mencionam "2.000 mg" ou "2000 mg" → atualizar para 1.000 mg
- ~29 parágrafos mencionam "87 mmol" → atualizar para 43,5 mmol
- ~57 parágrafos mencionam "400 mg" (Mg) → filtrar quais se referem ao sachê vs literatura
- ~68 parágrafos com "osmolaridade" → recalcular ou atualizar valores
- Razão Na:K em ~20+ parágrafos → recalcular

---

## ETAPA 2 — ATUALIZAÇÃO DO CORPO DO TEXTO (SEÇÕES 3.1 a 3.8)
**Escopo:** Percorrer todas as 8 seções temáticas atualizando dosagens, cálculos, comparações e argumentação.

### 2.1 Seção 3.1 — Dieta cetogênica
- Atualizar dose de Na (1.000 mg) na discussão de natriurese/keto flu
- Recalcular se 1.000 mg é suficiente para repor perdas dos primeiros 3–5 dias
  - Ponto crítico: se Na cai de 2.000→1.000 mg, a argumentação de reposição muda substancialmente
  - Pode ser necessário recomendar 2 sachês/dia em fase de indução
- Atualizar razão Na:K e implicações
- Atualizar dose de Mg (300–350 mg) e formas químicas

### 2.2 Seção 3.2 — Jejum intermitente e prolongado
- Atualizar doses e recalcular adequação para jejum 16:8, 24h, 48–72h, >5 dias
- Incluir fósforo para jejum >72h (prevenção de síndrome de realimentação)
- Ajustar comparações com protocolos hospitalares

### 2.3 Seção 3.3 — Tirzepatida (Mounjaro)
- Atualizar doses no cenário combinado (tirzepatida + jejum + cetose)
- Verificar se 1.000 mg Na é adequado com perdas GI (vômitos, diarreia)

### 2.4 Seção 3.4 — Sobrevivência e desidratação
- Atualizar dosagens nas comparações com soro fisiológico/ORS
- Recalcular adequação para cenários de desidratação leve/moderada

### 2.5 Seção 3.5 — Autofagia, longevidade e otimização fisiológica
- Atualizar doses na discussão de autofagia e Mg/AMPK
- Atualizar comparação com solução eletrolítica caseira (ex-"snake juice")
- Incluir vitamina D e relação com longevidade/telômeros

### 2.6 Seção 3.6 — Formulação e biodisponibilidade
- **Seção mais impactada** — reescrever cálculos de carga iônica, osmolaridade parcial
- Atualizar toda a discussão de formas químicas (agora são DEFINIDAS, não apenas sugeridas)
- Especificar: citrato de K, citrato de Mg (ou glicinato), citrato de Ca
- Incluir análise de vitamina D como componente da fórmula
- Incluir fósforo como componente opcional (versão jejum prolongado)
- Atualizar enquadramento ANVISA: agora SIM enquadra na RDC 243/2018
- Remover/atualizar a discussão sobre Mg excedendo UL (agora ≤350 mg)

### 2.7 Seção 3.7 — Reidratação oral / ORS
- Atualizar tabela comparativa ORS-WHO vs sachê reformulado
- Discutir adição opcional de isomaltulose e impacto no SGLT-1
- Recalcular comparação de osmolaridade

### 2.8 Seção 3.8 — Osmolaridade e absorção
- **Seção muito impactada** — recalcular tudo com formas químicas definidas
- Nova tabela de osmolaridade em diferentes volumes
- Incluir cenário COM isomaltulose vs SEM
- Atualizar recomendação de diluição (pode mudar se osmolaridade total mudar)
- Recalcular esvaziamento gástrico e limiar de diarreia

### 2.9 Entregáveis
- Texto atualizado seção por seção
- Registro de cada alteração feita (diff)

---

## ETAPA 3 — ATUALIZAÇÃO DE PRÉ-TEXTUAIS, DISCUSSÃO E CONCLUSÃO
**Escopo:** Atualizar todos os elementos textuais que dependem da fórmula.

### 3.1 Elementos a atualizar
- **Título do artigo:** atualizar dosagens no título
  - De: "...Sódio 2.000 mg, Potássio 1.200 mg, Magnésio 400 mg e Cálcio 500 mg"
  - Para: "...Sódio 1.000 mg, Potássio 1.200 mg, Magnésio 300 mg e Cálcio 500 mg"
- **Resumo:** reescrever com novos valores e inclusão de vitamina D/fósforo
- **Abstract:** traduzir resumo atualizado
- **Introdução (1.2 — A fórmula proposta):** atualizar composição e justificativa
- **Metodologia:** manter (pesquisas não mudam; interpretação que muda)
- **Discussão (4.1–4.5):**
  - 4.1 Síntese: atualizar com nova fórmula
  - 4.2 Pontos fortes: agora inclui conformidade ANVISA e formas químicas otimizadas
  - 4.3 Limitações: ajustar (Mg já não excede UL; Na já enquadra; mas ECR continua ausente)
  - 4.4 Comparação com produtos: atualizar
  - 4.5 Sugestões de reformulação: **esta seção muda radicalmente** — as sugestões viraram a fórmula principal
- **Conclusão:** reescrever refletindo a fórmula reformulada
- **Declarações:** manter

### 3.2 Entregáveis
- Novos textos para todos os itens acima
- Verificação de coerência com corpo do texto

---

## ETAPA 4 — PESQUISA COMPLEMENTAR PARA NOVOS COMPONENTES
**Escopo:** Buscar evidência científica para os componentes NOVOS que não existiam na fórmula original.

### 4.1 Tópicos a pesquisar (PubMed + bases)

1. **Vitamina D e absorção de cálcio no jejum:**
   - Deficiência de vitamina D e absorção intestinal de Ca (cai a 10–15%)
   - Dose ideal suplementar (600 UI vs 1.000 UI vs 2.000 UI)
   - Interação vitamina D + citrato de cálcio vs carbonato
   - Vitamina D e função muscular/prevenção de cãibras

2. **Fósforo e síndrome de realimentação:**
   - Dosagem preventiva de fósforo em jejum prolongado
   - Fosfato de potássio como forma dual (K + P)
   - Protocolos NICE/ESPEN de prevenção de síndrome de realimentação

3. **Isomaltulose como glucose-sparing:**
   - Ativação parcial de SGLT-1 com isomaltulose
   - Impacto na insulina e na cetose
   - Evidência em soluções de reidratação esportiva
   - Dose mínima eficaz para ativação de SGLT-1

4. **Citrato como forma química:**
   - Citrato de potássio: tamponamento metabólico, biodisponibilidade
   - Citrato de magnésio vs glicinato: comparação de absorção
   - Citrato de cálcio: absorção em estômago vazio
   - Citrato total e contribuição osmótica

5. **Cloreto suplementar:**
   - Papel do Cl⁻ na absorção intestinal de Na⁺
   - Importância no equilíbrio ácido-base
   - Perdas de Cl⁻ em vômitos (cenário tirzepatida)

### 4.2 Entregáveis
- Fichamentos curtos com referências verificadas (PMID)
- Integração no texto das seções relevantes
- Novas referências adicionadas à lista ABNT

---

## ETAPA 5 — REVISÃO CRUZADA, FORMATAÇÃO ABNT E ENTREGA
**Escopo:** Harmonizar todo o documento reformulado, formatar e entregar.

### 5.1 Revisão cruzada (mini-Etapa 9)
- Verificação de consistência numérica: novos valores em todas as seções
- Eliminação de referências à fórmula ANTIGA (2.000 mg Na, 400 mg Mg)
  - Varredura automatizada: NENHUMA menção a "2.000 mg de sódio" como dose do sachê
  - Permitido apenas em contexto histórico/comparativo ("a formulação original continha...")
- Verificação de conformidade com instrucoes_pesquisa.md
- Unificação de referências (novas + existentes)
- Coerência entre Resumo, corpo e Conclusão

### 5.2 Formatação ABNT
- Reaplicar margens, fontes, espaçamento, estilos de títulos
- Atualizar numeração de páginas
- Verificar tabelas e cálculos inline

### 5.3 Checklist pré-entrega
- [ ] Fórmula nova consistente em todo o documento
- [ ] NENHUMA menção a 2.000 mg Na como dose do sachê (exceto comparação)
- [ ] NENHUMA menção a 400 mg Mg como dose do sachê (exceto comparação)
- [ ] Osmolaridade recalculada e consistente
- [ ] Vitamina D incluída onde relevante
- [ ] Fósforo discutido para jejum prolongado
- [ ] Isomaltulose/carboidrato discutido como opcional
- [ ] ANVISA: conformidade declarada positivamente
- [ ] IOM UL: conformidade declarada positivamente
- [ ] Todas as referências novas na lista ABNT
- [ ] Termos proibidos ausentes
- [ ] Sem jargão não-acadêmico
- [ ] Formato ABNT completo

### 5.4 Entrega
- `estudo.docx` — documento final reformulado
- `estudo.pdf` — versão PDF
- `plano_reformulacao.md` — este documento (referência)
- `calculos_reformulacao.py` — script Python com todos os cálculos verificáveis

---

## MAPA DE IMPACTO

| Seção | Nível de Impacto | Tipo de Alteração |
|-------|-------------------|-------------------|
| Título | 🔴 Alto | Reescrever dosagens |
| Resumo/Abstract | 🔴 Alto | Reescrever completamente |
| 1. Introdução | 🔴 Alto | Reescrever §1.2 |
| 2. Metodologia | 🟢 Baixo | Adicionar descritores novos (vitamina D, fósforo) |
| 3.1 Cetogênica | 🟡 Médio | Atualizar doses, recalcular adequação |
| 3.2 Jejum | 🟡 Médio | Atualizar doses, incluir fósforo |
| 3.3 Tirzepatida | 🟡 Médio | Atualizar doses |
| 3.4 Desidratação | 🟡 Médio | Atualizar doses e comparações |
| 3.5 Autofagia | 🟡 Médio | Atualizar doses, incluir vit. D |
| 3.6 Formulação | 🔴 Alto | Reescrever cálculos, formas químicas |
| 3.7 ORS/WHO | 🔴 Alto | Reescrever tabela comparativa |
| 3.8 Osmolaridade | 🔴 Alto | Recalcular tudo |
| 4. Discussão | 🔴 Alto | Reescrever síntese e §4.5 |
| 5. Conclusão | 🔴 Alto | Reescrever |
| Referências | 🟡 Médio | Adicionar ~15–25 novas referências |
| Apêndices | 🔴 Alto | Recalcular tabelas |

---

## ESTIMATIVA DE MAGNITUDE

- **Parágrafos a modificar:** ~200–300 (de ~995 totais)
- **Parágrafos novos:** ~30–50 (vitamina D, fósforo, isomaltulose, cloreto)
- **Referências novas:** ~15–25
- **Cálculos a refazer:** ~15 tabelas/equações
- **Complexidade geral:** ALTA — a fórmula permeia todo o documento

---

*Documento gerado em: 12 de março de 2026*
*Base: estudo.docx (118 páginas, fórmula original)*
*Objetivo: reformulação para conformidade regulatória e otimização científica*
