import streamlit as st
from google import genai
import os

# 1. НАЛАШТУВАННЯ ДИЗАЙНУ СТОРІНКИ (Темна агро-тема)
st.set_page_config(page_title="AgroDoctor AI", page_icon="🌱", layout="wide")

# Стилі для створення темного інтерфейсу
st.markdown("""
    <style>
    .stApp { background-color: #0b1313; color: #e0e0e0; }
    h1 { color: #ffffff !important; font-weight: 700; }
    .stTextArea textarea { background-color: #0e1a1a !important; color: #ffffff !important; border: 1px solid #1a2e2e !important; }
    .stButton>button { background-color: #1b4332 !important; color: #40c057 !important; border: 1px solid #2d6a4f !important; border-radius: 12px; padding: 10px 24px; }
    .stButton>button:hover { background-color: #2d6a4f !important; color: #ffffff !important; }
    .sidebar .sidebar-content { background-color: #0e1a1a !important; }
    .diagnosis-box { background-color: #112222; border: 1px solid #223e3e; padding: 20px; border-radius: 15px; margin-top: 20px; }
    </style>
""", unsafe_allow_html=True)

# 2. БІЧНА ПАНЕЛЬ (Sidebar)
with st.sidebar:
    st.markdown("### 🌱 AgroDoctor AI")
    st.caption("Ваш цифровий агроном")
    st.write("---")
    st.button("➕ Новий діагноз", use_container_width=True)
    st.button("📜 Історія консультацій", use_container_width=True)

# 3. ГОЛОВНИЙ ЕКРАН
st.caption("✦ ШТУЧНИЙ ІНТЕЛЕКТ GEMINI")
st.title("📊 Діагностика рослин")
st.write("Опишіть симптоми, які ви спостерігаєте на ваших культурах. Вкажіть вид рослини, характер плям, колір листя та інші деталі для найточнішого діагнозу.")

# Поле для введення тексту
user_input = st.text_area(
    label="Що сталося з рослиною?",
    placeholder="Напишіть тут... Наприклад: На листі томатів з'явилися жовті плями з коричневою облямівкою, нижнє листя скручується...",
    height=150,
    label_visibility="collapsed"
)

# 4. ЛОГІКА РОБОТИ ШІ
if st.button("🔍 Отримати діагноз"):
    if user_input.strip() == "":
        st.warning("Будь ласка, опишіть симптоми рослини перед запуском аналізу.")
    else:
        with st.spinner("AgroDoctor аналізує дані..."):
            try:
                # Для роботи на комп'ютері переконайся, що в системі встановлено змінну GEMINI_API_KEY
                # Якщо ключа немає, можна тимчасово вставити його прямо в код замість os.environ.get:
                # client = genai.Client(api_key="ТВІЙ_КЛЮЧ_ТУТ")
                client = genai.Client()
                
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=user_input,
                    config={
                        'system_instruction': "Ти — AgroDoctor AI, досвідчений український агроном та експерт із хвороб рослин. Твоє завдання — проаналізувати симптоми, які описує користувач, поставити точний діагноз (назва хвороби або шкідника), пояснити причини та дати чіткі, практичні поради щодо лікування та профілактики українською мовою. Пиши структуровано, використовуючи списки."
                    }
                )
                
                st.markdown('<div class="diagnosis-box">', unsafe_allow_html=True)
                st.success("🌿 Результат аналізу AgroDoctor:")
                st.write(response.text)
                st.markdown('</div>', unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"Помилка з'єднання з ШІ: {e}")
