import streamlit as st
import requests

def load_css():
    with open("styles/main.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

st.set_page_config(
    page_title="Insurance Premium Predictor",
    page_icon="🛡️",
    layout="wide"
)

load_css()

API_URL = "https://insurance-premium-api-mqi4.onrender.com/predict"

st.markdown("""

<div class="navbar">
    🛡️ PremiumPredict AI
    <small>FastAPI • Scikit-Learn • ML Powered</small>
</div>

""", unsafe_allow_html=True)


st.markdown("## Applicant Information")

col1, col2 = st.columns(2)

with col1:

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=119,
        value=30
    )

    weight = st.number_input(
        "Weight (kg)",
        min_value=1.0,
        value=65.0
    )

    income_lpa = st.number_input(
        "Annual Income (LPA)",
        min_value=0.1,
        value=10.0
    )

with col2:

    height = st.number_input(
        "Height (m)",
        min_value=0.5,
        max_value=2.4,
        value=1.7
    )

    smoker = st.selectbox(
        "Smoker",
        [True, False]
    )

    city = st.text_input(
        "City",
        value="Mumbai"
    )

occupation = st.selectbox(
    "Occupation",
    [
        'retired',
        'freelancer',
        'student',
        'government_job',
        'business_owner',
        'unemployed',
        'private_job'
    ]
)

if st.button(
    "🔍 Predict Premium Category",
    use_container_width=True
):

    input_data = {
        "age": age,
        "weight": weight,
        "height": height,
        "income_lpa": income_lpa,
        "smoker": smoker,
        "city": city,
        "occupation": occupation
    }

    try:

        with st.spinner("Analyzing risk profile..."):

            response = requests.post(
                API_URL,
                json=input_data
            )

        result = response.json()

        if response.status_code == 200:

            prediction = result["prediction_category"]

            category = prediction["predicted_category"]

            confidence = prediction["confidence"]

            probabilities = prediction["class_probabilities"]

            st.markdown("---")

            # st.markdown("## 📋 Prediction Result")
            st.markdown("""
            <div style="
            background: linear-gradient(90deg,#1e3a8a,#2563eb);
            padding:15px;
            border-radius:12px;
            margin-bottom:15px;
            ">
            <h2 style="color:white;margin:0;">
            📋 Prediction Result
            </h2>
            </div>
            """, unsafe_allow_html=True)
            # st.markdown(
            #     """
            #     <div class="result-card">
            #     <h2>Prediction Result</h2>
            #     </div>
            #     """,
            #     unsafe_allow_html=True
            # )

            if category == "Low":
                st.success(
                    f"🟢 Predicted Category: {category}"
                )

            elif category == "Medium":
                st.warning(
                    f"🟡 Predicted Category: {category}"
                )

            else:
                st.error(
                    f"🔴 Predicted Category: {category}"
                )

            st.subheader("🎯 Confidence Score")

            st.progress(confidence)

            st.metric(
                "Confidence",
                f"{confidence*100:.2f}%"
            )

            st.subheader(
                "📊 Probability Distribution"
            )

            c1, c2, c3 = st.columns(3)

            with c1:
                st.metric(
                    "Low",
                    f"{probabilities['Low']*100:.1f}%"
                )

            with c2:
                st.metric(
                    "Medium",
                    f"{probabilities['Medium']*100:.1f}%"
                )

            with c3:
                st.metric(
                    "High",
                    f"{probabilities['High']*100:.1f}%"
                )

            # st.subheader(
            #     "🔎 Model Output"
            # )

            # st.json(prediction)

        else:
            st.error(
                f"API Error: {response.status_code}"
            )

    except requests.exceptions.ConnectionError:

        st.error(
            "❌ Could not connect to FastAPI server."
        )

st.markdown("""
<div class="footer">
    Built with FastAPI • Streamlit • Pydantic |
    Insurance Premium Prediction System
</div>
""", unsafe_allow_html=True) 