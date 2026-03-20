import streamlit as st
import pandas as pd
import pickle



import streamlit as st

st.markdown("""
<style>

/* 🌈 Bright clean background */
.stApp {
    background: linear-gradient(120deg, #f0faff, #ffffff, #e6f7ff);
    overflow: hidden;
}

/* 🔍 Scanner line */
.scanner {
    position: fixed;
    width: 100%;
    height: 4px;
    background: linear-gradient(90deg, transparent, #00c6ff, transparent);
    top: 0;
    animation: scanMove 4s linear infinite;
}

/* scanner animation */
@keyframes scanMove {
    0% { top: 0%; }
    100% { top: 100%; }
}

/* 📊 Data stream lines */
.stream {
    position: fixed;
    width: 2px;
    height: 100px;
    background: rgba(0, 198, 255, 0.5);
    animation: streamMove 6s linear infinite;
}

/* multiple streams */
.stream:nth-child(2) { left: 20%; animation-delay: 1s; }
.stream:nth-child(3) { left: 40%; animation-delay: 2s; }
.stream:nth-child(4) { left: 60%; animation-delay: 3s; }
.stream:nth-child(5) { left: 80%; animation-delay: 4s; }

/* stream animation */
@keyframes streamMove {
    0% { transform: translateY(-100px); opacity: 0; }
    50% { opacity: 1; }
    100% { transform: translateY(100vh); opacity: 0; }
}

/* 💡 glowing AI core */
.core {
    position: fixed;
    width: 250px;
    height: 250px;
    background: radial-gradient(circle, rgba(0,198,255,0.4), transparent);
    border-radius: 50%;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    animation: corePulse 3s infinite;
}

/* pulse */
@keyframes corePulse {
    0% { transform: translate(-50%, -50%) scale(0.9); }
    50% { transform: translate(-50%, -50%) scale(1.2); }
    100% { transform: translate(-50%, -50%) scale(0.9); }
}

/* 🧠 floating keywords */
.keyword {
    position: fixed;
    font-size: 20px;
    color: rgba(0,114,255,0.3);
    animation: floatText 12s linear infinite;
}

/* different keywords */
.keyword:nth-child(6) { left: 10%; top: 90%; animation-delay: 0s; }
.keyword:nth-child(7) { left: 30%; top: 75%; animation-delay: 3s; }
.keyword:nth-child(8) { left: 55%; top: 60%; animation-delay: 6s; }
.keyword:nth-child(9) { left: 80%; top: 45%; animation-delay: 9s; }

/* keyword animation */
@keyframes floatText {
    0% { transform: translateY(100vh); }
    100% { transform: translateY(-10vh); }
}

/* text readability */
h1, h2, h3, p, label {
    color: #003366 !important;
    font-weight: 600;
}

</style>

<!-- Scanner -->
<div class="scanner"></div>

<!-- Streams -->
<div class="stream"></div>
<div class="stream"></div>
<div class="stream"></div>
<div class="stream"></div>

<!-- Core -->
<div class="core"></div>

<!-- Keywords -->
<div class="keyword">Churn</div>
<div class="keyword">Prediction</div>
<div class="keyword">AI Model</div>
<div class="keyword">Customer Risk</div>


""", unsafe_allow_html=True)
# Load the trained model
model = pickle.load(open('churn_model.pkl', 'rb'))

st.title("📉 📉Telco Customer Churn Prediction")

# --- User Inputs ---
tenure = st.number_input("Tenure (months) - how long a customer has been using the service.", min_value=0, max_value=100, value=12)
monthly_charges = st.number_input("Monthly Charges", min_value=0.0, max_value=1000.0, value=70.0)
contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])

# --- Preprocess UI input to match trained model ---
# 1. Create a dataframe with all model features
all_features = model.feature_names_in_
input_data = pd.DataFrame(columns=all_features)

# 2. Fill numeric features
input_data.loc[0, 'tenure'] = tenure
input_data.loc[0, 'MonthlyCharges'] = monthly_charges

# 3. One-Hot Encode Contract
if 'Contract_One year' in all_features and 'Contract_Two year' in all_features:
    if contract == 'One year':
        input_data['Contract_One year'] = 1
        input_data['Contract_Two year'] = 0
    elif contract == 'Two year':
        input_data['Contract_One year'] = 0
        input_data['Contract_Two year'] = 1
    else:  # Month-to-month
        input_data['Contract_One year'] = 0
        input_data['Contract_Two year'] = 0

# 4. Fill all other missing features with 0
for col in all_features:
    if col not in input_data.columns:
        input_data[col] = 0

# --- Predict on button click ---
if st.button("Predict Churn"):
    
    prediction = model.predict(input_data)

    try:
        prob = model.predict_proba(input_data)[0][1]
    except:
        prob = 0.0

    if prediction[0] == 1:
        st.markdown(f"❌ High Risk of Churn ({prob*100:.2f}%)")
    else:
        st.markdown(f"✅ Low Risk of Churn ({prob*100:.2f}%)")

    st.progress(float(prob))
    
    # 2. Get churn probability (IMPORTANT)
    prob = model.predict_proba(input_data)[0][1]

    # 3. Show result with score
    if prediction[0] == 1:
        st.markdown(
            f"<h3 style='color:red'>❌ High Risk of Churn ({prob*100:.2f}%)</h3>",
            unsafe_allow_html=True
        )
        st.warning("Customer may leave soon. Take action!")
    else:
        st.markdown(
            f"<h3 style='color:green'>✅ Low Risk of Churn ({prob*100:.2f}%)</h3>",
            unsafe_allow_html=True
        )
        st.success("Customer is likely to stay.")

    # 4. Add visual indicator (very important)
    st.subheader("Churn Probability Score")
    st.progress(float(prob))
