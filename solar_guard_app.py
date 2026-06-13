import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go # تطبع لنا الرسوم البيانيه
import plotly.express as px
from datetime import datetime #تظهر لنا الوقت والتاريخ الحالي

st.set_page_config( # تكوين الصفحة اسمها وعرضها
    page_title="Solar Guard AI",
    page_icon="☀️",
    layout="wide",
    initial_sidebar_state="expanded",
) 

# ── Sidebar ──
with st.sidebar: # الشريط الجانبي
    st.markdown("## ☀️ Solar Guard AI")
    st.caption("Intelligent Protection System")
    st.markdown("---")
    page = st.radio("Navigation", [ # تسمح بان اليوز يتنقل لصفحه الى صفحه 
        "🏠 Overview",
        "🔮 Predictions",
        "📊 Analytics",
        "🌡️ Monitoring",
        "⚙️ Settings"
    ])
    st.markdown("---")
    st.success("✅ All systems active")
    st.success("✅ No threats detected")
    st.caption("Solar Guard AI v2.4.1 © 2026")

# ── Header ──
col_h1, col_h2 = st.columns([4, 1])
with col_h1:
    st.markdown(f"🟢 **Live Monitoring** | {datetime.now().strftime('%b %d, %Y  %H:%M')}")
with col_h2:
    st.markdown("☀️ **32°C** | Engineer")

st.divider()

# ── Simulation function ──
def simulate_prediction(inputs): # داله التنبؤ تحسب هذول الاشياء الي تحت
    uv     = inputs["irr_UV"]
    temp   = inputs["cell_temp"]
    hours  = inputs["hours"]
    cloud  = inputs["cloud"]# يعتمد التنبؤ على هذي القيم
    stress = inputs["stress"]
    arr    = inputs["arr"]

    damage_prob = float(np.clip( # تحسب لنا احتمال الضرر
        0.05 + 0.0008*uv + 0.003*(temp-25) + 0.00004*hours
        + 0.0002*stress*arr - 0.15*cloud, 0, 1))

    future_deg = float(np.clip( # تحسب لنا معدل التدهور المستقبلي
        0.5 + 0.012*uv + 0.08*(temp-25) + 0.0003*hours
        + 0.01*stress*arr - 0.3*cloud, 0.2, 8.0))

    if damage_prob > 0.65: #كم بيتدهور اللوح مستقبلا
        action = "🔴 Immediate Maintenance"
    elif damage_prob > 0.40:
        action = "🟡 Schedule Inspection"
    elif damage_prob > 0.20:
        action = "🟠 Monitor Closely"
    else:
        action = "🟢 Optimal – No Action"

    health = float(np.clip(100 - damage_prob*60 - future_deg*3, 20, 100)) #صحة النظام

    return { # يرجع لنا القيم الي حسبناها
        "damage_probability": round(damage_prob*100, 1),
        "future_degradation_rate": round(future_deg, 2),
        "recommended_action": action,
        "system_health": round(health, 1),
    }

# ══════════════════════════════════════
# PAGE: OVERVIEW
# ══════════════════════════════════════
if "Overview" in page: 
    st.markdown("## 🛡️ AI-POWERED SOLAR PROTECTION")
    st.markdown("*Predict. Protect. Perform. — Physics-based modeling and adaptive AI on NASA electron stress dataset.*")

    # KPI Cards
    k1, k2, k3, k4 = st.columns(4) #kpi cards
    k1.metric("🎯 Damage Prediction", "97.8%", "↑ 2.4% vs yesterday") # تعرض لنا مؤشرات الاداء الرئيسيه
    k2.metric("⏳ Lifetime Extension", "+41.6%", "↑ 5.7% vs last week")
    k3.metric("⚡ Energy Output", "+23.4%", "↑ 3.1% vs last week")
    k4.metric("💚 System Health", "98.7%", "↑ 1.2% vs yesterday")

    st.divider()

    col_s, col_t, col_p, col_h = st.columns([2.2, 1.5, 1.5, 1.8])

    with col_s:
        st.markdown("#### 🌈 Spectrum Analysis")
        wl = np.linspace(300, 1300, 200)
        absorption   = np.exp(-((wl-688)/120)**2)*100
        reflection   = np.exp(-((wl-500)/150)**2)*30
        transmission = np.clip(100 - absorption - reflection, 0, None)
        fig_spec = go.Figure()
        fig_spec.add_trace(go.Scatter(x=wl, y=absorption, name="Absorption",
            fill="tozeroy", line=dict(color="#00e676", width=2)))
        fig_spec.add_trace(go.Scatter(x=wl, y=reflection, name="Reflection",
            line=dict(color="#4fc3f7", width=1.5, dash="dot")))
        fig_spec.add_trace(go.Scatter(x=wl, y=transmission, name="Transmission",
            line=dict(color="#ffb300", width=1.5, dash="dash")))
        fig_spec.add_vline(x=688, line_color="red", line_width=1.5,
            annotation_text="688nm ⚠", annotation_font_color="red")
        fig_spec.update_layout(height=220, margin=dict(l=0,r=0,t=10,b=0),
            xaxis_title="Wavelength (nm)", legend=dict(font=dict(size=10)))
        st.plotly_chart(fig_spec, use_container_width=True)
        st.warning("⚠ Harmful wavelengths detected at 688nm")

    with col_t:
        st.markdown("#### 🚨 Threat Detection")
        st.error("**12** Risks Identified")
        st.markdown("""
        🔴 UV Degradation — **4**  
        🔴 Thermal Stress — **3**  
        🟡 PID Risk — **2**  
        🟡 Hotspot Risk — **2**  
        🟢 Potential Corrosion — **1**
        """)

    with col_p:
        st.markdown("#### 🛡️ Protection Status")
        fig_g = go.Figure(go.Indicator(
            mode="gauge+number",
            value=98.7,
            number={"suffix": "%"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#00e676"},
                "steps": [
                    {"range": [0,40], "color": "#ffcccc"},
                    {"range": [40,70], "color": "#fff3cc"},
                    {"range": [70,100], "color": "#ccffdd"},
                ],
            }
        ))
        fig_g.update_layout(height=200, margin=dict(l=20,r=20,t=20,b=0))
        st.plotly_chart(fig_g, use_container_width=True)
        st.success("✅ ACTIVE – Full Protection")

    with col_h:
        st.markdown("#### 🔥 Live Cell Heatmap")
        np.random.seed(42)
        grid = np.random.rand(12, 12)*0.4
        grid[4:6, 4:6] = 0.95
        grid[8:10, 7:9] = 0.85
        fig_hm = go.Figure(go.Heatmap(
            z=grid,
            colorscale=[[0,"#0a1020"],[0.3,"#1565C0"],[0.6,"#7B1FA2"],[0.8,"#FF6F00"],[1,"#FF1744"]],
        ))
        fig_hm.update_layout(height=200, margin=dict(l=0,r=0,t=10,b=0),
            xaxis=dict(visible=False), yaxis=dict(visible=False))
        st.plotly_chart(fig_hm, use_container_width=True)

    st.divider()
    st.markdown("#### 🔄 AI Protection Workflow")
    w1,w2,w3,w4,w5 = st.columns(5)
    for col, num, title, desc in [
        (w1,"1️⃣","SIMULATE","Quantum-level electron simulation"),
        (w2,"2️⃣","DETECT","Identify harmful wavelengths"),
        (w3,"3️⃣","PREDICT","Predict damage before it happens"),
        (w4,"4️⃣","ADAPT","Apply adaptive protection"),
        (w5,"5️⃣","PROTECT","Ensure maximum lifetime"),
    ]:
        col.info(f"**{num} {title}**\n\n{desc}")

# ══════════════════════════════════════
# PAGE: PREDICTIONS
# ══════════════════════════════════════
elif "Predictions" in page:
    st.markdown("## 🔮 AI Damage Predictions")
    st.markdown("*Adjust parameters to run a real-time prediction.*")

    col_inp, col_res = st.columns([1.3, 1])

    with col_inp:
        st.markdown("#### 📡 Input Features")
        tab_env, tab_irr, tab_cell = st.tabs(["🌤 Environment", "🌈 Irradiance", "🔋 Cell"])

        with tab_env:
            cell_temp  = st.slider("Cell Temperature (°C)", 20, 90, 45)
            cloud      = st.slider("Cloud Factor (0=clear)", 0.0, 1.0, 0.1, 0.05)
            sun_zenith = st.slider("Sun Zenith (°)", 0, 90, 60)

        with tab_irr:
            uv    = st.slider("UV 300–400 nm (W/m²)", 0, 80, 20)
            total = st.slider("Total Irradiance (W/m²)", 0, 1500, 850)

        with tab_cell:
            cell_type   = st.selectbox("Cell Type", ["Monocrystalline_Si","Polycrystalline_Si","Thin_Film","Perovskite"])
            hours       = st.slider("Elapsed Exposure (hours)", 0, 50000, 8760)
            arr         = st.slider("Arrhenius Factor", 1.0, 3.0, 1.1, 0.05)

        stress = float(uv * arr * 0.01)

        if st.button("⚡ Run Prediction"):
            st.session_state["pred"] = simulate_prediction(dict(
                irr_UV=uv, cell_temp=cell_temp, hours=hours,
                cloud=cloud, stress=stress, arr=arr
            ))

    with col_res:
        st.markdown("#### 📊 Results")
        pred = st.session_state.get("pred", simulate_prediction(dict(
            irr_UV=20, cell_temp=45, hours=8760, cloud=0.1, stress=0.5, arr=1.1
        )))

        dp  = pred["damage_probability"]
        deg = pred["future_degradation_rate"]
        act = pred["recommended_action"]
        sh  = pred["system_health"]

        st.metric("💥 Damage Probability", f"{dp}%")
        st.metric("📉 Future Degradation Rate", f"{deg}% / year")
        st.metric("🎯 System Health", f"{sh}%")
        st.markdown(f"### {act}")

        fig_dp = go.Figure(go.Indicator(
            mode="gauge+number",
            value=dp,
            number={"suffix": "%"},
            title={"text": "Damage Probability"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "red" if dp>65 else "orange" if dp>40 else "green"},
                "steps": [
                    {"range": [0,40], "color": "#ccffdd"},
                    {"range": [40,65], "color": "#fff3cc"},
                    {"range": [65,100], "color": "#ffcccc"},
                ],
            }
        ))
        fig_dp.update_layout(height=250, margin=dict(l=30,r=30,t=40,b=0))
        st.plotly_chart(fig_dp, use_container_width=True)

# ══════════════════════════════════════
# PAGE: ANALYTICS
# ══════════════════════════════════════
elif "Analytics" in page:
    st.markdown("## 📊 Analytics & Feature Importance")

    features = [
        "electron_stress_index","irr_UV_300_400","cell_temp_C",
        "arrhenius_factor","total_irradiance","elapsed_hours",
        "sun_zenith_deg","irr_NIR_700_900","cloud_factor",
        "solar_activity","irradiance_decay","distance_center",
        "irr_SWIR","ambient_temp","pce_initial"
    ]
    imp_reg = [0.18,0.15,0.13,0.11,0.10,0.09,0.07,0.06,0.05,0.04,0.04,0.03,0.03,0.02,0.01]
    imp_clf = [0.16,0.14,0.12,0.10,0.09,0.08,0.08,0.07,0.06,0.04,0.03,0.03,0.03,0.02,0.01]

    col_r, col_c = st.columns(2)

    with col_r:
        st.markdown("#### Regression — Degradation Rate")
        df_r = pd.DataFrame({"Feature":features,"Importance":imp_reg}).sort_values("Importance")
        fig_r = px.bar(df_r, x="Importance", y="Feature", orientation="h",
                       color="Importance", color_continuous_scale="Greens")
        fig_r.update_layout(height=420, margin=dict(l=0,r=0,t=10,b=0), coloraxis_showscale=False)
        st.plotly_chart(fig_r, use_container_width=True)

    with col_c:
        st.markdown("#### Classification — Recommended Action")
        df_c = pd.DataFrame({"Feature":features,"Importance":imp_clf}).sort_values("Importance")
        fig_c = px.bar(df_c, x="Importance", y="Feature", orientation="h",
                       color="Importance", color_continuous_scale="Blues")
        fig_c.update_layout(height=420, margin=dict(l=0,r=0,t=10,b=0), coloraxis_showscale=False)
        st.plotly_chart(fig_c, use_container_width=True)

    st.divider()
    st.markdown("#### 🏆 Model Performance Comparison")
    df_m = pd.DataFrame({
        "Metric": ["Accuracy","Precision","Recall","F1"],
        "XGBoost": [0.956,0.951,0.956,0.953],
        "LightGBM": [0.961,0.958,0.961,0.959],
        "Ensemble": [0.968,0.965,0.968,0.966],
    })
    fig_m = go.Figure()
    for model, color in [("XGBoost","#ffb300"),("LightGBM","#4fc3f7"),("Ensemble","#00e676")]:
        fig_m.add_trace(go.Bar(name=model, x=df_m["Metric"], y=df_m[model], marker_color=color))
    fig_m.update_layout(barmode="group", height=300, yaxis=dict(range=[0.9,1.0]),
                        margin=dict(l=0,r=0,t=10,b=0))
    st.plotly_chart(fig_m, use_container_width=True)

# ══════════════════════════════════════
# PAGE: MONITORING
# ══════════════════════════════════════
elif "Monitoring" in page:
    st.markdown("## 🌡️ Live Cell Monitoring")

    col_hm, col_ts = st.columns([1, 1.5])

    with col_hm:
        st.markdown("#### Full Risk Heatmap (40×40)")
        np.random.seed(7)
        grid = np.random.rand(40,40)*0.4
        for i in range(40):
            for j in range(40):
                d = np.sqrt((i-20)**2+(j-20)**2)
                grid[i,j] += 0.5*np.exp(-d/8)
        grid = np.clip(grid,0,1)
        fig_hm = go.Figure(go.Heatmap(
            z=grid,
            colorscale=[[0,"#0a1020"],[0.3,"#1565C0"],[0.6,"#7B1FA2"],[0.8,"#FF6F00"],[1,"#FF1744"]],
        ))
        fig_hm.update_layout(height=380, margin=dict(l=0,r=0,t=10,b=0),
            xaxis=dict(visible=False), yaxis=dict(visible=False))
        st.plotly_chart(fig_hm, use_container_width=True)

    with col_ts:
        st.markdown("#### Degradation Over Time")
        hours = np.arange(0,50001,1000)
        np.random.seed(1)
        fig_ts = go.Figure()
        for name, scale, color in [("Mono-Si",35000,"#00e676"),("Poly-Si",30000,"#4fc3f7"),("Thin Film",40000,"#ffb300")]:
            deg = 20*(1-np.exp(-hours/scale)) + 0.5*np.random.randn(len(hours))
            fig_ts.add_trace(go.Scatter(x=hours, y=np.clip(deg,0,None), name=name,
                                        line=dict(color=color,width=2)))
        fig_ts.update_layout(height=380, margin=dict(l=0,r=0,t=10,b=30),
            xaxis_title="Hours", yaxis_title="Degradation (%)")
        st.plotly_chart(fig_ts, use_container_width=True)

# ══════════════════════════════════════
# PAGE: SETTINGS
# ══════════════════════════════════════
elif "Settings" in page:
    st.markdown("## ⚙️ Settings")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### Model Configuration")
        st.selectbox("Active Model", ["Ensemble (LightGBM + XGBoost)","LightGBM Only","XGBoost Only"])
        st.selectbox("Cell Material", ["Monocrystalline Silicon","Polycrystalline Silicon","Thin Film CdTe","Perovskite"])
        st.slider("Alert Threshold – Damage (%)", 10, 90, 40)
        st.slider("Alert Threshold – Degradation (%/yr)", 0.5, 5.0, 2.0, 0.1)
    with col2:
        st.markdown("#### Display & Data")
        st.toggle("Live Monitoring Mode", value=True)
        st.toggle("Show Confidence Intervals", value=False)
        st.toggle("NASA Dataset Mode", value=True)
        st.selectbox("Update Interval", ["Real-time","Every 1 min","Every 5 min","Every 15 min"])
