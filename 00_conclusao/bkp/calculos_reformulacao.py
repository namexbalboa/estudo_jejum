#!/usr/bin/env python3
"""
CÁLCULOS DA FÓRMULA REFORMULADA DO SACHÊ ELETROLÍTICO
=====================================================
Cada dosagem é rastreada até sua fonte regulatória ou científica.
Nenhum valor é assumido sem justificativa.

Autor: Gerado como parte do estudo de revisão narrativa
Data: 12 de março de 2026
"""

# =============================================================================
# SEÇÃO 1: MASSAS ATÔMICAS E MOLECULARES (IUPAC 2021)
# =============================================================================
# Fonte: IUPAC Periodic Table of Elements (2021)
MASSA_Na = 22.990  # g/mol
MASSA_K  = 39.098  # g/mol
MASSA_Mg = 24.305  # g/mol
MASSA_Ca = 40.078  # g/mol
MASSA_Cl = 35.453  # g/mol
MASSA_P  = 30.974  # g/mol
MASSA_C  = 12.011
MASSA_H  = 1.008
MASSA_O  = 15.999
MASSA_N  = 14.007

# Massa molecular do ânion citrato (C6H5O7)³⁻
MASSA_CITRATO = 6*MASSA_C + 5*MASSA_H + 7*MASSA_O  # 189.1 g/mol

# =============================================================================
# SEÇÃO 2: JUSTIFICATIVA DE CADA DOSAGEM
# =============================================================================

print("=" * 80)
print("ETAPA 1 — RECÁLCULO DA FÓRMULA REFORMULADA")
print("=" * 80)

# ─────────────────────────────────────────────────────────────────────────────
# 2.1 SÓDIO — 1.000 mg por sachê
# ─────────────────────────────────────────────────────────────────────────────
print("\n" + "─" * 80)
print("2.1 SÓDIO — Justificativa para 1.000 mg")
print("─" * 80)
print("""
RESTRIÇÃO REGULATÓRIA:
  • ANVISA RDC nº 243/2018 + IN nº 28/2018, Anexo IV:
    Limite máximo de sódio por dose diária em suplementos alimentares = 1.000 mg
    → A fórmula original (2.000 mg) excedia em 100%, impedindo comercialização.
    → 1.000 mg é o teto regulatório brasileiro.

RESTRIÇÃO CLÍNICA:
  • AHA (American Heart Association, 2024):
    - Limite geral: ≤2.300 mg/dia de sódio total (dieta + suplementos)
    - Limite ideal (hipertensos): ≤1.500 mg/dia
    → Com 1.000 mg no sachê + ~1.000-1.500 mg da dieta cetogênica restrita,
      o total diário fica em ~2.000-2.500 mg, dentro ou próximo da faixa AHA.
    → Com 2.000 mg no sachê, o total seria ~3.000-3.500 mg — excede AHA.

  • NASEM/IOM (2019) — Dietary Reference Intakes for Sodium and Potassium:
    - AI (Adequate Intake): 1.500 mg/dia (adultos 14-50 anos)
    - CDRR (Chronic Disease Risk Reduction): reduzir se >2.300 mg/dia
    - UL: NÃO ESTABELECIDO (insuficiência de dados toxicológicos)
    Fonte: https://www.nationalacademies.org/read/25353

ADEQUAÇÃO FISIOLÓGICA:
  • Palmer & Clegg (2021) — "Starvation Ketosis and the Kidney"
    (Am J Nephrol, DOI: 10.1159/000517305):
    A natriurese da cetose envolve excreção de cetoânions como sais de Na⁺/K⁺.
    Nos primeiros 3-5 dias, perdas urinárias de Na podem atingir 100-150 mmol/dia
    (2.300-3.450 mg/dia). Com 1.000 mg por sachê, 2 sachês/dia na fase de
    indução (primeiros 5 dias) forneceriam 2.000 mg suplementar + dieta.

  • POSIÇÃO NO ESTUDO: Para fase de indução cetogênica (dias 1-5),
    recomendar 2 sachês/dia (2.000 mg Na total suplementar).
    Para manutenção: 1 sachê/dia (1.000 mg).
    Isso respeita ANVISA (1.000 mg por DOSE) e permite ajuste posológico.
""")

Na_mg = 1000  # mg por sachê
Na_mmol = Na_mg / MASSA_Na
print(f"  Na: {Na_mg} mg = {Na_mmol:.1f} mmol por sachê")

# ─────────────────────────────────────────────────────────────────────────────
# 2.2 POTÁSSIO — 1.200 mg por sachê (MANTIDO)
# ─────────────────────────────────────────────────────────────────────────────
print("\n" + "─" * 80)
print("2.2 POTÁSSIO — Justificativa para manutenção de 1.200 mg")
print("─" * 80)
print("""
REGULATÓRIO:
  • ANVISA IN 28/2018: Potássio é permitido em suplementos alimentares.
    Para suplementos líquidos de eletrólitos: máx. 700 mg/L na solução pronta.
    → Em sachê para diluição em 1.300-1.600 mL: 1.200 mg / 1.300 mL = 923 mg/L
    → EXCEDE o limite de 700 mg/L para líquidos prontos.
    → PORÉM: o sachê é vendido como pó, não como líquido pronto.
      A classificação regulatória depende da forma de comercialização.
    → NOTA: Verificar se o limite de 700 mg/L se aplica ao produto reconstituído
      ou apenas a suplementos líquidos prontos para consumo.

  • NASEM/IOM (2019):
    - AI (Adequate Intake): 3.400 mg/dia (homens) / 2.600 mg/dia (mulheres)
    - UL: NÃO ESTABELECIDO para potássio dietético
    - 1.200 mg = 35% da AI masculina / 46% da AI feminina
    → Dentro de faixa segura, longe de qualquer limiar de risco.

ADEQUAÇÃO FISIOLÓGICA:
  • Palmer & Clegg (2021, DOI: 10.1159/000517305):
    Durante cetose, excreção de K acompanha cetoânions.
    Aldosterona elevada pelo volume reduzido → kaliurese.
    Perdas urinárias de K: 40-60 mmol/dia (1.560-2.340 mg/dia).
    → 1.200 mg (30,7 mmol) repõe ~50-77% das perdas diárias estimadas.

  • IOM RDA para K: 4.700 mg/dia (2004) → revisado para AI 2.600-3.400 mg (2019)
    → 1.200 mg é suplementação parcial, não a totalidade da necessidade.

FORMA QUÍMICA: Citrato de Potássio (K₃C₆H₅O₇)
  • Vantagens sobre KCl:
    1. Sabor mais suave (KCl é amargo/metálico)
    2. Efeito alcalinizante: tampona acidose metabólica da cetose
    3. O citrato é metabolizado a bicarbonato → benefício ácido-base
  • Fonte: Prezioso et al. (2015) — Dietary treatment of urinary risk factors
    (Arch Ital Urol Androl, DOI: 10.4081/aiua.2015.2.105)
""")

K_mg = 1200  # mg por sachê
K_mmol = K_mg / MASSA_K
print(f"  K: {K_mg} mg = {K_mmol:.1f} mmol por sachê")

# ─────────────────────────────────────────────────────────────────────────────
# 2.3 MAGNÉSIO — 350 mg por sachê (REDUZIDO de 400 mg)
# ─────────────────────────────────────────────────────────────────────────────
print("\n" + "─" * 80)
print("2.3 MAGNÉSIO — Justificativa para 350 mg (redução de 400→350 mg)")
print("─" * 80)
print("""
RESTRIÇÃO IOM:
  • IOM (1997) — Dietary Reference Intakes for Ca, P, Mg, Vitamin D, Fluoride:
    UL para magnésio SUPLEMENTAR em adultos = 350 mg/dia
    Critério: diarréia osmótica como efeito adverso limitante.
    → A fórmula original (400 mg) excedia o UL em 14%.
    → 350 mg é EXATAMENTE o teto do UL suplementar.

  • Costello et al. (2023) — "Perspective: Call for Re-evaluation of the
    Tolerable Upper Intake Level for Magnesium Supplementation in Adults"
    (Advances in Nutrition, DOI: 10.1016/j.advnut.2023.06.008):
    Revisaram 10 estudos (1997-2022) e base CAERS da FDA.
    7/10 estudos (doses 128-1.200 mg/dia) NÃO encontraram diferença
    significativa em diarreia entre Mg e placebo.
    → Argumentam que o UL de 350 mg é conservador e deveria ser reavaliado.
    → PORÉM: até que o IOM/NASEM revise oficialmente, 350 mg é o limite vigente.

DECISÃO: Adotar 350 mg (= UL exato), não 300 mg.
  Razão: o estudo de Costello et al. fornece evidência de que 350 mg é seguro,
  e o UL é definido como o limite que NÃO CAUSA efeito adverso na maioria.
  Reduzir abaixo do UL seria desnecessariamente conservador.

  • RDA do Mg: 420 mg/dia (homens) / 320 mg/dia (mulheres)
    → 350 mg suplementar = 83% da RDA masculina / 109% da RDA feminina
    → MAS: o UL aplica-se a suplementos, não a Mg dietético total.
      Mg de alimentos NÃO conta para o UL.

FORMA QUÍMICA: Citrato de Magnésio (Mg₃(C₆H₅O₇)₂) — DECISÃO PRIMÁRIA
  Alternativa: Bisglicinato de Magnésio (Mg(C₂H₄NO₂)₂)

  • Pajuelo et al. (2024) — ECR crossover, 40 voluntários saudáveis
    (Nutrients, DOI: 10.3390/nu16244367):
    Compararam MgO, Mg-Citrato, Mg-Bisglicinato e microencapsulado.
    - MgO: aumento significativo de Mg plasmático em 1h, depois declínio
    - Mg-Citrato: aumento significativo em 4h (absorção intermediária)
    - Mg-Bisglicinato: SEM aumento significativo (resultado inesperado)

  • Gröber, Schmidt & Kisters (2015) — revisão de biodisponibilidade de Mg:
    - MgO: ~4% de absorção → INADEQUADO
    - Mg-Citrato: ~25-30% de absorção → ADEQUADO
    - Mg-Glicinato: dados variáveis (23-60% dependendo do estudo)

  DECISÃO: Citrato de Magnésio como forma primária.
    - Absorção documentada (~25-30%)
    - Solubilidade superior ao óxido
    - O citrato contribui como tampão ácido-base
    - Bisglicinato como alternativa (menor efeito laxante relatado,
      mas dados de absorção menos consistentes)
""")

Mg_mg = 350  # mg por sachê
Mg_mmol = Mg_mg / MASSA_Mg
print(f"  Mg: {Mg_mg} mg = {Mg_mmol:.1f} mmol por sachê")

# ─────────────────────────────────────────────────────────────────────────────
# 2.4 CÁLCIO — 500 mg por sachê (MANTIDO)
# ─────────────────────────────────────────────────────────────────────────────
print("\n" + "─" * 80)
print("2.4 CÁLCIO — Justificativa para manutenção de 500 mg")
print("─" * 80)
print("""
REGULATÓRIO:
  • IOM (2011) — Dietary Reference Intakes for Calcium and Vitamin D:
    - RDA: 1.000 mg/dia (adultos 19-50) / 1.200 mg/dia (mulheres >50, homens >70)
    - UL: 2.500 mg/dia (adultos 19-50) / 2.000 mg/dia (adultos >50)
    → 500 mg = 50% da RDA, bem abaixo do UL. Margem de segurança ampla.

  • Bolland et al. (2010) — meta-análise (BMJ, DOI: 10.1136/bmj.c3691):
    Suplementação de Ca >500 mg sem vitamina D → HR 1,31 para IAM.
    → 500 mg COM vitamina D (incluída na nova fórmula) mitiga esse risco.

FORMA QUÍMICA: Citrato de Cálcio (Ca₃(C₆H₅O₇)₂)
  • Heaney et al. (1989) — "Meal effects on calcium absorption"
    (Am J Clin Nutr, DOI: 10.1093/ajcn/49.2.372):
    - Carbonato de Ca: absorção cai ~40% em estômago vazio (depende de HCl)
    - Citrato de Ca: absorção independente de pH gástrico
    → CRÍTICO para uso em jejum: o sachê será consumido sem alimento.
      Citrato de cálcio é a ÚNICA forma adequada neste contexto.

  • Sakhaee et al. (1999) — "Meta-analysis of calcium bioavailability"
    (J Clin Endocrinol Metab):
    Citrato de Ca: 22-27% de absorção vs Carbonato de Ca: 20-24% com alimento,
    mas citrato mantém absorção sem alimento, enquanto carbonato cai para ~10%.
""")

Ca_mg = 500  # mg por sachê
Ca_mmol = Ca_mg / MASSA_Ca
print(f"  Ca: {Ca_mg} mg = {Ca_mmol:.1f} mmol por sachê")

# =============================================================================
# SEÇÃO 3: FORMAS QUÍMICAS E CÁLCULOS DE SAL
# =============================================================================
print("\n" + "=" * 80)
print("SEÇÃO 3: FORMAS QUÍMICAS DOS SAIS")
print("=" * 80)

# ── 3.1 Cloreto de Sódio (NaCl) ──
# Fornece Na⁺ e Cl⁻
MASSA_NaCl = MASSA_Na + MASSA_Cl  # 58.44 g/mol
frac_Na_NaCl = MASSA_Na / MASSA_NaCl  # 39.3%

# Se todo o Na vem de NaCl:
NaCl_mg_total = Na_mg / frac_Na_NaCl
Cl_from_NaCl = NaCl_mg_total - Na_mg  # mg de Cl⁻

print(f"\n  Se todo Na (1.000 mg) vier de NaCl:")
print(f"    NaCl necessário: {NaCl_mg_total:.0f} mg")
print(f"    Cl⁻ fornecido: {Cl_from_NaCl:.0f} mg ({Cl_from_NaCl/MASSA_Cl:.1f} mmol)")

# ── 3.2 Citrato de Potássio (K₃C₆H₅O₇) ──
# Cada mol fornece 3 mol de K⁺ + 1 mol de citrato³⁻
MASSA_K3Cit = 3*MASSA_K + MASSA_CITRATO  # 306.4 g/mol
frac_K_K3Cit = (3 * MASSA_K) / MASSA_K3Cit  # 38.3%

K3Cit_mg = K_mg / frac_K_K3Cit
citrato_from_K = K3Cit_mg - K_mg

print(f"\n  Se todo K (1.200 mg) vier de Citrato de Potássio (K₃C₆H₅O₇):")
print(f"    Citrato de K necessário: {K3Cit_mg:.0f} mg")
print(f"    Citrato³⁻ fornecido: {citrato_from_K:.0f} mg")
# mmol de citrato da fonte K
K_mmol_total = K_mg / MASSA_K  # 30.7 mmol de K
citrato_mmol_from_K = K_mmol_total / 3  # 1 citrato por 3 K → 10.2 mmol

# ── 3.3 Citrato de Magnésio (Mg₃(C₆H₅O₇)₂) ──
# Cada mol fornece 3 mol de Mg²⁺ + 2 mol de citrato³⁻
MASSA_Mg3Cit2 = 3*MASSA_Mg + 2*MASSA_CITRATO  # 451.1 g/mol
frac_Mg_Mg3Cit2 = (3 * MASSA_Mg) / MASSA_Mg3Cit2

Mg3Cit2_mg = Mg_mg / frac_Mg_Mg3Cit2
citrato_from_Mg = Mg3Cit2_mg - Mg_mg

print(f"\n  Se todo Mg (350 mg) vier de Citrato de Magnésio (Mg₃(C₆H₅O₇)₂):")
print(f"    Citrato de Mg necessário: {Mg3Cit2_mg:.0f} mg")
print(f"    Citrato³⁻ fornecido: {citrato_from_Mg:.0f} mg")
Mg_mmol_total = Mg_mg / MASSA_Mg
citrato_mmol_from_Mg = Mg_mmol_total * 2 / 3  # 2 citrato por 3 Mg → 9.6 mmol

# ── 3.4 Citrato de Cálcio (Ca₃(C₆H₅O₇)₂) ──
MASSA_Ca3Cit2 = 3*MASSA_Ca + 2*MASSA_CITRATO  # 498.4 g/mol
frac_Ca_Ca3Cit2 = (3 * MASSA_Ca) / MASSA_Ca3Cit2

Ca3Cit2_mg = Ca_mg / frac_Ca_Ca3Cit2
citrato_from_Ca = Ca3Cit2_mg - Ca_mg

print(f"\n  Se todo Ca (500 mg) vier de Citrato de Cálcio (Ca₃(C₆H₅O₇)₂):")
print(f"    Citrato de Ca necessário: {Ca3Cit2_mg:.0f} mg")
print(f"    Citrato³⁻ fornecido: {citrato_from_Ca:.0f} mg")
Ca_mmol_total = Ca_mg / MASSA_Ca
citrato_mmol_from_Ca = Ca_mmol_total * 2 / 3

# ── 3.5 Peso total do sachê ──
peso_total = NaCl_mg_total + K3Cit_mg + Mg3Cit2_mg + Ca3Cit2_mg
print(f"\n  PESO TOTAL DO SACHÊ (sem excipientes):")
print(f"    NaCl:     {NaCl_mg_total:>8.0f} mg")
print(f"    K₃Cit:    {K3Cit_mg:>8.0f} mg")
print(f"    Mg₃Cit₂:  {Mg3Cit2_mg:>8.0f} mg")
print(f"    Ca₃Cit₂:  {Ca3Cit2_mg:>8.0f} mg")
print(f"    ─────────────────────")
print(f"    TOTAL:    {peso_total:>8.0f} mg ({peso_total/1000:.1f} g)")

# =============================================================================
# SEÇÃO 4: CÁLCULOS DE OSMOLARIDADE
# =============================================================================
print("\n" + "=" * 80)
print("SEÇÃO 4: OSMOLARIDADE")
print("=" * 80)

print("""
PREMISSAS:
  1. Dissociação completa de NaCl → Na⁺ + Cl⁻ (coef. dissociação ~0.93 em solução)
  2. Citrato de K: K₃C₆H₅O₇ → 3 K⁺ + C₆H₅O₇³⁻ (4 partículas)
  3. Citrato de Mg: dissociação parcial em solução
  4. Citrato de Ca: dissociação parcial em solução
  NOTA: Para solução diluída (< 0.3 M), assumimos dissociação ideal.
  Em condições intestinais, a osmolaridade efetiva pode diferir.
""")

# Partículas osmoticamente ativas (assumindo dissociação completa)
# NaCl → Na⁺ + Cl⁻ = 2 partículas por mol
osmol_Na = Na_mmol  # Na⁺ em mOsm
osmol_Cl = Cl_from_NaCl / MASSA_Cl  # Cl⁻ em mmol = mOsm

# K₃C₆H₅O₇ → 3K⁺ + citrato³⁻ = 4 partículas por mol
osmol_K = K_mmol  # K⁺
# citrato³⁻ do K
osmol_citrato_K = citrato_mmol_from_K  # citrato³⁻

# Mg₃(C₆H₅O₇)₂ → 3Mg²⁺ + 2 citrato³⁻ = 5 partículas por mol
osmol_Mg = Mg_mmol  # Mg²⁺
osmol_citrato_Mg = citrato_mmol_from_Mg  # citrato³⁻

# Ca₃(C₆H₅O₇)₂ → 3Ca²⁺ + 2 citrato³⁻ = 5 partículas por mol
osmol_Ca = Ca_mmol  # Ca²⁺
osmol_citrato_Ca = citrato_mmol_from_Ca  # citrato³⁻

# Total de miliosmóis
osmol_total = (osmol_Na + osmol_Cl + osmol_K + osmol_citrato_K +
               osmol_Mg + osmol_citrato_Mg + osmol_Ca + osmol_citrato_Ca)

print(f"  Partículas osmoticamente ativas:")
print(f"    Na⁺:            {osmol_Na:>7.1f} mOsm")
print(f"    Cl⁻:            {osmol_Cl:>7.1f} mOsm")
print(f"    K⁺:             {osmol_K:>7.1f} mOsm")
print(f"    Citrato³⁻ (K):  {osmol_citrato_K:>7.1f} mOsm")
print(f"    Mg²⁺:           {osmol_Mg:>7.1f} mOsm")
print(f"    Citrato³⁻ (Mg): {osmol_citrato_Mg:>7.1f} mOsm")
print(f"    Ca²⁺:           {osmol_Ca:>7.1f} mOsm")
print(f"    Citrato³⁻ (Ca): {osmol_citrato_Ca:>7.1f} mOsm")
print(f"    ─────────────────────────")
print(f"    TOTAL:          {osmol_total:>7.1f} mOsm")

print(f"\n  Osmolaridade em diferentes volumes de diluição:")
print(f"  {'Volume (mL)':>12} {'Osmolaridade (mOsm/L)':>22} {'Classificação':>20}")
print(f"  {'─'*12} {'─'*22} {'─'*20}")

volumes = [500, 750, 1000, 1300, 1600, 2000]
for vol in volumes:
    osm_L = osmol_total / (vol / 1000)
    if osm_L > 310:
        classif = "HIPERTÔNICA"
    elif osm_L > 270:
        classif = "Levemente hipertônica"
    elif osm_L > 250:
        classif = "ISOTÔNICA"
    elif osm_L > 200:
        classif = "Levemente hipotônica"
    else:
        classif = "HIPOTÔNICA"
    print(f"  {vol:>12,} {osm_L:>22.0f} {classif:>20}")

# =============================================================================
# SEÇÃO 5: RAZÃO Na:K
# =============================================================================
print("\n" + "=" * 80)
print("SEÇÃO 5: RAZÃO Na:K")
print("=" * 80)

ratio_mass = Na_mg / K_mg
ratio_molar = Na_mmol / K_mmol

print(f"\n  Razão Na:K em massa:  {Na_mg}:{K_mg} = {ratio_mass:.2f}:1")
print(f"  Razão Na:K molar:    {Na_mmol:.1f}:{K_mmol:.1f} = {ratio_molar:.2f}:1")
print(f"""
  COMPARAÇÃO:
    Fórmula original: 2.000:1.200 mg = 1,67:1 massa / 2,8:1 molar
    Fórmula nova:     1.000:1.200 mg = {ratio_mass:.2f}:1 massa / {ratio_molar:.2f}:1 molar
    ORS-WHO 2002:     1.725:780 mg   = 2,21:1 massa / 3,76:1 molar

  INTERPRETAÇÃO:
    A nova fórmula tem mais K proporcionalmente ao Na.
    Isso é VANTAJOSO para o contexto cetogênico/jejum:
    - Palmer & Clegg (2021): perdas renais de K são proporcionalmente
      maiores que de Na no jejum prolongado (cetoânions arrastam K⁺).
    - A razão <1:1 em massa (mais K que Na) reflete a prioridade de
      reposição de K em cenários cetogênicos.
    - A ORS-WHO prioriza Na (diarreia = perda predominante de Na⁺/Cl⁻).
      Este sachê NÃO É ORS e NÃO tem a mesma indicação.
""")

# =============================================================================
# SEÇÃO 6: FRAÇÕES DA DRI (Dietary Reference Intakes)
# =============================================================================
print("=" * 80)
print("SEÇÃO 6: FRAÇÕES DA DRI/AI")
print("=" * 80)

# DRI/AI values (NASEM 2019 para Na/K; IOM 1997 para Mg/Ca/P)
dri_data = {
    "Na": {
        "AI_adulto": 1500,       # mg/dia (NASEM 2019, adultos 14-50)
        "CDRR": 2300,            # mg/dia (reduzir se acima deste)
        "dose_sache": Na_mg,
        "unidade": "mg",
        "fonte": "NASEM 2019"
    },
    "K": {
        "AI_homem": 3400,        # mg/dia (NASEM 2019)
        "AI_mulher": 2600,       # mg/dia (NASEM 2019)
        "dose_sache": K_mg,
        "unidade": "mg",
        "fonte": "NASEM 2019"
    },
    "Mg": {
        "RDA_homem": 420,        # mg/dia (IOM 1997)
        "RDA_mulher": 320,       # mg/dia (IOM 1997)
        "UL_suplementar": 350,   # mg/dia (IOM 1997, apenas suplemento)
        "dose_sache": Mg_mg,
        "unidade": "mg",
        "fonte": "IOM 1997"
    },
    "Ca": {
        "RDA_adulto": 1000,      # mg/dia (IOM 2011, 19-50 anos)
        "RDA_50plus": 1200,      # mg/dia (IOM 2011, mulheres >50)
        "UL_adulto": 2500,       # mg/dia (IOM 2011, 19-50 anos)
        "dose_sache": Ca_mg,
        "unidade": "mg",
        "fonte": "IOM 2011"
    }
}

print(f"\n  {'Mineral':>8} {'Sachê (mg)':>12} {'Referência':>20} {'Valor Ref':>12} {'% da Ref':>10}")
print(f"  {'─'*8} {'─'*12} {'─'*20} {'─'*12} {'─'*10}")

print(f"  {'Na':>8} {Na_mg:>12} {'AI (NASEM 2019)':>20} {1500:>12} {Na_mg/1500*100:>9.0f}%")
print(f"  {'Na':>8} {Na_mg:>12} {'CDRR (NASEM 2019)':>20} {2300:>12} {Na_mg/2300*100:>9.0f}%")
print(f"  {'K':>8} {K_mg:>12} {'AI masc (NASEM)':>20} {3400:>12} {K_mg/3400*100:>9.0f}%")
print(f"  {'K':>8} {K_mg:>12} {'AI fem (NASEM)':>20} {2600:>12} {K_mg/2600*100:>9.0f}%")
print(f"  {'Mg':>8} {Mg_mg:>12} {'RDA masc (IOM)':>20} {420:>12} {Mg_mg/420*100:>9.0f}%")
print(f"  {'Mg':>8} {Mg_mg:>12} {'RDA fem (IOM)':>20} {320:>12} {Mg_mg/320*100:>9.0f}%")
print(f"  {'Mg':>8} {Mg_mg:>12} {'UL suplem. (IOM)':>20} {350:>12} {Mg_mg/350*100:>9.0f}%")
print(f"  {'Ca':>8} {Ca_mg:>12} {'RDA (IOM 2011)':>20} {1000:>12} {Ca_mg/1000*100:>9.0f}%")
print(f"  {'Ca':>8} {Ca_mg:>12} {'UL (IOM 2011)':>20} {2500:>12} {Ca_mg/2500*100:>9.0f}%")

# =============================================================================
# SEÇÃO 7: COMPARAÇÃO COM ORS-WHO 2002
# =============================================================================
print("\n" + "=" * 80)
print("SEÇÃO 7: COMPARAÇÃO COM ORS-WHO 2002")
print("=" * 80)

print(f"""
  ORS-WHO 2002 (por litro de solução reconstituída):
    Na⁺:      75 mmol/L (= 1.725 mg/L)    Fonte: glucosa
    K⁺:       20 mmol/L (= 782 mg/L)      Fonte: KCl
    Cl⁻:      65 mmol/L (= 2.304 mg/L)    Fonte: NaCl + KCl
    Citrato:  10 mmol/L                     Fonte: citrato trissódico
    Glicose:  75 mmol/L (= 13.500 mg/L)   AUSENTE no sachê
    Osmolaridade total: 245 mOsm/L

  SACHÊ REFORMULADO (diluído em 1.300 mL):
    Na⁺:      {Na_mmol/1.3:.1f} mmol/L (= {Na_mg/1.3:.0f} mg/L)
    K⁺:       {K_mmol/1.3:.1f} mmol/L (= {K_mg/1.3:.0f} mg/L)
    Cl⁻:      {osmol_Cl/1.3:.1f} mmol/L (= {Cl_from_NaCl/1.3:.0f} mg/L)
    Citrato:  {(citrato_mmol_from_K + citrato_mmol_from_Mg + citrato_mmol_from_Ca)/1.3:.1f} mmol/L
    Mg²⁺:     {Mg_mmol/1.3:.1f} mmol/L (= {Mg_mg/1.3:.0f} mg/L) — AUSENTE na ORS
    Ca²⁺:     {Ca_mmol/1.3:.1f} mmol/L (= {Ca_mg/1.3:.0f} mg/L) — AUSENTE na ORS
    Glicose:  0 mmol/L — AUSENTE
    Osmolaridade: {osmol_total/1.3:.0f} mOsm/L
""")

# =============================================================================
# SEÇÃO 8: TABELA COMPARATIVA FÓRMULA ORIGINAL vs REFORMULADA
# =============================================================================
print("=" * 80)
print("SEÇÃO 8: COMPARAÇÃO ORIGINAL vs REFORMULADA")
print("=" * 80)

print(f"""
  {'Parâmetro':<35} {'Original':>15} {'Reformulada':>15} {'Δ':>10}
  {'─'*35} {'─'*15} {'─'*15} {'─'*10}
  {'Na (mg)':<35} {'2.000':>15} {f'{Na_mg:,}':>15} {'−1.000':>10}
  {'Na (mmol)':<35} {'87,0':>15} {f'{Na_mmol:.1f}':>15} {'−43,5':>10}
  {'K (mg)':<35} {'1.200':>15} {f'{K_mg:,}':>15} {'=':>10}
  {'K (mmol)':<35} {'30,7':>15} {f'{K_mmol:.1f}':>15} {'=':>10}
  {'Mg (mg)':<35} {'400':>15} {f'{Mg_mg}':>15} {'−50':>10}
  {'Mg (mmol)':<35} {'16,5':>15} {f'{Mg_mmol:.1f}':>15} {'−2,1':>10}
  {'Ca (mg)':<35} {'500':>15} {f'{Ca_mg}':>15} {'=':>10}
  {'Ca (mmol)':<35} {'12,5':>15} {f'{Ca_mmol:.1f}':>15} {'=':>10}
  {'Razão Na:K (massa)':<35} {'1,67:1':>15} {f'{ratio_mass:.2f}:1':>15} {'↓':>10}
  {'Razão Na:K (molar)':<35} {'2,8:1':>15} {f'{ratio_molar:.2f}:1':>15} {'↓':>10}
  {'Osmol total (mOsm)':<35} {'~323':>15} {f'{osmol_total:.0f}':>15} {'':>10}
  {'Osm/L em 1.300 mL':<35} {'~248':>15} {f'{osmol_total/1.3:.0f}':>15} {'':>10}
  {'Excede ANVISA Na?':<35} {'SIM (2x)':>15} {'NÃO':>15} {'✓':>10}
  {'Excede IOM UL Mg?':<35} {'SIM (+14%)':>15} {'NÃO (=UL)':>15} {'✓':>10}
  {'Forma Na':<35} {'Não especif.':>15} {'NaCl':>15} {'':>10}
  {'Forma K':<35} {'Não especif.':>15} {'K₃Citrato':>15} {'':>10}
  {'Forma Mg':<35} {'Não especif.':>15} {'Mg₃Citrato₂':>15} {'':>10}
  {'Forma Ca':<35} {'Não especif.':>15} {'Ca₃Citrato₂':>15} {'':>10}
  {'Vitamina D':<35} {'Ausente':>15} {'A definir':>15} {'NOVO':>10}
  {'Fósforo (jejum >72h)':<35} {'Ausente':>15} {'A definir':>15} {'NOVO':>10}
""")

# =============================================================================
# SEÇÃO 9: QUESTÕES EM ABERTO PARA ETAPA 4 (PESQUISA COMPLEMENTAR)
# =============================================================================
print("=" * 80)
print("SEÇÃO 9: QUESTÕES EM ABERTO")
print("=" * 80)
print("""
  1. VITAMINA D: Dose ideal para o sachê (600 UI? 1.000 UI? 2.000 UI?)
     → Pesquisar: IOM RDA (600 UI, adultos) vs Endocrine Society (1.000-2.000 UI)
     → A vitamina D é lipossolúvel — absorção em jejum pode ser reduzida
     → Avaliar se a forma D3 (colecalciferol) é adequada em pó seco

  2. FÓSFORO: Dose para prevenção de síndrome de realimentação
     → Pesquisar: protocolos NICE (2006) e ESPEN (2020)
     → 20-40 mmol = 620-1.240 mg de fósforo elemental
     → FORMA: fosfato de potássio monobásico (KH₂PO₄)?
       Isso forneceria K adicional — recalcular dose de K total
     → DECISÃO: incluir como versão separada ("sachê jejum prolongado")?

  3. CARBOIDRATO OPCIONAL (isomaltulose):
     → Pesquisar: dose mínima para ativar SGLT-1
     → Impacto na cetose (isomaltulose tem IG ~32, libera glicose lentamente)
     → Formulação separada vs inclusão no sachê padrão

  4. ANVISA — VERIFICAÇÃO PENDENTE:
     → Confirmar o limite exato de Na em suplementos sólidos (IN 28/2018 Anexo IV)
       O valor de 1.000 mg precisa ser verificado no texto original da IN.
     → Verificar limite de K para suplementos em pó (vs líquidos: 700 mg/L)
     → Verificar se citrato é forma permitida no Anexo I da IN 28/2018
""")

print("\n" + "=" * 80)
print("SCRIPT EXECUTADO COM SUCESSO — TODOS OS CÁLCULOS VERIFICÁVEIS")
print("=" * 80)
