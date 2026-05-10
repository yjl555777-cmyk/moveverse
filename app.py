import streamlit as st
import pandas as pd
import plotly.express as px
import random
import time

# =========================
# 页面配置
# =========================
st.set_page_config(
    page_title="燃动星球 MoveVerse",
    page_icon="🏃‍♂️",
    layout="wide"
)

# =========================
# 科技感UI
# =========================
st.markdown("""
<style>

body {
    background-color: #050816;
    color: white;
}

.main {
    background: linear-gradient(135deg, #050816, #0f172a, #020617);
}

.title {
    font-size: 42px;
    font-weight: 900;
    background: linear-gradient(90deg, #22d3ee, #3b82f6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.card {
    background: rgba(17,24,39,0.8);
    padding: 20px;
    border-radius: 20px;
    border: 1px solid rgba(34,211,238,0.2);
    margin-bottom: 15px;
}

.badge {
    display: inline-block;
    padding: 8px 14px;
    margin: 5px;
    border-radius: 999px;
    background: linear-gradient(90deg, #06b6d4, #3b82f6);
    color: white;
    font-size: 13px;
}

.stButton>button {
    background: linear-gradient(90deg, #22d3ee, #3b82f6);
    color: white;
    border-radius: 12px;
    padding: 12px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# =========================
# 模拟数据
# =========================
user_name = "Alex"
level = 12
exp = 780
next_exp = 1000
coins = 560
streak = 7

tasks = [
    {"name": "🏃 跑步 3km", "status": "完成"},
    {"name": "💪 俯卧撑 50个", "status": "进行中"},
    {"name": "🚴 骑行 20分钟", "status": "进行中"}
]

badges = [
    "连续签到7天",
    "夜跑达人",
    "燃脂先锋",
    "自律战神",
    "校园运动王"
]

ai_tips = [
    "今天适合轻量有氧运动",
    "建议运动后补充蛋白质",
    "你的恢复状态良好，可以提高强度",
    "连续坚持很棒，保持节奏！"
]

leaderboard = pd.DataFrame({
    "排名": [1,2,3,4,5],
    "用户": ["Mike","Sophia","Alex","Emma","Tom"],
    "积分": [9800,9200,8500,7800,7100]
})

weekly = pd.DataFrame({
    "Day": ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"],
    "Calories": [200,300,280,450,500,650,600]
})

# =========================
# 标题
# =========================
st.markdown("<div class='title'>🏃‍♂️ 燃动星球 MoveVerse</div>", unsafe_allow_html=True)
st.caption("AI Gamified Fitness Platform · 让运动变成游戏")

st.divider()

# =========================
# Dashboard
# =========================
col1, col2, col3, col4 = st.columns(4)

col1.metric("等级", f"LV.{level}")
col2.metric("EXP", f"{exp}/{next_exp}")
col3.metric("金币", coins)
col4.metric("连续打卡", f"{streak}天")

progress = exp / next_exp
st.progress(progress)

st.divider()

# =========================
# 每日任务
# =========================
st.subheader("🎯 今日任务")

for t in tasks:
    st.markdown(f"""
    <div class='card'>
        <b>{t['name']}</b><br>
        状态：{t['status']}
    </div>
    """, unsafe_allow_html=True)

# =========================
# 打卡系统
# =========================
st.subheader("📌 今日打卡")

if st.button("立即完成运动打卡 🚀"):
    with st.spinner("同步运动数据中..."):
        time.sleep(1.5)

    reward = random.choice([
        "EXP +50 ⚡",
        "金币 +100 🪙",
        "获得新徽章 🏅",
        "好友点赞 +1 👍"
    ])

    st.success(f"恭喜你！{reward}")
    st.balloons()

st.divider()

# =========================
# 成就系统
# =========================
st.subheader("🏅 成就徽章")

for b in badges:
    st.markdown(f"<span class='badge'>🏅 {b}</span>", unsafe_allow_html=True)

st.divider()

# =========================
# AI运动助手
# =========================
st.subheader("🧠 AI运动建议")

for tip in ai_tips:
    st.markdown(f"""
    <div class='card'>
        🤖 {tip}
    </div>
    """, unsafe_allow_html=True)

st.divider()

# =========================
# 排行榜
# =========================
st.subheader("🏆 校园排行榜")

st.dataframe(leaderboard, use_container_width=True, hide_index=True)

# =========================
# 运动趋势图
# =========================
st.subheader("📊 本周运动数据")

fig = px.line(
    weekly,
    x="Day",
    y="Calories",
    markers=True,
    title="Weekly Activity"
)

fig.update_layout(
    paper_bgcolor="#0f172a",
    plot_bgcolor="#0f172a",
    font_color="white"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.caption("MoveVerse © 2026 | AI Gamified Fitness System")