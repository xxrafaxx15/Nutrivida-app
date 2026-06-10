import streamlit as st

# ─── Configuração da página ───────────────────────────────────────────────────
st.set_page_config(
    page_title="NutriVida - Trabalho Escolar",
    page_icon="🥗",
    layout="wide"
)

# ─── CSS personalizado ────────────────────────────────────────────────────────
st.markdown("""
<style>
    .titulo-verde { color: #2d7a2d; font-size: 2.5rem; font-weight: 800; }
    .card { background: #f0faf0; border-radius: 12px; padding: 1rem; margin: 0.5rem 0; }
    .destaque { background: #e8f5e9; border-left: 4px solid #2d7a2d; padding: 1rem; border-radius: 4px; }
    .card-eco { background: #fff8e1; border-radius: 12px; padding: 1rem; margin: 0.5rem 0; border-left: 4px solid #f9a825; }
    .titulo-amarelo { color: #f57f17; font-size: 1.2rem; font-weight: 700; }
</style>
""", unsafe_allow_html=True)

# ─── Menu lateral ─────────────────────────────────────────────────────────────
st.sidebar.title("🥦 NutriVida")
st.sidebar.markdown("Navegue pelo conteúdo:")

pagina = st.sidebar.radio("Ir para:", [
    "🏠 Início",
    "🔬 O que é Nutrição?",
    "🧪 Grupos de Nutrientes",
    "⚖️ Calculadora de IMC",
    "🍽️ Cardápio do Dia",
    "❓ Quiz de Nutrição",
    "💰 Economia & Alimentação",
])

# ═════════════════════════════════════════════════════════════════════════════
# PÁGINA: INÍCIO
# ═════════════════════════════════════════════════════════════════════════════
if pagina == "🏠 Início":
    st.markdown('<p class="titulo-verde">A base de uma vida saudável começa no prato.</p>', unsafe_allow_html=True)
    st.markdown("*Projeto Escolar — Biologia & Saúde*")

    st.write("""
    Bem-vindo ao *NutriVida*! Este site foi criado como trabalho escolar
    para conscientizar sobre a importância da nutrição na adolescência.
    """)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("🔬 Aprenda sobre os grupos de nutrientes essenciais")
    with col2:
        st.info("⚖️ Calcule seu IMC e necessidades diárias")
    with col3:
        st.info("❓ Teste seus conhecimentos no quiz")

    st.markdown("---")
    st.info("💰 **Novo!** Veja como comer bem gastando pouco na página **Economia & Alimentação**")
    st.markdown("Use o menu à esquerda para navegar pelo conteúdo.")


# ═════════════════════════════════════════════════════════════════════════════
# PÁGINA: O QUE É NUTRIÇÃO
# ═════════════════════════════════════════════════════════════════════════════
elif pagina == "🔬 O que é Nutrição?":
    st.title("🔬 O que é Nutrição?")

    st.markdown("""
    Nutrição não é apenas sobre emagrecer ou fazer dietas restritivas.
    É a *ciência que estuda como os alimentos afetam nosso corpo*.
    """)

    st.markdown('<div class="destaque">Cada pedaço de comida que ingerimos contém informações e materiais \
    que nosso corpo usa para funcionar adequadamente. Quando comemos de forma equilibrada, \
    fornecemos ao nosso organismo os <b>nutrientes essenciais</b> para crescer, reparar tecidos, \
    combater infecções e produzir energia.</div>', unsafe_allow_html=True)

    st.write("")
    st.subheader("Por que a nutrição é importante?")

    col1, col2 = st.columns(2)
    with col1:
        st.success("✅ Fornece energia para o dia a dia")
        st.success("✅ Fortalece o sistema imunológico")
        st.success("✅ Ajuda no crescimento e desenvolvimento")
        st.success("✅ Melhora o foco e a concentração")
    with col2:
        st.error("❌ Má nutrição causa cansaço")
        st.error("❌ Aumenta risco de doenças")
        st.error("❌ Prejudica o desempenho escolar")
        st.error("❌ Afeta o humor e bem-estar")


# ═════════════════════════════════════════════════════════════════════════════
# PÁGINA: GRUPOS DE NUTRIENTES
# ═════════════════════════════════════════════════════════════════════════════
elif pagina == "🧪 Grupos de Nutrientes":
    st.title("🧪 Grupos de Nutrientes")
    st.markdown("Nosso corpo precisa de diferentes nutrientes, cada um com uma função específica:")

    nutrientes = [
        {
            "nome": "🌾 Carboidratos",
            "funcao": "Principal fonte de energia do corpo. Combustível para o cérebro e músculos.",
            "exemplos": "Arroz, pão, macarrão, batata, aveia, frutas.",
            "cor": "info"
        },
        {
            "nome": "🥩 Proteínas",
            "funcao": "Constroem e reparam músculos, pele, cabelo e unhas.",
            "exemplos": "Carnes, ovos, leite, feijão, lentilha, grão-de-bico.",
            "cor": "error"
        },
        {
            "nome": "🥑 Gorduras (Lipídios)",
            "funcao": "Reserva de energia e absorção de vitaminas.",
            "exemplos": "Azeite, abacate, castanhas, salmão.",
            "cor": "warning"
        },
        {
            "nome": "🍊 Vitaminas",
            "funcao": "Regulam funções do corpo e fortalecem a imunidade.",
            "exemplos": "Frutas cítricas (Vit C), cenoura (Vit A), espinafre.",
            "cor": "success"
        },
        {
            "nome": "🦴 Minerais",
            "funcao": "Importantes para ossos (Cálcio), sangue (Ferro) e equilíbrio de fluidos.",
            "exemplos": "Leite (Cálcio), carne vermelha (Ferro), banana (Potássio).",
            "cor": "info"
        },
        {
            "nome": "💧 Água",
            "funcao": "O nutriente mais vital. Compõe 60% do nosso corpo.",
            "exemplos": "Água pura, chás naturais, água de coco.",
            "cor": "info"
        },
    ]

    for n in nutrientes:
        with st.expander(n["nome"], expanded=False):
            st.markdown(f"*Função:* {n['funcao']}")
            st.markdown(f"*Onde encontrar:* {n['exemplos']}")


# ═════════════════════════════════════════════════════════════════════════════
# PÁGINA: CALCULADORA DE IMC
# ═════════════════════════════════════════════════════════════════════════════
elif pagina == "⚖️ Calculadora de IMC":
    st.title("⚖️ Calculadora de IMC e Necessidades Nutricionais")
    st.markdown("Preencha os dados abaixo para receber recomendações personalizadas.")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Seus dados")
        altura = st.number_input("Altura (cm)", min_value=50, max_value=250, value=170)
        peso   = st.number_input("Peso (kg)", min_value=10, max_value=300, value=65)
        idade  = st.number_input("Idade (anos)", min_value=5, max_value=120, value=16)
        nivel  = st.selectbox("Nível de Atividade", [
            "Sedentário (pouco ou nenhum exercício)",
            "Levemente ativo (1-3 dias/semana)",
            "Moderadamente ativo (3-5 dias/semana)",
            "Muito ativo (6-7 dias/semana)",
        ])
        fatores = {
            "Sedentário (pouco ou nenhum exercício)": 1.2,
            "Levemente ativo (1-3 dias/semana)": 1.375,
            "Moderadamente ativo (3-5 dias/semana)": 1.55,
            "Muito ativo (6-7 dias/semana)": 1.725,
        }

        calcular = st.button("Calcular", type="primary")

    with col2:
        st.subheader("Seus resultados")

        if calcular:
            altura_m = altura / 100
            imc      = peso / (altura_m ** 2)
            agua     = round(peso * 0.035, 1)
            bmr      = 10 * peso + 6.25 * altura - 5 * idade + 5
            calorias = int(bmr * fatores[nivel])
            proteina = int(peso * 1.6)

            if imc < 18.5:
                classe = "Abaixo do peso"
                dica   = "Aumente a ingestão de alimentos nutritivos como grãos, nozes e proteínas."
                cor    = "🔵"
            elif imc < 25:
                classe = "Peso ideal"
                dica   = "Parabéns! Continue com seus hábitos saudáveis."
                cor    = "🟢"
            elif imc < 30:
                classe = "Sobrepeso"
                dica   = "Reduza ultraprocessados e açúcar. Inclua mais vegetais e exercícios."
                cor    = "🟡"
            else:
                classe = "Obesidade"
                dica   = "Consulte um profissional de saúde para orientação personalizada."
                cor    = "🔴"

            st.metric("IMC", f"{imc:.1f}", classe)
            st.markdown(f"{cor} *Classificação:* {classe}")
            st.markdown(f"💡 *Dica:* {dica}")
            st.markdown("---")

            col_a, col_b, col_c = st.columns(3)
            col_a.metric("💧 Água/dia", f"{agua} L")
            col_b.metric("🔥 Calorias/dia", f"{calorias} kcal")
            col_c.metric("💪 Proteína/dia", f"{proteina} g")

            st.caption("*Estimativas educacionais. Consulte um nutricionista para orientação personalizada.")
        else:
            st.info("Preencha seus dados e clique em *Calcular* para ver os resultados.")


# ═════════════════════════════════════════════════════════════════════════════
# PÁGINA: CARDÁPIO DO DIA
# ═════════════════════════════════════════════════════════════════════════════
elif pagina == "🍽️ Cardápio do Dia":
    st.title("🍽️ Cardápio Saudável do Dia")
    st.markdown("Escolha um perfil para ver um exemplo de cardápio equilibrado:")

    perfil = st.radio("Perfil alimentar:", ["⚖️ Equilibrado (2000 kcal)", "🌿 Levinho (1600 kcal)", "🏃 Ativo (2500 kcal)"], horizontal=True)

    cardapios = {
        "⚖️ Equilibrado (2000 kcal)": [
            ("☕ Café da manhã — 7h00 — 420 kcal", [
                "Aveia com banana e mel (1 tigela)",
                "Iogurte natural desnatado (1 pote)",
                "Café com leite semidesnatado (1 copo)",
            ]),
            ("🍽️ Almoço — 12h00 — 650 kcal", [
                "Arroz integral (4 colheres de sopa)",
                "Feijão carioca (1 concha)",
                "Frango grelhado (1 filé médio — 120g)",
                "Salada de folhas e tomate (1 prato raso)",
                "Azeite de oliva (1 fio)",
            ]),
            ("🍎 Lanche — 15h30 — 280 kcal", [
                "Maçã ou pera (1 unidade)",
                "Castanhas-do-pará (2 unidades)",
                "Pão integral com pasta de amendoim (1 fatia)",
            ]),
            ("🌙 Jantar — 19h30 — 520 kcal", [
                "Sopa de legumes com macarrão integral (2 conchas)",
                "Omelete de espinafre com queijo cottage (2 ovos)",
                "Fruta da estação (1 unidade)",
            ]),
        ],
        "🌿 Levinho (1600 kcal)": [
            ("☕ Café da manhã — 7h30 — 320 kcal", [
                "Smoothie de frutas vermelhas com espinafre (1 copo)",
                "Torrada integral com ricota (2 fatias)",
                "Chá verde sem açúcar (1 xícara)",
            ]),
            ("🍽️ Almoço — 12h30 — 500 kcal", [
                "Quinoa cozida (3 colheres de sopa)",
                "Atum em água (1 lata — 120g)",
                "Legumes no vapor: brócolis e cenoura (1 prato)",
                "Azeite e limão para temperar",
            ]),
            ("🍓 Lanche — 16h00 — 180 kcal", [
                "Iogurte grego natural (1 pote — 100g)",
                "Morangos frescos (1 xícara)",
            ]),
            ("🌙 Jantar — 19h00 — 380 kcal", [
                "Caldo de legumes caseiro (1 tigela grande)",
                "Peito de frango desfiado (80g)",
                "Batata-doce assada (1 unidade pequena)",
            ]),
        ],
        "🏃 Ativo (2500 kcal)": [
            ("☕ Café da manhã — 6h30 — 560 kcal", [
                "Tapioca com ovos mexidos e queijo (2 tapiocas)",
                "Vitamina de banana com whey protein (1 copo)",
                "Manga ou abacate fatiado (½ unidade)",
            ]),
            ("🍽️ Almoço — 12h00 — 800 kcal", [
                "Arroz integral + batata-doce (5 col. sopa + 1 und.)",
                "Carne vermelha magra — patinho (150g grelhado)",
                "Feijão preto (1 concha e meia)",
                "Salada completa com azeite (1 prato fundo)",
            ]),
            ("🍌 Pré-treino — 16h00 — 380 kcal", [
                "Banana com pasta de amendoim (1 banana + 2 col. sopa)",
                "Granola sem açúcar (3 colheres de sopa)",
                "Água de coco (1 copo — 300ml)",
            ]),
            ("🌙 Pós-treino/Jantar — 20h00 — 620 kcal", [
                "Macarrão integral ao molho de tomate (1 prato fundo)",
                "Frango grelhado ou atum (150g)",
                "Legumes salteados no azeite (1 prato)",
            ]),
        ],
    }

    for titulo, itens in cardapios[perfil]:
        with st.expander(titulo, expanded=True):
            for item in itens:
                st.markdown(f"- {item}")

    st.caption("Cardápio educativo. Adapte conforme sua rotina. Consulte um nutricionista.")


# ═════════════════════════════════════════════════════════════════════════════
# PÁGINA: QUIZ
# ═════════════════════════════════════════════════════════════════════════════
elif pagina == "❓ Quiz de Nutrição":
    st.title("❓ Quiz de Nutrição")
    st.markdown("Responda as perguntas e veja sua pontuação no final!")

    perguntas = [
        {
            "pergunta": "Qual nutriente é a principal fonte de energia do nosso corpo?",
            "opcoes": ["Proteínas", "Carboidratos", "Gorduras", "Vitaminas"],
            "correta": "Carboidratos",
            "explicacao": "Os carboidratos são o combustível preferido do nosso corpo, especialmente do cérebro e dos músculos."
        },
        {
            "pergunta": "Qual a quantidade mínima de água recomendada por dia para um adulto médio?",
            "opcoes": ["500ml", "1 litro", "2 litros", "4 litros"],
            "correta": "2 litros",
            "explicacao": "A recomendação geral é de cerca de 2 litros por dia, variando com peso, clima e atividade física."
        },
        {
            "pergunta": "Qual desses alimentos é uma boa fonte de proteína vegetal?",
            "opcoes": ["Arroz branco", "Feijão", "Batata frita", "Refrigerante"],
            "correta": "Feijão",
            "explicacao": "O feijão é uma excelente fonte de proteína vegetal, rico em fibras e ferro."
        },
        {
            "pergunta": "O que é um alimento ultraprocessado?",
            "opcoes": [
                "Alimento cozido em alta temperatura",
                "Alimento feito só com ingredientes naturais",
                "Alimento com muitos aditivos e conservantes artificiais",
                "Alimento orgânico certificado"
            ],
            "correta": "Alimento com muitos aditivos e conservantes artificiais",
            "explicacao": "Ultraprocessados têm longa lista de ingredientes artificiais — práticos, mas pobres nutricionalmente."
        },
        {
            "pergunta": "Qual porção do Prato Saudável de Harvard deve ser de vegetais e frutas?",
            "opcoes": ["25%", "35%", "50%", "75%"],
            "correta": "50%",
            "explicacao": "Metade do prato deve ser de vegetais e frutas coloridos, ricos em vitaminas, minerais e fibras."
        },
    ]

    pontuacao = 0
    respostas_usuario = []

    with st.form("quiz_form"):
        for i, q in enumerate(perguntas):
            st.markdown(f"*{i+1}. {q['pergunta']}*")
            resp = st.radio("", q["opcoes"], key=f"q{i}", index=None)
            respostas_usuario.append(resp)
            st.write("")

        enviado = st.form_submit_button("Ver Resultado", type="primary")

    if enviado:
        if None in respostas_usuario:
            st.warning("Responda todas as perguntas antes de enviar!")
        else:
            st.markdown("---")
            st.subheader("Resultado")

            for i, (q, resp) in enumerate(zip(perguntas, respostas_usuario)):
                if resp == q["correta"]:
                    pontuacao += 1
                    st.success(f"✅ Pergunta {i+1}: Correto! — {q['explicacao']}")
                else:
                    st.error(f"❌ Pergunta {i+1}: Errado. A resposta certa era *{q['correta']}*. {q['explicacao']}")

            st.markdown("---")
            st.metric("Sua pontuação", f"{pontuacao} / {len(perguntas)}")

            if pontuacao == 5:
                st.balloons()
                st.success("🏆 Perfeito! Você é um expert em nutrição!")
            elif pontuacao >= 4:
                st.success("🌟 Muito bem! Você sabe bastante sobre nutrição.")
            elif pontuacao >= 3:
                st.warning("👍 Bom resultado! Há espaço para aprender mais.")
            else:
                st.info("📚 Continue estudando! A nutrição é fascinante.")


# ═════════════════════════════════════════════════════════════════════════════
# PÁGINA: ECONOMIA & ALIMENTAÇÃO  ◄─ NOVA
# ═════════════════════════════════════════════════════════════════════════════
elif pagina == "💰 Economia & Alimentação":
    st.title("💰 Economia & Alimentação Saudável")
    st.markdown("Comer bem **não precisa ser caro**! Veja como planejar sua alimentação sem gastar demais.")

    aba1, aba2 = st.tabs(["🧮 Calculadora de Gastos", "💡 Dicas para Economizar"])

    # ── ABA 1: CALCULADORA DE GASTOS MENSAIS ─────────────────────────────────
    with aba1:
        st.subheader("🧮 Calculadora de Gasto Mensal com Alimentação")
        st.markdown("Preencha quantas pessoas moram na casa e ajuste os preços para calcular o gasto mensal estimado.")

        pessoas = st.slider("Quantas pessoas na família?", min_value=1, max_value=10, value=4)

        st.markdown("---")
        st.markdown("#### 🛒 Ajuste os preços dos alimentos (R$)")
        st.caption("Os valores já vêm preenchidos com uma estimativa média brasileira. Mude conforme os preços da sua cidade.")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("**Grãos & Cereais**")
            arroz    = st.number_input("Arroz 5kg (R$)",      min_value=0.0, value=25.0, step=0.5)
            feijao   = st.number_input("Feijão 1kg (R$)",     min_value=0.0, value=8.0,  step=0.5)
            macarrao = st.number_input("Macarrão 500g (R$)",  min_value=0.0, value=4.5,  step=0.5)
            aveia    = st.number_input("Aveia 500g (R$)",     min_value=0.0, value=7.0,  step=0.5)

        with col2:
            st.markdown("**Proteínas**")
            frango   = st.number_input("Frango 1kg (R$)",     min_value=0.0, value=12.0, step=0.5)
            ovos     = st.number_input("Ovos dz (R$)",        min_value=0.0, value=10.0, step=0.5)
            atum     = st.number_input("Atum lata (R$)",      min_value=0.0, value=6.0,  step=0.5)
            leite    = st.number_input("Leite 1L (R$)",       min_value=0.0, value=5.5,  step=0.5)

        with col3:
            st.markdown("**Frutas & Legumes**")
            banana   = st.number_input("Banana 1kg (R$)",     min_value=0.0, value=4.5,  step=0.5)
            tomate   = st.number_input("Tomate 1kg (R$)",     min_value=0.0, value=6.0,  step=0.5)
            cenoura  = st.number_input("Cenoura 1kg (R$)",    min_value=0.0, value=4.0,  step=0.5)
            batatadoce = st.number_input("Batata-doce 1kg (R$)", min_value=0.0, value=5.0, step=0.5)

        st.markdown("---")

        # ── Quantidades mensais estimadas por pessoa ──
        # (baseadas em consumo médio saudável)
        qtd_por_pessoa = {
            "arroz":      1.5,   # sacos 5kg / mês
            "feijao":     2.0,   # kg / mês
            "macarrao":   2.0,   # pacotes 500g / mês
            "aveia":      1.0,   # pacotes 500g / mês
            "frango":     3.0,   # kg / mês
            "ovos":       2.0,   # dúzias / mês
            "atum":       4.0,   # latas / mês
            "leite":      8.0,   # litros / mês
            "banana":     3.0,   # kg / mês
            "tomate":     2.0,   # kg / mês
            "cenoura":    1.5,   # kg / mês
            "batatadoce": 2.0,   # kg / mês
        }

        precos = {
            "arroz": arroz, "feijao": feijao, "macarrao": macarrao, "aveia": aveia,
            "frango": frango, "ovos": ovos, "atum": atum, "leite": leite,
            "banana": banana, "tomate": tomate, "cenoura": cenoura, "batatadoce": batatadoce,
        }

        nomes_exibicao = {
            "arroz": "Arroz (saco 5kg)", "feijao": "Feijão (kg)", "macarrao": "Macarrão (500g)",
            "aveia": "Aveia (500g)", "frango": "Frango (kg)", "ovos": "Ovos (dúzia)",
            "atum": "Atum (lata)", "leite": "Leite (L)", "banana": "Banana (kg)",
            "tomate": "Tomate (kg)", "cenoura": "Cenoura (kg)", "batatadoce": "Batata-doce (kg)",
        }

        calcular_eco = st.button("📊 Calcular Gasto Mensal", type="primary")

        if calcular_eco:
            total = 0.0
            itens_detalhados = []

            for item, qtd_unit in qtd_por_pessoa.items():
                qtd_total = qtd_unit * pessoas
                custo     = qtd_total * precos[item]
                total    += custo
                itens_detalhados.append((nomes_exibicao[item], qtd_total, precos[item], custo))

            st.markdown("---")
            st.subheader("📋 Detalhamento por alimento")

            col_h1, col_h2, col_h3, col_h4 = st.columns([3, 2, 2, 2])
            col_h1.markdown("**Alimento**")
            col_h2.markdown("**Qtd/mês**")
            col_h3.markdown("**Preço unit.**")
            col_h4.markdown("**Subtotal**")

            for nome, qtd, preco, subtotal in itens_detalhados:
                c1, c2, c3, c4 = st.columns([3, 2, 2, 2])
                c1.write(nome)
                c2.write(f"{qtd:.1f}")
                c3.write(f"R$ {preco:.2f}")
                c4.write(f"R$ {subtotal:.2f}")

            st.markdown("---")

            col_res1, col_res2, col_res3 = st.columns(3)
            col_res1.metric("💰 Total mensal", f"R$ {total:.2f}")
            col_res2.metric("👤 Por pessoa/mês", f"R$ {total/pessoas:.2f}")
            col_res3.metric("🍽️ Por pessoa/dia", f"R$ {total/pessoas/30:.2f}")

            # Comparação com ultraprocessados
            custo_ultra_dia = pessoas * 25.0  # estimativa R$25/pessoa/dia com fast food
            custo_ultra_mes = custo_ultra_dia * 30

            st.markdown("---")
            st.subheader("📊 Comparação: Comida caseira x Ultraprocessados")

            col_comp1, col_comp2 = st.columns(2)
            with col_comp1:
                st.success(f"🥗 **Alimentação saudável caseira**\nR$ {total:.2f}/mês para {pessoas} pessoa(s)")
            with col_comp2:
                st.error(f"🍔 **Estimativa com ultraprocessados/fast food**\nR$ {custo_ultra_mes:.2f}/mês para {pessoas} pessoa(s)")

            economia = custo_ultra_mes - total
            if economia > 0:
                st.info(f"💡 Cozinhando em casa com alimentos saudáveis, você economiza em média **R$ {economia:.2f} por mês** comparado a uma dieta baseada em fast food e ultraprocessados!")

            st.caption("*Estimativas baseadas em consumo médio. Os preços variam por região e estabelecimento.")

    # ── ABA 2: DICAS PARA ECONOMIZAR ─────────────────────────────────────────
    with aba2:
        st.subheader("💡 Como Comer Bem Gastando Menos")

        dicas = [
            {
                "titulo": "🗓️ Planeje as refeições da semana",
                "conteudo": [
                    "Antes de ir ao mercado, decida o que vai comer em cada dia da semana.",
                    "Isso evita compras por impulso e desperdício de alimentos.",
                    "Faça uma lista e **siga ela** no supermercado.",
                    "Exemplo: segunda — frango com arroz e salada; terça — omelete com legumes..."
                ]
            },
            {
                "titulo": "🌾 Prefira os alimentos básicos da cesta",
                "conteudo": [
                    "Arroz, feijão, ovos, frango, banana, cenoura e batata-doce são **baratos E nutritivos**.",
                    "Esses alimentos fornecem carboidratos, proteínas, vitaminas e minerais essenciais.",
                    "Combinados, cobrem boa parte das necessidades nutricionais diárias.",
                    "💰 Dica: o feijão com arroz juntos formam uma proteína completa!"
                ]
            },
            {
                "titulo": "📦 Compre a granel ou em embalagens maiores",
                "conteudo": [
                    "Arroz de 5kg sai muito mais barato por quilo do que o pacote de 1kg.",
                    "Feijão, aveia e lentilha a granel costumam ter preço menor.",
                    "Se tiver espaço para armazenar, compre em maior quantidade.",
                    "⚠️ Exceção: produtos frescos (frutas, legumes) — compre só o que vai consumir."
                ]
            },
            {
                "titulo": "🥚 Ovos são seus aliados",
                "conteudo": [
                    "O ovo é uma das proteínas mais baratas e completas que existem.",
                    "Uma dúzia de ovos pode render várias refeições: mexido, cozido, omelete, torta...",
                    "Rico em vitaminas A, D, B12 e minerais como ferro e zinco.",
                    "💡 Uma omelete com legumes é uma refeição completa e barata!"
                ]
            },
            {
                "titulo": "🌿 Sazonalidade: compre frutas e verduras da época",
                "conteudo": [
                    "Alimentos fora de estação são importados ou cultivados com mais custo — ficam mais caros.",
                    "Frutas da época têm melhor sabor, mais nutrientes e menor preço.",
                    "No Brasil, algumas frutas baratas o ano todo: banana, mamão, maracujá.",
                    "Feiras livres costumam ter preços menores que supermercados para frutas e verduras."
                ]
            },
            {
                "titulo": "🍳 Cozinhe em casa: o maior segredo da economia",
                "conteudo": [
                    "Um prato feito em casa custa em média 5 a 8x menos que o equivalente em restaurante.",
                    "Delivery e fast food são convenientes, mas pesam muito no bolso.",
                    "Cozinhar em lote (meal prep) economiza tempo e gás: faça arroz e feijão para a semana.",
                    "💡 Invista em temperos naturais (alho, cebola, cheiro-verde) — são baratos e evitam sal em excesso."
                ]
            },
            {
                "titulo": "🚫 Reduza ultraprocessados: saúde E economia",
                "conteudo": [
                    "Biscoito recheado, salgadinho, refrigerante e achocolatado têm alto custo e baixo valor nutricional.",
                    "Comparando: 1 pacote de biscoito recheado ≈ R$5 → mesma caloria de 4 bananas por R$1.",
                    "Cortar ou reduzir esses itens economiza dinheiro E melhora a saúde.",
                    "Substitua: refrigerante → suco de fruta natural; salgadinho → amendoim ou castanha."
                ]
            },
            {
                "titulo": "♻️ Aproveitamento integral dos alimentos",
                "conteudo": [
                    "Talos de couve e brócolis podem ser refogados — são nutritivos e vão ao lixo à toa.",
                    "Casca de abóbora pode virar chips no forno.",
                    "Caldo de legumes caseiro aproveita cascas e sobras.",
                    "O Brasil desperdiça 30% dos alimentos — aproveitar mais é economia e responsabilidade."
                ]
            },
        ]

        for dica in dicas:
            with st.expander(dica["titulo"], expanded=False):
                for linha in dica["conteudo"]:
                    st.markdown(f"- {linha}")

        st.markdown("---")
        st.markdown("### 🏆 Alimentos com melhor custo-benefício nutricional")

        ranking = [
            {"alimento": "🥚 Ovo",          "custo": "⭐ Baixíssimo",  "nutrientes": "Proteína completa, vitaminas A, D, B12, ferro"},
            {"alimento": "🫘 Feijão",        "custo": "⭐ Baixíssimo",  "nutrientes": "Proteína vegetal, ferro, fibras, carboidrato"},
            {"alimento": "🌾 Aveia",         "custo": "⭐⭐ Baixo",     "nutrientes": "Fibra solúvel, carboidrato complexo, proteína"},
            {"alimento": "🍌 Banana",        "custo": "⭐ Baixíssimo",  "nutrientes": "Potássio, vitamina B6, energia rápida"},
            {"alimento": "🍗 Frango",        "custo": "⭐⭐ Baixo",     "nutrientes": "Proteína magra, fósforo, niacina"},
            {"alimento": "🥕 Cenoura",       "custo": "⭐ Baixíssimo",  "nutrientes": "Betacaroteno (vitamina A), fibras, antioxidantes"},
            {"alimento": "🍠 Batata-doce",   "custo": "⭐⭐ Baixo",     "nutrientes": "Carboidrato complexo, vitamina A e C, potássio"},
            {"alimento": "🌿 Couve",         "custo": "⭐ Baixíssimo",  "nutrientes": "Cálcio, ferro, vitaminas K e C"},
        ]

        col_r1, col_r2, col_r3 = st.columns([2, 2, 4])
        col_r1.markdown("**Alimento**")
        col_r2.markdown("**Custo**")
        col_r3.markdown("**Principais nutrientes**")

        for r in ranking:
            c1, c2, c3 = st.columns([2, 2, 4])
            c1.write(r["alimento"])
            c2.write(r["custo"])
            c3.write(r["nutrientes"])

        st.caption("Referências de custo baseadas em médias de mercado brasileiro (2024).")
