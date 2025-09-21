
import streamlit as st
import pandas as pd

st.set_page_config(page_title="App de Compras", layout="wide")

st.title("🛒 Lista de Compras do Restaurante")

# Upload da planilha
uploaded_file = st.file_uploader("📂 Carregue sua planilha (Excel ou CSV)", type=["xlsx", "csv"])

if uploaded_file:
    # Ler planilha
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    # Garantir colunas necessárias
    if "Item" not in df.columns:
        st.error("A planilha precisa ter uma coluna chamada 'Item'")
    else:
        if "Quantidade a Comprar" not in df.columns:
            df["Quantidade a Comprar"] = ""

        # Adicionar coluna de status se não existir
        if "Comprado" not in df.columns:
            df["Comprado"] = False

        # Categorias organizadas
        categorias = {
            "🥦 Hortifruti": ["Frutas para Geléia","Tomate Cereja","Tomate","Tomate seco","Cebola normal","Cebola roxa","Cebola branca",
                             "Cabeça de alho","Alho","Batata Asterix","Batata bolinha","Cenoura","Brócolis","Couve","Pimenta biquinho",
                             "Pimenta dedo de moça","Pimentão","Cebolinha","Salsa comum","Salsa crespa","Manjericão","Alecrim","Louro","Tomilho"],
            "🍖 Carnes e Peixes": ["Lula","Pescada Cambucu","Bacalhau em posta 8/10","Bacalhau desfiado","Ostras frescas","Mexilhão",
                                   "Polvo","Camarão","Filé mgnion","Bisteca","Peito de frango","Moela","Moelas","Presunto cru","Bacon","Barriga para rijões"],
            "🧀 Laticínios": ["Ovo","Ovos","Queijo de Cabra","Queijo Gorgonzola","Queijo Parmesão","Queijo Saint Marcelain",
                              "Queijo Prato","Catupiry","Leite integral","Leite de coco"],
            "🍞 Pães e Massas": ["Pão de rabanada","Pão de azeite","Pão de lanche","pao de lanche","Fetuccine","Pastel de nata"],
            "🧂 Temperos": ["Páprica Defumada","Pó de camarão","Pimenta de Molho","Zimbro","Canela em pau","Mostarda djon","Shoyu",
                           "Vinagre tinto","Sal","Sal de parrilha","Açúcar"],
            "🛢️ Óleos e Conservas": ["Azeite","Azeite galão","Azeitona Preta","Azeitona verde","Azeitona verde  sem caroço","Azeitona roxa com caroço",
                                     "Maionese","Palmito"],
            "🌾 Grãos e Secos": ["Arroz","Arroz branco","Arroz Parbolizado","Feijão","feijão funcionário","café funcionário","Farinha de Trigo",
                                "farinha panko","Farofa","maisena","Panko – sacolão saúde","Amêndoas","Nozes"],
            "🍨 Sobremesas": ["Sorvete creme","sorvete de creme","sorvete"],
            "🧹 Limpeza e Utensílios": ["Guardanapos","Papel Higiênico","Papel toalha","Copos de Vidro",
                "Marmitex alum. 500 ml","Marmitex alum. 750 ml","Marmitex alum. 1000ml","Marmitex alum. 1500 ml",
                "Sacola de papelão G","Sacola de papelão m","Touca para funcionários","Touca funcionário","Luva de vinil",
                "Sacos para lixo 60l preto","Sacos para lixo 20 l branco","saco de lixo","saco avacuo",
                "Álcool Gel","Álcool 70º","Detergente","Veja multiuso","veja  multiuso","Sanitizante para legumes",
                "Desinfetante","Esponja louça","Esponja de louça","Bombril","bombriil","palha de aço",
                "pano de saco grosso","Cândida 5L","Papel filme","Papel alumínio","papel manteiga decorativo",
                "bobina","IPIS"]
        }

        categoria = st.sidebar.selectbox("📂 Escolha a categoria", list(categorias.keys()))

        # Filtrar os itens da categoria
        itens_cat = categorias[categoria]
        df_cat = df[df["Item"].isin(itens_cat)].reset_index(drop=True)

        st.subheader(f"Categoria: {categoria}")

        for i in df_cat.index:
            col1, col2, col3 = st.columns([3,2,1])
            with col1:
                st.text(df_cat.at[i,"Item"])
            with col2:
                df_cat.at[i,"Quantidade a Comprar"] = st.text_input(
                    f"Qtd_{i}", value=str(df_cat.at[i,"Quantidade a Comprar"]), label_visibility="collapsed"
                )
            with col3:
                df_cat.at[i,"Comprado"] = st.checkbox("Comprado", value=bool(df_cat.at[i,"Comprado"]), key=f"chk_{i}")

        # Atualizar dataframe geral
        df.update(df_cat)

        # Filtro para mostrar só pendentes
        if st.checkbox("👀 Mostrar apenas itens não comprados"):
            st.dataframe(df[df["Comprado"] == False])
        else:
            st.dataframe(df)

        # Exportar
        @st.cache_data
        def to_excel(df):
            from io import BytesIO
            output = BytesIO()
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                df.to_excel(writer, index=False)
            return output.getvalue()

        st.download_button(
            "⬇️ Baixar lista atualizada (Excel)",
            to_excel(df),
            file_name="lista_atualizada.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
