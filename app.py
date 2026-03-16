# import streamlit as st
# import pandas as pd
# import plotly.graph_objects as go
# from src.pipeline.predict_pipeline import PredictPipeline

# st.set_page_config(page_title="AI Gym Calories Predictor", layout="wide")

# # ---------- GLOBAL CSS ----------
# st.markdown("""
# <style>

# .stApp{
# background: linear-gradient(120deg,#f7fbff,#eef4ff,#f9fcff);
# }

# .hero-title{
# font-size:50px;
# font-weight:700;
# text-align:center;
# color:#1f3c88;
# margin-top:10px;
# }

# .hero-subtitle{
# text-align:center;
# font-size:20px;
# color:#555;
# margin-bottom:40px;
# }

# .feature-card{
# background:white;
# padding:25px;
# border-radius:15px;
# box-shadow:0px 6px 20px rgba(0,0,0,0.08);
# text-align:center;
# transition:0.3s;
# }

# .feature-card:hover{
# transform:translateY(-5px);
# }

# .metric-card{
# background:white;
# padding:20px;
# border-radius:12px;
# box-shadow:0px 4px 12px rgba(0,0,0,0.08);
# text-align:center;
# }

# .footer{
# text-align:center;
# color:gray;
# font-size:14px;
# margin-top:40px;
# }

# </style>
# """, unsafe_allow_html=True)

# # ---------- HERO SECTION ----------
# st.markdown("<div class='hero-title'>🏋️ AI Gym Calories Burn Predictor</div>", unsafe_allow_html=True)

# st.markdown("<div class='hero-subtitle'>Predict how many calories you burn during workouts using Machine Learning</div>", unsafe_allow_html=True)

# # ---------- SIDEBAR INPUTS ----------
# st.sidebar.header("Workout Details")

# gender = st.sidebar.selectbox("Gender", ["male","female"])
# age = st.sidebar.slider("Age",10,60)
# height = st.sidebar.number_input("Height (cm)",150,210)
# weight = st.sidebar.number_input("Weight (kg)",40,120)
# duration = st.sidebar.slider("Workout Duration (minutes)",5,120)
# heart_rate = st.sidebar.slider("Heart Rate",60,180)
# body_temp = st.sidebar.slider("Body Temperature",36,42)

# predict = st.sidebar.button("🔥 Predict Calories")

# # ---------- FEATURE SECTION ----------
# col1,col2,col3 = st.columns(3)

# with col1:
#     st.markdown("""
#     <div class='feature-card'>
#     <h3>🔥 Calories Tracking</h3>
#     <p>Estimate calories burned during workouts using AI models.</p>
#     </div>
#     """, unsafe_allow_html=True)

# with col2:
#     st.markdown("""
#     <div class='feature-card'>
#     <h3>💓 Heart Rate Analysis</h3>
#     <p>Heart rate intensity plays a key role in calorie burning.</p>
#     </div>
#     """, unsafe_allow_html=True)

# with col3:
#     st.markdown("""
#     <div class='feature-card'>
#     <h3>⏱ Workout Optimization</h3>
#     <p>Adjust workout duration to reach your fitness goals faster.</p>
#     </div>
#     """, unsafe_allow_html=True)

# st.write("")
# st.write("")

# # ---------- PREDICTION ----------
# if predict:

#     data = pd.DataFrame({
#         "Gender":[gender],
#         "Age":[age],
#         "Height":[height],
#         "Weight":[weight],
#         "Duration":[duration],
#         "Heart_Rate":[heart_rate],
#         "Body_Temp":[body_temp]
#     })

#     pipeline = PredictPipeline()

#     result = pipeline.predict(data)

#     calories = round(result[0],2)

#     st.success(f"🔥 Estimated Calories Burned: {calories} kcal")

#     st.write("")

#     # ---------- METRIC CARDS ----------
#     m1,m2,m3 = st.columns(3)

#     with m1:
#         st.markdown(f"""
#         <div class='metric-card'>
#         <h4>Calories Burned</h4>
#         <h2>{calories} kcal</h2>
#         </div>
#         """, unsafe_allow_html=True)

#     with m2:
#         st.markdown(f"""
#         <div class='metric-card'>
#         <h4>Workout Duration</h4>
#         <h2>{duration} min</h2>
#         </div>
#         """, unsafe_allow_html=True)

#     with m3:
#         st.markdown(f"""
#         <div class='metric-card'>
#         <h4>Heart Rate</h4>
#         <h2>{heart_rate} bpm</h2>
#         </div>
#         """, unsafe_allow_html=True)

#     st.write("")
#     st.write("")

#     # ---------- WORKOUT INTENSITY ----------
#     if calories < 150:
#         intensity = "Light Workout"
#         color = "#2ecc71"

#     elif calories < 350:
#         intensity = "Moderate Workout"
#         color = "#f1c40f"

#     else:
#         intensity = "Intense Workout"
#         color = "#e74c3c"

#     st.subheader(f"Workout Intensity Level: {intensity}")

#     # ---------- CALORIE GAUGE ----------
#     fig = go.Figure(go.Indicator(
#         mode="gauge+number",
#         value=calories,
#         title={'text':"Calories Burn Meter"},
#         gauge={
#             'axis':{'range':[0,600]},
#             'bar':{'color':color},
#             'steps':[
#                 {'range':[0,150],'color':"#c8f7c5"},
#                 {'range':[150,350],'color':"#ffeaa7"},
#                 {'range':[350,600],'color':"#fab1a0"}
#             ]
#         }
#     ))

#     st.plotly_chart(fig,use_container_width=True)

# # ---------- FOOTER ----------
# st.markdown("""

# </div>
# """, unsafe_allow_html=True)




















import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from src.pipeline.predict_pipeline import PredictPipeline

st.set_page_config(page_title="AI Gym Calories Predictor", layout="wide")

# ---------- MODERN CSS ----------
st.markdown("""
<style>

.stApp{
background: linear-gradient(135deg,#eef2ff,#f8fbff,#ffffff);
font-family: 'Segoe UI';
}

.hero{
text-align:center;
padding:30px;
}

.hero-title{
font-size:52px;
font-weight:700;
color:#1f3c88;
}

.hero-sub{
font-size:18px;
color:#555;
}

.glass-card{
background: rgba(255,255,255,0.7);
padding:25px;
border-radius:18px;
box-shadow:0 8px 20px rgba(0,0,0,0.08);
backdrop-filter: blur(10px);
text-align:center;
}

.metric-card{
background:white;
padding:20px;
border-radius:15px;
box-shadow:0px 6px 15px rgba(0,0,0,0.08);
text-align:center;
}

.footer{
text-align:center;
color:#888;
margin-top:40px;
}

</style>
""", unsafe_allow_html=True)

# ---------- HERO ----------
st.markdown("""
<div class='hero'>
<div class='hero-title'>🏋️ AI Gym Calories Predictor</div>
<div class='hero-sub'>Predict calories burned during workouts using Machine Learning</div>
</div>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
st.sidebar.header("Workout Details")

model_name = st.sidebar.selectbox(
    "Select ML Model",
    [
        "linear_regression",
        "decision_tree",
        "random_forest",
        "gradient_boosting",
        "knn",
        "xgboost",
        "catboost"
    ]
)

gender = st.sidebar.selectbox("Gender", ["male","female"])
age = st.sidebar.slider("Age",10,60)
height = st.sidebar.number_input("Height (cm)",150,210)
weight = st.sidebar.number_input("Weight (kg)",40,120)
duration = st.sidebar.slider("Workout Duration (minutes)",5,120)
heart_rate = st.sidebar.slider("Heart Rate",60,180)
body_temp = st.sidebar.slider("Body Temperature",36,42)

predict = st.sidebar.button("🔥 Predict Calories")

# ---------- FEATURE CARDS ----------
c1,c2,c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class='glass-card'>
    <h3>🔥 Calories Tracking</h3>
    <p>AI predicts energy burned during workouts.</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class='glass-card'>
    <h3>💓 Heart Rate Analysis</h3>
    <p>Heart rate intensity impacts calorie burn.</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class='glass-card'>
    <h3>⏱ Workout Optimization</h3>
    <p>Understand how workout duration affects results.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# ---------- PREDICTION ----------
if predict:

    data = pd.DataFrame({
        "Gender":[gender],
        "Age":[age],
        "Height":[height],
        "Weight":[weight],
        "Duration":[duration],
        "Heart_Rate":[heart_rate],
        "Body_Temp":[body_temp]
    })

    pipeline = PredictPipeline()
    # result = pipeline.predict(data)
    result = pipeline.predict(data,model_name)
    calories = round(result[0],2)

    st.success(f"🔥 Estimated Calories Burned: {calories} kcal")

    # ---------- METRIC DASHBOARD ----------
    m1,m2,m3 = st.columns(3)

    with m1:
        st.markdown(f"""
        <div class='metric-card'>
        <h4>Calories Burned</h4>
        <h2>{calories} kcal</h2>
        </div>
        """, unsafe_allow_html=True)

    with m2:
        st.markdown(f"""
        <div class='metric-card'>
        <h4>Workout Duration</h4>
        <h2>{duration} min</h2>
        </div>
        """, unsafe_allow_html=True)

    with m3:
        st.markdown(f"""
        <div class='metric-card'>
        <h4>Heart Rate</h4>
        <h2>{heart_rate} bpm</h2>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    # ---------- INTENSITY ----------
    if calories < 150:
        intensity = "Light Workout"
        color = "#2ecc71"

    elif calories < 350:
        intensity = "Moderate Workout"
        color = "#f1c40f"

    else:
        intensity = "Intense Workout"
        color = "#e74c3c"

    st.subheader(f"Workout Intensity: {intensity}")

    # ---------- RADIAL CALORIE RING ----------
    ring_col, gauge_col = st.columns(2)

    with ring_col:

        fig_ring = go.Figure(go.Pie(
            values=[calories, 600-calories],
            hole=0.80,
            marker_colors=[color,"#eeeeee"]
        ))

        fig_ring.update_layout(
            showlegend=False,
            annotations=[dict(text=f"{calories} kcal",
            x=0.5,y=0.5,font_size=32,showarrow=False)]
        )

        st.plotly_chart(fig_ring,use_container_width=True)

    # ---------- GAUGE METER ----------
    with gauge_col:

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=calories,
            title={'text':"Calories Burn Meter"},
            gauge={
                'axis':{'range':[0,600]},
                'bar':{'color':color},
                'steps':[
                    {'range':[0,150],'color':"#c8f7c5"},
                    {'range':[150,350],'color':"#ffeaa7"},
                    {'range':[350,600],'color':"#fab1a0"}
                ]
            }
        ))

        st.plotly_chart(fig,use_container_width=True)

    # ---------- PROGRESS BAR ----------
    st.subheader("Daily Burn Progress")

    # progress = min(calories/600,1)

    # st.progress(progress)
    progress = max(0, min(calories/600, 1))
    st.progress(progress)

    st.caption(f"{int(progress*100)}% of recommended 600 kcal burn")

# ---------- FOOTER ----------
st.markdown("""

</div>
""", unsafe_allow_html=True)